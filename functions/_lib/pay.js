// Diagnosis Office (websitegrader.online) payments + entitlement.
// Guest checkout (no accounts): buyer gets an access token at checkout,
// kept in their browser; full report evidence is only served from KV
// after the Waffo webhook marks the order paid.
// Tiers: single $4.90 one-time (1 site, full evidence + work orders,
// 2 rechecks/30 days); Guard $9/mo (5 sites, unlimited rechecks);
// Guard Plus $19/mo (20 sites, unlimited rechecks, best value).
// Waffo dual mode via WAFFO_ENVIRONMENT=test|prod (default test).
// Test checkout/webhook credit ONLY the owner email. Secrets:
// WAFFO_TEST_PRIVATE_KEY / WAFFO_PRIVATE_KEY (Pages secret, never in
// code); WAFFO_MERCHANT_ID + WAFFO_STORE_ID are plain vars.
import { parseSiteUrl, runDiagnosis } from "./diagnose-core.js";
import { rechecksLeft, boundSites, reserveRecheck, reserveSite } from "./usage.js";
import { readSession, loadUser, userKey, kvPut as authKvPut, accountSummary, isOwner } from "./auth.js";

export const SITE_ORIGIN = "https://websitegrader.online";
const WAFFO_SUCCESS_URL = `${SITE_ORIGIN}/report/`;
const WAFFO_WEBHOOK_URL = `${SITE_ORIGIN}/api/waffo-webhook`;
const WAFFO_OWNER = "yufe99@gmail.com";
const REVIEWER = "waffotester@gmail.com";

// Products created in the Waffo dashboard for store
// STO_0neIRmKPvOi9rkZfBx5ncS (alias websitegrader-online-tr951caz).
// If they turn out to be prod-only, admin-setup creates test-mode
// equivalents via API and maps them in the setup record instead.
export const TIERS = {
  single:      { name: "Single-site full report", amount: "4.90",  kind: "onetime",      productId: "PROD_7bQl4TgiUj3hMn99Sg5Khf", siteCap: 1,  rechecks: 2, days: 30 },
  guard:       { name: "Guard",                   amount: "9.00",  kind: "subscription", productId: "PROD_2t0as1RpAwPiNZCjupn9e1", siteCap: 5,  rechecks: null, days: 32 },
  "guard-plus":{ name: "Guard Plus",              amount: "19.00", kind: "subscription", productId: "PROD_6Xms1i2tSatmdRJgyb5zTM", siteCap: 20, rechecks: null, days: 32 },
};

export function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status, headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" },
  });
}
const kv = (env) => env.WG_KV || null;
async function kvJson(env, key) {
  if (!kv(env)) return null;
  const raw = await env.WG_KV.get(key);
  if (!raw) return null;
  try { return JSON.parse(raw); } catch { return null; }
}
const kvPut = (env, key, value, opts) => env.WG_KV.put(key, JSON.stringify(value), opts);
async function sha256hex(s) {
  const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s));
  return [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join("");
}

// --- Waffo mode / signing ---------------------------------------------------
function waffoMode(env) {
  const test = String(env.WAFFO_ENVIRONMENT || "test").trim().toLowerCase() !== "prod";
  return {
    test, environment: test ? "test" : "prod",
    privateKey: test ? env.WAFFO_TEST_PRIVATE_KEY : env.WAFFO_PRIVATE_KEY,
    privateKeyName: test ? "WAFFO_TEST_PRIVATE_KEY" : "WAFFO_PRIVATE_KEY",
    storeId: (test ? env.WAFFO_TEST_STORE_ID : env.WAFFO_STORE_ID) || env.WAFFO_STORE_ID || "STO_0neIRmKPvOi9rkZfBx5ncS",
    setupKey: test ? "waffo:setup-test" : "waffo:setup-live",
  };
}
const waffoConfigured = (env) => Boolean(env.WAFFO_MERCHANT_ID && String(waffoMode(env).privateKey || "").trim());
function keyBytes(raw) {
  const s = String(raw || "").replace(/-----BEGIN [^-]+-----/g, "").replace(/-----END [^-]+-----/g, "").replace(/\s+/g, "");
  const bin = atob(s); return Uint8Array.from(bin, (c) => c.charCodeAt(0));
}
async function waffoPost(env, path, bodyObj) {
  const bodyStr = JSON.stringify(bodyObj);
  const ts = Math.floor(Date.now() / 1000).toString();
  const hashB64 = btoa(String.fromCharCode(...new Uint8Array(
    await crypto.subtle.digest("SHA-256", new TextEncoder().encode(bodyStr)))));
  const key = await crypto.subtle.importKey("pkcs8", keyBytes(waffoMode(env).privateKey),
    { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("RSASSA-PKCS1-v1_5", key,
    new TextEncoder().encode(`POST\n${path}\n${ts}\n${hashB64}`));
  const res = await fetch(`https://api.waffo.ai${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-Merchant-Id": env.WAFFO_MERCHANT_ID,
      "X-Timestamp": ts, "X-Signature": btoa(String.fromCharCode(...new Uint8Array(sig))) },
    body: bodyStr, signal: AbortSignal.timeout(20000),
  });
  return { status: res.status, data: await res.json().catch(() => null) };
}
const unwrap = (e) => (e && typeof e === "object" ? (e.data && typeof e.data === "object" ? e.data : e) : null);
async function readSetup(env) { try { return await kvJson(env, waffoMode(env).setupKey); } catch { return null; } }
async function waffoReady(env) {
  if (!waffoConfigured(env) || !kv(env)) return null;
  const setup = await readSetup(env);
  return setup?.ready && setup.products?.single && setup.products?.guard && setup.products?.["guard-plus"] ? setup : null;
}

// --- Admin setup: register webhook, point success URLs, map products ------
// Auth: x-admin-token header == ADMIN_SETUP_TOKEN secret.
export async function waffoAdminSetup(request, env) {
  const adminToken = request.headers.get("x-admin-token") || new URL(request.url).searchParams.get("token") || "";
  if (!env.ADMIN_SETUP_TOKEN || adminToken !== env.ADMIN_SETUP_TOKEN) return json({ error: "forbidden" }, 403);
  if (!kv(env)) return json({ error: "kv_not_bound" }, 503);
  const mode = waffoMode(env);
  if (!waffoConfigured(env)) return json({ ok: false, error: "waffo_not_configured", environment: mode.environment,
    hint: `Set WAFFO_MERCHANT_ID var and ${mode.privateKeyName} secret on Pages project websitegrader first.` }, 503);
  const existing = (await readSetup(env)) || {};
  const products = { ...(existing.products || {}) };
  const notes = {};
  for (const [tier, t] of Object.entries(TIERS)) {
    if (products[tier]) continue;
    // First try the dashboard-created product: set its success URL.
    const upd = await waffoPost(env, `/v1/actions/${t.kind}-product/update-product`,
      { id: t.productId, successUrl: WAFFO_SUCCESS_URL });
    if (upd.status < 300) { products[tier] = t.productId; notes[tier] = "dashboard_product"; continue; }
    notes[tier] = `dashboard_product_update_${upd.status}`;
    // Fall back to creating a product in this mode via API.
    const body = { storeId: mode.storeId, name: mode.test ? `${t.name} (test)` : t.name,
      prices: { USD: { amount: t.amount, taxCategory: "saas" } }, successUrl: WAFFO_SUCCESS_URL };
    if (t.kind === "subscription") body.billingPeriod = "monthly";
    const created = await waffoPost(env, `/v1/actions/${t.kind}-product/create-product`, body);
    const d = unwrap(created.data); const product = (d && (d.product || d)) || {};
    if (created.status >= 300 || !product.id)
      return json({ ok: false, step: `create_${tier}`, http_status: created.status, response: created.data, notes }, 502);
    const pub = await waffoPost(env, `/v1/actions/${t.kind}-product/publish-product`, { id: product.id });
    if (pub.status >= 300) notes[tier + "_publish_warning"] = pub.status;
    products[tier] = product.id; notes[tier] = "api_created";
  }
  const events = ["order.completed", "subscription.activated", "subscription.payment_succeeded",
    "subscription.renewed", "subscription.recovered", "subscription.plan_changed",
    "subscription.canceling", "subscription.canceled", "subscription.past_due", "refund.succeeded"];
  let webhookRegistered = Boolean(existing.webhook_registered && existing.webhook_url === WAFFO_WEBHOOK_URL && existing.webhook_events_v === 1);
  if (!webhookRegistered) {
    const hook = await waffoPost(env, "/v1/actions/store/add-webhook",
      { storeId: mode.storeId, channel: "http", url: WAFFO_WEBHOOK_URL, events, testMode: mode.test });
    if (hook.status >= 300) return json({ ok: false, step: "add_webhook", http_status: hook.status, response: hook.data, notes }, 502);
    webhookRegistered = true;
  }
  const setup = { store_id: mode.storeId, products, ready: Boolean(products.single && products.guard && products["guard-plus"]),
    webhook_url: WAFFO_WEBHOOK_URL, webhook_registered: webhookRegistered, webhook_events_v: 1,
    environment: mode.environment, test_mode: mode.test, at: new Date().toISOString() };
  await kvPut(env, mode.setupKey, setup);
  return json({ ok: true, environment: mode.environment, test_mode: mode.test, notes, setup });
}

// --- Checkout ---------------------------------------------------------------
export async function waffoCheckout(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  let body = {}; try { body = await request.json(); } catch { /* default */ }
  const tier = body.tier;
  if (!TIERS[tier]) return json({ error: "unknown_tier" }, 400);
  const session = await readSession(request, env).catch(() => null);
  let email = session ? String(session.email || "").trim().toLowerCase()
    : String(body.email || "").trim().toLowerCase();
  if (email && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) email = "";
  const mode = waffoMode(env);
  if (mode.test && email !== WAFFO_OWNER && email !== REVIEWER)
    return json({ error: "test_mode_owner_only", environment: "test" }, 403);
  const setup = await waffoReady(env);
  if (!setup) return json({ error: "store_not_ready", environment: mode.environment }, 503);
  // Bind the purchase to a site/run when the buyer came from a preview.
  let host = null, runId = null;
  if (body.url) { const p = parseSiteUrl(body.url); if (!p.error) host = p.host; }
  if (body.runId && /^[0-9a-f-]{36}$/i.test(String(body.runId))) {
    const run = await kvJson(env, `run:${body.runId}`).catch(() => null);
    if (run) { runId = String(body.runId); host = host || run.host; }
  }
  const orderId = `ord_${Date.now().toString(36)}_${crypto.randomUUID().slice(0, 8)}`;
  const accessToken = crypto.randomUUID() + crypto.randomUUID().replace(/-/g, "");
  const order = { id: orderId, email, tier, host, runId, amount: TIERS[tier].amount,
    claimed_by: session ? session.email : null,
    token_hash: await sha256hex(accessToken), status: "pending",
    environment: mode.environment, test_mode: mode.test, created_at: new Date().toISOString() };
  await kvPut(env, `waffo:order:${orderId}`, order);
  const sess = await waffoPost(env, "/v1/actions/checkout/create-session", {
    productId: setup.products[tier], currency: "USD", ...(email ? { buyerEmail: email } : {}),
    orderMerchantExternalId: orderId,
    metadata: { tier, email, host: host || "", environment: mode.environment },
  });
  const d = unwrap(sess.data);
  const checkoutUrl = d && (d.checkoutUrl || (d.session && d.session.checkoutUrl));
  if (sess.status >= 300 || !checkoutUrl)
    return json({ error: "checkout_failed", http_status: sess.status, response: sess.data }, 502);
  order.waffo_session_id = d.sessionId || null;
  await kvPut(env, `waffo:order:${orderId}`, order);
  if (session) {
    const user = await loadUser(env, session.email);
    user.orders = Array.isArray(user.orders) ? user.orders : [];
    if (!user.orders.includes(orderId)) { user.orders.push(orderId); await authKvPut(env, userKey(user.email), user); }
  }
  return json({ checkout_url: checkoutUrl, order_id: orderId, access_token: accessToken,
    tier, environment: mode.environment, test_mode: mode.test });
}

// --- Webhook ----------------------------------------------------------------
// Waffo platform public keys (official SDK; test then production).
const WAFFO_WEBHOOK_KEYS = [
  "MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAxnmRY6yMMA3lVqmAU6ZGb1sjL/+r/z6E+ZjkXaDAKiqOhk9rpazni0bNsGXwmftTPk9jy2wn+j6JHODD/WH/SCnSfvKkLIjy4Hk7BuCgB174C0ydan7J+KgXLkOwgCAxxB68t2tezldwo74ZpXgnF49opzMvQ9prEwIAWOE+kV9iK6gx/AckSMtHIHpUesoPDkldpmFHlB2qpf1vsFTZ5kD6DmGl+2GIVK01aChy2lk8pLv0yUMu18v44sLkO5M44TkGPJD9qG09wrvVG2wpOTVCn1n5pP8P+HRLcgzbUB3OlZVfdFurn6EZwtyL4ZD9kdkQ4EZE/9inKcp3c1h4xwIDAQAB",
  "MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAz+xApdTIb4ua+DgZKQ54iBsD82ybyhGCLRETONW4Jgbb3A8DUM1LqBk6r/CmTOCHqLalTQHNigvP3R5zkDNXiRJz6gA4MJ/+8K0+mnEE2RISQzN+Qu65TNd6svb+INm/kMaftY4uIXr6y6kchtTJdwnQhcKdAL2v7h7IFnkVelQsKxDdb2PqX8xX/qwd01iXvMcpCCaXovUwZsxH2QN5ZKBTseJivbhUeyJCco4fdUyxOMHe2ybCVhyvim2uxAl1nkvL5L8RCWMCAV55LLo09OhmLahz/DYNu13YLVP6dvIT09ZFBYU6Owj1NxdinTynlJCFS9VYwBgmftosSE1UdwIDAQAB",
];
async function verifyWaffoWebhook(raw, header) {
  if (!header) return null;
  let t = "", v1 = "";
  for (const pair of header.split(",")) {
    const i = pair.indexOf("="); if (i < 0) continue;
    const k = pair.slice(0, i).trim(), v = pair.slice(i + 1).trim();
    if (k === "t") t = v; else if (k === "v1") v1 = v;
  }
  if (!t || !v1) return null;
  const ts = Number(t);
  if (!Number.isNaN(ts) && Math.abs(Date.now() - ts) > 5 * 60 * 1000) return null;
  let sig; try { sig = keyBytes(v1); } catch { return null; }
  for (let i = 0; i < WAFFO_WEBHOOK_KEYS.length; i++) {
    try {
      const key = await crypto.subtle.importKey("spki", keyBytes(WAFFO_WEBHOOK_KEYS[i]),
        { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["verify"]);
      if (await crypto.subtle.verify("RSASSA-PKCS1-v1_5", key, sig,
        new TextEncoder().encode(`${t}.${raw}`))) return i === 0 ? "test" : "prod";
    } catch { /* next key */ }
  }
  return null;
}

export async function waffoWebhook(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  const raw = await request.text();
  const hookEnv = await verifyWaffoWebhook(raw, request.headers.get("X-Waffo-Signature"));
  if (!hookEnv) return new Response("invalid signature", { status: 401 });
  if (!kv(env)) return json({ error: "kv_not_bound" }, 503);
  let evt; try { evt = JSON.parse(raw); } catch { return new Response("bad json", { status: 400 }); }
  const type = evt.eventType || request.headers.get("X-Waffo-Event") || evt.type || "";
  const done = (result, extra = {}) => json({ received: true, result, ...extra });
  const creditTypes = ["order.completed", "subscription.activated", "subscription.payment_succeeded",
    "subscription.renewed", "subscription.recovered", "subscription.plan_changed"];
  if (![...creditTypes, "refund.succeeded"].includes(type)) return done("ignored_type", { ignored: type });
  const d = (evt.data && typeof evt.data === "object") ? evt.data : {};
  const externalId = d.orderMerchantExternalId || d.merchantExternalId ||
    (d.order && d.order.merchantExternalId) || evt.orderMerchantExternalId || null;
  const eventId = evt.id || d.orderId || externalId;
  if (eventId) {
    const dedupKey = `waffo:dedup:${hookEnv}-${type}-${eventId}`;
    if (await kvJson(env, dedupKey).catch(() => null)) return done("duplicate");
    await kvPut(env, dedupKey, { at: new Date().toISOString(), type });
  }
  const order = externalId ? await kvJson(env, `waffo:order:${externalId}`).catch(() => null) : null;
  if (!order) return done("order_not_found", { warning: "order_not_found" });
  if (hookEnv === "test" && order.email !== WAFFO_OWNER && order.email !== REVIEWER)
    return done("ignored_test_non_owner", { environment: "test" });
  const renew = ["subscription.renewed", "subscription.recovered"].includes(type);
  if (order.status === "credited" && !renew && type !== "refund.succeeded") return done("already_credited");
  const now = Date.now(), dayMs = 24 * 3600 * 1000;
  if (type === "refund.succeeded") {
    order.status = "refunded"; order.refunded_at = new Date().toISOString();
    if (order.entitlement) order.entitlement.expires_at = now;
    await kvPut(env, `waffo:order:${order.id}`, order);
    return done("refunded", { tier: order.tier, environment: hookEnv });
  }
  const t = TIERS[order.tier];
  const prev = order.entitlement || {};
  // Waffo currentPeriodEnd is untrustworthy (test reported +13 months):
  // cap each period at tier days from max(now, current expiry).
  const base = renew ? Math.max(now, prev.expires_at || 0) : now;
  order.entitlement = {
    tier: order.tier, site_cap: t.siteCap,
    sites: prev.sites || (order.host ? [order.host] : []),
    // Frozen legacy baseline only: live recheck usage is counted from
    // used:{orderId}:{uuid} keys (see usage.js), never decremented here.
    rechecks_left: prev.rechecks_left ?? t.rechecks,
    expires_at: base + t.days * dayMs,
    environment: hookEnv,
  };
  order.status = "credited"; order.credited_at = new Date().toISOString();
  await kvPut(env, `waffo:order:${order.id}`, order);
  return done("credited", { tier: order.tier, expires_at: order.entitlement.expires_at, environment: hookEnv });
}

// --- Paid report access -----------------------------------------------------
async function authedOrder(request, env, body) {
  const url = new URL(request.url);
  let orderId = (body && body.order_id) || url.searchParams.get("order_id") || "";
  const token = (body && body.access_token) || url.searchParams.get("access_token") || "";
  const session = await readSession(request, env).catch(() => null);
  // Owner permanent Guard Plus: synthetic credited order, no Waffo order needed.
  if (session && isOwner(session.email) && (!orderId || orderId === "owner-permanent")) {
    const existing = await kvJson(env, "waffo:order:owner-permanent").catch(() => null);
    return existing && existing.status === "credited" ? existing : {
      id: "owner-permanent", email: session.email, tier: "guard-plus", host: null, runId: null,
      claimed_by: session.email, status: "credited", environment: "prod",
      entitlement: { tier: "guard-plus", site_cap: 999, sites: [], rechecks_left: null,
        expires_at: Date.UTC(2100, 0, 1), environment: "prod" } };
  }
  if (!orderId && session) {
    const summary = await accountSummary(env, await loadUser(env, session.email));
    orderId = summary.order_id || "";
  }
  if (!orderId) return null;
  const order = await kvJson(env, `waffo:order:${orderId}`).catch(() => null);
  if (!order) return null;
  if (token && order.token_hash === await sha256hex(String(token))) return order;
  if (session && order.claimed_by === session.email) return order;
  return null;
}
// Sites/rechecks are derived from unique usage keys (usage.js), not
// from counters inside the order record, so stale KV reads of the
// order can never resurrect spent rechecks or unbind sites.
async function entitlementView(env, order) {
  const e = order.entitlement || null;
  return { tier: order.tier, status: order.status, host: order.host,
    site_cap: e?.site_cap ?? TIERS[order.tier].siteCap,
    sites: e ? await boundSites(env, order) : [],
    rechecks_left: e ? await rechecksLeft(env, order, TIERS[order.tier].rechecks) : null,
    expires_at: e?.expires_at || null,
    environment: order.environment };
}
export async function reportAccess(request, env) {
  if (!kv(env)) return json({ error: "kv_not_bound" }, 503);
  const order = await authedOrder(request, env, null);
  if (!order) return json({ error: "bad_access_token" }, 401);
  if (order.status !== "credited") return json({ paid: false, ...(await entitlementView(env, order)) });
  if ((order.entitlement?.expires_at || 0) < Date.now())
    return json({ paid: true, expired: true, ...(await entitlementView(env, order)) });
  if (!order.host && !order.runId)
    return json({ paid: true, needs_site: true, ...(await entitlementView(env, order)) });
  let report = null;
  if (order.runId) report = await kvJson(env, `run:${order.runId}`).catch(() => null);
  if (!report && order.host) {
    report = await runDiagnosis(order.host, `https://${order.host}`);
    if (!report.error) {
      const runId = crypto.randomUUID();
      await kvPut(env, `run:${runId}`, report, { expirationTtl: 2592000 });
      order.runId = runId; await kvPut(env, `waffo:order:${order.id}`, order);
    }
  }
  return json({ paid: true, ...(await entitlementView(env, order)), report });
}

// Recheck: single = same site, 2 rechecks within 30 days; Guard/Plus =
// unlimited, sites capped at 5/20. Check-and-reserve runs in a Durable
// Object (usage.js) before the diagnosis, rolled back on failure —
// KV counters/list lag ~60s and let rapid rechecks replay past the cap.
export async function recheck(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  let body = {}; try { body = await request.json(); } catch { /* default */ }
  const order = await authedOrder(request, env, body);
  if (!order) return json({ error: "bad_access_token" }, 401);
  if (order.status !== "credited" || !order.entitlement) return json({ error: "not_paid" }, 402);
  const e = order.entitlement;
  if (e.expires_at < Date.now()) return json({ error: "expired", ...(await entitlementView(env, order)) }, 402);
  const p = parseSiteUrl(body.url || order.host || "");
  if (p.error) return json({ error: p.error }, 400);
  let reservation = null;
  if (order.tier === "single" && !order.host) {
    // Bought from pricing before running a preview: bind now, this first
    // diagnosis is the report itself and does not consume a recheck.
  } else if (order.tier === "single") {
    if (p.host !== order.host) return json({ error: "single_site_only", host: order.host }, 403);
    reservation = await reserveRecheck(env, order, TIERS.single.rechecks);
    if (!reservation.ok)
      return json({ error: "rechecks_exhausted", ...(await entitlementView(env, order)) }, 402);
  } else {
    reservation = await reserveSite(env, order, p.host, e.site_cap);
    if (!reservation.ok)
      return json({ error: "site_cap_reached", ...(await entitlementView(env, order)) }, 403);
  }
  const report = await runDiagnosis(p.host, p.origin);
  if (report.error) {
    if (reservation) await reservation.release().catch(() => {});
    return json({ error: report.error }, report.status || 502);
  }
  const runId = crypto.randomUUID();
  await kvPut(env, `run:${runId}`, report, { expirationTtl: 2592000 });
  order.runId = runId; order.host = p.host;
  await kvPut(env, `waffo:order:${order.id}`, order);
  return json({ paid: true, ...(await entitlementView(env, order)), report });
}

export async function payStatus(env) {
  const mode = waffoMode(env);
  const setup = await waffoReady(env);
  return json({
    keysBound: waffoConfigured(env), ready: Boolean(setup),
    environment: mode.environment, test_mode: mode.test,
    mode: setup ? (mode.test ? "test" : "live") : "setup", provider: "waffo",
    store_id: mode.storeId,
    tiers: Object.entries(TIERS).map(([tier, t]) => ({ tier, name: t.name, amount: t.amount,
      currency: "USD", kind: t.kind, site_cap: t.siteCap, rechecks: t.rechecks })),
  });
}
