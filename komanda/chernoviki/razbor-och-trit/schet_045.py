# schet_045: счёт журнала 045 по знакам итога. Запуск из корня ii-komanda: python3 -I komanda/chernoviki/razbor-och-trit/schet_045.py
import re
from collections import defaultdict, Counter
from pathlib import Path
ISP = Path('komanda/zadaniya/045/ispytanie.md')
KAND = Path('komanda/zadaniya/045/kandidaty.md')
METKA = r'Л\d+|К\d+|ОЧ-[А-ЯA-Z]?\d+'
ZNAK = r'(?:^|[\s;/*(,])([+−=?!])(?=[\s*;/),]|$)'

# yachejki: строка таблицы журнала -> (когда, правило, итог); у строк в 4 ячейки итог слит с «что было»
def yachejki(s):
    k = [x.strip() for x in s.strip().strip('|').split('|')]
    return k[0], k[2], k[-1], len(k)

# dubli: кандидат -> строки листка, если в kandidaty.md помечен «дубль»
def dubli():
    karta = {}
    for s in KAND.read_text(encoding='utf-8').splitlines():
        k = [x.strip() for x in s.strip().strip('|').split('|')]
        if len(k) > 10 and re.fullmatch(r'ОЧ-\d+', k[0]) and k[10].startswith('дубль'):
            karta[k[0]] = re.findall(r'Л\d+', k[10])
    return karta

def glavnoe():
    stroki = [s for s in ISP.read_text(encoding='utf-8').splitlines() if re.match(r'\|\s*\d{2}\.\d{2}', s)]
    karta, schet, pervyj, kolonki, bez_znaka, voprosy = dubli(), defaultdict(Counter), Counter(), Counter(), [], []
    for s in stroki:
        kogda, pravilo, itog, n = yachejki(s)
        kolonki[n] += 1
        znaki = set(re.findall(ZNAK, itog.replace('**', ' ')))
        if not znaki: bez_znaka.append(kogda)
        m = {x for m0 in re.findall(METKA, pravilo) for x in karta.get(m0, [m0])} or {'(без метки)'}
        for z in znaki:
            pervyj[z] += 1
            for x in m: schet[x][z] += 1
        if '?' in znaki: voprosy.append((kogda, sorted(set(re.findall(METKA, itog))), sorted(m)))
    print('строк:', len(stroki), '| ячеек в строке:', dict(kolonki), '| без знака итога:', bez_znaka)
    print('строк со знаком:', dict(pervyj))
    for z in '!?+−=':
        top = sorted(((c[z], k) for k, c in schet.items() if c[z]), reverse=True)
        print(f'\n{z}:', ', '.join(f'{k} {n}' for n, k in top))
    bylo = {int(k[1:]) for k in schet if re.fullmatch(r'Л\d+', k)}
    print('\nЛ ни разу в журнале:', [f'Л{n}' for n in range(1, 47) if n not in bylo])
    print('Л только с «+» (ни одного !, ?):', sorted((k for k, c in schet.items() if k.startswith('Л') and not c['!'] and not c['?']), key=lambda k: int(k[1:])))
    print('\n«?» — кандидаты, названные в итоге:', voprosy)
    print('\nдни:', dict(Counter(s.split('|')[1].strip()[:5] for s in stroki)))

glavnoe()
