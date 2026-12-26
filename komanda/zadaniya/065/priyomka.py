"""Приёмка 065: свои пробы ворот и О19 против программы исполнителя. Из корня ii-komanda:
python3 -I komanda/zadaniya/065/priyomka.py <slovar.py исполнителя>"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

IH = Path(sys.argv[1]).resolve()
DATA, R = '2026-12-26', '0001-realnost/'
VCHERA = '2026-12-25'
PLOHO = []


# zapusk: их программа отдельным процессом → код и вывод; ключ --data один на всех
def zapusk(*a):
    r = subprocess.run([sys.executable, '-X', 'utf8', str(IH), *map(str, a), '--data', DATA], capture_output=True, text=True, timeout=60)
    return r.returncode, (r.stdout + ('\nОШИБКА ПИТОНА ' + r.stderr[-300:] if r.stderr else '')).strip().split('\n')


# atom: текст карточки; pole=None убирает поле
def atom(ident, tip, **p):
    polya = {'id': ident, 'тип': tip, 'тема': 'проба', 'описание': 'проба', 'назначение': 'проба', 'вход': 'нет', 'выход': 'нет',
             'изменяет': 'нет', 'истинность': '0001 = 1', 'источник': '[П] учебник', 'лицензия': 'неизвестно',
             'статус': f'автопроверка | {VCHERA} | Проверяющий', 'версия': f'{VCHERA} | Марьям', 'автор': 'Марьям', 'экспертиза': '0', 'состав': 'нет'}
    polya.update(p)
    hvost = ''.join(f'{k}: {v}\n' for k, v in polya.items() if v is not None)
    st = [s.strip() for s in polya['статус'].split('|')]
    return f'# {ident}\n\n```атом\n{hvost}история:\n- {st[1]} | {st[2]} | проба\n```\n'


RUCH = {'статус': f'ручная проверка | {VCHERA} | Проверяющий', 'экспертиза': '1'}
STR = {'истинность': '—', 'экспертиза': '-1', 'источник': '[А]'}


def fakt(ident='0007-fakt', **p):
    return atom(ident, 'факт', **{**RUCH, **p})


def stranica(ident, sostav, **p):
    return atom(ident, 'страница HTML', **{**STR, 'состав': sostav, **p})


def ssylka(arhiv, **p):
    polya = {'id': '0007-fakt', 'тип': 'факт', 'тема': 'проба', 'описание': 'п', 'назначение': 'п', 'вход': 'нет', 'выход': 'нет',
             'изменяет': 'нет', 'состав': 'нет', 'архив': arhiv, **p}
    return '```атом\n' + ''.join(f'{k}: {v}\n' for k, v in polya.items()) + '```\n'


# postroit: словарь <koren>/ii-komanda/slovar с двумя мирами и файлами пробы
def postroit(koren, fajly):
    s = Path(koren) / 'ii-komanda' / 'slovar'
    mir = {'пример': 'а', 'контрпример': 'б', **RUCH}
    vse = {R + '0001-realnost.md': atom('0001-realnost', 'описание мира', **mir),
           R + '0002-mir/0002-mir.md': atom('0002-mir', 'описание мира', **{**mir, 'истинность': '0001 = -1'})}
    vse.update(fajly)
    for put, tekst in vse.items():
        f = s / put
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(tekst, encoding='utf8')
    return s


# itog: сверить код и строки препятствий (список кусков, по одному на строку, по порядку)
def itog(imya, kod, stroki, zhdu_kod, zhdu):
    ok = kod == zhdu_kod and len(stroki) == len(zhdu) and all(z in s for z, s in zip(zhdu, stroki))
    print('  ок ' if ok else '  НЕТ', imya, '' if ok else f'| ждала {zhdu_kod} {zhdu} | вышло {kod} {stroki[:5]}')
    if not ok:
        PLOHO.append(imya)


def vorota(imya, fajly, nomer, zhdu, mir=None, kod=None):
    with tempfile.TemporaryDirectory() as t:
        s = postroit(t, {R + k: v for k, v in fajly.items()})
        k, st = zapusk('vorota', s, nomer, *([mir] if mir else []))
    m = '%04d' % int(mir or 1)
    if not zhdu:
        itog(imya, k, st, 0, [f'наружу можно: {[f for f in fajly if f.split("/")[-1].startswith("%04d" % int(nomer))][0].split("/")[-1]}, мир {m}'])
    elif kod == 2:
        itog(imya, k, st, 2, zhdu)
    else:
        itog(imya, k, st, 1, [f'наружу нельзя: '] + zhdu)


def git(repo, *a):
    return subprocess.run(['git', '-C', str(repo), '-c', 'user.name=p', '-c', 'user.email=p@p', *a], capture_output=True, text=True, check=True).stdout.strip()


F, S1, S2 = '0007-fakt.md', '0010-stranica.md', '0011-blok.md'
CH = f'черновик | {VCHERA} | Марьям'


def proby_vorot():
    vorota('хороший факт', {F: fakt()}, 7, [])
    vorota('номер с нулями', {F: fakt()}, '0007', [])
    vorota('черновик', {F: fakt(статус=CH)}, 7, [F + ': проверено -1'])
    vorota('экспертиза 0', {F: fakt(экспертиза='0')}, 7, [F + ': проверено 0'])
    vorota('сам себя', {F: fakt(статус=f'ручная проверка | {VCHERA} | Марьям')}, 7, [F + ': проверено -1'])
    vorota('годен до вчера', {F: fakt(**{'годен до': VCHERA})}, 7, [F + ': истинность 0 в мире 0001'])
    vorota('годен до сегодня', {F: fakt(**{'годен до': DATA})}, 7, [])
    vorota('без источника', {F: fakt(источник=None)}, 7, ['О16 ' + F])
    vorota('истинность 0', {F: fakt(истинность='0001 = 0', экспертиза='-1', статус=f'автопроверка | {VCHERA} | П')}, 7, [F + ': истинность 0 в мире 0001'])
    vorota('две причины', {F: fakt(истинность='0001 = 0', статус=CH)}, 7, [F + ': истинность 0 в мире 0001', F + ': проверено -1'])
    vorota('записан в мире 2, мир не назван', {'0002-mir/' + F: fakt(истинность='0002 = 1')}, 7, [F + ': в мире 0001 записи нет'])
    vorota('он же, мир 2', {'0002-mir/' + F: fakt(истинность='0002 = 1')}, 7, [], mir=2)
    vorota('наследование: лежит в 1, спрошен 2', {F: fakt()}, 7, [], mir=2)
    d = fakt(истинность='0001 = 1, 0002 = -1')
    vorota('два мира, 1', {F: d}, 7, [], mir=1)
    vorota('два мира, 2', {F: d}, 7, [F + ': истинность -1 в мире 0002'], mir=2)
    vorota('два мира, 1, лежит в папке мира 2', {'0002-mir/' + F: d}, 7, [], mir=1)
    vorota('страница, всё хорошо', {F: fakt(), S1: stranica('0010-stranica', '0007')}, 10, [])
    gl = {F: fakt(статус=CH), S2: stranica('0011-blok', '0007'), S1: stranica('0010-stranica', '0011')}
    vorota('часть части - черновик', gl, 10, [F + ': проверено -1'])
    dva = {**gl, '0012-blok.md': stranica('0012-blok', '0007'), S1: stranica('0010-stranica', '0011, 0012')}
    vorota('черновик в двух частях', dva, 10, [F + ': проверено -1'])
    vorota('части нет', {S1: stranica('0010-stranica', '0777')}, 10, ['О09 ' + S1])
    vorota('круг', {S1: stranica('0010-stranica', '0011'), S2: stranica('0011-blok', '0010')}, 10, ['О10 ' + S1])
    vorota('сам в себе', {S1: stranica('0010-stranica', '0010')}, 10, ['О10 ' + S1])
    vorota('приватный', {F: fakt(доступ='приватное')}, 7, [F + ': доступ приватное'])
    vorota('обезличенный', {F: fakt(доступ='обезличенное')}, 7, [])
    vorota('приватны оба', {F: fakt(доступ='приватное'), S1: stranica('0010-stranica', '0007', доступ='приватное')}, 10,
           [F + ': доступ приватное', S1 + ': доступ приватное'])
    vorota('приватна часть', {F: fakt(доступ='приватное'), S1: stranica('0010-stranica', '0007')}, 10, [F + ': доступ приватное', 'О14 ' + S1])
    vorota('приватна папка biblioteka', {'../biblioteka/' + F: fakt()}, 7, [F + ': доступ приватное'])
    vorota('атома нет', {F: fakt()}, 7777, ['атома 7777 нет'], kod=2)
    vorota('мира нет', {F: fakt()}, 7, ['мира 0099 нет'], mir=99, kod=2)
    cep = {f'{n:04d}-z.md': stranica(f'{n:04d}-z', f'{n + 1:04d}') for n in range(3000, 5500)}
    cep['5500-z.md'] = stranica('5500-z', 'нет')
    vorota('цепочка 2500', cep, 3000, [])


# o19: ссылка + что лежит вокруг → ждём строку О19 или чисто
def o19(imya, arhiv, zhdu, sdelat=None, klyuchi=None, atom_v=None):
    with tempfile.TemporaryDirectory() as t:
        s = postroit(t, {})
        a = arhiv
        if sdelat:
            a = sdelat(Path(t), s) or arhiv
        (s / R / F).write_text(ssylka(a), encoding='utf8')
        kod, st = zapusk('proverit', s, *(klyuchi(Path(t)) if klyuchi else []))
        itog(imya, kod, st, 1 if zhdu else 0, ['О19 ' + F + ': архив: ' + zhdu] if zhdu else ['словарь в порядке'])


def polozhit(tekst, put='slovar/arhiv/' + F):
    def f(t, s):
        c = t / 'ii-komanda' / put
        c.parent.mkdir(parents=True, exist_ok=True)
        c.write_text(tekst, encoding='utf8')
    return f


def v_git(udalit=True, put='arhiv/' + F, kommit=None):
    def f(t, s):
        repo = t / 'ii-komanda'
        polozhit(fakt(), put)(t, s)
        git(repo, 'init', '-q'), git(repo, 'add', '-A'), git(repo, 'commit', '-qm', 'p')
        k = kommit or git(repo, 'rev-parse', '--short', 'HEAD')
        if udalit:
            (repo / put).unlink()
        return f'ii-komanda | {k} | {put}'
    return f


def chuzhoj_git(t, s):
    git(t, 'init', '-q')
    polozhit(fakt(), 'arhiv/' + F)(t, s)
    git(t, 'add', '-A'), git(t, 'commit', '-qm', 'p')
    return f'ii-komanda | {git(t, "rev-parse", "HEAD")} | arhiv/{F}'


NET, ADR = 'атома по адресу нет', 'адрес не открывается'
D = f'ii-komanda | — | slovar/arhiv/{F}'


def proby_o19():
    o19('архив на месте', D, '', polozhit(fakt()))
    o19('файла нет', D, NET)
    # вне slovar/: иначе испорченный файл архива сам - карточка, и о нём скажет ещё О02
    o19('другой id', f'ii-komanda | — | arhiv/{F}', NET, polozhit(fakt('0008-drugoj'), 'arhiv/' + F))
    o19('снова ссылка', f'ii-komanda | — | arhiv/{F}', NET, polozhit(ssylka(D), 'arhiv/' + F))
    o19('два блока атом', f'ii-komanda | — | arhiv/{F}', NET, polozhit(fakt() + fakt(), 'arhiv/' + F))
    o19('путь ../ на настоящий файл', f'ii-komanda | — | ../chuzhoe/{F}', NET, polozhit(fakt(), '../chuzhoe/' + F))
    o19('путь абсолютный', '-', NET, lambda t, s: (polozhit(fakt(), '../chuzhoe/' + F)(t, s), f'ii-komanda | — | {t}/chuzhoe/{F}')[1])
    o19('путь - папка', 'ii-komanda | — | slovar', NET)
    o19('нет репозитория', f'net-takogo | — | {F}', ADR)
    o19('репозиторий ..', f'.. | — | x/{F}', ADR)
    o19('коммит netseta', '-', ADR, v_git(kommit='netseta'))
    o19('коммит main', '-', ADR, v_git(kommit='main'))
    o19('коммита нет', '-', ADR, v_git(kommit='deadbeef'))
    o19('настоящий коммит, файл удалён', '-', '', v_git())
    o19('коммит есть, файла в нём нет', '-', NET, lambda t, s: v_git()(t, s).replace('arhiv/', 'drugoe/'))
    o19('git выше, у репозитория своего нет', '-', ADR, chuzhoj_git)
    o19('--repozitorii: другая папка', f'drugoj | — | a/{F}', '',
        lambda t, s: polozhit(fakt(), f'../gde/drugoj/a/{F}')(t, s), klyuchi=lambda t: ['--repozitorii', t / 'gde'])
    o19('без ключа та же ссылка', f'drugoj | — | a/{F}', ADR, lambda t, s: polozhit(fakt(), f'../gde/drugoj/a/{F}')(t, s))
    with tempfile.TemporaryDirectory() as t:
        s = postroit(t, {R + S1: stranica('0010-stranica', '0007'), R + F: ssylka(D)})
        polozhit(fakt())(Path(t), s)
        kod, st = zapusk('vorota', s, 10)
        itog('ворота: часть в архиве', kod, st, 1, ['наружу нельзя: ' + S1, F + ': лежит в архиве'])


def nastoyashchij():
    kod, st = zapusk('proverit', 'slovar')
    itog('настоящий словарь', kod, st, 0, ['словарь в порядке: 2994 атомов'])
    kod, st = zapusk('vorota', 'slovar', 9074)
    itog('настоящий 9074', kod, st, 0, ['наружу можно: 9074-zapolnit-tehkartu.md, мир 0001'])


if __name__ == '__main__':
    print('ворота'), proby_vorot()
    print('О19'), proby_o19()
    print('настоящий словарь'), nastoyashchij()
    print('ИТОГ: не сошлось', len(PLOHO), PLOHO)
    sys.exit(bool(PLOHO))
