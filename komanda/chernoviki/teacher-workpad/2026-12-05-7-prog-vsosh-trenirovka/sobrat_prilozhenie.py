# Сборка данных приложения «Тренировка ВсОШ, 7 кл.» (teacher-workpad).
# Берёт тексты без пересказа: условия — zadachi-bez-reshenij.md, разборы — razbory.md,
# ответы — testy.json и решения reshenia.py / novye.py. Пишет tekst.js в папку урока.
# Запуск: python3 sobrat_prilozhenie.py <папка урока>
import json, random, re, sys
import markdown
from reshenia import lyagushka_bystro, beg_bystro
from novye import ostanovki_bystro, perelivaniya

# образец задачи в tekst.js (window.ZADACHI):
# {"n": 1, "nazvanie": "Книжные полки", "tip": "otvet" | "programma" | "plan",
#  "uslovie": "<html>", "razbor": "<html>"}
# образец window.TESTY: {"1": [{"vvod": "10 6 4 2 1", "otvet": "4", "vidno": true}], …,
#  "7": [{"v": [6,9,15], "start": [0,0,15], "x": 3, "min": 2, "obrazec": "32 21"}]}

NAZVANIYA = ["Книжные полки", "Монеты", "Пирамида из апельсинов", "Лягушка и болото",
             "Тренировки", "Остановки", "Переливания"]
TIPY = ["otvet", "otvet", "otvet", "programma", "programma", "programma", "plan"]
VYODRA = [([6, 9, 15], [0, 0, 15], 3), ([3, 5, 8], [0, 0, 8], 4), ([4, 9, 13], [0, 0, 13], 6),
          ([5, 7, 12], [5, 7, 0], 1), ([3, 7, 10], [0, 0, 10], 5)]


# html: markdown → HTML (таблицы, блоки кода)
def html(tekst):
    return markdown.markdown(tekst, extensions=["tables", "fenced_code"])


# razdel: текст между строкой, начинающейся с nachalo, и следующим заголовком «## »
def razdel(stroki, nachalo):
    vnutri, kusok = False, []
    for s in stroki:
        if s.startswith("## ") and vnutri:
            break
        if vnutri:
            kusok.append(s)
        if s.startswith(nachalo):
            vnutri = True
    return kusok


# bez_zametok_sborki: убрать строки-заметки «*(Сборка…» и «*(Для сборки…» — они для сборщика, не для ученика
def bez_zametok_sborki(stroki):
    ostalos = []
    for s in stroki:
        if not s.startswith("*(Сборка") and not s.startswith("*(Для сборки"):
            ostalos.append(s)
    return ostalos


# do_testov: условие — до строки «**Тесты:**»
def do_testov(stroki):
    kusok = []
    for s in stroki:
        if s.startswith("**Тесты:**"):
            break
        kusok.append(s)
    return kusok


# podzagolovki: «### » в разборе → «#### » (в приложении над разбором уже есть заголовок)
def podzagolovki(stroki):
    return ["#" + s if s.startswith("### ") else s for s in stroki]


# uslovie: HTML условия задачи n
def uslovie(stroki_zadach, n):
    return html("\n".join(do_testov(razdel(stroki_zadach, "## %d. " % n))))


# razbor: HTML разбора задачи n
def razbor(stroki_razborov, n):
    kusok = bez_zametok_sborki(razdel(stroki_razborov, "## Задача %d. " % n))
    return html("\n".join(podzagolovki(kusok)))


# test: одна запись теста
def test(vvod, otvet, vidno):
    return {"vvod": vvod, "otvet": str(otvet), "vidno": vidno}


# testy_otveta: открытые тесты задач 1–3 из testy.json
def testy_otveta(spisok):
    return [test(" ".join(map(str, x)) if isinstance(x, list) else str(x), o, True) for x, o in spisok]


# dorozhka: случайная дорожка лягушки длины n (первая и последняя — кочки)
def dorozhka(n, dolya_bolota):
    seredina = "".join("#" if random.random() < dolya_bolota else "." for _ in range(n - 2))
    return "." + seredina + "."


# testy_lyagushki: 2 открытых + 6 закрытых (крайние, случайные, большой)
def testy_lyagushki(T):
    testy = [test(d + "\n" + str(k), o, True) for (d, k), o in T["lyag"]]
    nabor = [(".", 1), ("..", 5), (dorozhka(30, 0.5), 3), (dorozhka(60, 0.7), 4),
             (dorozhka(200, 0.8), 1), (dorozhka(100000, 0.6), 7)]
    for d, k in nabor:
        testy.append(test(d + "\n" + str(k), lyagushka_bystro(d, k), False))
    return testy


# testy_bega: 2 открытых + 5 закрытых
def testy_bega(T):
    testy = [test(" ".join(map(str, x)), o, True) for x, o in T["beg"]]
    nabor = [(1, 1, 1, 1), (5, 5, 1, 7), (1000, 1, 1000, 999999999), (7, 3, 12, 123456789), (2, 1000, 3, 1001)]
    for a, b, c, n in nabor:
        testy.append(test("%d %d %d %d" % (a, b, c, n), beg_bystro(a, b, c, n), False))
    return testy


# chisla: n случайных чисел от 1 до verh
def chisla(n, verh):
    return [random.randint(1, verh) for _ in range(n)]


# test_ostanovok: тест задачи 6 по спискам домов и остановок
def test_ostanovok(a, b, vidno):
    vvod = "%d\n%s\n%s" % (len(a), " ".join(map(str, a)), " ".join(map(str, b)))
    return test(vvod, ostanovki_bystro(a, b), vidno)


# testy_ostanovok: 2 открытых + 5 закрытых (ловушка «ближайшая свободная», большой)
def testy_ostanovok():
    testy = [test_ostanovok([3, 10, 1], [2, 12, 5], True), test_ostanovok([7, 7, 1, 4], [5, 5, 5, 5], True)]
    nabor = [([5], [5]), ([5, 7], [1, 6]), (chisla(10, 20), chisla(10, 20)),
             (chisla(1000, 10 ** 9), chisla(1000, 10 ** 9)), (chisla(50000, 10 ** 9), chisla(50000, 10 ** 9))]
    for a, b in nabor:
        testy.append(test_ostanovok(a, b, False))
    return testy


# vyodra: тесты задачи 7 с наименьшим числом переливаний (поиск по слоям из novye.py)
def vyodra():
    spisok = []
    for v, start, x in VYODRA:
        plan = perelivaniya(v, start, x).split()
        spisok.append({"v": v, "start": start, "x": x, "min": len(plan), "obrazec": " ".join(plan)})
    return spisok


# vse_testy: тесты всех задач по номеру
def vse_testy(T):
    return {1: testy_otveta(T["polki"]), 2: testy_otveta(T["monety"]), 3: testy_otveta(T["piramida"]),
            4: testy_lyagushki(T), 5: testy_bega(T), 6: testy_ostanovok(), 7: []}


# zadacha: запись задачи n
def zadacha(n, stroki_zadach, stroki_razborov, testy):
    return {"n": n, "nazvanie": NAZVANIYA[n - 1], "tip": TIPY[n - 1],
            "uslovie": uslovie(stroki_zadach, n), "razbor": razbor(stroki_razborov, n)}


SHAPKA = "// Собрано sobrat_prilozhenie.py (ii-komanda, черновик 2026-12-05-7-prog-vsosh-trenirovka); руками не править\n"


# js: данные → текст файла window.<imya> = …
def js(imya, dannye):
    return SHAPKA + "window." + imya + " = " + json.dumps(dannye, ensure_ascii=False) + ";\n"


# sobrat: тексты задач и тесты → tekst.js (данные урока)
def sobrat(papka):
    random.seed(20261205)
    zadachi_md = open("zadachi-bez-reshenij.md", encoding="utf-8").read().split("\n")
    razbory_md = open("razbory.md", encoding="utf-8").read().split("\n")
    testy = vse_testy(json.load(open("testy.json", encoding="utf-8")))
    spisok = [zadacha(n, zadachi_md, razbory_md, testy) for n in range(1, 8)]
    testy[7] = vyodra()
    dannye = js("ZADACHI", spisok) + js("TESTY", testy)
    open(papka + "/tekst.js", "w", encoding="utf-8").write(dannye)


if __name__ == "__main__":
    sobrat(sys.argv[1])
    print("tekst.js записан")
