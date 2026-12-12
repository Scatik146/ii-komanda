"""sloi.py — предложение слоёв правил ОЧ по счёту журнала 045 (tools/och_doli.py) и сверка с карточкой.

Порог (Марьям, 13.12; это предложение, решает учитель): слой 1 — 10 случаев и больше или 4 «!» и больше
(частый пропуск — довод поднять выше, ocenka.md 23.11 22:04); слой 2 — 3–9 случаев; слой 3 — 1–2; 0 — ни разу в журнале.
Запуск из корня ii-komanda: python3 -I komanda/zadaniya/045/sloi.py
"""
import re
import subprocess
from pathlib import Path

vyvod = subprocess.run(['python3', '-I', 'tools/och_doli.py'], capture_output=True, text=True).stdout
schet = {}
for m in re.finditer(r'^\| (\S+) \| (\d+) \| (\d+) \| \d+ \| (\d+) \|', vyvod, re.M):
    schet[m.group(1).replace('ОЧ-', 'К')] = (int(m.group(2)), int(m.group(4)))
kartochka = set(x.replace('ОЧ-', 'К') for x in re.findall(
    r'(?:Л|К|ОЧ-)\d+', Path('komanda/vstavka/claude/03-och-kartochka.md').read_text(encoding='utf-8')))


# sloj: номер слоя по числу случаев и пропусков
def sloj(metka):
    sluchaev, propuskov = schet.get(metka, (0, 0))
    if sluchaev >= 10 or propuskov >= 4:
        return 1
    if sluchaev >= 3:
        return 2
    return 3 if sluchaev else 0


vse = set(schet) | kartochka | {f'Л{n}' for n in range(1, 47)}
for nomer in (1, 2, 3, 0):
    metki = sorted((m for m in vse if sloj(m) == nomer), key=lambda m: (-schet.get(m, (0, 0))[0], m))
    print(f'слой {nomer}: ' + ', '.join(f"{m}{'*' if m in kartochka else ''} ({schet.get(m, (0, 0))[0]}/{schet.get(m, (0, 0))[1]}!)" for m in metki))
print('* — в карточке. В карточке, но слой 3 или 0:', ', '.join(sorted(m for m in kartochka if sloj(m) in (0, 3))))
print('Слой 1, но не в карточке:', ', '.join(sorted(m for m in vse if sloj(m) == 1 and m not in kartochka)))
