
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
