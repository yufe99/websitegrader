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
.btn{background:#147a3e;color:#fff;border:0;padding:14px 22px;border-radius:12px;font-weight:800;cursor:pointer;font-size:16px;text-decoration:none;display:inline-block}
.btn:hover{background:#0f6633;color:#fff}
.nav a.btn{color:#fff;font-weight:800}
.tool input::placeholder{color:#93ac9c;opacity:1}
.btn.ghost{background:transparent;color:#5eeaa0;border:1px solid #5eeaa0}
.btn.ghost:hover{background:rgba(55,214,122,.12);color:#8ff5bb}
.nav a.btn.ghost{color:#8ff5bb}
/* ---- Diagnosis Office scene (ported from Space website-diagnosis-office) ---- */
.office{--wall:#dce8d8;--floor:#e8cf9f;--wood:#c98d5e;--wood-dark:#a06a3f;--oink:#123332;--ored:#e4572e;--ogreen:#2e9e5b;--oamber:#e8a100;position:relative;margin:22px 0 6px;border:2px solid rgba(18,51,50,.7);border-radius:24px;overflow:hidden;background:linear-gradient(180deg,var(--wall) 0,var(--wall) 72%,var(--floor) 72%,var(--floor) 100%);box-shadow:0 6px 0 rgba(18,51,50,.2);color:var(--oink);font-family:"Baloo 2",Inter,system-ui,sans-serif}
.office .walldecor{position:absolute;left:0;right:0;top:0;display:flex;justify-content:space-between;align-items:flex-start;padding:12px 24px;pointer-events:none}
.office .whiteboard{border:4px solid #8a6a45;border-radius:6px;background:rgba(255,255,255,.92);padding:6px 12px;font-size:12px;font-weight:700;color:#38618c;box-shadow:0 2px 4px rgba(18,51,50,.2)}
.office .whiteboard i{display:block;height:4px;border-radius:2px;margin-top:4px;background:rgba(228,87,46,.6);width:96px}
.office .whiteboard i+i{background:rgba(56,97,140,.5);width:64px}
.office .wallright{display:flex;align-items:flex-start;gap:16px}
.office .window{position:relative;width:96px;height:64px;overflow:hidden;border:4px solid #8a6a45;border-radius:6px;background:#bfe3ea}
.office .window .sun{position:absolute;right:8px;top:6px;width:24px;height:24px;border-radius:50%;background:#ffd23e}
.office .window .hill{position:absolute;left:0;bottom:0;width:100%;height:20px;background:#7fb069;clip-path:polygon(0 100%,35% 30%,65% 70%,100% 20%,100% 100%)}
.office .clock{width:56px;height:56px}
.office .scoreboard{position:relative;z-index:2;margin:104px auto 0;width:fit-content;max-width:94%;border:2px solid var(--oink);border-radius:16px;background:#123332;color:#f2ead8;padding:10px 18px;box-shadow:0 4px 0 rgba(18,51,50,.35)}
.office .scoreboard .row{display:flex;flex-wrap:wrap;justify-content:center;gap:4px 22px;text-align:center}
.office .scoreboard .num{font-size:24px;font-weight:800;line-height:1}
.office .scoreboard .num.hot{color:#ff9d7a}
.office .scoreboard .lab{font-size:10px;text-transform:uppercase;letter-spacing:.08em;opacity:.75}
.office .scoreboard .bar{margin-top:8px;height:8px;overflow:hidden;border-radius:99px;background:rgba(255,255,255,.2)}
.office .scoreboard .bar i{display:block;height:100%;width:0;border-radius:99px;background:#ffd23e;transition:width .3s}
.office .ticker{position:relative;z-index:2;margin:8px auto 0;min-height:24px;max-width:680px;padding:0 12px;text-align:center;font-size:14px;font-weight:700;color:var(--oink)}
.office .desks{position:relative;z-index:2;display:grid;grid-template-columns:repeat(3,1fr);gap:12px;padding:12px 16px 16px}
.worker{position:relative;display:flex;flex-direction:column;border:1px solid #e2d5bd;border-radius:16px;background:rgba(255,250,240,.88);padding:10px 10px 12px;box-shadow:0 3px 0 rgba(18,51,50,.12);transition:outline-color .2s}
.worker.working{outline:2px solid var(--oamber)}
.worker .bubblewrap{display:flex;min-height:56px;align-items:flex-start;justify-content:center;padding:0 2px}
.worker .bubble{position:relative;max-width:100%;border:2px solid var(--oink);border-radius:12px;background:#fff;padding:6px 10px;text-align:center;font-size:12px;font-weight:600;line-height:1.35;color:#123332;box-shadow:2px 2px 0 rgba(18,51,50,.25)}
.worker .bubble:after{content:"";position:absolute;left:50%;bottom:-7px;width:12px;height:12px;transform:translateX(-50%) rotate(45deg);border-bottom:2px solid var(--oink);border-right:2px solid var(--oink);background:#fff}
.worker .scene{position:relative;margin:0 auto;height:128px;width:100%;max-width:176px}
.worker .scene svg{width:100%;height:100%;display:block}
.worker .lamp{position:absolute;left:0;top:4px;width:12px;height:12px;border-radius:50%;border:1px solid rgba(0,0,0,.25);background:#b9c4be}
.worker.working .lamp{background:var(--oamber);box-shadow:0 0 8px var(--oamber);animation:lamp-pulse .8s ease-in-out infinite}
.worker.done .lamp{background:var(--ogreen);box-shadow:0 0 8px var(--ogreen)}
.worker .cardstamp{position:absolute;right:0;top:4px;display:none;border:2.5px solid var(--ogreen);border-radius:6px;background:rgba(255,255,255,.85);padding:1px 6px;font-size:11px;font-weight:800;text-transform:uppercase;letter-spacing:.04em;color:var(--ogreen)}
.worker.done .cardstamp{display:block;animation:stamp-in .45s cubic-bezier(.2,1.6,.4,1) both}
.worker .nameplate{margin-top:4px;text-align:center}
.worker .nameplate b{font-size:15px;line-height:1.25}
.worker .nameplate small{display:block;font-size:11px;color:#5d6f6a}
.worker .nums{margin-top:8px;display:grid;grid-template-columns:repeat(3,1fr);gap:6px}
.worker .nums div{border-radius:8px;background:rgba(18,51,50,.06);padding:4px 2px;text-align:center}
.worker .nums b{display:block;font-size:14px;line-height:1.2}
.worker .nums span{display:block;font-size:9px;text-transform:uppercase;letter-spacing:.04em;color:#5d6f6a;line-height:1.25}
.worker .prog{margin-top:8px}
.worker .prog .plabel{display:flex;justify-content:space-between;font-size:10.5px;font-weight:600;color:#5d6f6a}
.worker .prog .plabel b{font-size:12px;color:var(--oink)}
.worker .prog .pbar{margin-top:2px;height:10px;overflow:hidden;border-radius:99px;background:rgba(18,51,50,.12)}
.worker .prog .pbar i{display:block;height:100%;width:0;border-radius:99px;background:var(--oamber);transition:width .3s}
.worker.done .prog .pbar i{background:var(--ogreen)}
.office .floorstrip{position:relative;height:44px}
.office .floorstrip .plant{position:absolute;left:16px;bottom:4px;width:32px;height:36px;animation:sway 3.4s ease-in-out infinite;transform-origin:50% 100%}
.office .floorstrip .coffeemachine{position:absolute;right:16px;bottom:4px;width:36px;height:44px}
.office .floorstrip .cat{position:absolute;bottom:2px;width:48px;height:28px;animation:walk-across 26s linear infinite}
.office .stamp{position:absolute;right:26px;bottom:64px;z-index:3;border:3px solid var(--ored);color:var(--ored);background:rgba(255,255,255,.85);font-weight:900;letter-spacing:.12em;padding:6px 14px;border-radius:8px;transform:rotate(-12deg) scale(2.2);opacity:0;pointer-events:none}
.office .stamp.hit{animation:stamp-in .45s cubic-bezier(.2,1.6,.4,1) both}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-2.5px)}}
@keyframes type-left{0%,100%{transform:rotate(0)}50%{transform:rotate(-16deg)}}
@keyframes type-right{0%,100%{transform:rotate(-14deg)}50%{transform:rotate(2deg)}}
@keyframes jump-alert{0%,100%{transform:translateY(0)}30%{transform:translateY(-9px) rotate(-3deg)}60%{transform:translateY(-2px) rotate(2deg)}}
@keyframes scratch{0%,100%{transform:rotate(0)}25%{transform:rotate(-7deg)}75%{transform:rotate(5deg)}}
@keyframes stamp-in{0%{transform:scale(2.4) rotate(-24deg);opacity:0}60%{transform:scale(.92) rotate(-12deg);opacity:1}100%{transform:scale(1) rotate(-12deg);opacity:1}}
@keyframes bubble-pop{0%{transform:scale(.7) translateY(4px);opacity:0}100%{transform:scale(1) translateY(0);opacity:1}}
@keyframes lamp-pulse{0%,100%{opacity:1}50%{opacity:.35}}
@keyframes code-scroll{0%{transform:translateY(0)}100%{transform:translateY(-14px)}}
@keyframes steam{0%{transform:translateY(0);opacity:.7}100%{transform:translateY(-9px);opacity:0}}
@keyframes sway{0%,100%{transform:rotate(-2deg)}50%{transform:rotate(2deg)}}
@keyframes walk-across{0%{left:-4%;transform:scaleX(1)}48%{transform:scaleX(1)}50%{left:96%;transform:scaleX(-1)}98%{transform:scaleX(-1)}100%{left:-4%;transform:scaleX(1)}}
@keyframes prop-sweep{0%,100%{transform:rotate(-14deg)}50%{transform:rotate(16deg)}}
@keyframes stamp-slam{0%,68%,100%{transform:translateY(0) rotate(0)}80%{transform:translateY(5px) rotate(-8deg)}90%{transform:translateY(-3px) rotate(3deg)}}
@keyframes thumb-scroll{0%,100%{transform:translateY(0)}50%{transform:translateY(-4.5px)}}
@keyframes calc-tap{0%,100%{transform:translateY(0)}50%{transform:translateY(1.8px)}}
@keyframes bead-slide{0%,100%{transform:translateX(0)}50%{transform:translateX(3.4px)}}
@keyframes point-sweep{0%,100%{transform:rotate(-11deg)}50%{transform:rotate(15deg)}}
@keyframes head-scan{0%,100%{transform:rotate(-4.5deg)}50%{transform:rotate(4.5deg)}}
@keyframes clock-spin{from{transform:rotate(0)}to{transform:rotate(360deg)}}
@keyframes yawn{0%,60%,100%{transform:scaleY(.2);opacity:0}72%,86%{transform:scaleY(1);opacity:1}}
@keyframes zzz-float{0%,55%{transform:translateY(0);opacity:0}70%{opacity:.9}95%,100%{transform:translateY(-10px);opacity:0}}
.sig-sweep{animation:prop-sweep 1.1s ease-in-out infinite;transform-box:fill-box;transform-origin:20% 90%}
.sig-stamp{animation:stamp-slam 1.7s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 100%}
.sig-thumb{animation:thumb-scroll .55s ease-in-out infinite}
.sig-calc{animation:calc-tap .42s ease-in-out infinite}
.sig-bead{animation:bead-slide .72s ease-in-out infinite}
.sig-bead-alt{animation:bead-slide .72s ease-in-out infinite reverse}
.sig-point{animation:point-sweep 1.35s ease-in-out infinite;transform-box:fill-box;transform-origin:0 50%}
.sig-scan{animation:head-scan 1.9s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 92%}
.clock-minute{animation:clock-spin 60s linear infinite;transform-box:fill-box;transform-origin:50% 100%}
.clock-hour{animation:clock-spin 720s linear infinite;transform-box:fill-box;transform-origin:50% 100%}
.yawn-mouth{animation:yawn 9s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 50%}
.zzz{animation:zzz-float 9s ease-in-out infinite}
.steam-puff{animation:steam 2.3s ease-out infinite}
.anim-bob{animation:bob .9s ease-in-out infinite}
.anim-jump{animation:jump-alert .7s ease-in-out 3}
.anim-scratch{animation:scratch 1.1s ease-in-out infinite;transform-origin:50% 85%}
.anim-bubble{animation:bubble-pop .25s ease-out both}
.worker .body{transform-box:fill-box;transform-origin:50% 100%}
.worker.working .body{animation:bob .9s ease-in-out infinite}
.worker.done .body{animation:jump-alert .7s ease-in-out 3}
.worker .arm-l,.worker .arm-r{transform-box:fill-box}
.worker .arm-l{transform-origin:90% 10%}
.worker .arm-r{transform-origin:10% 10%}
.worker.working .arm-l{animation:type-left .32s ease-in-out infinite}
.worker.working .arm-r{animation:type-right .32s ease-in-out infinite}
.worker.done .arm-l{transform:rotate(38deg)}
.worker.done .arm-r{transform:rotate(-38deg)}
.worker .code{ }
.worker.working .code{animation:code-scroll .9s linear infinite}
.worker .mouth-work,.worker .brows{display:none}
.worker.working .mouth-idle{display:none}
.worker.working .mouth-work,.worker.working .brows{display:block}
@media(max-width:900px){.office .desks{grid-template-columns:repeat(2,1fr)}.office .whiteboard{display:none}.office .scoreboard{margin-top:88px}}
@media(max-width:520px){.office .desks{grid-template-columns:repeat(2,1fr);gap:8px;padding:10px}.office .window{display:none}.office .scoreboard{margin-top:76px}.worker .scene{height:104px}}
@media(prefers-reduced-motion:reduce){.office *{animation:none!important}}
.score{font-size:64px;font-weight:900;color:var(--acc)}.lock{background:#0a100d;border:1px dashed var(--line);border-radius:14px;padding:18px;margin-top:14px}
.price{font-size:42px;font-weight:900}.best{outline:2px solid var(--acc);position:relative}.badge{position:absolute;top:-12px;right:16px;background:#147a3e;color:#fff;padding:2px 10px;border-radius:99px;font-weight:800;font-size:13px}
footer{border-top:1px solid var(--line);color:var(--mut)}footer .nav a{font-size:14px}
table{border-collapse:collapse;width:100%}td,th{border:1px solid var(--line);padding:9px;text-align:left}
.note{color:var(--mut);font-size:14px}.tag{display:inline-block;background:var(--panel2);border:1px solid var(--line);padding:2px 10px;border-radius:99px;font-size:13px;color:var(--mut)}
.acct{position:relative;display:inline-flex;align-items:center}
.acct .signin{display:inline-flex;align-items:center;gap:8px;background:#fff;color:#1f2937;border:1px solid #d1d5db;padding:8px 14px;border-radius:99px;font-weight:700;font-size:14px;text-decoration:none;cursor:pointer}
.acct .signin:hover{background:#f3f4f6;color:#111827}
.nav a.signin{color:#1f2937}
.acct .avatarbtn{display:inline-flex;align-items:center;gap:8px;background:var(--panel2);border:1px solid var(--line);color:var(--ink);padding:5px 12px 5px 5px;border-radius:99px;cursor:pointer;font-size:14px;font-weight:700}
.acct .avatarbtn img{width:28px;height:28px;border-radius:50%;display:block}
.acct .planbadge{background:#147a3e;color:#fff;border-radius:99px;padding:1px 9px;font-size:12px;font-weight:800}
.acct .planbadge.free{background:var(--panel);color:var(--mut);border:1px solid var(--line)}
.acctpanel{position:absolute;right:0;top:calc(100% + 10px);width:300px;max-width:88vw;background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:18px;box-shadow:0 18px 44px rgba(0,0,0,.5);z-index:30;color:var(--ink)}
.acctpanel h3{margin:0 0 2px;font-size:16px}.acctpanel .em{color:var(--mut);font-size:13px;word-break:break-all}
.acctpanel dl{display:grid;grid-template-columns:auto 1fr;gap:6px 14px;margin:14px 0;font-size:14px}
.acctpanel dt{color:var(--mut)}.acctpanel dd{margin:0;text-align:right;font-weight:700}
.acctpanel .rowbtns{display:flex;gap:8px;flex-wrap:wrap}.acctpanel .rowbtns .btn{padding:9px 14px;font-size:14px}
html{scroll-padding-top:96px}h1,h2,h3,[id]{scroll-margin-top:96px}main{padding-top:44px}
"""


JS="""

const ZH=document.documentElement.lang.startsWith('zh');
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
async function runDiag(e){e.preventDefault();const url=document.getElementById('url').value.trim();const out=document.getElementById('result');out.innerHTML=ZH?'<p>办公室开工了…</p>':'<p>Office is on it…</p>';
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
lastRun={runId:d.runId,host:d.host};if(!r.ok){out.innerHTML=`<div class="lock"><b>${d.error||'Could not diagnose that site.'}</b><p class="note">Free preview: 3 different sites per day. Rechecking the same site is free.</p></div>`;return}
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
<p><button class="btn" onclick="checkout('single')">Unlock full report — $4.90</button> <button class="btn ghost" onclick="checkout('guard')">Become a Guard — $9/mo</button></p></div></div>`;
}catch(err){clearInterval(stageTimer);clearInterval(tick);workers.forEach((w,i)=>{document.getElementById('w'+i).className='worker'});out.innerHTML=ZH?'<p>网络错误，再试一次。</p>':'<p>Network error. Try again.</p>'}}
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
+(rep.probed?'<p class="note">Paid-path probes: '+rep.probed.map(p=>esc(p.path)+' \u2192 '+p.status+(p.signal?' \u2713':'')).join(' \u00b7 ')+'</p>':'')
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
"""

def page(title,desc,path,body,lang="en",extra=""):
    canon=BASE+path
    alt='<link rel="alternate" hreflang="en" href="'+BASE+'/"><link rel="alternate" hreflang="zh-CN" href="'+BASE+'/zh/"><link rel="alternate" hreflang="x-default" href="'+BASE+'/">'
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canon}">{alt}
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{canon}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/style.css?v=20261225-fish">{extra}
<!-- GA4/Clarity placeholders: insert measurement IDs when issued -->
</head><body><header><nav class="nav"><a class="logo" href="/">Diagnosis<span>Office</span></a>
<a href="/website-health-check/">Health Check</a><a href="/website-checker/">Checker</a><a href="/seo-website-grader/">SEO Grader</a><a href="/blog/">Blog</a><a href="/pricing/">Pricing</a><span class="sp"></span>
<a href="/">EN</a><a href="/zh/">中文</a><span class="acct" id="acct"></span><a class="btn" style="padding:9px 16px" href="/#tool">Grade my site</a></nav></header>
<main>{body}</main><footer><nav class="nav"><span>© 2026 Diagnosis Office</span><a href="/about/">About</a><a href="/contact/">Contact</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><a href="/pricing/">Pricing</a><a href="/seo-website-grader/">SEO Website Grader</a><a href="/website-health-check/">Health Check</a><a href="/website-checker/">Website Checker</a><span>hello@websitegrader.online</span></nav></footer>
<script src="/assets/app.js?v=20261226-noprompt" defer></script></body></html>"""

TOOL="""<section class="tool" id="tool"><h2 style="margin-top:0">Grade your site — free preview</h2>
<p class="note">3 different sites per day, no sign-in. Rechecking the same site is free. You get the structure score, demand-ceiling verdict and the top problem. Full evidence and fix work orders are in the paid report.</p>
<form id="diagform"><input id="url" type="text" placeholder="yoursite.com" required aria-label="Website URL"><button class="btn" type="submit">Run diagnosis</button></form>
<div class="office" id="office"></div><div id="result"></div></section>"""

PRICING_CARDS="""<div class="grid">
<div class="card"><h3>Free preview</h3><div class="price">$0</div><p>3 different sites/day. Structure score, demand-ceiling verdict, top problem. No sign-in.</p><a class="btn ghost" href="/#tool">Try free</a></div>
<div class="card"><h3>Single-site full report</h3><div class="price">$4.90</div><p>One-time. 1 site, full evidence + fix work orders, 2 rechecks within 30 days.</p><button class="btn" onclick="checkout('single')">Unlock full report</button><p class="note">Secure checkout by Waffo. Report unlocks in your browser right after payment.</p></div>
<div class="card"><h3>Guard</h3><div class="price">$9<small>/mo</small></div><p>Up to 5 sites, unlimited rechecks, regression alerts (pricing page, robots, checkout), monthly review. Cancel anytime.</p><button class="btn" onclick="checkout('guard')">Become a Guard</button><p class="note">Secure checkout by Waffo. Auto-renews monthly; cancel anytime by email.</p></div>
<div class="card best"><span class="badge">Best value</span><h3>Guard Plus</h3><div class="price">$19<small>/mo</small></div><p>Up to 20 sites, unlimited rechecks, regression alerts, monthly portfolio review. Cancel anytime.</p><button class="btn" onclick="checkout('guard-plus')">Become a Guard Plus</button><p class="note">Secure checkout by Waffo. Auto-renews monthly; cancel anytime by email.</p></div>
</div><p class="note">Free checks use public structure signals only. Paid reports unlock the full evidence, every issue, and fix work orders for your site; demand-data enrichment (search volume, CPC) is planned and will be added to paid reports as it rolls out. We diagnose and write the work orders; your AI or developer applies the fixes. We never promise revenue — only verifiable intermediate metrics.</p>"""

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

seo_body=f"""<h1>SEO website grader</h1>
<p class="lede">Grade the SEO side of your site — indexing, robots, sitemap, inner pages — then see whether the traffic it can win is worth money. Start with the free preview:</p>
{TOOL}
<h2>What the SEO grade checks</h2>
<p>Most SEO graders score tags: title length, meta description, heading order, image alt text. Those matter, but they are not what silently kills small sites. Our inspector starts with the signals that decide whether Google can index you at all, then works inward:</p>
<ul>
<li><strong>Indexing signals:</strong> robots.txt reachability and rules, meta robots tags (exactly one, saying index,follow — a preview build's noindex baked into production is the classic silent killer), and canonical tags pointing at the real domain, not a preview URL.</li>
<li><strong>Sitemap health:</strong> sitemap.xml reachable, listing the pages you actually want indexed — no preview domains, no dead URLs, no missing money pages.</li>
<li><strong>Inner-page structure:</strong> do your tool and landing pages exist as real indexable pages with their own titles, linked from first-screen navigation — or is everything crammed on the homepage and in the footer, where neither users nor crawlers find it?</li>
<li><strong>First screen:</strong> title, one-line explanation, and the tool itself above the fold. A page that ranks but buries its tool loses the click it just won.</li>
</ul>
<h2>SEO grade vs monetization diagnosis</h2>
<p>Here is the part tag-checkers skip: a site can pass every SEO check, rank first, and still make nothing — because the keyword's demand ceiling is tiny, or every competitor on the front page is free and unlimited, so your paywall is a signpost to rivals. That is why the same free preview also returns a <strong>demand-ceiling verdict</strong> and checks the money path: pricing page present with visible prices, checkout links alive and in production mode, free tier not so generous that regular users never need to pay.</p>
<p>Think of it as two questions. The SEO grade asks: <em>can search engines find, index, and rank these pages?</em> The monetization diagnosis asks: <em>if they do, is the traffic worth anything, and can visitors actually pay?</em> Fixing the first while ignoring the second is how you get a 90+ score and $0 revenue — a case we teardown in <a href="/blog/ranked-first-making-zero/">Ranked #1 on Google, still making $0</a>, and the indexing half in <a href="/blog/robots-noindex-silent-killer/">Robots + noindex: the silent traffic killer</a>.</p>
<h2>How grading works</h2>
<p>Paste your URL above. Six specialists inspect public signals — homepage, robots.txt, sitemap, pricing page, checkout path, competitor free-ness — and every conclusion is tagged measured, data-supported, or inferred, with coverage shown. No fake-precision scores. The free preview (3 different sites/day, no sign-in) gives the structure score, the demand-ceiling verdict, and the top problem. The <a href="/pricing/">$4.90 full report</a> unlocks the complete evidence and fix work orders your AI or developer can execute, with rechecks to verify each fix; Guard plans recheck unlimited so a robots or pricing regression gets caught the week it happens, not the quarter after.</p>
<p>We diagnose and write the work orders; we never modify your site, and we never promise rankings or revenue — only verifiable intermediate metrics: indexed or not, reachable or not, priced or not.</p>
<h2>Related checks</h2>
<p><a href="/website-health-check/">Website health check</a> · <a href="/website-checker/">Website checker</a> · <a href="/pricing/">Pricing</a> · <a href="/blog/">Diagnosis blog</a></p>"""
w("seo-website-grader/index.html",page("SEO Website Grader — Indexing, Robots, Sitemap & Demand Ceiling | Diagnosis Office","Grade your site's SEO foundations — indexing signals, robots.txt, sitemap, inner pages — plus the demand-ceiling verdict tag-checkers skip. Free preview, 3 sites/day.","/seo-website-grader/",seo_body,extra=schema))

FAQ="""<h2>FAQ</h2>
<h3>What does the free preview include?</h3><p>3 different sites per day, no sign-in: structure score, demand-ceiling verdict and the top problem. Rechecking the same site is free.</p>
<h3>What does the $4.90 report unlock?</h3><p>That site's full evidence and fix work orders, plus 2 rechecks within 30 days so you can verify your fixes.</p>
<h3>Guard vs Guard Plus?</h3><p>Guard covers up to 5 sites, Guard Plus up to 20. Both recheck unlimited — only the site count is capped.</p>
<h3>How do I cancel?</h3><p>Email hello@websitegrader.online with subject 'Cancel' at least 24 hours before renewal. Access runs to the end of the paid period.</p>
<h3>Do you fix my site for me?</h3><p>No — we diagnose and write work orders your AI or developer can execute. We never promise revenue, only verifiable intermediate metrics.</p>"""
w("pricing/index.html",page("Pricing — Diagnosis Office","Free preview, $4.90 single-site full report, Guard $9/mo for 5 sites, Guard Plus $19/mo for 20 sites, unlimited rechecks.","/pricing/",f"<h1>Pricing</h1><p class='lede'>One-time reports include fixed rechecks. Guard subscriptions recheck unlimited — only the site count is capped.</p>{PRICING_CARDS}{FAQ}"))
w("account/index.html",page("Your account — Diagnosis Office","Your plan, expiry, bound sites and rechecks.","/account/","<h1>Your account</h1><div id='accountpage'><p>Loading…</p></div>",extra='<meta name="robots" content="noindex">'))
w("report/index.html",page("Your report — Diagnosis Office","Your unlocked diagnosis report: full evidence and fix work orders.","/report/","<h1>Your report</h1><div id='report'><p>Loading…</p></div>",extra='<meta name="robots" content="noindex">'))

for slug,title,body in [
("about","About — Diagnosis Office","<h1>About Diagnosis Office</h1><p>We run a portfolio of small tool sites ourselves. After auditing twenty of them, we found the same pattern: sites that score well, rank well, and still make almost nothing. Diagnosis Office turns that scar tissue into a checker: demand ceiling, pricing structure, payment consistency, first-screen conversion.</p><p>We diagnose and write fix work orders your AI can execute. We do not apply fixes for you, and we never promise revenue.</p><p>Contact: <a href='mailto:hello@websitegrader.online'>hello@websitegrader.online</a></p>"),
("contact","Contact — Diagnosis Office","<h1>Contact</h1><p>Email us at <a href='mailto:hello@websitegrader.online'>hello@websitegrader.online</a>. We reply within two business days.</p>"),
("privacy","Privacy Policy — Diagnosis Office","<h1>Privacy Policy</h1><p>Last updated 2026-12-25.</p><h2>What we collect</h2><p>URLs you submit for diagnosis, diagnosis results, and email addresses you give us for launch access or reports. If you sign in with Google, we store your name, email and avatar to show your plan and bind your paid reports to your account. Free-preview quota uses a hashed IP identifier, reset daily.</p><h2>What we do not do</h2><p>We do not sell personal data. We fetch only public pages of sites you submit. Payments are processed by Waffo; we never see your card details. Paid reports may use third-party demand data providers.</p><h2>Your data rights</h2><p>You can ask us at any time to show you the personal data we hold about you, correct anything inaccurate, delete your data, or close your account entirely. Email <a href='mailto:hello@websitegrader.online'>hello@websitegrader.online</a> from the address on your account and tell us which you want; we verify it is you and complete the request within 30 days. Deleting your account removes your sign-in profile and bound reports; payment records we must keep for tax and accounting are retained only as long as the law requires. You can also object to processing or ask for a copy of your data in a portable format.</p><h2>Contact</h2><p>hello@websitegrader.online</p>"),
("terms","Terms of Service — Diagnosis Office","<h1>Terms of Service</h1><p>Last updated 2026-12-25.</p><h2>Service</h2><p>Diagnosis Office provides website diagnosis reports and monitoring. Free preview: 3 different sites per day. Single-site report: $4.90 one-time, 1 site, 2 rechecks within 30 days. Guard: $9/month, up to 5 sites, unlimited rechecks. Guard Plus: $19/month, up to 20 sites, unlimited rechecks. Subscriptions can be cancelled anytime; To cancel auto-renewal, email hello@websitegrader.online with subject 'Cancel' at least 24 hours before the renewal date; access continues until the end of the paid period.</p><h2>Limits</h2><p>Reports are advisory. We do not guarantee traffic, rankings or revenue. You are responsible for changes you apply to your site.</p><h2>Access</h2><p>Paid access unlocks in the browser you paid from via a personal access link — bookmark it. If you lose it, email hello@websitegrader.online from your payment email and we will restore access.</p><h2>Refunds</h2><p>If a paid report cannot be generated, we refund it in full. Unused Guard subscriptions can be refunded within 14 days by emailing hello@websitegrader.online.</p><h2>Term and termination</h2><p>These terms apply while you use the service. You agree not to abuse it: no submitting sites you have no right to test in ways that burden third parties, no scraping or hammering our endpoints, no circumventing free quotas or paid limits, no using reports to mislead buyers, investors or reviewers, and no unlawful use. If you break these rules, we may warn you, throttle or suspend your access, cancel your subscription, or terminate your account, depending on severity; serious or repeated abuse can mean immediate termination without refund of the current period. You are responsible for losses your misuse causes us or third parties. You may stop using the service and cancel at any time as described above; sections on refunds, limits and responsibility survive termination.</p>")]:
    w(slug+"/index.html",page(title,title.split(" —")[0]+" Diagnosis Office","/"+slug+"/",body))

posts=[
("ranked-first-making-zero","Ranked #1 on Google, Still Making $0: The Demand Ceiling Problem","A site can rank first, score 90+, and earn nothing. The missing check is the demand ceiling: market size times willingness to pay.","""<p>One of our own audio tools ranked at the top for its core phrase. Structure score: 90. Revenue: effectively zero.</p><h2>Diagnosis</h2><p>The phrase gets about 2,900 US searches a month. The top competitors are all free, unlimited, no watermark, no sign-up. Our paid tier asked $3.99 to unlock what rivals give away.</p><h2>Disease class</h2><p>Demand ceiling. Ranking share of a tiny pool, multiplied by near-zero willingness to pay, equals nothing — no matter how good the pages are.</p><h2>Work order</h2><ul><li>Check competitor free-ness before building: if the front page is all free, your paywall is a signpost to rivals.</li><li>Estimate the ceiling: monthly volume × realistic click share × conversion × price. If the ceiling is single-digit dollars, hang it up or pivot to adjacent paid demand.</li><li>Adjacent demand exists: the same site added vocal remover, chord finder and audio-to-MIDI pages — categories where competitors charge monthly.</li></ul><p><a href='/#tool'>Grade your site's ceiling</a> before you spend another month polishing.</p>"""),
("robots-noindex-silent-killer","Robots.txt + Noindex: The Silent Traffic Killer","Two indexing signals contradicting each other can quietly erase a site from search. We found it on our own portfolio.","""<p>One of our video tools served a meta noindex,nofollow tag and a robots.txt Disallow: / at the same time — a preview build baked into production.</p><h2>Why it happens</h2><p>Templates hand-write meta tags while frameworks also emit them; preview environments leak into production builds; merges restore old files.</p><h2>Checklist</h2><ul><li>Fetch your homepage and count robots meta tags. Exactly one, saying index,follow.</li><li>Fetch /robots.txt. No blanket Disallow on production.</li><li>After every deploy, merge or restore, recheck both — plus pricing and payment status.</li></ul><p>Our inspector checks this on every diagnosis. <a href='/website-health-check/'>Run a health check</a>.</p>"""),
("pricing-page-404","Your Pricing Page Is a 404 (And Buyers Are Leaving)","A missing pricing page is the most expensive 404 on the internet. Real case from our portfolio audit.","""<p>During a 20-site audit, one site with real search traffic returned 404 on /pricing/. The checkout worked; nobody could find it.</p><h2>Why it matters</h2><p>Buyers compare plans before paying. No pricing page means no comparison, no trust, no sale — and ad or affiliate reviewers treat it as a low-quality signal.</p><h2>Work order</h2><ul><li>Build /pricing/ with parallel cards: free, monthly, yearly — big prices, buy buttons, no toggle hiding a price.</li><li>Link it from nav and footer on every page.</li><li>Keep price and entitlements identical across home, pricing, terms, privacy and FAQ.</li></ul><p><a href='/#tool'>Check your money path</a> in one preview.</p>"""),
("seo-page-grader","SEO Page Grader: What It Is and How to Score Your Page for Free","What an SEO page grader is, the signals it checks (indexing, robots, canonical, sitemap, internal structure), how to score a page for free, and the false positives to ignore.","""<p>An SEO page grader is a tool — or a checklist you run by hand — that scores a single URL on the signals search engines use to crawl, index and rank it. You paste a URL, it fetches the page plus its support files (robots.txt, sitemap.xml, HTTP headers), and returns a number with a list of problems. The number is the hook. The list is the product: which signals are blocking indexing, which are wasting the page's chance to rank, and what to fix first.</p>
<h2>What an SEO page grader actually inspects</h2>
<p>Tag checkers stop at title length and meta description. A useful grader starts one layer earlier — can this page be indexed at all — and works inward. Five layers matter most:</p>
<ul>
<li><strong>Indexing:</strong> the URL returns HTTP 200, there is exactly one meta robots tag and it says index,follow (not noindex), the X-Robots-Tag header agrees, and robots.txt does not block the path or the crawler.</li>
<li><strong>Canonical:</strong> exactly one rel=canonical, pointing at the page's own production URL — absolute, on the real domain, not a preview host and not an http/www variant that redirects.</li>
<li><strong>Sitemap:</strong> sitemap.xml is reachable, references the page, uses production URLs, and does not list dead or redirected URLs.</li>
<li><strong>Internal page structure:</strong> the page is linked from navigation or a hub page, has one clear H1, a logical heading order, a unique title and meta description, and enough descriptive internal links that crawlers can understand what it is about.</li>
<li><strong>Render and first screen:</strong> the main content and the tool or call to action exist in the served HTML (or render reliably), and a visitor can act without scrolling past a wall of boilerplate.</li>
</ul>
<p>Those five cover what most "SEO page grader" queries mean. Anything scored beyond them — keyword density, reading ease, image alt counts — is a proxy, not a ranking factor.</p>
<h2>How to score a page for free</h2>
<p>You do not need a paid subscription to grade one page. Run the checks in this order, because each one can invalidate everything after it:</p>
<ol>
<li><strong>Fetch the page with a plain HTTP client.</strong> Confirm a 200 status and look at the raw HTML, not the rendered DOM. If the body is an empty shell and the content arrives via JavaScript, note that as a render question, not an indexing failure.</li>
<li><strong>Count robots directives.</strong> Search the head for <code>name="robots"</code> and check the response headers for <code>X-Robots-Tag</code>. Two tags, one of them noindex, is the most common silent block we see. We wrote the full teardown in <a href="/blog/robots-noindex-silent-killer/">Robots.txt + Noindex: The Silent Traffic Killer</a>.</li>
<li><strong>Read /robots.txt.</strong> Make sure production is not disallowing the path, and that the sitemap line points at your live sitemap.</li>
<li><strong>Check the canonical tag.</strong> It should be a single absolute URL on your production domain matching the page you are grading. A canonical pointing at a preview deployment tells Google the real page is a duplicate of something it cannot reach.</li>
<li><strong>Open sitemap.xml and search for the URL.</strong> If it is missing, add it; if the sitemap lists preview domains or 404s, clean those first.</li>
<li><strong>Check internal links.</strong> Is the page reachable in two clicks from the homepage? If only the footer links to it, crawlers and users both treat it as an afterthought.</li>
</ol>
<p>If you want a machine to do those fetches for you, our <a href="/seo-website-grader/">SEO website grader</a> runs the indexing, robots, canonical, sitemap and inner-page checks on a free preview — three different sites a day, no sign-in, rechecks of the same site free. The <a href="/website-health-check/">website health check</a> adds the money-path checks: pricing page present, checkout reachable, demand ceiling. Grade a page in one minute and you get the top problem plus a structure score with an honest coverage percentage.</p>
<h2>Common false positives</h2>
<p>Graders are fetch-based, so they misread situations that look like problems but are not — and miss ones that look fine. The usual suspects:</p>
<ul>
<li><strong>Staging noindex baked into production.</strong> This is not a false positive, it is the real thing — but it is misdiagnosed as "Google hates the page". A preview template with noindex that ships in the build silently deindexes the whole site. Always count robots tags after every deploy.</li>
<li><strong>JavaScript-only content.</strong> A plain fetcher sees an empty body and flags "thin content". Google renders JavaScript, so the page may rank fine. Treat it as a warning, not a verdict, and test with Search Console's URL inspection.</li>
<li><strong>Canonical to a parameter or trailing-slash variant.</strong> Graders flag "canonical mismatch" when the page is fine and the variant redirects cleanly. Check that the redirect is 301 and not a loop before you change the tag.</li>
<li><strong>Sitemap omission.</strong> A page missing from sitemap.xml is not automatically deindexed; internal links can still get it crawled. Fix the sitemap for cleanliness, but do not panic about the ranking.</li>
<li><strong>Keyword density and readability scores.</strong> These are not ranking signals. A grader that docks points for a keyword appearing 0.8% instead of 1.2% is inventing precision. Ignore those lines.</li>
<li><strong>Score without demand.</strong> The biggest false positive is believing a high SEO score means the page will make money. A 95 can sit on a keyword nobody searches, or one where every competitor is free. That is why our preview also returns a demand-ceiling verdict — see <a href="/blog/ranked-first-making-zero/">Ranked #1 on Google, Still Making $0</a>.</li>
</ul>
<h2>The order that matters</h2>
<p>Fix indexing before anything else. A page blocked by robots.txt or a stray noindex cannot rank no matter how polished the title is. Then canonical and sitemap so the right URL is the one Google keeps. Then internal links so it gets crawled and understood. Only then worry about headings, titles and descriptions. Most people do it backwards — rewriting titles while the page is noindexed.</p>
<p>Run the checks above on your most important page today. If you want the same checks plus the money-path ones in one pass, start with the <a href="/seo-website-grader/">SEO website grader</a> or the <a href="/website-health-check/">website health check</a> — the free preview shows the structure score, the demand-ceiling verdict and the top problem, and the paid report writes the fix work orders.</p>""")]
from blog_posts2 import POSTS2
posts=posts+POSTS2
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
urls=["/","/website-health-check/","/website-checker/","/seo-website-grader/","/pricing/","/about/","/contact/","/privacy/","/terms/","/blog/","/zh/"]+[f"/blog/{s}/" for s,_,_,_ in posts]
w("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{BASE}{u}</loc></url>" for u in urls)+"</urlset>")
w("robots.txt",f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
w("llms.txt","# Diagnosis Office\nWebsite grader tool that diagnoses why a site is not making money: structure score, demand-ceiling verdict, monetization leaks, fix work orders.\n- Free preview: 3 sites/day at https://websitegrader.online/\n- Pricing: $4.90 single report; Guard $9/mo (5 sites); Guard Plus $19/mo (20 sites), unlimited rechecks.\n- SEO website grader: https://websitegrader.online/seo-website-grader/\n- Website health check: https://websitegrader.online/website-health-check/\n- Website checker: https://websitegrader.online/website-checker/\n- Blog: https://websitegrader.online/blog/\n"+"".join(f"- {t}: https://websitegrader.online/blog/{sl}/\n" for sl,t,_,_ in posts))
w("wrangler.toml",'name = "websitegrader"\ncompatibility_date = "2026-12-25"\npages_build_output_dir = "."\n\n[vars]\nWAFFO_ENVIRONMENT = "prod"\nWAFFO_STORE_ID = "STO_0neIRmKPvOi9rkZfBx5ncS"\nWAFFO_TEST_STORE_ID = "STO_0neIRmKPvOi9rkZfBx5ncS"\nGOOGLE_CLIENT_ID = "1001028322938-uqf8tttf276kitkjt2cltn871truugcg.apps.googleusercontent.com"\n# WAFFO_MERCHANT_ID: plain var set in Pages dashboard (per-merchant).\n# WAFFO_TEST_PRIVATE_KEY / WAFFO_PRIVATE_KEY / ADMIN_SETUP_TOKEN: Pages secrets, never in code.\n# GOOGLE_CLIENT_SECRET / SESSION_SECRET: Pages secrets, never in code.\n\n[[kv_namespaces]]\nbinding = "WG_KV"\nid = "5a4852756a524651a0f6154deb68b47a"\n\n[[durable_objects.bindings]]\nname = "WG_USAGE"\nclass_name = "UsageCounter"\nscript_name = "websitegrader-usage"\n')
print("done")
