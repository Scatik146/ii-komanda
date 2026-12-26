"""Собрать один файл: задание, правки и код внутри. Из корня ii-komanda: python3 -I komanda/zadaniya/071/sobrat_paket.py"""
import subprocess
from pathlib import Path

ZDES = Path('komanda/zadaniya/071')
DO = '8867e28'  # последний коммит до исправлений 069
FAJLY = ['tools/otpravit.py', 'tools/otpravit_proverka.py', 'kolybel/baza.py', 'kolybel/baza_proverka.py']
PRAVLENO = ['tools/otpravit.py', 'kolybel/baza.py']


# razdel: заголовок и текст в ограде
def razdel(zagolovok, yazyk, tekst):
    return f'## {zagolovok}\n\n~~~~{yazyk}\n{tekst.rstrip()}\n~~~~\n'


pravki = subprocess.run(['git', 'diff', DO, '--', *PRAVLENO], check=True, capture_output=True, text=True).stdout
paket = '\n'.join([(ZDES / 'zadanie.md').read_text('utf-8'), razdel('Правки: было и стало', 'diff', pravki)]
                  + [razdel(f'Файл `{f}`', 'python', Path(f).read_text('utf-8')) for f in FAJLY])
(ZDES / 'paket.md').write_text(paket, 'utf-8')
print('собрано, знаков:', len(paket))
