"""Собрать папку 021 для GLM: zadanie.md, S1.md, spravka/, копия slovar/.
Запуск из корня ii-komanda: python3 -I komanda/zadaniya/021/sobrat_paket.py <новая папка>"""
import shutil
import sys
from pathlib import Path

ZDES = Path(__file__).parent
SPRAVKA = ['forto-prolog/postanovka.md', 'pravila/FORTO-PROLOG-YAZYK.md', 'pravila/KOD-PO-FORTOVSKI.md', 'tools/stil-fort.cjs']
kuda = Path(sys.argv[1]).expanduser()
if kuda.exists():
    sys.exit(f'СТОП: папка {kuda} уже есть, не трогаю')
(kuda / 'spravka').mkdir(parents=True)
shutil.copy(ZDES / 'zadanie.md', kuda)
shutil.copy(ZDES.parent / '021-forto-prolog-slovar-etap-1.md', kuda / 'S1.md')
for f in SPRAVKA:
    shutil.copy(f, kuda / 'spravka')
shutil.copytree('slovar', kuda / 'slovar')
print('собрано:', kuda, '| карточек', len(list((kuda / 'slovar').rglob('[0-9]*-*.md'))))
