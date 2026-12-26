"""Собрать один файл для DeepSeek: задание и код внутри. Из корня ii-komanda:
python3 -I komanda/zadaniya/067/sobrat_paket.py - пишет komanda/zadaniya/067/paket.md"""
import re
from pathlib import Path

ZDES = Path('komanda/zadaniya/067')
FAJLY = [('kolybel/baza.py', 'python'), ('kolybel/iskat.py', 'python'), ('kolybel/resheniya_proverka.cjs', 'js'),
         ('kolybel/proba/proba.py', 'python'), ('kolybel/proba/voprosy.json', 'json')]

def blok(imya, yazyk, tekst): return f'## Файл `{imya}`\n\n~~~~{yazyk}\n{tekst.rstrip()}\n~~~~\n'

def baza_korotko():
    """Первые десять решений, потом связи и правила целиком."""
    t = Path('kolybel/resheniya.pl').read_text('utf-8'); i = t.index('\n% про: ')
    konec = [m.end() for m in re.finditer(r"'\)\.\n", t[:i])][9]
    propusk = len(re.findall(r'^решили\(', t[konec:i], re.M))
    return t[:konec] + f'\n% ... здесь для краткости пропущено ещё {propusk} фактов решили/5 того же вида ...\n' + t[i:]

chasti = [(ZDES / 'zadanie.md').read_text('utf-8')] + [blok(f, y, Path(f).read_text('utf-8')) for f, y in FAJLY]
chasti += [blok('kolybel/resheniya.pl (сокращён)', 'prolog', baza_korotko())]
(ZDES / 'paket.md').write_text('\n'.join(chasti), 'utf-8')
print('собрано, знаков:', sum(map(len, chasti)))
