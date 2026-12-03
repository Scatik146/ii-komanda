import random, itertools, time

# 6. Остановки: n домов a_i, n остановок b_i, каждому своя, сумма |a-b| минимальна
def ostanovki_prosto(a, b):          # сортировка «пузырьком» — то, что дети могут написать сами
    a = a[:]; b = b[:]
    n = len(a)
    for i in range(n):
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]: a[j], a[j + 1] = a[j + 1], a[j]
            if b[j] > b[j + 1]: b[j], b[j + 1] = b[j + 1], b[j]
    return sum(abs(a[i] - b[i]) for i in range(n))
def ostanovki_bystro(a, b):
    a = sorted(a); b = sorted(b)
    s = 0
    for i in range(len(a)): s += abs(a[i] - b[i])
    return s
def ostanovki_perebor(a, b):
    return min(sum(abs(x - y) for x, y in zip(a, p)) for p in itertools.permutations(b))

# 7. Переливания: три сосуда, ход "ij" — лить из i в j, пока i не опустеет или j не наполнится
def hod(sost, v, i, j):
    s = list(sost)
    skolko = min(s[i], v[j] - s[j])
    s[i] -= skolko; s[j] += skolko
    return tuple(s)
def perelivaniya(v, start, x):
    ochered = [(tuple(start), '')]
    vidali = [tuple(start)]
    k = 0
    while k < len(ochered):
        sost, put = ochered[k]; k += 1
        if x in sost: return put
        for i in range(3):
            for j in range(3):
                if i != j:
                    nov = hod(sost, v, i, j)
                    if nov not in vidali:
                        vidali.append(nov); ochered.append((nov, put + str(i + 1) + str(j + 1) + ' '))
    return None
def proverit_plan(v, start, x, plan):
    s = tuple(start)
    for h in plan.split():
        s = hod(s, v, int(h[0]) - 1, int(h[1]) - 1)
    return x in s

random.seed(5)
osh = 0
for _ in range(500):
    n = random.randint(1, 7)
    a = [random.randint(1, 50) for _ in range(n)]; b = [random.randint(1, 50) for _ in range(n)]
    p = ostanovki_perebor(a, b)
    osh += (ostanovki_prosto(a, b) != p) + (ostanovki_bystro(a, b) != p)
print('остановки, расхождений с полным перебором:', osh)
a = [random.randint(1, 10**9) for _ in range(2*10**5)]; b = [random.randint(1, 10**9) for _ in range(2*10**5)]
t = time.time(); ostanovki_bystro(a, b); print('быстрое 2e5:', round(time.time()-t, 2), 'с')
a2, b2 = a[:2000], b[:2000]
t = time.time(); ostanovki_prosto(a2, b2); print('пузырёк 2000:', round(time.time()-t, 2), 'с')

for v, st, x in [((3,5,8),(0,0,8),4), ((4,9,13),(0,0,13),6), ((5,7,12),(5,7,0),1), ((6,11,17),(0,11,17),3), ((7,10,16),(7,0,16),2)]:
    p = perelivaniya(v, st, x)
    print(v, st, x, '->', p, 'ходов', len(p.split()) if p is not None else None, 'проверка', p is not None and proverit_plan(v, st, x, p))
