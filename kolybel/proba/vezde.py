import sys,time,re
from pathlib import Path
sys.path.insert(0,'/home/claude/ii-komanda/kolybel')
import iskat as I, math
from collections import Counter
K={'ii-komanda':'/home/claude/ii-komanda','teacher-workpad':'/home/claude/teacher-workpad','kalendar':'/home/claude/scatik146/komi-perm-game-calendar','drakon-graf':'/home/claude/scatik146/drakon-graf','zhivoj':'/home/claude/scatik146/zhivoj-konspekt','LICHNOE':'/home/claude/memory_maryam_ai'}
t=time.time(); Z=[]
for r,p in K.items():
    n=0;b=0
    for f in Path(p).rglob('*.md'):
        s=str(f.relative_to(p))
        if '.git/' in s or 'node_modules' in s or (r=='ii-komanda' and re.search(I.MIMO,s)): continue
        x=f.read_text('utf8','ignore'); b+=len(x)
        for z in I.razrezat(s,x): Z.append((r,z,Counter(I.osnovy(z[3]+' '+z[2]+' '+s)))); n+=1
    print(f'{r}: записей {n}, тыс. знаков {b//1000}')
df=Counter(w for *_,c in Z for w in c); N=len(Z); avg=sum(sum(c.values()) for *_,c in Z)/N
print('сборка',round(time.time()-t,1),'с, записей',N)
for q in sys.argv[1:]:
    t=time.time(); W=set(I.osnovy(q)); R=[]
    for r,z,c in Z:
        d=sum(c.values()); s=sum(math.log(1+(N-df[w]+.5)/(df[w]+.5))*c[w]*2.2/(c[w]+1.2*(.25+.75*d/avg)) for w in W if c[w])
        if s: R.append((s,r,z))
    R.sort(key=lambda x:-x[0]); print('\n###',q); dano=Counter()
    for s,r,z in R:
        if dano[r]<2 and sum(dano.values())<7: dano[r]+=1; print(f'{s:5.1f} {r} {z[0]}:{z[1]}', '' if r=='LICHNOE' else '| '+z[3][:110].replace('\n',' '))
