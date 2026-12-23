#!/usr/bin/env python3
# stranica.py — дерево задач, шаг 3: derevo.json + план уроков → derevo.html (одна страница, без сети).
# Запуск из корня ii-komanda (teacher-workpad — рядом):
#   python3 -I komanda/derevo/stranica.py ../teacher-workpad/plan/plan-dannye.js
# Правятся derevo.pl и shablon.html; derevo.json и derevo.html собираются программой (Л28).
# Код выхода: 0 — страница записана, 2 — входа нет или он не разобран (derevo.html не тронут).
import json
import os
import re
import sys

sys.path.insert(0, 'komanda/derevo')
import sdelano  # noqa: E402

# === Данные ===
DEREVO = 'komanda/derevo/derevo.json'
SHABLON = 'komanda/derevo/shablon.html'
VYHOD = 'komanda/derevo/derevo.html'
METKA = '/*ДАННЫЕ*/null'
NA_DELE = 'na-dele/'
PLAN = 'https://github.com/Scatik146/teacher-workpad/blob/main/plan/{}.md'   # адрес целиком: sajt-sc.mjs меняет только целые
PREDMETY = [('iiib', 'ИИ и информационная безопасность'), ('inf', 'Информатика'), ('prog', 'Программирование'),
            ('rpz', 'Решение практических задач'), ('trud', 'Труд (технология)')]
SAJT = 'https://scatik146.github.io/teacher-workpad/'
PAPKA = 'https://github.com/Scatik146/teacher-workpad/tree/main/'
FLAGI = {'gotovo', 'pravka', 'chernovik', 'net', 'neizv'}


# === Слова ===
# plan: текст plan-dannye.js → список курсов
def plan(tekst):
    return json.loads(tekst[tekst.index('{"kursy"'):].rstrip().rstrip(';'))['kursy']


# predmet: имя файла курса → id предмета
def predmet(fajl):
    return re.split(r'[-/]', fajl.removeprefix(NA_DELE))[0]


# izvesten: в курсе есть хоть один урок с известной отметкой
def izvesten(uroki):
    return any(u['flag'] != 'neizv' for u in uroki)


# luchshe: какой список уроков взять — известный важнее неизвестного, «на деле» важнее плана
def luchshe(uroki, na_dele):
    return (izvesten(uroki), na_dele)


# klassy: курсы → {(предмет, класс): (мерка, откуда, уроки)} — на каждый класс один список
def klassy(kursy):
    vse = {}
    for k in kursy:
        for klass, uroki in k['klassy'].items():
            klyuch = (predmet(k['fajl']), int(klass))
            novyj = (luchshe(uroki, k['fajl'].startswith(NA_DELE)), k['fajl'], uroki)
            vse[klyuch] = max(vse.get(klyuch, novyj), novyj, key=lambda x: x[0])
    return vse


# adres: папка урока → страница на сайте; нет index.html — папка в репозитории; нет папки — пусто
def adres(papka, koren):
    na_diske = os.path.join(koren, papka)
    if not papka or not os.path.isdir(na_diske):
        return ''
    return (SAJT if os.path.isfile(os.path.join(na_diske, 'index.html')) else PAPKA) + papka


# urok: урок плана → короткая запись страницы
def urok(u, koren):
    return {'n': u['n'], 't': u['tema'], 'f': u['flag'], 'a': adres(u['papka'], koren)}


# vetka: предмет → классы → уроки
def vetka(vse, koren):
    return [{'id': i, 'nazvanie': n, 'klassy': [
        {'klass': k, 'otkuda': vse[(p, k)][1], 'adres': PLAN.format(vse[(p, k)][1]), 'uroki': [urok(u, koren) for u in vse[(p, k)][2]]}
        for p, k in sorted(vse) if p == i]} for i, n in PREDMETY]


# proverit: чужой предмет или чужая отметка — ошибка входа, молча не выбрасываем
def proverit(vse):
    znakomye = {i for i, _ in PREDMETY}
    chuzhie = [f'предмет {p}' for p, _ in vse if p not in znakomye]
    return chuzhie + [f"отметка {u['flag']}" for _, _, uu in vse.values() for u in uu if u['flag'] not in FLAGI]


# === Сборка ===
def chitat(put):
    with open(put, encoding='utf-8') as f:
        return f.read()


def glavnoe(argv):
    try:
        derevo, vse, shablon = json.loads(chitat(DEREVO)), klassy(plan(chitat(argv[1]))), chitat(SHABLON)
    except (OSError, ValueError, KeyError, IndexError) as e:
        print('не знаю: вход не прочитан —', repr(e))
        return 2
    derevo['shagi'] = sdelano.shagi()
    chuzhie = {s['u'] for s in derevo['shagi']} - {u['id'] for u in derevo['uzly']}
    bedy = [f'шаг: нет узла {u}' for u in chuzhie] + proverit(vse) + ([] if shablon.count(METKA) == 1 else ['в шаблоне нет метки данных'])
    if bedy:
        print('не знаю:', '; '.join(bedy))
        return 2
    derevo['uroki'] = vetka(vse, os.path.dirname(os.path.dirname(argv[1])))
    tekst = json.dumps(derevo, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    with open(VYHOD, 'w', encoding='utf-8') as f:
        f.write(shablon.replace(METKA, tekst))
    print(f"узлов {len(derevo['uzly'])}, шагов {len(derevo['shagi'])}, классов {len(vse)}, уроков {sum(len(x[2]) for x in vse.values())} → {VYHOD}")
    return 0


if __name__ == '__main__':
    sys.exit(glavnoe(sys.argv))
