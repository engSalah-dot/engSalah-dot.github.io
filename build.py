#!/usr/bin/env python3
"""Build the portfolio: content.json -> index.html (single file, no runtime deps)."""
import json, html, pathlib

ROOT = pathlib.Path(__file__).parent
C = json.loads((ROOT / "content.json").read_text())
M = C["meta"]

import os
VARIANT = os.environ.get("VARIANT", "a")   # live | a | b
OUT = os.environ.get("OUT", "index.html")

def e(s):
    return html.escape(s, quote=True)

# ---------------------------------------------------------------- diagrams
def diagram(steps):
    bw, bh, gap = 400, 46, 26
    top = 6
    n = len(steps)
    h = top + n * bh + (n - 1) * gap + 6
    out = [f'<svg class="diagram-svg" viewBox="0 0 760 {h}" role="img" aria-label="Block diagram of the approach" preserveAspectRatio="xMinYMin meet">']
    out.append('<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto">'
               '<path d="M0,0 L8,4 L0,8 z" fill="currentColor"/></marker></defs>')
    for i, st in enumerate(steps):
        y = top + i * (bh + gap)
        out.append(f'<rect x="0.5" y="{y + 0.5}" width="{bw}" height="{bh}" rx="2" fill="none" stroke="currentColor" stroke-opacity="0.28"/>')
        out.append(f'<text x="16" y="{y + bh/2 + 4.5}" class="dg-t">{e(st["t"])}</text>')
        if st.get("side"):
            out.append(f'<line x1="{bw + 14}" y1="{y + bh/2}" x2="{bw + 34}" y2="{y + bh/2}" stroke="currentColor" stroke-opacity="0.22" stroke-dasharray="2 3"/>')
            out.append(f'<text x="{bw + 42}" y="{y + bh/2 + 4}" class="dg-s">{e(st["side"])}</text>')
        if i < n - 1:
            cy = y + bh
            out.append(f'<line x1="{bw/2}" y1="{cy + 2}" x2="{bw/2}" y2="{cy + gap - 4}" stroke="currentColor" stroke-opacity="0.32" marker-end="url(#ar)"/>')
    out.append('</svg>')
    return "".join(out)

# ---------------------------------------------------------------- sections
def cases_html():
    parts = []
    for c in C["cases"]:
        spec = [
            ("Problem", f'<p>{e(c["problem"])}</p>'),
            ("Approach", f'<p>{e(c["approach"])}</p><figure class="diagram">{diagram(c["diagram"]["steps"])}</figure>'),
            ("Key decision", f'<p>{e(c["decision"])}</p><p class="tradeoff"><span class="mono">Trade-off</span> {e(c["tradeoff"])}</p>'),
            ("Evaluation", f'<p>{e(c["evaluation"])}</p>'),
            ("Result", f'<p class="metric">{e(c["result"])}</p>'),
            ("Role", f'<p>{e(c["role"])}</p>'),
        ]
        rows = "".join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in spec)
        links = "".join(
            f'<a href="{e(l["href"])}" target="_blank" rel="noopener">{e(l["label"])}<span aria-hidden="true"> ↗</span></a>'
            for l in c["links"]
        )
        parts.append(f'''
        <article class="case reveal" id="{e(c["id"])}">
          <h3>{e(c["title"])}</h3>
          <p class="stack">{e(c["stack"])}</p>
          <p class="lede">{e(c["summary"])}</p>
          <dl class="spec">{rows}</dl>
          <div class="case-links">{links}</div>
        </article>''')
    also = "".join(
        f'<li><a href="{e(a["href"])}" target="_blank" rel="noopener">{e(a["title"])}</a> <span class="dim">— {e(a["note"])}</span></li>'
        for a in C["also"]
    )
    return "".join(parts) + f'<div class="also reveal"><p class="mono label-sm">Also on GitHub</p><ul>{also}</ul></div>'

def skills_html():
    return "".join(
        f'<div class="skill reveal"><h3 class="mono">{e(s["area"])}</h3><p>{e(s["items"])}</p></div>'
        for s in C["skills"]
    )

def exp_html():
    out = []
    for j in C["experience"]:
        pts = "".join(f"<li>{e(p)}</li>" for p in j["points"])
        out.append(f'''
        <div class="job reveal">
          <p class="when mono">{e(j["when"])}</p>
          <div><h3>{e(j["role"])}</h3><p class="org">{e(j["org"])}</p><ul>{pts}</ul></div>
        </div>''')
    return "".join(out)

def training_html():
    rows = "".join(
        f'<div class="train"><p class="when mono">{e(t["when"])}</p>'
        f'<div><p class="tt"><span class="tname">{e(t["title"])}</span> <span class="dim">— {e(t["org"])}</span></p>'
        f'<p class="tnote">{e(t["note"])}</p></div></div>'
        for t in C["training"])
    return ('<div class="training"><p class="mono label-sm">Training and programmes</p>'
            f'{rows}</div>')

def certs_html():
    rows = "".join(
        f'<div class="cert"><span>{e(x["name"])}</span><span class="mono dim">{e(x["issuer"])} · {e(x["date"])}</span></div>'
        for x in C["certifications"]
    )
    return rows

ed = C["education"]
EDU = f'''
    <div class="edu-grid reveal">
      <div>
        <h3>{e(ed["school"])}</h3>
        <p class="org">{e(ed["degree"])} · {e(ed["place"])}</p>
        <p class="note">{e(ed["note"])}.</p>
      </div>
      <dl class="kv">
        <div><dt>Expected graduation</dt><dd class="mono">{e(ed["expected"])}</dd></div>
        <div><dt>GPA</dt><dd class="mono">{e(ed["gpa"])}</dd></div>
        <div><dt>Coursework</dt><dd>{e(ed["coursework"])}</dd></div>
      </dl>
    </div>'''

CSS = """
:root{
  --bg:#0A0B0D; --fg:#F2F3F5; --muted:#9AA0A6; --line:#23262B; --panel:#101215;
  --accent:#C8752A; --accent-soft:rgba(200,117,42,.14);
}
html[data-theme="light"]{
  --bg:#F7F7F4; --fg:#14161A; --muted:#5C6169; --line:#D9DAD5; --panel:#EFEFEA;
  --accent:#8F4B12; --accent-soft:rgba(143,75,18,.10);
}
@font-face{font-family:"Space Grotesk";src:url("assets/fonts/SpaceGrotesk.woff2") format("woff2");
  font-weight:300 700;font-style:normal;font-display:swap}
@font-face{font-family:"JetBrains Mono";src:url("assets/fonts/JetBrainsMono.woff2") format("woff2");
  font-weight:100 800;font-style:normal;font-display:swap}

*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{
  margin:0;background:var(--bg);color:var(--fg);
  font-family:"Space Grotesk",system-ui,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif;
  font-size:17px;line-height:1.65;-webkit-font-smoothing:antialiased;
  font-feature-settings:"ss01" 1;transition:background .25s ease,color .25s ease
}
h1,h2,h3,h4{margin:0;font-weight:500;line-height:1.15;letter-spacing:-.02em}
p{margin:0}
ul,dl,dd{margin:0;padding:0;list-style:none}
a{color:inherit;text-decoration:none;border-bottom:1px solid transparent;transition:border-color .18s ease,color .18s ease}
a:hover{border-bottom-color:var(--accent)}
a:focus-visible,button:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
.mono{font-family:"JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,monospace;font-variant-numeric:tabular-nums}
.dim{color:var(--muted)}
.skip{position:absolute;left:-9999px;top:0;background:var(--fg);color:var(--bg);padding:10px 16px;z-index:99}
.skip:focus{left:12px;top:12px}
.grid{max-width:1180px;margin:0 auto;padding:0 32px}
@media (max-width:640px){.grid{padding:0 20px}}

/* ---------- bar ---------- */
.bar{position:sticky;top:0;z-index:40;background:color-mix(in srgb,var(--bg) 88%,transparent);
  backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.bar-inner{display:flex;align-items:center;justify-content:space-between;height:60px;gap:20px}
.brand{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--fg)}
.bar nav{display:flex;gap:24px;font-size:13px;letter-spacing:.02em}
.bar nav a{color:var(--muted)}
.bar nav a:hover{color:var(--fg)}
#theme{background:none;border:1px solid var(--line);color:var(--muted);cursor:pointer;
  font-size:11px;letter-spacing:.12em;padding:7px 10px;border-radius:2px;min-width:74px}
#theme:hover{color:var(--fg);border-color:var(--accent)}
@media (max-width:720px){.bar nav{display:none}}

/* ---------- hero ---------- */
.hero{padding:92px 0 84px;border-bottom:1px solid var(--line)}
.hero-grid{display:grid;grid-template-columns:1fr 320px;gap:64px;align-items:center}
@media (max-width:900px){.hero-grid{grid-template-columns:1fr;gap:40px}}
.kicker{font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--accent)}
.hero h1{font-size:clamp(42px,7.2vw,80px);letter-spacing:-.045em;margin-top:18px}
.hero .sentence{font-size:clamp(18px,2.3vw,22px);line-height:1.5;color:var(--fg);max-width:620px;margin-top:22px}
.hero .avail{color:var(--muted);font-size:15px;margin-top:16px;max-width:520px}
.hero .links{display:flex;flex-wrap:wrap;gap:22px;margin-top:34px;font-size:12px;letter-spacing:.06em;text-transform:uppercase}
.hero .links a{border-bottom:1px solid var(--line);padding-bottom:3px}
.hero .links a:hover{border-bottom-color:var(--accent);color:var(--accent)}
.hero .links a.cv{border:1px solid var(--accent);color:var(--accent);padding:8px 13px;border-radius:2px;margin-left:2px}
.hero .links a.cv:hover{background:var(--accent-soft);color:var(--accent);border-color:var(--accent)}
.portrait{margin:0}
.portrait img{display:block;width:100%;height:auto;border-radius:2px;border:1px solid var(--line);
  filter:saturate(.96);background:var(--panel)}
@media (max-width:900px){.portrait{max-width:260px}}

/* ---------- sections ---------- */
.sec{padding:104px 0;border-top:1px solid var(--line)}
.sec-grid{display:grid;grid-template-columns:190px 1fr;gap:56px}
.sec:first-of-type{border-top:0}
.sec .label{position:sticky;top:88px;align-self:start;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.sec>.label .num{color:var(--accent);margin-right:6px}
@media (max-width:900px){
  .sec{padding:64px 0}
  .sec-grid{grid-template-columns:1fr;gap:28px}
  .sec .label{position:static}
}
.intro{font-size:18px;color:var(--muted);max-width:600px;margin-bottom:48px;line-height:1.6}

/* ---------- case studies ---------- */
.case{padding:44px 0;border-top:1px solid var(--line)}
.case:first-of-type{border-top:0;padding-top:0}
.case h3{font-size:clamp(21px,2.6vw,28px);letter-spacing:-.025em}
.lede{font-size:16.5px;line-height:1.6;color:var(--muted);margin-top:14px;max-width:62ch}
.training{margin-top:40px;border-top:1px solid var(--line);padding-top:20px}
.training .label-sm{margin-bottom:4px}
.train{display:grid;grid-template-columns:190px 1fr;gap:32px;padding:9px 0}
.train .tt{font-size:15.5px;line-height:1.5}
.train .tname{color:var(--fg);font-weight:500}
.train .tnote{font-size:14px;color:var(--muted);margin-top:2px;line-height:1.55}
@media (max-width:640px){.train{grid-template-columns:1fr;gap:3px}}
.stack{font-size:11.5px;letter-spacing:.06em;color:var(--muted);margin-top:12px;text-transform:uppercase}
.spec{margin-top:26px}
.spec>div{display:grid;grid-template-columns:132px 1fr;gap:26px;padding:16px 0;border-top:1px solid var(--line)}
.spec dt{font-size:10.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--muted);padding-top:4px}
.spec dd{font-size:16px;line-height:1.7;color:var(--fg)}
@media (max-width:640px){.spec>div{grid-template-columns:1fr;gap:8px}}
.tradeoff{margin-top:10px;color:var(--muted);font-size:15px}
.tradeoff .mono{font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);margin-right:6px}
.metric{font-family:"JetBrains Mono",ui-monospace,monospace;color:var(--accent);font-size:15px;letter-spacing:.01em}
.diagram{margin:18px 0 0;padding:20px 18px;border:1px solid var(--line);background:var(--panel);border-radius:2px;overflow-x:auto}
.diagram-svg{display:block;width:100%;min-width:520px;height:auto;color:var(--fg)}
.dg-t{font-family:"Space Grotesk",sans-serif;font-size:13px;fill:currentColor}
.dg-s{font-family:"JetBrains Mono",monospace;font-size:10.5px;fill:var(--muted)}
.case-links{display:flex;flex-wrap:wrap;gap:24px;margin-top:24px;font-size:12px;letter-spacing:.06em;text-transform:uppercase}
.case-links a{border-bottom:1px solid var(--line);padding-bottom:3px}
.case-links a:hover{border-bottom-color:var(--accent);color:var(--accent)}
.also{margin-top:44px;padding-top:26px;border-top:1px solid var(--line)}
.label-sm{font-size:10.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--muted);margin-bottom:14px}
.also li{padding:7px 0;font-size:15.5px}
.also li a{border-bottom:1px solid var(--line)}
.also li a:hover{border-bottom-color:var(--accent);color:var(--accent)}

/* ---------- skills ---------- */
.skills{display:grid;grid-template-columns:1fr 1fr;gap:1px;background:var(--line);border:1px solid var(--line)}
.skill{background:var(--bg);padding:26px 24px}
.skill h3{font-size:10.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--accent);font-weight:400}
.skill p{margin-top:12px;font-size:15.5px;line-height:1.8;color:var(--fg)}
@media (max-width:760px){.skills{grid-template-columns:1fr}}

/* ---------- experience ---------- */
.job{display:grid;grid-template-columns:190px 1fr;gap:32px;padding:28px 0;border-top:1px solid var(--line)}
.job:first-child{border-top:0;padding-top:0}
.job .when{font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);padding-top:5px}
.job h3{font-size:18px}
.job .org{color:var(--accent);font-size:14.5px;margin-top:5px}
.job ul{margin-top:12px;display:grid;gap:8px}
.job li{position:relative;padding-left:16px;font-size:15.5px;line-height:1.65;color:var(--muted)}
.job li::before{content:"";position:absolute;left:0;top:10px;width:6px;height:1px;background:var(--muted)}
@media (max-width:640px){.job{grid-template-columns:1fr;gap:10px}}

/* ---------- education ---------- */
.edu-grid{display:grid;grid-template-columns:1fr 1fr;gap:40px}
.edu-grid h3{font-size:20px}
.edu-grid .org{color:var(--accent);margin-top:6px;font-size:15px}
.edu-grid .note{color:var(--muted);font-size:14px;margin-top:4px}
.kv div{display:grid;grid-template-columns:150px 1fr;gap:16px;padding:10px 0;border-top:1px solid var(--line);font-size:15px}
.kv dt{font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);padding-top:4px}
.kv dd{color:var(--fg)}
@media (max-width:760px){.edu-grid{grid-template-columns:1fr;gap:28px}}

/* ---------- certs ---------- */
.certs{margin-top:44px}
.certs .label-sm{margin-bottom:10px}
.cert{display:flex;justify-content:space-between;gap:24px;padding:12px 0;border-top:1px solid var(--line);font-size:15px}
.cert .mono{font-size:11.5px;letter-spacing:.04em;white-space:nowrap;padding-top:3px}
.certs-foot{margin-top:20px;font-size:12px;letter-spacing:.06em;text-transform:uppercase}

/* ---------- contact ---------- */
.contact-block{max-width:640px}
.contact-block h2{font-size:clamp(26px,4vw,38px);letter-spacing:-.03em}
.contact-block p{margin-top:18px;color:var(--muted);font-size:16.5px}
.contact-links{display:flex;flex-wrap:wrap;gap:14px 28px;margin-top:32px;font-size:12px;letter-spacing:.08em;text-transform:uppercase}
.contact-links a{border-bottom:1px solid var(--line);padding-bottom:3px}
.contact-links a:hover{border-bottom-color:var(--accent);color:var(--accent)}
footer{border-top:1px solid var(--line);padding:26px 0;font-size:12px;color:var(--muted)}
.foot-inner{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}

/* ---------- motion ---------- */
.reveal.pre{opacity:0;transform:translateY(14px)}
.reveal.pre.in{opacity:1;transform:none;transition:opacity .55s ease,transform .55s ease}
@media (prefers-reduced-motion:reduce){
  .reveal.pre,.reveal.pre.in{opacity:1;transform:none;transition:none}
  *{animation:none!important;transition:none!important;scroll-behavior:auto!important}
}
@media print{.bar,#theme,.case-links,.contact-links,.links{display:none}body{background:#fff;color:#000}}
"""

JS = """
(function(){
  var root=document.documentElement, btn=document.getElementById('theme');
  function label(){btn.textContent = root.dataset.theme === 'light' ? 'DARK' : 'LIGHT';
    btn.setAttribute('aria-pressed', root.dataset.theme === 'light' ? 'true' : 'false');}
  try{var saved=localStorage.getItem('theme'); if(saved){root.dataset.theme=saved;}}catch(err){}
  label();
  btn.addEventListener('click',function(){
    var next = root.dataset.theme === 'light' ? 'dark' : 'light';
    root.dataset.theme=next; try{localStorage.setItem('theme',next);}catch(err){}
    label();
  });
  var pending=[];
  document.querySelectorAll('.reveal').forEach(function(n){
    if(n.getBoundingClientRect().top > window.innerHeight*0.92){ n.classList.add('pre'); pending.push(n); }
  });
  if(!pending.length){ return; }
  function check(){
    for(var i=pending.length-1;i>=0;i--){
      var n=pending[i];
      if(n.getBoundingClientRect().top < window.innerHeight*0.96){ n.classList.add('in'); pending.splice(i,1); }
    }
    if(!pending.length){ window.removeEventListener('scroll', onScroll); window.removeEventListener('resize', onScroll); }
  }
  var ticking=false;
  function onScroll(){ if(!ticking){ ticking=true; requestAnimationFrame(function(){ check(); ticking=false; }); } }
  window.addEventListener('scroll', onScroll, {passive:true});
  window.addEventListener('resize', onScroll, {passive:true});
  check();
})();
"""

HEAD_JS = """(function(){try{var t=localStorage.getItem('theme');if(t){document.documentElement.dataset.theme=t;}}catch(e){}
document.documentElement.classList.add('js');})();"""

NEW_HERO = f'''
  <section class="hero hero-bleed" id="top">
    <div class="hero-inner">
      <div class="hero-copy">
        <p class="kicker mono">{e(C["hero"]["kicker"])}</p>
        <h1>{e(C["hero"]["name"])}</h1>
        <p class="role">{e(C["hero"]["role"])}</p>
        <p class="sentence">{e(C["hero"]["sentence"])}</p>
        <p class="avail">{e(C["hero"]["availability"])}</p>
        <div class="actions mono">
          <a class="primary" href="mailto:{e(M["email"])}">Email me</a>
          <a class="ghost" href="assets/Salah-Ebied-CV.pdf" type="application/pdf" download="Salah-Ebied-CV.pdf">Download CV</a>
        </div>
        <div class="mini mono">
          <a href="{e(M["github"])}" target="_blank" rel="noopener">GitHub<span aria-hidden="true"> \u2197</span></a>
          <a href="{e(M["linkedin"])}" target="_blank" rel="noopener">LinkedIn<span aria-hidden="true"> \u2197</span></a>
        </div>
      </div>
      <figure class="hero-portrait">
        <img src="assets/salah.jpg" width="900" height="1125" alt="Portrait of {e(M["name"])}" fetchpriority="high">
      </figure>
    </div>
  </section>
'''

OLD_HERO = f'''
  <section class="hero" id="top">
    <div class="grid hero-grid">
      <div>
        <p class="kicker mono">{e(C["hero"]["kicker"])}</p>
        <h1>{e(C["hero"]["name"])}</h1>
        <p class="sentence">{e(C["hero"]["sentence"])}</p>
        <p class="avail">{e(C["hero"]["availability"])}</p>
        <div class="links mono">
          <a href="mailto:{e(M["email"])}">Email</a>
          <a href="{e(M["github"])}" target="_blank" rel="noopener">GitHub<span aria-hidden="true"> \u2197</span></a>
          <a href="{e(M["linkedin"])}" target="_blank" rel="noopener">LinkedIn<span aria-hidden="true"> \u2197</span></a>
          <a class="cv" href="assets/Salah-Ebied-CV.pdf" type="application/pdf" download="Salah-Ebied-CV.pdf">Download CV</a>
        </div>
      </div>
      <figure class="portrait">
        <img src="assets/salah.jpg" width="900" height="1125" alt="Portrait of {e(M["name"])}" fetchpriority="high">
      </figure>
    </div>
  </section>
'''

HERO = NEW_HERO if VARIANT in ("a", "b") else OLD_HERO

HERO_CSS = """
/* ---------- hero: portrait bleeding to the edge ---------- */
.hero-bleed{padding:0;border-bottom:1px solid var(--line);overflow:hidden}
.hero-inner{display:grid;grid-template-columns:minmax(0,1fr) clamp(300px,40vw,560px);align-items:stretch;min-height:clamp(540px,72vh,720px)}
.hero-copy{display:flex;flex-direction:column;justify-content:center;padding:88px 56px 88px max(32px,calc((100vw - 1180px)/2 + 32px))}
.hero-bleed h1{font-size:clamp(42px,6.4vw,76px);letter-spacing:-.045em;margin-top:16px;line-height:1.02}
.hero-bleed .role{font-size:clamp(19px,2.2vw,26px);color:var(--accent);letter-spacing:-.015em;margin-top:12px;line-height:1.2}
.hero-bleed .sentence{font-size:clamp(17px,1.5vw,20px);line-height:1.55;color:var(--fg);max-width:52ch;margin-top:26px}
.hero-bleed .avail{color:var(--muted);font-size:14.5px;margin-top:14px;max-width:48ch}
.hero-bleed .actions{display:flex;flex-wrap:wrap;gap:12px;margin-top:34px}
.hero-bleed .actions a{font-size:12px;letter-spacing:.1em;text-transform:uppercase;padding:13px 22px;border-radius:2px;border:1px solid var(--line)}
.hero-bleed .actions a.primary{background:var(--accent);border-color:var(--accent);color:var(--btn-fg)}
.hero-bleed .actions a.primary:hover{opacity:.9}
.hero-bleed .actions a.ghost{color:var(--fg)}
.hero-bleed .actions a.ghost:hover{color:var(--accent);border-color:var(--accent);border-bottom-color:var(--accent)}
.hero-bleed .mini{display:flex;gap:20px;margin-top:24px;font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.hero-bleed .mini a{border-bottom:1px solid var(--line);padding-bottom:3px}
.hero-bleed .mini a:hover{color:var(--accent);border-bottom-color:var(--accent)}
.hero-portrait{margin:0;height:100%;border-left:1px solid var(--line)}
.hero-portrait img{display:block;width:100%;height:100%;object-fit:cover;object-position:50% 28%;filter:saturate(.96)}
@media (max-width:900px){
  .hero-inner{grid-template-columns:1fr;min-height:0}
  .hero-copy{padding:56px 20px 40px}
  .hero-bleed h1{font-size:clamp(38px,11vw,54px)}
  .hero-bleed .sentence{font-size:17px}
  .hero-portrait{height:auto}
  .hero-portrait img{height:auto;aspect-ratio:4/5;max-height:520px;object-position:50% 22%}
}
"""

PAL_A = """
:root{--btn-fg:#0A0B0D}
html[data-theme="light"]{--btn-fg:#FFFFFF}
"""

PAL_B = """
:root{--bg:#0A1524;--fg:#EDF1F7;--muted:#93A4BA;--line:#1D2C42;--panel:#101E31;
  --accent:#3E9BFF;--accent-soft:rgba(62,155,255,.14);--btn-fg:#06121F}
html[data-theme="light"]{--bg:#F6F7F9;--fg:#0F1A23;--muted:#5A6B80;--line:#D7DDE6;--panel:#EDF1F6;
  --accent:#1B63B8;--accent-soft:rgba(27,99,184,.10);--btn-fg:#FFFFFF}
"""

VAR_CSS = ""
if VARIANT == "a":
    VAR_CSS = HERO_CSS + PAL_A
elif VARIANT == "b":
    VAR_CSS = HERO_CSS + PAL_B

PAGE = f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(M["title"])}</title>
<meta name="description" content="{e(M["description"])}">
<link rel="canonical" href="{e(M["url"])}">
<meta name="author" content="{e(M["name"])}">
<meta name="theme-color" content="#0A0B0D">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(M["title"])}">
<meta property="og:description" content="{e(M["description"])}">
<meta property="og:url" content="{e(M["url"])}">
<meta property="og:image" content="{e(M["url"])}assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(M["title"])}">
<meta name="twitter:description" content="{e(M["description"])}">
<meta name="twitter:image" content="{e(M["url"])}assets/og.png">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/SpaceGrotesk.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/JetBrainsMono.woff2" as="font" type="font/woff2" crossorigin>
<script>{HEAD_JS}</script>
<style>{CSS}{VAR_CSS}</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar">
  <div class="grid bar-inner">
    <a class="brand mono" href="#top">{e(M["name"])}</a>
    <nav aria-label="Sections">
      <a href="#work">Work</a>
      <a href="#skills">Skills</a>
      <a href="#experience">Experience</a>
      <a href="#education">Education</a>
      <a href="#contact">Contact</a>
    </nav>
    <button id="theme" class="mono" type="button" aria-pressed="false">LIGHT</button>
  </div>
</header>

<main id="main">
{HERO}

  <section class="sec" id="work">
   <div class="grid sec-grid">
    <h2 class="label"><span class="num">01</span>/ Work</h2>
    <div>
      <p class="intro">{e(C["work_intro"])}</p>
      {cases_html()}
    </div>
   </div>
  </section>

  <section class="sec" id="skills">
   <div class="grid sec-grid">
    <h2 class="label"><span class="num">02</span>/ Skills</h2>
    <div>
      <p class="intro">Grouped by area, no percentages. What I use, and what I have used in the work above.</p>
      <div class="skills">{skills_html()}</div>
    </div>
   </div>
  </section>

  <section class="sec" id="experience">
   <div class="grid sec-grid">
    <h2 class="label"><span class="num">03</span>/ Experience</h2>
    <div>{exp_html()}{training_html()}</div>
   </div>
  </section>

  <section class="sec" id="education">
   <div class="grid sec-grid">
    <h2 class="label"><span class="num">04</span>/ Education</h2>
    <div>
      {EDU}
      <div class="certs reveal">
        <p class="mono label-sm">Certifications</p>
        {certs_html()}
        <p class="certs-foot mono"><a href="{e(C["certifications_url"])}" target="_blank" rel="noopener">Full certificate scans on Google Drive<span aria-hidden="true"> ↗</span></a></p>
      </div>
    </div>
   </div>
  </section>

  <section class="sec" id="contact">
   <div class="grid sec-grid">
    <h2 class="label"><span class="num">05</span>/ Contact</h2>
    <div class="contact-block reveal">
      <h2>Get in touch</h2>
      <p>{e(C["hero"]["availability"])} The fastest way to reach me is email.</p>
      <div class="contact-links mono">
        <a href="mailto:{e(M["email"])}">{e(M["email"])}</a>
        <a href="{e(M["linkedin"])}" target="_blank" rel="noopener">LinkedIn<span aria-hidden="true"> ↗</span></a>
        <a href="{e(M["github"])}" target="_blank" rel="noopener">GitHub<span aria-hidden="true"> ↗</span></a>
      </div>
    </div>
   </div>
  </section>
</main>

<footer>
  <div class="grid foot-inner mono">
    <span>© {e(M["name"])} · {e(M["location"])}</span>
    <span>Hand-written HTML and CSS. No framework, no tracking.</span>
  </div>
</footer>
<script>{JS}</script>
</body>
</html>
"""

(ROOT / OUT).write_text(PAGE)
print("wrote", OUT, len(PAGE), "bytes")
