// Free preview: score, coverage, ceiling label, verdict and Top-1
// problem only. Full evidence stays in KV until a paid report unlocks it.
import { parseSiteUrl, runDiagnosis } from "../_lib/diagnose-core.js";
import { reserveFreeHost } from "../_lib/usage.js";
import { readSession, isOwner } from "../_lib/auth.js";

export async function onRequestPost({ request, env }) {
  let body; try { body = await request.json(); } catch { return json({ error: "Bad request" }, 400); }
  const p = parseSiteUrl(body.url);
  if (p.error) return json({ error: p.error }, 400);
  const { host, origin } = p;

  // Quota: 3 distinct sites/day/IP; same-site recheck free. Check-and-
  // reserve runs in a Durable Object (usage.js) — the old KV host array
  // could roll back on stale reads, and KV list() lags ~60s. Reserved
  // before the diagnosis, rolled back on failure, so only successful
  // previews consume quota.
  const ip = request.headers.get("cf-connecting-ip") || "unknown";
  const day = new Date().toISOString().slice(0, 10);
  const ipHash = await sha(ip);
  const session = await readSession(request, env).catch(() => null);
  const reservation = env.WG_KV && !(session && isOwner(session.email))
    ? await reserveFreeHost(env, day, ipHash, host, 3)
    : { ok: true, release: async () => {} };
  if (!reservation.ok)
    return json({ error: "Free preview limit reached for today (3 different sites). Unlock the full report or come back tomorrow." }, 429);

  const r = await runDiagnosis(host, origin);
  if (r.error) {
    await reservation.release().catch(() => {});
    return json({ error: r.error }, r.status || 502);
  }
  const runId = crypto.randomUUID();
  if (env.WG_KV) {
    await env.WG_KV.put(`run:${runId}`, JSON.stringify(r), { expirationTtl: 2592000 });
  }
  const top = r.issues[0] || null;
  return json({
    runId, host, score: r.score, coverage: r.coverage,
    demandCeiling: r.demandCeiling, monetizationCeiling: r.monetizationCeiling,
    ceiling: r.ceiling, verdict: r.verdict, roles: r.roles, probed: r.probed,
    paidPathDetected: r.paidPathDetected, fresh: true, checkedAt: r.at,
    totalIssues: r.issues.length,
    // Free preview: top problem with its basis tag and a short evidence
    // snippet; every other issue stays locked server-side.
    topProblem: top
      ? { title: top.title, basis: top.basis, role: top.role, evidence: top.evidence.slice(0, 280) }
      : { title: "No structural problems found in public signals", basis: "measured", role: "strategist", evidence: "Public checks passed; demand data is not part of the free preview." },
    quips: ["Ceiling checked.", "Indexing checked.", "First screen checked.", "Money path checked.", "Costs checked.", "Verdict ready."],
  });
}
async function sha(s) { const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s)); return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, "0")).join("").slice(0, 24); }
function json(o, status = 200) { return new Response(JSON.stringify(o), { status, headers: { "content-type": "application/json" } }); }
