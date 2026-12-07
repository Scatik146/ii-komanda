# Проверка чисел п. 1-5 (версия 2). Код выхода 0 - всё сходится.
import itertools, math, sys
R = [(0,0),(0,1),(1,0),(1,1)]            # строки по номерам
vec = lambda f: ''.join(str(int(f(x,y))) for x,y in R)
ok = True
def chk(c, msg):
    global ok
    if not c: ok = False; print('НЕТ:', msg)
# номер строки = двоичная запись (x, y)
for n,(x,y) in enumerate(R): chk(n == 2*x+y, f'строка {n}')
# таблица п. 5: номер, вектор, формула, сравнение
T = {0:('0000',lambda x,y:0), 1:('0001',lambda x,y:x&y), 2:('0010',lambda x,y:x>y),
 3:('0011',lambda x,y:x), 4:('0100',lambda x,y:x<y), 5:('0101',lambda x,y:y),
 6:('0110',lambda x,y:x!=y), 7:('0111',lambda x,y:x|y), 8:('1000',lambda x,y:x==0 and y==0),
 9:('1001',lambda x,y:x==y), 10:('1010',lambda x,y:1-y), 11:('1011',lambda x,y:x>=y),
 12:('1100',lambda x,y:1-x), 13:('1101',lambda x,y:x<=y), 14:('1110',lambda x,y:x==0 or y==0),
 15:('1111',lambda x,y:1)}
for n,(v,f) in T.items():
    chk(vec(f)==v, f'вектор № {n}'); chk(int(v,2)==n, f'номер № {n}')
chk(vec(lambda x,y:min(x,y))=='0001' and vec(lambda x,y:max(x,y))=='0111', 'мин/макс')
chk(vec(lambda x,y:(x+y)%2)=='0110', 'сумма по модулю 2')
chk(vec(lambda x,y:1-(x&y))=='1110' and vec(lambda x,y:1-(x|y))=='1000', 'Шеффер, Пирс')
chk(vec(lambda x,y:(1-x)|y)=='1101' and vec(lambda x,y:(1-y)|x)=='1011', 'импликации')
chk([8*1+4*1+0+1, 2+1, 4+1, 1] == [13,3,5,1], 'веса')
# симметрии
num = {v:n for n,(v,_) in T.items()}
neg  = lambda v: ''.join('1' if c=='0' else '0' for c in v)
perm = lambda v: v[0]+v[2]+v[1]+v[3]
dual = lambda v: neg(v[::-1])
P_neg  = {frozenset((num[v],num[neg(v)])) for v in num}
chk(P_neg == {frozenset(p) for p in [(0,15),(1,14),(7,8),(6,9),(3,12),(5,10),(2,13),(4,11)]}, 'пары отрицания')
chk(all(num[v]+num[neg(v)]==15 for v in num), 'сумма 15')
chk({num[v] for v in num if perm(v)==v} == {0,15,1,7,6,9,8,14}, 'перестановка: сами себе')
chk({frozenset((num[v],num[perm(v)])) for v in num if perm(v)!=v} == {frozenset(p) for p in [(3,5),(12,10),(4,2),(13,11)]}, 'перестановка: пары')
chk({num[v] for v in num if dual(v)==v} == {3,5,12,10}, 'двойственность: сами себе')
chk({frozenset((num[v],num[dual(v)])) for v in num if dual(v)!=v} == {frozenset(p) for p in [(0,15),(1,7),(8,14),(6,9),(2,11),(4,13)]}, 'двойственность: пары')
# счёт функций, существенно зависящих от всех n
def essential(n):
    rows = list(itertools.product((0,1), repeat=n)); c = 0
    for bits in itertools.product((0,1), repeat=2**n):
        f = dict(zip(rows,bits))
        if all(any(f[r]!=f[r[:i]+(1-r[i],)+r[i+1:]] for r in rows) for i in range(n)): c += 1
    return c
e = [essential(n) for n in range(4)]; print('существенные:', e)
chk(e == [2,2,10,218], '2, 2, 10, 218')
chk(16 == 2 + 2*2 + 10 and 256 == 2 + 3*2 + 3*10 + 218, 'разложения 16, 256')
chk([2**(2**n) for n in (3,4)] == [256,65536], '256, 65536')
# векторы переменных при росте числа переменных
var = lambda n,i: ''.join(str(r[i]) for r in itertools.product((0,1),repeat=n))
chk([var(1,0),var(2,0),var(3,0)] == ['01','0011','00001111'], 'первая переменная')
chk([var(1,0),var(2,1),var(3,2)] == ['01','0101','01010101'], 'последняя переменная')
print('ВСЁ СХОДИТСЯ' if ok else 'ЕСТЬ РАСХОЖДЕНИЯ'); sys.exit(0 if ok else 1)
