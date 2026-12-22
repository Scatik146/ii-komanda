#!/usr/bin/env python3
# proverka-E5.py - пересчёт таблиц, векторов, формул и чисел из E5.md (Е.5 «Хозяйство»).
# Запуск из папки шага: python3 -I proverka-E5.py [E5.md]
# Ничего не меняет. Таблицы и векторы читаются из самого E5.md и сверяются с формулами правил.
# В конце - раздел «Спорные места»: значения, о которых идёт речь в otvet-E5.md.

import random
import re
import sys
from fractions import Fraction
from pathlib import Path

T = (-1, 0, 1)
MINUS = "\u2212"  # типографский минус «−», как в книге

# Шаг А: И - меньшее, ИЛИ - большее, НЕ - смена знака.
I = lambda x, y: min(x, y)
ILI = lambda x, y: max(x, y)
NE = lambda x: -x

# Слова из вводки E5.md («не знаю?» - Е.2 правило 6, «оба точно» - Е.3).
vorota = lambda x: 1 if x == 1 else -1                                   # пропускает только 1
ne_znayu = lambda x: I(NE(vorota(x)), NE(vorota(NE(x))))                 # пропускает только 0
osnovanie = lambda x, b: ILI(I(x, b), I(NE(b), 0))                       # (x ∧ b) ∨ (¬b ∧ 0)
soglasie = lambda x, y: ILI(I(x, y), I(ILI(x, y), 0))                    # (x ∧ y) ∨ ((x ∨ y) ∧ 0)
oba_tochno = lambda a, b: I(vorota(a), vorota(b))                        # ворота(a) ∧ ворота(b)
est_li = lambda n, polnyi: ILI(n, I(NE(polnyi), 0))                      # Е.2: нашёл ∨ (¬полный ∧ 0)

# Формулы правил E5.md.
hranit = oba_tochno                     # 1: хранить(ч, с) = оба точно(ч, с)
naydu = lambda p, z: ILI(NE(p), z)      # 3: найду(п, з) = ¬п ∨ з
menyat = lambda r: vorota(NE(r))        # 4: менять на месте(р) = ворота(¬р)
zamenit = oba_tochno                    # 4: заменить(с, о) = оба точно(с, о)
vnesti = osnovanie                      # 5: внести(р, с) = основание(р, с)
sobirat = vorota                        # 6: собирать = ворота(е)
s_nulya = menyat                        # 6: с нуля = ворота(¬е)
iskat = ne_znayu                        # 6: искать = не знаю?(е)
pridumyvat = menyat                     # 7: придумывать = ворота(¬ «есть ли где-то»)

ne_sovpalo = []


def ok(uslovie, chto):
    if not uslovie:
        ne_sovpalo.append(chto)
    return "ОК" if uslovie else "НЕ СОВПАЛО"


def trit(yacheyka):
    """Трит из ячейки: «нет (-1)», «**-1**», «1»."""
    m = re.search(r"\((-?[01])\)", yacheyka) or re.search(r"^\**\s*(-?[01])\s*\**$", yacheyka)
    return int(m.group(1)) if m else None


def tablicy(blok):
    """Таблицы блока без разделителя: каждая - (шапка, строки)."""
    out, tek = [], []
    for stroka in blok.splitlines():
        if stroka.startswith("|"):
            tek.append([y.strip() for y in stroka.strip("|").split("|")])
        elif tek:
            out.append(tek)
            tek = []
    if tek:
        out.append(tek)
    assert all(set("".join(t[1])) <= set("-: ") for t in out), "вторая строка таблицы - не разделитель"
    return [(t[0], t[2:]) for t in out]


def tablitsa(blok):
    """Первая таблица блока: ({(строка, столбец): трит}, [строки], [столбцы])."""
    shapka, stroki = tablicy(blok)[0]
    sto = [trit(y) for y in shapka[1:]]
    tab = {(trit(s[0]), st): trit(y) for s in stroki for st, y in zip(sto, s[1:])}
    return tab, [trit(s[0]) for s in stroki], sto


def vektory(blok):
    """Все векторы блока в порядке появления."""
    return [[int(x) for x in re.findall(r"-?[01]", v)]
            for v in re.findall(r"Вектором[^()]*\(([^)]*)\)", blok)]


def stroka_vektora(tab, str_, sto):
    return ", ".join(str(tab[(a, b)]) for a in str_ for b in sto)


put = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("E5.md")
text = put.read_text(encoding="utf-8").replace(MINUS, "-")
chasti = re.split(r"(?m)^\*\*Правило (\d+)\. ", text)
vvod, pravila = chasti[0], {int(chasti[i]): chasti[i + 1] for i in range(1, len(chasti), 2)}
print(f"{put.name}: правил {len(pravila)}, таблиц {sum(len(tablicy(b)) for b in pravila.values())}")

print("\nВводка: слова, которыми пользуемся")
for x in T:
    print(f"  ворота({x}) = {vorota(x)}, не знаю?({x}) = {ne_znayu(x)}, согласие({x}, {x}) = {soglasie(x, x)}, "
          f"основание(1, {x}) = {osnovanie(1, x)}, оба точно(1, {x}) = {oba_tochno(1, x)}")
print("  ворота: (−1, −1, 1) -", ok([vorota(x) for x in T] == [-1, -1, 1], "ворота(1) = 1, остальное −1"))
print("  не знаю?: (−1, 1, −1) -", ok([ne_znayu(x) for x in T] == [-1, 1, -1], "не знаю? пропускает только 0"))
print("  согласие с разными - всегда 0, с одинаковыми - само значение -",
      ok(all(soglasie(x, y) == (x if x == y else 0) for x in T for y in T), "слова о согласии"))
spisok = vvod[vvod.index("Слова, которыми"):]
for slovo in ("НЕ меняет", "И берёт", "ИЛИ - большее", "ворота", "не знаю?", "согласие", "основание", "оба точно"):
    print(f"  «{slovo}»: в списке вводки - {'да' if slovo in spisok else 'НЕТ'}; "
          f"в скобках формул правил - {sum(b.count(slovo + '(') for b in pravila.values())} раз")

print("\nПравила 1-5: таблица из файла против формулы, вектор из файла против таблицы")
formuly = {1: ("хранить", hranit), 2: ("согласие", soglasie), 3: ("найду", naydu), 4: ("заменить", zamenit),
           5: ("внести", vnesti)}
tablitsy = {}
for n, (imya, f) in formuly.items():
    tab, str_, sto = tablitsa(pravila[n])
    tablitsy[n] = tab
    print(f"Правило {n}. {imya}: {len(tab)} клеток -",
          ok(all(tab[(a, b)] == f(a, b) for a in T for b in T), f"{imya}: таблица = формула"))
    v = vektory(pravila[n])[-1]
    print(f"  вектор в файле {v} -", ok(v == [tab[(a, b)] for a in str_ for b in sto], f"{imya}: вектор = таблица"))

print("\nПравило 4, первая часть: менять на месте(р) = ворота(¬р)")
v4 = vektory(pravila[4])[0]
print(f"  вектор в файле {v4} -", ok(v4 == [menyat(r) for r in T], "менять на месте: вектор = формула"))

print("\nПравило 6: три действия из таблицы файла")
shapka, stroki = tablicy(pravila[6])[0]
sto6 = [trit(y) for y in shapka[1:]]
slova6 = {"собирать": sobirat, "с нуля": s_nulya, "искать": iskat}
for s in stroki:
    imya = s[0].split(" =")[0]
    print(f"  {s[0]}: {[trit(y) for y in s[1:]]} -",
          ok([trit(y) for y in s[1:]] == [slova6[imya](e) for e in sto6], f"собрать = ворота(е) и т.д.: {imya}"))
for i, e in enumerate(sto6):
    chislo = sum(trit(s[1 + i]) == 1 for s in stroki)
    print(f"  е = {e}: единиц {chislo} -", ok(chislo == 1, "при любом е срабатывает ровно одно"))
print("  формула файла для правила 7 - придумывать = ворота(¬ есть ли где-то):",
      {e: pridumyvat(e) for e in T}, "- при е = −1 придумываю, иначе нет")

print("\nСлова правил против таблиц")
tab = tablitsy[1]
print("  1: единица одна, в углу -", ok([k for k, v in tab.items() if v == 1] == [(1, 1)], "хранить: единица только (1, 1)"))
print("  1: про частоту не знаю - не храню -", ok(all(tab[(0, s)] == -1 for s in T), "строка ч = 0 вся −1"))
print("  1: «Проверено программой» внизу: хранить = ворота(ч ∧ с) -",
      ok(all(hranit(ch, s) == vorota(I(ch, s)) for ch in T for s in T), "ворота(ч ∧ с) = оба точно(ч, с) на всех 9"))
tab = tablitsy[2]
print("  2: точный ответ остаётся, только если оба говорят одно -",
      ok(all(tab[(x, y)] == (x if x == y else 0) for x in T for y in T), "согласие"))
print(f"  2: согласие(1, −1) = {soglasie(1, -1)}; одно место (сайт) = −1 -",
      ok(soglasie(1, -1) == 0, "два места дают 0"))
tab = tablitsy[3]
print("  3: клетка −1 одна - переложили, а записки нет -",
      ok([k for k, v in tab.items() if v == -1] == [(1, -1)], "−1 только в (1, −1)"))
print("  3: не трогали - на месте; есть записка - пойду по ней -",
      ok(all(tab[(-1, z)] == 1 for z in T) and all(tab[(p, 1)] == 1 for p in T), "строка −1 и столбец 1 - единицы"))
print(f"  3: история: с листком найду({1}, {1}) = {naydu(1, 1)}, без листка найду({1}, {-1}) = {naydu(1, -1)}")
print(f"  4: работает {menyat(1)}, не знаю {menyat(0)}, сломано {menyat(-1)} -",
      ok((menyat(1), menyat(0), menyat(-1)) == (-1, -1, 1), "только сломанное"))
print(f"  4: «дорога назад, наверное, есть»: заменить(1, 0) = {zamenit(1, 0)} -",
      ok(zamenit(1, 0) == -1, "перед нулём ворота закрыты"))
tab = tablitsy[5]
print("  5: без сверки всегда 0, со сверкой - само решение -",
      ok(all(tab[(r, s)] == 0 for r in T for s in (-1, 0)) and all(tab[(r, 1)] == r for r in T), "внести = основание"))

print("\nЧисла")
print("  семью восемь:", 7 * 8, "=", "+".join(["8"] * 7), "=", sum([8] * 7), "-",
      ok(7 * 8 == sum([8] * 7) == 56, "56"))

print("\nПравило 7: остановка поиска по долям")
p, porog = Fraction(1, 2), Fraction(5, 100)          # «хотя бы 1 раз из 2» - худший случай; «не чаще 5 из 100»
pustye = [p ** k for k in range(9)]                    # шанс k пустых подряд, если задача есть
for k in range(1, 7):
    print(f"  {k} пустых подряд при существующей задаче: 1 из {pustye[k].denominator} = {float(pustye[k]):.4f}"
          f" {'<' if pustye[k] < porog else '>='} {float(porog)}")
granica = min(k for k in range(1, 9) if pustye[k] < porog)
print(f"  граница из долей: {granica} -", ok(granica == 5 and pustye[4] >= porog and pustye[5] < porog, "хватит после пятого"))
print("  1/32 < 5/100 <= 1/16 -", ok(pustye[5] < porog <= pustye[4], "неравенство из строки «Действие»"))
# Число запросов N, если задача есть: нашёлся на k-м - (1/2)^k, пять пустых - тоже (1/2)^5.
nashlos = [pustye[k - 1] * (1 - p) for k in range(1, granica + 1)]   # нашёл ровно на k-м запросе
shansy = nashlos[:-1] + [nashlos[-1] + pustye[granica]]               # на k-м запросе поиск кончился
srednee = sum(Fraction(k) * sh for k, sh in enumerate(shansy, 1))
print(f"  шансы числа запросов 1..{granica}: {[str(s) for s in shansy]}, сумма {sum(shansy)} -",
      ok(sum(shansy) == 1, "все исходы перечислены"))
print(f"  среднее число запросов, если задача есть: {srednee} = {float(srednee):.4f} -",
      ok(srednee == Fraction(31, 16) and abs(srednee - 2) < Fraction(1, 4), "31/16, примерно второй запрос"))
propusheno = pustye[granica]
print(f"  задача есть, но все {granica} запросов пустые: {propusheno} = {float(propusheno):.4f} -",
      ok(propusheno > 0, "«до конца приходится ТОЛЬКО когда задачи нет»: противоречие, шанс {propusheno} > 0"))
random.seed(5)


def poisk():
    for k in range(1, granica + 1):
        if random.random() < 1 / 2:
            return k, True
    return granica, False


isky = [poisk() for _ in range(400_000)]
print(f"  подбрасыванием, 400000 поисков при существующей задаче: в среднем "
      f"{sum(k for k, _ in isky) / len(isky):.3f} запроса; все пять пустые - "
      f"{sum(not n for _, n in isky) / len(isky):.4f} (точная доля {float(propusheno):.4f})")
print("  граница зависит только от двух долей (первая - худший случай):")
for pp, dd in ((Fraction(1, 2), Fraction(5, 100)), (Fraction(2, 3), Fraction(5, 100)),
               (Fraction(1, 2), Fraction(1, 10)), (Fraction(1, 2), Fraction(1, 100))):
    g = next(k for k in range(1, 60) if (1 - pp) ** k < dd)
    print(f"    находит {pp.numerator} из {pp.denominator}, ошибка не чаще {dd.numerator} из {dd.denominator}: "
          f"хватит после {g}")

print("\nСпорные места (из otvet-E5.md)")
print(f"  7 - «есть ли где-то» = −1 после пяти пустых. Книжное «есть ли» (Е.2 правило 4): не нашёл (−1), "
      f"список неполный (−1) → {est_li(-1, -1)}; список полный → {est_li(-1, 1)}. Лазейка «задача есть, "
      f"а я её не нашёл» открыта с весом {propusheno}.")
print(f"  7 - заголовок правила 6 «частей ТОЧНО нет»: по тем же долям это верно в {1 - propusheno} случаев "
      f"({float(1 - propusheno) * 100:.1f} %), не всегда.")
print(f"  7 - «находится в среднем примерно со второго»: среди найденных среднее "
      f"{float(sum(Fraction(k) * s for k, s in enumerate(nashlos, 1)) / sum(nashlos)):.3f}; "
      f"не находится вовсе в {propusheno} случаев.")
print("  1 - «тетрадка уже врёт»: устаревшая запись в Е.6 правило 4 - годно = основание(записано, годна): "
      "основание(1, -1) =", osnovanie(1, -1), ", а не −1.")
print("  4 - «загляну в настройки»: у «менять на месте» один вход «работает ли»; отдельного входа «смотрю или "
      "лезу» в формуле нет:", [menyat(r) for r in T])

print(f"\nРасхождений: {len(ne_sovpalo)}")
for chto in ne_sovpalo:
    print("  -", chto)
