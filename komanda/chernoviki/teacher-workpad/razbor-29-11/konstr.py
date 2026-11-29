# konstr: классы HTML и правила CSS — в скольких уроках встречаются (черновой замер)
import re,sys,collections
from pathlib import Path
papki=sys.argv[1:]
kl=collections.defaultdict(set); css=collections.defaultdict(set); stran=0
for p in papki:
  for f in Path(p).glob('*.html'):
    stran+=1; t=f.read_text(encoding='utf-8',errors='ignore')
    for c in re.findall(r'class="([^"]+)"',t):
      for x in c.split(): kl[x].add(p)
    for st in re.findall(r'<style[^>]*>(.*?)</style>',t,re.S):
      for s in re.findall(r'([^{}]+)\{',st):
        s=' '.join(s.split())
        if s and not s.startswith('@'): css[s].add(p)
  for f in Path(p).glob('*.css'):
    for s in re.findall(r'([^{}]+)\{',f.read_text(encoding='utf-8')):
      s=' '.join(s.split())
      if s and not s.startswith('@'): css[s].add(p)
o=lambda d:sorted(((len(v),k) for k,v in d.items() if len(v)>1),reverse=True)
print('страниц',stran,'| классов',len(kl),'в 2+ уроках',len(o(kl)),'| правил CSS',len(css),'в 2+ уроках',len(o(css)))
print('классы:',', '.join(f'{k}·{n}' for n,k in o(kl)[:25]))
print('CSS:',' | '.join(f'{k}·{n}' for n,k in o(css)[:15]))
