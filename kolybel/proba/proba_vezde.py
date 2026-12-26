#!/usr/bin/env python3
"""Проба указателя тем. Из корня ii-komanda, клоны рядом: python3 -I kolybel/proba/proba_vezde.py [вопросы.json]
Тема: названа ли полка (первой или среди названных). Место: каким по счёту стоит нужная запись; файл - первая любая запись нужного файла. Показываем восемь. Старые 13 и 6 - proba.py: там только ii-komanda."""
import json, re, sys
from functools import lru_cache
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import baza as B, iskat as I, kuda as K

BEDY = set()
chitat = lru_cache(None)(K.fajly)
b = B.prochitat(B.BAZA.read_text('utf-8'))
k = K.prochitat(K.KUDA.read_text('utf-8'), K.DEREVO.read_text('utf-8'), b)

def stroka(v):
    r = K.polki_voprosa(k, v['vopros'], I.osnovy, I.pohozhi)
    uvereno = bool(r) and r[0][1] >= K.UVERENNO
    if v['polka'] == 'везде': return not uvereno, 0, 0, r
    polki = [p for p, _, _ in r if p not in ('решения', 'закрыто')]
    if not uvereno: polki += [p for p in k['polki'] if p not in polki + ['решения', 'закрыто']]
    m, bedy = K.iskat_na_polkah(k, polki, v['vopros'], I.vystroit, I.razrezat, I.MIMO, chitat)
    BEDY.update(bedy)
    mesto = next((i for i, (_, z) in enumerate(m, 1) if any(z[0] == R and z[2].startswith(f) and re.search(t, z[4] + z[5]) for R, f, t in v['mesta'])), 0)
    fajl = next((i for i, (_, z) in enumerate(m, 1) if any(z[0] == R and z[2].startswith(f) for R, f, _ in v['mesta'])), 0)
    return uvereno and v['polka'] in polki, mesto, fajl, r

if __name__ == '__main__':
    V = json.loads(Path(sys.argv[1] if len(sys.argv) > 1 else 'kolybel/proba/voprosy-vezde.json').read_text('utf-8'))
    t = [(v, *stroka(v)) for v in V]
    print('| № | вопрос | нужна полка | названы | тема | место | нужный файл |\n|---|---|---|---|---|---|---|')
    for v, da, m, f, r in t: print(f"| {v['n']} | {v['vopros']} | {v['polka']} | {', '.join(f'{p} {x:.1f}' for p, x, _ in r) or 'не узнала'} | {'да' if da else 'НЕТ'} | {m or '-'} | {f or '-'} |")
    for x in sorted(BEDY): print('НЕ ИСКАЛА:', x)
    s = [x for x in t if x[0]['mesta']]
    print(f"\nТема верна: {sum(x[1] for x in t)} из {len(t)}. Место в первых восьми: {sum(0 < x[2] <= 8 for x in s)} из {len(s)}, нужный файл: {sum(0 < x[3] <= 8 for x in s)} из {len(s)}")
