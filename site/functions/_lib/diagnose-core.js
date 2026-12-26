// Shared public-signal diagnosis core. Full evidence stays server-side;
// callers decide what a free preview vs a paid report may see.
//
// Honesty rules (2026-12-25, from a real-user miss on mbticity.com where a
// paid module existed but was not found):
// - "Not detected" is never "does not exist": every negative finding lists
//   the pages actually probed so the owner can correct us.
// - Every issue carries a role (who found it) and a basis:
//   measured | data-supported | inferred.
// - Demand ceiling and monetization ceiling are judged separately.
// - Public signals are ~40% coverage, so the verdict is provisional
//   ("to verify") — never a final hang-it-up call at this coverage.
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
const pricesIn = (t) => [...t.matchAll(/\$\s?\d+(\.\d{2})?/g)].map(m => m[0]);
const CHECKOUT_RE = /(checkout|stripe|waffo|paddle|lemonsqueezy|paypal|buy now|subscribe|upgrade to pro|go pro)/i;
// Pages probed for a paid path, in order. SPA catch-alls return 200 for
// everything, so a probe only counts as a real page when it carries price
// or checkout signals the homepage shell does not already explain.
const PAID_PATHS = ["/pricing", "/pricing/", "/plans", "/upgrade", "/premium", "/subscribe", "/checkout", "/pro"];

export function parseSiteUrl(rawInput) {
  let raw = String(rawInput || "").trim();
  if (!raw) return { error: "Enter a website URL" };
  if (!/^https?:\/\//i.test(raw)) raw = "https://" + raw;
  let u; try { u = new URL(raw); } catch { return { error: "That URL does not parse" }; }
  if (!u.hostname.includes(".") || /^(localhost|127\.|10\.|192\.168\.|172\.(1[6-9]|2\d|3[01])\.)/.test(u.hostname))
    return { error: "Enter a public website" };
  return { host: u.hostname.replace(/^www\./, ""), origin: u.origin };
}

export async function runDiagnosis(host, origin) {
  const [home, robots, sitemap, ...probes] = await Promise.all([
    grab(origin + "/"), grab(origin + "/robots.txt"), grab(origin + "/sitemap.xml"),
    ...PAID_PATHS.map(p => grab(origin + p, 6000)),
  ]);
  if (!home.ok && home.status === 0) return { error: "Could not reach that site", status: 502 };
  const h = home.text, text = strip(h);
  const issues = [];
  const add = (role, basis, sev, title, evidence, fix) => issues.push({ role, basis, sev, title, evidence, fix });
  // Checks run per role; issue counts must add up to the headline total.
  const checks = { scout: 2, inspector: 5, tester: 4, auditor: 5, accountant: 3, strategist: 1 };
  let score = 100;

  // --- Inspector Bo: indexing ---
  const robotsMeta = [...h.matchAll(/<meta[^>]+name=["']robots["'][^>]*>/gi)].map(m => m[0]);
  if (robotsMeta.some(m => /noindex/i.test(m))) { score -= 25; add("inspector", "measured", 3, "Homepage carries a noindex tag", robotsMeta.join(" "), "Remove noindex from production templates; keep exactly one robots meta: index,follow."); }
  if (robotsMeta.length > 1) { score -= 8; add("inspector", "measured", 2, "Multiple robots meta tags (conflicting signals)", `${robotsMeta.length} robots meta tags found`, "Emit robots meta from one place only (framework metadata), delete hand-written duplicates."); }
  if (/^Disallow:\s*\/\s*$/im.test(robots.text)) { score -= 25; add("inspector", "measured", 3, "robots.txt blocks the whole site (Disallow: /)", "Blanket Disallow in /robots.txt", "Remove the blanket block on production; verify after every deploy/merge."); }
  if (!sitemap.ok) { score -= 8; add("inspector", "measured", 2, "No reachable sitemap.xml", `GET /sitemap.xml -> ${sitemap.status}`, "Publish a sitemap of real pages and submit it in Search Console."); }
  if (!home.ok) { score -= 15; add("inspector", "measured", 3, "Homepage does not return 200", `GET / -> ${home.status}`, "Fix homepage availability before anything else."); }
  if (!origin.startsWith("https")) { score -= 10; add("inspector", "measured", 2, "Not on HTTPS", origin, "Enable HTTPS everywhere."); }

  // --- Pip: first screen ---
  const title = pick(h, /<title[^>]*>([^<]+)<\/title>/i);
  const h1 = pick(h, /<h1[^>]*>([\s\S]*?)<\/h1>/i).replace(/<[^>]+>/g, "");
  if (!title) { score -= 8; add("tester", "measured", 2, "Missing page title", "No <title> on homepage", "Write a title naming the tool and the outcome."); }
  if (!h1) { score -= 6; add("tester", "measured", 1, "Missing H1", "No <h1> on homepage", "One clear H1: what it does, for whom."); }
  if (!/name=["']description["']/i.test(h)) { score -= 5; add("tester", "measured", 1, "Missing meta description", "No description meta", "Add a 150-char description with the core phrase."); }
  const hasCTA = /(get started|start free|try|sign up|buy|subscribe|download|generate|check|grade|convert)/i.test(text.slice(0, 6000));
  if (!hasCTA) { score -= 8; add("tester", "inferred", 2, "No clear call to action near the top", "No action verb found in first-screen text (inferred from public HTML; a JS-rendered CTA would not show)", "Put the tool/CTA above the fold: title, one line, action."); }

  // --- Vera: money path, probed across candidate pages ---
  const homePrices = pricesIn(text);
  const probed = PAID_PATHS.map((path, i) => {
    const p = probes[i];
    // Prices may live in script JSON (SPA pricing data), so scan raw HTML.
    const pPrices = p.ok ? pricesIn(p.text) : [];
    const shell = p.ok && pick(p.text, /<title[^>]*>([^<]+)<\/title>/i) === title
      && Math.abs(p.text.length - h.length) < Math.max(200, h.length * 0.02);
    const pCheckout = CHECKOUT_RE.test(p.text);
    // A 200 with no price/checkout signal is treated as "no signal", not as
    // a real pricing page — SPA shells answer 200 for every path.
    return { path, status: p.status, prices: pPrices, checkout: pCheckout, shell, signal: p.ok && !shell && (pPrices.length > 0 || pCheckout) };
  });
  const paidPage = probed.find(p => p.signal) || null;
  const anyPrices = [...homePrices, ...probed.flatMap(p => p.prices)];
  const checkout = CHECKOUT_RE.test(h) || probed.some(p => p.checkout);
  const hasPricingLink = /href=["'][^"']*(pricing|plans|upgrade|premium)/i.test(h);
  const probedList = probed.map(p => `${p.path} -> ${p.status}${p.shell ? " (same shell as homepage)" : ""}${p.signal ? ` (price/checkout signal${p.prices.length ? ": " + [...new Set(p.prices)].slice(0, 3).join(", ") : ""})` : " (no price/checkout signal)"}`).join("; ");
  const paidPathDetected = Boolean(paidPage || (homePrices.length && checkout));

  if (!paidPage && !homePrices.length) {
    score -= 18;
    add("auditor", "inferred", 3, "No paid path detected (inferred — not proof none exists)",
      `Probed: ${probedList}. Homepage shows no $ amounts either. A paywall behind login or JS rendering would not show in public HTML — if you do charge, this finding is wrong and the probe list shows why we missed it.`,
      "If you charge: link Pricing in the first-screen nav and show real prices on a public page. If you don't: that is the leak to fix first.");
  } else if (paidPage && !paidPage.prices.length && !homePrices.length) {
    score -= 10;
    add("auditor", "inferred", 2, "Paid page found but no prices detected (inferred)",
      `Signal on ${paidPage.path}, but no $ amounts in public HTML. Probed: ${probedList}.`,
      "Show real prices on the page; hidden pricing kills buyers.");
  }
  if (!hasPricingLink) { score -= 8; add("auditor", "measured", 2, "No pricing link on homepage", "Homepage HTML has no pricing/plans/upgrade href", "Put Pricing in the first-screen nav, next to login."); }
  if (anyPrices.length && !checkout) {
    score -= 10;
    add("auditor", "inferred", 2, "Prices shown but no checkout path detected (inferred)",
      `Prices seen (${[...new Set(anyPrices)].slice(0, 3).join(", ")}), no checkout/payment signals on home or probed pages: ${probedList}.`,
      "Wire a real checkout and test it end to end in test mode, then production.");
  }

  // --- Old Chen: free exposure & trust basics ---
  if (/free[^.]{0,40}(unlimited|forever|no limit)/i.test(text) && anyPrices.length) { score -= 8; add("accountant", "data-supported", 2, "Free tier may be too generous", "'Free unlimited' style copy next to paid plans", "Cap free so regular users hit a reason to pay; monthly/yearly entitlements must differ."); }
  if (!/(gtag|googletagmanager|clarity|plausible|umami)/i.test(h)) { score -= 5; add("accountant", "inferred", 1, "No analytics detected (inferred)", "No GA4/Clarity/Plausible tag in homepage HTML", "Install analytics; you cannot fix what you cannot see."); }
  if (!/privacy/i.test(h)) { score -= 5; add("accountant", "measured", 1, "No privacy policy link", "Homepage has no privacy href", "Add privacy/terms/contact trust pages; ad and payment reviewers require them."); }

  // --- Maya: demand ceiling (separate from monetization ceiling) ---
  const freeSignals = (text.match(/\b(free|no sign[- ]?up|no account|unlimited|no watermark)\b/gi) || []).length;
  const demandCeiling = !paidPathDetected && freeSignals >= 3
    ? { label: "low (suspected, to verify)", basis: "inferred", reason: "Everything reads free/unlimited and no paid path was detected. That suggests — does not prove — weak willingness to pay. Search volume, CPC and competitor free-ness are not measured in the free preview." }
    : { label: "not measured in free preview", basis: "inferred", reason: "Exact demand ceiling (search volume, CPC, competitor free-ness) needs demand data; public structure alone cannot call it." };
  if (demandCeiling.label.startsWith("low"))
    add("scout", "inferred", 3, "Demand ceiling looks low: free-everything positioning (inferred)",
      `${freeSignals} free/unlimited signals, no paid path detected on probed pages (${PAID_PATHS.join(", ")})`,
      "Check competitor free-ness and keyword volume before polishing; consider adjacent paid demand or an ad model.");

  // --- Vera again: monetization ceiling, judged on its own ---
  const monetizationCeiling = paidPathDetected
    ? { label: "paid path detected", basis: "measured", reason: `Prices/checkout found${paidPage ? ` on ${paidPage.path}` : " on homepage"} (${[...new Set(anyPrices)].slice(0, 3).join(", ") || "checkout signal"}). Whether it converts is not measured here.` }
    : anyPrices.length
      ? { label: "prices without a detected checkout", basis: "inferred", reason: `Prices are visible but no checkout was detected. Probed: ${probedList}.` }
      : { label: "no paid path detected (inferred)", basis: "inferred", reason: `No prices or checkout found on home or probed pages (${PAID_PATHS.join(", ")}). Behind-login or JS-rendered paywalls are invisible to public checks — correct us if you charge.` };

  score = Math.max(0, Math.min(100, score));
  issues.sort((a, b) => b.sev - a.sev);
  const coverage = 40;
  // Low coverage = provisional verdict. No save/hang final call, no
  // hang-it-up recommendation, until demand data verifies it.
  const leaning = issues.length === 0
    ? "no blockers found in public signals — the structure is clean as far as public checks can see; whether it makes money now depends on demand and conversion, which this preview does not measure"
    : score >= 85 && demandCeiling.label.startsWith("low")
    ? "structure looks sound but the ceiling may be the problem — verify demand data before deciding to hang it up, pivot, or switch to ads"
    : score >= 75 ? "structure is workable; fix the money leaks in order"
    : score >= 50 ? "fixable, but the money path has real breaks — work the list top-down"
    : "serious structural problems — fix indexing and the money path before spending on traffic";
  const verdict = `Provisional (to verify — ${coverage}% coverage, public signals only): ${leaning}.`;

  const roles = Object.keys(checks).map(id => ({
    id, checks: checks[id], issues: issues.filter(i => i.role === id).length,
  }));
  return {
    host, score, coverage,
    demandCeiling, monetizationCeiling,
    ceiling: demandCeiling, // back-compat for older report renders
    probed: probed.map(({ path, status, signal, shell, prices }) => ({ path, status, signal, shell: Boolean(shell), prices: [...new Set(prices)].slice(0, 3) })),
    paidPathDetected, roles, verdict, issues, at: Date.now(),
  };
}
