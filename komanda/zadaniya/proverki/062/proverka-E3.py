#!/usr/bin/env python3
# proverka-E3.py - пересчёт таблиц, векторов, формул и примеров из E3.md (Е.3 «Проверено и ворота»).
# Запуск из папки шага: python3 -I proverka-E3.py [E3.md]
# Ничего не меняет. Таблицы и векторы читаются из самого E3.md и сверяются с формулами правил.
# В конце - раздел «Спорные места»: значения клеток, о которых идёт речь в otvet-E3.md.

import re
import sys
from pathlib import Path

T = (-1, 0, 1)
MINUS = "\u2212"  # типографский минус «−», как в книге

# Шаг А: И - меньшее, ИЛИ - большее, НЕ - смена знака.
I = lambda x, y: min(x, y)
ILI = lambda x, y: max(x, y)
NE = lambda x: -x

# Прежние слова (spravka/V-dejstviya.md; «не знаю?» - Е.2 правило 6; «есть ли» - Е.6).
vorota = lambda x: 1 if x == 1 else -1                        # пропускает только 1
vozmozno = lambda x: NE(vorota(NE(x)))                        # пропускает всё, кроме «нет»
ne_znayu = lambda x: I(NE(vorota(x)), NE(vorota(NE(x))))      # пропускает только 0
osnovanie = lambda x, b: ILI(I(x, b), I(NE(b), 0))            # (x ∧ b) ∨ (¬b ∧ 0)
soglasie = lambda x, y: ILI(I(x, y), I(ILI(x, y), 0))         # (x ∧ y) ∨ ((x ∨ y) ∧ 0)
est_li = lambda n, p: ILI(n, I(NE(p), 0))                     # нашёл ∨ (¬полный ∧ 0)

# Вводка Е.3: два новых слова.
oba_tochno = lambda a, b: I(vorota(a), vorota(b))
hot_odno = lambda a, b: ILI(vorota(a), vorota(b))

# Слова правил 2-13 - формулы из самого E3.md.
provereno = lambda r, s: I(r, osnovanie(r, s))                # 2: проверено = р ∧ основание(р, с)
nesti = lambda n, g: I(vorota(n), vozmozno(g))                # 3: нести = ворота(н) ∧ возможно(г)
trevoga = lambda n, ch: I(vorota(n), NE(vorota(ch)))          # 4: тревога = ворота(н) ∧ ¬ворота(ч)
urok = lambda *chasti: min(chasti)                            # 6: И по всем частям
naruzhu = lambda p, pr: oba_tochno(p, pr)                     # 7
propustit = lambda x, pr: vorota(osnovanie(x, pr))            # 8
vklyuchit = vorota                                            # 9
prinyat = lambda o: vorota(NE(o))                             # 10
usomnitsya = lambda x, s: osnovanie(x, NE(s))                 # 12
mozhno = lambda o, r: hot_odno(o, r)                          # 13


def ekspertiza(x, v, z):                                      # 5: (н ∧ основание(в, з)) ∨ (¬н ∧ x), н = не знаю?(x)
    n = ne_znayu(x)
    return ILI(I(n, osnovanie(v, z)), I(NE(n), x))


# Правило 5 словами (без формулы): ответ не 0 - не трогаем; ответ 0 - основание(вердикт, независима).
ekspertiza_slovami = lambda x, v, z: x if x != 0 else osnovanie(v, z)

ne_sovpalo = []


def ok(uslovie, chto):
    if not uslovie:
        ne_sovpalo.append(chto)
    return "ОК" if uslovie else "НЕ СОВПАЛО"


put = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("E3.md")
text = put.read_text(encoding="utf-8").replace(MINUS, "-")
chasti = re.split(r"(?m)^\*\*Правило (\d+)\. ", text)
vvod, pravila = chasti[0], {int(chasti[i]): chasti[i + 1] for i in range(1, len(chasti), 2)}


def tablicy(blok):
    """Таблицы блока: список таблиц, каждая - список строк, строка - список ячеек."""
    out, tek = [], []
    for stroka in blok.splitlines():
        if stroka.startswith("|"):
            yacheyki = [y.strip() for y in stroka.strip().strip("|").split("|")]
            if not all(re.fullmatch(r"-+", y) for y in yacheyki):  # строка-разделитель не считается
                tek.append(yacheyki)
        elif tek:
            out.append(tek)
            tek = []
    if tek:
        out.append(tek)
    return out


def trit(yacheyka):
    """Первое число ячейки: «**−1**», «нет (−1)», «оба точно: −1»."""
    m = re.search(r"-?\d+", yacheyka)
    return int(m.group()) if m else None


def setka(tabl):
    """Числовая таблица: (метки столбцов, метки строк, значения по строкам)."""
    return ([trit(y) for y in tabl[0][1:]], [trit(r[0]) for r in tabl[1:]],
            [[trit(y) for y in r[1:]] for r in tabl[1:]])


def vektory(blok):
    """Все векторы в строках блока, где написано «Вектор». Порядок - как в тексте."""
    return [[int(v) for v in re.findall(r"-?\d+", v)]
            for stroka in blok.splitlines() if "Вектор" in stroka
            for v in re.findall(r"\(([^()]*)\)", stroka) if re.search(r"\d", v)]


def stroka_vektor(v):
    return "(" + ", ".join(str(x) for x in v) + ")"


print("== 1. Число правил и строк «Действие» ==")
print(f"правил в файле: {sorted(pravila)} {ok(sorted(pravila) == list(range(1, 14)), 'правил 13, номера подряд')}")
for k, blok in pravila.items():
    dejstviya = [s for s in blok.splitlines() if s.startswith("*Действие:")]
    print(f"правило {k}: строк «Действие» {len(dejstviya)}, «Проверено программой» в них "
          f"{sum('Проверено программой' in s for s in dejstviya)} "
          f"{ok(len(dejstviya) == 1 and 'Проверено программой' in dejstviya[0], f'правило {k}: одна строка Действие')}")

print("\n== 2. Вводка: «оба точно» и «хоть одно точно» ==")
t_vvod = tablicy(vvod)
print(f"таблиц в вводке: {len(t_vvod)} {ok(len(t_vvod) == 1, 'в вводке одна таблица')}")
stolbcy, stroki, znach = setka(t_vvod[0])
ozhid = [[oba_tochno(a, b) for b in T] + [hot_odno(a, b) for b in T] for a in T]
print(f"строки −1, 0, 1: {stroki} {ok(stroki == list(T), 'вводка: строки')}")
print(f"столбцы: {stolbcy} {ok(stolbcy == [-1, 0, 1, -1, 0, 1], 'вводка: столбцы')}")
print(f"таблица = формулы {stroka_vektor([x for r in znach for x in r])} "
      f"{ok(znach == ozhid, 'вводка: таблица = ворота(a) ∧ ворота(b) и ворота(a) ∨ ворота(b)')}")
v_vvod = vektory(vvod)
print(f"векторов в тексте: {len(v_vvod)} {ok(len(v_vvod) == 3, 'вводка: три вектора')}")
print(f"возможно {stroka_vektor(v_vvod[0])} {ok(v_vvod[0] == [vozmozno(x) for x in T], 'вводка: возможно (−1, 1, 1)')}")
print(f"оба точно {stroka_vektor(v_vvod[1])} {ok(v_vvod[1] == [x for r in ozhid for x in r[:3]], 'вводка: вектор оба точно')}")
print(f"хоть одно точно {stroka_vektor(v_vvod[2])} {ok(v_vvod[2] == [x for r in ozhid for x in r[3:]], 'вводка: вектор хоть одно точно')}")
print(f"единиц: оба точно {v_vvod[1].count(1)} из 9, хоть одно точно {v_vvod[2].count(1)} из 9 "
      f"{ok((v_vvod[1].count(1), v_vvod[2].count(1)) == (1, 5), 'вводка: одна из девяти и пять из девяти')}")
print(f"нулей на выходе: {sum(x == 0 for x in v_vvod[1] + v_vvod[2])} {ok(all(x != 0 for x in v_vvod[1] + v_vvod[2]), 'вводка: нулей на выходе нет')}")
print(f"напоминание «основание(x, b) = (x ∧ b) ∨ (¬b ∧ 0)»: b = 1 → x {ok(all(osnovanie(x, 1) == x for x in T), 'основание: есть - выходит x')}; "
      f"b = −1 и b = 0 → 0 {ok(all(osnovanie(x, b) == 0 for x in T for b in (-1, 0)), 'основание: нет - 0')}")
print(f"возможно(x) = ¬ворота(¬x): {ok(all(vozmozno(x) == NE(vorota(NE(x))) for x in T), 'возможно = ¬ворота(¬x)')}")
print(f"«не знаю?»: {stroka_vektor([ne_znayu(x) for x in T])} {ok([ne_znayu(x) for x in T] == [-1, 1, -1], 'не знаю? пропускает только 0: (−1, 1, −1)')}; "
      f"в напоминании в начале Е.3 его нет {ok('не знаю?' not in vvod, 'в вводке Е.3 «не знаю?» не напомнён')}")

print("\n== 3. Таблицы и векторы правил ==")
FORMULY = {  # номер правила: (чем считается, функция двух входов)
    2: ("р ∧ основание(р, с)", provereno),
    3: ("ворота(н) ∧ возможно(г)", nesti),
    4: ("ворота(н) ∧ ¬ворота(ч)", trevoga),
    5: ("экспертиза(0, в, з) - таблица только для ответа 0", lambda v, z: ekspertiza(0, v, z)),
    6: ("И", I),
    7: ("оба точно(п, пр)", naruzhu),
    8: ("ворота(основание(x, пр))", propustit),
    12: ("основание(x, ¬с)", usomnitsya),
    13: ("хоть одно точно(о, р)", mozhno),
}
for k, (chem, f) in FORMULY.items():
    t = tablicy(pravila[k])
    stolbcy, stroki, znach = setka(t[0])
    po_formule = [[f(a, b) for b in T] for a in T]
    vektor = [x for r in znach for x in r]
    print(f"правило {k}: таблиц одна {ok(len(t) == 1, f'правило {k}: одна таблица')}; "
          f"оси −1, 0, 1 {ok(stolbcy == list(T) and stroki == list(T), f'правило {k}: оси таблицы')}; "
          f"таблица = {chem} {ok(znach == po_formule, f'правило {k}: таблица = формула')}; "
          f"вектор {stroka_vektor(vektor)} {ok(vektory(pravila[k]) == [vektor], f'правило {k}: вектор = таблице')}")
ODNA_STROKA = {9: ("ворота(з)", [vklyuchit(z) for z in T]),
               10: ("ворота(¬о)", [prinyat(o) for o in T]),
               11: ("ворота", [vorota(x) for x in T])}
for k, (chem, po_formule) in ODNA_STROKA.items():
    t = tablicy(pravila[k])
    stolbcy = [trit(y) for y in t[0][0][1:]]
    znach = [trit(y) for y in t[0][1][1:]]
    print(f"правило {k}: таблиц одна {ok(len(t) == 1, f'правило {k}: одна таблица')}; "
          f"столбцы −1, 0, 1 {ok(stolbcy == list(T), f'правило {k}: оси таблицы')}; "
          f"строка = {chem} {ok(znach == po_formule, f'правило {k}: таблица = формула')}; "
          f"вектор {stroka_vektor(znach)} {ok(vektory(pravila[k]) == [znach], f'правило {k}: вектор = таблице')}")

t1 = tablicy(pravila[1])
kletki = [y for r in t1[0][1:] for y in r[1:]]
odin = re.search(r"Строка за строкой: \(([^()]*)\)", text)
odnim = [int(v) for v in re.findall(r"-?\d+", odin.group(1))]
print(f"правило 1: таблиц одна {ok(len(t1) == 1, 'правило 1: одна таблица')}; клеток {len(kletki)}, разных {len(set(kletki))} "
      f"{ok(len(kletki) == len(set(kletki)) == 9, 'правило 1: девять разных клеток')}; "
      f"«одним тритом» {stroka_vektor(odnim)} {ok(odnim == [p for p in T for _ in T], 'правило 1: одним тритом - (−1, −1, −1, 0, 0, 0, 1, 1, 1)')}; "
      f"разных значений {len(set(odnim))} {ok(len(set(odnim)) == 3, 'правило 1: одним тритом только три')}")

print(f"правило 5: формула = слова на всех 27 наборах "
      f"{ok(all(ekspertiza(x, v, z) == ekspertiza_slovami(x, v, z) for x in T for v in T for z in T), 'правило 5: формула = правило, 27 наборов')}")
print(f"правило 6: частей перечислено {len('Объяснение, пример, задачи, проверочная, домашнее'.split(', '))}, "
      f"в формуле x₁ ∧ … ∧ x₅: {text.count('урок = x₁ ∧ x₂ ∧ x₃ ∧ x₄ ∧ x₅')} {ok(text.count('урок = x₁ ∧ x₂ ∧ x₃ ∧ x₄ ∧ x₅') == 1, 'правило 6: формула урока')}")
print(f"правило 8: ворота(основание(x, пр)) = оба точно(x, пр) на всех 9 "
      f"{ok(all(propustit(x, p) == oba_tochno(x, p) for x in T for p in T), 'правило 8: две записи равны')}")
print(f"правила 7 и 8: таблицы одинаковые {ok(all(naruzhu(x, p) == propustit(x, p) for x in T for p in T), 'правила 7 и 8: одна таблица')}")
print(f"глава А: ворота(сказано ∧ верить) = оба точно(сказано, верить) на всех 9 "
      f"{ok(all(vorota(I(a, b)) == oba_tochno(a, b) for a in T for b in T), 'глава А: наружу = оба точно')}")

print("\n== 4. Примеры и контрпримеры (строки «Действие» и текст правил) ==")


def primer(frag, poluch, ozhid):
    """Цитата должна быть в файле, значение - совпасть с формулой."""
    print(f"  «{frag}» → {poluch} {ok(frag in text and poluch == ozhid, frag)}")


primer("оба точно(1, 0) = **-1**", oba_tochno(1, 0), -1)
primer("хоть одно точно(0, 1) = **1**", hot_odno(0, 1), 1)
pravda_odnim = lambda p, pr: p                                   # правило 1: «одним тритом» - оставляем только правду
primer("Клетка «да, проверено» и клетка «да, никто не проверял» дали одно и то же - 1",
       (pravda_odnim(1, 1), pravda_odnim(1, -1)), (1, 1))
primer("«ответы верные» - правда 1, проверено 0", "проверял ли кто-нибудь, кроме него, - неизвестно" in text, True)
primer("билеты в черновике → -1", [provereno(-1, s) for s in T], [-1, -1, -1])
primer("решил, но до пятницы → 0", (provereno(1, -1), provereno(1, 0)), (0, 0))
primer("«проверены?» Нет. -1. Тут -1 честный", provereno(-1, 1), -1)
primer("До пятницы - 0", provereno(1, -1), 0)
primer("сначала проверил сам, потом отдал знатоку", nesti(1, 0), 1)
primer("черновик - сразу знатоку - нельзя", nesti(1, -1), -1)
primer("«Не знаю, смотрел ли кто-то» - тоже тревога", trevoga(1, 0), 1)
primer("перед публикацией текст читает другой помощник", trevoga(1, 1), -1)
primer("автор сам себе проверяющий - нельзя", trevoga(1, -1), 1)
primer("«В третьей задаче два ответа». Это -1", ekspertiza(0, -1, 1), -1)
primer("друг сказал «да», он не независим → 1 - нельзя, остаётся 0", ekspertiza(0, 1, -1), 0)
primer("Если ответ уже есть (1 или -1), правило его не трогает", [ekspertiza(x, 1, 1) for x in (1, -1)], [1, -1])
primer("(1, 1, 0, 1, 1). Урок - 0", urok(1, 1, 0, 1, 1), 0)
primer("(1, 1, -1, 1, 1). Урок - -1", urok(1, 1, -1, 1, 1), -1)
primer("(1, 1) → наружу", naruzhu(1, 1), 1)
primer("(1, 0) → наружу - нельзя", naruzhu(1, 0), -1)
primer("Если хоть один не сошёлся - не выпускаю", propustit(1, -1), -1)
primer("«я внимательный, сам посмотрю» - нельзя", propustit(1, 0), -1)
primer("порог не задан → механизм выключен", (vklyuchit(-1), vklyuchit(0)), (-1, -1))
primer("подставить «по умолчанию» - нельзя", vklyuchit(0), -1)
primer("Если необязательна - прочерк законный", prinyat(-1), 1)
primer("Если обязательна - нет", prinyat(1), -1)
primer("не решил → прочерк не принят", prinyat(0), -1)
primer("ворота(0) = ворота(-1) = -1 - склейка", (vorota(0), vorota(-1)), (-1, -1))
primer("Нет сомнения - x остаётся", [usomnitsya(x, -1) for x in T], list(T))
primer("ИИ назвал год с цитатой → 0 до проверки по подлиннику", (usomnitsya(1, 1), usomnitsya(0, 1)), (0, 0))
primer("после сомнения ворота дают -1", [vorota(usomnitsya(x, s)) for x in T for s in (0, 1)], [-1] * 6)
primer("файл - в архив со ссылкой", mozhno(1, -1), 1)
primer("стереть насовсем без решения - нельзя", (mozhno(-1, -1), mozhno(0, -1)), (-1, -1))
primer("Или если точно решено. «Наверное, отменяемо» - не считается", [mozhno(0, r) for r in T], [-1, -1, 1])

print("\n== 5. Спорные места (значения клеток - для otvet-E3.md) ==")
print(f"правило 2, заголовок «Не наступил срок - не проверено»: проверено(1, −1) = {provereno(1, -1)}, проверено(1, 0) = {provereno(1, 0)}, "
      f"а «не проверено» = «нет» в таблице правила 1 это −1")
print(f"правило 2, клетка (решил, срок наступил) = {provereno(1, 1)}: входа «кто-нибудь проверял?» у формулы нет")
print(f"«срок» в Е.6 (к сроку = есть ли(сделано, прошёл)) и в Е.3 (проверено = р ∧ основание(решил, срок)):")
print(f"  к сроку:   {[est_li(s, p) for s in T for p in T]}")
print(f"  проверено: {[provereno(r, s) for r in T for s in T]}")
print(f"правило 3, «нужна» = 0: нести {[nesti(0, g) for g in T]}; правило 4, «нужна» = 0: тревога {[trevoga(0, ch) for ch in T]}; "
      f"а принят(0) = {prinyat(0)}, ворота(усомниться(x, 0)) = {[vorota(usomnitsya(x, 0)) for x in T]}")
print(f"правило 3, «уже проверено» и экспертиза нужна: нести(1, 1) = {nesti(1, 1)}; правило 4 при чужой проверке: тревога(1, 1) = {trevoga(1, 1)}")
print(f"правило 5, пример с коллегой (ответ 0, вердикт −1): независима 1 → {ekspertiza(0, -1, 1)}, не знаю → {ekspertiza(0, -1, 0)}, нет → {ekspertiza(0, -1, -1)}")
print(f"правило 5, ответ уже есть: (1, вердикт −1, независима 1) → {ekspertiza(1, -1, 1)}; (−1, вердикт 1, независима 1) → {ekspertiza(-1, 1, 1)}; "
      f"согласие(1, −1) = {soglasie(1, -1)} (Е.2 правило 9); усомниться(1, 1) = {usomnitsya(1, 1)} (правило 12)")
print(f"правило 8, программа прошла: сказано 1 → {propustit(1, 1)}, сказано 0 → {propustit(0, 1)}, сказано −1 → {propustit(-1, 1)}")
print(f"правило 13: (необратимо, решено одним автором) → можно(−1, 1) = {mozhno(-1, 1)}")

print("\n== 6. Счёт в «Источниках» и в итоге ==")
och = re.search(r"слой 5 \(ОЧ-([\d, ]+)\)", text).group(1).split(", ")
b = re.findall(r"Б(\d+)", re.search(r"слой 6 \(([^)]*)\)", text).group(1))
print(f"ОЧ: {len(och)} номеров {och}; Б: {len(b)} номера {b}; всего {len(och) + len(b)} при правилах {len(pravila)} "
      f"{ok(len(och) + len(b) == len(pravila), 'источники: 10 + 3 = 13')}")
print(f"ОЧ по возрастанию: {och == sorted(och, key=int)} (не по возрастанию: 19 стоит перед 04 и 05)")
slova = re.search(r"все из прежних: ([^.]+)\.", text).group(1).split(", ")
print(f"слов в итоговом списке: {len(slova)} ({', '.join(slova)}); в вводке названы «два новых слова»: "
      f"оба точно, хоть одно точно {ok(all(s in text for s in ('оба точно(a, b) =', 'хоть одно точно(a, b) =')), 'в вводке два новых слова')}")

print(f"\nВсего проверок со сбоем: {len(ne_sovpalo)}")
for s in ne_sovpalo:
    print("  НЕ СОВПАЛО:", s)
print("ИТОГ: " + ("всё сошлось" if not ne_sovpalo else "есть расхождения"))
