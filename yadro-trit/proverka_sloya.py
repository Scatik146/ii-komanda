"""proverka_sloya.py — проверка слоя ОЧ sloj_och.py одной командой (Марьям, 28.12.2026).

Постановка — forto-prolog/sloj-och.md, «Готово, когда».
А: в_работу против таблицы forto-prolog/para/README.md (9 пар: ответ или стоп) и против чужих значений.
Э: примеры и контрпримеры эталона слоя sloj-och.pl; Пролога нет — «не знаю».
Б: таблицы слов против Пролога: книга (chast2-E.pl) и эталон слоя; Пролога нет — «не знаю».
В: слой по очереди испорчен — А или Б обязаны сказать «нет»; без Пролога — «не знаю».
Итог — меньшее из четырёх встроенным min, а не словом слоя: проверяемое не судит само себя.
Код выхода: 0 — да, 1 — нет, 2 — не знаю.
Запуск из корня ii-komanda: python3 -I yadro-trit/proverka_sloya.py [путь к клону drakon-graf]
"""
import ast
import json
import shutil
import subprocess
import sys
import tempfile
import types
from pathlib import Path

ZDES = Path(__file__).resolve().parent
sys.path.insert(0, str(ZDES))
import trit  # noqa: E402

# Данные.
SLOJ = ZDES / 'sloj_och.py'
ETALON = ZDES.parent / 'logika' / 'kniga' / 'prolog'
TABLICA_PARY = ZDES.parent / 'forto-prolog' / 'para' / 'README.md'
FAJLY = ['bazis.pl', 'chast2-A.pl', 'chast2-B.pl', 'chast2-V.pl', 'chast2-G.pl', 'chast2-D.pl', 'chast2-E.pl']
SVOI = ['sloj-och.pl', 'sloj-och-tablicy.pl']   # эталон слоя и обход букв
SHAG = ('счёт_примеров', 'слой_оч')
T = (-1, 0, 1)
KOD_VYHODA = {1: 0, -1: 1, 0: 2}
IMENA = {1: 'да', 0: 'не знаю', -1: 'нет'}
STOP = 'стоп'
# слово таблицы пары → что должно выйти
PRAVILO = {'запускается': 1, 'не запускается': -1, 'запрещено': STOP}
ZNACHENIYA = {'1': [1], '0': [0], '−1': [-1], '±1': [1, -1]}
# не триты: 2 — прежняя константа «отсутствует»; True и 1.0 Python считает равными 1, False — нулём, а не «нет»; остальное — мусор
CHUZHIE = [(2, 0), (1, 2), ('отсутствует', 0), (None, 0), (1, None), (0.5, 0),
           (True, 0), (1, False), (True, False), (1.0, 0), (1, 0.0), (0, 0.0),
           (3, 0), (-2, 0), (1, 3), (1, -2)]
# слово слоя → (обход Пролога, слово книги, входы в том же порядке)
SVERKA = {
    'основание': ('вектор2', 'основание', [(x, y) for x in T for y in T]),
    'есть_ли': ('вектор2', 'есть_ли', [(x, y) for x in T for y in T]),
    'для_всех': ('вектор2', 'для_всех', [(x, y) for x in T for y in T]),
    'следует': ('вектор3', 'следует_е7', [(x, y, z) for x in T for y in T for z in T]),
    # признак — это ворота(признак); записи книги −1, 0, 1, «отсутствует» → признаки 1, 1, 1, −1
    'срабатывает': ('вектор1', 'ворота', [(x,) for x in T]),
    'срабатывает по записям': ('вектор_записи', 'срабатывает', [(1,), (1,), (1,), (-1,)]),
    'в_работу': ('вектор_пары', 'в_работу', [(x, y) for x in T for y in T]),
}
# что портим: (имя, было, стало) — в тексте слоя
POLOMKI = [
    ('основание: вместо него согласие', 'from trit import есть_ли, основание',
     'from trit import есть_ли, согласие as основание'),
    ('есть_ли: вместо него основание', 'from trit import есть_ли, основание',
     'from trit import основание, основание as есть_ли'),
    ('для_всех: без «не»', 'trit.не(есть_ли(контрпример, полный))', 'есть_ли(контрпример, полный)'),
    ('для_всех: список всегда полный', 'trit.не(есть_ли(контрпример, полный))', 'trit.не(есть_ли(контрпример, 1))'),
    ('следует: стрелка вместо «и»', 'trit.и(vx, trit.и(trit.не(контрпример), vy))',
     'trit.сл(vx, trit.и(trit.не(контрпример), vy))'),
    ('следует: забыт контрпример', 'trit.и(trit.не(контрпример), vy)', 'vy'),
    ('следует: забыт vy', 'trit.и(trit.не(контрпример), vy)', 'trit.не(контрпример)'),
    ('срабатывает: возможно вместо ворот', 'return trit.ворота(признак)', 'return trit.возможно(признак)'),
    ('срабатывает: признак как есть', 'return trit.ворота(признак)', 'return признак'),
    ('в_работу: ворота вместо возможно', 'trit.возможно(ответ))', 'trit.ворота(ответ))'),
    ('в_работу: забыт признак', 'trit.и(срабатывает(признак), trit.возможно(ответ))', 'trit.возможно(ответ)'),
    ('в_работу: забыт ответ', 'trit.и(срабатывает(признак), trit.возможно(ответ))', 'срабатывает(признак)'),
    ('в_работу: пару не проверяет', '    проверить_пару(признак, ответ)\n    return', '    return'),
    ('пара_верна: верна всякая', 'trit.или(trit.ворота(признак), trit.не_знаю(ответ))', 'trit.ДА'),
    ('пара_верна: ответ обязан быть 0', 'trit.или(trit.ворота(признак), trit.не_знаю(ответ))', 'trit.не_знаю(ответ)'),
    ('пара_верна: не смотрит на триты', 'чистый_трит(признак) and чистый_трит(ответ)', 'True'),
    ('пара_верна: «не знаю» вместо «нет»', 'верна = trit.НЕТ', 'верна = trit.НЕ_ЗНАЮ'),
    ('чистый_трит: True и 1.0 сходят за трит', 'type(x) is int and trit.это_трит(x)', 'trit.это_трит(x)'),
    ('чистый_трит: любое целое', 'type(x) is int and trit.это_трит(x)', 'type(x) is int'),
    ('чистый_трит: любое целое, кроме 2', 'type(x) is int and trit.это_трит(x)', 'type(x) is int and x != 2'),
]


# === 1. Слой и его ответы ===
# podnyat: текст слоя → модуль
def podnyat(tekst):
    modul = types.ModuleType('sloj_och')
    modul.__file__ = str(SLOJ)
    exec(compile(tekst, str(SLOJ), 'exec'), modul.__dict__)
    return modul


# otvet: ответ слова; ошибка данных — «стоп», прочее падение — его имя
def otvet(sloj, slovo, vhod):
    try:
        itog = getattr(sloj, slovo)(*vhod)
    except sloj.ОшибкаДанных:
        itog = STOP
    except Exception as beda:  # noqa: BLE001 — падение тоже ответ, и неверный
        itog = 'упало: ' + type(beda).__name__
    return itog


# rashozhdeniya: где ответ слова не тот, что ждали
def rashozhdeniya(sloj, slovo, zhdem):
    poluchili = [(vhod, nado, otvet(sloj, slovo, vhod)) for vhod, nado in zhdem]
    return [f'{slovo}{vhod}: ждали {nado}, вышло {vyshlo}' for vhod, nado, vyshlo in poluchili if vyshlo != nado]


# === 2. Часть А: таблица пары ===
# stroka_pary: строка таблицы → [((признак, ответ), что ждём)]; не строка пары — пусто
def stroka_pary(stroka):
    polya = [p.strip() for p in stroka.strip().strip('|').split('|')]
    pary = []
    if len(polya) == 4 and polya[0] in ZNACHENIYA and polya[1] in ZNACHENIYA:
        pravilo = polya[3].split(',')[0].split(' (')[0]
        pary = [((p, o), PRAVILO[pravilo]) for p in ZNACHENIYA[polya[0]] for o in ZNACHENIYA[polya[1]]]
    return pary


# tablica_pary: все пары файла; не девять разных — отказ, а не проверка по обрывку
def tablica_pary():
    pary = [p for s in TABLICA_PARY.read_text(encoding='utf-8').splitlines() for p in stroka_pary(s)]
    if len(pary) != 9 or len({p for p, _ in pary}) != 9:
        raise SystemExit(f'таблица пары не разобрана: пар {len(pary)}, ждали 9 разных')
    return pary


# chast_a: расхождения с таблицей и чужими значениями: в_работу и пара_верна (1 — пара бывает, -1 — нет)
def chast_a(sloj, pary):
    zhdem = pary + [(v, STOP) for v in CHUZHIE]
    verna = [(v, -1 if nado == STOP else 1) for v, nado in zhdem]
    return rashozhdeniya(sloj, 'в_работу', zhdem) + rashozhdeniya(sloj, 'пара_верна', verna)


# === 3. Часть Б: Пролог книги ===
# celi: пары (обход, слово книги) для Пролога
def celi():
    return [(obhod, slovo) for obhod, slovo, _ in SVERKA.values()] + [SHAG]


# sobrat_papku: эталон и обход — рядом, во временной папке; книгу не трогаем
def sobrat_papku(papka):
    for f in FAJLY:
        shutil.copy(ETALON / f, papka)
    for f in SVOI:
        shutil.copy(ZDES / f, papka)
    return papka


# swipl: ответы команды swipl строками «слово таблица»
def swipl(papka):
    spisok = '[' + ', '.join("%s-'%s'" % c for c in celi()) + ']'
    cel = 'forall(member(V-S, %s), (call(V, S, T), format("~w ~w~n", [S, T])))' % spisok
    r = subprocess.run(['swipl', '-q', '-g', cel, '-t', 'halt'] + [str(Path(papka) / f) for f in FAJLY + SVOI],
                       capture_output=True, text=True)
    return {s: ast.literal_eval(t.replace(STOP, repr(STOP))) for s, t in (x.split(' ', 1) for x in r.stdout.splitlines())}


# razobrat: ответ стенда → таблицы; не JSON — показать начало и вернуть пусто, то есть «не знаю»
def razobrat(tekst):
    tablicy = {}
    try:
        tablicy = json.loads(tekst or '{}')
    except json.JSONDecodeError:
        print('Пролог ответил не таблицами:', tekst.strip()[:300])
    return tablicy


# wasm: ответы swipl-wasm из drakon-graf той же программой, что у ядра
def wasm(papka, drakon):
    lib = Path(drakon) / 'site' / 'experiments' / 'prolog' / 'lib'
    r = subprocess.run(['node', str(ZDES / 'prolog-vektory.cjs'), str(lib), str(papka),
                        json.dumps(FAJLY + SVOI), json.dumps(celi(), ensure_ascii=False)],
                       capture_output=True, text=True)
    return razobrat(r.stdout)


# tablicy_prologa: таблицы книги; Пролога нет — пусто
def tablicy_prologa(drakon):
    tablicy = {}
    with tempfile.TemporaryDirectory() as papka:
        sobrat_papku(papka)
        if shutil.which('swipl'):
            tablicy = swipl(papka)
        elif drakon:
            tablicy = wasm(papka, drakon)
    return tablicy


# sverit_slovo: расхождения одного слова с книгой; таблица не той длины — расхождение
def sverit_slovo(sloj, imya, tablicy):
    _, slovo_knigi, vhody = SVERKA[imya]
    tablica = tablicy.get(slovo_knigi, [])
    plohie = [f'{imya}: в таблице книги {len(tablica)}, ждали {len(vhody)}']
    if len(tablica) == len(vhody):
        plohie = rashozhdeniya(sloj, imya.split()[0], list(zip(vhody, tablica)))
    return plohie


# chast_b: расхождения всех слов с книгой
def chast_b(sloj, tablicy):
    return [r for imya in SVERKA for r in sverit_slovo(sloj, imya, tablicy)]


# chast_e: примеры эталона слоя; ни одного или есть плохие — расхождение
def chast_e(tablicy):
    vsego, plohih = tablicy.get(SHAG[1], [0, 0])
    plohie = []
    if vsego == 0 or plohih:
        plohie = [f'примеров {vsego}, плохих {plohih}']
    return plohie


# === 4. Часть В: поломки ===
# isportit: текст слоя с одной поломкой; места нет или их больше одного — отказ
def isportit(tekst, polomka):
    imya, bylo, stalo = polomka
    if tekst.count(bylo) != 1:
        raise SystemExit(f'поломка «{imya}»: мест в тексте {tekst.count(bylo)}, ждали 1')
    return tekst.replace(bylo, stalo)


# ne_pojmany: имена поломок, на которых проверка промолчала
def ne_pojmany(tekst, pary, tablicy):
    propuski = []
    for polomka in POLOMKI:
        sloj = podnyat(isportit(tekst, polomka))
        if not chast_a(sloj, pary) + chast_b(sloj, tablicy):
            propuski.append(polomka[0])
    return propuski


# === 5. Итог ===
# trit_chasti: напечатать часть и вернуть её трит; не считали — «не знаю»
def trit_chasti(imya, schitali, plohie):
    itog = 0
    if schitali:
        itog = -1 if plohie else 1
    print(imya + ':', IMENA[itog])
    for p in plohie:
        print('  ', p)
    return itog


# glavnaya: итог проверки слоя
def glavnaya():
    tekst = SLOJ.read_text(encoding='utf-8')
    sloj, pary = podnyat(tekst), tablica_pary()
    tablicy = tablicy_prologa(sys.argv[1] if len(sys.argv) > 1 else None)
    est = bool(tablicy)
    a = trit_chasti(f'А, пара: 9 пар и {len(CHUZHIE)} чужих', True, chast_a(sloj, pary))
    e = trit_chasti('Э, примеры эталона слоя', est, chast_e(tablicy) if est else [])
    b = trit_chasti(f'Б, против Пролога: сверок {len(SVERKA)}, клеток {sum(len(v[2]) for v in SVERKA.values())}',
                    est, chast_b(sloj, tablicy) if est else [])
    v = trit_chasti(f'В, поломок {len(POLOMKI)}, все пойманы', est, ne_pojmany(tekst, pary, tablicy) if est else [])
    itog = min(a, e, b, v)
    print('Итог слоя:', IMENA[itog])
    return KOD_VYHODA[itog]


if __name__ == '__main__':
    sys.exit(glavnaya())
