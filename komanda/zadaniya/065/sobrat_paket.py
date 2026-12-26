"""Собрать папку 065 для GLM: zadanie.md, S3.md, spravka/, копия slovar/ и принятый код этапа 1.
Запуск из корня ii-komanda: python3 -I komanda/zadaniya/065/sobrat_paket.py <новая папка>"""
import shutil
import sys
from pathlib import Path

ZDES = Path(__file__).parent
SPRAVKA = ['forto-prolog/postanovka.md', 'pravila/FORTO-PROLOG-YAZYK.md', 'pravila/KOD-PO-FORTOVSKI.md', 'tools/stil-fort.cjs']
kuda = Path(sys.argv[1]).expanduser()
if kuda.exists():
    sys.exit(f'СТОП: папка {kuda} уже есть, не трогаю')
(kuda / 'spravka').mkdir(parents=True)
(kuda / 'tools').mkdir()
shutil.copy(ZDES / 'zadanie.md', kuda)
shutil.copy(ZDES.parent / '065-forto-prolog-slovar-etap-2a.md', kuda / 'S3.md')
shutil.copy(ZDES.parent / '021-forto-prolog-slovar-etap-1.md', kuda / 'spravka/S1.md')
for f in SPRAVKA:
    shutil.copy(f, kuda / 'spravka')
shutil.copy('tools/slovar-proverit.bat', kuda / 'tools')
shutil.copytree('ii-py/slovar', kuda / 'ii-py/slovar', ignore=shutil.ignore_patterns('__pycache__'))
shutil.copytree('slovar', kuda / 'slovar')
print('собрано:', kuda, '| карточек', len(list((kuda / 'slovar').rglob('[0-9]*-*.md'))))
