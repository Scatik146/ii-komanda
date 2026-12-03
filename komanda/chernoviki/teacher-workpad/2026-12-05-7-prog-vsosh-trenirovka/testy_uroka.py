# Решения и тесты урока «Тренировка ВсОШ, 7 кл.» для tools/sobrat-prog-urok.py (teacher-workpad, шаблон lib/prog-urok).
# Вход генератора — слово testy(): {номер задачи: [тест, …]}. Ответы считают эталоны reshenia.py / novye.py.
# Образец теста: {"vvod": "10 6 4 2 1", "otvet": "4", "vidno": True}; задача 7 (тип plan):
#  {"v": [6, 9, 15], "start": [0, 0, 15], "x": 3, "min": 2, "obrazec": "32 21"}
# Перенесено из sobrat_prilozhenie.py без изменений (задание 048): те же тесты, то же зерно случайных чисел.
import json, os, random
from reshenia import lyagushka_bystro, beg_bystro
from novye import ostanovki_bystro, perelivaniya

ZERNO = 20261205
VYODRA = [([6, 9, 15], [0, 0, 15], 3), ([3, 5, 8], [0, 0, 8], 4), ([4, 9, 13], [0, 0, 13], 6),
          ([5, 7, 12], [5, 7, 0], 1), ([3, 7, 10], [0, 0, 10], 5)]
PAPKA = os.path.dirname(os.path.abspath(__file__))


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


# vse_testy: тесты задач 1–6 по номеру
def vse_testy(T):
    return {1: testy_otveta(T["polki"]), 2: testy_otveta(T["monety"]), 3: testy_otveta(T["piramida"]),
            4: testy_lyagushki(T), 5: testy_bega(T), 6: testy_ostanovok(), 7: []}


# testy: тесты всех задач урока — вход генератора
def testy():
    random.seed(ZERNO)
    T = json.load(open(os.path.join(PAPKA, "testy.json"), encoding="utf-8"))
    vse = vse_testy(T)
    vse[7] = vyodra()
    return vse
