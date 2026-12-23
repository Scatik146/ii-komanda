"""och_doli.py — доли применения правил очень осторожного человека по журналу испытания.

Вход:  komanda/zadaniya/045/ispytanie.md — таблица: когда | момент | правило | что было | итог | цена ошибки
       итог начинается со знака: + помогло, − применила — не помогло, ! нужно было, но не применила,
       = ничего не изменило, ? не хватило правила; знака нет — 0 (не размечено).
       цена ошибки (шестая ячейка, учитель 18.12 20:59): дорого, дёшево, не знаю; строки до 18.12 — без неё.
Выход: таблица «правило → применений, +, −, =, ?, доля помогло» и правила листка, которые не применялись.
Запуск из корня ii-komanda: python3 -I tools/och_doli.py [--md файл]
Код выхода 1 — в журнале есть строки не в пять-шесть ячеек или с другой ценой: счёт неполный.
Доли — счёт программы, а не вывод: при малом числе случаев это 0 (Л40).
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

ZHURNAL = Path('komanda/zadaniya/045/ispytanie.md')
KANDIDATY = Path('komanda/zadaniya/045/kandidaty.md')
LISTOK_STROK = 46
CENY = ('дорого', 'дёшево', 'не знаю')


# stroki_tablicy: строки журнала с датой в первой ячейке; «\|» внутри текста — не граница ячейки.
# Строка не в пять-шесть ячеек или с ценой не из CENY не считается: её номер печатается, счёт идёт дальше; число таких — в PROPUSHCHENO (замок, Л18)
PROPUSHCHENO = []


def stroki_tablicy(tekst):
    stroki = []
    for n, s in enumerate(tekst.splitlines(), 1):
        if not re.match(r'\|\s*\d{2}\.\d{2}', s):
            continue
        k = [y.strip() for y in re.split(r'(?<!\\)\|', s.strip().strip('|'))]
        if len(k) == 5 or (len(k) == 6 and k[5] in CENY):
            stroki.append(k)
        else:
            print(f'строка {n}: ячеек {len(k)}, нужно 5 или 6 с ценой «дорого», «дёшево», «не знаю» — не посчитана', file=sys.stderr)
            PROPUSHCHENO.append(n)
    return stroki


# metki: метки правил в ячейке «правило»: Л12, К36 → ОЧ-36, ОЧ-01, ОЧ-Б2
def metki(yachejka):
    najdeno = re.findall(r'Л\d+|К\d+|ОЧ-[А-ЯA-Z]?\d+', yachejka)
    return [('ОЧ-' + m[1:]) if m.startswith('К') else m for m in najdeno]


# znak_itoga: первый знак итога (+, −, =, ?, !); знака нет — «0» (не размечено), а не «?» (не хватило правила)
def znak_itoga(yachejka):
    najdeno = re.search(r'[+−=?!]', yachejka)
    return najdeno.group(0) if najdeno else '0'


# kto_nashel: кто нашёл пропуск — пометка в ячейке итога «! нашёл: сама | учитель | эксперт» (учитель 13.12 00:28); нет пометки — «не сказано»
def kto_nashel(yachejka):
    najdeno = re.search(r'нашл?[ёе]?л?а?:\s*(сама|учитель|эксперт)', yachejka)
    return najdeno.group(1) if najdeno else 'не сказано'


# podtverdil: слово учителя о строке — «подтвердил: 1 | −1»; нет пометки — 0 (не смотрел), а не «да» (учитель 30.11, 24.12)
def podtverdil(yachejka):
    najdeno = re.search(r'подтвердил:\s*([−-]?1)', yachejka)
    return najdeno.group(1).replace('-', '−') if najdeno else '0'


# cena: цена ошибки из шестой ячейки; ячейки нет — «не указана»
def cena(stroka):
    return stroka[5] if len(stroka) == 6 else 'не указана'


# dubli: кандидат-дубль → строки листка (столбец «Решение» файла кандидатов: «дубль Л16, Л28»)
def dubli(tekst):
    karta = {}
    for s in tekst.splitlines():
        k = [y.strip() for y in s.strip().strip('|').split('|')]
        if len(k) > 10 and re.fullmatch(r'ОЧ-\d+', k[0]) and k[10].startswith('дубль'):
            karta[k[0]] = re.findall(r'Л\d+', k[10])
    return karta


# poschitat: метка → счётчики по знакам; случай кандидата-дубля считается за его строки листка
def poschitat(stroki, karta=None):
    schet = defaultdict(lambda: defaultdict(int))
    karta = karta or {}
    for s in stroki:
        znak = znak_itoga(s[4])
        for m in {x for m0 in metki(s[2]) for x in karta.get(m0, [m0])}:
            schet[m][znak] += 1
    return schet


# dolya: доля «помогло» дробью «a из n»
def dolya(s):
    vsego = sum(s.values())
    return f"{s['+']} из {vsego}"


# tablica: Markdown-таблица счёта, по убыванию числа применений
def tablica(schet):
    stroki = ['| правило | случаев | + | − | ! пропуск | = | ? | 0 не размечено | помогло |', '|---|---|---|---|---|---|---|---|---|']
    for m, s in sorted(schet.items(), key=lambda x: (-sum(x[1].values()), x[0])):
        stroki.append(f"| {m} | {sum(s.values())} | {s['+']} | {s['−']} | {s['!']} | {s['=']} | {s['?']} | {s['0']} | {dolya(s)} |")
    return '\n'.join(stroki)


# ne_primenyalis: строки листка, ни разу не попавшие в журнал
def ne_primenyalis(schet):
    bylo = {int(m[1:]) for m in schet if m.startswith('Л')}
    return [n for n in range(1, LISTOK_STROK + 1) if n not in bylo]


# glavnoe: посчитать и показать
def glavnoe():
    stroki = stroki_tablicy(ZHURNAL.read_text(encoding='utf-8'))
    schet = poschitat(stroki, dubli(KANDIDATY.read_text(encoding='utf-8')))
    tekst = (f"Случаев в журнале: {len(stroki)}.\n\n" + tablica(schet) +
             "\n\nСтроки листка, которые ещё не применялись: " + ', '.join(f'Л{n}' for n in ne_primenyalis(schet)) +
             '.\n\nМетки ОЧ-01, ОЧ-Б2 и подобные — номера старого свода; их место в листке сверить (одно знание — одно место).\n')
    kto = defaultdict(int)
    for s in stroki:
        if znak_itoga(s[4]) == '!':
            kto[kto_nashel(s[4])] += 1
    tekst += ('\nПропуски «!» — кто нашёл (пометка «нашёл: …» в итоге, с 13.12): ' +
              ', '.join(f'{k} {kto[k]}' for k in ('сама', 'учитель', 'эксперт', 'не сказано')) + '.\n')
    ceny = [cena(s) for s in stroki if znak_itoga(s[4]) == '!']
    tekst += 'Цена пропусков «!»: ' + ', '.join(f'{c} {ceny.count(c)}' for c in (*CENY, 'не указана')) + '.\n'
    para = [podtverdil(s[4]) for s in stroki if znak_itoga(s[4]) == '+']
    tekst += 'Пара «сработало × подтвердил учитель»: ' + ', '.join(f'{z}: {para.count(z)}' for z in ('1', '0', '−1')) + '.\n'
    print(tekst)
    if '--md' in sys.argv:
        Path(sys.argv[sys.argv.index('--md') + 1]).write_text(tekst, encoding='utf-8')
    if PROPUSHCHENO:  # замок: неполный счёт не выдаётся за полный (13.12 — 39 строк пропускались молча)
        print(f'НЕ ПОСЧИТАНО строк журнала: {len(PROPUSHCHENO)} — счёт выше неполный, это 0. Поправить строки: пять ячеек или шесть с ценой.', file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    glavnoe()
