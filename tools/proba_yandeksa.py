#!/usr/bin/env python3
"""proba_yandeksa.py — живая проба обёртки yandeks.py: что щупальце Яндекса умеет на деле (Марьям, 28.12.2026).

Поиск проверен 28.12 в 01:41 (komanda/zadaniya/proverki/osminog-alisa/PROBA-1.md), здесь — остальное.
Запуск из корня ii-komanda:  python3 -I tools/proba_yandeksa.py
Весь вывод — в ~/proba-yandeksa.md, на экране по строке на пробу. Ответы задач известны заранее, поэтому видно, верно ли.
DeepSeek — контроль: рассуждение и выполнение кода у неё описаны. Вышло у неё, а у Алисы нет — дело в модели, а не в обёртке.
Код выхода: 0 — все пробы 1, 1 — есть 0 или -1, 2 — нет ключей."""
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import yandeks as ya  # noqa: E402

# === Данные ===
VYHOD = Path.home() / 'proba-yandeksa.md'
DUMAT = 'Сколько есть трёхзначных чисел, у которых все цифры разные, а их сумма равна 10? В конце напиши: ОТВЕТ число.'
SCHITAT = 'Сколько будет 48317 * 2296? Обязательно вызови calculate_expression, в уме не считай.'
PROGRAMMA = 'Найди сумму всех простых чисел меньше 10000. Напиши и выполни программу.'
FRAZA = 'Урок 12: ученики 8 класса, 25 человек, тема «Циклы». Верни номер урока, число учеников и тему.'
SKHEMA = {'type': 'object', 'required': ['urok', 'uchenikov', 'tema'],
          'properties': {'urok': {'type': 'integer'}, 'uchenikov': {'type': 'integer'}, 'tema': {'type': 'string'}}}


# === Слова ===
# est_chislo: есть ли в ответе это число; пробелы и точки внутри числа не мешают
def est_chislo(slova, chislo):
    slitno = re.sub(r'(?<=\d)[\s.,\u202f\u00a0](?=\d{3})', '', slova)
    return re.search(rf'(?<!\d){chislo}(?!\d)', slitno) is not None


# dumaet: 1 — верно и есть след рассуждения; 0 — верно без следа или след без верного ответа; -1 — ни того, ни другого
def dumaet(o):
    return int(est_chislo(o['текст'], 40)) + int(o['думала'] > 0) - 1


# bez_dum: выключили — следа быть не должно
def bez_dum(o):
    return 1 if o['думала'] == 0 else -1


# schitaet: 1 — звала функцию и верно
def schitaet(o):
    return int(est_chislo(o['текст'], 110935832)) + int(bool(o['звала'])) - 1


# programmiruet: 1 — есть выполненная программа и верно
def programmiruet(o):
    return int(est_chislo(o['текст'], 5736396)) + int(bool(o['программы'])) - 1


# po_skheme: ответ в общем виде
def po_skheme():
    return {'текст': json.dumps(ya.po_skheme(FRAZA, SKHEMA), ensure_ascii=False)}


# skhema_verna: числа и тема на своих местах
def skhema_verna(o):
    d = json.loads(o['текст'])
    return 1 if (d.get('urok'), d.get('uchenikov')) == (12, 25) and 'икл' in str(d.get('tema')) else -1


def da(_):
    return 1


# proby: [(подпись, вызов, мерка)]
def proby():
    a, g, d = 'алиса_модель', 'yandexgpt', 'deepseek'
    return [('список моделей', ya.modeli, da),
            ('рассуждение high, контроль DeepSeek', lambda: ya.sprosit(DUMAT, d, 'high'), dumaet),
            ('рассуждение high, Алиса', lambda: ya.sprosit(DUMAT, a, 'high'), dumaet),
            ('рассуждение не указано, Алиса', lambda: ya.sprosit(DUMAT, a), dumaet),
            ('рассуждение none, Алиса', lambda: ya.sprosit(DUMAT, a, 'none'), bez_dum),
            ('рассуждение high, YandexGPT', lambda: ya.sprosit(DUMAT, g, 'high'), dumaet),
            ('функции, Алиса', lambda: ya.funkcii(SCHITAT, a), schitaet),
            ('функции, YandexGPT', lambda: ya.funkcii(SCHITAT, g), schitaet),
            ('ответ по схеме, Алиса', po_skheme, skhema_verna),
            ('код, контроль DeepSeek', lambda: ya.kod(PROGRAMMA, d), programmiruet),
            ('код, Алиса', lambda: ya.kod(PROGRAMMA, a), programmiruet),
            ('картинка', lambda: ya.kartinka('Осьминог за школьной партой решает задачу, добрый рисунок',
                                             str(Path.home() / 'proba-osminog.png')), da)]


# provesti: одна проба, не роняющая остальные → (трит, рубли, раздел файла)
def provesti(podpis, vyzov, merka):
    nachalo, rublej = time.time(), 0
    try:
        o = vyzov()
        trit, rublej = merka(o), o.get('рублей') or 0
        slova = json.dumps(o, ensure_ascii=False, indent=1)
    except Exception as e:  # отказ сервиса или чужой вид ответа: записать и идти дальше
        trit, slova = -1, f'{type(e).__name__}: {e}'
    print(f'[{trit:>2}] {podpis}, {round(time.time() - nachalo)} с', flush=True)
    return trit, rublej, f'## [{trit}] {podpis}\n\n```\n{slova}\n```\n'


def glavnoe():
    try:
        k = ya.klyuchi()
    except ya.Otkaz as e:
        print(e)
        return 2
    trity, rublej, razdely = [], 0, ['# Живая проба щупальца Яндекса\n']
    for p in proby():
        trit, cena, razdel = provesti(*p)
        trity.append(trit)
        rublej += cena
        razdely.append(ya.bez_tajn(razdel, k))
        VYHOD.write_text('\n'.join(razdely), encoding='utf-8')   # после каждой: обрыв не съест готовое
    print(f'Итог: 1 — {trity.count(1)}, 0 — {trity.count(0)}, -1 — {trity.count(-1)}; около {rublej:.2f} ₽. Файл: {VYHOD}')
    return 0 if all(t == 1 for t in trity) else 1


if __name__ == '__main__':
    sys.exit(glavnoe())
