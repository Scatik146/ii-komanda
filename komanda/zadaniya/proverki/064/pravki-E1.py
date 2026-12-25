"""Правки 064 (вносить ТОЛЬКО после «согласен» учителя, один раз). Из корня ii-komanda:
python3 -I komanda/zadaniya/proverki/064/pravki-E1.py ПАПКА_ГЛАВ [--vnesti]
Без --vnesti только проверяет: каждая фраза «сейчас» найдена ровно один раз."""
import sys
from pathlib import Path

PRAVKI = [
    ('E-pravila.md', 'Читать листок просто. Каждая строка - правило. Для меня',
     'Читать листок просто. Каждая строка - про одно правило. Для меня'),
    ('D-vremya.md', 'По частям: математика - не знаю, замена - не знаю. Выходит 0.',
     'По частям: математика - не знаю, замена - не знаю. 0 ∨ 0 = 0. Не знаю.'),
    ('D-vremya.md', 'встречается дважды: и с НЕ, и без. Программа перебрала',
     'встречается дважды: и с НЕ, и без. Урок - тот же случай: вариантов там два, и «самостоятельная» - '
     'это и есть «не контрольная». Программа перебрала'),
]
papka, bed = Path(sys.argv[1]), 0
teksty = {f: (papka / f).read_text(encoding='utf8') for f, _, _ in PRAVKI}
for f, bylo, stalo in PRAVKI:
    n = teksty[f].count(bylo)
    print('найдено', n, '|', f, '|', bylo[:60])
    bed += n != 1
    teksty[f] = teksty[f].replace(bylo, stalo)
if bed:
    sys.exit(1)
if '--vnesti' in sys.argv:
    for f, t in teksty.items():
        (papka / f).write_text(t, encoding='utf8')
    print('внесено', len(PRAVKI))
