"""och_den.py — анализ дня по журналу ОЧ 045: строки по знакам и сколько знаков текста ушло на запись (учитель 13.12 00:42:
«придется делать анализ каждый день, чтобы понять, влияет ли на расход новая схема»).

Запуск из корня ii-komanda: python3 -I tools/och_den.py [ДД.ММ ...]   (без дат — все дни)
Знаков записи — прямой счёт длины строк журнала; сколько это токенов и какая доля лимита — не знаю (0): лимит смотрит учитель.
Знак итога — первый в пятой ячейке, как у och_doli.py; «кто нашёл» — пометка «нашёл: …».
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

ZHURNAL = Path('komanda/zadaniya/045/ispytanie.md')


# den_stroki: (день ДД.ММ, знак, длина строки, кто нашёл) по каждой строке журнала
def den_stroki(tekst):
    for s in tekst.splitlines():
        if not re.match(r'\|\s*\d{2}\.\d{2}', s):
            continue
        k = [y.strip() for y in re.split(r'(?<!\\)\|', s.strip().strip('|'))]
        if len(k) not in (5, 6):
            continue
        znak = re.search(r'[+−=?!]', k[4])
        kto = re.search(r'нашл?[ёе]?л?а?:\s*(сама|учитель|эксперт)', k[4])
        yield k[0][:5], znak.group(0) if znak else '0', len(s), kto.group(1) if kto else '—'


# glavnoe: таблица по дням
def glavnoe(dni):
    schet = defaultdict(lambda: defaultdict(int))
    for den, znak, dlina, kto in den_stroki(ZHURNAL.read_text(encoding='utf-8')):
        if dni and den not in dni:
            continue
        s = schet[den]
        s[znak] += 1
        s['знаков'] += dlina
        s['знаков +'] += dlina if znak == '+' else 0
        if znak == '!':
            s['! ' + kto] += 1
    print('| день | + | ! | ? | знаков всего | знаков на «+» | «!» нашла сама / учитель / эксперт / не сказано |')
    print('|---|---|---|---|---|---|---|')
    for den in sorted(schet, key=lambda d: (d[3:], d[:2])):
        s = schet[den]
        print(f"| {den} | {s['+']} | {s['!']} | {s['?']} | {s['знаков']} | {s['знаков +']} | "
              f"{s['! сама']} / {s['! учитель']} / {s['! эксперт']} / {s['! —']} |")


if __name__ == '__main__':
    glavnoe(set(sys.argv[1:]))
