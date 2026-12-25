
const workers=[["Maya","Demand Scout","🔭","Checking if anyone searches for this…"],["Bo","Index Inspector","🕵️","Crawling robots & sitemap…"],["Pip","First-Screen Tester","📱","Can a visitor act in 5 seconds?"],["Vera","Monetization Auditor","🧮","Where does the money leak?"],["Old Chen","Cost Accountant","🧾","Free tier too generous?"],["Ada","Portfolio Strategist","🗺️","Save, cut, or pivot?"]];
const office=document.getElementById('office');
if(office){office.innerHTML=workers.map((w,i)=>`<div class="worker" id="w${i}"><div class="face">${w[2]}</div><b>${w[0]}</b><small>${w[1]}</small><div class="bubble"></div></div>`).join('')}
async function runDiag(e){e.preventDefault();const url=document.getElementById('url').value.trim();const out=document.getElementById('result');out.innerHTML='<p>Office is on it…</p>';
workers.forEach((w,i)=>{const el=document.getElementById('w'+i);el.className='worker working';el.querySelector('.bubble').textContent=w[3]});
try{const r=await fetch('/api/diagnose',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({url})});const d=await r.json();
workers.forEach((w,i)=>{const el=document.getElementById('w'+i);el.className='worker done';el.querySelector('.bubble').textContent=d.quips&&d.quips[i]?d.quips[i]:'Done.'});
if(!r.ok){out.innerHTML=`<div class="lock"><b>${d.error||'Could not diagnose that site.'}</b><p class="note">Free preview: 3 different sites per day. Rechecking the same site is free.</p></div>`;return}
out.innerHTML=`<div class="card"><div class="score">${d.score}<small style="font-size:22px;color:var(--mut)">/100 structure</small></div>
<p><span class="tag">Coverage ${d.coverage}% (public signals)</span> <span class="tag">Demand ceiling: ${d.ceiling.label}</span></p>
<p>${d.ceiling.reason}</p><p><b>Verdict:</b> ${d.verdict}</p>
<p><b>Top problem:</b> ${d.topProblem}</p>
<div class="lock"><b>${d.totalIssues-1>0?d.totalIssues-1+' more issues locked':'Full evidence locked'}</b>
<p class="note">The full report includes every issue with evidence, fix work orders you can paste to your AI, and competitor ceiling data. Free checks only public structure; paid reports use demand data.</p>
<p><a class="btn" href="/pricing/">Unlock full report — $4.90</a> <a class="btn ghost" href="/pricing/">Become a Guard — $9/mo</a></p></div></div>`;
}catch(err){out.innerHTML='<p>Network error. Try again.</p>'}}
const f=document.getElementById('diagform');if(f)f.addEventListener('submit',runDiag);
async function interest(tier){const email=prompt('Email for launch access:');if(!email)return;await fetch('/api/interest',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({tier,email})});alert('You are on the list. Checkout opens soon — we will email you.')}
