"""Собрать пакет 062 для ZCode: zadanie.md, E1…E7.md, spravka/. Запуск из корня ii-komanda: python3 -I …/sobrat_paket.py <куда.zip>"""
import re, sys, zipfile
from pathlib import Path
KNIGA = Path('logika/kniga/chast-2-trit')
CHASTI = {'E1': '01', 'E2': '2', 'E3': '3', 'E4': '4', 'E5': '5', 'E6': '6', 'E7': '78'}
tekst = (KNIGA / 'E-pravila.md').read_text(encoding='utf8')
razdely = {m[1]: kus for kus in re.split(r'(?m)^(?=## Е\.)', tekst) if (m := re.match(r'## Е\.(\d)', kus))}
assert sorted(razdely) == list('012345678') and tekst.endswith(''.join(razdely[n] for n in '012345678'))
with zipfile.ZipFile(sys.argv[1], 'w', zipfile.ZIP_DEFLATED) as z:
    z.write(Path(__file__).with_name('zadanie.md'), 'zadanie.md')
    for imya, nomera in CHASTI.items():
        kus = ''.join(razdely[n] for n in nomera)
        z.writestr(f'{imya}.md', kus); print(imya, len(kus), 'знаков')
    for f in ('A-osnova', 'B-zakony', 'V-dejstviya', 'G-sledovanie', 'D-vremya', 'E-pravila'):
        z.write(KNIGA / f'{f}.md', f'spravka/{f}.md')
