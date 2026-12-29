"""Независимый пересчёт утверждений оппонента (задание 079). python3 -I proverka_opponenta.py"""
from itertools import product, permutations, combinations
from fractions import Fraction as F
from math import log2, comb
T=(-1,0,1); n=lambda x:-x; G=lambda x:1 if x==1 else -1; U=lambda x:1 if x==0 else -1
osn=lambda x,b:max(min(x,b),min(0,-b)); sogl=lambda x,y:max(min(x,y),min(max(x,y),0)); podtv=lambda a,y:max(a,min(y,0)); est=lambda n_,p:max(n_,min(-p,0))
R=[]
def ch(k,s,v): R.append((k,s,bool(v))); print(('да ' if v else 'НЕТ'),k,'-',s)
B3=list(product((0,1),repeat=3)); vec=lambda f:''.join(str(int(f(*b))) for b in B3)
# Бит
ch('2.6','x→y в трёх буквах = 11110011; ∧z = 01010001; x→z = 11110101',(vec(lambda x,y,z:(1-x)|y),vec(lambda x,y,z:((1-x)|y)&z),vec(lambda x,y,z:(1-x)|z))==('11110011','01010001','11110101'))
ch('2.2','4→2: 8 даёт 1, 6 даёт 0; ¬¬x=x и двойственность min/max на тритах',all(-(-x)==x for x in T) and all(-min(-x,-y)==max(x,y) for x,y in product(T,T)))
ch('3.1','xy∨¬xz: yz - ещё одна простая импликанта',vec(lambda x,y,z:x&y|(1-x)&z)=='01010011'==vec(lambda x,y,z:x&y|(1-x)&z|y&z) and not all(((x&y)|((1-x)&z)) for x,y,z in B3 if y))
ch('3.O1','симметричных функций двух букв ровно 8',sum(1 for f in product((0,1),repeat=4) if f[1]==f[2])==8)
f2=set(); 
def zam2(det,start):
    s=set(start)
    while True:
        new={tuple(d(a[i],b[i]) for i in range(4)) for d in det for a in s for b in s}-s
        if not new: return s
        s|=new
X=(0,0,1,1);Y=(0,1,0,1)
ch('4.O2','И и ⊕ без единицы дают 8 функций двух букв',len(zam2([lambda a,b:a&b,lambda a,b:a^b],[X,Y]))==8)
ch('5.O','кратные: 0 делится на оба - "самое маленькое" без "положительное" неточно',0%6==0 and 0%9==0)
ch('6.1','F=1: две четвёрки x и ¬x дают лишнюю букву, верна группа из 8',all(x|(1-x) for x,_,_ in B3))
# Трит А-Б
ch('9.1','x=1 и x→y=1 на тритах: y=1 всегда',all(y==1 for x,y in product(T,T) if x==1 and max(-x,y)==1))
form=[max(-min(x,max(-x,y)),y) for x,y in product(T,T)]
ch('9.1б','сама формула модус поненс не 1 в 3 наборах из 9',sum(v!=1 for v in form)==3)
# В.4: 9 и 11
def unar(det1,det2,const):
    s={(-1,0,1)}|{(c,)*3 for c in const}
    while True:
        new={tuple(d(v) for v in a) for d in det1 for a in s}|{tuple(d(p,q) for p,q in zip(a,b)) for d in det2 for a in s for b in s}
        if new<=s: return s
        s|=new
ch('10.O2','И,НЕ,0,согласие,основание: 9 унарных; с −1 и 1 - 11',(len(unar([n],[min,sogl,osn],[0])),len(unar([n],[min,max,sogl,osn],[0,1,-1])))==(9,11))
ch('10.О2в','а с воротами вместо них - все 27',len(unar([n,G],[min],[0]))==27)
d=[c for c in product((0,1),repeat=4) if ((c[0]|c[1])&(1-c[1])&(c[1]|c[3]))!=((c[0]|c[1])&(1-c[1])&(c[0]|c[2]))]
ch('10.4','Vy и Vy′ расходятся в 2 занятостях из 16: только у классов, где y у всех',d==[(1,0,0,0),(1,0,1,0)])
# Д
mir=[(1,-1),(-1,1),(1,1)]
ch('11.1','k∨s: по частям 0, во всех трёх вариантах 1; отрицаний нет',max(0,0)==0 and all(max(k,s)==1 for k,s in mir))
def sprt(p,N):
    a={(0,0):F(1)}; vz=ot=sr=F(0)
    for k in range(1,N+1):
        nb={}
        for (h,m),w in a.items():
            for h2,m2,q in((h+1,m,p),(h,m+1,1-p)):
                L=F(8,3)**h2*F(2,7)**m2
                if L>=19: vz+=w*q; sr+=k*w*q
                elif L<=F(1,19): ot+=w*q; sr+=k*w*q
                else: nb[h2,m2]=nb.get((h2,m2),0)+w*q
        a=nb
    ost=sum(a.values()); return vz,ot,ost,sr,sr+N*ost
v,o,s_,sr,polno=sprt(F(11,20),40); print('   p=0,55:',*(round(float(x),4) for x in(v,o,s_,sr,polno)),'среди решивших',round(float(sr/(v+o)),3))
ch('11.O4','46,21 / 53,21 / 0,58; среднее 10,11 с учётом недорешённых, 9,87 без них',[round(float(100*v),2),round(float(100*o),2),round(float(100*s_),2),round(float(polno),2),round(float(sr),2)]==[46.21,53.21,0.58,10.11,9.87])
ch('11.O3','при 0,50 берут 31,3 %, при 0,60 - 62,0 %',[round(float(100*sprt(F(q,20),40)[0]),1) for q in(10,12)]==[31.3,62.0])
a8,a3=sprt(F(4,5),60)[0],sprt(F(3,10),60)[0]
ch('11.2','1 сильный на 99 слабых: среди взятых сильных ≈ 27,7 %',abs(float(a8/(a8+99*a3))-.277)<.002)
# Е
eks=lambda x,w,z:max(min(U(x),osn(w,z)),min(-U(x),x))
ch('14.2','экспертиза(1,−1,1) по формуле = 1, по словам сначала 0, потом −1',eks(1,-1,1)==1 and eks(0,-1,1)==-1)
ch('14.2б','таких неоднозначных наборов ровно 2 из 27',sum(eks(x,w,z)!=(eks(0,w,z) if x and z==1 and w==-x else eks(x,w,z)) for x,w,z in product(T,T,T))==2)
ch('15.O4','среднее 31/16 до остановки; при находке 57/31',sum(F(k,2**k) for k in range(1,6))+F(5,32)==F(31,16) or print('   ',sum(F(k,2**k) for k in range(1,6))+F(5,32)))
ch('15.O4б','57/31 = среднее среди удачных',sum(F(k,2**k) for k in range(1,6))/(1-F(1,32))==F(57,31))
ch('16.1','к сроку(1,1)=1 и при опоздании, если с = «сделано ли»; с «не позже срока» опоздавший (−1,1) даёт −1',est(1,1)==1 and est(-1,1)==-1)
gol=lambda a,b:[(sum(x==1 for x in c)+a)-(sum(x==-1 for x in c)+b) for c in product(T,repeat=5)]
q=[gol(14,6),gol(11,9),gol(6,14)]; print('   голоса:',[(sum(x>0 for x in g),sum(x==0 for x in g),sum(x<0 for x in g)) for g in q])
ch('16.2','6:14 - поражение во всех 243, а хватит(−1,−1) = −1',all(x<0 for x in q[2]) and max(G(-1),G(-1))==-1)
ch('17.O2','полный список (1,−1): согласие 0, «для всех» −1',sogl(1,-1)==0 and -est(1,1)==-1)
# П
def dele(a,b,mod):
    k=0
    while b*3**k<=(abs(a) if mod else a):k+=1
    r=a;q_=0
    for j in range(k,-1,-1):
        s=b*3**j;c=min(T,key=lambda c:abs(r-c*s));r-=c*s;q_+=c*3**j
    return q_,r
ch('18.1','−19:5 по тексту книги даёт (−1,−14); с модулем (−4,1)',dele(-19,5,0)==(-1,-14) and dele(-19,5,1)==(-4,1))
ch('18.O1','с модулем верно на всех a∈[−400,400], b∈[1,30]',all((lambda q,r:q*b+r==a and 2*abs(r)<=b)(*dele(a,b,1)) for a in range(-400,401) for b in range(1,31)))
sm=lambda x,y:(x+y+4)%3-1
ch('19.2','сумма двух тритов схемой оппонента верна на 9 из 9',all(sm(x,y)==max(G(-max(x,y)),min(U(min(x,y)),max(x,y)),min(G(-min(x,y)),G(max(x,y)),0)) for x,y in product(T,T)))
print('   вентили: m=1; M и −M=4; G(−M)=1; U(m) с G(−m)=6; G(M)=1; И=3; ИЛИ трёх=6; всего',1+4+1+6+1+3+6)
ch('19.1','2 млрд тритов: не меньше 396,2 МБ, 250 МБ не хватит',round(2e9*log2(3)/8/1e6,1)==396.2)
ch('19.H2','42+13·248=3266, а 96+13·248=3320',42+13*248==3266 and 96+13*248==3320)
ch('20.2','И по 40 выражениям x∨¬x: по частям 0, на деле 1',min(max(0,0) for _ in range(40))==0)
nes=[]
K={'и':min,'или':max}
def der(d):
    if d==0: return [lambda v,i=i:v[i] for i in range(3)]
    p=der(d-1); return p+[lambda v,f=f:-f(v) for f in p]+[lambda v,f=f,g=g,k=k:K[k](f(v),g(v)) for f in p[:12] for g in p[:12] for k in K]
ff=der(2)
for f in ff:
    for v in product(T,repeat=3):
        r=f(v)
        if r!=0 and any(f(w)!=r for w in product((-1,1),repeat=3) if all(a==0 or a==b for a,b in zip(v,w))): nes.append(v)
ch('21.4',f'определённый ответ И/ИЛИ/НЕ верен при любом заполнении ({len(ff)} формул × 27)',not nes)
per2=lambda a,b,c:max(min(a,b),min(c,max(min(a,-b),min(-a,b)))); per3=lambda a,b,c:max(min(a,b),min(a,c),min(b,c))
ch('24','перенос при b=c=1, a=0: через два полусумматора 0, через три И - 1; на битах равны',per2(0,1,1)==0 and per3(0,1,1)==1 and all(per2(*v)==per3(*v) for v in product((-1,1),repeat=3)))
ch('24.1','¬допуск(p) и допуск(¬p) расходятся на 7 парах из 9',sum(-G(min(s,v))!=G(min(-s,v)) for s,v in product(T,T))==7)
print(sum(r[2] for r in R),'из',len(R))
