"""Сверка спорных чисел из ответов GLM по П.1 и П.2 (задание 063). Свой счёт Марьям, программы GLM не присланы.
Запуск из корня ii-komanda: python3 -I komanda/zadaniya/proverki/063/sverka-P1-P2.py   (нужен numpy; ~минута)"""
import os
import random
import sys
from itertools import product
from pathlib import Path

K = Path('komanda/chernoviki/logika').resolve()
sys.dont_write_bytecode = True
sys.path[:0] = [str(K / 'arifmometr'), str(K / 'kalkulyatory')]


# --- П.1 -------------------------------------------------------------------
def cifry(n):
    r = []
    while n:
        c = (n + 1) % 3 - 1
        r.append(c)
        n = (n - c) // 3
    return r or [0]


def zapis(n):
    return ''.join('−0+'[c + 1] for c in cifry(n)[::-1])


# delit: начало k0, на шаге берём то из трёх, что ближе к нулю; при ничьей - пропустить (nich=0) или действовать (1)
def delit(n, d, k0, nich=0):
    q, r, sled = 0, n, []
    for k in range(k0, -1, -1):
        s = d * 3 ** k
        c = min((0, 1, -1), key=lambda c: (abs(r - c * s), (c != 0) != bool(nich)))
        q, r = q + c * 3 ** k, r - c * s
        sled.append((s, '−0+'[c + 1], r))
    return q, r, sled


def k_dlina(n, d):                       # делитель той же длины, что делимое
    return max(len(cifry(n)) - len(cifry(d)), 0)


def k_shkola(n, d):                      # самый большой сдвинутый делитель, который не больше делимого
    k = 0
    while d * 3 ** (k + 1) <= abs(n):
        k += 1
    return k


def k_bolshe(n, d):                      # первый сдвинутый делитель, который больше делимого
    k = 0
    while d * 3 ** k <= abs(n):
        k += 1
    return k


print('П.1. ДЕЛЕНИЕ: остаток больше половины делителя')
for imya, k0, nn in (('та же длина', k_dlina, range(1, 401)), ('не больше делимого', k_shkola, range(1, 401)),
                     ('первый больше делимого', k_bolshe, range(-400, 401))):
    pary = [(n, d) for n in nn for d in range(1, 31)]
    for nich in (0, 1):
        beda = [(n, d) + delit(n, d, k0(n, d), nich)[:2] for n, d in pary
                if 2 * abs(delit(n, d, k0(n, d), nich)[1]) > d]
        print(f'  {imya}, ничья={nich}: {len(beda)} из {len(pary)}', beda[:3])
for n, d in ((19, 5), (13, 5), (7, 3), (17, 5), (4, 2)):
    q, r, sled = delit(n, d, k_bolshe(n, d))
    print(f'  {n} : {d} = {q} ({zapis(q)}), остаток {r}; шаги (делитель, цифра, остаток): {sled}')
print('  ничьи при нечётном делителе:', sum(2 * abs(r) == d * 3 ** k for d in range(1, 31, 2) for k in range(6)
                                             for r in range(-4000, 4001)))


def stolbik(stroki):                     # сложить строки разом -> (число, наибольшая сумма в разряде, больший перенос)
    p, cif, mx, mp, i = 0, [], 0, 0, 0
    while i < max(map(len, stroki)) or p:
        s = p + sum(x[i] for x in stroki if i < len(x))
        mx, c = max(mx, abs(s)), (s + 1) % 3 - 1
        p = (s - c) // 3
        mp = max(mp, abs(p))
        cif.append(c)
        i += 1
    return sum(c * 3 ** j for j, c in enumerate(cif)), mx, mp


def stroki_umn(a, b):
    return [[0] * i + [c * x for x in cifry(a)] for i, c in enumerate(cifry(b)) if c] or [[0]]


R = range(-40, 41)
raz = {(a, b): stolbik(stroki_umn(a, b)) for a in R for b in R}
assert all(v[0] == a * b for (a, b), v in raz.items())
mnogo = [k for k, v in raz.items() if v[1] > 3]
print('П.1. УМНОЖЕНИЕ разом: сумма в разряде больше 3 -', len(mnogo), 'из', len(raz), '; 13×13:', raz[13, 13], '; 7×5:', raz[7, 5])
bolsh = [(a, b) for a in range(1, 400) for b in range(1, 400) if stolbik(stroki_umn(a, b))[2] > 1]
print('  перенос больше 1 (до 399):', len(bolsh), bolsh[:2])


def po_dve(a, b):
    st, mx = stroki_umn(a, b), 0
    s = st[0]
    for x in st[1:]:
        v, m, _ = stolbik([s, x])
        mx, s = max(mx, m), cifry(v)
    return mx


print('  по две строки: наибольшая сумма в разряде', max(po_dve(a, b) for a in R for b in R))

# --- П.2: арифмометр ----------------------------------------------------------
import model  # noqa: E402


class M(model.Mashina):
    def __init__(self, b):
        super().__init__(b)
        self.sl = 0

    def slozhit(self, x, y):
        self.sl += 1
        return super().slozhit(x, y)

    def vychest(self, x, y):
        self.sl += 1
        return super().vychest(x, y)


def sred(b, alg, pary):
    o = s = 0
    for x, y in pary:
        m = M(b)
        alg(m, x, y)
        o, s = o + m.ops, s + m.sl
    return f'{o / len(pary):.2f} = сумматор {s / len(pary):.2f} + сдвиги {(o - s) / len(pary):.2f}'


random.seed(63)
tro = lambda m, n, d: model.v_shkolnyj(m, *model.del_troich(m, n, d), d)
print('П.2. АРИФМОМЕТР')
for imya, mn, dl, de in (('32 бита / 21 трит', 2 ** 15, 2 ** 31, 2 ** 15), ('21 бит / 13 тритов', 2 ** 9, 797161, 2 ** 10)):
    u = [(1, y) for y in range(-mn, mn)]
    p = [(random.randrange(dl), random.randint(1, de)) for _ in range(60000)]
    print(' ', imya, '\n    умножение 2:', sred(2, model.umn_stolbik, u), '\n    умножение 3:', sred(3, model.umn_stolbik, u),
          '\n    деление 2:', sred(2, model.del_bez_vosst, p), '\n    деление 3:', sred(3, tro, p))
    for b in (2, 3):
        vs = 0
        for n in (random.randrange(dl) for _ in range(60000)):
            m = M(b)
            model.iz_desyatichnoj(m, [int(c) for c in str(n)])
            vs += m.ops
        print(f'    из десятичной {b}: {vs / 60000:.2f}')
E = range(1, 2 ** 20 + 1)
s2, s3 = sum(map(model.stepen_2, E)) / len(E), sum(map(model.stepen_3, E)) / len(E)
lish = sum(1 for e in E if (lambda c: c[-1] == 2 or 0)([e // 3 ** (len(__import__("numpy").base_repr(e, 3)) - 1)])) / len(E)
print(f'  степень: {s2:.2f} и {s3:.2f} умножений; в шагах {s2 * 35.5:.0f} и {s3 * 25.1:.0f}; без лишнего умножения {s3 - lish:.2f}')

# --- П.2: вентили ----------------------------------------------------------------
os.chdir(K / 'kalkulyatory')
import itog  # noqa: E402
import izmerit  # noqa: E402
import smeshannyj_razryad as sr  # noqa: E402
import smeshannyj_summator as ss  # noqa: E402
from shema import DVOICHNYJ, TROICHNYJ, Shema  # noqa: E402
from uzly import bystryj  # noqa: E402

itog.variant('Б')
print('П.2. ГЛУБИНА быстрого двоичного сумматора')


def glubina(n):                          # только глубина: проверка чисел у izmerit идёт до 62 бит (int64)
    s = Shema(DVOICHNYJ)
    a, b = izmerit.vhody_slova(s, n), izmerit.vhody_slova(s, n)
    return izmerit.cena_uzla(s, bystryj(s, a, b))['глубина']


print(' ', {n: glubina(n) for n in (8, 16, 21, 32, 48, 60, 64, 65, 128, 129, 130, 256, 512, 1024, 2048)})
print('  первая ширина с глубиной больше 20:', next(n for n in range(60, 300) if glubina(n) > 20),
      '; ровно 20:', [n for n in range(60, 300) if glubina(n) == 20])


def smesh(n):
    s = Shema(TROICHNYJ)
    x, y = [s.vhod() for _ in range(n)], [s.vhod() for _ in range(n)]
    nol = s.konst(0)
    t, w = [nol], []
    for i in range(n):
        a, b = sr.razryad(s, x[i], y[i], *((x[i - 1], y[i - 1]) if i else (nol, nol)))
        t.append(a)
        w.append(b)
    c = izmerit.cena_uzla(s, [sr.cifra(s, w[i], t[i]) for i in range(n)] + [t[n]])
    return c['транзисторы'], c['глубина']


print('  смешанный (транзисторы, глубина):', {n: smesh(n) for n in (21, 129, 256)})

# --- П.2: логика -------------------------------------------------------------------
T = (-1, 0, 1)
print('П.2. ЛОГИКА')
print('  согласие на двух проводах: (n∨m)∧(n∧m) = n∧m:', all(((n | m) & (n & m)) == (n & m) for n, m in product((0, 1), repeat=2)),
      '; верно на 9 парах с двумя И:', all((min(x == 1, y == 1) - min(x == -1, y == -1)) == (x if x == y else 0) for x, y in product(T, T)),
      '; транзисторов', 2 * izmerit.TRANZISTORY[DVOICHNYJ]['И'])
v = lambda x: 1 if x == 1 else -1
print('  ворота(x ∧ y) = 1:', [(x, y) for x, y in product(T, T) if v(min(x, y)) == 1],
      '; ворота(¬x ∧ y) = 1:', [(x, y) for x, y in product(T, T) if v(min(-x, y)) == 1])
print('  цифра суммы = a, сдвинутое b раз:', all((a + b + 1) % 3 - 1 == ((a + 1) + b) % 3 - 1 for a, b in product(T, T)))
print('  старший бит дополнительного кода как НЕ(бит):', all(sum(((n >> i) & 1) * 2 ** i for i in range(6)) - ((n >> 6) & 1) * 64 == n
                                                      for n in range(-64, 64)))
print('  U/D: (U∧h)∨(D∧¬h) выбирает:', all(max(min(U, h), min(D, -h)) == (U if h == 1 else D) for U, D in product(T, T) for h in (-1, 1)))
print('П.2. ОТНОШЕНИЯ: работа', round(20.3 / 6.7, 2), 'умножение', round(400 / 224, 2), 'слой', round(4.28 / 2.57, 2),
      'сумматор', round(7346 / 5252, 2), 'волна', [round(a / b, 2) for a, b in ((8, 6), (16, 11), (21, 14), (32, 21), (48, 31))])
import shema  # noqa: E402
from shema import podschet  # noqa: E402
from uzly import po_tablice, cifra_summy, cifra_sdvigom  # noqa: E402

print('П.2. ВЕНТИЛЕЙ в цифре суммы')
for est_ili in (False, True):
    shema.NASTROJKA.update({'ИЛИ у тритов': est_ili, 'сдвиг': True, 'детали': False})
    otv = []
    for f in (lambda s, a, b: po_tablice(s, [a, b], {(x, y): cifra_summy(x, y) for x, y in product(T, T)}), cifra_sdvigom):
        s = Shema(TROICHNYJ)
        otv.append(sum(podschet(s, [f(s, s.vhod(), s.vhod())])[0].values()))
    print('  ИЛИ готовое:' if est_ili else '  ИЛИ из И и НЕ:', 'по таблице', otv[0], ', со сдвигом', otv[1])
print('П.2. ВЫБОР ЦИФРЫ ЧАСТНОГО: при цифрах −1, 0, 1 остаток после всех шагов не больше суммы 1/3 + 1/9 + … =',
      round(sum(3.0 ** -i for i in range(1, 40)), 6), '; отрезки цифр', [(q - .5, q + .5) for q in T], '- только касаются, запаса нет')
print('  степень без лишнего умножения, точнее:', round(s3 - lish, 4))
