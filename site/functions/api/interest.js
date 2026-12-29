export async function onRequestPost({ request, env }) {
  let b; try { b = await request.json(); } catch { return new Response("{}", { status: 400 }); }
  const tier = ["single", "guard", "guard-plus", "notify"].includes(b.tier) ? b.tier : "unknown";
  const email = String(b.email || "").slice(0, 200);
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return new Response(JSON.stringify({ error: "bad email" }), { status: 400, headers: { "content-type": "application/json" } });
  if (env.WG_KV) await env.WG_KV.put(`interest:${tier}:${Date.now()}`, JSON.stringify({ tier, email, at: new Date().toISOString() }));
  return new Response(JSON.stringify({ ok: true }), { headers: { "content-type": "application/json" } });
}
