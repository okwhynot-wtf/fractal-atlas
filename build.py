from pathlib import Path
from html import escape as h
from urllib.parse import urlparse
from math import sin,cos,tau,pi
import json,re,shutil
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'dist'
cards=[]
for f in sorted((ROOT/'projects').glob('*.md')):
 raw=f.read_text()
 m=re.fullmatch(r'---\n(.*?)\n---\n\n(.+?)\s*',raw,re.S)
 if not m: raise ValueError(f'Malformed card: {f}')
 p=json.loads(m[1]); p['intro']=m[2]
 assert p['id']==f.stem and re.fullmatch('[a-z0-9-]+',f.stem)
 assert p['section'] in ('Featured','Collection','Workshop')
 for k in ('title','intro','rule','evidence','status','prompt'): assert isinstance(p[k],str) and p[k].strip(), (f,k)
 for k in ('math','explore','source'):
  assert (k=='source' and p[k] is None) or urlparse(p[k]).scheme=='https', (f,k)
 cards.append(p)
order='infinite-chain hopf-loom last-eclipse parallax sixfold upright-loops nested-infinities three-rings coral-crown porous-lantern counterwound-helical-lace threaded-loops fractal-mine'.split()
cards.sort(key=lambda p:(order.index(p['id']) if p['id'] in order else len(order),p['title']))
by={p['id']:p for p in cards}
assert len(by)==len(cards)
for p in cards: assert all(k in by and k!=p['id'] for k in p['related']),p['id']
if OUT.exists(): shutil.rmtree(OUT)
(OUT/'work').mkdir(parents=True)
shutil.copytree(ROOT/'assets',OUT/'assets',ignore=shutil.ignore_patterns('images.json'))
licenses=json.loads((ROOT/'assets/images.json').read_text()) if (ROOT/'assets/images.json').exists() else {}
def svg(key, n):
 c=['#f1a168','#79cec7','#eac085','#aaa0e5'][n%4]
 coll=[]
 def path(pts, stroke=c, w=1.5, o=.85):
  d='M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in pts)
  coll.append(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-opacity="{o}" stroke-width="{w}" stroke-linecap="round"/>')
 if key=='parallax':
  for side in [0,1]:
   for z in range(4):
    for x in range(5):
     shift=(x*x+z*3)%5 if side else (x+2*z)%5
     u=105+340*side+x*29+shift*7;v=100+32*z-shift*6
     coll.append(f'<rect x="{u}" y="{v}" width="18" height="18" rx="2" fill="{c}" opacity="{.33+.14*shift}"/>')
  path([(380,90),(380,235)],'#dfd0bb',1,.3)
 elif key in ('hopf-loom','three-rings','infinite-chain','threaded-loops','nested-infinities'):
  for j in (range(-2,3) if key in ('infinite-chain','threaded-loops') else range(-1,2)):
   factor=.77 if abs(j)>1 else 1
   for k in range(9):
    pts=[]
    for a in range(241):
     t=tau*a/240
     rot=j*.47+k*.035
     u=factor*(120*cos(t)+11*cos(9*t+k*.66))
     v=factor*(64*sin(t)+12*sin(9*t+k*.66))
     x=380+j*(131 if key in ('infinite-chain','threaded-loops') else 74)+u*cos(rot)-v*sin(rot)
     y=180+u*sin(rot)+v*cos(rot)+19*j
     pts.append((x,y))
    path(pts,c if j%2==0 else '#a8d7cc',1 if k else 1.8,.16+k*.06)
 else:
  for j in range(39):
   pts=[]
   for z in range(181):
    t=tau*z/180
    R=95+1.5*j+27*cos((4+n%4)*t+j*.13)
    pts.append((380+R*cos(t)+26*sin(2*t+j*.03),175+R*.57*sin(t)+15*cos(3*t+j*.22)))
   path(pts,c,.75,.28+j*.009)
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 360"><defs><radialGradient id="a"><stop stop-color="#262831"/><stop offset="1" stop-color="#101114"/></radialGradient></defs><rect width="760" height="360" fill="url(#a)"/><g opacity=".14" stroke="#e8dfc9"><path d="M24 180h712M380 22v316"/><circle cx="380" cy="180" r="152" fill="none"/></g>'+''.join(coll)+'</svg>'
for i,p in enumerate(cards,1):
 k=p['id']
 if k in licenses:
  assert (OUT/'assets'/f'{k}.webp').is_file(),k
  p['image']=f'{k}.webp'
 else:
  p['image']=f'{k}.svg'
  (OUT/'assets'/p['image']).write_text(svg(k,i))
 p['num']=f'{i:02}'
(OUT/'assets'/'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#17191c"/><path d="M8 32 20 8 32 32M14 24h12M11 32h18" fill="none" stroke="#f3af83" stroke-width="2"/></svg>')
def link(url,label,cls=''):
 return f'<a class="{cls}" href="{h(url)}">{h(label)}</a>'
def shell(title,desc,body,prefix=''):
 return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{h(desc)}"><meta name="theme-color" content="#111214"><title>{h(title)}</title><link rel="icon" href="{prefix}assets/favicon.svg"><link rel="stylesheet" href="{prefix}assets/site.css"><script defer src="{prefix}assets/site.js"></script></head><body><a class="skip" href="#main">Skip to content</a><header class="bar"><a class="brand" href="{prefix}index.html"><img src="{prefix}assets/favicon.svg" width="34" height="34" alt=""> Fractal Atlas</a><nav aria-label="Main"><a href="{prefix}index.html#gallery">Gallery</a><a href="{prefix}index.html#workshop">Workshop</a><a href="{prefix}index.html#field-notes">Field notes</a></nav></header><main id="main">{body}</main><footer><span>Fractal Atlas · Matt Scherf / okwhynot-wtf</span><span><a href="{prefix}credits.html">Sources &amp; image credits</a></span></footer></body></html>'''
def buttons(p):
 return link(p['explore'],'Explore ↗','button solid')+link(p['math'],'Math ↗','button')+(link(p['source'],'Source ↗','button') if p['source'] else '')
def card(p):
 k=p['id']
 artwork='Project still' if k in licenses else 'Atlas illustration'
 return f'''<article class="card" data-section="{h(p['section'])}"><a class="card-image" href="work/{k}.html" aria-label="Open {h(p['title'])}"><img src="assets/{p['image']}" alt="" loading="lazy" width="760" height="360"><span class="image-note">{artwork}</span></a><div class="card-copy"><p class="eyebrow"><span>{p['num']} / {h(p['section'])}</span><span>{h(p['status'])}</span></p><h3><a href="work/{k}.html">{h(p['title'])}</a></h3><p>{h(p['intro'])}</p><details><summary>Rule &amp; evidence</summary><p class="formula">{h(p['rule'])}</p><p>{h(p['evidence'])}</p></details><div class="buttons">{buttons(p)}</div></div></article>'''
body=f'''<section class="hero"><div class="lead"><p class="eyebrow"><span>Portfolio / Spatial recursion</span></p><h1>Fractal<br> Atlas<span>.</span></h1><p class="dek">An atlas of shapes that contain themselves, loops that keep linking, and messages that only appear in the limit.</p><div class="buttons"><a href="#gallery" class="button solid">Browse the gallery ↓</a><a href="work/hopf-loom.html" class="button">Start with Hopf Loom</a></div></div><figure class="hero-art"><img src="assets/infinite-chain.svg" width="760" height="360" alt=""><figcaption>Atlas illustration · Inspired by Infinite Chain</figcaption></figure></section>
<section id="gallery" class="gallery"><p class="eyebrow"><span>01 / The exhibits</span></p><h2>The collection</h2><p class="section-intro">Start with four featured projects, or follow a thread through the full collection. Each entry gives the rule, what makes it interesting, and where the evidence stops.</p>
<div class="controls" hidden><div class="filters" role="group" aria-label="Filter exhibits"><button type="button" data-filter="All" aria-pressed="true">All</button><button type="button" data-filter="Featured" aria-pressed="false">Featured</button><button type="button" data-filter="Collection" aria-pressed="false">Collection</button></div><label>Find a project <input type="search" id="search" placeholder="e.g. loop, eclipse, dimension"></label></div><p id="match-count" role="status" hidden></p>
<div class="grid">{''.join(card(p) for p in cards if p['section']!='Workshop')}</div></section>
<section id="workshop" class="workshop"><div><p class="eyebrow"><span>02 / The workshop</span></p><h2>Find your own.</h2><p class="section-intro">The showcase is selected. Fractal Mine is where the alternatives live: inspect graphs, vary a recipe or save a find for later.</p></div>{''.join(card(p) for p in cards if p['section']=='Workshop')}</section>
<section id="field-notes" class="notes"><p class="eyebrow"><span>03 / Field notes</span></p><h2>Follow an idea</h2><div class="trails"><article><h3>Linked at every scale</h3><p>Start with Borromean rings, then look for knots in every neighbourhood and watch the weave become an artwork.</p><p><a href="work/three-rings.html">Three Rings</a> → <a href="work/hopf-loom.html">Hopf Loom</a> → <a href="work/infinite-chain.html">Infinite Chain</a></p></article><article><h3>When shadows mislead</h3><p>Eclipse asks what is only revealed at the limit. Parallax asks what a measurement can miss even then.</p><p><a href="work/last-eclipse.html">The Last Eclipse</a> → <a href="work/parallax.html">Parallax</a></p></article></div><p class="fine">Project labels distinguish exact derivations, bounds, finite checks and research drafts. An exact derivation is not a claim of external peer review or historical priority.</p></section>'''
(OUT/'index.html').write_text(shell('Fractal Atlas · Spatial recursion','A curated gallery of Matt Scherf’s spatial fractals, artworks, and research.',body))
for p in cards:
 k=p['id']; ref=link(licenses[k],'Original project still ↗') if k in licenses else 'Atlas illustration, not a computational rendering.'
 related=' · '.join(link(f'{i}.html',by[i]['title']) for i in p['related'])
 page=f'''<section class="project"><a class="return" href="../index.html#gallery">← Back to the collection</a><p class="eyebrow"><span>{p['num']} / {h(p['section'])}</span><span>{h(p['status'])}</span></p><h1>{h(p['title'])}<span>.</span></h1><p class="dek">{h(p['intro'])}</p><figure class="hero-art"><img src="../assets/{p['image']}" width="760" height="360" alt=""><figcaption>{ref}</figcaption></figure><div class="sections"><article><h2>The rule</h2><p class="formula">{h(p['rule'])}</p></article><article><h2>Evidence &amp; limits</h2><p>{h(p['evidence'])}</p></article></div><p>{h(p['prompt'])}</p><div class="buttons">{buttons(p)}</div><p class="related">Related: {related}</p></section>'''
 (OUT/'work'/f'{k}.html').write_text(shell(p['title']+' · Fractal Atlas',p['intro'],page,'../'))
credits=''.join(f'<li>{link(licenses[k],by[k]["title"]+" project still")} · Source artwork by Matt Scherf / okwhynot-wtf. Converted to WebP and scaled for this index.</li>' for k in licenses)
(OUT/'credits.html').write_text(shell('Credits · Fractal Atlas','Credits and source links for Fractal Atlas.',f'<section class="project"><a class="return" href="index.html">← Back to Fractal Atlas</a><h1>Credits<span>.</span></h1><p>Project references, canonical recipes and evidence live in their original repositories. See each exhibit for its source and scope. Published repositories document assistance from ChatGPT and Codex.</p><ul>{credits}</ul><p>Where no still is supplied, the Atlas uses original editorial illustrations labelled as such. These are not evidence for the underlying mathematics.</p></section>'))
(OUT/'.nojekyll').touch()
print(f'Built {len(cards)} exhibit pages')
