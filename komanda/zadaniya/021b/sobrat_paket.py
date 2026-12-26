"""Собрать папку 021б для GLM: zadanie.md, S2.md, spravka/, копия slovar/ и код из ответа 021.
Запуск из корня ii-komanda: python3 -I komanda/zadaniya/021b/sobrat_paket.py <новая папка>"""
import shutil
import sys
from pathlib import Path

ZDES, KOD = Path(__file__).parent, Path('komanda/zadaniya/proverki/021')
SPRAVKA = ['forto-prolog/postanovka.md', 'pravila/FORTO-PROLOG-YAZYK.md', 'pravila/KOD-PO-FORTOVSKI.md', 'tools/stil-fort.cjs']
kuda = Path(sys.argv[1]).expanduser()
if kuda.exists():
    sys.exit(f'СТОП: папка {kuda} уже есть, не трогаю')
(kuda / 'spravka').mkdir(parents=True)
shutil.copy(ZDES / 'zadanie.md', kuda)
shutil.copy(ZDES.parent / '021b-forto-prolog-slovar-dve-pravki.md', kuda / 'S2.md')
shutil.copy(ZDES.parent / '021-forto-prolog-slovar-etap-1.md', kuda / 'spravka/S1.md')
for f in SPRAVKA:
    shutil.copy(f, kuda / 'spravka')
for papka in ('ii-py', 'tools'):
    shutil.copytree(KOD / papka, kuda / papka)
shutil.copytree('slovar', kuda / 'slovar')
print('собрано:', kuda, '| карточек', len(list((kuda / 'slovar').rglob('[0-9]*-*.md'))))
