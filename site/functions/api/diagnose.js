// Free preview: score, coverage, ceiling label, verdict and Top-1
// problem only. Full evidence stays in KV until a paid report unlocks it.
import { parseSiteUrl, runDiagnosis } from "../_lib/diagnose-core.js";

export async function onRequestPost({ request, env }) {
  let body; try { body = await request.json(); } catch { return json({ error: "Bad request" }, 400); }
  const p = parseSiteUrl(body.url);
  if (p.error) return json({ error: p.error }, 400);
  const { host, origin } = p;

  // Quota: 3 distinct sites/day/IP; same-site recheck free.
  const ip = request.headers.get("cf-connecting-ip") || "unknown";
  const day = new Date().toISOString().slice(0, 10);
  const qkey = `quota:${day}:${await sha(ip)}`;
  let seen = [];
  if (env.WG_KV) { try { seen = JSON.parse((await env.WG_KV.get(qkey)) || "[]"); } catch {} }
  if (!seen.includes(host) && seen.length >= 3)
    return json({ error: "Free preview limit reached for today (3 different sites). Unlock the full report or come back tomorrow." }, 429);

  const r = await runDiagnosis(host, origin);
  if (r.error) return json({ error: r.error }, r.status || 502);
  const runId = crypto.randomUUID();
  if (env.WG_KV) {
    if (!seen.includes(host)) { seen.push(host); await env.WG_KV.put(qkey, JSON.stringify(seen), { expirationTtl: 172800 }); }
    await env.WG_KV.put(`run:${runId}`, JSON.stringify(r), { expirationTtl: 2592000 });
  }
  return json({
    runId, host, score: r.score, coverage: r.coverage, ceiling: r.ceiling, verdict: r.verdict,
    totalIssues: r.issues.length,
    topProblem: r.issues.length ? r.issues[0].title : "No structural problems found in public signals",
    quips: ["Ceiling checked.", "Indexing checked.", "First screen checked.", "Money path checked.", "Costs checked.", "Verdict ready."],
  });
}
async function sha(s) { const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s)); return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, "0")).join("").slice(0, 24); }
function json(o, status = 200) { return new Response(JSON.stringify(o), { status, headers: { "content-type": "application/json" } }); }
