"""Собрать E1.md: что изменилось в Е и Д.1 после коммита e918fa7, рядом старая и новая редакция.
Запуск из корня ii-komanda (нужна история git): python3 -I komanda/zadaniya/proverki/064/sravnit.py"""
import difflib
import re
import subprocess
from pathlib import Path

STARYJ, TRIT = 'e918fa7', 'logika/kniga/chast-2-trit/'


def star(f):
    return subprocess.run(['git', 'show', f'{STARYJ}:{TRIT}{f}'], capture_output=True, text=True, check=True).stdout.splitlines()


out, izm = ['# E1. Что изменилось: старая и новая редакция', '',
            'Собрано программой сравнения. «Нет» в строке «было» - места раньше не было. Главы целиком - в `spravka/`.'], 0
for f in ('E-pravila.md', 'D-vremya.md'):
    a, b = star(f), Path(TRIT + f).read_text(encoding='utf8').splitlines()
    razdel, metka = '', ''
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == 'equal':
            continue
        sect = next((x for x in reversed(b[:j1 + 1]) if x.startswith('## ')), '')
        if sect != razdel:
            razdel = sect
            out += ['', '#' + sect]
        s, n = [x for x in a[i1:i2] if x.strip()], [x for x in b[j1:j2] if x.strip()]
        if not s and not n:
            continue
        izm += 1
        out += ['', f'**Место {izm}** ({f}, строка {j1 + 1})', '']
        if s and len(s) == len(n):                       # построчно: старая - новая
            for x, y in zip(s, n):
                out += [f'- было: {x}', f'- стало: {y}']
        else:
            out += ['Было:', ''] + (s or ['нет']) + ['', 'Стало:', ''] + (n or ['убрано'])
        dalshe = next((x for x in b[j2:j2 + 4] if x.startswith('**Правило')), None)
        if dalshe and any(x.startswith('>') for x in n) and not any(x.startswith('**Правило') for x in n):
            out += ['', 'Правило под эпиграфом (не менялось): ' + dalshe]
tekst = '\n'.join(out) + '\n'
Path(__file__).with_name('E1.md').write_text(tekst, encoding='utf8')
nov = Path(TRIT + 'E-pravila.md').read_text(encoding='utf8')
print('мест', izm, 'знаков', len(tekst), '| правил в главе', len(re.findall(r'(?m)^\*\*Правило \d+\.', nov)),
      '| эпиграфов под правилами в E1', len(re.findall(r'(?m)^(- стало: )?> ', tekst)))
