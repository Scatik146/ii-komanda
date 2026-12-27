"""Приёмка 075: таблица задания своими карточками. Из корня ii-komanda:
python3 -I komanda/zadaniya/075/priyomka.py <slovar.py исполнителя>"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

VERNO = '[У] 2026-11-11, 5 кл., «Эхо-Узел»: «хорошо работало на слабых детях»'
PRIMER = 'пример: лестница помогла\nконтрпример: вопрос не поняли\n'
MIR = Path('slovar/0001-realnost')
# тип, истинность в 0001, статус, источник, каких ошибок ждём
SLUCHAI = [
    ('правило', '0', 'черновик', VERNO, []),
    ('правило', '1', 'автопроверка', VERNO, []),
    ('правило', '-1', 'автопроверка', VERNO, []),
    ('правило', '1', 'автопроверка', '[А] урок', []),
    ('правило', '0', 'черновик', '[У]', ['О05']),
    ('правило', '0', 'черновик', '[У] хорошо работало', ['О05']),
    ('правило', '0', 'черновик', '[У] 11.11.2026, 5 кл.', ['О05']),
    ('правило', '0', 'черновик', '[У] 2026-11-11', ['О05']),
    ('факт', '1', 'автопроверка', VERNO, ['О16']),
    ('факт', '1', 'автопроверка', '[У]', ['О05']),
]


# kartochka: текст карточки пробы
def kartochka(tip, znak, status, istochnik):
    dop = PRIMER if tip == 'правило' else ''
    return (f'```атом\nid: 9999-proba\nтип: {tip}\nтема: проба\nописание: проба\nназначение: проба\nвход: нет\nвыход: нет\n'
            f'изменяет: нет\nистинность: 0001 = {znak}\nисточник: {istochnik}\nстатус: {status} | 2026-12-28 | проба\n'
            f'версия: 2026-12-28 | проба\nавтор: учитель\nэкспертиза: 1\nсостав: нет\n{dop}история:\n'
            f'- 2026-12-28 | проба | {status}\n```\n')


# oshibki: номера ошибок программы о карточке пробы
def oshibki(programma, tekst):
    with tempfile.TemporaryDirectory() as t:
        mir = Path(t) / 'slovar' / MIR.name
        mir.mkdir(parents=True)
        for f in MIR.glob('0001-*.md'):
            (mir / f.name).write_bytes(f.read_bytes())
        (mir / '9999-proba.md').write_text(tekst, 'utf8')
        r = subprocess.run([sys.executable, '-I', programma, 'proverit', str(mir.parent)], capture_output=True, text=True)
    return re.findall(r'^(О\d\d) .*9999-proba', r.stdout + r.stderr, re.M), r.stdout + r.stderr


plohih = 0
for tip, znak, status, istochnik, zhdem in SLUCHAI:
    vyshlo, vyvod = oshibki(sys.argv[1], kartochka(tip, znak, status, istochnik))
    verno = vyshlo == zhdem and 'Traceback' not in vyvod
    plohih += not verno
    print('ок ' if verno else 'НЕТ', tip, znak, status, istochnik[:32], '->', vyshlo or 'чисто', '' if verno else vyvod[:400])
print(f'итог: {len(SLUCHAI) - plohih} из {len(SLUCHAI)}')
sys.exit(plohih > 0)
