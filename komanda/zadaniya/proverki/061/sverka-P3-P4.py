from math import log2
from itertools import product
# 1) границы суммы: вес -1,0,1 × активация -128..127
pr=[a*w for a in range(-128,128) for w in(-1,0,1)]
lo,hi=4096*min(pr),4096*max(pr); print('сумма',lo,hi)
print('бит',next(n for n in range(1,40) if -2**(n-1)<=lo and hi<=2**(n-1)-1),'тритов',next(n for n in range(1,40) if (3**n-1)//2>=max(-lo,hi)),'тритов на 21 бит',next(n for n in range(1,40) if (3**n-1)//2>=2**20))
# 2) карты переноса
p=lambda s:(s>1)-(s<-1)
K={tuple(p(a+b+c) for c in(-1,0,1)) for a,b in product((-1,0,1),repeat=2)}; n=len(K)
Z=set(K)
while 1:
    N=Z|{tuple(g[f[i]+1] for i in range(3)) for f in Z for g in Z}
    if N==Z:break
    Z=N
print('троек: разряд',n,'после склеек',len(Z),sorted(Z-K),'есть тождество',(-1,0,1) in Z)
for b in(8,16,21,32,48):
    t=next(n for n in range(1,60) if (3**n-1)//2>=(2**(b-1)-1 if b==8 else 2**(b-1)));print('Хейс',b,t,2*b,3*t)
print('прогоны',[round(x,2) for x in(33282/19171,33282/21205,66564/23857,12250/6875,12250/7263,24500/7877)])
print('работа',872*20555/(754*12341))
# 3) сумматор: порог и цена 1.4
for nm,per,ots in(('что попало',162,125),('залип',162,139),('оба',324,357)):
    print(nm,[round(per/(81*r+ots-81),2) for r in(1,1.2,1.4)],'порог',round((per-(ots-81))/81,2),'даром',round(per/(ots-81),2))
