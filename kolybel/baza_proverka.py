"""Проверка замка записи: python3 -I kolybel/baza_proverka.py из корня. Всё - во временной папке, настоящая база не меняется. Код 0 - сошлось."""
import os, shutil, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import baza as B, iskat as I

FAJL = 'zhurnal.md'
TEKST = """# Журнал

первая строка абзаца
учитель 26.12: «делаем именно так, друзья»
длинные слова учителя, которые
кончаются на следующей строке
- 26.12 (учитель): «Да.» - вносим
* пункт со звёздочкой, «пробуем вот это, пожалуй»
* второй пункт

<!-- пометка через пустую строку

учитель: «слова внутри длинной пометки»
- и через пункт: «слова второго пункта пометки»
-->
учитель: «слова после длинной пометки»

учитель: «начинаем на одной строке и
  кончаем на второй, а дальше
  идёт третья строка»
"""
# что, имя, слова, строка, должна ли запись пройти
SLUCHAI = [
    ('слова на своей строке',            'проба1', 'делаем именно так, друзья', 4, True),
    ('слова строкой ниже названной',     'проба2', 'делаем именно так, друзья', 3, False),
    ('слова строкой выше названной',     'проба3', 'делаем именно так, друзья', 5, False),
    ('слова с переносом строки в файле', 'проба4', 'длинные слова учителя, которые', 5, True),
    ('короткое целой цитатой',           'проба5', 'Да', 7, True),
    ('короткое - буква внутри слова',    'проба6', 'а', 7, False),
    ('короткое вне кавычек',             'проба7', 'вносим', 7, False),
    ('слов нет',                         'проба8', 'никогда не делаем', 4, False),
    ('пункт со звёздочкой',              'проба9', 'пробуем вот это, пожалуй', 8, True),
    ('слова соседнего пункта',           'проба10', 'пробуем вот это, пожалуй', 9, False),
    ('имя уже есть',                     'проба1', 'делаем именно так, друзья', 4, False),
    ('длинная пометка: за пустой строкой', 'проба13', 'слова внутри длинной пометки', 13, False),
    ('длинная пометка: в пункте списка', 'проба14', 'слова второго пункта пометки', 14, False),
    ('слова после длинной пометки',      'проба15', 'слова после длинной пометки', 16, True),
    ('слова кончаются на следующей строке', 'проба16', 'начинаем на одной строке и кончаем на второй', 18, True),
    ('слова тянутся на третью строку',   'проба17', 'начинаем на одной строке и кончаем на второй, а дальше идёт', 18, False),
    ('кавычка и обратная черта в сути',  'проба11', 'делаем именно так, друзья', 4, True),
]

def zapisal(imya, slova, stroka):
    sut = r"суть с 'кавычкой' и \ чертой" if imya == 'проба11' else 'суть'
    do = B.BAZA.read_text('utf-8')
    try: B.zapisat(I.razrezat, imya, '2026-12-26', sut, slova, f'{FAJL}:{stroka}', 'статус')
    except SystemExit:
        assert B.BAZA.read_text('utf-8') == do, 'отказ, а база изменилась'
        return False
    return B.prochitat(B.BAZA.read_text('utf-8'))['resheniya'][imya][1:3] == (sut, slova)

def obryv():
    """Запись оборвалась на середине: старая база цела."""
    do, pisat = B.BAZA.read_text('utf-8'), Path.write_text
    def napolovinu(self, t, *a, **k): pisat(self, t[:len(t) // 2], *a, **k); raise OSError('обрыв')
    Path.write_text = napolovinu
    try: B.zapisat(I.razrezat, 'проба12', '2026-12-26', 'суть', 'делаем именно так, друзья', f'{FAJL}:4', 'статус')
    except OSError: pass
    finally: Path.write_text = pisat
    return B.BAZA.read_text('utf-8') == do

def chitaet():
    """Верные записи Пролога, которых Питон раньше не понимал (067, Б1, Б2)."""
    t = "зовут('учитель''s', статус).\nзовут('две\\nстроки', статус).\nзовут('черта \\\\ и \\' тут', статус)."
    return [s for s, _ in B.fakty(t, 'зовут', 2)] == ["учитель's", 'две\nстроки', "черта \\ и ' тут"]

def osobye():
    """Имя файла с чертой и кавычкой; перенос строки в другом слове; дубль имени с непростым фактом; слова в пометке."""
    def zap(imya, put, *eshche):
        do = B.BAZA.read_text('utf-8')
        try: B.zapisat(I.razrezat, imya, '2026-12-26', 'суть', 'слова подлиннее, чем надо', put + ':1', 'статус', *eshche)
        except SystemExit: ok = False
        else: ok = B.prochitat(B.BAZA.read_text('utf-8'))['resheniya'][imya][3] == put
        B.BAZA.write_text(do, 'utf-8'); return ok
    for f in ('a\\b.md', "a'b.md", 'c.md'): Path(f).write_text('учитель: «слова подлиннее, чем надо»\n', 'utf-8')
    Path('d.md').write_text('учитель: <!-- «слова подлиннее, чем надо» -->\n', 'utf-8')
    yield 'файл с обратной чертой в имени', zap('особое', 'a\\b.md')
    yield 'файл с кавычкой в имени', zap('особое', "a'b.md")
    yield 'перенос строки в «зовут» - отказ', not zap('особое', 'c.md', 'зовут=х\n% про: у:статус')
    Path('e.md').write_text('учитель: <!-- «слова подлиннее, чем надо»\n', 'utf-8')
    Path('f.md').write_text('учитель: «слова подлиннее,\u00a0чем надо»\n', 'utf-8')
    yield 'пометка не закрыта - отказ', not zap('особое', 'e.md')
    yield 'неразрывный пробел вместо обычного - отказ', not zap('особое', 'f.md')
    yield 'слова только в пометке <!-- --> - отказ', not zap('особое', 'd.md')
    do = B.BAZA.read_text('utf-8')
    B.BAZA.write_text(do.replace('% про: ', "решили( особое , '2026-12-26', 'суть''s', 'а', 'c.md').\n\n% про: ", 1), 'utf-8')
    yield 'дубль имени - отказ', not zap('особое', 'c.md')
    B.BAZA.write_text(do.replace('% про: ', "% пример: решили(особое, '2026-12-26', 'суть', 'а', 'c.md').\n\n% про: ", 1), 'utf-8')
    yield 'имя только в примечании - запись', zap('особое', 'c.md')
    B.BAZA.write_text(do.replace('% про: ', "  % пример: решили(особое, '2026-12-26', 'суть', 'а', 'c.md').\n\n% про: ", 1), 'utf-8')
    yield 'примечание с пробелами впереди - запись', zap('особое', 'c.md')
    yield 'примечание в конце строки - не факт, % в кавычках - факт', B.fakty("зовут('5 % от', а). % зовут(б, в).", 'зовут', 2) == [('5 % от', 'а')]
    # чужая проверка 069 (GLM, 26.12): примечание /* */ и одинокая кавычка вне атома
    lozh = "% решили(особое, '2026-12-26', 'суть', 'а', 'c.md').\n\n"
    for chto, vstavka in (("/* don't */ не прячет %", "/* don't\n*/\n" + lozh), ('строка "it\'s" не прячет %', '"it\'s".\n' + lozh),
                          ('факт в /* */ - не факт', "/* решили(особое, '2026-12-26', 'суть', 'а', 'c.md'). */\n\n")):
        B.BAZA.write_text(do.replace('% про: ', vstavka + '% про: ', 1), 'utf-8')
        yield chto + ' - ссылка на него отказ', not zap('новое', 'c.md', 'уточняет=особое')
        yield chto + ' - запись', zap('особое', 'c.md')
    yield 'незакрытое /* - до конца файла; /* в кавычках - знаки', B.fakty("зовут('/* а', б).\n/* зовут(в, г).", 'зовут', 2) == [('/* а', 'б')]
    B.BAZA.write_text(do, 'utf-8')
    with tempfile.TemporaryDirectory() as t:   # место вне репозитория (069, находка 3.3; автор 26.12 22:25)
        slova = Path('c.md').read_text('utf-8'); snaruzhi = Path(t) / 'g.md'; snaruzhi.write_text(slova, 'utf-8')
        Path('kod.py').write_text(slova, 'utf-8'); Path('ssylka.md').symlink_to(snaruzhi)
        Path('papka').mkdir(); Path('papka/h.md').write_text(slova, 'utf-8')
        for chto, put in (('выше корня', os.path.relpath(snaruzhi)), ('полный путь', str(Path('c.md').resolve())), ('с ./ впереди', './c.md'),
                          ('не .md', 'kod.py'), ('ссылка наружу', 'ssylka.md')):
            yield f'место: {chto} - отказ', not zap('особое', put)
        yield 'место: папка внутри репозитория - запись', zap('особое', 'papka/h.md')
    yield 'пустое лишнее поле - отказ, а не падение', not zap('особое', 'c.md', '')
    cherta = 'текст\n---\nучитель: «слова подлиннее, чем надо»\n'
    yield 'черта --- в абзаце не сдвигает строки', [(n, t) for _, n, _, t in I.razrezat('ч', cherta)] == [(1, 'текст'), (3, cherta.split('\n')[2])]
    B.BAZA.write_text(do, 'utf-8')

def glavnoe():
    baza = B.BAZA.resolve(); bylo = len(B.prochitat(baza.read_text('utf-8'))['resheniya'])
    with tempfile.TemporaryDirectory() as t:
        kuda = B.KUDA.resolve(); os.chdir(t); Path('kolybel').mkdir(); shutil.copy(baza, B.BAZA); shutil.copy(kuda, B.KUDA); Path(FAJL).write_text(TEKST, 'utf-8')
        itog = [(chto, zapisal(i, s, n) == nado) for chto, i, s, n, nado in SLUCHAI]
        itog += [('читает кавычки и переносы как Пролог', chitaet()), *osobye()]
        itog += [('обрыв записи: база цела', obryv()),
                 ('старые решения целы', len(B.prochitat(B.BAZA.read_text('utf-8'))['resheniya']) == bylo + sum(x[4] for x in SLUCHAI))]
        os.chdir(baza.parent)
    for chto, da in itog: print('да ' if da else 'НЕТ', chto)
    return 0 if all(da for _, da in itog) else 1

if __name__ == '__main__': sys.exit(glavnoe())
