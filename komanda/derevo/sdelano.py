#!/usr/bin/env python3
# sdelano.py — что уже сделано: заголовки блоков SOSTOYANIE.md и его архива → шаги [дата, узел, текст] для дерева.
# Подключает stranica.py; проверка глазами — из корня ii-komanda: python3 -I komanda/derevo/sdelano.py
# Шаг — записанная рабочая сессия, а не всегда законченная задача. Правило узла — первая подошедшая строка UZLY.
import re

# === Данные ===
FAJLY = ['komanda/SOSTOYANIE.md', 'komanda/arhiv/SOSTOYANIE-arhiv.md']
GOD = 2026
NE_SHAGI = re.compile(r'^(ОБНОВЛЕНО|Задачи на|14\.11|Из `|Сейчас|Следующие|Резервная|Открытые|Главное)')
OSTATOK = 'ii_komanda'   # правило не нашлось — в корень команды, не терять
UZLY = [(re.compile(o, re.I), u) for o, u in [
    (r'мир книги|мира книги|\(из `claude/sostoyanie-mir|sostoyanie-mir', 'mir_knigi'),
    (r'календарь \(komi', 'komi_perm_game_calendar'),
    (r'указатель тем|база решений и поиск', 'baza_znanij'), (r'^замок ', 'zamki'),
    (r'дерево задач', 'derevo_zadach'), (r'удивлени', 'blok_udivleniya'), (r'осьминог', 'osminogi'),
    (r'доска', 'doska'), (r'колыбел|ксандр', 'kolybel'), (r'SCATIKSERVER', 'xeon'), (r'стартовая страница|кнопки стендов', 'startovaya'),
    (r'форки skulpt', 'skulpt'), (r'сессия.*(грех|заповеди родов)', 'mir_knigi'), (r'сервер|SCATIKWORK|server-testy|тесты всех', 'scatikwork'),
    (r'drakon-graf', 'drakon_graf'), (r'каркас|шаблон уроков', 'karkasy'), (r'шапка из плана', 'shapka_uroka'),
    (r'ревизор', 'revizor'), (r'ядро трит', 'yadro_trit'), (r'«?логика|форма ОЧ.*книг', 'kniga_logika'),
    (r'\bОЧ\b(?!\))|задание 047|правил', 'pravila_och'), (r'словарь|словар|кандидат|lib/slova|артефакт', 'slovar_forto_prologa'),
    (r'^Форто-Пролог', 'forto_prolog'),
    (r'ИИИ?иИ?Б|ИИИБ|кл\. №|ИИ-помощники', 'kurs_ii_ib'),
    (r'урок|кл\.|ВсОШ|teacher-workpad|листы учителя', 'teacher_workpad')]]
VREMYA = r'(?:\s*≈?\s*\d\d:\d\d(?:\s*[–-]\s*\d\d:\d\d)?)'
DATA = re.compile(r'[\s,—–-]*(?:сессия\s+|после\s+)?\b\d\d\.\d\d(?:\.\d{4})?,?(?:' + VREMYA + r'(?:\s*→[^,]*)?|(?=\s*$)|(?=\s+(?:по|вечер|после)))(?:\s*(?:после \d\d:\d\d )?(?:по (?:часам|метк\w+)(?: контейнера)?(?: сообщени[яй])?|вечер))?')


# === Слова ===
# den: первая дата заголовка → ГГГГ-ММ-ДД; нет даты — пусто
def den(z):
    m = re.search(r'(?<![\d.])([0-3]\d)\.(09|10|11|12)(?!\d)', z)
    return f'{GOD}-{m[2]}-{m[1]}' if m else ''


# uzel: заголовок → узел дерева (без хвоста в скобках про сессию)
def uzel(z):
    return next((u for o, u in UZLY if o.search(z)), OSTATOK)


# bez_hvosta: убрать «(Claude …)», «(перенесено …)» — они не о деле
def bez_hvosta(z):
    return re.sub(r'\s*\((?:Claude|конец|перенес|координатор|из `|часы|по часам|мир книги)[^)]*\)?', '', z)


# imya: короткий текст шага
def imya(z):
    t = DATA.sub('', bez_hvosta(z))
    t = re.sub(r'\s*(?:после \d\d:\d\d\s*)?по (?:метк\w+|часам)(?: сообщени[яй])?(?: \d\d:\d\d)?\s*$', '', t)
    t = re.sub(r'[*`]', '', t).replace('::', ':')
    return re.sub(r'\s+', ' ', t).strip(' —,-:') or z


# shag: заголовок → запись страницы
def shag(z):
    return {'d': den(z), 'u': uzel(bez_hvosta(z) + (' мир книги' if 'мир книги' in z.lower() or 'mir-knigi' in z else '')), 't': imya(z)}


# shagi: все файлы → шаги без повторов, новые сверху
def shagi():
    zagolovki = []
    for p in FAJLY:
        with open(p, encoding='utf-8') as f:
            zagolovki += [s[3:].strip() for s in f if s.startswith('## ')]
    vse = {(s['d'], s['t']): s for s in map(shag, (z for z in zagolovki if not NE_SHAGI.match(z))) if s['d']}
    return sorted(vse.values(), key=lambda s: s['d'], reverse=True)


if __name__ == '__main__':
    for s in shagi():
        print(s['d'], s['u'].ljust(22), s['t'])
