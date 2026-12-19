import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
import importlib; _m = importlib.import_module('pravki-P3-P4'); P, O = _m.P, _m.O
f=sys.argv[1]; t=open(f,encoding='utf8').read(); a=t.index('## П.3. '); h,t=t[:a],t[a:]; bad=0
for x in [p[2:4]+(p[1],) for p in P]+[o[1:]+('отс',) for o in O]:
    n=t.count(x[0])
    if n!=1: bad+=1; print('НЕТ' if n==0 else n,x[2],x[0][:70])
    else: t=t.replace(x[0],x[1])
open(f,'w',encoding='utf8').write(h+t); print('правок',len(P),'отсылок',len(O),'бед',bad)
