

const ZH=document.documentElement.lang.startsWith('zh');

/* Shared first-party measurement helper. Preview events remain local only. */
function trackShipsiteEvent(name,props){
  if(!/^[a-z][a-z0-9_]{1,39}$/.test(name))return;
  const event={name,path:location.pathname,props:props||{},sid:''};
  window.__shipsiteEvents=window.__shipsiteEvents||[];
  window.__shipsiteEvents.push({name:event.name,path:event.path,at:new Date().toISOString()});
  if(location.hostname==='websitegrader.online'||location.hostname==='www.websitegrader.online'){
    const body=JSON.stringify(event);
    if(navigator.sendBeacon){navigator.sendBeacon('/api/_site/events',new Blob([body],{type:'application/json'}));return}
    fetch('/api/_site/events',{method:'POST',headers:{'content-type':'application/json'},body,keepalive:true}).catch(()=>{});
  }
}
window.trackShipsiteEvent=trackShipsiteEvent;
window.addEventListener('pageshow',()=>trackShipsiteEvent('page_view',{entrance:true}));

/* Production analytics fallback: keep the supplied public IDs available in static code. */
(function(){
  if(location.hostname!=='websitegrader.online'&&location.hostname!=='www.websitegrader.online')return;
  if(window.clarity)return;
  var script=document.createElement('script');
  script.async=true;
  script.src='https://www.clarity.ms/tag/zzdcn5mpkk';
  document.head.appendChild(script);
})();
/* Diagnosis Office scene — faithful port of Space website-diagnosis-office (office.tsx + App.tsx office section) */
const ROLES=[
{id:'scout',name:'Maya',nameZh:'梅娅',title:'Demand Scout',titleZh:'需求侦察员',shirt:'#2e9e5b',skin:'#f2c297',hair:'#3a2a1c',hairStyle:'bun',prop:'magnifier',idle:"Coffee's ready. Give me a URL to hunt.",idleZh:'咖啡好了，给我个网址去侦察。',work:'Sniffing out what buyers actually search…',workZh:'在嗅买家到底搜什么…',step:'Searching your core phrase',stepZh:'查核心词'},
{id:'inspector',name:'Inspector Bo',nameZh:'包探长',title:'Index Inspector',titleZh:'收录巡查员',shirt:'#38618c',skin:'#e8b08a',hair:'#222222',hairStyle:'cap',prop:'stamp',idle:'Robots.txt. Sitemap. Papers, please.',idleZh:'Robots、sitemap，证件拿出来。',work:'Patrolling your sitemap…',workZh:'巡查 sitemap 中…',step:'Reading robots.txt',stepZh:'读 robots.txt'},
{id:'tester',name:'Pip',nameZh:'皮皮',title:'First-Screen Tester',titleZh:'首屏体验官',shirt:'#f2b705',skin:'#ffd9b3',hair:'#b3541e',hairStyle:'spiky',prop:'stopwatch',idle:"I judge sites in 3 seconds. It's a gift.",idleZh:'我 3 秒判一个站，天赋。',work:'Landing like a stranger… 3… 2… 1…',workZh:'像陌生人一样落地…3…2…1…',step:'Hunting the CTA',stepZh:'找行动按钮'},
{id:'auditor',name:'Vera',nameZh:'薇拉',title:'Monetization Auditor',titleZh:'变现审计员',shirt:'#e4572e',skin:'#c68642',hair:'#141414',hairStyle:'bob',prop:'calculator',idle:'Show me the money. Or the leak.',idleZh:'让我看看钱，或者漏钱的地方。',work:'Following the money trail…',workZh:'追钱的踪迹中…',step:'Hunting pricing page',stepZh:'找定价页'},
{id:'accountant',name:'Old Chen',nameZh:'陈会计',title:'Cost Accountant',titleZh:'成本会计',shirt:'#6b5b95',skin:'#f2c297',hair:'#888888',hairStyle:'glasses',prop:'coins',idle:'Every free user costs somebody. Usually you.',idleZh:'每个免费用户都有人买单，通常是你。',work:'Adding up your free-user bill…',workZh:'算免费用户的账中…',step:'Auditing free exposure',stepZh:'审计免费额度'},
{id:'strategist',name:'General Ada',nameZh:'艾达将军',title:'Portfolio Strategist',titleZh:'组合参谋',shirt:'#123332',skin:'#8d5524',hair:'#0d0d0d',hairStyle:'mohawk',prop:'flag',idle:'I deliver the verdict. Bring me evidence.',idleZh:'我下判决，把证据拿来。',work:'Weighing the evidence…',workZh:'权衡证据中…',step:'Writing work orders',stepZh:'写工单'}];
const workers=ROLES.map(r=>({role:r.id,name:ZH?r.nameZh:r.name,job:ZH?r.titleZh:r.title,work:ZH?r.workZh:r.work,idle:[ZH?r.idleZh:r.idle]}));
function propSVG(r){
switch(r.prop){
case 'magnifier':return '<g transform="translate(76 58)"><g class="sig-sweep"><circle cx="0" cy="0" r="6.5" fill="#bfe3ea" fill-opacity="0.75" stroke="#38618c" stroke-width="2.4"/><line x1="4.5" y1="4.5" x2="10" y2="11" stroke="#7a4a21" stroke-width="3" stroke-linecap="round"/><path d="M-3.5 -2.5 a4.5 4.5 0 0 1 3 -2.8" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/></g></g>';
case 'stamp':return '<g transform="translate(78 62)"><g class="sig-stamp"><rect x="-7" y="4" width="14" height="4" rx="1" fill="#38618c"/><rect x="-2.5" y="-3" width="5" height="7" fill="#7a4a21"/><circle cx="0" cy="-6" r="4" fill="#a06a3f"/></g></g>';
case 'stopwatch':return '<g transform="translate(78 56)"><rect x="-5.5" y="-10" width="11" height="19" rx="2.4" fill="#2b3a38"/><rect x="-4" y="-8" width="8" height="14" rx="1.2" fill="#bfe3ea"/><rect x="-2.8" y="-6.4" width="5.6" height="2" rx="1" fill="#38618c" opacity="0.75"/><rect x="-2.8" y="-3" width="4" height="1.7" rx="0.85" fill="#e4572e" opacity="0.8"/><rect x="-2.8" y="0.2" width="5.6" height="1.7" rx="0.85" fill="#7fb069" opacity="0.85"/><g class="sig-thumb"><circle cx="3.4" cy="5" r="2.7" fill="#ffd9b3" stroke="#d99a63" stroke-width="0.8"/></g></g>';
case 'calculator':{let dots='';[-1,3,7].forEach(y=>[-3.4,0,3.4].forEach(x=>{dots+='<circle cx="'+x+'" cy="'+y+'" r="1.15" fill="'+(x===3.4&&y===7?'#e4572e':'#f2ead8')+'"/>'}));return '<g transform="translate(78 58)"><g class="sig-calc"><rect x="-6" y="-8" width="12" height="17" rx="2" fill="#2b2b2b"/><rect x="-4" y="-6" width="8" height="4" fill="#bfe3b0"/>'+dots+'</g></g>'}
case 'coins':return '<g transform="translate(78 60)"><rect x="-10" y="-8" width="20" height="15" rx="2" fill="#7a4a21"/><rect x="-8" y="-6" width="16" height="11" rx="1.2" fill="#f2ead8"/><line x1="-8" y1="-2.5" x2="8" y2="-2.5" stroke="#a06a3f" stroke-width="1.1"/><line x1="-8" y1="1.8" x2="8" y2="1.8" stroke="#a06a3f" stroke-width="1.1"/><g class="sig-bead">'+[-5.5,-1.8,1.8].map(x=>'<ellipse cx="'+x+'" cy="-2.5" rx="1.7" ry="1.9" fill="#e4572e"/>').join('')+'</g><g class="sig-bead-alt">'+[-1.8,1.8,5.5].map(x=>'<ellipse cx="'+x+'" cy="1.8" rx="1.7" ry="1.9" fill="#38618c"/>').join('')+'</g></g>';
case 'flag':return '<g transform="translate(78 48)"><g class="sig-point"><line x1="0" y1="22" x2="0" y2="-8" stroke="#7a4a21" stroke-width="2.4" stroke-linecap="round"/><path d="M0 -8 L13 -4 L0 1 Z" fill="#e4572e"/></g></g>';
}}
function hairSVG(r){const c=r.hair;switch(r.hairStyle){
case 'bun':return '<circle cx="50" cy="13" r="6" fill="'+c+'"/><path d="M35 30 a15 15 0 0 1 30 0 l0 -4 a15 13 0 0 0 -30 0 Z" fill="'+c+'"/>';
case 'cap':return '<path d="M34 28 a16 14 0 0 1 32 0 Z" fill="#24425f"/><rect x="31" y="27" width="38" height="4.5" rx="2.2" fill="#1a3049"/><circle cx="50" cy="17" r="3" fill="#f2b705"/>';
case 'spiky':return '<path d="M36 30 L38 16 L44 24 L48 12 L53 23 L58 14 L61 25 L65 20 L64 31 a15 12 0 0 0 -28 0 Z" fill="'+c+'"/>';
case 'bob':return '<path d="M33 44 L33 28 a17 16 0 0 1 34 0 L67 44 L60 44 L60 30 a10 9 0 0 0 -20 0 L40 44 Z" fill="'+c+'"/>';
case 'glasses':return '<path d="M36 26 a15 13 0 0 1 28 0 l-3 -1 a12 10 0 0 0 -22 0 Z" fill="'+c+'"/><circle cx="43" cy="34" r="5.4" fill="none" stroke="#333" stroke-width="1.7"/><circle cx="57" cy="34" r="5.4" fill="none" stroke="#333" stroke-width="1.7"/><line x1="48.4" y1="34" x2="51.6" y2="34" stroke="#333" stroke-width="1.7"/>';
case 'mohawk':return '<path d="M45 26 L47 8 L52 20 L55 7 L56 26 a14 12 0 0 0 -11 0 Z" fill="'+c+'"/>';
}}
function characterSVG(r){
const code=[0,4.5,9,13.5,18].map((y,i)=>'<rect x="'+(8.5+(i%2)*3)+'" y="'+(38.5+y)+'" width="'+(15-(i%3)*3.5)+'" height="2.2" rx="1.1" fill="'+(i%3===2?'#f2b705':'#57d992')+'" opacity="0.9"/>').join('');
const map=r.id==='strategist'?'<g aria-hidden="true"><rect x="64" y="1" width="34" height="24" rx="2" fill="#fffaf0" stroke="#8a6a45" stroke-width="2"/><path d="M68 20 C74 12 80 16 86 8 L93 6" fill="none" stroke="#38618c" stroke-width="1.8" stroke-dasharray="3 2.4" stroke-linecap="round"/><circle cx="68" cy="20" r="2.4" fill="#2e9e5b"/><path d="M93 2.5 l1.8 3.6 -3.6 0 Z" fill="#e4572e"/><circle cx="80" cy="14" r="2" fill="#f2b705"/></g>':'';
const yawn=r.id==='tester'?'<ellipse class="yawn-mouth" cx="50" cy="42" rx="3.2" ry="4.4" fill="#7a3b1e"/><text class="zzz" x="63" y="24" font-size="8" font-weight="800" fill="#38618c">Z</text><text class="zzz" x="69" y="17" font-size="6" font-weight="800" fill="#38618c" style="animation-delay:0.7s">z</text>':'';
return '<svg viewBox="0 0 100 92" role="img" aria-label="'+(ZH?r.nameZh:r.name)+'">'+map
+'<g><rect x="4" y="34" width="27" height="21" rx="2.5" fill="#1d2b2a"/><rect x="6.5" y="36.5" width="22" height="16" rx="1.5" fill="#0e3a34"/><g class="code">'+code+'</g><rect x="14" y="55" width="7" height="5" fill="#1d2b2a"/></g>'
+'<g class="body"><path d="M34 74 L36 54 a14 10 0 0 1 28 0 L66 74 Z" fill="'+r.shirt+'"/><path d="M44 50 L50 58 L56 50 L52 47 L48 47 Z" fill="#fffaf0" opacity="0.85"/>'
+'<g class="arm-l"><path d="M37 56 L26 68" stroke="'+r.shirt+'" stroke-width="7" stroke-linecap="round"/><circle cx="25" cy="69" r="3.6" fill="'+r.skin+'"/></g>'
+'<g class="arm-r"><path d="M63 56 L72 68" stroke="'+r.shirt+'" stroke-width="7" stroke-linecap="round"/><circle cx="73" cy="69" r="3.6" fill="'+r.skin+'"/></g>'
+'<g class="'+(r.id==='scout'?'sig-scan':'')+'"><circle cx="50" cy="34" r="15.5" fill="'+r.skin+'"/><circle cx="38.5" cy="39" r="3" fill="#f49b7a" opacity="0.55"/><circle cx="61.5" cy="39" r="3" fill="#f49b7a" opacity="0.55"/>'+hairSVG(r)
+'<circle cx="43.5" cy="34" r="1.9" fill="#1d2b2a"/><circle cx="56.5" cy="34" r="1.9" fill="#1d2b2a"/>'
+'<g class="brows"><path d="M39 29.5 L47 31" stroke="#1d2b2a" stroke-width="1.8" stroke-linecap="round"/><path d="M61 29.5 L53 31" stroke="#1d2b2a" stroke-width="1.8" stroke-linecap="round"/></g>'
+'<path class="mouth-idle" d="M45 41 q5 4 10 0" fill="none" stroke="#7a3b1e" stroke-width="2" stroke-linecap="round"/>'
+'<line class="mouth-work" x1="45" y1="42" x2="55" y2="42" stroke="#7a3b1e" stroke-width="2.2" stroke-linecap="round"/>'+yawn+'</g></g>'
+'<rect x="2" y="72" width="96" height="6" rx="2" fill="var(--wood)"/><rect x="6" y="78" width="88" height="12" rx="2" fill="var(--wood-dark)"/><rect x="38" y="81.5" width="24" height="5" rx="2.5" fill="#fffaf0" opacity="0.9"/><rect x="34" y="67" width="30" height="5" rx="1.6" fill="#2b3a38"/>'
+propSVG(r)
+'<g transform="translate(90 64)"><path d="M-4 0 h8 l-1.2 8 h-5.6 Z" fill="#fffaf0" stroke="#c9b896" stroke-width="1"/><rect x="-4" y="0" width="8" height="2.4" fill="#e4572e"/><path class="steam-puff" d="M-1 -3 q1.6 -2.4 0 -4.6 M2 -3 q1.6 -2.4 0 -4.6" fill="none" stroke="#9db8b0" stroke-width="1.3" stroke-linecap="round"/></g></svg>';
}
const office=document.getElementById('office');
let banterTimer=null,stageTimer=null;
function say(i,text,hold){const el=document.getElementById('w'+i);if(!el)return;const b=el.querySelector('.bubble');b.textContent=text;b.classList.remove('anim-bubble');void b.offsetWidth;b.classList.add('anim-bubble')}
function setProg(i,pct,step){const el=document.getElementById('w'+i);if(!el)return;el.querySelector('.pbar i').style.width=pct+'%';el.querySelector('.ppct').textContent=Math.round(pct)+'%';if(step)el.querySelector('.pstep').textContent=step}
function setScore(main,lab,issues,done,elapsed,bar){const s=document.getElementById('scoreboard');if(!s)return;s.querySelector('.sb-main').textContent=main;s.querySelector('.sb-lab').textContent=lab;s.querySelector('.sb-issues').textContent=issues;s.querySelector('.sb-done').textContent=done;s.querySelector('.sb-elapsed').textContent=elapsed;s.querySelector('.bar i').style.width=bar+'%'}
if(office){
const ticks=[0,90,180,270].map(d=>'<rect x="26.8" y="7" width="2.4" height="5" rx="1.2" fill="#123332" transform="rotate('+d+' 28 28)"/>').join('');
office.innerHTML='<div class="walldecor" aria-hidden="true"><div class="whiteboard">'+(ZH?'分数 ≠ 收入':'SCORE ≠ REVENUE')+'<i></i><i></i></div><div class="wallright"><div class="window"><span class="sun"></span><span class="hill"></span></div>'
+'<svg class="clock" viewBox="0 0 56 56" aria-hidden="true"><circle cx="28" cy="28" r="25" fill="#fff" stroke="#8a6a45" stroke-width="4"/>'+ticks+'<rect class="clock-hour" x="26.6" y="15" width="2.8" height="13" rx="1.4" fill="#123332"/><rect class="clock-minute" x="27" y="10" width="2" height="18" rx="1" fill="#e4572e"/><circle cx="28" cy="28" r="2.6" fill="#123332"/></svg></div></div>'
+'<div class="scoreboard" id="scoreboard"><div class="row"><div><div class="num sb-main">—</div><div class="lab sb-lab">'+(ZH?'办公室进度':'Office progress')+'</div></div>'
+'<div><div class="num hot sb-issues">0</div><div class="lab">'+(ZH?'发现问题':'Issues found')+'</div></div>'
+'<div><div class="num sb-done">0/6</div><div class="lab">'+(ZH?'已完成':'Workers done')+'</div></div>'
+'<div><div class="num sb-elapsed">0.0s</div><div class="lab">'+(ZH?'用时':'Elapsed')+'</div></div></div><div class="bar"><i></i></div></div>'
+'<div class="ticker" id="ticker" aria-live="polite">'+(ZH?'诊断办公室 · 六位专员在岗，给个网址就开工。':'Diagnosis Office · six specialists on duty. Give us a URL.')+'</div>'
+'<div class="desks">'+ROLES.map((r,i)=>'<section class="worker" id="w'+i+'" data-role="'+r.id+'" aria-label="'+(ZH?r.titleZh:r.title)+'">'
+'<div class="bubblewrap"><div class="bubble">'+(ZH?r.idleZh:r.idle)+'</div></div>'
+'<div class="scene"><span class="lamp"></span><span class="cardstamp">'+(ZH?'已查':'Checked')+'</span>'+characterSVG(r)+'</div>'
+'<div class="nameplate"><b>'+(ZH?r.nameZh:r.name)+' · '+(ZH?r.titleZh:r.title)+'</b><small class="lamp-label">'+(ZH?'就绪':'Ready')+'</small></div>'
+'<div class="nums"><div><b>—</b><span>'+(ZH?'状态':'Status')+'</span></div><div><b>—</b><span>'+(ZH?'检查项':'Checks')+'</span></div><div><b>—</b><span>'+(ZH?'问题':'Issues')+'</span></div></div>'
+'<div class="prog"><div class="plabel"><span class="pstep">'+(ZH?'待命':'Standing by')+'</span><b class="ppct">0%</b></div><div class="pbar"><i></i></div></div></section>').join('')+'</div>'
+'<div class="floorstrip" aria-hidden="true"><svg class="plant" viewBox="0 0 32 36"><path d="M16 22 C8 14 4 8 5 2 C11 4 15 10 16 18 C17 9 21 3 27 1 C28 9 23 16 16 22Z" fill="#2e9e5b"/><path d="M8 22 h16 l-2.5 12 h-11 Z" fill="#b3541e"/></svg>'
+'<svg class="coffeemachine" viewBox="0 0 36 44"><path class="steam-puff" d="M13 10 q2 -3 0 -5.5" fill="none" stroke="#9db8b0" stroke-width="1.8" stroke-linecap="round"/><path class="steam-puff" style="animation-delay:0.8s" d="M21 10 q2 -3 0 -5.5" fill="none" stroke="#9db8b0" stroke-width="1.8" stroke-linecap="round"/><rect x="4" y="6" width="28" height="36" rx="3" fill="#38618c"/><rect x="9" y="11" width="18" height="9" rx="2" fill="#bfe3ea"/><circle cx="13" cy="26" r="2.6" fill="#ffd23e"/><circle cx="23" cy="26" r="2.6" fill="#e4572e"/><rect x="13" y="33" width="10" height="6" rx="1.5" fill="#fffaf0"/></svg>'
+'<svg class="cat" viewBox="0 0 48 28"><ellipse cx="24" cy="17" rx="14" ry="8" fill="#f2a541"/><circle cx="38" cy="11" r="7" fill="#f2a541"/><path d="M33 6 l-1 -5 l5 3 Z M41 5 l2 -5 l3 5 Z" fill="#f2a541"/><circle cx="40" cy="11" r="1.3" fill="#123332"/><path d="M11 14 q-8 -3 -7 -11" fill="none" stroke="#f2a541" stroke-width="3.4" stroke-linecap="round"/><path d="M17 24 v4 M31 24 v4" stroke="#d98a2b" stroke-width="3.4" stroke-linecap="round"/></svg></div>'
+'<div class="stamp" id="stamp">'+(ZH?'已诊断':'DIAGNOSED')+'</div>';
const idle=()=>{const i=Math.floor(Math.random()*6);say(i,workers[i].idle[0])};
banterTimer=setInterval(idle,5200)}
async function runDiag(e){e.preventDefault();const url=document.getElementById('url').value.trim();const out=document.getElementById('result');out.innerHTML=ZH?'<p>办公室开工了…</p>':'<p>Office is on it…</p>';trackShipsiteEvent('task_start',{});
clearInterval(banterTimer);const stamp=document.getElementById('stamp');if(stamp)stamp.classList.remove('hit');
let stage=0;const t0=Date.now();const tick=setInterval(()=>{const done=Math.min(6,stage);setScore(Math.round(done/6*100)+'%',ZH?'办公室进度':'Office progress',0,done+'/6',((Date.now()-t0)/1000).toFixed(1)+'s',done/6*100)},300);const activate=()=>{workers.forEach((w,i)=>{const el=document.getElementById('w'+i);if(!el)return;el.className='worker'+(i<stage?' done':i===stage?' working':'');el.querySelector('.lamp-label').textContent=i<stage?(ZH?'全部通过':'All clear'):i===stage?(ZH?'工作中':'Working'):(ZH?'等待中':'Waiting');setProg(i,i<stage?100:i===stage?60:0,i===stage?(ZH?ROLES[i].stepZh:ROLES[i].step):undefined)});say(stage,workers[stage].work,2600);const tk=document.getElementById('ticker');if(tk)tk.textContent=workers[stage].name+' · '+workers[stage].work;stage=(stage+1)%7};
activate();stageTimer=setInterval(activate,1500);
try{const r=await fetch('/api/diagnose',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({url})});const d=await r.json();
clearInterval(stageTimer);clearInterval(tick);
workers.forEach((w,i)=>{const el=document.getElementById('w'+i);el.className='worker done';const ri=r.ok&&d.roles?d.roles.find(x=>x.id===w.role):null;const ni=ri?ri.issues:0;el.querySelector('.lamp-label').textContent=!r.ok?(ZH?'未完成':'Not finished'):ni>0?(ZH?ni+' 个问题':ni+(ni===1?' issue':' issues')):(ZH?'全部通过':'All clear');const nums=el.querySelectorAll('.nums b');if(nums.length===3){nums[0].textContent=r.ok?(ZH?'完成':'Done'):'—';nums[1].textContent=ri?ri.checks:'—';nums[2].textContent=ri?ni:'—'}setProg(i,100,ZH?'完成':'Done')});
if(r.ok)setScore(d.score,ZH?'公开结构分 · 覆盖 '+d.coverage+'%':'Public-structure score · '+d.coverage+'% coverage',d.totalIssues,'6/6',((Date.now()-t0)/1000).toFixed(1)+'s',100);
if(stamp&&r.ok)setTimeout(()=>stamp.classList.add('hit'),250);
say(5,r.ok?(ZH?'判决如下，盖章！':'Verdict below. Stamped!'):(ZH?'这站查不了，看下面。':'Cannot check that one — see below.'),4200);
setTimeout(()=>say(0,d.quips&&d.quips[0]?d.quips[0]:workers[0].idle[0]),1400);
lastRun={runId:d.runId,host:d.host};if(!r.ok){trackShipsiteEvent('task_error',{reason:d.error||'provider_error'});out.innerHTML=`<div class="lock"><b>${d.error||'Could not diagnose that site.'}</b><p class="note">Free preview: 3 different sites per day. Rechecking the same site is free.</p></div>`;return}
const tp=typeof d.topProblem==='object'?d.topProblem:{title:d.topProblem,basis:'inferred',evidence:''};
const locked=Math.max(0,d.totalIssues-1);
const probedHtml=d.probed?'<p class="note">'+(ZH?'付费路径探测：':'Paid-path probes: ')+d.probed.map(p=>esc(p.path)+' → '+p.status+(p.signal?' ✓'+(p.prices&&p.prices.length?' '+esc(p.prices.join(', ')):''):'')).join(' · ')+'</p>':'';
let recheckNote=ZH?'本次为实时重查（非缓存）。':'Fresh recheck — fetched live, not cached.';
try{const prev=JSON.parse(localStorage.getItem('wg_last_'+d.host)||'null');
if(prev&&prev.at!==d.checkedAt){const ds=d.score-prev.score,di=d.totalIssues-prev.totalIssues;
recheckNote+=(ZH?' 与上次比：分数 '+(ds>0?'+':'')+ds+'，问题 '+(di>0?'+':'')+di+'。':' Vs last check: score '+(ds>0?'+':'')+ds+', issues '+(di>0?'+':'')+di+'.')}
localStorage.setItem('wg_last_'+d.host,JSON.stringify({score:d.score,totalIssues:d.totalIssues,at:d.checkedAt}))}catch(e){}
out.innerHTML=`<div class="card"><div class="score">${d.score}<small style="font-size:22px;color:var(--mut)">/100 ${ZH?'公开结构分':'public-structure score'} (${d.coverage}% ${ZH?'覆盖':'coverage'})</small></div>
<p><span class="tag">Coverage ${d.coverage}% (public signals)</span> <span class="tag">Demand ceiling: ${esc((d.demandCeiling||d.ceiling).label)}</span> <span class="tag">Monetization ceiling: ${esc(d.monetizationCeiling?d.monetizationCeiling.label:'—')}</span></p>
<p><b>Demand ceiling:</b> ${esc((d.demandCeiling||d.ceiling).reason)}</p>
${d.monetizationCeiling?'<p><b>Monetization ceiling:</b> '+esc(d.monetizationCeiling.reason)+'</p>':''}
<p><b>Verdict:</b> ${esc(d.verdict)}</p>
<p><b>${d.totalIssues>0?'Top problem':'Blockers'}</b> <span class="tag">${esc(tp.basis)}</span>: ${esc(tp.title)}</p>
${tp.evidence?'<p class="note">Evidence: '+esc(tp.evidence)+'</p>':''}
${probedHtml}<p class="note">${recheckNote}</p>
<div class="lock"><b>${locked>0?locked+(locked===1?' more issue locked':' more issues locked'):'Full evidence locked'}</b>
<p class="note">The full report includes every issue with evidence, fix work orders you can paste to your AI, and competitor ceiling data. Free checks only public structure; paid reports use demand data.</p>
<p><button class="btn" onclick="checkout('single')">Unlock full report — $4.90</button> <button class="btn ghost" onclick="checkout('guard')">Become a Guard — $9/mo</button></p>
<p class="note">Secure checkout by Waffo. If a paid report cannot be generated, it is refunded in full.</p></div>
<div class="sharecard"><b>${ZH?'分享这份成绩单':'Share this result'}</b><p class="note">${esc(d.host)} · ${d.score}/100 · ${esc(d.verdict)}</p>
<div class="rowbtns"><button class="btn ghost" type="button" onclick="shareResult()">Share / copy summary</button><button class="btn ghost" type="button" onclick="downloadCard()">Download result card (PNG)</button></div>
<p class="note" id="sharemsg" role="status"></p></div></div>`;
window.__wgShare={host:d.host,score:d.score,verdict:d.verdict,coverage:d.coverage,issues:d.totalIssues};trackShipsiteEvent('task_complete',{});
}catch(err){clearInterval(stageTimer);clearInterval(tick);workers.forEach((w,i)=>{document.getElementById('w'+i).className='worker'});trackShipsiteEvent('task_error',{reason:'provider_error'});out.innerHTML=ZH?'<p>网络错误，再试一次。</p>':'<p>Network error. Try again.</p>'}}
const f=document.getElementById('diagform');if(f)f.addEventListener('submit',runDiag);
let lastRun=null;
async function checkout(tier){
const payload={tier};if(lastRun){payload.runId=lastRun.runId;payload.url=lastRun.host}
try{const r=await fetch('/api/checkout',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(payload)});const d=await r.json();
if(!r.ok){alert(d.error==='store_not_ready'||d.error==='test_mode_owner_only'?'Checkout is opening very soon — email hello@websitegrader.online and we will notify you.':(d.hint||d.error||'Checkout failed.'));return}
localStorage.setItem('wg_order',JSON.stringify({order_id:d.order_id,access_token:d.access_token,tier:d.tier}));
location.href=d.checkout_url}catch(e){alert('Network error. Try again.')}}
function esc(x){return String(x??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
async function loadReport(){const el=document.getElementById('report');if(!el)return;
let saved=null;try{saved=JSON.parse(localStorage.getItem('wg_order')||'null')}catch(e){}
const frag=new URLSearchParams(location.hash.slice(1));
if(frag.get('order_id')&&frag.get('access_token')){saved={order_id:frag.get('order_id'),access_token:frag.get('access_token')};localStorage.setItem('wg_order',JSON.stringify(saved))}
if(!saved){try{const r=await fetch('/api/report');const d=await r.json();if(d.paid&&d.report){renderReport(el,d,{order_id:'',access_token:''});return}}catch(e){}
el.innerHTML='<div class="lock"><b>No report access in this browser.</b><p class="note">Sign in with Google if you claimed your report, or open your access link. Lost access? Email hello@websitegrader.online with your payment email.</p><p><a class="btn" href="/api/auth/google/start?returnTo=/report/">Sign in with Google</a> <a class="btn ghost" href="/pricing/">See pricing</a></p></div>';return}
el.innerHTML='<p>Checking payment…</p>';
for(let i=0;i<12;i++){try{const r=await fetch('/api/report?order_id='+encodeURIComponent(saved.order_id)+'&access_token='+encodeURIComponent(saved.access_token));const d=await r.json();
if(d.paid&&d.report){renderReport(el,d,saved);return}
if(d.paid&&d.needs_site){el.innerHTML='<div class="lock"><b>Payment confirmed.</b><p class="note">Which site should this report cover?</p><form id="bindform"><input id="bindurl" type="text" placeholder="yoursite.com" aria-label="Site for this report"> <button class="btn" type="submit">Generate my report</button></form><div id="bindmsg"></div></div>';
document.getElementById('bindform').addEventListener('submit',async(e)=>{e.preventDefault();const m=document.getElementById('bindmsg');m.textContent='Generating…';
try{const r2=await fetch('/api/recheck',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({order_id:saved.order_id,access_token:saved.access_token,url:document.getElementById('bindurl').value})});const nd=await r2.json();
if(!r2.ok){m.textContent=nd.error||'Could not generate report.';return}renderReport(el,nd,saved)}catch(err){m.textContent='Network error.'}});return}
if(d.paid&&d.expired){el.innerHTML='<div class="lock"><b>This report access has expired.</b><p><a class="btn" href="/pricing/">Become a Guard</a></p></div>';return}
if(!r.ok){el.innerHTML='<div class="lock"><b>Access link not recognized.</b><p class="note">Email hello@websitegrader.online with your payment email.</p></div>';return}
el.innerHTML='<p>Payment received check '+(i+1)+'… if you just paid, this can take a few seconds.</p>';
}catch(e){}
await new Promise(res=>setTimeout(res,2500))}
el.innerHTML='<div class="lock"><b>Payment not confirmed yet.</b><p class="note">If you completed checkout, wait a minute and reload. Still stuck? Email hello@websitegrader.online.</p></div>'}
function renderReport(el,d,saved){const rep=d.report;const link=location.origin+'/report/#order_id='+saved.order_id+'&access_token='+saved.access_token;
const meta=d.tier==='single'?('Rechecks left: '+d.rechecks_left+' · access until '+new Date(d.expires_at).toLocaleDateString()):('Sites: '+(d.sites||[]).join(', ')+' ('+(d.sites||[]).length+'/'+d.site_cap+') · unlimited rechecks · renews monthly');
el.innerHTML='<div class="card"><div class="score">'+rep.score+'<small style="font-size:22px;color:var(--mut)">/100 public-structure score ('+rep.coverage+'% coverage)</small></div>'
+'<p><span class="tag">'+esc(d.tier)+'</span> <span class="tag">Coverage '+rep.coverage+'%</span> <span class="tag">Demand ceiling: '+esc((rep.demandCeiling||rep.ceiling).label)+'</span>'+(rep.monetizationCeiling?' <span class="tag">Monetization ceiling: '+esc(rep.monetizationCeiling.label)+'</span>':'')+'</p>'
+'<p><b>Demand ceiling:</b> '+esc((rep.demandCeiling||rep.ceiling).reason)+'</p>'
+(rep.monetizationCeiling?'<p><b>Monetization ceiling:</b> '+esc(rep.monetizationCeiling.reason)+'</p>':'')
+(rep.probed?'<p class="note">Paid-path probes: '+rep.probed.map(p=>esc(p.path)+' → '+p.status+(p.signal?' ✓':'')).join(' · ')+'</p>':'')
+'<p><b>Verdict:</b> '+esc(rep.verdict)+'</p><p class="note">'+esc(meta)+'</p>'
+(saved.access_token?'<p class="note">Bookmark your access link: <a href="'+link+'">'+link+'</a></p>':'<p class="note">Bound to your Google account — sign in on any browser to open it.</p>')
+'<form id="recheckform"><input id="recheckurl" type="text" placeholder="yoursite.com" value="'+esc(rep.host||'')+'" aria-label="Site to recheck"> <button class="btn" type="submit">Recheck</button></form><div id="recheckmsg"></div></div>'
+'<h2>Full evidence & fix work orders ('+rep.issues.length+')</h2>'
+(rep.issues.length?rep.issues.map((it,i)=>'<div class="card" style="margin:12px 0"><h3>'+(i+1)+'. '+esc(it.title)+' <span class="tag">severity '+it.sev+'/3</span>'+(it.basis?' <span class="tag">'+esc(it.basis)+'</span>':'')+(it.role?' <span class="tag">'+esc(it.role)+'</span>':'')+'</h3><p><b>Evidence:</b> '+esc(it.evidence)+'</p><p><b>Work order:</b> '+esc(it.fix)+'</p></div>').join(''):'<p>No structural problems found in public signals.</p>');
document.getElementById('recheckform').addEventListener('submit',async(e)=>{e.preventDefault();const m=document.getElementById('recheckmsg');m.textContent='Rechecking…';
try{const r=await fetch('/api/recheck',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({order_id:saved.order_id,access_token:saved.access_token,url:document.getElementById('recheckurl').value})});const nd=await r.json();
if(!r.ok){m.textContent=nd.error==='site_cap_reached'?'Site cap reached for your plan.':nd.error==='rechecks_exhausted'?'Both rechecks used. Become a Guard for unlimited rechecks.':nd.error==='single_site_only'?'This report covers '+nd.host+' only.':(nd.error||'Recheck failed.');return}
renderReport(el,nd,saved)}catch(err){m.textContent='Network error.'}})}
loadReport();

/* ---- Google sign-in + account panel ---- */
const PLAN_LABEL={free:ZH?'免费':'Free',single:ZH?'单站报告':'Single report',guard:'Guard','guard-plus':'Guard Plus'};
async function claimSavedOrder(){
  let saved=null;try{saved=JSON.parse(localStorage.getItem('wg_order')||'null')}catch(e){}
  if(!saved||!saved.order_id||!saved.access_token)return;
  try{await fetch('/api/auth/claim',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(saved)})}catch(e){}
}
function acctPanelHTML(d){
  const u=d.user||{};const plan=PLAN_LABEL[d.plan]||d.plan;
  const exp=d.expires_at?new Date(d.expires_at).toLocaleDateString():'—';
  const sites=(d.sites&&d.sites.length)?d.sites.join(', '):'—';
  const rechecks=d.rechecks_left===null||d.rechecks_left===undefined?(d.plan==='guard'||d.plan==='guard-plus'?(ZH?'不限':'Unlimited'):'—'):d.rechecks_left;
  return '<h3>'+esc(u.name||u.email||'')+'</h3><div class="em">'+esc(u.email||'')+'</div><dl>'
  +'<dt>'+(ZH?'套餐':'Plan')+'</dt><dd>'+esc(plan)+'</dd>'
  +'<dt>'+(ZH?'到期':'Expires')+'</dt><dd>'+esc(exp)+'</dd>'
  +'<dt>'+(ZH?'已绑定站点':'Bound sites')+'</dt><dd>'+esc(sites)+'</dd>'
  +'<dt>'+(ZH?'复检剩余':'Rechecks left')+'</dt><dd>'+esc(rechecks)+'</dd>'
  +'<dt>'+(ZH?'今日免费':'Free today')+'</dt><dd>'+d.free_used_today+' / '+d.free_limit+'</dd></dl>'
  +'<div class="rowbtns"><a class="btn" href="/report/">'+(ZH?'我的报告':'My report')+'</a>'
  +'<a class="btn ghost" href="/pricing/">'+(ZH?'升级':'Upgrade')+'</a>'
  +'<button class="btn ghost" id="signout">'+(ZH?'退出':'Sign out')+'</button></div>';
}
async function loadAccount(){
  const slot=document.getElementById('acct');const page=document.getElementById('accountpage');
  let d=null;try{const r=await fetch('/api/auth/me');d=await r.json()}catch(e){}
  if(!d||!d.signedIn){
    if(slot)slot.innerHTML='<a class="signin" href="/api/auth/google/start?returnTo='+encodeURIComponent(location.pathname)+'">'
      +'<svg width="17" height="17" viewBox="0 0 48 48" aria-hidden="true"><path fill="#FFC107" d="M43.6 20.1H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 8 3l5.7-5.7C34.3 6.1 29.3 4 24 4 13 4 4 13 4 24s9 20 20 20 20-9 20-20c0-1.3-.1-2.7-.4-3.9z"/><path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 8 3l5.7-5.7C34.3 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.1H42V20H24v8h11.3c-.8 2.3-2.3 4.3-4.1 5.6l6.2 5.2C36.9 39.2 44 34 44 24c0-1.3-.1-2.7-.4-3.9z"/></svg>'
      +(ZH?'Google 登录':'Sign in')+'</a>';
    if(page)page.innerHTML='<div class="lock"><b>'+(ZH?'还没登录。':'Not signed in.')+'</b><p class="note">'+(ZH?'用 Google 登录后，付费报告会绑定到你的账号，换浏览器也能看。':'Sign in with Google to bind paid reports to your account.')+'</p><p><a class="btn" href="/api/auth/google/start?returnTo=/account/">'+(ZH?'Google 登录':'Sign in with Google')+'</a></p></div>';
    return;
  }
  await claimSavedOrder();
  try{const r=await fetch('/api/auth/me');d=await r.json()}catch(e){}
  const u=d.user||{};const plan=PLAN_LABEL[d.plan]||d.plan;
  if(slot){
    slot.innerHTML='<button class="avatarbtn" id="avatarbtn" aria-haspopup="true">'
      +(u.picture?'<img src="'+esc(u.picture)+'" alt="">':'')
      +'<span>'+esc((u.name||u.email||'').split(' ')[0])+'</span>'
      +'<span class="planbadge'+(d.plan==='free'?' free':'')+'">'+esc(plan)+'</span></button>'
      +'<div class="acctpanel" id="acctpanel" hidden>'+acctPanelHTML(d)+'</div>';
    const btn=document.getElementById('avatarbtn'),panel=document.getElementById('acctpanel');
    btn.addEventListener('click',(e)=>{e.stopPropagation();panel.hidden=!panel.hidden});
    document.addEventListener('click',(e)=>{if(!panel.hidden&&!panel.contains(e.target))panel.hidden=true});
  }
  if(page)page.innerHTML='<div class="card" style="max-width:520px">'+acctPanelHTML(d)+'</div>';
  const so=document.getElementById('signout');
  if(so)so.addEventListener('click',async()=>{await fetch('/api/auth/logout',{method:'POST'});location.reload()});
}
loadAccount();

/* ---- audit 2026-12-29: result share card + email capture (real KV via /api/interest) ---- */
function shareText(){const s=window.__wgShare||{};return (s.host||'My site')+' scored '+(s.score??'—')+'/100 on Diagnosis Office — '+(s.verdict||'')+' Grade yours free: https://websitegrader.online/'}
async function shareResult(){const m=document.getElementById('sharemsg');const text=shareText();
try{if(navigator.share){await navigator.share({title:'Diagnosis Office result',text,url:'https://websitegrader.online/'});if(m)m.textContent='Shared.';return}}catch(e){if(e&&e.name==='AbortError')return}
try{await navigator.clipboard.writeText(text);if(m)m.textContent='Summary copied — paste it anywhere.'}catch(e){if(m)m.textContent=text}}
function downloadCard(){const s=window.__wgShare||{};const c=document.createElement('canvas');c.width=1200;c.height=630;const x=c.getContext('2d');
x.fillStyle='#0d1512';x.fillRect(0,0,1200,630);x.strokeStyle='#37d67a';x.lineWidth=6;x.strokeRect(24,24,1152,582);
x.fillStyle='#a7bcae';x.font='600 34px system-ui,sans-serif';x.fillText('Diagnosis Office · websitegrader.online',64,110);
x.fillStyle='#eef7f1';x.font='800 64px system-ui,sans-serif';x.fillText(String(s.host||'Your site').slice(0,28),64,210);
x.fillStyle='#37d67a';x.font='900 190px system-ui,sans-serif';x.fillText(String(s.score??'—'),64,430);
x.fillStyle='#a7bcae';x.font='600 40px system-ui,sans-serif';x.fillText('/100 public-structure score · '+(s.coverage??'—')+'% coverage · '+(s.issues??'—')+' issues',64,500);
x.fillStyle='#eef7f1';x.font='600 36px system-ui,sans-serif';
const words=String(s.verdict||'').split(' ');let line='',yy=560;for(const w of words){if((line+' '+w).length>58){x.fillText(line,64,yy);yy+=44;line=w}else line=line?line+' '+w:w}if(line&&yy<620)x.fillText(line,64,yy);
const a=document.createElement('a');a.download='diagnosis-'+String(s.host||'site').replace(/[^a-z0-9.-]/gi,'_')+'.png';a.href=c.toDataURL('image/png');a.click();
const m=document.getElementById('sharemsg');if(m)m.textContent='Result card downloaded.'}
document.querySelectorAll('.capture-form').forEach(form=>{form.addEventListener('submit',async(e)=>{e.preventDefault();
const email=form.querySelector('input[name=email]').value.trim();const msg=form.querySelector('.capture-msg');
if(msg)msg.textContent='Saving…';
try{const r=await fetch('/api/interest',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({tier:'notify',email,source:location.pathname})});
const d=await r.json().catch(()=>({}));
if(r.ok&&d.ok){form.querySelector('input[name=email]').value='';if(msg)msg.textContent='Saved — we will email you when new checks launch.'}
else if(msg)msg.textContent='Could not save that email. Check it and try again.'}
catch(err){if(msg)msg.textContent='Network error. Try again.'}})});
