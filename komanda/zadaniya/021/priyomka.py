"""Приёмка 021: свои пробы против чужой программы. Из корня ii-komanda:
python3 -I komanda/zadaniya/021/priyomka.py <slovar.py исполнителя>"""
import importlib.util
import itertools
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


# vzyat: модуль по пути
def vzyat(imya, put):
    opis = importlib.util.spec_from_file_location(imya, put)
    modul = importlib.util.module_from_spec(opis)
    opis.loader.exec_module(modul)
    return modul


IH = Path(sys.argv[1]).resolve()
sverka, slovar = vzyat('sverka', 'forto-prolog/sverka-yazyk.py'), vzyat('slovar_ih', IH)
KAND = '0001-realnost/kandidaty/'


# zapusk: их программа отдельным процессом → код и строки
def zapusk(*argumenty):
    r = subprocess.run([sys.executable, '-X', 'utf8', str(IH), *map(str, argumenty)], capture_output=True, text=True)
    return r.returncode, r.stdout.strip().split('\n'), r.stderr[-200:]


# kody: коды ошибок из строк
def kody(stroki):
    return [s[:3] for s in stroki if re.match(r'О\d\d', s)]


# chuzhie: мои 28 проб, каждая - в маленьком словаре с мирами
def chuzhie():
    ploho = []
    for imya, blok, zhdu in sverka.PROBY:
        with tempfile.TemporaryDirectory() as t:
            koren = Path(t) / 'slovar'
            for mir in Path('slovar').rglob('000[123]-*.md'):
                cel = koren / mir.relative_to('slovar')
                cel.parent.mkdir(parents=True, exist_ok=True)
                cel.write_text(re.sub(r'(?m)^состав: .*$', 'состав: нет', mir.read_text(encoding='utf8')), encoding='utf8')
            ident = re.search(r'id: (\S+)', blok)[1]
            nuzhny = set(re.findall(r'\d+', (re.search(r'(?m)^состав: (.*)$', blok) or [0, ''])[1]))
            (koren / KAND).mkdir(exist_ok=True)
            (koren / KAND / f'{ident}.md').write_text(f'# {ident}\n\n```атом\n{blok.strip()}\n```\n', encoding='utf8')
            vyshlo = [k for k in kody(zapusk('proverit', koren)[1]) if not (k == 'О09' and nuzhny)]
        if vyshlo != ([zhdu] if zhdu else []):
            ploho.append((imya, zhdu or 'чисто', vyshlo))
    return ploho


# moyo: «проверено» одного атома - мой счёт по постановке § 6 (Р54, Р75, Р77, Р84, Р87), отдельно от их кода
def moyo(sila, data, kto, eksp, srok, avtor, segodnya):
    if sila == 'черновик':
        return -1
    if srok and (srok == 'неизвестен' or srok > segodnya):
        return 0
    if eksp == '0':  # автор не решил - раньше вопроса, дошла ли проверка (Р54, Р77)
        return 0
    if srok and data < srok:
        return -1
    return 1 if eksp == '-1' or (sila == 'ручная проверка' and kto != avtor) else -1


# provereno: все сочетания - их счёт против моего
def provereno():
    ploho = []
    for sila, data, kto, eksp, srok, seg in itertools.product(
            ['черновик', 'автопроверка', 'ручная проверка'], ['2026-12-26', '2026-12-28', '2026-12-30'], ['учитель', 'Марьям'],
            ['-1', '0', '1'], ['', 'неизвестен', '2026-12-28', '2026-12-31'], ['2026-12-27', '2026-12-28', '2026-12-31']):
        k = {'id': '9999-x', 'тип': 'правило', 'статус': f'{sila} | {data} | {kto}', 'экспертиза': eksp, 'автор': 'учитель', 'состав': 'нет'}
        k.update({'срок': srok} if srok else {})
        ih, my = slovar.schitat_provereno(k, seg), moyo(sila, data, kto, eksp, srok, 'учитель', seg)
        ploho += [(k['статус'], eksp, srok, seg, 'их', ih, 'моё', my)] if ih != my else []
    return ploho


# (имя, файл по началу, было, стало, код)
PORCHA = [
    ('два блока', '9080-', '\n```\n', '\n```\n\n```атом\nid: 1\n```\n', 'О01'), ('нет блока', '9080-', '```атом', '```', 'О01'),
    ('id не тот', '9080-', 'id: 9080-', 'id: 9079-', 'О02'), ('нет описания', '9111-', '\nописание: ', '\nописания: ', None),
    ('старое поле', '9224-', '\nсостав: ', '\nкритичный: -1\nсостав: ', 'О04'), ('поле дважды', '9224-', '\nвход: ', '\nвход: нет\nвход: ', 'О04'),
    ('вид у кода', '9224-', '\nтип: код\n', '\nтип: код\nвид: графа\n', 'О04'), ('старый тип', '9111-', 'тип: элемент формы', 'тип: сборка', 'О05'),
    ('обязательно 2', '9042-', 'обязательно: 1', 'обязательно: 2', 'О05'), ('истинность 2', '9080-', '0001 = 0', '0001 = 2', 'О05'),
    ('правило без истинности', '9080-', 'истинность: 0001 = 0', 'истинность: —', 'О06'), ('код с истинностью', '9224-', 'истинность: —', 'истинность: 0001 = 1', 'О06'),
    ('мира нет', '9080-', '0001 = 0', '0099 = 0', 'О07'), ('миром назван факт', '9080-', '0001 = 0', '9020 = 0', 'О07'),
    ('части нет', '9224-', 'состав: 9169', 'состав: 99999', 'О09'), ('круг из двух', '10365-', 'состав: 10312', 'состав: 10312, 10366', 'О10'),
    ('сам в себе', '9224-', 'состав: 9169', 'состав: 9224', 'О10'), ('статус словом', '9080-', 'статус: черновик |', 'статус: готово |', 'О11'),
    ('дата статуса', '9224-', 'статус: черновик | 2026-12-26', 'статус: черновик | 2026-12-01', 'О15'),
    ('источник словом нет', '9080-', 'источник: [А]', 'источник: нет [А]', 'О05'), ('код, источник без пометки', '9224-', 'источник: [А] ', 'источник: ', 'О05'),
    ('старая О', '9111-', 'источник: [А]', 'источник: [О]', 'О05'), ('часть приватная', '9169-', '\nсостав: ', '\nдоступ: приватное\nсостав: ', 'О14')]


# isportit: одна порча в копии настоящего словаря, потом вернуть как было
def isportit(koren, nachalo, bylo, stalo):
    fajl = next(koren.rglob(nachalo + '*.md'))
    tekst = fajl.read_text(encoding='utf8')
    if bylo not in tekst:
        return None
    fajl.write_text(tekst.replace(bylo, stalo, 1), encoding='utf8')
    kod, stroki, _ = zapusk('proverit', koren)
    fajl.write_text(tekst, encoding='utf8')
    return kod, stroki


# porcha: список того, что вышло не так, как ждали
def porcha(koren):
    for imya, nachalo, bylo, stalo, zhdu in PORCHA:
        vyshlo = isportit(koren, nachalo, bylo, stalo)
        k = kody(vyshlo[1]) if vyshlo else 'НЕ ИСПОРТИЛА'
        horosho = vyshlo and vyshlo[0] == 1 and (set(k) == {zhdu} if zhdu else set(k) == {'О04'})
        print('  ок ' if horosho else '  НЕТ', imya, '| ждали', zhdu or 'О04', '| вышло', len(k), k[:4], vyshlo and vyshlo[1][0][:110])


# chuzhaya_kodirovka: файл в Windows-1251 рядом с другой ошибкой - обе строки видны, ничего не падает
def chuzhaya_kodirovka(koren):
    fajl, vtoroj = next(koren.rglob('9111-*.md')), next(koren.rglob('9224-*.md'))
    bylo, bylo2 = fajl.read_bytes(), vtoroj.read_bytes()
    fajl.write_bytes(bylo.decode('utf8').encode('cp1251', 'replace'))
    vtoroj.write_bytes(bylo2.replace('состав: 9169'.encode(), 'состав: 99999'.encode()))
    vyshlo = [zapusk('proverit', koren), zapusk('reestr', koren), zapusk('najti', koren, 'подсказка')]
    fajl.write_bytes(bylo), vtoroj.write_bytes(bylo2)
    horosho = sorted(kody(vyshlo[0][1])) == ['О01', 'О09'] and [v[0] for v in vyshlo] == [1, 0, 0] and not any(v[2] for v in vyshlo)
    print('  ок ' if horosho else '  НЕТ', 'Windows-1251 | коды', kody(vyshlo[0][1]), '| коды возврата', [v[0] for v in vyshlo])


if __name__ == '__main__':
    print('мои 28 проб, расхождения:', chuzhie() or 'нет')
    print('«проверено», расхождения:', provereno() or 'нет')
    with tempfile.TemporaryDirectory() as t:
        kopiya = Path(t) / 'slovar'
        shutil.copytree('slovar', kopiya)
        porcha(kopiya)
        chuzhaya_kodirovka(kopiya)
        print('после порчи и возврата:', zapusk('proverit', kopiya)[:2])
