"""Собрать один файл: задание и код внутри. Из корня ii-komanda: python3 -I komanda/zadaniya/068/sobrat_paket.py"""
from pathlib import Path

ZDES = Path('komanda/zadaniya/068')
FAJLY = [('blok-udivleniya/udivlenie.py', 'python'), ('blok-udivleniya/proverka.py', 'python'),
         ('blok-udivleniya/proba-osnovaniya.md', 'markdown'), ('yadro-trit/trit.py', 'python'),
         ('kolybel/baza.py', 'python'), ('kolybel/iskat.py', 'python'),
         ('kolybel/baza_proverka.py', 'python'), ('kolybel/resheniya_proverka.cjs', 'js')]


# blok: файл репозитория → раздел пакета
def blok(imya, yazyk):
    return f'## Файл `{imya}`\n\n~~~~{yazyk}\n{Path(imya).read_text("utf-8").rstrip()}\n~~~~\n'


paket = '\n'.join([(ZDES / 'zadanie.md').read_text('utf-8')] + [blok(*f) for f in FAJLY])
(ZDES / 'paket.md').write_text(paket, 'utf-8')
print('собрано, знаков:', len(paket))
