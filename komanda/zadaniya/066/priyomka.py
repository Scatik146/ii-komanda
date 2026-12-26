"""Приёмка 066: свои пробы случаев вне постановки. Помощники - из приёмки 065. Из корня ii-komanda:
python3 -I komanda/zadaniya/066/priyomka.py <slovar.py исполнителя>"""
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / '065'))
from priyomka import (ADR, CH, F, NET, PLOHO, R, S1, atom, fakt, git, itog, polozhit, postroit, ssylka, stranica, zapusk)  # noqa: E402

A = f'arhiv/{F}'
SOBSTV, DRUGOJ, GIT = 'slovar/' + A, A, 'git'
G = '0008-glubzhe.md'


# v_slovare: собрать словарь и выполнить проверку(словарь, корень)
def v_slovare(fajly, delo):
    with tempfile.TemporaryDirectory() as t:
        return delo(postroit(t, {R + k: v for k, v in fajly.items()}), Path(t))


# polozhit_v: положить атом в одно из трёх мест → адрес для ссылки
def polozhit_v(gde, tekst, t, s, imya=F):
    repo = t / 'ii-komanda'
    put = (gde if gde != GIT else A).replace(F, imya)
    polozhit(tekst, put)(t, s)
    kommit = '—'
    if gde == GIT:
        git(repo, 'init', '-q'), git(repo, 'add', '-A'), git(repo, 'commit', '-qm', 'p')
        kommit = git(repo, 'rev-parse', 'HEAD')
        (repo / put).unlink()
    return f'ii-komanda | {kommit} | {put}'


# provereno: число из колонки «проверено» реестра
def provereno(s, nomer):
    zapusk('reestr', s)
    st = [x for x in (s / 'REESTR.md').read_text('utf8').split('\n') if x.startswith(f'| {nomer} |')]
    return [x.replace('\\|', '/').split('|')[8].strip() for x in st]


def miry():
    for imya, fajly in [('пустая папка', {}), ('в ней факт', {'0077-pustoj/' + F: fakt()}),
                        ('номер мира у факта', {'0077-pustoj/0077-pustoj.md': fakt('0077-pustoj')}),
                        ('факт с номером мира в другом месте', {'0077-pustoj/' + F: fakt(), '0077-drugoe.md': fakt('0077-drugoe')})]:
        def delo(s, t):
            (s / R / '0077-pustoj').mkdir(exist_ok=True)
            for k in (['vorota', s, '1', '77'], ['reestr', s, '77']):
                itog(f'мир: {imya}, {k[0]}', *zapusk(*k), 2, ['мира 0077 нет'])
        v_slovare(fajly, delo)

    def ispravnyj(s, t):
        kod, st = zapusk('reestr', s, '2')
        itog('reestr 2 исправного мира', kod, st[:1], 0, ['Сводка расхождений мира 0002 с опорой 0001'])
        kod, st = zapusk('vorota', s, '2', '2')
        itog('мир 2 в самом себе', kod, st, 1, ['наружу нельзя: 0002-mir.md, мир 0002', '0002-mir.md: истинность -1 в мире 0002'])
    v_slovare({}, ispravnyj)


def adresa():
    pravilo = atom('0007-fakt', 'правило', пример='а', контрпример='б', статус=CH)
    for gde in (SOBSTV, DRUGOJ, GIT):
        for imya, tekst, fajl, polya, zhdu in [
                ('другой тип', pravilo, F, {}, 'О19'), ('имя файла не по id', fakt(), '0016-fakt.md', {}, 'О19'),
                ('имя в другом хвосте', fakt(), '0007-drugoj.md', {}, 'О19'), ('всё верно', fakt(), F, {}, ''),
                ('у ссылки нет типа', fakt(), F, {'тип': None}, 'О04'), ('тип ссылки не из списка', fakt(), F, {'тип': 'сборка'}, 'О05')]:
            if gde == SOBSTV and fajl != F:
                continue  # такой файл сам карточка: о нём скажет ещё и О02

            def delo(s, t):
                a = polozhit_v(gde, tekst, t, s, fajl)
                st = ssylka(a, **polya).replace('тип: None\n', '')
                (s / R / F).write_text(st, encoding='utf8')
                kod, vyshlo = zapusk('proverit', s)
                zh = {'О19': [f'О19 {F}: архив: {NET}'], '': ['словарь в порядке'], 'О04': [f'О04 {F}: '], 'О05': [f'О05 {F}: ']}[zhdu]
                itog(f'О19 {imya}, {gde}', kod, vyshlo, 1 if zhdu else 0, zh)
            v_slovare({}, delo)


def papka_klyucha():
    def delo(s, t):
        net = t / 'net-takoj'
        for k in (['proverit', s], ['vorota', s, '1']):
            itog(f'--repozitorii нет папки, {k[0]}', *zapusk(*k, '--repozitorii', net), 2, [f'нет папки {net}'])
            itog(f'--repozitorii файл, {k[0]}', *zapusk(*k, '--repozitorii', s / R / '0001-realnost.md'), 2, ['нет папки '])
    v_slovare({}, delo)


# schet: страница 10 ← ссылка 7 (атом в архиве) → ждём «проверено» страницы; ссылка у себя - прочерк
def schet(imya, gde, tekst, zhdu, eshche=None, sostav='нет', adres=None, vorota_zhdu=None):
    def delo(s, t):
        a = polozhit_v(gde, tekst, t, s) if tekst else adres
        (s / R / F).write_text(ssylka(a, состав=sostav), encoding='utf8')
        nado = zhdu if isinstance(zhdu, tuple) else (zhdu,)
        est = provereno(s, '0010')
        itog(f'проверено: {imya}, {gde}', 0, est if est and est[0] not in nado else ['ок'], 0, ['ок'])
        if tekst:
            svoya = provereno(s, '0007')
            itog(f'строка ссылки: {imya}, {gde}', 0, ['ок'] if '-' in svoya or '—' in svoya else svoya, 0, ['ок'])
        if vorota_zhdu:
            itog(f'ворота: {imya}, {gde}', *zapusk('vorota', s, '10'), 1, ['наружу нельзя: ' + S1] + vorota_zhdu)
    v_slovare({S1: stranica('0010-stranica', '0007'), **(eshche or {})}, delo)


def v_arhive():
    for gde in (SOBSTV, DRUGOJ, GIT):
        schet('атом проверен', gde, fakt(), '1', vorota_zhdu=[F + ': лежит в архиве'])
        schet('атом - черновик', gde, fakt(статус=CH), '-1')
        schet('экспертиза 0', gde, fakt(экспертиза='0'), '0')
        str7 = atom('0007-fakt', 'факт', **{'статус': f'ручная проверка | 2026-12-25 | П', 'экспертиза': '1', 'состав': '0008'})
        schet('его часть - черновик', gde, str7, '-1', {G: fakt('0008-glubzhe', статус=CH)}, '0008')
        schet('его часть проверена', gde, str7, '1', {G: fakt('0008-glubzhe')}, '0008')
        krug = atom('0007-fakt', 'факт', **{'статус': f'ручная проверка | 2026-12-25 | П', 'экспертиза': '1', 'состав': '0010'})
        schet('круг', gde, krug, ('0', '-1'), sostav='0010')
        # круг виден только из атома в архиве: у ссылки состав «нет»
        schet('круг спрятан в архиве', gde, krug, ('0', '-1'))
        schet('в архиве не тот тип', gde, atom('0007-fakt', 'правило', пример='а', контрпример='б', **{'статус': 'ручная проверка | 2026-12-25 | П', 'экспертиза': '1'}), '0')
    schet('файла нет', DRUGOJ, None, '0', adres=f'ii-komanda | — | {A}')
    schet('репозитория нет', DRUGOJ, None, '0', adres=f'net-takogo | — | {A}')


def znacheniya():
    for v in ('2026-11-18', 'вчера | GLM', '2026-11-18 |', '18.11.2026 | GLM'):
        v_slovare({F: fakt(версия=v)}, lambda s, t: itog(f'версия «{v}»', *zapusk('proverit', s), 1, [f'О05 {F}: поле версия: недопустимое значение']))
    v_slovare({F: fakt(версия='2026-11-18', статус=CH)}, lambda s, t: itog('версия у черновика', *zapusk('proverit', s), 1, [f'О05 {F}']))
    for kod_, bom in (('utf-16-le', ''), ('utf-16-be', ''), ('utf-16', '')):
        def delo(s, t):
            (s / R / F).write_bytes(fakt(описание='СОВАСОВА').encode(kod_))
            itog(f'{kod_}: proverit', *zapusk('proverit', s), 1, [f'О01 {F}: нет блока атом'])
            kod, _ = zapusk('reestr', s)
            itog(f'{kod_}: реестр', kod, [str(provereno(s, '0007'))], 0, ['[]'])
            kod, st = zapusk('najti', s, 'fakt')
            itog(f'{kod_}: найти', kod, [str(any('0007' in x for x in st))], 0, ['False'])
        v_slovare({}, delo)


def nastoyashchij():
    n = time.time()
    itog('настоящий словарь', *zapusk('proverit', 'slovar'), 0, ['словарь в порядке: '])
    itog('не дольше 10 с', 0, [str(time.time() - n < 10)], 0, ['True'])
    itog('настоящий 9074', *zapusk('vorota', 'slovar', 9074), 0, ['наружу можно: 9074-zapolnit-tehkartu.md, мир 0001'])


if __name__ == '__main__':
    miry(), adresa(), papka_klyucha(), v_arhive(), znacheniya(), nastoyashchij()
    print('ИТОГ: не сошлось', len(PLOHO), PLOHO)
    sys.exit(bool(PLOHO))
