"""Собрать папку 064 для очереди GLM: zadanie.md, E1.md, spravka/.
Запуск из корня ii-komanda: python3 -I komanda/zadaniya/proverki/064/sobrat_paket.py <новая папка>"""
import shutil
import sys
from pathlib import Path

ZDES, TRIT = Path(__file__).parent, Path('logika/kniga/chast-2-trit')
kuda = Path(sys.argv[1]).expanduser()
if kuda.exists():
    sys.exit(f'СТОП: папка {kuda} уже есть, не трогаю')
(kuda / 'spravka').mkdir(parents=True)
for f in ('zadanie.md', 'E1.md'):
    shutil.copy(ZDES / f, kuda)
for f in ('E-pravila.md', 'D-vremya.md'):
    shutil.copy(TRIT / f, kuda / 'spravka')
print('собрано:', kuda, '| E1', len((kuda / 'E1.md').read_text(encoding='utf8')), 'знаков')
