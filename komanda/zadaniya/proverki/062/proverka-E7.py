#!/usr/bin/env python3
# proverka-E7.py - пересчёт чисел, таблиц и формул из E7.md (Е.7 «Следует», Е.8 «Листок на стену»).
# Запуск из папки шага:  python3 -I proverka-E7.py E7.md spravka/E-pravila.md
# Файлы только читает, ничего не пишет, в интернет не ходит.
import re
import sys
from collections import Counter
from itertools import product

E7, SPRAVKA = sys.argv[1], sys.argv[2]
minus = lambda s: s.replace("\u2212", "-")          # в книге минус - знак «−», не дефис

# --- триты: 1 - да, 0 - не знаю, -1 - нет ---
T = (-1, 0, 1)
NOT = lambda x: -x
AND = lambda a, b: min(a, b)                        # И берёт меньшее
OR = lambda a, b: max(a, b)                         # ИЛИ берёт большее
vorota = lambda x: 1 if x == 1 else -1
osnovanie = lambda x, b: OR(AND(x, b), AND(NOT(b), 0))
soglasie = lambda x, y: OR(AND(x, y), AND(OR(x, y), 0))
est_li = lambda n, p: OR(n, AND(NOT(p), 0))         # E7, строка 11
dlya_vsekh = lambda k, p: NOT(est_li(k, p))         # E7, строка 21
sleduet = lambda vx, k, vy: AND(AND(vx, NOT(k)), vy)  # E7, строка 61

OK = FAIL = 0
def check(name, got, expected):
    global OK, FAIL
    good = got == expected
    OK += good
    FAIL += not good
    print(("  ok    " if good else "  FAIL  ") + name +
          ("" if good else f"\n         получено: {got}\n         в тексте: {expected}"))

L7 = open(E7, encoding="utf-8").read().splitlines()
def tablitsa(nachalo):
    """Клетки таблицы markdown, у которой первая строка начинается с `nachalo`."""
    i = next(n for n, l in enumerate(L7) if l.startswith(nachalo))
    rows = []
    for l in L7[i:]:
        if not l.startswith("|"):
            break
        rows.append([c.strip() for c in minus(l).strip().strip("|").split("|")])
    return rows

def po_spisku(spisok, plokho, polnyi):
    """Идём по списку `spisok`, ищем контрпример (элемент, для которого верно `plokho`)."""
    k = 1 if any(plokho(x) for x in spisok) else -1
    return dlya_vsekh(k, polnyi)

print("== Е.7. Слова и правило 1 ==")
opred = [l for l in L7 if l.startswith("- И берёт")][0]
print("  строка с объяснением И и ИЛИ:", opred, "| знаки ∧ ∨ в ней:", [z for z in "∧∨" if z in opred])
est_slova = tuple(1 if n == 1 else (-1 if (n == -1 and p == 1) else 0)
                  for n in (-1, 0, 1) for p in (-1, 0, 1))
check("«есть ли»: формула = слова (нашёл 1; не нашёл и полный −1; иначе 0), 9 клеток",
      tuple(est_li(n, p) for n in (-1, 0, 1) for p in (-1, 0, 1)), est_slova)
vsekh_form = tuple(dlya_vsekh(k, p) for k in (-1, 0, 1) for p in (-1, 0, 1))
vsekh_slova = tuple(-1 if k == 1 else (1 if (k == -1 and p == 1) else 0)
                    for k in (-1, 0, 1) for p in (-1, 0, 1))
check("«для всех»: формула = правило словами, 9 клеток", vsekh_form, vsekh_slova)
tt = tablitsa("| нашёл контрпример")[2:]
vsekh_tabl = tuple(int(c.strip("*")) for r in tt for c in r[1:])
check("«для всех»: таблица из текста = формула", vsekh_tabl, vsekh_form)
check("«для всех»: вектор строка 29", vsekh_tabl, (0, 0, 1, 0, 0, 0, -1, -1, -1))

klass = list(range(1, 26))                          # 25 учеников из журнала
listki = set(range(1, 24))                          # 23 листка, на всех «согласен»
check("класс 25, пачка 23: без листка", [s for s in klass if s not in listki], [24, 25])
# ловушка: пересмотрел всю пачку - контрпримера (листка «не согласен») нет,
# но искал не по списку класса: он неполный (−1), а если размера класса не знаем - 0 (не знаю)
check("пачка: не нашёл, список неполный", dlya_vsekh(-1, -1), 0)
check("пачка: не нашёл, полнота неизвестна", dlya_vsekh(-1, 0), 0)
check("по журналу: нашёл двух, список полный", po_spisku(klass, lambda s: s not in listki, 1), -1)
check("по журналу: одна фамилия без галочки", po_spisku(klass, lambda s: s == 1, 1), -1)
check("по журналу: у всех 25 галочки", po_spisku(klass, lambda s: False, 1), 1)

print("== Е.7. Близнец: «неотвратимо будет» и «для всех вариантов - да» ==")
sluchai = sovpalo = 0
for dlina in range(1, 7):                           # до четырёх - как в тексте; 5 и 6 - «дальше видно»
    for var in product((1, -1), repeat=dlina):     # в варианте всё решено: только 1 или −1
        sogl = var[0]
        for v in var[1:]:
            sogl = soglasie(sogl, v)
        k = 1 if -1 in var else -1
        for p in T:
            sluchai += 1
            neotv = osnovanie(sogl, p)              # неотвратимо = основание(согласие всех, полный ли список)
            assert (neotv == 1) == (p == 1 and set(var) == {1}), "неотвратимо будет не только при полном списке из одних «да»"
            sovpalo += (neotv == 1) == (dlya_vsekh(k, p) == 1)
    if dlina == 4:
        print(f"  списки длиной 1..4: случаев {sluchai}, совпало {sovpalo}")
check("«неотвратимо будет» = 1 ⇔ «для всех вариантов - да» = 1 (списки 1..6)",
      (sluchai, sovpalo), (sluchai, sluchai))
print("  0 вариантов: согласие пустого списка не определено (нет начального значения),",
      "а «для всех»(-1, 1) =", dlya_vsekh(-1, 1), "- в тексте не оговорено")

print("== Е.7. Правило 2 ==")
cnt = Counter(sleduet(*nabor) for nabor in product(T, repeat=3))
check("следует: наборов 27, из них (единиц, минус единиц, нулей)",
      (sum(cnt.values()), cnt[1], cnt[-1], cnt[0]), (27, 1, 19, 7))
check("следует: единица ровно в одном наборе",
      [n for n in product(T, repeat=3) if sleduet(*n) == 1], [(1, -1, 1)])
sled_form = tuple(sleduet(*n) for n in product(T, repeat=3))
sled_slova = tuple(-1 if (vx == -1 or k == 1 or vy == -1) else
                   (1 if (vx, k, vy) == (1, -1, 1) else 0)
                   for vx, k, vy in product(T, repeat=3))
check("следует: −1, если хоть один ответ против; 1 - только (1, −1, 1); иначе 0",
      sled_form, sled_slova)

# журнал проекта: 25 сдавших, вовремя - 18 (у всех пять), остальные 7 - позже
def proekt(ocenki_pozdnih):
    zhurnal = {s: ("вовремя", 5) if s <= 18 else ("позже", ocenka)
               for s, ocenka in zip(range(1, 26), [5] * 18 + list(ocenki_pozdnih))}
    x = [s for s in zhurnal if zhurnal[s][0] == "вовремя"]
    y = [s for s in zhurnal if zhurnal[s][1] == 5]
    vx = est_li(1 if x else -1, 1)                                 # вопрос 1: есть ли x
    k = est_li(1 if [s for s in x if s not in y] else -1, 1)       # вопрос 2: есть ли контрпример
    vy = est_li(1 if y else -1, 1)                                 # вопрос 3: есть ли y
    return vx, k, vy
voprosy = proekt([3] * 7)
check("проект 25/18: (vx, к, vy) по журналу", voprosy, (1, -1, 1))
check("проект 25/18: следует", sleduet(*voprosy), 1)
check("проект 25/18: следует и когда поздние тоже с пятёрками", sleduet(*proekt([5] * 7)), 1)
nedelja = (est_li(-1, 1), est_li(-1, 1), 1)          # сдавших на неделю раньше нет; контрпримера нет; пятёрки есть
check("«на неделю раньше»: (vx, к, vy)", nedelja, (-1, -1, 1))
check("«на неделю раньше»: следует", sleduet(*nedelja), -1)
check("«на неделю раньше»: одна «стрелка» по нарушителям (для всех) дала бы", dlya_vsekh(-1, 1), 1)
check("«не знаю, не знаю» и «пятёрок нет»", sleduet(0, 0, -1), -1)
check("«если x, то x», а x не было ни разу: у нас", sleduet(-1, -1, -1), -1)
check("                            у Филона (ложно только «x есть, а y нет»)", OR(NOT(-1), -1), 1)
luk = {a: min(1, 1 - a + a) for a in (0, 0.5, 1)}   # Лукасевич: x → y = min(1, 1 − x + y)
check("                            у Лукасевича x → x при любом x", set(luk.values()), {1})
check("«сдавшие есть и все с пятёрками ⇒ пятёрки есть»: при (1, −1, ·) единица только с vy = 1",
      [vy for vy in T if sleduet(1, -1, vy) == 1], [1])
print("  «все драконы в нашем классе - отличники» (строка 89):")
print("    правило 1, «для всех»: дракона-не-отличника в полном списке класса нет →", dlya_vsekh(-1, 1))
print("    правило 2, «следует»: драконов нет, контрпримера нет, отличники есть  →", sleduet(*nedelja))

print("== Е.8. Листок ==")
a = next(i for i, l in enumerate(L7) if l.startswith("**Все правила проверены"))
b = next(i for i, l in enumerate(L7) if l.startswith("**Если что-нибудь"))
# строка листка - только между эпиграфом и последней строкой (в правиле 2 есть свои «1. 2. 3.»)
lista = [(i, int(m[1]), m[2]) for i, l in enumerate(L7)
         if a < i < b and (m := re.match(r"^(\d+)\. (.+)$", l))]
sheet = [(n, s) for _, n, s in lista]
check("листок: строк", len(sheet), 46)
check("листок: номера подряд", [n for n, _ in sheet], list(range(1, 47)))
s_nomer = {n: len(f"{n}. {s}") for n, s in sheet}
bez_nomer = {n: len(s) for n, s in sheet}
print("  длина без номера: максимум", max(bez_nomer.values()), "(строка", max(bez_nomer, key=bez_nomer.get), ")")
print("  длина с номером:  длиннее 70 знаков -", {n: d for n, d in s_nomer.items() if d > 70} or "нет")
zam = "Сначала собери из того, что есть. С нуля - если частей точно нет."
print("  замена строки 32 листка:", repr(zam), "- знаков", len(zam), ", с номером", len("32. ") + len(zam))

gruppy = [(i, m[1]) for i, l in enumerate(L7) if a < i < b and (m := re.match(r"^\*\*(.+)\*\*$", l))]
itogi = []
for j, (g, t) in enumerate(gruppy):
    g1 = gruppy[j + 1][0] if j + 1 < len(gruppy) else b
    itogi.append((t, sum(1 for i, _, _ in lista if g < i < g1)))

S = open(SPRAVKA, encoding="utf-8").read().splitlines()
razd, zag = [], []
for l in S:
    if m := re.match(r"^## (Е\.\d)\. (.+)$", l):
        razd.append([m[2].strip(), 0])
    elif (m := re.match(r"^\*\*Правило (\d+)\. (.+)\*\*$", l)) and razd:
        razd[-1][1] += 1
        zag.append(m[2].strip())
check("листок: группы и число строк = подразделы справки и число правил в них",
      itogi, [(t, k) for t, k in razd if k])
check("справка: заголовков правил всего", len(zag), 46)

slova = lambda s: Counter(re.sub(r"[^а-яёa-z0-9 ]+", " ", minus(s).lower().replace("ё", "е")).split())
print("  строка листка против заголовка справки: слова, которых нет в заголовке (добавлены) / которых нет в строке (убраны)")
for (n, s), h in zip(sheet, zag):
    dob, ub = slova(s) - slova(h), slova(h) - slova(s)
    print(f"  {n:>2}: +{' '.join(dob) or '-'} | -{' '.join(ub) or '-'}")

print("== Е.8. Таблица «из чего всё собрано» ==")
T2 = tablitsa("| ветка | слово |")
stroki = T2[2:]
check("таблица: клеток в каждой строке, как в шапке", [len(r) for r in stroki], [len(T2[0])] * len(stroki))
vetki = [r[0] for r in stroki if r[0]]
check("таблица: столбец «ветка» = две ветки из текста («Из него две ветки»)",
      vetki, ["делать или нет", "правда или нет"])
print("  две последние строки:", stroki[-2:])
v_slove = [r[1] for r in stroki if r[1]]
check("таблица: записей в столбце «слово» («Слов - десять»)", len(v_slove), 10)
print("  в столбце «слово» сверх десяти:", v_slove[10:])
na_prav = {}
for r in stroki:
    for n in map(int, re.findall(r"\d+", r[2])):
        na_prav.setdefault(n, []).append(r[1])
check("таблица: каждое из 46 правил стоит хоть на одном слове", sorted(na_prav), list(range(1, 47)))
print("  правил на трёх словах сразу:", {n: s for n, s in na_prav.items() if len(s) == 3})
check("таблица: «основание» стоит на 11 правилах (как в Е.0)",
      len([n for n, s in na_prav.items() if "основание" in s]), 11)
print("  правило 45 стоит на:", na_prav[45], "| правило 41 - на:", na_prav[41])
print("  «согласие» в тексте Е.7 (строки 1-113):",
      [i + 1 for i, l in enumerate(L7[:113]) if "согласие" in l.lower()])

print(f"\nИтог: совпало {OK}, не совпало {FAIL}")
