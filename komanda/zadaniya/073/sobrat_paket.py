"""Собрать один файл для DeepSeek: задание, правки и код внутри. Из корня ii-komanda: python3 -I komanda/zadaniya/073/sobrat_paket.py"""
from pathlib import Path

ZDES = Path('komanda/zadaniya/073')
FAJLY = [('kolybel/baza.py', 'python'), ('kolybel/kuda.py', 'python'), ('kolybel/iskat.py', 'python'),
         ('kolybel/kuda_proverka.py', 'python'), ('kolybel/kuda.pl', 'prolog')]


# razdel: заголовок и текст в ограде
def razdel(zagolovok, yazyk, tekst):
    return f'## {zagolovok}\n\n~~~~{yazyk}\n{tekst.rstrip()}\n~~~~\n'


paket = '\n'.join([(ZDES / 'zadanie.md').read_text('utf-8'), razdel('Правки: было и стало', 'diff', (ZDES / 'glm/pravki.diff').read_text('utf-8'))]
                  + [razdel(f'Файл `{f}`', yazyk, Path(f).read_text('utf-8')) for f, yazyk in FAJLY])
(ZDES / 'paket.md').write_text(paket, 'utf-8')
print('собрано, знаков:', len(paket))
