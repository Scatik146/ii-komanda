"""proverka.py — проверка блока удивления: девять пар и замки (Марьям, 18.12.2026).

Ожидаемая таблица — данные из старта 04-blok-udivleniya.md, а не расчёт программы.
Все записи — во временной папке с git; настоящие прогнозы не трогаются.
Запуск: python3 -I blok-udivleniya/proverka.py; код 0 — всё сошлось, 1 — нет.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import udivlenie as u  # noqa: E402

# Данные.
PARY = [('1', '1', 'сбылось'), ('1', '−1', 'удивление'), ('1', '0', 'ждёт факта'),
        ('−1', '1', 'удивление'), ('−1', '−1', 'сбылось'), ('−1', '0', 'ждёт факта'),
        ('0', '1', '0 получил ответ'), ('0', '−1', '0 получил ответ'), ('0', '0', 'ждёт факта')]
SHAPKA = '# Проба\n\n| № | когда | автор | прогноз | уверенность | срок | источник | факт | когда факт |\n' + '|---' * 9 + '|\n\n## Хвост\n'


# git: команда git во временной папке
def git(papka, *slova):
    subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', *slova], cwd=papka, check=True, capture_output=True)


# kommit: запомнить файл в git
def kommit(put):
    git(put.parent, 'add', '.')
    git(put.parent, 'commit', '-qm', 'проба')


# novyj: чистый файл прогнозов в своей папке с git
def novyj(papka, imya):
    put = Path(papka) / imya / 'prognozy.md'
    put.parent.mkdir()
    put.write_text(SHAPKA, encoding='utf-8')
    git(put.parent, 'init', '-q')
    return put


# prognoz: записать пробный прогноз
def prognoz(put, uverennost='1'):
    return u.ozhidat(put, 'проба', 'выйдет код 0', uverennost, 'сейчас', 'код выхода')


# otkazano: слово отказало, и файл не изменился
def otkazano(put, slovo, *argumenty):
    do = put.read_text(encoding='utf-8')
    otkaz = False
    try:
        slovo(put, *argumenty)
    except u.Otkaz:
        otkaz = True
    return otkaz and put.read_text(encoding='utf-8') == do


# zamenit: правка файла рукой, мимо программы
def zamenit(put, chto, na_chto):
    tekst = put.read_text(encoding='utf-8')
    assert chto in tekst, chto
    put.write_text(tekst.replace(chto, na_chto, 1), encoding='utf-8')


# devyat_par: каждая пара проходит весь путь через файл
def devyat_par(papka):
    put = novyj(papka, 'pary')
    spisok = []
    for uverennost, fakt, zhdem in PARY:
        vyshlo = u.sverit(put, prognoz(put, uverennost), fakt)
        spisok.append((f'пара {uverennost}, {fakt} → {zhdem}', vyshlo == zhdem))
    spisok.append(('udivitsya показал ровно П-002 и П-004',
                   [s[:5] for s in u.udivitsya(put).splitlines() if s.startswith('П-')] == ['П-002', 'П-004']))
    return spisok


# zamki_fakta: время факта, повтор, чужие значения
def zamki_fakta(papka):
    put = novyj(papka, 'fakt')
    nomer = prognoz(put)
    spisok = [('факт раньше прогноза — отказ', otkazano(put, u.sverit, nomer, '1', '01.01.2026 00:00')),
              ('факт из будущего — отказ', otkazano(put, u.sverit, nomer, '1', '01.01.2099 00:00')),
              ('факт «да» — отказ', otkazano(put, u.sverit, nomer, 'да')),
              ('нет такого номера — отказ', otkazano(put, u.sverit, 'П-999', '1')),
              ('уверенность 2 — отказ', otkazano(put, u.ozhidat, 'а', 'б', '2', 'в', 'г')),
              ('пустой источник — отказ', otkazano(put, u.ozhidat, 'а', 'б', '1', 'в', ' '))]
    u.sverit(put, nomer, '1')
    spisok.append(('известный факт не меняется', otkazano(put, u.sverit, nomer, '−1')))
    return spisok


# zamki_pravki: правка рукой после коммита
def zamki_pravki(papka):
    put = novyj(papka, 'pravka')
    prognoz(put)
    kommit(put)
    spisok = [('без правки — не отказ (контрпример замка)', u.udivitsya(put) == 'удивлений нет')]
    zamenit(put, 'выйдет код 0', 'выйдет код 1')
    spisok.append(('прогноз правили — отказ', otkazano(put, u.sverit, 'П-001', '1')))
    zamenit(put, 'выйдет код 1', 'выйдет код 0')
    u.sverit(put, 'П-001', '1')
    kommit(put)
    zamenit(put, '| 1 | сейчас | код выхода | 1 |', '| 1 | сейчас | код выхода | −1 |')
    spisok.append(('известный факт правили — отказ', otkazano(put, u.udivitsya)))
    return spisok


# glavnoe: все проверки, печать, код выхода
def glavnoe():
    with tempfile.TemporaryDirectory() as papka:
        spisok = devyat_par(papka) + zamki_fakta(papka) + zamki_pravki(papka)
    for imya, verno in spisok:
        print('да ' if verno else 'НЕТ', imya)
    sovpalo = sum(verno for _, verno in spisok)
    print(f'Сошлось {sovpalo} из {len(spisok)}')
    return 0 if sovpalo == len(spisok) else 1


if __name__ == '__main__':
    sys.exit(glavnoe())
