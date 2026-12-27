"""Собрать папку 075 для GLM: zadanie.md, S5.md, spravka/, копия slovar/ код и описание языка.
Запуск из корня ii-komanda: python3 -I komanda/zadaniya/075/sobrat_paket.py <новая папка>"""
import shutil
import sys
from pathlib import Path

ZDES = Path(__file__).parent
SPRAVKA = ['forto-prolog/postanovka.md', 'pravila/KOD-PO-FORTOVSKI.md', 'tools/stil-fort.cjs']
kuda = Path(sys.argv[1]).expanduser()
if kuda.exists():
    sys.exit(f'СТОП: папка {kuda} уже есть, не трогаю')
(kuda / 'spravka').mkdir(parents=True)
(kuda / 'pravila').mkdir()
shutil.copy('pravila/FORTO-PROLOG-YAZYK.md', kuda / 'pravila')
shutil.copy(ZDES / 'zadanie.md', kuda)
shutil.copy(ZDES.parent / '075-forto-prolog-slovar-pometka-u.md', kuda / 'S5.md')
shutil.copy(ZDES.parent / '021-forto-prolog-slovar-etap-1.md', kuda / 'spravka/S1.md')
for f in SPRAVKA:
    shutil.copy(f, kuda / 'spravka')
shutil.copytree('ii-py/slovar', kuda / 'ii-py/slovar', ignore=shutil.ignore_patterns('__pycache__'))
shutil.copytree('slovar', kuda / 'slovar')
print('собрано:', kuda, '| карточек', len(list((kuda / 'slovar').rglob('[0-9]*-*.md'))))
