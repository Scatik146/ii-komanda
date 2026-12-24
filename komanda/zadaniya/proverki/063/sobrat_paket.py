"""Собрать папку 063 для очереди GLM: zadanie.md, P1.md, P2.md, spravka/, raschety/.
Запуск из корня ii-komanda: python3 -I komanda/zadaniya/proverki/063/sobrat_paket.py <новая папка>"""
import re
import shutil
import sys
from pathlib import Path

KNIGA = Path('logika/kniga')
TRIT = KNIGA / 'chast-2-trit'
RASCHETY = Path('komanda/chernoviki/logika')

kuda = Path(sys.argv[1]).expanduser()
if kuda.exists():
    sys.exit(f'СТОП: папка {kuda} уже есть, не трогаю')
tekst = (TRIT / 'P-dlya-lyubopytnyh.md').read_text(encoding='utf8')
razdely = {m[1]: kus for kus in re.split(r'(?m)^(?=## П\.\d)', tekst) if (m := re.match(r'## П\.(\d)', kus))}
assert sorted(razdely) == list('1234') and tekst.endswith(''.join(razdely[n] for n in '1234'))

(kuda / 'spravka').mkdir(parents=True)
shutil.copy(Path(__file__).with_name('zadanie.md'), kuda)
for n in '21':
    (kuda / f'P{n}.md').write_text(razdely[n], encoding='utf8')
    print(f'P{n}', len(razdely[n]), 'знаков')
for f in ('A-osnova', 'V-dejstviya', 'P-dlya-lyubopytnyh'):
    shutil.copy(TRIT / f'{f}.md', kuda / 'spravka')
for papka in ('kalkulyatory', 'arifmometr'):
    (kuda / 'raschety' / papka).mkdir(parents=True)
    for f in sorted((RASCHETY / papka).iterdir()):
        if f.suffix in ('.py', '.txt'):
            shutil.copy(f, kuda / 'raschety' / papka)
shutil.copy(KNIGA / 'proverka_P2.py', kuda / 'raschety')
print('собрано:', kuda)
