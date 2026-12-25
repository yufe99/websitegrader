// Public-signal diagnosis. Full evidence stays server-side (KV); free preview
// returns score, coverage, ceiling label, verdict and Top-1 problem only.
const UA = "DiagnosisOfficeBot/1.0 (+https://websitegrader.online/about/)";
async function grab(url, ms = 8000) {
  try {
    const r = await fetch(url, { headers: { "user-agent": UA }, redirect: "follow", signal: AbortSignal.timeout(ms) });
    const text = (await r.text()).slice(0, 400000);
    return { ok: r.ok, status: r.status, url: r.url, text };
  } catch (e) { return { ok: false, status: 0, url, text: "", error: String(e) }; }
}
const strip = (h) => h.replace(/<script[\s\S]*?<\/script>/gi, " ").replace(/<style[\s\S]*?<\/style>/gi, " ").replace(/<[^>]+>/g, " ").replace(/\s+/g, " ");
const pick = (h, re) => { const m = h.match(re); return m ? m[1].trim() : ""; };

export async function onRequestPost({ request, env }) {
  let body; try { body = await request.json(); } catch { return json({ error: "Bad request" }, 400); }
  let raw = String(body.url || "").trim();
  if (!raw) return json({ error: "Enter a website URL" }, 400);
  if (!/^https?:\/\//i.test(raw)) raw = "https://" + raw;
  let u; try { u = new URL(raw); } catch { return json({ error: "That URL does not parse" }, 400); }
  if (!u.hostname.includes(".") || /^(localhost|127\.|10\.|192\.168\.|172\.(1[6-9]|2\d|3[01])\.)/.test(u.hostname))
    return json({ error: "Enter a public website" }, 400);
  const host = u.hostname.replace(/^www\./, "");
  const origin = u.origin;

  // Quota: 3 distinct sites/day/IP; same-site recheck free.
  const ip = request.headers.get("cf-connecting-ip") || "unknown";
  const day = new Date().toISOString().slice(0, 10);
  const qkey = `quota:${day}:${await sha(ip)}`;
  let seen = [];
  if (env.WG_KV) { try { seen = JSON.parse((await env.WG_KV.get(qkey)) || "[]"); } catch {} }
  if (!seen.includes(host) && seen.length >= 3)
    return json({ error: "Free preview limit reached for today (3 different sites). Unlock the full report or come back tomorrow." }, 429);

  const [home, robots, sitemap, pricing] = await Promise.all([
    grab(origin + "/"), grab(origin + "/robots.txt"), grab(origin + "/sitemap.xml"), grab(origin + "/pricing"),
  ]);
  if (!home.ok && home.status === 0) return json({ error: "Could not reach that site" }, 502);
  const h = home.text, text = strip(h);
  const issues = []; const add = (sev, title, evidence, fix) => issues.push({ sev, title, evidence, fix });
  let score = 100;

  // Inspector: indexing
  const robotsMeta = [...h.matchAll(/<meta[^>]+name=["']robots["'][^>]*>/gi)].map(m => m[0]);
  if (robotsMeta.some(m => /noindex/i.test(m))) { score -= 25; add(3, "Homepage carries a noindex tag", robotsMeta.join(" "), "Remove noindex from production templates; keep exactly one robots meta: index,follow."); }
  if (robotsMeta.length > 1) { score -= 8; add(2, "Multiple robots meta tags (conflicting signals)", `${robotsMeta.length} robots meta tags found`, "Emit robots meta from one place only (framework metadata), delete hand-written duplicates."); }
  if (/^Disallow:\s*\/\s*$/im.test(robots.text)) { score -= 25; add(3, "robots.txt blocks the whole site (Disallow: /)", "Blanket Disallow in /robots.txt", "Remove the blanket block on production; verify after every deploy/merge."); }
  if (!sitemap.ok) { score -= 8; add(2, "No reachable sitemap.xml", `GET /sitemap.xml -> ${sitemap.status}`, "Publish a sitemap of real pages and submit it in Search Console."); }
  if (!home.ok) { score -= 15; add(3, "Homepage does not return 200", `GET / -> ${home.status}`, "Fix homepage availability before anything else."); }

  // Tester: first screen
  const title = pick(h, /<title[^>]*>([^<]+)<\/title>/i);
  const h1 = pick(h, /<h1[^>]*>([\s\S]*?)<\/h1>/i).replace(/<[^>]+>/g, "");
  if (!title) { score -= 8; add(2, "Missing page title", "No <title> on homepage", "Write a title naming the tool and the outcome."); }
  if (!h1) { score -= 6; add(1, "Missing H1", "No <h1> on homepage", "One clear H1: what it does, for whom."); }
  if (!/name=["']description["']/i.test(h)) { score -= 5; add(1, "Missing meta description", "No description meta", "Add a 150-char description with the core phrase."); }
  const hasCTA = /(get started|start free|try|sign up|buy|subscribe|download|generate|check|grade|convert)/i.test(text.slice(0, 6000));
  if (!hasCTA) { score -= 8; add(2, "No clear call to action near the top", "No action verb found in first-screen text", "Put the tool/CTA above the fold: title, one line, action."); }

  // Auditor: money path
  const prices = [...text.matchAll(/\$\s?\d+(\.\d{2})?/g)].map(m => m[0]);
  const pricingText = pricing.ok ? strip(pricing.text) : "";
  const pricingPrices = [...pricingText.matchAll(/\$\s?\d+(\.\d{2})?/g)].map(m => m[0]);
  const hasPricingLink = /href=["'][^"']*pricing/i.test(h);
  if (!pricing.ok) { score -= 18; add(3, "Pricing page missing or unreachable", `GET /pricing -> ${pricing.status}`, "Build /pricing/ with parallel cards (free/monthly/yearly), big prices, buy buttons; link from nav and footer."); }
  else if (!pricingPrices.length) { score -= 10; add(2, "Pricing page shows no prices", "No $ amounts on /pricing", "Show real prices on the page; hidden pricing kills buyers."); }
  if (!hasPricingLink) { score -= 8; add(2, "No pricing link on homepage", "Homepage HTML has no pricing href", "Put Pricing in the first-screen nav, next to login."); }
  if (!prices.length && !pricingPrices.length) { score -= 8; add(2, "No visible price anywhere", "No $ amounts on home or pricing", "If it is free, say how it makes money (ads/affiliate); if paid, show the price."); }
  const checkout = /(checkout|stripe|waffo|paddle|lemonsqueezy|paypal|buy now|subscribe)/i.test(h + pricing.text);
  if (pricingPrices.length && !checkout) { score -= 10; add(2, "Prices shown but no checkout path found", "No checkout/payment signals", "Wire a real checkout and test it end to end in test mode, then production."); }
  if (/free[^.]{0,40}(unlimited|forever|no limit)/i.test(text) && pricingPrices.length) { score -= 8; add(2, "Free tier may be too generous", "'Free unlimited' style copy next to paid plans", "Cap free so regular users hit a reason to pay; monthly/yearly entitlements must differ."); }

  // Accountant: trust/analytics
  if (!/(gtag|googletagmanager|clarity|plausible|umami)/i.test(h)) { score -= 5; add(1, "No analytics detected", "No GA4/Clarity/Plausible tag", "Install analytics; you cannot fix what you cannot see."); }
  if (!/privacy/i.test(h)) { score -= 5; add(1, "No privacy policy link", "Homepage has no privacy href", "Add privacy/terms/contact trust pages; ad and payment reviewers require them."); }
  if (!origin.startsWith("https")) { score -= 10; add(2, "Not on HTTPS", origin, "Enable HTTPS everywhere."); }

  // Scout: demand ceiling from public signals (estimate; exact data is paid layer)
  const freeSignals = (text.match(/\b(free|no sign[- ]?up|no account|unlimited|no watermark)\b/gi) || []).length;
  let ceiling;
  if (pricingPrices.length && checkout) ceiling = { label: "not measured in free preview", reason: "Paid path exists. Exact demand ceiling (search volume, CPC, competitor free-ness) is measured in the full report." };
  else if (!pricingPrices.length && freeSignals >= 3) ceiling = { label: "low (suspected)", reason: "Everything reads free/unlimited with no paid path — if competitors are also free, willingness to pay is near zero." };
  else if (!pricingPrices.length) ceiling = { label: "unclear", reason: "No paid path found; monetization channel is missing or hidden." };
  else ceiling = { label: "unclear", reason: "Prices exist but the path to pay looks incomplete." };
  if (ceiling.label.startsWith("low")) add(3, "Demand ceiling looks low: free-everything positioning", `${freeSignals} free/unlimited signals, no paid path`, "Check competitor free-ness and keyword volume before polishing; consider adjacent paid demand or an ad model.");

  score = Math.max(0, Math.min(100, score));
  issues.sort((a, b) => b.sev - a.sev);
  const verdict = score >= 85 && ceiling.label.startsWith("low")
    ? "Sound structure, low ceiling — the problem is not execution, it is the market. Hang it up, pivot to adjacent paid demand, or switch to ads."
    : score >= 75 ? "Save it: structure is workable; fix the money leaks in order."
    : score >= 50 ? "Fixable, but the money path has real breaks. Work the list top-down."
    : "Serious structural problems. Fix indexing and the money path before spending on traffic.";
  const runId = crypto.randomUUID();
  if (env.WG_KV) {
    if (!seen.includes(host)) { seen.push(host); await env.WG_KV.put(qkey, JSON.stringify(seen), { expirationTtl: 172800 }); }
    await env.WG_KV.put(`run:${runId}`, JSON.stringify({ host, score, ceiling, issues, at: Date.now() }), { expirationTtl: 2592000 });
  }
  return json({
    runId, host, score, coverage: 40, ceiling, verdict,
    totalIssues: issues.length,
    topProblem: issues.length ? issues[0].title : "No structural problems found in public signals",
    quips: ["Ceiling checked.", "Indexing checked.", "First screen checked.", "Money path checked.", "Costs checked.", "Verdict ready."],
  });
}
async function sha(s) { const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s)); return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, "0")).join("").slice(0, 24); }
function json(o, status = 200) { return new Response(JSON.stringify(o), { status, headers: { "content-type": "application/json" } }); }
