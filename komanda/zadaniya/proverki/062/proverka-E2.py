#!/usr/bin/env python3
# proverka-E2.py - пересчёт формул, таблиц и чисел из E2.md (Е.2 «Не знаю»).
# Запуск из папки шага: python3 -I proverka-E2.py [E2.md]
# Ничего не меняет. E2.md читает только затем, чтобы сверить таблицы, векторы
# и строки «Действие» с тем, что выходит из формул.
# Строки «справочно к ...» - не проверка текста, а числа к строкам ответа.
# В конце печатает число расхождений и выходит с ним же (0 - всё сошлось).

import calendar
import re
import sys
from decimal import Decimal
from fractions import Fraction
from functools import reduce
from itertools import permutations, product
from pathlib import Path

T = (-1, 0, 1)
NET = object()  # «отсутствует»: не трит и не равен ни одному триту

# Нижний уровень: И - берёт меньшее, ИЛИ - берёт большее, НЕ меняет знак, ворота, 0.
I = lambda x, y: min(x, y)
ILI = lambda x, y: max(x, y)
NE = lambda x: -x
vorota = lambda x: 1 if x == 1 else -1                                  # вектор (−1, −1, 1)

# Следующий уровень.
ne_znayu = lambda x: I(NE(vorota(x)), NE(vorota(NE(x))))                # вектор (−1, 1, −1)
podtverdit = lambda a, y: ILI(a, I(y, 0))                               # (−1, 0, 0, 0, 0, 0, 1, 1, 1)

# Слова из правил - формулы ровно как в E2.md.
osnovanie = lambda x, b: ILI(I(x, b), I(NE(b), 0))                      # правило 1
est_li = lambda n, p: ILI(n, I(NE(p), 0))                               # правило 4
soglasie = lambda x, y: ILI(I(x, y), I(ILI(x, y), 0))                   # правило 9
rabotaet = lambda x: -1 if x is NET else 1                              # правило 3

ne_sovshalo = 0


def ok(nazvanie, uslovie, vyshlo=""):
    global ne_sovshalo
    if not uslovie:
        ne_sovshalo += 1
    print(("  ОК   " if uslovie else "  НЕ СОВПАЛО   ") + nazvanie
          + ("" if uslovie else "   | вышло: " + str(vyshlo)))


# --- Чтение E2.md ---------------------------------------------------------

put = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("E2.md")
tekst = put.read_text(encoding="utf-8").splitlines()


def chislo(kletka):
    """Клетка таблицы: «−1», «0», «1» или «отсутствует»."""
    k = kletka.strip().replace("−", "-")
    return NET if k == "отсутствует" else int(k)


def tablitsa(yakor):
    """Таблица E2.md, в которой есть строка с якорем: список строк по клеткам."""
    i = next(n for n, s in enumerate(tekst) if yakor in s)
    a = i
    while a > 0 and tekst[a - 1].startswith("|"):
        a -= 1
    b = i
    while b + 1 < len(tekst) and tekst[b + 1].startswith("|"):
        b += 1
    return [[k.strip() for k in s.strip().strip("|").split("|")] for s in tekst[a:b + 1]]


def dannye(tab):
    """Строки таблицы без шапки и без разделителя."""
    return [r for r in tab[1:] if not all(set(k) <= set("-:") for k in r)]


def vektor_posle(yakor):
    """Все скобки с числами из первой строки на «Вектор» после строки с якорем."""
    i = next(n for n, s in enumerate(tekst) if yakor in s)
    s = next(s for s in tekst[i:] if s.startswith("Вектор"))
    return [[int(k.replace("−", "-")) for k in sk.split(",")]
            for sk in re.findall(r"\(([^()]*\d[^()]*)\)", s)]


print("== 0. Структура E2.md ==")
zagolovki = [int(m.group(1)) for s in tekst if (m := re.match(r"\*\*Правило (\d+)\.", s))]
ok("заголовков правил десять, номера подряд", zagolovki == list(range(1, 11)), zagolovki)
dejstviya = [s for s in tekst if s.startswith("*Действие:")]
ok("строк «Действие» десять, в каждой есть Пример, Контрпример и «Проверено программой»",
   len(dejstviya) == 10
   and all("Пример:" in s and "Контрпример:" in s and "Проверено программой" in s for s in dejstviya),
   len(dejstviya))
spravka = put.with_name("spravka") / "E-pravila.md"
if spravka.exists():
    vse = spravka.read_text(encoding="utf-8").splitlines()
    a = vse.index("## Е.2. Не знаю")
    b = next(n for n in range(a + 1, len(vse)) if vse[n].startswith("## "))
    ok("раздел Е.2 в spravka/E-pravila.md совпадает с E2.md слово в слово (вместе с заголовком)",
       [s.rstrip() for s in vse[a:b] if s.strip()] == [s.rstrip() for s in tekst if s.strip()])

print("== Вступление. Слова, из которых всё собрано ==")
ok("ИЛИ: x ∨ y = ¬(¬x ∧ ¬y) на всех девяти наборах и берёт большее",
   all(ILI(x, y) == NE(I(NE(x), NE(y))) == max(x, y) for x, y in product(T, repeat=2)))
ok("ворота: ворота(1) = 1, остальное −1, вектор (−1, −1, 1)", [vorota(x) for x in T] == [-1, -1, 1])
ok("не знаю?(x) = ¬ворота(x) ∧ ¬ворота(¬x), вектор (−1, 1, −1)", [ne_znayu(x) for x in T] == [-1, 1, -1])
ok("подтвердить(A, y) = A ∨ (y ∧ 0): «да» и «не знаю» не трогает; «нет» остаётся только при y = −1",
   [podtverdit(a, y) for a in T for y in T]
   == [a if a != -1 else (-1 if y == -1 else 0) for a in T for y in T])

print("== Правило 1. Не знаю - значит 0 ==")
v_tekste = [chislo(k) for r in dannye(tablitsa("сказано \\ основание")) for k in r[1:]]
v_raschet = [osnovanie(x, b) for x in T for b in T]
ok("таблица основания из файла = формула (x ∧ b) ∨ (¬b ∧ 0), все 9 клеток", v_tekste == v_raschet, (v_tekste, v_raschet))
ok("правило словами: основание есть (b = 1) - берём x; его нет или не знаем - 0",
   v_raschet == [x if b == 1 else 0 for x in T for b in T])
ok("вектор в тексте (0, 0, −1, 0, 0, 0, 0, 0, 1)",      # в правиле 1 вектор стоит до формулы
   vektor_posle("сказано \\ основание") == [[0, 0, -1, 0, 0, 0, 0, 0, 1]],
   vektor_posle("сказано \\ основание"))
ne_nuli = [(x, b) for x in T for b in T if osnovanie(x, b) != 0]
ok("не нулей в таблице два, оба в столбце «основание есть»", ne_nuli == [(-1, 1), (1, 1)], ne_nuli)
ok("«есть основание - правая скобка даёт −1, и ИЛИ берёт левую: x»",
   I(NE(1), 0) == -1 and all(osnovanie(x, 1) == I(x, 1) for x in T))
ok("«нет основания или не знаю - правая даёт 0, левая не больше нуля, выходит 0»",
   all(I(NE(b), 0) == 0 and I(x, b) <= 0 and osnovanie(x, b) == 0 for x in T for b in (-1, 0)))
ok("урок: тишина (сказано 0) → 0 при любом основании; «никто не возразил» → 1 не выходит",
   all(osnovanie(0, b) == 0 for b in T))
ok("решил задачу (сказано 1, основание 1) → 1; остальные при том же основании → 0",
   osnovanie(1, 1) == 1 and osnovanie(0, 1) == 0)
ok("строка «Действие»: нет основания → 0 (при любом сказанном)",
   all(osnovanie(x, -1) == 0 for x in T))
ok("справочно к ошибке 1: основание(0, 1) = 0 - в строке «сказано 0» одно основание ноль не меняет",
   osnovanie(0, 1) == 0)

print("== Правило 2. «Очевидно» - это 0 ==")
ok("0.1 + 0.2 == 0.3 → False", (0.1 + 0.2 == 0.3) is False)
ok("Python печатает 0.1 + 0.2 как 0.30000000000000004", repr(0.1 + 0.2) == "0.30000000000000004")
ok("сумма чуть больше 0,3", Decimal(0.1 + 0.2) > Decimal("0.3"))
a, b, s = Fraction(0.1), Fraction(0.2), Fraction(0.1 + 0.2)
print(f"     хранимое 0,1 больше настоящего на {float(a - Fraction(1, 10)):.2e};"
          f" 0,2 - на {float(b - Fraction(1, 5)):.2e}; сумма - на {float(s - Fraction(3, 10)):.2e}")
ok("оба слагаемых округлены вверх, а не обрезаны", a > Fraction(1, 10) and b > Fraction(1, 5))
# Если бы хвост именно обрезали: 0,1 лежит в [2^-4, 2^-3), шаг 2^-56; 0,2 - в [2^-3, 2^-2), шаг 2^-55.
obrezano = Fraction(2 ** 56 // 10, 2 ** 56) + Fraction(2 ** 55 // 5, 2 ** 55)
ok("справочно к ошибке 2: с обрезанным хвостом сумма была бы меньше 0,3", obrezano < Fraction(3, 10),
   float(obrezano))
ok("примера нет → 0 при любом «сказано»", all(osnovanie(x, -1) == 0 for x in T))
ok("пример показали, он показал −1 → левая скобка −1 ∧ 1 = −1", osnovanie(-1, 1) == -1 == I(-1, 1))
ok("строка «Действие»: «очевидно же» без примера → 1 нельзя", osnovanie(1, -1) == 0)
ok("справочно к неясному месту: если «сказано» - само утверждение (1), формула даёт 1, а не −1",
   osnovanie(1, 1) == 1)

print("== Правило 3. Вопроса нет - значит, отсутствует ==")
v_tekste = [chislo(k) for k in dannye(tablitsa("| срабатывает(x) |"))[0][1:]]
ok("таблица «срабатывает» из файла: (1, 1, 1, −1) для −1, 0, 1, отсутствует",
   v_tekste == [1, 1, 1, -1] == [rabotaet(x) for x in T + (NET,)], v_tekste)
ok("вектор в тексте (1, 1, 1, −1)", vektor_posle("| срабатывает(x) |") == [[1, 1, 1, -1]])
ok("«отсутствует» не равно ни одному триту; даже 0 и −1 правило запускают",
   all(NET != t for t in T) and rabotaet(0) == 1 and rabotaet(-1) == 1 and rabotaet(NET) == -1)
ok("контрпример строки «Действие»: пустую клетку считать −1 нельзя - при «отсутствует» ответа нет вовсе",
   rabotaet(NET) == -1)

print("== Правило 4. Не нашёл - значит, не знаю ==")
v_tekste = [chislo(k) for r in dannye(tablitsa("нашёл \\ список")) for k in r[1:]]
v_raschet = [est_li(n, p) for n in (-1, 1) for p in (-1, 1)]
ok("таблица «есть ли» из файла (строки «нет», «да») = формула нашёл ∨ (¬полный ∧ 0)",
   v_tekste == v_raschet == [0, -1, 1, 1], (v_tekste, v_raschet))
ok("вектор в тексте (0, −1, 1, 1)",                      # в правиле 4 вектор тоже стоит до формулы
   vektor_posle("нашёл \\ список") == [[0, -1, 1, 1]], vektor_posle("нашёл \\ список"))
ok("формула на всех девяти наборах, и с «не знаю» на входе: нашёл - 1; не нашёл и список полный - −1; иначе 0",
   all(est_li(n, p) == (1 if n == 1 else (-1 if (n == -1 and p == 1) else 0)) for n in T for p in T))
ok("короче: есть ли = подтвердить(нашёл, ¬полный), все 9 наборов",
   all(est_li(n, p) == podtverdit(n, NE(p)) for n in T for p in T))
ok("пример: 25 человек, всех обошёл, без тетради никого → −1", est_li(-1, 1) == -1)
ok("ключи: в куртке (список карманов полный) → −1; про квартиру (список неполный) → 0",
   est_li(-1, 1) == -1 and est_li(-1, -1) == 0)
ok("контрпример строки «Действие»: в журнале записи нет, искал не везде → 0, а не −1 и не 1",
   est_li(-1, -1) == 0)
ok("справочно к ошибке 3: «нашёл» даёт 1 при любом списке; −1 выходит только при «не нашёл и список полный»",
   [est_li(1, p) for p in T] == [1, 1, 1]
   and [(n, p) for n in T for p in T if est_li(n, p) == -1] == [(-1, 1)])

print("== Правило 5. «Не нашли» не значит «нет» ==")
naivno = lambda g: g % 4 == 0
pravilno = calendar.isleap
ok("2020 - да, 2023 - нет, 2024 - да: три теста сходятся с календарём",
   [(g, naivno(g)) for g in (2020, 2023, 2024)] == [(2020, True), (2023, False), (2024, True)]
   and all(naivno(g) == pravilno(g) for g in (2020, 2023, 2024)))
ok("1900 делится на 4: наивная программа говорит «високосный», календарь - нет",
   1900 % 4 == 0 and naivno(1900) and not pravilno(1900))
ok("2000 - високосный", naivno(2000) and pravilno(2000))
ok("«делится на 100 - високосный, только если делится на 400» - совпадает с календарём Python на 1583-9999",
   all((g % 4 == 0 and (g % 100 != 0 or g % 400 == 0)) == pravilno(g) for g in range(1583, 10000)))
oshibki = [g for g in range(1901, 2301) if naivno(g) != pravilno(g)]
print(f"     справочно (в тексте нет): в 400 годах подряд наивная программа ошибается в {len(oshibki)}: {oshibki}")
ok("для тестов «полный» = −1: пока не нашёл, ¬(−1) ∧ 0 = 0; нашёл - 1",
   NE(-1) == 1 and I(NE(-1), 0) == 0 == est_li(-1, -1) and est_li(1, -1) == 1)
ok("контрпример строки «Действие»: три теста прошли → «ошибок нет» нельзя: выходит 0",
   est_li(-1, -1) == 0)
ok("справочно к ошибке 4: единица выходит только при «нашли» (нашёл = 1)",
   [(n, p) for n in T for p in T if est_li(n, p) == 1] == [(1, -1), (1, 0), (1, 1)])

print("== Правило 6. Да - делаю, нет - не делаю, не знаю - ищу ==")
v_tekste = [chislo(k) for r in dannye(tablitsa("делаю = ворота(x)")) for k in r[1:]]
v_raschet = [vorota(x) for x in T] + [ne_znayu(x) for x in T] + [vorota(NE(x)) for x in T]
ok("таблица из файла: делаю, ищу, не делаю = ворота(x), не знаю?(x), ворота(¬x)", v_tekste == v_raschet, v_tekste)
ok("векторы в тексте: делаю (−1, −1, 1), ищу (−1, 1, −1), не делаю (1, −1, −1)",
   vektor_posle("не делаю = ворота(¬x)") == [[-1, -1, 1], [-1, 1, -1], [1, -1, -1]])
ok("в каждом столбце ровно одна единица, для всех трёх тритов",
   all([vorota(x), ne_znayu(x), vorota(NE(x))].count(1) == 1 for x in T))
ok("флешка: «проверена?» - не знаю → ищу = 1, делаю = −1", ne_znayu(0) == 1 and vorota(0) == -1)
ok("строка «Действие»: из трёх ворот открыты ровно одни", all(sum(v == 1 for v in (vorota(x), ne_znayu(x), vorota(NE(x)))) == 1 for x in T))
ok("справочно к неясному месту: при x = 0 строка «не делаю» тоже даёт −1", vorota(NE(0)) == -1)

print("== Правило 7. Не знаю - так и говорю ==")
ok("таблица из файла: −1 - «нет», 0 - «пока не знаю, проверю», 1 - «да»",
   dannye(tablitsa("| говорю |")) == [["говорю", "«нет»", "«пока не знаю, проверю»", "«да»"]])


def govoryu(x):
    if vorota(x) == 1:
        return "«да»"
    if vorota(NE(x)) == 1:
        return "«нет»"
    if ne_znayu(x) == 1:
        return "«пока не знаю, проверю»"
    return "ничего"


ok("формула: «да», если ворота(x) = 1; «нет», если ворота(¬x) = 1; «пока не знаю, проверю», если не знаю?(x) = 1;"
   " срабатывает ровно одно",
   all(govoryu(x) == {1: "«да»", -1: "«нет»", 0: "«пока не знаю, проверю»"}[x] for x in T))

print("== Правило 8. Пересказ - это 0 ==")
ok("пересказ (подлинник = −1) → 0 при любом сказанном", all(osnovanie(x, -1) == 0 for x in T))
ok("«пересказ - не ложь»: по одному пересказу −1 не выходит", -1 not in [osnovanie(x, -1) for x in T])
ok("подлинник открыт → выходит то, что в нём написано: x", all(osnovanie(x, 1) == x for x in T))
ok("контрпример строки «Действие»: по пересказу ставить 1 нельзя", osnovanie(1, -1) == 0)

print("== Правило 9. Двое спорят ==")
v_tekste = [chislo(k) for r in dannye(tablitsa("| ⊗ |")) for k in r[1:]]
v_raschet = [soglasie(x, y) for x in T for y in T]
ok("таблица согласия из файла (шапка ⊗) = формула (x ∧ y) ∨ ((x ∨ y) ∧ 0), все 9 клеток",
   v_tekste == v_raschet, (v_tekste, v_raschet))
ok("правило словами: одинаково - общее значение, разное - 0",
   v_raschet == [x if x == y else 0 for x in T for y in T])
ok("вектор в тексте (−1, 0, 0, 0, 0, 0, 0, 0, 1)", vektor_posle("| ⊗ |") == [[-1, 0, 0, 0, 0, 0, 0, 0, 1]])
ok("«не знаю» и «да» вместе - «не знаю»", soglasie(0, 1) == 0 == soglasie(1, 0))
ok("«да» и «нет»: И скажет −1, согласие скажет 0", I(1, -1) == -1 and soglasie(1, -1) == 0)
ok("совпали - левая скобка даёт общее значение; разошлись - правая 0, левая не больше нуля",
   all(soglasie(x, x) == x for x in T)
   and all(I(ILI(x, y), 0) == 0 and I(x, y) <= 0 and soglasie(x, y) == 0 for x in T for y in T if x != y))
ok("спор «3 из 4» → 0 при любом порядке сверки",
   all(reduce(soglasie, p) == 0 for p in permutations((1, 1, 1, -1))))
ok("контрпример строки «Действие»: взять одни часы («новее») - при споре согласие даёт 0, а не их значение",
   soglasie(1, -1) == 0 and soglasie(-1, 1) == 0)
ok("справочно к ошибке 5: часы сошлись на «да» - согласие(1, 1) = 1 без основания;"
   " правило 1 с теми же словами без основания даёт 0",
   soglasie(1, 1) == 1 and osnovanie(1, -1) == 0)

print("== Правило 10. «Нет» - только когда закрыты все лазейки ==")
v_tekste = [chislo(k) for r in dannye(tablitsa("подтвердить | лазейки нет")) for k in r[1:]]
v_raschet = [podtverdit(a, y) for a in T for y in T]
ok("таблица «подтвердить» из файла: (−1, 0, 0, 0, 0, 0, 1, 1, 1)", v_tekste == v_raschet, (v_tekste, v_raschet))
ok("вектор в тексте (−1, 0, 0, 0, 0, 0, 1, 1, 1)", vektor_posle("подтвердить | лазейки нет") == [[-1, 0, 0, 0, 0, 0, 1, 1, 1]])
ok("основание(x, b) = подтвердить(x ∧ b, ¬b), все 9 наборов",
   all(osnovanie(x, b) == podtverdit(I(x, b), NE(b)) for x in T for b in T))
ok("есть ли = подтвердить(нашёл, ¬полный), все 9 наборов",
   all(est_li(n, p) == podtverdit(n, NE(p)) for n in T for p in T))
ok("согласие(x, y) = подтвердить(x ∧ y, x ∨ y), все 9 наборов",
   all(soglasie(x, y) == podtverdit(I(x, y), ILI(x, y)) for x in T for y in T))
ok("правило 1 в таблице: «сказали „нет“, подкрепить нечем» → 0 (лазейка ¬(−1) = 1)",
   podtverdit(I(-1, -1), NE(-1)) == 0)
ok("правила 4 и 5 в таблице: «не нашёл, но искал не везде» → 0", podtverdit(-1, NE(-1)) == 0)
sluchai = {(x, y): (ILI(x, y), soglasie(x, y)) for x in T for y in T if I(x, y) == -1}
ok("правило 9 в таблице: когда И даёт −1, лазейка x ∨ y равна 1 (другой сказал «да») или 0 (другой «не знаю»),"
   " и оба раза выходит 0; только два «нет» дают −1",
   sluchai == {(-1, -1): (-1, -1), (-1, 0): (0, 0), (-1, 1): (1, 0), (0, -1): (0, 0), (1, -1): (1, 0)})
ok("телефон: «искал везде?» - нет (−1), лазейка 1 → 0; беззвучный режим - лазейка есть → 0;"
   " по списку - лазейки нет → −1",
   NE(-1) == 1 and podtverdit(-1, 1) == 0 and podtverdit(-1, 0) == 0 and podtverdit(-1, -1) == -1)
ok("контрпример: «в кармане нет - значит, потерял» - «нет» при открытой лазейке: выходит 0",
   podtverdit(-1, 1) == 0)
ok("«да» сторожит И: одного «не знаю» хватает, и 1 уже не выйдет", I(1, 0) == 0 and I(1, -1) == -1)
ok("в таблице правила 10 три строки: правило 1; правила 4 и 5; правило 9",
   [r[0] for r in dannye(tablitsa("правило | когда «нет» нельзя"))]
   == ["основание, правило 1", "«не нашли», правила 4 и 5", "двое спорят, правило 9"])

print("== Источники ==")
istochnik = next(s for s in tekst if s.startswith("*Источники:*"))
metki = [m for ch in re.findall(r"слой \d \(([^)]*)\)", istochnik) for m in ch.split(", ")]
print(f"     меток свода в источниках: {len(metki)} на 10 правил: {metki}")
print(f"     знаков ⊗ в E2.md: {put.read_text(encoding='utf-8').count('⊗')}")

print()
print(f"Расхождений: {ne_sovshalo}")
sys.exit(ne_sovshalo)
