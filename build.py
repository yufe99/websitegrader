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
.office{position:relative;margin:22px 0 6px;border:1px solid var(--line);border-radius:18px;overflow:hidden;background:linear-gradient(180deg,#1a2a20 0 62%,#14211a 62% 100%)}
.office .wall{position:relative;height:64px;border-bottom:3px solid #24382c;background:repeating-linear-gradient(90deg,transparent 0 118px,rgba(255,255,255,.025) 118px 120px)}
.office .sign{position:absolute;left:16px;top:14px;font-weight:800;letter-spacing:.14em;font-size:13px;color:var(--acc);border:1px solid var(--line);border-radius:8px;padding:5px 10px;background:#101b14}
.office .clock{position:absolute;right:18px;top:8px;width:46px;height:46px}
.office .clock .hand{transform-origin:23px 23px}
.office .poster{position:absolute;left:50%;top:10px;transform:translateX(-50%);font-size:12px;color:var(--acc2);border:1px dashed #4a5d3a;border-radius:6px;padding:4px 10px;background:#16211b;white-space:nowrap}
.office .coffee{position:absolute;right:78px;top:16px;font-size:24px}
.office .coffee i{position:absolute;left:8px;top:-9px;width:4px;height:10px;border-radius:4px;background:rgba(238,247,241,.55);animation:steam 2.2s infinite}
.office .coffee i+i{left:16px;animation-delay:1.1s}
@keyframes steam{0%{transform:translateY(4px);opacity:0}40%{opacity:.8}100%{transform:translateY(-7px);opacity:0}}
.office .plant{position:absolute;left:14px;bottom:8px;font-size:26px;transform-origin:50% 100%;animation:sway 5s ease-in-out infinite alternate}
@keyframes sway{from{transform:rotate(-3deg)}to{transform:rotate(3deg)}}
.desks{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;padding:34px 14px 16px}
.worker{position:relative;text-align:center;padding:6px 2px 10px;border-radius:14px;transition:background .3s}
.worker svg{width:100%;max-width:118px;height:auto;display:block;margin:auto}
.worker b{display:block;font-size:15px}.worker small{color:var(--mut);font-size:12px;line-height:1.35;display:block}
.bubble{position:absolute;left:50%;bottom:calc(100% - 26px);transform:translateX(-50%) scale(.85);width:max-content;max-width:170px;background:#f4fbf6;color:#17301f;font-size:12.5px;font-weight:600;line-height:1.4;border-radius:12px;padding:7px 10px;opacity:0;pointer-events:none;transition:.25s;z-index:3;box-shadow:0 6px 18px rgba(0,0,0,.35)}
.bubble:after{content:"";position:absolute;left:50%;bottom:-6px;transform:translateX(-50%);border:7px solid transparent;border-top-color:#f4fbf6;border-bottom:0}
.bubble.show{opacity:1;transform:translateX(-50%) scale(1)}
.worker .prop{transform-box:fill-box;transform-origin:center}
.worker[data-role="maya"] .prop{animation:sweep 3.2s ease-in-out infinite}
@keyframes sweep{0%,100%{transform:translate(-7px,2px) rotate(-8deg)}50%{transform:translate(9px,-4px) rotate(10deg)}}
.worker[data-role="bo"] .prop{animation:slam 2.8s ease-in-out infinite}
@keyframes slam{0%,55%,100%{transform:translateY(-9px) rotate(-6deg)}68%,80%{transform:translateY(3px) rotate(0)}}
.worker[data-role="pip"] .prop{animation:scrollp 1.6s ease-in-out infinite}
@keyframes scrollp{0%,100%{transform:translateY(0)}50%{transform:translateY(-3px)}}
.worker[data-role="pip"] .feed{animation:feed 1.6s linear infinite}
@keyframes feed{from{transform:translateY(0)}to{transform:translateY(-9px)}}
.worker[data-role="vera"] .key{animation:tap 1.1s steps(1) infinite}
.worker[data-role="vera"] .key:nth-child(2){animation-delay:.35s}.worker[data-role="vera"] .key:nth-child(3){animation-delay:.7s}
@keyframes tap{0%,60%{fill:#2a3d31}20%{fill:var(--acc2)}}
.worker[data-role="chen"] .bead{animation:bead 2.4s ease-in-out infinite}
.worker[data-role="chen"] .bead.b2{animation-delay:.8s}.worker[data-role="chen"] .bead.b3{animation-delay:1.6s}
@keyframes bead{0%,100%{transform:translateX(0)}50%{transform:translateX(11px)}}
.worker[data-role="ada"] .prop{animation:point 2.6s ease-in-out infinite;transform-origin:0 100%}
@keyframes point{0%,100%{transform:rotate(0)}50%{transform:rotate(-13deg)}}
.worker[data-role="ada"] .pin{animation:pinp 1.8s ease-in-out infinite}
@keyframes pinp{0%,100%{opacity:.35}50%{opacity:1}}
.worker .head{animation:nod 4.5s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 90%}
.worker:nth-child(2) .head{animation-delay:.7s}.worker:nth-child(3) .head{animation-delay:1.4s}.worker:nth-child(4) .head{animation-delay:2.1s}.worker:nth-child(5) .head{animation-delay:2.8s}.worker:nth-child(6) .head{animation-delay:3.5s}
@keyframes nod{0%,100%{transform:rotate(-2deg)}50%{transform:rotate(2.5deg) translateY(1px)}}
.worker.working{background:rgba(55,214,122,.1);outline:1px solid var(--acc)}
.worker.working svg{animation:bob .45s infinite alternate}
.worker.working .prop,.worker.working .feed,.worker.working .bead{animation-duration:.7s}
.worker.done:after{content:"✓";position:absolute;top:2px;right:8px;color:var(--acc);font-weight:900;font-size:18px}
@keyframes bob{from{transform:translateY(0)}to{transform:translateY(-4px)}}
.stamp{position:absolute;right:22px;bottom:76px;border:4px solid var(--acc);color:var(--acc);font-weight:900;letter-spacing:.12em;border-radius:10px;padding:6px 14px;transform:rotate(-12deg) scale(2.4);opacity:0;pointer-events:none;z-index:4;background:rgba(13,21,18,.55)}
.stamp.hit{animation:stampin .45s cubic-bezier(.2,1.6,.4,1) forwards}
@keyframes stampin{to{transform:rotate(-12deg) scale(1);opacity:1}}
@media(max-width:900px){.desks{grid-template-columns:repeat(3,1fr)}.office .poster{display:none}}
@media(max-width:520px){.desks{grid-template-columns:repeat(2,1fr);padding-top:30px}.office .coffee{display:none}}
@media(prefers-reduced-motion:reduce){.office *{animation:none!important}}
.score{font-size:64px;font-weight:900;color:var(--acc)}.lock{background:#0a100d;border:1px dashed var(--line);border-radius:14px;padding:18px;margin-top:14px}
.price{font-size:42px;font-weight:900}.best{outline:2px solid var(--acc);position:relative}.badge{position:absolute;top:-12px;right:16px;background:var(--acc);color:#06230f;padding:2px 10px;border-radius:99px;font-weight:800;font-size:13px}
footer{border-top:1px solid var(--line);color:var(--mut)}footer .nav a{font-size:14px}
table{border-collapse:collapse;width:100%}td,th{border:1px solid var(--line);padding:9px;text-align:left}
.note{color:var(--mut);font-size:14px}.tag{display:inline-block;background:var(--panel2);border:1px solid var(--line);padding:2px 10px;border-radius:99px;font-size:13px;color:var(--mut)}
"""

JS="""
const ZH=document.documentElement.lang.startsWith('zh');
const SKIN=['#f2c79b','#c98d5e','#f7d7b5','#e8b48c','#d9a06b','#f2c79b'];
const workers=[
{role:'maya',name:ZH?'梅娅':'Maya',job:ZH?'需求侦察':'Demand Scout',shirt:'#37d67a',hair:'#3a2a1c',work:ZH?'查查有没有人搜这个…':'Checking if anyone searches for this…',idle:ZH?['天花板先测，再谈努力。','竞品全免费？那要小心了。','量小不可怕，没人付费才可怕。']:['Ceiling first, effort second.','All rivals free? Careful.','Small volume is fine. No payers is not.']},
{role:'bo',name:ZH?'包探长':'Bo',job:ZH?'收录巡查':'Index Inspector',shirt:'#5aa9e6',hair:'#222',work:ZH?'爬 robots 和 sitemap…':'Crawling robots & sitemap…',idle:ZH?['robots 和 noindex 别打架。','sitemap 里没有的页，等于不存在。','证据说话，不猜。']:['Robots and noindex must not fight.','Not in the sitemap? Barely exists.','Evidence first. No guessing.']},
{role:'pip',name:ZH?'皮皮':'Pip',job:ZH?'首屏测试':'First-Screen Tester',shirt:'#ffd166',hair:'#6b3a1f',work:ZH?'访客 5 秒能动手吗？':'Can a visitor act in 5 seconds?',idle:ZH?['工具框埋页底？划走。','首屏没按钮，等于没开门。','手机上先看一遍。']:['Tool buried at the bottom? Swipe.','No first-screen button, no entry.','Check it on a phone first.']},
{role:'vera',name:ZH?'薇拉':'Vera',job:ZH?'变现审计':'Monetization Auditor',shirt:'#ff9f7a',hair:'#40260f',work:ZH?'钱从哪漏的？':'Where does the money leak?',idle:ZH?['定价页 404 是最贵的 404。','价格藏起来，买家就走了。','结账还开着 test 模式？']:['A pricing 404 is the priciest 404.','Hide the price, lose the buyer.','Checkout still in test mode?']},
{role:'chen',name:ZH?'陈会计':'Old Chen',job:ZH?'成本核算':'Cost Accountant',shirt:'#b8a7e8',hair:'#888',work:ZH?'免费额度是不是太慷慨？':'Free tier too generous?',idle:ZH?['免费够用，就没人付费。','算盘一拨，账就清楚了。','API 成本别白送。']:['If free suffices, nobody pays.','One abacus pass, clear ledger.','Do not give away API cost.']},
{role:'ada',name:ZH?'艾达将军':'Ada',job:ZH?'组合战略':'Portfolio Strategist',shirt:'#e86a92',hair:'#1c1c22',work:ZH?'救、砍，还是改方向？':'Save, cut, or pivot?',idle:ZH?['先分诊，再开药。','砍掉的站，也是止损。','二十个站，一张地图。']:['Triage first, treatment second.','Cutting a site is also saving.','Twenty sites, one map.']}];
function propSVG(role){
if(role==='maya')return '<g class="prop"><circle cx="86" cy="52" r="13" fill="rgba(160,220,255,.28)" stroke="#cfe9ff" stroke-width="4"/><line x1="95" y1="62" x2="108" y2="78" stroke="#c98d5e" stroke-width="6" stroke-linecap="round"/></g>';
if(role==='bo')return '<rect x="66" y="76" width="42" height="10" rx="2" fill="#f4fbf6"/><g class="prop"><rect x="76" y="58" width="22" height="10" rx="3" fill="#8a5a33"/><rect x="84" y="46" width="7" height="14" fill="#c98d5e"/><rect x="73" y="68" width="28" height="7" rx="2" fill="#e05252"/></g>';
if(role==='pip')return '<g class="prop"><rect x="74" y="34" width="26" height="48" rx="5" fill="#101b14" stroke="#5aa9e6" stroke-width="3"/><clipPath id="ph"><rect x="77" y="40" width="20" height="34"/></clipPath><g clip-path="url(#ph)"><g class="feed"><rect x="79" y="42" width="16" height="6" rx="2" fill="#37d67a"/><rect x="79" y="51" width="16" height="6" rx="2" fill="#ffd166"/><rect x="79" y="60" width="16" height="6" rx="2" fill="#5aa9e6"/><rect x="79" y="69" width="16" height="6" rx="2" fill="#e86a92"/></g></g></g>';
if(role==='vera')return '<g class="prop"><rect x="68" y="44" width="38" height="44" rx="5" fill="#101b14" stroke="#ffd166" stroke-width="3"/><rect x="73" y="49" width="28" height="9" rx="2" fill="#cfe9d8"/><g><rect class="key" x="74" y="63" width="7" height="6" rx="1"/><rect class="key" x="84" y="63" width="7" height="6" rx="1"/><rect class="key" x="94" y="63" width="7" height="6" rx="1"/></g><rect x="74" y="73" width="7" height="6" rx="1" fill="#2a3d31"/><rect x="84" y="73" width="7" height="6" rx="1" fill="#2a3d31"/><rect x="94" y="73" width="7" height="6" rx="1" fill="#37d67a"/></g>';
if(role==='chen')return '<g class="prop"><rect x="62" y="48" width="52" height="40" rx="4" fill="none" stroke="#c98d5e" stroke-width="4"/><line x1="62" y1="61" x2="114" y2="61" stroke="#c98d5e" stroke-width="2"/><line x1="62" y1="74" x2="114" y2="74" stroke="#c98d5e" stroke-width="2"/><circle class="bead" cx="72" cy="61" r="5" fill="#ffd166"/><circle class="bead b2" cx="72" cy="74" r="5" fill="#37d67a"/><circle class="bead b3" cx="84" cy="61" r="5" fill="#e86a92"/></g>';
return '<g><rect x="64" y="30" width="50" height="46" rx="4" fill="#17301f" stroke="#37d67a" stroke-width="3"/><path d="M70 66 Q84 44 96 56 T110 40" fill="none" stroke="#5aa9e6" stroke-width="3"/><circle class="pin" cx="82" cy="52" r="4" fill="#ffd166"/><circle class="pin" cx="102" cy="44" r="4" fill="#e05252"/></g><g class="prop"><line x1="62" y1="84" x2="88" y2="58" stroke="#f2c79b" stroke-width="7" stroke-linecap="round"/></g>'}
function workerSVG(w,i){
return `<svg viewBox="0 0 120 104" role="img" aria-label="${w.name}"><rect x="8" y="88" width="104" height="9" rx="3" fill="#3a2c1e"/><rect x="14" y="97" width="7" height="7" fill="#2c2117"/><rect x="99" y="97" width="7" height="7" fill="#2c2117"/>
<path d="M22 90 Q24 62 46 60 Q68 62 70 90 Z" fill="${w.shirt}"/><g class="head"><circle cx="46" cy="40" r="19" fill="${SKIN[i]}"/><path d="M27 38 Q28 19 46 19 Q64 19 65 38 Q58 27 46 27 Q34 27 27 38Z" fill="${w.hair}"/><circle cx="39" cy="42" r="2.4" fill="#222"/><circle cx="53" cy="42" r="2.4" fill="#222"/><path d="M40 50 Q46 54 52 50" fill="none" stroke="#222" stroke-width="2" stroke-linecap="round"/><circle cx="33" cy="48" r="3.4" fill="rgba(255,140,140,.5)"/><circle cx="59" cy="48" r="3.4" fill="rgba(255,140,140,.5)"/></g>${propSVG(w.role)}</svg>`}
const office=document.getElementById('office');
let banterTimer=null,stageTimer=null;
function say(i,text,hold){const el=document.getElementById('w'+i);if(!el)return;const b=el.querySelector('.bubble');b.textContent=text;b.classList.add('show');clearTimeout(b._t);b._t=setTimeout(()=>b.classList.remove('show'),hold||3400)}
if(office){
const now=new Date(),hh=(now.getHours()%12)*30+now.getMinutes()*.5,mm=now.getMinutes()*6;
office.innerHTML=`<div class="wall"><span class="sign">${ZH?'诊断办公室':'DIAGNOSIS OFFICE'}</span><span class="poster">${ZH?'分数高 ≠ 赚钱':'SCORE ≠ REVENUE'}</span><span class="coffee">☕<i></i><i></i></span><svg class="clock" viewBox="0 0 46 46"><circle cx="23" cy="23" r="20" fill="#f4fbf6" stroke="#3a2c1e" stroke-width="3"/><line class="hand" x1="23" y1="23" x2="23" y2="12" stroke="#222" stroke-width="3.4" stroke-linecap="round" transform="rotate(${hh} 23 23)"/><line class="hand" x1="23" y1="23" x2="23" y2="8" stroke="#e05252" stroke-width="2.4" stroke-linecap="round" transform="rotate(${mm} 23 23)"/></svg></div>
<div class="desks">${workers.map((w,i)=>`<div class="worker" id="w${i}" data-role="${w.role}"><div class="bubble"></div>${workerSVG(w,i)}<b>${w.name}</b><small>${w.job}</small></div>`).join('')}</div>
<span class="plant">🪴</span><div class="stamp" id="stamp">${ZH?'已诊断':'DIAGNOSED'}</div>`;
const idle=()=>{const i=Math.floor(Math.random()*6);say(i,Math.random()<.12?(ZH?'🥱 咖啡续上…':'🥱 More coffee…'):workers[i].idle[Math.floor(Math.random()*3)])};
setTimeout(idle,900);banterTimer=setInterval(idle,4600)}
async function runDiag(e){e.preventDefault();const url=document.getElementById('url').value.trim();const out=document.getElementById('result');out.innerHTML=ZH?'<p>办公室开工了…</p>':'<p>Office is on it…</p>';
clearInterval(banterTimer);const stamp=document.getElementById('stamp');if(stamp)stamp.classList.remove('hit');
let stage=0;const activate=()=>{workers.forEach((w,i)=>{const el=document.getElementById('w'+i);el.className='worker'+(i===stage?' working':'')});say(stage,workers[stage].work,2600);stage=(stage+1)%6};
activate();stageTimer=setInterval(activate,1500);
try{const r=await fetch('/api/diagnose',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({url})});const d=await r.json();
clearInterval(stageTimer);
workers.forEach((w,i)=>{const el=document.getElementById('w'+i);el.className='worker done'});
if(stamp&&r.ok)setTimeout(()=>stamp.classList.add('hit'),250);
say(5,r.ok?(ZH?'判决如下，盖章！':'Verdict below. Stamped!'):(ZH?'这站查不了，看下面。':'Cannot check that one — see below.'),4200);
setTimeout(()=>say(0,d.quips&&d.quips[0]?d.quips[0]:workers[0].idle[0]),1400);
lastRun={runId:d.runId,host:d.host};if(!r.ok){out.innerHTML=`<div class="lock"><b>${d.error||'Could not diagnose that site.'}</b><p class="note">Free preview: 3 different sites per day. Rechecking the same site is free.</p></div>`;return}
out.innerHTML=`<div class="card"><div class="score">${d.score}<small style="font-size:22px;color:var(--mut)">/100 structure</small></div>
<p><span class="tag">Coverage ${d.coverage}% (public signals)</span> <span class="tag">Demand ceiling: ${d.ceiling.label}</span></p>
<p>${d.ceiling.reason}</p><p><b>Verdict:</b> ${d.verdict}</p>
<p><b>Top problem:</b> ${d.topProblem}</p>
<div class="lock"><b>${d.totalIssues-1>0?d.totalIssues-1+' more issues locked':'Full evidence locked'}</b>
<p class="note">The full report includes every issue with evidence, fix work orders you can paste to your AI, and competitor ceiling data. Free checks only public structure; paid reports use demand data.</p>
<p><button class="btn" onclick="checkout('single')">Unlock full report — $4.90</button> <button class="btn ghost" onclick="checkout('guard')">Become a Guard — $9/mo</button></p></div></div>`;
}catch(err){clearInterval(stageTimer);workers.forEach((w,i)=>{document.getElementById('w'+i).className='worker'});out.innerHTML=ZH?'<p>网络错误，再试一次。</p>':'<p>Network error. Try again.</p>'}}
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

TOOL_ZH="""<section class="tool" id="tool"><h2 style="margin-top:0">给你的站打分 — 免费预览</h2>
<p class="note">每天 3 个不同站点，免登录。同站复测免费。你拿到结构分、需求天花板判定和头号问题；完整证据与修复工单在付费报告里。</p>
<form id="diagform"><input id="url" type="text" placeholder="yoursite.com" required aria-label="网站地址"><button class="btn" type="submit">开始诊断</button></form>
<div class="office" id="office"></div><div id="result"></div></section>"""

zh=f"""<p class="tag">网站评分工具 · Diagnosis Office</p><h1>分数挺高，为什么不赚钱？</h1>
<p class="lede">我们查的不是测速分，而是赚钱路径：需求天花板、定价结构、结账漏点、收录阻断，最后给救/砍/改方向的判决。</p>{TOOL_ZH}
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
