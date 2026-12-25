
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
