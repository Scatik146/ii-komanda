"""Собрать один файл для проверяющего: задание, обёртка, тесты, знания и выдержка из ii.py.
Из корня ii-komanda: python3 -I komanda/zadaniya/078/sobrat_paket.py"""
import ast
from pathlib import Path

ZDES = Path('komanda/zadaniya/078')
FAJLY = [('tools/yandeks.py', 'python'), ('tools/test_yandeks.py', 'python'), ('kolybel/osminog_alisa.pl', 'prolog')]
IZ_II = ('chitat_env', 'najti_klyuchi', 'tajmaut_chteniya', 'prochitat_otvet', 'http_post')


# razdel: заголовок и текст в ограде
def razdel(zagolovok, yazyk, tekst):
    return f'## {zagolovok}\n\n~~~~{yazyk}\n{tekst.rstrip()}\n~~~~\n'


# vyderzhka: названные функции ii.py дословно; пропала функция — стоп
def vyderzhka():
    tekst = Path('tools/ii.py').read_text('utf-8')
    kuski = {u.name: ast.get_source_segment(tekst, u) for u in ast.parse(tekst).body if isinstance(u, ast.FunctionDef)}
    return '\n\n\n'.join(kuski[imya] for imya in IZ_II)


paket = '\n'.join([(ZDES / 'zadanie.md').read_text('utf-8')]
                  + [razdel(f'Файл `{f}`', yazyk, Path(f).read_text('utf-8')) for f, yazyk in FAJLY]
                  + [razdel('Выдержка из `tools/ii.py`', 'python', vyderzhka())])
(ZDES / 'paket.md').write_text(paket, 'utf-8')
print('собрано, знаков:', len(paket))
