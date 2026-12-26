"""proverka.py — проверка блока удивления: девять пар, замки и замок на чтение (Марьям, 18 и 26.12.2026).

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
MESTO = 'blok-udivleniya/proba-osnovaniya.md'  # постоянный файл проб: строки 3 и 5
SLOVA = 'согласен, делаем отдельной строкой'
OB_AVTORE = 'учитель согласится на новый тип'
# замок на чтение: что, прогноз, уверенность, место, слова, принят ли
CHTENIE = [
    ('об авторе с основанием — принят', OB_AVTORE, '1', MESTO + ':3', SLOVA, True),
    ('короткое слово целой цитатой — принят', OB_AVTORE, '1', MESTO + ':5', 'а', True),
    ('«автор» вместо «учитель», основание есть — принят', 'автор согласится', '−1', MESTO + ':3', SLOVA, True),
    ('без места — отказ', OB_AVTORE, '1', '', '', False),
    ('«автор» без места — отказ', 'это решит Автор', '1', '', '', False),
    ('«Учителю» с большой буквы без места — отказ', 'Учителю понравится', '0', '', '', False),
    ('место без слов — отказ', OB_AVTORE, '1', MESTO + ':3', '', False),
    ('чужие слова — отказ', OB_AVTORE, '1', MESTO + ':3', 'никогда не делаем', False),
    ('слова на другой строке — отказ', OB_AVTORE, '1', MESTO + ':5', SLOVA, False),
    ('короткое слово вне цитаты — отказ', OB_AVTORE, '1', MESTO + ':3', 'дел', False),
    ('нет такого файла — отказ', OB_AVTORE, '1', 'net-takogo.md:3', SLOVA, False),
    ('нет такой строки — отказ', OB_AVTORE, '1', MESTO + ':999', SLOVA, False),
    ('место без номера строки — отказ', OB_AVTORE, '1', MESTO, SLOVA, False),
    ('файл вне ii-komanda — отказ', OB_AVTORE, '1', '/etc/passwd:1', 'root:x:0:0:root', False),
    ('перенос строки в словах — отказ', OB_AVTORE, '1', MESTO + ':3', 'согласен,\n- П-001: x', False),
    ('не нашла, уверенность 0 — принят', OB_AVTORE, '0', 'не нашла', 'новый тип', True),
    ('не нашла, уверенность 1 — отказ', OB_AVTORE, '1', 'не нашла', 'новый тип', False),
    ('не нашла, уверенность −1 — отказ', OB_AVTORE, '−1', 'не нашла', 'новый тип', False),
    ('не нашла без слов поиска — отказ', OB_AVTORE, '0', 'не нашла', ' ', False),
    ('не нашла, перенос строки в словах поиска — отказ', OB_AVTORE, '0', 'не нашла', 'тип\n- П-001: x', False),
    ('не об авторе — по-старому', 'выйдет код 0', '1', '', '', True),
    ('«авторизация» — не об авторе', 'авторизация пройдёт', '1', '', '', True),
    ('не об авторе, но с ложным основанием — отказ', 'выйдет код 0', '1', MESTO + ':3', 'никогда не делаем', False)]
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


# zamok_chteniya: каждый случай из CHTENIE — на чистом файле
def zamok_chteniya(papka):
    spisok = []
    for n, (imya, chto, uverennost, gde, slova, prinyat) in enumerate(CHTENIE):
        put = novyj(papka, f'chtenie{n}')
        argumenty = ('проба', chto, uverennost, 'сейчас', 'ответ автора', gde, slova)
        if prinyat:
            u.ozhidat(put, *argumenty)
            verno = ('- П-001: ' in put.read_text(encoding='utf-8')) == bool(gde) and len(u.otkryt(put)[1]) == 1
        else:
            verno = otkazano(put, u.ozhidat, *argumenty)
        spisok.append((imya, verno))
    return spisok


# osnovaniya_posle: основания копятся по порядку, не мешают причинам, после коммита не правятся
def osnovaniya_posle(papka):
    put = novyj(papka, 'osnovaniya')
    zamenit(put, '## Хвост\n', '## Хвост\n- **П-001**: причина первой\n')
    for slova in (SLOVA, 'согласен, делаем'):
        u.ozhidat(put, 'проба', OB_AVTORE, '1', 'сейчас', 'ответ автора', MESTO + ':3', slova)
    konec = put.read_text(encoding='utf-8').splitlines()[-3:]
    spisok = [('два основания по порядку в одном разделе',
               konec == ['## Основания', f'- П-001: {MESTO}:3 «{SLOVA}»', f'- П-002: {MESTO}:3 «согласен, делаем»'])]
    kommit(put)
    u.sverit(put, 'П-001', '−1')
    spisok.append(('причина удивления — не основание', 'причина первой' in u.udivitsya(put)))
    kommit(put)
    zamenit(put, '- П-002: ', '- П-003: ')
    spisok.append(('основание правили — отказ', otkazano(put, u.udivitsya)))
    zamenit(put, '- П-003: ', '- П-002: ')
    zamenit(put, '\n\n## Хвост', '\n| П-003 | 26.12.2026 10:00 | проба | учитель согласится | 1 | с | и | 0 | — |\n\n## Хвост')
    spisok.append(('прогноз об авторе вписан рукой без основания — отказ', otkazano(put, u.udivitsya)))
    kommit(put)
    spisok.append(('старый прогноз об авторе без основания читается', u.udivitsya(put).startswith('П-001')))
    return spisok


# glavnoe: все проверки, печать, код выхода
def glavnoe():
    with tempfile.TemporaryDirectory() as papka:
        spisok = devyat_par(papka) + zamki_fakta(papka) + zamki_pravki(papka) + zamok_chteniya(papka) + osnovaniya_posle(papka)
    for imya, verno in spisok:
        print('да ' if verno else 'НЕТ', imya)
    sovpalo = sum(verno for _, verno in spisok)
    print(f'Сошлось {sovpalo} из {len(spisok)}')
    return 0 if sovpalo == len(spisok) else 1


if __name__ == '__main__':
    sys.exit(glavnoe())
