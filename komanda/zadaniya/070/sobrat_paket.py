"""Собрать один файл: задание и код внутри. Из корня ii-komanda: python3 -I komanda/zadaniya/070/sobrat_paket.py"""
from pathlib import Path

ZDES = Path('komanda/zadaniya/070')
FAJLY = [('kolybel/kuda.py', 'python'), ('kolybel/iskat.py', 'python'), ('kolybel/kuda.pl', 'prolog'),
         ('kolybel/kuda_proverka.py', 'python'), ('kolybel/proba/proba_vezde.py', 'python'), ('kolybel/proba/voprosy-vezde.json', 'json')]


# blok: файл репозитория → раздел пакета
def blok(imya, yazyk):
    return f'## Файл `{imya}`\n\n~~~~{yazyk}\n{Path(imya).read_text("utf-8").rstrip()}\n~~~~\n'


paket = '\n'.join([(ZDES / 'zadanie.md').read_text('utf-8')] + [blok(*f) for f in FAJLY])
(ZDES / 'paket.md').write_text(paket, 'utf-8')
print('собрано, знаков:', len(paket))
