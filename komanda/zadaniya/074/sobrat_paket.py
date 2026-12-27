"""Собрать один файл для DeepSeek: задание, правки и код внутри. Из корня ii-komanda: python3 -I komanda/zadaniya/074/sobrat_paket.py"""
import subprocess
from pathlib import Path

ZDES = Path('komanda/zadaniya/074')
DO = '1630f97'  # последний коммит до правок после 073
FAJLY = [('kolybel/baza.py', 'python'), ('kolybel/kuda.py', 'python'), ('kolybel/iskat.py', 'python'),
         ('kolybel/kuda_proverka.py', 'python'), ('kolybel/kuda.pl', 'prolog')]


# razdel: заголовок и текст в ограде
def razdel(zagolovok, yazyk, tekst):
    return f'## {zagolovok}\n\n~~~~{yazyk}\n{tekst.rstrip()}\n~~~~\n'


pravki = subprocess.run(['git', 'diff', DO, '--', *[f for f, _ in FAJLY]], check=True, capture_output=True, text=True).stdout
paket = '\n'.join([(ZDES / 'zadanie.md').read_text('utf-8'), razdel('Правки: было и стало', 'diff', pravki)]
                  + [razdel(f'Файл `{f}`', yazyk, Path(f).read_text('utf-8')) for f, yazyk in FAJLY])
(ZDES / 'paket.md').write_text(paket, 'utf-8')
print('собрано, знаков:', len(paket))
