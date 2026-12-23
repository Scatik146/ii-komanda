"""och_statistika.py — срабатывание всех правил ОЧ за всё испытание: по каждому правилу и по трём отрезкам.

Счёт тот же, что в och_doli.py (слова взяты оттуда); добавлены названия, отрезки и доля.
Запуск из корня ii-komanda: python3 -I tools/och_statistika.py [файл.md]
Код 1 — часть строк журнала не посчитана.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, 'tools')
import och_doli as od  # noqa: E402

LIST = Path('pravila/OCHEN-OSTOROZHNYJ.md')
OTREZKI = [('23–24.11, «+» всегда', '1124'), ('25.11–12.12, «+» на воротах', '1212'), ('13–23.12, «+» всегда', '9999')]


# nazvaniya: «N. текст» листка (после первых трёх общих пунктов) → {ЛN: текст}
def nazvaniya(tekst):
    pary = re.findall(r'^(\d+)\. (.+)$', tekst, re.M)
    nachalo = next(i for i in range(3, len(pary)) if pary[i][0] == '1')
    return {'Л' + n: t.strip() for n, t in pary[nachalo:]}


# KAND: кандидаты, у которых есть случаи (тексты — рабочая форма 03); номера ниже 34 — старый свод
KAND = {'ОЧ-34': 'Работает у меня - 0. Работает в классе - 1.', 'ОЧ-45': 'Ответ в чате - тоже ворота наружу.', 'ОЧ-46': 'Строка «ОЧ:» - опись, а не печать.',
        'ОЧ-47': 'Готовые формы вместо памяти.', 'ОЧ-49': 'Ветка не должна заменить ствол.', 'ОЧ-53': 'Рекомендую, решаете вы.'}


# imya: текст правила, кандидата или пометка о старом номере
def imya(m, imena):
    staryj = not m.startswith('Л') and (not m[3:].isdigit() or int(m[3:]) < 34)
    return imena.get(m) or KAND.get(m) or ('номер старого свода' if staryj else 'кандидат')


def den(s):
    return s[0][3:5] + s[0][:2]


def otrezok(s):
    return next(i for i, (_, konec) in enumerate(OTREZKI) if den(s) <= konec)


def dolya(p, n):
    return f'{round(100 * p / (p + n))} %' if p + n >= 5 else 'мало случаев'


def stroka(m, imena, vse, po):
    s = vse[m]
    n = sum(s.values())
    prochee = n - s['+'] - s['!']
    return f"| {m} | {imya(m, imena)} | {n} | {s['+']} | {s['!']} | {prochee} | {dolya(s['+'], s['!'])} | " + ' | '.join(f"{x[m]['+']} / {x[m]['!']}" for x in po) + ' |'


def glavnoe():
    stroki = od.stroki_tablicy(od.ZHURNAL.read_text(encoding='utf-8'))
    karta, imena = od.dubli(od.KANDIDATY.read_text(encoding='utf-8')), nazvaniya(LIST.read_text(encoding='utf-8'))
    vse = od.poschitat(stroki, karta)
    chasti = [[s for s in stroki if otrezok(s) == i] for i in range(3)]
    po = [od.poschitat(c, karta) for c in chasti]
    znaki = lambda c: [sum(od.znak_itoga(s[4]) == z for s in c) for z in '+!']
    out = ['# Срабатывание правил ОЧ за всё испытание', '', 'Собрано программой `tools/och_statistika.py`, руками не править. Доля — «+» от суммы «+» и «!»; меньше 5 случаев — доля не считается.', '',
           '| отрезок | строк | «+» | «!» | доля |', '|---|---|---|---|---|']
    for (nazv, _), c in [*zip(OTREZKI, chasti), (('**всё испытание**', ''), stroki)]:
        p, n = znaki(c)
        out.append(f'| {nazv} | {len(c)} | {p} | {n} | {dolya(p, n)} |')
    out += ['', 'Одна строка журнала может быть записана за два-три правила, поэтому сумма по правилам больше числа строк.', '',
            '| правило | о чём | случаев | «+» | «!» | прочее | доля | ' + ' | '.join(i.split(',')[0] + ' +/!' for i, _ in OTREZKI) + ' |', '|---' * 10 + '|']
    out += [stroka(m, imena, vse, po) for m in sorted(vse, key=lambda m: -sum(vse[m].values()))]
    out += ['', '**Ни одного случая:**', ''] + [f'- Л{n}. {imena[f"Л{n}"]}' for n in od.ne_primenyalis(vse)]
    tekst = '\n'.join(out) + '\n'
    print(tekst)
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(tekst, encoding='utf-8')
    return 1 if od.PROPUSHCHENO else 0


if __name__ == '__main__':
    assert dolya(3, 1) == 'мало случаев' and dolya(3, 2) == '60 %'
    sys.exit(glavnoe())
