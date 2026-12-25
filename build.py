#!/usr/bin/env python3
import os, json, textwrap
ROOT=os.path.expanduser("~/workspace/websitegrader/site")
BASE="https://websitegrader.online"
def w(path,content):
    p=os.path.join(ROOT,path); os.makedirs(os.path.dirname(p),exist_ok=True)
    open(p,"w").write(content); print(path,len(content))

CSS=""":root{--bg:#0d1512;--panel:#16211b;--panel2:#1c2a21;--ink:#eef7f1;--mut:#a7bcae;--acc:#37d67a;--acc2:#ffd166;--bad:#ff7a7a;--line:#2a3d31}
*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--bg);color:var(--ink);line-height:1.65}
a{color:var(--acc)}header{position:sticky;top:0;background:rgba(13,21,18,.94);border-bottom:1px solid var(--line);z-index:10}
.nav{max-width:1120px;margin:auto;display:flex;gap:20px;align-items:center;padding:14px 20px;flex-wrap:wrap}
.logo{font-weight:800;color:var(--ink);text-decoration:none;font-size:19px}.logo span{color:var(--acc)}
.nav a{color:var(--mut);text-decoration:none;font-size:15px}.nav a:hover{color:var(--ink)}.sp{flex:1}
main{max-width:1120px;margin:auto;padding:36px 20px 70px}h1{font-size:clamp(30px,5vw,52px);line-height:1.12;margin:.2em 0}h2{margin-top:1.6em}h3{margin-bottom:.3em}
.lede{font-size:19px;color:var(--mut);max-width:760px}.card{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:22px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.tool{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:24px;margin:26px 0}
.tool form{display:flex;gap:10px;flex-wrap:wrap}.tool input{flex:1;min-width:240px;padding:14px 16px;border-radius:12px;border:1px solid var(--line);background:#0a100d;color:var(--ink);font-size:16px}
.btn{background:var(--acc);color:#06230f;border:0;padding:14px 22px;border-radius:12px;font-weight:800;cursor:pointer;font-size:16px;text-decoration:none;display:inline-block}
.btn.ghost{background:transparent;color:var(--acc);border:1px solid var(--acc)}
.office{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:20px 0}
.worker{background:var(--panel2);border:1px solid var(--line);border-radius:14px;padding:14px;text-align:center;position:relative}
.worker .face{font-size:34px;line-height:1}.worker b{display:block;margin-top:6px}.worker small{color:var(--mut)}
.bubble{min-height:44px;font-size:13px;color:var(--acc2);margin-top:8px}
.worker.working{animation:bob .5s infinite alternate;border-color:var(--acc)}
.worker.done{border-color:var(--acc)}.worker.done:after{content:"✓";position:absolute;top:8px;right:10px;color:var(--acc);font-weight:900}
@keyframes bob{from{transform:translateY(0)}to{transform:translateY(-5px)}}
.score{font-size:64px;font-weight:900;color:var(--acc)}.lock{background:#0a100d;border:1px dashed var(--line);border-radius:14px;padding:18px;margin-top:14px}
.price{font-size:42px;font-weight:900}.best{outline:2px solid var(--acc);position:relative}.badge{position:absolute;top:-12px;right:16px;background:var(--acc);color:#06230f;padding:2px 10px;border-radius:99px;font-weight:800;font-size:13px}
footer{border-top:1px solid var(--line);color:var(--mut)}footer .nav a{font-size:14px}
table{border-collapse:collapse;width:100%}td,th{border:1px solid var(--line);padding:9px;text-align:left}
.note{color:var(--mut);font-size:14px}.tag{display:inline-block;background:var(--panel2);border:1px solid var(--line);padding:2px 10px;border-radius:99px;font-size:13px;color:var(--mut)}
"""

JS="""
const workers=[["Maya","Demand Scout","🔭","Checking if anyone searches for this…"],["Bo","Index Inspector","🕵️","Crawling robots & sitemap…"],["Pip","First-Screen Tester","📱","Can a visitor act in 5 seconds?"],["Vera","Monetization Auditor","🧮","Where does the money leak?"],["Old Chen","Cost Accountant","🧾","Free tier too generous?"],["Ada","Portfolio Strategist","🗺️","Save, cut, or pivot?"]];
const office=document.getElementById('office');
if(office){office.innerHTML=workers.map((w,i)=>`<div class="worker" id="w${i}"><div class="face">${w[2]}</div><b>${w[0]}</b><small>${w[1]}</small><div class="bubble"></div></div>`).join('')}
async function runDiag(e){e.preventDefault();const url=document.getElementById('url').value.trim();const out=document.getElementById('result');out.innerHTML='<p>Office is on it…</p>';
workers.forEach((w,i)=>{const el=document.getElementById('w'+i);el.className='worker working';el.querySelector('.bubble').textContent=w[3]});
try{const r=await fetch('/api/diagnose',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({url})});const d=await r.json();
workers.forEach((w,i)=>{const el=document.getElementById('w'+i);el.className='worker done';el.querySelector('.bubble').textContent=d.quips&&d.quips[i]?d.quips[i]:'Done.'});
lastRun={runId:d.runId,host:d.host};if(!r.ok){out.innerHTML=`<div class="lock"><b>${d.error||'Could not diagnose that site.'}</b><p class="note">Free preview: 3 different sites per day. Rechecking the same site is free.</p></div>`;return}
out.innerHTML=`<div class="card"><div class="score">${d.score}<small style="font-size:22px;color:var(--mut)">/100 structure</small></div>
<p><span class="tag">Coverage ${d.coverage}% (public signals)</span> <span class="tag">Demand ceiling: ${d.ceiling.label}</span></p>
<p>${d.ceiling.reason}</p><p><b>Verdict:</b> ${d.verdict}</p>
<p><b>Top problem:</b> ${d.topProblem}</p>
<div class="lock"><b>${d.totalIssues-1>0?d.totalIssues-1+' more issues locked':'Full evidence locked'}</b>
<p class="note">The full report includes every issue with evidence, fix work orders you can paste to your AI, and competitor ceiling data. Free checks only public structure; paid reports use demand data.</p>
<p><button class="btn" onclick="checkout('single')">Unlock full report — $4.90</button> <button class="btn ghost" onclick="checkout('guard')">Become a Guard — $9/mo</button></p></div></div>`;
}catch(err){out.innerHTML='<p>Network error. Try again.</p>'}}
const f=document.getElementById('diagform');if(f)f.addEventListener('submit',runDiag);
let lastRun=null;
async function checkout(tier){const email=prompt('Email for your report access:');if(!email)return;
const payload={tier,email};if(lastRun){payload.runId=lastRun.runId;payload.url=lastRun.host}
else if(tier==='single'){const u=prompt('Which site is this report for?');if(!u)return;payload.url=u}
try{const r=await fetch('/api/checkout',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(payload)});const d=await r.json();
if(!r.ok){alert(d.error==='store_not_ready'||d.error==='test_mode_owner_only'?'Checkout is opening very soon — email hello@websitegrader.online and we will notify you.':(d.hint||d.error||'Checkout failed.'));return}
localStorage.setItem('wg_order',JSON.stringify({order_id:d.order_id,access_token:d.access_token,tier:d.tier}));
location.href=d.checkout_url}catch(e){alert('Network error. Try again.')}}
function esc(x){return String(x??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
async function loadReport(){const el=document.getElementById('report');if(!el)return;
let saved=null;try{saved=JSON.parse(localStorage.getItem('wg_order')||'null')}catch(e){}
const frag=new URLSearchParams(location.hash.slice(1));
if(frag.get('order_id')&&frag.get('access_token')){saved={order_id:frag.get('order_id'),access_token:frag.get('access_token')};localStorage.setItem('wg_order',JSON.stringify(saved))}
if(!saved){el.innerHTML='<div class="lock"><b>No report access in this browser.</b><p class="note">Reports unlock in the browser you paid from. Lost access? Email hello@websitegrader.online with your payment email.</p><p><a class="btn" href="/pricing/">See pricing</a></p></div>';return}
el.innerHTML='<p>Checking payment…</p>';
for(let i=0;i<12;i++){try{const r=await fetch('/api/report?order_id='+encodeURIComponent(saved.order_id)+'&access_token='+encodeURIComponent(saved.access_token));const d=await r.json();
if(d.paid&&d.report){renderReport(el,d,saved);return}
if(d.paid&&d.expired){el.innerHTML='<div class="lock"><b>This report access has expired.</b><p><a class="btn" href="/pricing/">Become a Guard</a></p></div>';return}
if(!r.ok){el.innerHTML='<div class="lock"><b>Access link not recognized.</b><p class="note">Email hello@websitegrader.online with your payment email.</p></div>';return}
el.innerHTML='<p>Payment received check '+(i+1)+'… if you just paid, this can take a few seconds.</p>';
}catch(e){}
await new Promise(res=>setTimeout(res,2500))}
el.innerHTML='<div class="lock"><b>Payment not confirmed yet.</b><p class="note">If you completed checkout, wait a minute and reload. Still stuck? Email hello@websitegrader.online.</p></div>'}
function renderReport(el,d,saved){const rep=d.report;const link=location.origin+'/report/#order_id='+saved.order_id+'&access_token='+saved.access_token;
const meta=d.tier==='single'?('Rechecks left: '+d.rechecks_left+' · access until '+new Date(d.expires_at).toLocaleDateString()):('Sites: '+(d.sites||[]).join(', ')+' ('+(d.sites||[]).length+'/'+d.site_cap+') · unlimited rechecks · renews monthly');
el.innerHTML='<div class="card"><div class="score">'+rep.score+'<small style="font-size:22px;color:var(--mut)">/100 structure</small></div>'
+'<p><span class="tag">'+esc(d.tier)+'</span> <span class="tag">Coverage '+rep.coverage+'%</span> <span class="tag">Demand ceiling: '+esc(rep.ceiling.label)+'</span></p>'
+'<p>'+esc(rep.ceiling.reason)+'</p><p><b>Verdict:</b> '+esc(rep.verdict)+'</p><p class="note">'+esc(meta)+'</p>'
+'<p class="note">Bookmark your access link: <a href="'+link+'">'+link+'</a></p>'
+'<form id="recheckform"><input id="recheckurl" type="text" placeholder="yoursite.com" value="'+esc(rep.host||'')+'" aria-label="Site to recheck"> <button class="btn" type="submit">Recheck</button></form><div id="recheckmsg"></div></div>'
+'<h2>Full evidence & fix work orders ('+rep.issues.length+')</h2>'
+(rep.issues.length?rep.issues.map((it,i)=>'<div class="card" style="margin:12px 0"><h3>'+(i+1)+'. '+esc(it.title)+' <span class="tag">severity '+it.sev+'/3</span></h3><p><b>Evidence:</b> '+esc(it.evidence)+'</p><p><b>Work order:</b> '+esc(it.fix)+'</p></div>').join(''):'<p>No structural problems found in public signals.</p>');
document.getElementById('recheckform').addEventListener('submit',async(e)=>{e.preventDefault();const m=document.getElementById('recheckmsg');m.textContent='Rechecking…';
try{const r=await fetch('/api/recheck',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({order_id:saved.order_id,access_token:saved.access_token,url:document.getElementById('recheckurl').value})});const nd=await r.json();
if(!r.ok){m.textContent=nd.error==='site_cap_reached'?'Site cap reached for your plan.':nd.error==='rechecks_exhausted'?'Both rechecks used. Become a Guard for unlimited rechecks.':nd.error==='single_site_only'?'This report covers '+nd.host+' only.':(nd.error||'Recheck failed.');return}
renderReport(el,nd,saved)}catch(err){m.textContent='Network error.'}})}
loadReport();
"""

def page(title,desc,path,body,lang="en",extra=""):
    canon=BASE+path
    alt='<link rel="alternate" hreflang="en" href="'+BASE+'/"><link rel="alternate" hreflang="zh-CN" href="'+BASE+'/zh/"><link rel="alternate" hreflang="x-default" href="'+BASE+'/">'
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canon}">{alt}
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{canon}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/style.css">{extra}
<!-- GA4/Clarity placeholders: insert measurement IDs when issued -->
</head><body><header><nav class="nav"><a class="logo" href="/">Diagnosis<span>Office</span></a>
<a href="/website-health-check/">Health Check</a><a href="/website-checker/">Checker</a><a href="/blog/">Blog</a><a href="/pricing/">Pricing</a><span class="sp"></span>
<a href="/">EN</a><a href="/zh/">中文</a><a class="btn" style="padding:9px 16px" href="/#tool">Grade my site</a></nav></header>
<main>{body}</main><footer><nav class="nav"><span>© 2026 Diagnosis Office</span><a href="/about/">About</a><a href="/contact/">Contact</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><a href="/pricing/">Pricing</a><span>hello@websitegrader.online</span></nav></footer>
<script src="/assets/app.js" defer></script></body></html>"""

TOOL="""<section class="tool" id="tool"><h2 style="margin-top:0">Grade your site — free preview</h2>
<p class="note">3 different sites per day, no sign-in. Rechecking the same site is free. You get the structure score, demand-ceiling verdict and the top problem. Full evidence and fix work orders are in the paid report.</p>
<form id="diagform"><input id="url" type="text" placeholder="yoursite.com" required aria-label="Website URL"><button class="btn" type="submit">Run diagnosis</button></form>
<div class="office" id="office"></div><div id="result"></div></section>"""

PRICING_CARDS="""<div class="grid">
<div class="card"><h3>Free preview</h3><div class="price">$0</div><p>3 different sites/day. Structure score, demand-ceiling verdict, top problem. No sign-in.</p><a class="btn ghost" href="/#tool">Try free</a></div>
<div class="card"><h3>Single-site full report</h3><div class="price">$4.90</div><p>One-time. 1 site, full evidence + fix work orders, 2 rechecks within 30 days.</p><button class="btn" onclick="checkout('single')">Unlock full report</button><p class="note">Secure checkout by Waffo. Report unlocks in your browser right after payment.</p></div>
<div class="card"><h3>Guard</h3><div class="price">$9<small>/mo</small></div><p>Up to 5 sites, unlimited rechecks, regression alerts (pricing page, robots, checkout), monthly review. Cancel anytime.</p><button class="btn" onclick="checkout('guard')">Become a Guard</button><p class="note">Secure checkout by Waffo. Auto-renews monthly; cancel anytime by email.</p></div>
<div class="card best"><span class="badge">Best value</span><h3>Guard Plus</h3><div class="price">$19<small>/mo</small></div><p>Up to 20 sites, unlimited rechecks, regression alerts, monthly portfolio review. Cancel anytime.</p><button class="btn" onclick="checkout('guard-plus')">Become a Guard Plus</button><p class="note">Secure checkout by Waffo. Auto-renews monthly; cancel anytime by email.</p></div>
</div><p class="note">Free checks use public structure signals only. Paid reports add demand data (search volume, CPC, competitor ceiling). We diagnose and write the work orders; your AI or developer applies the fixes. We never promise revenue — only verifiable intermediate metrics.</p>"""

schema='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"SoftwareApplication","name":"Diagnosis Office","applicationCategory":"BusinessApplication","operatingSystem":"Web","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"description":"Website grader that diagnoses why a site is not making money: structure score, demand ceiling, monetization leaks."})+'</script>'

home=f"""<p class="tag">Website grader tool · by Diagnosis Office</p>
<h1>Your site scores fine.<br>Why isn't it making money?</h1>
<p class="lede">Most graders check speed and SEO tags. Our office checks the money path: demand ceiling, pricing structure, checkout leaks, indexing blocks — and tells you save, cut, or pivot.</p>
{TOOL}
<h2>Three diseases we see every week</h2><div class="grid">
<div class="card"><h3>90+ score, $0 revenue</h3><p>Structure is fine; the keyword ceiling is too low or every competitor is free. Fixing pages won't help.</p></div>
<div class="card"><h3>Traffic, no channel</h3><p>Visitors arrive but there's no pricing page, no checkout, no ad slot — or the free tier satisfies everyone.</p></div>
<div class="card"><h3>Silent blocks</h3><p>Robots + noindex double signals, pricing page 404, checkout in test mode. Invisible until someone checks.</p></div></div>
<h2>How it works</h2><p>Six specialists inspect public signals: homepage, robots.txt, sitemap, pricing page, checkout path and competitor free-ness. Every conclusion is tagged measured, data-supported, or inferred — with coverage shown. No fake-precision scores.</p>
<h2>Pricing</h2>{PRICING_CARDS}
<h2>From the blog</h2><ul><li><a href="/blog/ranked-first-making-zero/">Ranked #1 on Google, still making $0</a></li><li><a href="/blog/robots-noindex-silent-killer/">Robots + noindex: the silent traffic killer</a></li><li><a href="/blog/pricing-page-404/">Your pricing page is a 404</a></li></ul>"""
bing_verify='<meta name="msvalidate.01" content="DDB4E61211A724B16B5916B58B772F27" />'
w("index.html",page("Website Grader Tool — Why Isn't Your Site Making Money? | Diagnosis Office","Grade your website's money path: structure score, demand-ceiling verdict, monetization leaks and fix work orders. Free preview, 3 sites/day.","/",home,extra=bing_verify+schema))

def toolpage(slug,title,desc,h1,intro,bullets):
    body=f"<h1>{h1}</h1><p class='lede'>{intro}</p>{TOOL}<h2>What we check</h2><ul>{''.join('<li>'+b+'</li>' for b in bullets)}</ul><p>See <a href='/pricing/'>pricing</a> for full reports and Guard monitoring, or read the <a href='/blog/'>diagnosis blog</a>.</p>"
    w(slug+"/index.html",page(title,desc,"/"+slug+"/",body,extra=schema))

toolpage("website-health-check","Website Health Check — 12 Money-Path Checks | Diagnosis Office","Free website health check focused on revenue: indexing, pricing, checkout, demand ceiling and free-tier leaks.","Website health check, money edition","A health check that goes beyond speed: can Google index you, can visitors pay you, and is the market big enough to matter?",["Indexing signals: robots.txt, noindex, sitemap reachability","Money path: pricing page, visible prices, checkout links","Demand ceiling: are competitors all free and unlimited?","First screen: can a visitor act within five seconds?","Free-tier exposure: does free already satisfy regular users?"])
toolpage("website-checker","Website Checker — Structure, Ceiling & Monetization | Diagnosis Office","Check any website's structure score, demand ceiling and monetization leaks. Free preview with top problem.","Website checker with a verdict","Paste a URL. Six specialists inspect it and the strategist gives a verdict: save, cut, or pivot — with evidence.",["Structure score with honest coverage percentage","Demand-ceiling label with one-line reason","Top problem free; full work orders in the paid report","Recheck the same site free after fixes"])

FAQ="""<h2>FAQ</h2>
<h3>What does the free preview include?</h3><p>3 different sites per day, no sign-in: structure score, demand-ceiling verdict and the top problem. Rechecking the same site is free.</p>
<h3>What does the $4.90 report unlock?</h3><p>That site's full evidence and fix work orders, plus 2 rechecks within 30 days so you can verify your fixes.</p>
<h3>Guard vs Guard Plus?</h3><p>Guard covers up to 5 sites, Guard Plus up to 20. Both recheck unlimited — only the site count is capped.</p>
<h3>How do I cancel?</h3><p>Email hello@websitegrader.online with subject 'Cancel' at least 24 hours before renewal. Access runs to the end of the paid period.</p>
<h3>Do you fix my site for me?</h3><p>No — we diagnose and write work orders your AI or developer can execute. We never promise revenue, only verifiable intermediate metrics.</p>"""
w("pricing/index.html",page("Pricing — Diagnosis Office","Free preview, $4.90 single-site full report, Guard $9/mo for 5 sites, Guard Plus $19/mo for 20 sites, unlimited rechecks.","/pricing/",f"<h1>Pricing</h1><p class='lede'>One-time reports include fixed rechecks. Guard subscriptions recheck unlimited — only the site count is capped.</p>{PRICING_CARDS}{FAQ}"))
w("report/index.html",page("Your report — Diagnosis Office","Your unlocked diagnosis report: full evidence and fix work orders.","/report/","<h1>Your report</h1><div id='report'><p>Loading…</p></div>",extra='<meta name="robots" content="noindex">'))

for slug,title,body in [
("about","About — Diagnosis Office","<h1>About Diagnosis Office</h1><p>We run a portfolio of small tool sites ourselves. After auditing twenty of them, we found the same pattern: sites that score well, rank well, and still make almost nothing. Diagnosis Office turns that scar tissue into a checker: demand ceiling, pricing structure, payment consistency, first-screen conversion.</p><p>We diagnose and write fix work orders your AI can execute. We do not apply fixes for you, and we never promise revenue.</p><p>Contact: <a href='mailto:hello@websitegrader.online'>hello@websitegrader.online</a></p>"),
("contact","Contact — Diagnosis Office","<h1>Contact</h1><p>Email us at <a href='mailto:hello@websitegrader.online'>hello@websitegrader.online</a>. We reply within two business days.</p>"),
("privacy","Privacy Policy — Diagnosis Office","<h1>Privacy Policy</h1><p>Last updated 2026-12-25.</p><h2>What we collect</h2><p>URLs you submit for diagnosis, diagnosis results, and email addresses you give us for launch access or reports. Free-preview quota uses a hashed IP identifier, reset daily.</p><h2>What we do not do</h2><p>We do not sell personal data. We fetch only public pages of sites you submit. Payments are processed by Waffo; we never see your card details. Paid reports may use third-party demand data providers.</p><h2>Contact</h2><p>hello@websitegrader.online</p>"),
("terms","Terms of Service — Diagnosis Office","<h1>Terms of Service</h1><p>Last updated 2026-12-25.</p><h2>Service</h2><p>Diagnosis Office provides website diagnosis reports and monitoring. Free preview: 3 different sites per day. Single-site report: $4.90 one-time, 1 site, 2 rechecks within 30 days. Guard: $9/month, up to 5 sites, unlimited rechecks. Guard Plus: $19/month, up to 20 sites, unlimited rechecks. Subscriptions can be cancelled anytime; To cancel auto-renewal, email hello@websitegrader.online with subject 'Cancel' at least 24 hours before the renewal date; access continues until the end of the paid period.</p><h2>Limits</h2><p>Reports are advisory. We do not guarantee traffic, rankings or revenue. You are responsible for changes you apply to your site.</p><h2>Access</h2><p>Paid access unlocks in the browser you paid from via a personal access link — bookmark it. If you lose it, email hello@websitegrader.online from your payment email and we will restore access.</p><h2>Refunds</h2><p>If a paid report cannot be generated, we refund it in full. Unused Guard subscriptions can be refunded within 14 days by emailing hello@websitegrader.online.</p>")]:
    w(slug+"/index.html",page(title,title.split(" —")[0]+" Diagnosis Office","/"+slug+"/",body))

posts=[
("ranked-first-making-zero","Ranked #1 on Google, Still Making $0: The Demand Ceiling Problem","A site can rank first, score 90+, and earn nothing. The missing check is the demand ceiling: market size times willingness to pay.","""<p>One of our own audio tools ranked at the top for its core phrase. Structure score: 90. Revenue: effectively zero.</p><h2>Diagnosis</h2><p>The phrase gets about 2,900 US searches a month. The top competitors are all free, unlimited, no watermark, no sign-up. Our paid tier asked $3.99 to unlock what rivals give away.</p><h2>Disease class</h2><p>Demand ceiling. Ranking share of a tiny pool, multiplied by near-zero willingness to pay, equals nothing — no matter how good the pages are.</p><h2>Work order</h2><ul><li>Check competitor free-ness before building: if the front page is all free, your paywall is a signpost to rivals.</li><li>Estimate the ceiling: monthly volume × realistic click share × conversion × price. If the ceiling is single-digit dollars, hang it up or pivot to adjacent paid demand.</li><li>Adjacent demand exists: the same site added vocal remover, chord finder and audio-to-MIDI pages — categories where competitors charge monthly.</li></ul><p><a href='/#tool'>Grade your site's ceiling</a> before you spend another month polishing.</p>"""),
("robots-noindex-silent-killer","Robots.txt + Noindex: The Silent Traffic Killer","Two indexing signals contradicting each other can quietly erase a site from search. We found it on our own portfolio.","""<p>One of our video tools served a meta noindex,nofollow tag and a robots.txt Disallow: / at the same time — a preview build baked into production.</p><h2>Why it happens</h2><p>Templates hand-write meta tags while frameworks also emit them; preview environments leak into production builds; merges restore old files.</p><h2>Checklist</h2><ul><li>Fetch your homepage and count robots meta tags. Exactly one, saying index,follow.</li><li>Fetch /robots.txt. No blanket Disallow on production.</li><li>After every deploy, merge or restore, recheck both — plus pricing and payment status.</li></ul><p>Our inspector checks this on every diagnosis. <a href='/website-health-check/'>Run a health check</a>.</p>"""),
("pricing-page-404","Your Pricing Page Is a 404 (And Buyers Are Leaving)","A missing pricing page is the most expensive 404 on the internet. Real case from our portfolio audit.","""<p>During a 20-site audit, one site with real search traffic returned 404 on /pricing/. The checkout worked; nobody could find it.</p><h2>Why it matters</h2><p>Buyers compare plans before paying. No pricing page means no comparison, no trust, no sale — and ad or affiliate reviewers treat it as a low-quality signal.</p><h2>Work order</h2><ul><li>Build /pricing/ with parallel cards: free, monthly, yearly — big prices, buy buttons, no toggle hiding a price.</li><li>Link it from nav and footer on every page.</li><li>Keep price and entitlements identical across home, pricing, terms, privacy and FAQ.</li></ul><p><a href='/#tool'>Check your money path</a> in one preview.</p>""")]
bloglist="<h1>Diagnosis blog</h1><p class='lede'>Real cases from a 20-site portfolio: why sites score well and still make nothing, and the work orders that fix it.</p><ul>"+"".join(f"<li><a href='/blog/{s}/'>{t}</a></li>" for s,t,_,_ in posts)+"</ul>"
w("blog/index.html",page("Blog — Diagnosis Office","Case teardowns: demand ceilings, indexing blocks, pricing leaks from a real 20-site portfolio.","/blog/",bloglist))
for s,t,d,b in posts:
    art='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"Article","headline":t,"author":{"@type":"Organization","name":"Diagnosis Office"}})+'</script>'
    w(f"blog/{s}/index.html",page(t+" | Diagnosis Office",d,f"/blog/{s}/",f"<h1>{t}</h1>{b}",extra=art))

zh=f"""<p class="tag">网站评分工具 · Diagnosis Office</p><h1>分数挺高，为什么不赚钱？</h1>
<p class="lede">我们查的不是测速分，而是赚钱路径：需求天花板、定价结构、结账漏点、收录阻断，最后给救/砍/改方向的判决。</p>{TOOL}
<h2>定价</h2><p>免费每天 3 个站预览；单站完整报告 $4.90 一次性（30 天 2 次复测）；守卫 $9/月 5 站不限复检；守卫 Plus $19/月 20 站不限复检。</p>
<p><a href="/pricing/">查看定价</a> · <a href="/blog/">博客</a></p>"""
w("zh/index.html",page("网站评分工具 — 为什么你的站不赚钱？| Diagnosis Office","结构分、需求天花板判定、变现漏点与修复工单。免费预览每天 3 个站。","/zh/",zh,lang="zh-CN",extra=schema))

w("404.html",page("Not found — Diagnosis Office","Page not found.","/404","<h1>404</h1><p>This page does not exist. <a href='/'>Grade a site instead</a>.</p>"))
w("assets/style.css",CSS); w("assets/app.js",JS)
w("favicon.svg",'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="20" fill="#0d1512"/><text x="50" y="68" font-size="58" text-anchor="middle" fill="#37d67a" font-family="sans-serif" font-weight="bold">✓</text></svg>')
urls=["/","/website-health-check/","/website-checker/","/pricing/","/about/","/contact/","/privacy/","/terms/","/blog/","/zh/"]+[f"/blog/{s}/" for s,_,_,_ in posts]
w("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{BASE}{u}</loc></url>" for u in urls)+"</urlset>")
w("robots.txt",f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
w("llms.txt","# Diagnosis Office\nWebsite grader tool that diagnoses why a site is not making money: structure score, demand-ceiling verdict, monetization leaks, fix work orders.\n- Free preview: 3 sites/day at https://websitegrader.online/\n- Pricing: $4.90 single report; Guard $9/mo (5 sites); Guard Plus $19/mo (20 sites), unlimited rechecks.\n- Blog: https://websitegrader.online/blog/\n")
w("wrangler.toml",'name = "websitegrader"\ncompatibility_date = "2026-12-25"\npages_build_output_dir = "."\n\n[vars]\nWAFFO_ENVIRONMENT = "test"\nWAFFO_STORE_ID = "STO_0neIRmKPvOi9rkZfBx5ncS"\nWAFFO_TEST_STORE_ID = "STO_0neIRmKPvOi9rkZfBx5ncS"\n# WAFFO_MERCHANT_ID: plain var set in Pages dashboard (per-merchant).\n# WAFFO_TEST_PRIVATE_KEY / WAFFO_PRIVATE_KEY / ADMIN_SETUP_TOKEN: Pages secrets, never in code.\n\n[[kv_namespaces]]\nbinding = "WG_KV"\nid = "5a4852756a524651a0f6154deb68b47a"\n')
print("done")
