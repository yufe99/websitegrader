// Diagnosis Office (websitegrader.online) Google sign-in + account panel.
// Same pattern as the other fleet sites: Google OAuth (shared Google
// project client) + HMAC session cookie. Guest checkout still works;
// after sign-in the browser's saved access token is claimed onto the
// account so paid reports survive browser changes.
// Secrets (Pages secret, never in code): GOOGLE_CLIENT_SECRET,
// SESSION_SECRET. GOOGLE_CLIENT_ID is a plain var in wrangler.toml.
// Authorized redirect URI to register in Google Cloud Console:
//   https://websitegrader.online/api/auth/google/callback
import { RECHECK_CAPS, rechecksLeft, boundSites, freeQuotaHosts } from "./usage.js";

export function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status, headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" },
  });
}
const kv = (env) => env.WG_KV || null;
export async function kvJson(env, key) {
  if (!kv(env)) return null;
  const raw = await env.WG_KV.get(key);
  if (!raw) return null;
  try { return JSON.parse(raw); } catch { return null; }
}
export const kvPut = (env, key, value, opts) => env.WG_KV.put(key, JSON.stringify(value), opts);
export async function sha256hex(s) {
  const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s));
  return [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join("");
}

const SESSION_COOKIE = "wg_session";
const STATE_COOKIE = "wg_oauth_state";
export const googleConfigured = (env) =>
  Boolean(env.GOOGLE_CLIENT_ID && env.GOOGLE_CLIENT_SECRET && env.SESSION_SECRET);

const b64url = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf)))
  .replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const b64urlJson = (obj) => b64url(new TextEncoder().encode(JSON.stringify(obj)));
function unb64url(str) {
  const pad = str.replace(/-/g, "+").replace(/_/g, "/") + "=".repeat((4 - (str.length % 4)) % 4);
  return Uint8Array.from(atob(pad), (c) => c.charCodeAt(0));
}
async function hmac(env, data) {
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(env.SESSION_SECRET),
    { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return b64url(await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(data)));
}
async function makeSession(env, email) {
  const payload = b64urlJson({ email, exp: Date.now() + 30 * 24 * 3600 * 1000 });
  return `${payload}.${await hmac(env, payload)}`;
}
function cookieValue(request, name) {
  for (const part of (request.headers.get("cookie") ?? "").split(";")) {
    const [k, ...v] = part.trim().split("=");
    if (k === name) return decodeURIComponent(v.join("="));
  }
  return null;
}
export async function readSession(request, env) {
  if (!env.SESSION_SECRET) return null;
  const token = cookieValue(request, SESSION_COOKIE);
  if (!token || !token.includes(".")) return null;
  const [payload, sig] = token.split(".");
  if ((await hmac(env, payload)) !== sig) return null;
  try {
    const data = JSON.parse(new TextDecoder().decode(unb64url(payload)));
    if (!data.email || data.exp < Date.now()) return null;
    return data;
  } catch { return null; }
}
const safeReturnTo = (v) =>
  typeof v === "string" && v.startsWith("/") && !v.startsWith("//") ? v : "/";

export const userKey = (email) => `user:${String(email).toLowerCase()}`;
export async function loadUser(env, email) {
  return (await kvJson(env, userKey(email))) ??
    { email: String(email).toLowerCase(), name: null, picture: null, orders: [] };
}

export function googleStart(request, env) {
  const url = new URL(request.url);
  if (!googleConfigured(env))
    return Response.redirect(new URL("/?sign_in=google_auth_not_configured", url.origin).toString(), 302);
  const state = crypto.randomUUID();
  const returnTo = safeReturnTo(url.searchParams.get("returnTo") || "/");
  const google = new URL("https://accounts.google.com/o/oauth2/v2/auth");
  google.searchParams.set("client_id", env.GOOGLE_CLIENT_ID);
  google.searchParams.set("redirect_uri", `${url.origin}/api/auth/google/callback`);
  google.searchParams.set("response_type", "code");
  google.searchParams.set("scope", "openid email profile");
  google.searchParams.set("state", state);
  const headers = new Headers({ location: google.toString() });
  headers.append("set-cookie",
    `${STATE_COOKIE}=${encodeURIComponent(b64urlJson({ state, returnTo }))}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=600`);
  return new Response(null, { status: 302, headers });
}

export async function googleCallback(request, env) {
  const url = new URL(request.url);
  const code = url.searchParams.get("code");
  const state = url.searchParams.get("state");
  let expected = null, returnTo = "/";
  const raw = cookieValue(request, STATE_COOKIE);
  if (raw) {
    try { const d = JSON.parse(new TextDecoder().decode(unb64url(raw))); expected = d.state; returnTo = d.returnTo || "/"; }
    catch { /* invalid */ }
  }
  if (!code || !state || state !== expected) return json({ error: "oauth_state_invalid" }, 400);
  if (!googleConfigured(env)) return json({ error: "google_auth_not_configured" }, 400);
  if (!kv(env)) return json({ error: "kv_not_bound" }, 503);
  const tokenRes = await fetch("https://oauth2.googleapis.com/token", {
    method: "POST",
    headers: { "content-type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({
      code,
      client_id: env.GOOGLE_CLIENT_ID,
      client_secret: env.GOOGLE_CLIENT_SECRET,
      redirect_uri: `${url.origin}/api/auth/google/callback`,
      grant_type: "authorization_code",
    }),
  });
  if (!tokenRes.ok) return json({ error: "google_token_exchange_failed" }, 502);
  const tokens = await tokenRes.json();
  const infoRes = await fetch("https://openidconnect.googleapis.com/v1/userinfo", {
    headers: { authorization: `Bearer ${tokens.access_token}` },
  });
  if (!infoRes.ok) return json({ error: "google_userinfo_failed" }, 502);
  const info = await infoRes.json();
  if (!info.email || info.email_verified === false) return json({ error: "google_email_unverified" }, 403);
  const existing = await kvJson(env, userKey(info.email));
  const user = {
    ...(existing ?? {}),
    email: info.email.toLowerCase(),
    name: info.name ?? null,
    picture: info.picture ?? null,
    orders: Array.isArray(existing?.orders) ? existing.orders : [],
    created_at: existing?.created_at ?? new Date().toISOString(),
    last_login_at: new Date().toISOString(),
  };
  await kvPut(env, userKey(user.email), user);
  const headers = new Headers({ location: new URL(safeReturnTo(returnTo), url.origin).toString() });
  headers.append("set-cookie",
    `${SESSION_COOKIE}=${encodeURIComponent(await makeSession(env, user.email))}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${30 * 24 * 3600}`);
  headers.append("set-cookie", `${STATE_COOKIE}=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0`);
  return new Response(null, { status: 302, headers });
}

export async function logout() {
  const headers = new Headers({ "content-type": "application/json; charset=utf-8" });
  headers.append("set-cookie", `${SESSION_COOKIE}=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0`);
  return new Response(JSON.stringify({ ok: true }), { status: 200, headers });
}

// Best active entitlement across the account's claimed orders.
// Guard Plus > Guard > single; expired/refunded orders don't count.
const TIER_RANK = { single: 1, guard: 2, "guard-plus": 3 };
// Site owner: permanent Guard Plus, never expires (Alexander 2026-12-28).
export const OWNER_EMAILS = ["yufe99@gmail.com"];
export const isOwner = (email) => OWNER_EMAILS.includes(String(email || "").toLowerCase());
export async function accountSummary(env, user) {
  if (isOwner(user.email)) return { plan: "guard-plus", expires_at: Date.UTC(2100, 0, 1),
    sites: [], site_cap: 999, rechecks_left: null, order_id: "owner-permanent", permanent: true };
  let best = null;
  for (const orderId of user.orders || []) {
    const order = await kvJson(env, `waffo:order:${orderId}`).catch(() => null);
    if (!order || order.status !== "credited" || !order.entitlement) continue;
    if ((order.entitlement.expires_at || 0) < Date.now()) continue;
    if (!best || TIER_RANK[order.tier] > TIER_RANK[best.tier] ||
        (TIER_RANK[order.tier] === TIER_RANK[best.tier] &&
         order.entitlement.expires_at > best.entitlement.expires_at)) best = order;
  }
  if (!best) return { plan: "free", expires_at: null, sites: [], site_cap: 0, rechecks_left: null, order_id: null };
  return {
    plan: best.tier,
    expires_at: best.entitlement.expires_at,
    // Derived from unique usage keys (usage.js), not order counters.
    sites: await boundSites(env, best),
    site_cap: best.entitlement.site_cap,
    rechecks_left: await rechecksLeft(env, best, RECHECK_CAPS[best.tier] ?? null),
    order_id: best.id,
  };
}

async function freeUsedToday(request, env) {
  if (!kv(env)) return 0;
  const ip = request.headers.get("cf-connecting-ip") || "unknown";
  const day = new Date().toISOString().slice(0, 10);
  const hash = (await sha256hex(ip)).slice(0, 24);
  return (await freeQuotaHosts(env, day, hash)).length;
}

export async function authMe(request, env) {
  const session = await readSession(request, env);
  if (!session) return json({ signedIn: false, google_configured: googleConfigured(env) });
  const user = await loadUser(env, session.email);
  const summary = await accountSummary(env, user);
  return json({
    signedIn: true,
    google_configured: googleConfigured(env),
    user: { email: user.email, name: user.name ?? null, picture: user.picture ?? null },
    ...summary,
    orders: user.orders || [],
    free_used_today: await freeUsedToday(request, env),
    free_limit: 3,
  });
}

// Claim a guest-checkout order onto the signed-in account. Proof is the
// access token issued at checkout; the order keeps working by token too.
export async function claimOrder(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  const session = await readSession(request, env);
  if (!session) return json({ error: "auth_required" }, 401);
  if (!kv(env)) return json({ error: "kv_not_bound" }, 503);
  let body = {}; try { body = await request.json(); } catch { /* default */ }
  const orderId = String(body.order_id || "");
  const token = String(body.access_token || "");
  if (!orderId || !token) return json({ error: "order_and_token_required" }, 400);
  const order = await kvJson(env, `waffo:order:${orderId}`).catch(() => null);
  if (!order || order.token_hash !== await sha256hex(token))
    return json({ error: "bad_access_token" }, 401);
  const user = await loadUser(env, session.email);
  user.orders = Array.isArray(user.orders) ? user.orders : [];
  if (!user.orders.includes(orderId)) user.orders.push(orderId);
  await kvPut(env, userKey(user.email), user);
  if (order.claimed_by !== user.email) {
    order.claimed_by = user.email;
    await kvPut(env, `waffo:order:${orderId}`, order);
  }
  return json({ ok: true, claimed: orderId, ...(await accountSummary(env, user)) });
}
