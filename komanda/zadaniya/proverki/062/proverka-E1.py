#!/usr/bin/env python3
# proverka-E1.py - пересчёт чисел и формул из E1.md (Е.0 «На авторе», Е.1 «Мерфи»).
# Запуск из папки шага: python3 -I proverka-E1.py
# Ничего не меняет; spravka/E-pravila.md читает только ради листка Е.8 (счёт правил по словам).

import re
from functools import reduce
from itertools import product
from pathlib import Path

T = (-1, 0, 1)

# Шаг А: И - меньшее, ИЛИ - большее, НЕ - смена знака.
I = lambda x, y: min(x, y)
ILI = lambda x, y: max(x, y)
NE = lambda x: -x

# Слова шага Е (формулы из spravka/E-pravila.md).
vorota = lambda x: 1 if x == 1 else -1                                # вектор (−1, −1, 1)
vozmozno = lambda x: -1 if x == -1 else 1                             # вектор (−1, 1, 1)
osnovanie = lambda x, b: ILI(I(x, b), I(NE(b), 0))                    # (x ∧ b) ∨ (¬b ∧ 0)
soglasie = lambda x, y: ILI(I(x, y), I(ILI(x, y), 0))                 # (x ∧ y) ∨ ((x ∨ y) ∧ 0)
est_li = lambda n, p: ILI(n, I(NE(p), 0))                             # нашёл ∨ (¬полный ∧ 0)


def mozhet_byt(varianty, polnyj):    # Е.6: есть ли(ИЛИ всех вариантов, полный ли список)
    return est_li(reduce(ILI, varianty), polnyj)


def neotvratimo(varianty, polnyj):   # Е.6: основание(согласие всех вариантов, полный ли список)
    return osnovanie(reduce(soglasie, varianty), polnyj)


def ok(uslovie):
    return "ОК" if uslovie else "НЕ СОВПАЛО"


print("== 1. Датчики (Е.1, «Почему все шестнадцать») ==")
vse = list(product((0, 1), repeat=16))                       # 0 - верно, 1 - наоборот
naoborot = sum(all(v) for v in vse)
print(f"«монетка»: 2^16 = {2 ** 16}, перебрано {len(vse)} {ok(len(vse) == 65536)}")
print(f"«все наоборот»: {naoborot} из {len(vse)}, шанс 1/{len(vse) // naoborot} "
      f"{ok(naoborot == 1 and len(vse) == 65536)}")
chelovek = [tuple([ubezhdenie] * 16) for ubezhdenie in (0, 1)]   # одно убеждение на все датчики
print(f"«человек»: вариантов {len(chelovek)}, «все наоборот» "
      f"{sum(all(v) for v in chelovek)}, шанс 1/2 {ok(len(chelovek) == 2)}")
print(f"«Лет две тысячи» от Плавта: 1949 - (-200) = {1949 + 200} лет - как округление {ok(1900 <= 1949 + 200 < 2400)}")

print("\n== 2. Полные списки до четырёх вариантов (Е.1, «Мерфи тритами») ==")
PL, KH = 1, -1                                                # 1 - «пошло не так», −1 - «всё хорошо»)
itogi = {d: dict(spiskov=0, podmena=0, lozh=0, ne_gotov=0, raznitsa=0) for d in range(1, 5)}
for d in range(1, 5):
    for v in product((KH, PL), repeat=d):
        m, n = mozhet_byt(v, 1), neotvratimo(v, 1)
        got_e1 = vozmozno(m)                                  # Е.1: готовиться = возможно(может быть)
        got_e6 = vorota(n)                                    # Е.6: готовиться = ворота(неотвратимо)
        s = itogi[d]
        assert neotvratimo(v, 1) == (1 if all(x == PL for x in v) else (-1 if all(x == KH for x in v) else 0))
        s["spiskov"] += 1
        s["podmena"] += m != n                                # «может быть» назвали «неотвратимо» - ответ другой
        s["lozh"] += n != 1                                   # закон как утверждение «пойдёт не так» - ложь
        s["ne_gotov"] += got_e1 == -1                         # по Е.1 можно не готовиться
        s["raznitsa"] += got_e1 != got_e6                     # Е.1 и Е.6 отвечают по-разному
        assert got_e1 == vozmozno(n) and (got_e1 == -1) == (vorota(NE(n)) == 1)
summa = {k: sum(itogi[d][k] for d in itogi) for k in itogi[1]}
for d in itogi:
    print(f"длина {d}: списков {itogi[d]['spiskov']}, подмена меняет ответ в {itogi[d]['podmena']}, "
          f"закон ложен в {itogi[d]['lozh']}")
print(f"всего списков: {summa['spiskov']} (2+4+8+16) {ok(summa['spiskov'] == 30)}")
print(f"подмена меняет ответ: {summa['podmena']} (0+2+6+14) {ok(summa['podmena'] == 22)}")
print(f"закон как утверждение ложен: {summa['lozh']} из 30 (везде, где есть хороший вариант), "
      f"истинен в {30 - summa['lozh']}")
print(f"готовиться (Е.1) = −1 ровно на «всегда хорошо»: {summa['ne_gotov']} списков "
      f"{ok(summa['ne_gotov'] == 4)}")
print(f"готовиться по Е.1 ≠ готовиться по Е.6: {summa['raznitsa']} списков из 30")

print("\n== 3. Неполный список ==")
vsego = edinits = nuli = 0
for d in range(1, 4):
    for p in (0, KH):                                         # «не знаю, полный ли» и «точно неполный»
        for v in product(T, repeat=d):
            vsego += 1
            edinits += vozmozno(mozhet_byt(v, p)) == 1        # готовиться всегда
            nuli += neotvratimo(v, p) == 0                    # неотвратимо на неполном - всегда 0
print(f"перебрано неполных списков: {vsego}; готовиться = 1 на всех: {edinits} {ok(edinits == vsego)}")
print(f"неотвратимо = 0 на всех неполных: {nuli} {ok(nuli == vsego)}")

print("\n== 4. Формулы ==")
vektor = tuple(vozmozno(x) for x in T)
print(f"возможно: {vektor} {ok(vektor == (-1, 1, 1))}")
print("ИЛИ собирается из И и НЕ (все 9 клеток):",
      ok(all(ILI(x, y) == NE(I(NE(x), NE(y))) for x in T for y in T)))
print("есть ли(нашёл, полный), строки - нашёл, столбцы - полный:")
for n in T:
    print(f"   {n:2d}: {tuple(est_li(n, p) for p in T)}")
slovami = lambda n, p: 1 if n == 1 else (-1 if (n == -1 and p == 1) else 0)   # слова из Е.1
print("есть ли = слова Е.1 (нашёлся / не нашёлся):",
      ok(all(est_li(n, p) == slovami(n, p) for n in (-1, 1) for p in T)))
print("согласие(1, −1) =", soglasie(1, -1), "; ворота =", tuple(vorota(x) for x in T))

print("\n== 5. Листок Е.8 (Е.0: «одиннадцать правил из сорока шести», «и на трёх сразу») ==")
uchastok = (Path(__file__).resolve().parent / "spravka" / "E-pravila.md").read_text(
    encoding="utf-8").split("## Е.8. Листок на стену")[1]
nomera = [int(m) for m in re.findall(r"^(\d+)\. ", uchastok, flags=re.M)]
print(f"правил в листке: {len(nomera)} {ok(nomera == list(range(1, 47)))}")
na_slove = {}
for line in uchastok.splitlines():
    kletki = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(kletki) == 3 and kletki[0] != "ветка" and set(kletki[0]) != {"-"} and re.search(r"\d", kletki[2]):
        na_slove.setdefault(kletki[1], set()).update(int(x) for x in re.findall(r"\d+", kletki[2]))
print("слово - на скольких правилах:", {w: len(s) for w, s in na_slove.items()})
print(f"на «основании»: {len(na_slove['основание'])} {ok(len(na_slove['основание']) == 11)}")
vmeste = na_slove["ворота"] | na_slove["ворота(¬x)"]
print(f"«ворота»: {len(na_slove['ворота'])}, «ворота(¬x)»: {len(na_slove['ворота(¬x)'])}, "
      f"вместе: {len(vmeste)}")
na_skolkih = {r: sum(r in s for s in na_slove.values()) for r in range(1, 47)}
print("правило - на скольких словах: максимум", max(na_skolkih.values()),
      "; на трёх:", [r for r, k in na_skolkih.items() if k == 3],
      "; без слова:", [r for r, k in na_skolkih.items() if k == 0])

print("\n== 6. Набор {И, НЕ, ворота, 0}: «без любого из четырёх соберётся уже не всё» ==")
bez_nulja = all(f(*args) != 0 for f in (I, NE, vorota) for args in product((-1, 1), repeat=2 if f is I else 1))
print(f"без 0: И, НЕ, ворота на входах без нуля нуля не дают - {bez_nulja}; "
      f"а согласие(1, −1) = {soglasie(1, -1)} {ok(bez_nulja and soglasie(1, -1) == 0)}")


def sostav(v, w):                                   # унарная функция-вектор v после w
    return tuple(v[w[x + 1] + 1] for x in T)


def pochlen(a, b):                                  # И двух функций одной переменной
    return tuple(min(p, q) for p, q in zip(a, b))


def zamknut(unarnye):                               # что собирается из И, 0 и перечисленных унарных
    funk = {T, (0, 0, 0)}                           # x и константа 0
    while True:
        novye = ({sostav(u, f) for u in unarnye for f in funk}
                 | {pochlen(a, b) for a in funk for b in funk})
        novye -= funk
        if not novye:
            return funk
        funk |= novye


NE_V, VOROTA_V = tuple(NE(x) for x in T), tuple(vorota(x) for x in T)
print(f"без ворот: ворота {VOROTA_V} собирается из И, НЕ, 0: {VOROTA_V in zamknut([NE_V])}")
print(f"без НЕ: ¬x {NE_V} собирается из И, ворот, 0: {NE_V in zamknut([VOROTA_V])}")
print(f"без И: из НЕ, ворот, 0 выходят только функции одной переменной ({len(zamknut([NE_V, VOROTA_V]))} шт.); "
      f"И зависит от двух: {I(1, -1) != I(1, 1) and I(-1, 1) != I(1, 1)}")
