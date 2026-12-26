// Usage accounting: Durable Object counters, KV unique keys as audit.
//
// Why not KV counters: KV get() is edge-cached (60s default) and
// list() lags writes by ~60s+, both eventually consistent across PoPs.
// The old read-modify-write counter (entitlement.rechecks_left) let
// rapid rechecks replay past the cap (verified live 2026-12-25: 4
// rechecks on a 2-recheck report). Unique-key + list() counting fixed
// rollback but still under-counted inside the ~60s list-lag window
// (verified same day: 4 rapid rechecks all passed, list caught up
// after ~100s). So check-and-reserve now runs in a Durable Object
// (websitegrader-usage worker, class UsageCounter): one instance per
// order (rechecks + bound sites) and per free-quota bucket
// (day + IP hash), strongly consistent and serialized.
//
//   used:{orderId}:{uuid}        audit key per paid recheck
//   site:{orderId}:{host}        audit key per bound Guard site
//   quota:{day}:{ipHash}:{host}  audit key per free-preview site
//
// Legacy orders (credited before this fix) had rechecks_left
// decremented / sites pushed inside the order record; that frozen
// value seeds the DO as a baseline (merged with max()/union on every
// call, so a stale order read can never lower it) and an exhausted
// legacy order stays exhausted. rechecks_left in the order record is
// never written again after credit.
//
// If the DO binding is missing (local dev), falls back to counting
// the KV audit keys — correct eventually, laggy under rapid fire.

export const RECHECK_CAPS = { single: 2, guard: null, "guard-plus": null };

export async function listKeyNames(env, prefix) {
  const names = [];
  let cursor;
  do {
    const page = await env.WG_KV.list({ prefix, cursor, limit: 1000 });
    for (const k of page.keys) names.push(k.name);
    cursor = page.list_complete ? null : page.cursor;
  } while (cursor);
  return names;
}

function doStub(env, name) {
  if (!env.WG_USAGE) return null;
  return env.WG_USAGE.get(env.WG_USAGE.idFromName(name));
}
async function doCall(env, name, path, body) {
  const stub = doStub(env, name);
  if (!stub) return null;
  const res = await stub.fetch(`https://usage${path}`, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify(body || {}),
  });
  return res.json();
}
const orderName = (order) => `order:${order.id}`;
const quotaName = (day, ipHash) => `quota:${day}:${ipHash}`;

function legacyUsed(order, cap) {
  const left = order.entitlement?.rechecks_left;
  if (left == null || cap == null) return 0;
  return Math.max(0, Math.min(cap, cap - left));
}
async function legacyQuotaHosts(env, day, ipHash) {
  if (!env.WG_KV) return [];
  try {
    const raw = await env.WG_KV.get(`quota:${day}:${ipHash}`);
    const parsed = raw ? JSON.parse(raw) : [];
    return Array.isArray(parsed) ? parsed : [];
  } catch { return []; }
}

// --- Read views -------------------------------------------------------------
export async function rechecksLeft(env, order, cap) {
  if (cap == null) return null;
  const state = await doCall(env, orderName(order), "/state",
    { legacyUsed: legacyUsed(order, cap) }).catch(() => null);
  if (state) return Math.max(0, cap - state.used);
  const keyed = env.WG_KV
    ? (await listKeyNames(env, `used:${order.id}:`)).length : 0;
  return Math.max(0, cap - legacyUsed(order, cap) - keyed);
}

export async function boundSites(env, order) {
  const legacy = order.entitlement?.sites || [];
  const state = await doCall(env, orderName(order), "/state",
    { legacySites: legacy }).catch(() => null);
  if (state) return state.sites;
  if (!env.WG_KV) return [...legacy];
  const prefix = `site:${order.id}:`;
  const fromKeys = (await listKeyNames(env, prefix)).map((n) => n.slice(prefix.length));
  return [...new Set([...legacy, ...fromKeys])];
}

export async function freeQuotaHosts(env, day, ipHash) {
  const legacy = await legacyQuotaHosts(env, day, ipHash);
  const state = await doCall(env, quotaName(day, ipHash), "/state",
    { legacyHosts: legacy }).catch(() => null);
  if (state) return state.hosts;
  if (!env.WG_KV) return legacy;
  const prefix = `quota:${day}:${ipHash}:`;
  const fromKeys = (await listKeyNames(env, prefix)).map((n) => n.slice(prefix.length));
  return [...new Set([...legacy, ...fromKeys])];
}

// --- Reservations (check-and-consume, release on failure) -------------------
export async function reserveRecheck(env, order, cap) {
  const auditKey = `used:${order.id}:${crypto.randomUUID()}`;
  const writeAudit = async () => {
    if (env.WG_KV) await env.WG_KV.put(auditKey,
      JSON.stringify({ host: order.host, at: new Date().toISOString() }),
      { expirationTtl: 90 * 24 * 3600 }).catch(() => {});
  };
  const dropAudit = async () => {
    if (env.WG_KV) await env.WG_KV.delete(auditKey).catch(() => {});
  };
  const r = await doCall(env, orderName(order), "/reserve-recheck",
    { cap, legacyUsed: legacyUsed(order, cap) }).catch(() => null);
  if (r) {
    if (!r.ok) return { ok: false, used: r.used };
    await writeAudit();
    return { ok: true, used: r.used, release: async () => {
      await doCall(env, orderName(order), "/release",
        { reservation: r.reservation }).catch(() => {});
      await dropAudit();
    } };
  }
  // KV fallback (no DO binding): laggy under rapid fire, never rolls back.
  if ((await rechecksLeft(env, order, cap)) <= 0) return { ok: false };
  await writeAudit();
  return { ok: true, release: dropAudit };
}

async function reserveHostLike(env, name, path, legacy, host, cap, auditKey, auditOpts) {
  const writeAudit = async () => {
    if (env.WG_KV) await env.WG_KV.put(auditKey,
      JSON.stringify({ at: new Date().toISOString() }), auditOpts).catch(() => {});
  };
  const dropAudit = async () => {
    if (env.WG_KV) await env.WG_KV.delete(auditKey).catch(() => {});
  };
  const body = path === "/reserve-site"
    ? { host, cap, legacySites: legacy }
    : { host, cap, legacyHosts: legacy };
  const r = await doCall(env, name, path, body).catch(() => null);
  if (r) {
    if (!r.ok) return { ok: false, list: r.list };
    if (r.added) await writeAudit();
    return { ok: true, added: r.added, list: r.list, release: async () => {
      if (r.reservation) {
        await doCall(env, name, "/release", { reservation: r.reservation }).catch(() => {});
        await dropAudit();
      }
    } };
  }
  return null; // caller does KV fallback with its own list view
}

export async function reserveSite(env, order, host, cap) {
  const legacy = order.entitlement?.sites || [];
  const r = await reserveHostLike(env, orderName(order), "/reserve-site",
    legacy, host, cap, `site:${order.id}:${host}`);
  if (r) return r;
  const sites = await boundSites(env, order);
  if (sites.includes(host)) return { ok: true, added: false, list: sites, release: async () => {} };
  if (sites.length >= cap) return { ok: false, list: sites };
  const key = `site:${order.id}:${host}`;
  if (env.WG_KV) await env.WG_KV.put(key, JSON.stringify({ at: new Date().toISOString() }));
  return { ok: true, added: true, list: [...sites, host], release: async () => {
    if (env.WG_KV) await env.WG_KV.delete(key).catch(() => {});
  } };
}

export async function reserveFreeHost(env, day, ipHash, host, cap = 3) {
  const legacy = await legacyQuotaHosts(env, day, ipHash);
  const r = await reserveHostLike(env, quotaName(day, ipHash), "/reserve-host",
    legacy, host, cap, `quota:${day}:${ipHash}:${host}`, { expirationTtl: 172800 });
  if (r) return r;
  const seen = await freeQuotaHosts(env, day, ipHash);
  if (seen.includes(host)) return { ok: true, added: false, list: seen, release: async () => {} };
  if (seen.length >= cap) return { ok: false, list: seen };
  const key = `quota:${day}:${ipHash}:${host}`;
  if (env.WG_KV) await env.WG_KV.put(key,
    JSON.stringify({ at: new Date().toISOString() }), { expirationTtl: 172800 });
  return { ok: true, added: true, list: [...seen, host], release: async () => {
    if (env.WG_KV) await env.WG_KV.delete(key).catch(() => {});
  } };
}
