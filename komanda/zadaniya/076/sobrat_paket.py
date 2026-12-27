"""Собрать один файл для проверяющего: задание, код, постановка и правила книги. Из корня ii-komanda: python3 -I komanda/zadaniya/076/sobrat_paket.py"""
from pathlib import Path

ZDES = Path('komanda/zadaniya/076')
KNIGA = 'logika/kniga/prolog/chast2-E.pl'
FAJLY = [('yadro-trit/sloj_och.py', 'python'), ('yadro-trit/proverka_sloya.py', 'python'),
         ('yadro-trit/sloj-och-tablicy.pl', 'prolog'), ('yadro-trit/trit.py', 'python'),
         ('yadro-trit/prolog-vektory.cjs', 'javascript'), ('forto-prolog/sloj-och.md', 'markdown'),
         ('forto-prolog/para/README.md', 'markdown')]


# razdel: заголовок и текст в ограде
def razdel(zagolovok, yazyk, tekst):
    return f'## {zagolovok}\n\n~~~~{yazyk}\n{tekst.rstrip()}\n~~~~\n'


# pravila_knigi: из книги — Е.7 целиком и правило 3 из Е.2
def pravila_knigi():
    stroki = Path(KNIGA).read_text('utf-8').splitlines()
    e7 = stroki[next(i for i, s in enumerate(stroki) if s.startswith('% === Е.7')):]
    return '\n'.join([s for s in stroki if 'срабатывает(' in s] + e7)


paket = '\n'.join([(ZDES / 'zadanie.md').read_text('utf-8')]
                  + [razdel(f'Файл `{f}`', yazyk, Path(f).read_text('utf-8')) for f, yazyk in FAJLY]
                  + [razdel(f'Правила книги, выдержка из `{KNIGA}`', 'prolog', pravila_knigi())])
(ZDES / 'paket.md').write_text(paket, 'utf-8')
print('собрано, знаков:', len(paket))
