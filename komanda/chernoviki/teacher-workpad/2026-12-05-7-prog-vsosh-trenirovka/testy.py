import random, json
from reshenia import *
random.seed(2026)
T = {}
t=[(10,6,4,2,1),(7,7,10,3,3),(100,50,4,7,5)]
for _ in range(7): t.append(tuple(random.randint(1,10000) for _ in range(3))+ (random.randint(1,50),random.randint(1,50)))
T['polki']=[(x,polki_bystro(*x)) for x in t]
t=[(12,1,3,4),(7,5,4,20),(10,2,3,9)]
for _ in range(7): t.append((random.randint(10,10**6),random.randint(1,30),random.randint(1,60),random.randint(1,150)))
T['monety']=[(x,monety_bystro(*x)) for x in t]
t=[10,1,20,0]+[random.randint(10**3,10**9) for _ in range(3)]+[10**12, 10**15, 10**18]
T['piramida']=[(x,piramida_bystro(x)) for x in t]
T['lyag']=[(('.##.#...###.',2),lyagushka_bystro('.##.#...###.',2)),(('.#.#.',1),lyagushka_bystro('.#.#.',1))]
T['beg']=[((3,2,5,10),beg_bystro(3,2,5,10)),((1,1,7,1000000000),beg_bystro(1,1,7,10**9))]
json.dump(T,open('testy.json','w'),ensure_ascii=False)
for k,v in T.items(): print(k, v)
