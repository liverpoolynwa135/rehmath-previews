"""Photo walkthrough preview site: full-screen scenes with the business's own photos
as moving backgrounds, a job-photo gallery, a 3-step help finder and live opening hours."""
import json, pathlib, shutil, sys

AGENCY = "Rehmath Singh"
AGENCY_EMAIL = "rehmathbhullar@gmail.com"

HOT = open("/home/claude/site_v2.py").read().split('HOT = """', 1)[1].split('"""', 1)[0].replace("\\\\", "\\")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def page(b):
    data = json.dumps({k: b[k] for k in ("name", "tel", "phone", "hours", "problems", "chapters", "gallery", "urg", "q1", "q2", "msg")} | {"agencyEmail": AGENCY_EMAIL})
    n = esc(b["name"])
    th = b["theme"]
    chapters = "".join(
        f'''<section class="scene" id="{c['id']}" data-label="{esc(c['kicker'])}">
<div class="bg"><img src="img/{c['img']}" alt="{esc(c['alt'])}" loading="lazy"></div>
<div class="shade"></div>
<div class="inner"><p class="kick">{esc(c['kicker'])}</p><h2>{esc(c['title'])}</h2><p class="lede">{esc(c['text'])}</p>
<div class="tags">{''.join(f'<button type="button" class="tag" data-ask="{esc(s)}">{esc(s)} <span>&rarr;</span></button>' for s in c['services'])}</div></div>
</section>''' for c in b["chapters"])
    email_line = f'<p class="small">Email <a href="mailto:{b["email"]}">{b["email"]}</a></p>' if b.get("email") else ""
    return f"""<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{n} | {esc(b['trade'])} in {esc(b['area'])}</title>
<meta name="claude:search" content="A preview website for a local trade business told as a full-screen photo walkthrough: each scene uses the business's own job photos as a slowly moving background with its services, a swipeable gallery of recent work, a three-step help finder that writes a ready-made text, and live opening hours with contact buttons.">
<meta name="description" content="{esc(b['sub'])}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family={th['font_url']}&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{{--ink:#0b1220;--paper:#f5f3ef;--accent:{th['accent']};--accent2:{th['accent2']};--deep:{th['deep']};--soft:{th['soft']};--on:{th['on']};--accentText:{th['accentText']};--disp:{th['font']};--body:'Inter',system-ui,sans-serif;--ease:cubic-bezier(.2,.8,.2,1)}}
*{{box-sizing:border-box;margin:0;padding:0;min-width:0}}
html{{scroll-snap-type:y mandatory;scroll-behavior:smooth;background:#fff}}
body{{font:16px/1.55 var(--body);color:var(--ink);background:#fff;overflow-x:clip}}
a{{color:inherit}}button{{font:inherit;cursor:pointer;color:inherit}}
:focus-visible{{outline:3px solid var(--accent);outline-offset:3px;border-radius:10px}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}html{{scroll-behavior:auto}}}}
</style></head><body>

<style>
  .pv{{position:fixed;top:0;left:0;right:0;z-index:40;background:var(--ink);backdrop-filter:blur(8px);font-size:.78rem;text-align:center;padding:6px 10px;color:#d8dee8}}
.pv button{{margin-left:8px;background:var(--accent);color:#111;border:0;border-radius:999px;padding:3px 12px;font-weight:700}}
.hd{{position:fixed;top:30px;left:0;right:0;z-index:35;display:flex;align-items:center;gap:14px;padding:10px clamp(16px,4vw,40px);background:#ffffffd9;backdrop-filter:blur(14px);border-bottom:1px solid #0b122014;color:var(--ink)}}
.brand{{font:700 1.1rem/1.1 var(--disp);text-decoration:none;flex:1;letter-spacing:-.01em}}
.jump{{display:flex;gap:6px}}
.jump a{{text-decoration:none;font-weight:600;font-size:.9rem;padding:8px 14px;border-radius:999px;color:#3a4352;transition:background .25s,color .25s}}
.jump a:hover,.jump a.cur{{background:var(--deep);color:#fff}}
.callb{{background:var(--accent);color:var(--on);text-decoration:none;font-weight:700;padding:10px 18px;border-radius:999px;white-space:nowrap;box-shadow:0 10px 30px #0006}}
@media(max-width:900px){{.jump{{display:none}}.callb{{padding:8px 14px;font-size:.88rem}}.brand{{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:.98rem}}.pv{{font-size:.7rem;padding:5px 8px}}.pv button{{padding:2px 10px}}}}
.dots{{position:fixed;right:clamp(10px,2vw,26px);top:50%;transform:translateY(-50%);z-index:30;display:grid;gap:12px}}
.dots button{{width:12px;height:12px;border-radius:50%;border:2px solid var(--deep);background:transparent;padding:0;position:relative;transition:background .3s,transform .3s}}
.dots button[aria-current]{{background:var(--accent);border-color:var(--accent);transform:scale(1.3)}}
.dots button span{{position:absolute;right:22px;top:50%;transform:translateY(-50%);white-space:nowrap;font-size:.8rem;font-weight:600;background:var(--deep);color:#fff;padding:3px 10px;border-radius:999px;opacity:0;pointer-events:none;transition:opacity .2s}}
.dots button:hover span,.dots button:focus-visible span{{opacity:1}}
.bar{{position:fixed;left:0;top:0;height:3px;background:var(--accent);z-index:45;width:0;transition:width .2s}}
</style>
<div class="bar" id="bar"></div>
<div class="pv">Preview made by {AGENCY} &middot; not the official website of {n} <button type="button" id="mineBtn">Make this website mine</button></div>
<header class="hd"><a class="brand" href="#s-home">{n}</a>
<nav class="jump" aria-label="Sections"><a href="#s-home">Home</a><a href="#{b['chapters'][0]['id']}">Services</a><a href="#s-work">{esc(b['work_kick'])}</a><a href="#s-help">Get help</a><a href="#s-contact">Contact</a></nav>
<a class="callb" href="tel:{b['tel']}">Call {esc(b['phone'])}</a></header>
<nav class="dots" id="dots" aria-label="Walkthrough"></nav>

<style>
.scene{{position:relative;min-height:100svh;scroll-snap-align:start;display:flex;align-items:flex-end;overflow:hidden;isolation:isolate}}
.bg{{position:absolute;inset:0;z-index:-2;overflow:hidden}}
.bg img{{width:100%;height:100%;object-fit:cover;transform:scale(1.18);transition:transform 9s cubic-bezier(.15,.6,.2,1),filter 1.2s;filter:saturate(1.12) brightness(1.04)}}
.scene.on .bg img{{transform:scale(1.02)}}
.shade{{position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,#fffffff5 0%,#ffffffe3 42%,#ffffff59 66%,#fff0 84%)}}
@media(max-width:900px){{.shade{{background:linear-gradient(180deg,#fff0 0%,#fff0 28%,#ffffffe6 56%,#fff 100%)}}}}
.inner{{width:100%;max-width:1240px;margin:0 auto;padding:140px clamp(20px,5vw,60px) clamp(60px,10vh,110px)}}
.inner>*{{opacity:0;transform:translateY(30px);transition:opacity .9s var(--ease),transform .9s var(--ease)}}
.scene.on .inner>*{{opacity:1;transform:none}}
.scene.on .inner>*:nth-child(2){{transition-delay:.12s}}.scene.on .inner>*:nth-child(3){{transition-delay:.24s}}.scene.on .inner>*:nth-child(4){{transition-delay:.36s}}.scene.on .inner>*:nth-child(5){{transition-delay:.48s}}
.kick{{font-weight:700;color:var(--accentText);letter-spacing:.01em;font-size:1rem;margin-bottom:10px}}
h1,h2{{color:var(--deep);font-family:var(--disp);line-height:1.02;letter-spacing:-.02em;font-weight:{th['weight']}}}
h1{{font-size:clamp(2.8rem,7.5vw,6rem);max-width:12ch}}
h2{{font-size:clamp(2.2rem,5.5vw,4.2rem);max-width:15ch}}
.lede{{font-size:clamp(1.05rem,1.6vw,1.25rem);color:#3a4352;max-width:52ch;margin-top:16px}}
.cta{{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}}
.btn{{display:inline-flex;align-items:center;gap:8px;background:var(--accent);color:var(--on);box-shadow:0 12px 28px -10px var(--accent);border:0;text-decoration:none;font-weight:700;padding:15px 24px;border-radius:999px;min-height:50px;transition:transform .2s}}
.btn:hover{{transform:translateY(-2px)}}
.btn.ghost{{background:#fff;color:var(--deep);border:2px solid #0b12201f;box-shadow:none}}
.chip{{display:inline-flex;align-items:center;gap:8px;background:#fff;color:var(--deep);font-weight:600;box-shadow:0 6px 20px -8px #0b122040;border:1px solid #0b122012;border-radius:999px;padding:7px 14px;font-size:.92rem;backdrop-filter:blur(10px)}}
.chip i{{width:9px;height:9px;border-radius:50%;background:#9aa}}.chip i.open{{background:#3ddc84;animation:ping 2s infinite}}
@keyframes ping{{0%{{box-shadow:0 0 0 0 #3ddc84aa}}70%{{box-shadow:0 0 0 10px #3ddc8400}}}}
.stats{{display:flex;gap:30px;margin-top:34px;flex-wrap:wrap}}.stats b{{display:block;font:800 2.2rem var(--disp);color:var(--accentText)}}.stats span{{color:#4a5363;font-size:.9rem}}
.cue{{position:absolute;left:50%;bottom:22px;transform:translateX(-50%);font-size:.85rem;color:var(--deep);font-weight:600;display:flex;flex-direction:column;align-items:center;gap:6px;text-decoration:none}}
.cue b{{width:24px;height:38px;border:2px solid var(--deep);border-radius:14px;position:relative}}
.cue b::after{{content:"";position:absolute;left:50%;top:7px;width:4px;height:8px;margin-left:-2px;border-radius:2px;background:var(--deep);animation:wheel 1.6s infinite}}
@keyframes wheel{{to{{transform:translateY(12px);opacity:0}}}}
.tags{{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}}
.tag{{background:#fff;color:var(--deep);border:1px solid #0b12201c;box-shadow:0 6px 18px -10px #0b122055;border-radius:999px;padding:11px 18px;font-weight:600;transition:background .25s,color .25s;min-height:46px}}
.tag span{{display:inline-block;transition:transform .25s}}
.tag:hover{{background:var(--accent);color:var(--on);border-color:var(--accent)}}.tag:hover span{{transform:translateX(4px)}}
.credit{{position:absolute;right:clamp(16px,4vw,40px);bottom:14px;font-size:.75rem;color:#fff;text-shadow:0 1px 4px #0008}}
@media(max-width:700px){{html{{scroll-snap-type:y proximity}}.dots{{display:none}}.inner{{padding-bottom:110px}}.cue{{display:none}}}}
</style>
<main>
<section class="scene" id="s-home" data-label="Home">
<div class="bg"><img src="img/hero.jpg" alt="{esc(b['hero_alt'])}"></div><div class="shade"></div>
<div class="inner">
<span class="chip"><i id="dot"></i><span id="openTxt">{esc(b['rating'])}</span></span>
<h1 style="margin-top:18px">{esc(b['headline'])}</h1>
<p class="lede">{esc(b['sub'])}</p>
<div class="cta"><a class="btn" href="#s-help">What do you need? &rarr;</a><a class="btn ghost" href="tel:{b['tel']}">Call {esc(b['phone'])}</a></div>
<div class="stats"><div><b data-count="{b['rating_num']}" data-dec="1">0</b><span>Google rating</span></div><div><b data-count="{b['review_count']}">0</b><span>Google reviews</span></div></div>
</div>
<a class="cue" href="#{b['chapters'][0]['id']}"><b></b>Walk through</a>
</section>
{chapters}

<style>
.work{{background:var(--soft)}}
.work .inner{{padding-bottom:60px}}
.rail{{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;padding:6px 2px 18px;margin-top:28px;scrollbar-width:none}}
.rail::-webkit-scrollbar{{display:none}}
.ph{{flex:none;width:min(78vw,420px);aspect-ratio:4/3;border-radius:20px;overflow:hidden;scroll-snap-align:start;position:relative;border:0;padding:0;background:#111}}
.ph img{{width:100%;height:100%;object-fit:cover;transition:transform .6s var(--ease)}}
.ph:hover img{{transform:scale(1.06)}}
.ph{{box-shadow:0 18px 40px -22px #0b122080}}.ph figcaption{{position:absolute;left:12px;bottom:12px;background:#fffffff0;color:var(--deep);padding:5px 12px;border-radius:999px;font-size:.85rem;font-weight:600}}
.rbtn{{display:flex;gap:10px;margin-top:6px}}
.rbtn button{{width:50px;height:50px;border-radius:50%;border:0;background:var(--deep);color:#fff;font-size:1.2rem}}
.lb{{border:0;background:#000e;max-width:none;max-height:none;width:100vw;height:100vh;padding:20px;display:none;place-items:center}}
.lb[open]{{display:grid}}.lb img{{max-width:100%;max-height:86vh;border-radius:14px}}
.lb p{{text-align:center;color:#ddd;margin-top:10px}}
.lb .x{{position:fixed;top:16px;right:20px;background:#fff;color:#111;border:0;border-radius:50%;width:46px;height:46px;font-size:1.4rem}}
</style>
<section class="scene work" id="s-work" data-label="{esc(b['work_kick'])}">
<div class="inner">
<p class="kick">{esc(b['work_kick'])}</p><h2>{esc(b['work_title'])}</h2>
<p class="lede">{esc(b['work_lede'])}</p>
<div class="rail" id="rail"></div>
<div class="rbtn"><button type="button" id="rl" aria-label="Previous photos">&larr;</button><button type="button" id="rr" aria-label="Next photos">&rarr;</button></div>
</div></section>
<dialog class="lb" id="lb"><button class="x" type="button" id="lbx" aria-label="Close">&times;</button><figure><img id="lbi" alt=""><p id="lbc"></p></figure></dialog>

<style>
.help .bg img{{filter:blur(18px) brightness(1.1) saturate(1.2);transform:scale(1.15)}}
.help .inner{{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:40px;align-items:end}}
.glass{{background:#ffffffeb;color:var(--ink);border:1px solid #ffffff;border-radius:28px;padding:28px;backdrop-filter:blur(18px);box-shadow:0 30px 70px -30px #0b122066}}
.steps{{display:flex;gap:8px;margin-bottom:18px}}
.steps span{{flex:1;height:5px;border-radius:5px;background:#0b12201a;transition:background .4s}}
.steps span.done{{background:var(--accent)}}
.glass h3{{color:var(--deep);font:700 1.4rem var(--disp);margin-bottom:16px}}
.opts{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,190px),1fr));gap:10px}}
.opt{{text-align:left;background:var(--soft);color:var(--deep);border:1px solid transparent;border-radius:16px;padding:14px 16px;font-weight:600;min-height:56px;transition:background .2s,border-color .2s,transform .2s}}
.opt:hover{{border-color:var(--accent);background:#fff;transform:translateY(-2px)}}
.opt small{{display:block;color:#5a6373;font-weight:500}}
.msg{{background:var(--soft);color:var(--deep);border-radius:16px;padding:16px;margin-bottom:18px;white-space:pre-wrap}}
.back{{background:none;border:0;color:#5a6373;font-weight:600;margin-top:16px;padding:8px 0}}
.fade{{animation:fi .5s var(--ease)}}@keyframes fi{{from{{opacity:0;transform:translateY(12px)}}}}
@media(max-width:900px){{.help .inner{{grid-template-columns:1fr;gap:20px}}}}
</style>
<section class="scene help" id="s-help" data-label="Get help">
<div class="bg"><img src="img/{b['help_img']}" alt="" loading="lazy"></div><div class="shade"></div>
<div class="inner">
<div><p class="kick">Get help</p><h2>What do you need?</h2><p class="lede">Three quick taps and you'll have a message ready to send straight to {n}.</p></div>
<div class="glass" aria-live="polite"><div class="steps" id="steps"><span></span><span></span><span></span></div><div id="panel"></div></div>
</div></section>

<style>
.contact .inner{{display:grid;grid-template-columns:1.1fr .9fr;gap:30px;align-items:end}}
.big{{display:block;font:800 clamp(2.2rem,6vw,4rem)/1 var(--disp);color:var(--accentText);text-decoration:none;margin:14px 0 22px}}
.small{{color:#3a4352;margin-top:14px}}
.hr{{list-style:none}}.hr li{{display:flex;justify-content:space-between;gap:10px;padding:10px 0;border-bottom:1px solid #0b122014}}
.hr li.today{{color:var(--accentText);font-weight:700}}
footer{{background:var(--soft);color:#5a6373;text-align:center;font-size:.85rem;padding:30px 20px 100px;scroll-snap-align:end}}
.mb{{display:none}}
@media(max-width:900px){{.contact .inner{{grid-template-columns:1fr}}.mb{{display:flex;position:fixed;left:12px;right:12px;bottom:12px;z-index:30;border-radius:999px;overflow:hidden;box-shadow:0 16px 40px #0008}}.mb a{{flex:1;text-align:center;padding:16px;font-weight:700;text-decoration:none;background:var(--accent);color:var(--on)}}.mb a+a{{background:var(--deep);color:#fff}}}}
</style>
<section class="scene contact" id="s-contact" data-label="Contact">
<div class="bg"><img src="img/{b['contact_img']}" alt="" loading="lazy"></div><div class="shade"></div>
<div class="inner">
<div><p class="kick">Contact</p><h2>Get in touch</h2>
<a class="big" href="tel:{b['tel']}">{esc(b['phone'])}</a>
<div class="cta" style="margin-top:0"><a class="btn" href="tel:{b['tel']}">Call now</a><a class="btn ghost" href="sms:{b['tel']}">Send a text</a></div>
{email_line}<p class="small">Covering {esc(b['areas'])}</p></div>
<div class="glass"><h3>Opening hours</h3><ul class="hr" id="hr"></ul></div>
</div></section>
</main>
<footer>&copy; <span id="yr"></span> {n} &middot; {esc(b['area'])} &middot; {esc(b['credit'])}</footer>
<div class="mb"><a href="tel:{b['tel']}">Call</a><a href="sms:{b['tel']}">Text</a></div>

<style>
.mine{{border:0;border-radius:24px;padding:28px;max-width:440px;width:92%;margin:auto;color:var(--ink)}}
.mine::backdrop{{background:#000b;backdrop-filter:blur(4px)}}
.mine h3{{font:800 1.6rem var(--disp);margin-bottom:6px}}
.mine label{{display:block;font-weight:600;font-size:.9rem;margin:14px 0 6px}}
.mine input,.mine select,.mine textarea{{width:100%;padding:12px;border:1px solid #c9d3df;border-radius:12px;font:inherit;font-size:16px}}
.mine .x{{position:absolute;right:16px;top:12px;background:none;border:0;font-size:1.6rem}}
</style>
<dialog class="mine" id="mine"><button class="x" type="button" id="mineX" aria-label="Close">&times;</button>
<h3>Make this website yours</h3><p style="color:#556">Like it? Let {AGENCY} know and it can go live on your own web address. You only pay once you're happy.</p>
<form id="mineForm"><label for="mn">Your name</label><input id="mn" required>
<label for="mp">Package</label><select id="mp"><option>This site (&pound;400 one-off)</option><option>Fuller site, up to 4 pages (&pound;850 one-off)</option><option>Not sure yet, tell me the options</option></select>
<label for="mc">Anything to change? (optional)</label><textarea id="mc" rows="3"></textarea>
<div class="cta" style="margin-top:18px"><button class="btn" type="submit">Send by email</button></div>
<p style="color:#556;font-size:.9rem;margin-top:12px">Or email {AGENCY_EMAIL} directly.</p></form></dialog>

<script>
{{
const D={data};
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const scenes=$$('.scene');
const fitHd=()=>{{$('.hd').style.top=$('.pv').offsetHeight+'px'}};fitHd();addEventListener('resize',fitHd);
// progress dots
$('#dots').innerHTML=scenes.map((s,i)=>'<button type="button" data-i="'+i+'"><span></span></button>').join('');
$$('#dots button').forEach((b,i)=>{{b.querySelector('span').textContent=scenes[i].dataset.label;b.setAttribute('aria-label',scenes[i].dataset.label);b.onclick=()=>scenes[i].scrollIntoView({{behavior:'smooth'}})}});
let counted=false;
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting&&e.intersectionRatio>.45){{
  e.target.classList.add('on');const i=scenes.indexOf(e.target);
  $$('#dots button').forEach((b,j)=>b.toggleAttribute('aria-current',i===j));
  $$('.jump a').forEach(a=>a.classList.toggle('cur',a.getAttribute('href')==='#'+e.target.id));
  if(e.target.id==='s-home'&&!counted){{counted=true;countUp()}}
}}}}),{{threshold:[.45,.6]}});
scenes.forEach(s=>io.observe(s));
addEventListener('scroll',()=>{{const h=document.documentElement;$('#bar').style.width=(h.scrollTop/(h.scrollHeight-h.clientHeight)*100)+'%'}},{{passive:true}});
function countUp(){{$$('[data-count]').forEach(el=>{{const end=+el.dataset.count,dec=+(el.dataset.dec||0),t0=performance.now();
  const st=t=>{{const k=Math.min(1,(t-t0)/1400),e=1-Math.pow(1-k,3);el.textContent=(end*e).toFixed(dec);if(k<1)requestAnimationFrame(st)}};requestAnimationFrame(st)}})}}
// hours
const days=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
const fmt=m=>{{const h=Math.floor(m/60),mm=m%60,ap=h>=12?'pm':'am';return(((h+11)%12)+1)+(mm?':'+String(mm).padStart(2,'0'):'')+ap}};
{{const n=new Date(),d=n.getDay(),m=n.getHours()*60+n.getMinutes(),h=D.hours[d];let o=false,t='Closed today';
  if(h==='24h'){{o=true;t='Open now, 24 hours'}}else if(h==='?'){{t='Call to check hours'}}else if(h){{if(m>=h[0]&&m<h[1]){{o=true;t='Open now until '+fmt(h[1])}}else t=m<h[0]?'Opens '+fmt(h[0])+' today':'Closed now'}}
  $('#dot').classList.toggle('open',o);$('#openTxt').textContent=t;
  $('#hr').innerHTML=[1,2,3,4,5,6,0].map(x=>{{const v=D.hours[x];return '<li class="'+(x===d?'today':'')+'"><span>'+days[x]+(x===d?' (today)':'')+'</span><span>'+(v==='24h'?'Open 24 hours':v==='?'?'Call to check':v?fmt(v[0])+' to '+fmt(v[1]):'Closed')+'</span></li>'}}).join('')}}
// gallery
const rail=$('#rail');
rail.innerHTML=D.gallery.map((g,i)=>'<button type="button" class="ph" data-g="'+i+'"><img loading="lazy" alt=""><figcaption></figcaption></button>').join('');
$$('.ph').forEach((b,i)=>{{const g=D.gallery[i];b.querySelector('img').src='img/'+g[0];b.querySelector('img').alt=g[1];b.querySelector('figcaption').textContent=g[1];
  b.onclick=()=>{{$('#lbi').src='img/'+g[0];$('#lbi').alt=g[1];$('#lbc').textContent=g[1];$('#lb').showModal()}}}});
$('#lbx').onclick=()=>$('#lb').close();$('#lb').onclick=e=>{{if(e.target.id==='lb')$('#lb').close()}};
$('#rl').onclick=()=>rail.scrollBy({{left:-rail.clientWidth*.8,behavior:'smooth'}});
$('#rr').onclick=()=>rail.scrollBy({{left:rail.clientWidth*.8,behavior:'smooth'}});
// helper
const URG=D.urg;
const st={{step:0,problem:null,urgency:null}};
function render(){{
  $$('#steps span').forEach((s,i)=>s.classList.toggle('done',i<=st.step));
  const p=$('#panel');let h;
  if(st.step===0)h='<h3>'+D.q1+'</h3><div class="opts">'+D.problems.map((x,i)=>'<button class="opt" type="button" data-p="'+i+'"></button>').join('')+'</div>';
  else if(st.step===1)h='<h3>'+D.q2+'</h3><div class="opts">'+URG.map((u,i)=>'<button class="opt" type="button" data-u="'+i+'"></button>').join('')+'</div><button class="back" type="button" data-b>&larr; Back</button>';
  else h='<h3>Your message is ready</h3><div class="msg" id="msgTxt"></div><div class="cta" style="margin-top:0"><a class="btn" id="smsGo">Send as a text</a><a class="btn ghost" href="tel:'+D.tel+'">Or call</a></div><button class="back" type="button" data-b>&larr; Change answers</button>';
  p.innerHTML='<div class="fade">'+h+'</div>';
  const fill=(sel,arr)=>$$(sel).forEach(b=>{{const x=arr[+Object.values(b.dataset)[0]];b.textContent=x[0];const s=document.createElement('small');s.textContent=x[1];b.append(s)}});
  if(st.step===0)fill('[data-p]',D.problems);if(st.step===1)fill('[data-u]',URG);
  if(st.step===2){{const t=D.msg.replace('{{name}}',D.name).replace('{{need}}',st.problem).replace('{{when}}',st.urgency);
    $('#msgTxt').textContent=t;$('#smsGo').href='sms:'+D.tel+'?&body='+encodeURIComponent(t)}}
}}
$('#panel').addEventListener('click',e=>{{const b=e.target.closest('button');if(!b)return;
  if('p' in b.dataset){{st.problem=D.problems[+b.dataset.p][0];st.step=1}}else if('u' in b.dataset){{st.urgency=URG[+b.dataset.u][0];st.step=2}}else if('b' in b.dataset)st.step=Math.max(0,st.step-1);render()}});
$$('[data-ask]').forEach(b=>b.onclick=()=>{{st.problem=b.dataset.ask;st.step=1;render();$('#s-help').scrollIntoView({{behavior:'smooth'}})}});
render();
// keyboard
addEventListener('keydown',e=>{{if(e.target.closest('input,textarea,select,dialog,.rail'))return;const cur=scenes.findIndex(s=>s.getBoundingClientRect().top>-innerHeight/2);
  if(e.key==='ArrowDown'&&cur<scenes.length-1){{e.preventDefault();scenes[cur+1].scrollIntoView({{behavior:'smooth'}})}}
  if(e.key==='ArrowUp'&&cur>0){{e.preventDefault();scenes[cur-1].scrollIntoView({{behavior:'smooth'}})}}}});
// make it mine
const dlg=$('#mine');$('#mineBtn').onclick=()=>dlg.showModal();$('#mineX').onclick=()=>dlg.close();
$('#mineForm').addEventListener('submit',e=>{{e.preventDefault();const t="Hi Rehmath, it's "+$('#mn').value+' from '+D.name+". I'd like this website.\\nPackage: "+$('#mp').value+'\\nChanges: '+($('#mc').value||'none');
  location.href='mailto:'+D.agencyEmail+'?subject='+encodeURIComponent('Website for '+D.name)+'&body='+encodeURIComponent(t);e.target.reset();dlg.close()}});
$('#yr').textContent=new Date().getFullYear();
}}
</script>
{HOT}
</body></html>"""

