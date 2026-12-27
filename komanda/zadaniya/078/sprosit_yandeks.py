#!/usr/bin/env python3
"""Дать пакет 078 DeepSeek в Яндексе с размышлением high (Марьям, 28.12.2026). Код обёртки не меняем, только предел ответа.
Из корня ii-komanda: python3 -I komanda/zadaniya/078/sprosit_yandeks.py
Ответ — на экран и в ~/otvet-078-yandeks.md. Код выхода: 0 — ответ есть, 1 — отказ, 2 — нет ключей."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'tools'))
import yandeks as ya  # noqa: E402

PAKET = Path(__file__).with_name('paket.md')
KUDA = Path.home() / 'otvet-078-yandeks.md'
ya.TOKENOV = 32000   # рассуждение тоже входит в предел


# glavnoe: пакет → ответ в файл и на экран
def glavnoe():
    nachalo, vyhod = time.time(), 0
    try:
        o = ya.sprosit(PAKET.read_text(encoding='utf-8'), 'deepseek', 'high')
        itog = f"{round(time.time() - nachalo)} с, {o['рублей']} ₽, токенов размышления {o['думала']}"
        KUDA.write_text(ya.bez_tajn(o['текст'], ya.klyuchi()) + '\n', encoding='utf-8')
        print(KUDA.read_text(encoding='utf-8'), f'ИТОГ: {itog}', f'Файл: {KUDA}', sep='\n')
    except ya.Otkaz as e:
        print('ОТКАЗ:', e)
        vyhod = e.vyhod
    return vyhod


if __name__ == '__main__':
    print('Жду ответа, это может занять несколько минут…', flush=True)
    sys.exit(glavnoe())
