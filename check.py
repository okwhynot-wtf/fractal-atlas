from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
from urllib.request import urlopen,Request
from concurrent.futures import ThreadPoolExecutor
from argparse import ArgumentParser
a=ArgumentParser();a.add_argument('--external',action='store_true');args=a.parse_args()
base=Path('dist').resolve()
class Page(HTMLParser):
 def __init__(self): super().__init__();self.ids=[];self.links=[]
 def handle_starttag(self,t,attrs):
  d=dict(attrs)
  if d.get('id'): self.ids.append(d['id'])
  for k in ('src','href'):
   if d.get(k): self.links.append(d[k])
  if t=='img': assert 'alt' in d
pages={}
for f in base.rglob('*.html'):
 p=Page();p.feed(f.read_text());assert len(set(p.ids))==len(p.ids),f;pages[f]=p
assert len(list((base/'work').glob('*.html')))==len(list(Path('projects').glob('*.md')))
external=set()
for f,p in pages.items():
 for link in p.links:
  u=urlsplit(link)
  if u.scheme:
   assert u.scheme=='https',link
   external.add(link.split('#')[0]);continue
  assert not u.path.startswith('/'),(f,link)
  target=(f.parent/unquote(u.path)).resolve() if u.path else f
  assert target.is_relative_to(base) and target.is_file(),(f,link)
  if u.fragment and target in pages: assert unquote(u.fragment) in pages[target].ids,(f,link)
print(f'{len(pages)} pages passed; {len(external)} external URLs inventoried.')
if args.external:
 def status(u):
  try:
   with urlopen(Request(u,headers={'User-Agent':'Fractal Atlas link check'}),timeout=12) as r: return u,r.status
  except Exception as e: return u,str(e)
 with ThreadPoolExecutor(max_workers=8) as t:
  results=list(t.map(status,sorted(external)))
 for u,s in results: print(s,u)
 bad=[(u,s) for u,s in results if s!=200];assert not bad,bad
