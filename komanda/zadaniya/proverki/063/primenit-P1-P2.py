"""Внести правки 063 (ТОЛЬКО после «согласен» учителя, один раз). Аргумент - файл P-dlya-lyubopytnyh.md.
Каждая фраза «было» должна найтись в своём разделе ровно один раз; иначе файл не меняется, код 1."""
import runpy
import sys
from pathlib import Path

m = runpy.run_path(str(Path(__file__).with_name('pravki-P1-P2.py')))
f = Path(sys.argv[1])
t = f.read_text(encoding='utf8')
a, b, c = (t.index(f'## П.{n}. ') for n in '123')
chasti, bed = {'1': t[a:b], '2': t[b:c]}, 0
for ch, imya, bylo, stalo in [p[:4] for p in m['P']] + [(o[0], 'отсылка', *o[1:]) for o in m['O']]:
    n = chasti[ch].count(bylo)
    if n != 1:
        bed += 1
        print('БЕДА: найдено', n, '| П.' + ch, '| №', imya, '|', bylo[:70])
    else:
        chasti[ch] = chasti[ch].replace(bylo, stalo)
print('правок', len(m['P']), 'отсылок', len(m['O']), 'бед', bed)
if bed:
    sys.exit(1)
f.write_text(t[:a] + chasti['1'] + chasti['2'] + t[c:], encoding='utf8')
