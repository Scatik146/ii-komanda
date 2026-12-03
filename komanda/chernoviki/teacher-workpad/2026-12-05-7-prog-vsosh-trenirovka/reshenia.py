import random, time

# 1. Полки на стене: n досок, m кронштейнов, на стене место для k полок
def polki_prosto(n, m, k, x, y):
    polok = 0
    while n >= x and m >= y and polok < k:
        n = n - x
        m = m - y
        polok = polok + 1
    return polok

def polki_bystro(n, m, k, x, y):
    return min(n // x, m // y, k)

# 2. Монеты 1, 2, 5 руб. весом a, b, c г; набрать ровно s руб., минимальный вес
def monety_prosto(s, a, b, c):
    luchshiy = None
    for pyat in range(s // 5 + 1):
        for dva in range((s - pyat * 5) // 2 + 1):
            odin = s - pyat * 5 - dva * 2
            ves = pyat * c + dva * b + odin * a
            if luchshiy is None or ves < luchshiy:
                luchshiy = ves
    return luchshiy

def monety_bystro(s, a, b, c):
    luchshiy = None
    for pyat in range(s // 5 + 1):
        ostatok = s - pyat * 5
        if b < 2 * a:
            ves = pyat * c + (ostatok // 2) * b + (ostatok % 2) * a
        else:
            ves = pyat * c + ostatok * a
        if luchshiy is None or ves < luchshiy:
            luchshiy = ves
    return luchshiy

# 3. Пирамида: слои 1, 3, 6, 10, ...; n апельсинов; наибольшая высота
def piramida_prosto(n):
    h = 0
    sloy = 0
    vsego = 0
    while True:
        sloy = sloy + (h + 1)
        if vsego + sloy > n:
            return h
        vsego = vsego + sloy
        h = h + 1

def piramida_bystro(n):
    lo, hi = 0, 2 * 10**6 + 10
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * (mid + 1) * (mid + 2) // 6 <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo

# 4. Лягушка: клетки 1..n, строка из '.' (кочка) и '#' (болото), прыжок 1..k; меньше всего раз в болото
def lyagushka_prosto(stroka, k):
    n = len(stroka)
    otvet = [0] * n
    for i in range(1, n):
        luchshiy = None
        for j in range(max(0, i - k), i):
            if luchshiy is None or otvet[j] < luchshiy:
                luchshiy = otvet[j]
        otvet[i] = luchshiy + (1 if stroka[i] == '#' else 0)
    return otvet[n - 1]

def lyagushka_bystro(stroka, k):
    itog = 0
    podryad = 0
    for simvol in stroka:
        if simvol == '#':
            podryad = podryad + 1
        else:
            itog = itog + podryad // k
            podryad = 0
    return itog + podryad // k

# 5. Тренировки: a дней бег (c км), b дней отдых, по кругу; сколько км за n дней (n до 10^9)
def beg_prosto(a, b, c, n):
    km = 0
    for den in range(n):
        if den % (a + b) < a:
            km = km + c
    return km

def beg_bystro(a, b, c, n):
    krugov = n // (a + b)
    ostatok = n % (a + b)
    return krugov * a * c + min(ostatok, a) * c

random.seed(1)
oshibok = 0
for _ in range(3000):
    n, m, k, x, y = [random.randint(1, 60) for _ in range(5)]
    oshibok += polki_prosto(n, m, k, x, y) != polki_bystro(n, m, k, x, y)
    s, a, b, c = random.randint(1, 120), random.randint(1, 20), random.randint(1, 40), random.randint(1, 100)
    oshibok += monety_prosto(s, a, b, c) != monety_bystro(s, a, b, c)
    t = random.randint(0, 5000)
    oshibok += piramida_prosto(t) != piramida_bystro(t)
    st = '.' + ''.join(random.choice('..#') for _ in range(random.randint(0, 40))) + '.'
    kk = random.randint(1, 6)
    oshibok += lyagushka_prosto(st, kk) != lyagushka_bystro(st, kk)
    a, b, c, nn = random.randint(1, 9), random.randint(1, 9), random.randint(1, 9), random.randint(1, 300)
    oshibok += beg_prosto(a, b, c, nn) != beg_bystro(a, b, c, nn)
print('расхождений:', oshibok)

def zamer(f, *args):
    t = time.time(); r = f(*args); return r, round(time.time() - t, 2)
print('пирамида 10^18 простое:', zamer(piramida_prosto, 10**18))
print('пирамида 10^18 быстрое:', zamer(piramida_bystro, 10**18))
print('монеты 10^6 быстрое:', zamer(monety_bystro, 10**6, 3, 5, 9))
print('монеты 2000 простое:', zamer(monety_prosto, 2000, 3, 5, 9))
st = '.' + ''.join(random.choice('.#') for _ in range(10**5 - 2)) + '.'
print('лягушка 10^5 k=1000 простое:', zamer(lyagushka_prosto, st, 1000)[1])
print('лягушка 10^5 k=1000 быстрое:', zamer(lyagushka_bystro, st, 1000))
print('бег 10^7 простое:', zamer(beg_prosto, 3, 2, 5, 10**7)[1])
print('бег 10^9 быстрое:', zamer(beg_bystro, 3, 2, 5, 10**9))
