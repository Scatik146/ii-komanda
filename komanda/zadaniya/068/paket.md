# Задание 068: проверь замок на чтение и три исправления

Ты проверяющий. Код и пробы писала Марьям (Claude). Правило команды: автор и проверяющий - разные. Всё нужное лежит в этом файле. Код не переписывай: нужны находки, исправляет автор кода.

## Часть 1. Замок на чтение (новое) - `udivlenie.py`, `proverka.py`

Марьям записывает прогнозы в таблицу. Прогноз об авторе проекта («учитель согласится...») она часто ставила, не прочитав его прежних решений. Теперь программа принимает такой прогноз только с основанием.

1. В прогнозе есть «учител» или слово «автор» (автор, автора, автору, автором, авторе) - нужны место `файл:строка` и дословные слова. Слов на этой строке нет - отказ.
2. Слова короче 12 знаков - только целой цитатой в «».
3. Прежнего решения нет - «не нашла» и слова поиска; уверенность тогда только 0.
4. Файл - только внутри репозитория.
5. Любой отказ не меняет файл прогнозов.
6. Основание пишется строкой `- П-NNN: ...` в раздел «Основания»; после коммита не правится.
7. Прогноз об авторе, вписанный рукой без основания, - отказ, пока он не в коммите.
8. Прогноз не об авторе и старые записи работают как раньше.

## Часть 2. Три исправления `baza.py`, которых никто чужой не проверял

1. Пометка `<!-- -->` длиннее одной записи: слова внутри неё не принимаются; незакрытая - до конца файла.
2. Имя решения в строке-примечании `%` - не дубль.
3. Слова могут закончиться на следующей строке: один перенос равен одному пробелу; третья строка - отказ. То же в `resheniya_proverka.cjs`.

## Вопросы

- **А.** Как записать прогноз об авторе без основания или с ложным? Дай вход.
- **Б.** Какой верный прогноз или верное решение получит отказ?
- **В.** Какую поломку не увидят пробы?
- **Г.** Закрывает ли каждое из трёх исправлений свою ошибку?

**Уже знаем:** прочитана только цитата, а не весь раздел; «Сергей согласится», «он выберет»; на строке могут быть слова не автора; «не нашла», хотя не искала; лишнее срабатывание на «страница откроется у учителя»; прогноз, вписанный рукой и сразу ушедший в коммит.

## Как отвечать

Каждая находка отдельно, важные первыми: строка кода дословно; точный вход; что ждём и что выйдет; дорого или дёшево; уверенность 1 (проследил или запустил) или 0 (подозреваю). Запускал - вставь вывод как есть, не запускал - так и напиши. Не нашёл - «не нашёл» и что именно смотрел. Не придумывай находки ради числа, о стиле не пиши.

---

## Файл `blok-udivleniya/udivlenie.py`

~~~~python
"""udivlenie.py — блок удивления: три слова ozhidat, sverit, udivitsya (Марьям, 18.12.2026).

Форма записи — komanda/chernoviki/blok-udivleniya-forma.md (принята учителем 18.12 20:40).
Итог не хранится: его считает слово «экв» ядра yadro-trit/trit.py из уверенности и факта.
Замки: время прогноза ставят часы; факт раньше прогноза — отказ; известный факт не меняется;
правка прогноза или известного факта мимо программы (сверка с последним коммитом) — отказ.
Замок на чтение (автор 26.12.2026): прогноз об авторе — только с основанием: место и дословные слова
в ii-komanda. Прежнего решения не нашла — «не нашла» и слова поиска, уверенность тогда только 0.
Запуск:
  python3 -I udivlenie.py ФАЙЛ ozhidat АВТОР ПРОГНОЗ УВЕРЕННОСТЬ СРОК ИСТОЧНИК [ФАЙЛ:СТРОКА СЛОВА | "не нашла" СЛОВА_ПОИСКА]
  python3 -I udivlenie.py ФАЙЛ sverit НОМЕР ФАКТ [КОГДА_ФАКТ]
  python3 -I udivlenie.py ФАЙЛ udivitsya
Код выхода: 0 — сделано, 1 — отказ (файл не изменён).
"""
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'yadro-trit'))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'kolybel'))
import baza  # noqa: E402
import iskat  # noqa: E402
import trit  # noqa: E402

# Данные.
POLYA = ['номер', 'когда', 'автор', 'прогноз', 'уверенность', 'срок', 'источник', 'факт', 'когда_факт']
PROGNOZ = POLYA[:7]
TRIT_IZ_TEKSTA = {'1': trit.ДА, '0': trit.НЕ_ЗНАЮ, '-1': trit.НЕТ, '−1': trit.НЕТ}
TEKST_TRITA = {trit.ДА: '1', trit.НЕ_ЗНАЮ: '0', trit.НЕТ: '−1'}
ITOGI = {trit.ДА: 'сбылось', trit.НЕТ: 'удивление', trit.НЕ_ЗНАЮ: '0 получил ответ'}
CHASY = '%d.%m.%Y %H:%M'
GOD_STARYH = '2026'  # записи П-001…П-005 — без года, все сделаны в 2026

KOREN = Path(__file__).resolve().parent.parent  # места оснований — от корня ii-komanda
OB_AVTORE = r'учител|\bавтор(?:а|у|ом|е)?\b'  # «автор» целым словом: «авторизация» — не о нём
NE_NASHLA = 'не нашла'
RAZDEL = '## Основания'


# Otkaz: замок сработал, файл не меняем
class Otkaz(Exception):
    pass


# zamok: условие не выполнено — отказ с причиной
def zamok(verno, prichina):
    if not verno:
        raise Otkaz(prichina)


# === Нижний слой: трит, время, строка ===
# chitat_trit: «1», «0», «-1» или «−1» → трит
def chitat_trit(tekst):
    zamok(tekst in TRIT_IZ_TEKSTA, f'«{tekst}» — не 1, 0 или −1')
    return TRIT_IZ_TEKSTA[tekst]


# seychas: московское время без секунд
def seychas():
    return datetime.now(ZoneInfo('Europe/Moscow')).replace(tzinfo=None, second=0, microsecond=0)


# chitat_vremya: «18.12.2026 20:25» или старое «18.12 20:25» → время
def chitat_vremya(tekst):
    polnoe = re.sub(r'^(\d\d\.\d\d) ', rf'\1.{GOD_STARYH} ', tekst)
    try:
        vremya = datetime.strptime(polnoe, CHASY)
    except ValueError:
        raise Otkaz(f'«{tekst}» — не время вида 18.12.2026 20:25')
    return vremya


# v_zapis: строка таблицы → запись по полям
def v_zapis(stroka):
    yachejki = [y.strip() for y in re.split(r'(?<!\\)\|', stroka.strip()[1:-1])]
    zamok(len(yachejki) == len(POLYA), f'ячеек {len(yachejki)}, а не {len(POLYA)}: {stroka[:60]}')
    return dict(zip(POLYA, yachejki))


# v_stroku: запись → строка таблицы
def v_stroku(zapis):
    return '| ' + ' | '.join(zapis[p] for p in POLYA) + ' |'


# ob_avtore: прогноз называет автора?  да: «учитель согласится»; нет: «авторизация пройдёт»
def ob_avtore(prognoz):
    return bool(re.search(OB_AVTORE, prognoz, re.I))


# === Средний слой: файл, замки, итог ===
# zapisi: все прогнозы текста: номер → запись; номер дважды — отказ
def zapisi(tekst):
    vse = {}
    for stroka in tekst.splitlines():
        if re.match(r'\|\s*П-\d+', stroka):
            zapis = v_zapis(stroka)
            zamok(zapis['номер'] not in vse, f"номер {zapis['номер']} встретился дважды")
            vse[zapis['номер']] = zapis
    return vse


# osnovaniya: строки «- П-NNN: …» текста: номер → строка; номер дважды — отказ
def osnovaniya(tekst):
    vse = {}
    for stroka in tekst.splitlines():
        najdeno = re.match(r'- (П-\d+): ', stroka)
        if najdeno:
            zamok(najdeno[1] not in vse, f'{najdeno[1]}: два основания')
            vse[najdeno[1]] = stroka
    return vse


# slova_na_meste: слова стоят на названной строке файла ii-komanda, иначе отказ (проверка — из baza.py)
def slova_na_meste(gde, slova):
    mesto = re.fullmatch(r'(.+):(\d+)', gde)
    zamok(mesto, f'«{gde}» — не место вида файл:строка')
    put = (KOREN / mesto[1]).resolve()
    zamok(put.is_relative_to(KOREN), f'{gde} — не в ii-komanda')
    try:
        zapis, nomer = baza.zapis_na_stroke(iskat.razrezat, str(put), int(mesto[2]))
    except (SystemExit, ValueError) as beda:
        raise Otkaz(f'основание: {beda}')
    zamok(baza.slova_na_stroke(slova, zapis, nomer), f'слов «{slova}» нет на {gde} (короткие — целой цитатой в «»)')


# osnovanie: проверить основание; ответ — текст для раздела, у прогноза не об авторе может быть пустым
def osnovanie(prognoz, uverennost, gde, slova):
    otvet = ''
    if gde or slova or ob_avtore(prognoz):
        zamok(gde.strip() and slova.strip(), 'прогноз об авторе — с местом и его словами или «не нашла» и слова поиска')
        zamok((gde + slova).isprintable(), 'основание: перенос строки или невидимый знак')
        if gde == NE_NASHLA:
            zamok(chitat_trit(uverennost) == trit.НЕ_ЗНАЮ, 'прежнего решения не нашла — уверенность только 0')
            otvet = f'{NE_NASHLA}, искала «{slova}»'
        else:
            slova_na_meste(gde, slova)
            otvet = f'{gde} «{slova}»'
    return otvet


# zakommicheno: текст файла в последнем коммите; коммита с файлом нет — пусто
def zakommicheno(put):
    otvet = subprocess.run(['git', 'show', f'HEAD:./{put.name}'], cwd=put.parent,
                           capture_output=True, text=True, encoding='utf-8')
    return otvet.stdout if otvet.returncode == 0 else ''


# ne_pravili: прогнозы и известные факты те же, что в последнем коммите
def ne_pravili(bylo, stalo):
    for nomer, staraya in bylo.items():
        izvesten = chitat_trit(staraya['факт']) != trit.НЕ_ЗНАЮ
        polya = POLYA if izvesten else PROGNOZ
        novaya = stalo.get(nomer, {})
        zamok(all(novaya.get(p) == staraya[p] for p in polya), f'{nomer}: запись правили после коммита')


# osnovaniya_cely: старые основания не правили, у новых прогнозов об авторе они есть
def osnovaniya_cely(bylo, tekst, vse):
    est = osnovaniya(tekst)
    for nomer, stroka in osnovaniya(bylo).items():
        zamok(est.get(nomer) == stroka, f'{nomer}: основание правили после коммита')
    novye = set(vse) - set(zapisi(bylo))
    for nomer in sorted(novye):
        zamok(nomer in est or not ob_avtore(vse[nomer]['прогноз']), f'{nomer}: прогноз об авторе без основания')


# otkryt: прочитать файл и проверить, что прошлое не правили
def otkryt(put):
    tekst = put.read_text(encoding='utf-8')
    bylo = zakommicheno(put)
    vse = zapisi(tekst)
    ne_pravili(zapisi(bylo), vse)
    osnovaniya_cely(bylo, tekst, vse)
    return tekst, vse


# itog: «ждёт факта», «сбылось», «удивление» или «0 получил ответ»
def itog(uverennost, fakt):
    otvet = 'ждёт факта'
    if fakt != trit.НЕ_ЗНАЮ:
        otvet = ITOGI[trit.экв(uverennost, fakt)]
    return otvet


# itog_zapisi: итог одной записи
def itog_zapisi(zapis):
    return itog(chitat_trit(zapis['уверенность']), chitat_trit(zapis['факт']))


# sleduyushchij: следующий свободный номер
def sleduyushchij(vse):
    return f"П-{max([int(n[2:]) for n in vse], default=0) + 1:03d}"


# dopisat: новая строка — сразу после последней строки таблицы
def dopisat(tekst, stroka):
    stroki = tekst.splitlines()
    mesta = [i for i, s in enumerate(stroki) if s.startswith('|')]
    zamok(mesta, 'в файле нет таблицы прогнозов')
    stroki.insert(mesta[-1] + 1, stroka)
    return '\n'.join(stroki) + '\n'


# dopisat_osnovanie: строка в раздел «Основания»; раздела нет — завести в конце файла
def dopisat_osnovanie(tekst, stroka):
    if RAZDEL not in tekst.splitlines():
        tekst = tekst.rstrip('\n') + f'\n\n{RAZDEL}\n'
    stroki = tekst.splitlines()
    mesto = stroki.index(RAZDEL) + 1
    while mesto < len(stroki) and stroki[mesto].startswith('- '):
        mesto += 1
    stroki.insert(mesto, stroka)
    return '\n'.join(stroki) + '\n'


# prichina: строка «- **П-NNN**…» из файла, если её написали
def prichina(tekst, nomer):
    najdeno = [s for s in tekst.splitlines() if s.startswith(f'- **{nomer}**')]
    return najdeno[0] if najdeno else f'- **{nomer}**: причина не записана'


# === Верхний слой: три слова ===
# ozhidat: записать прогноз и уверенность до события; ответ — номер
def ozhidat(put, avtor, prognoz, uverennost, srok, istochnik, gde='', slova_avtora=''):
    tekst, vse = otkryt(put)
    slova = [avtor, prognoz, srok, istochnik]
    zamok(all(s.strip() and not re.search(r'[|\n]', s) for s in slova), 'пустое поле, «|» или перенос строки')
    uverennost = TEKST_TRITA[chitat_trit(uverennost)]
    opora = osnovanie(prognoz, uverennost, gde, slova_avtora)
    nomer = sleduyushchij(vse)
    znacheniya = [nomer, seychas().strftime(CHASY), avtor, prognoz, uverennost, srok, istochnik, '0', '—']
    tekst = dopisat(tekst, v_stroku(dict(zip(POLYA, znacheniya))))
    if opora:
        tekst = dopisat_osnovanie(tekst, f'- {nomer}: {opora}')
    put.write_text(tekst, encoding='utf-8')
    return nomer


# sverit: записать факт после события; ответ — итог
def sverit(put, nomer, fakt, kogda=None):
    tekst, vse = otkryt(put)
    zamok(nomer in vse, f'{nomer}: такого прогноза нет')
    staraya = vse[nomer]
    vremya = chitat_vremya(kogda) if kogda else seychas()
    zamok(chitat_trit(staraya['факт']) == trit.НЕ_ЗНАЮ, f'{nomer}: факт уже известен')
    zamok(vremya >= chitat_vremya(staraya['когда']), f'{nomer}: факт раньше прогноза')
    zamok(vremya <= seychas(), f'{nomer}: время факта ещё не наступило')
    novaya = dict(staraya)
    if chitat_trit(fakt) != trit.НЕ_ЗНАЮ:
        novaya.update({'факт': TEKST_TRITA[chitat_trit(fakt)], 'когда_факт': vremya.strftime(CHASY)})
        stroki = [v_stroku(novaya) if re.match(rf'\|\s*{nomer}\s*\|', s) else s for s in tekst.splitlines()]
        put.write_text('\n'.join(stroki) + '\n', encoding='utf-8')
    return itog_zapisi(novaya)


# udivitsya: только несбывшиеся уверенные прогнозы, с причиной
def udivitsya(put):
    tekst, vse = otkryt(put)
    stroki = []
    for nomer, zapis in vse.items():
        if itog_zapisi(zapis) == 'удивление':
            stroki.append(f"{nomer}: «{zapis['прогноз']}» — ждали {zapis['уверенность']}, вышло {zapis['факт']}")
            stroki.append('  ' + prichina(tekst, nomer))
    return '\n'.join(stroki) if stroki else 'удивлений нет'


SLOVA = {'ozhidat': ozhidat, 'sverit': sverit, 'udivitsya': udivitsya}


# glavnoe: разобрать командную строку, выполнить слово, вернуть код выхода
def glavnoe(argumenty):
    kod = 0
    try:
        zamok(len(argumenty) > 1 and argumenty[1] in SLOVA, __doc__)
        print(SLOVA[argumenty[1]](Path(argumenty[0]).resolve(), *argumenty[2:]))
    except (Otkaz, TypeError, OSError) as oshibka:
        print(f'ОТКАЗ: {oshibka}', file=sys.stderr)
        kod = 1
    return kod


if __name__ == '__main__':
    sys.exit(glavnoe(sys.argv[1:]))
~~~~

## Файл `blok-udivleniya/proverka.py`

~~~~python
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
~~~~

## Файл `blok-udivleniya/proba-osnovaniya.md`

~~~~markdown
# Файл для проб замка на чтение: строки не двигать

- 01.01 (автор, выдуманная строка для пробы), дословно: «согласен, делаем отдельной строкой»

| Р0 | выдуманная строка для короткой цитаты | «а» |
~~~~

## Файл `yadro-trit/trit.py`

~~~~python
"""trit.py — ядро троичной логики команды (Марьям, 25.11.2026).

Значения: 1 — да, 0 — не знаю, -1 — нет (решение учителя 25.11: 0 — «не знаю», как в книге).
Эталон — logika/kniga/prolog/bazis.pl: те же слова, те же имена, тот же порядок снизу вверх.
Основной базис {и, не, ворота, 0}; каждое слово выше собрано только из слов над ним.
Ядро не знает ни про навыки, ни про память: только значения, действия и вывод.
Проверка: python3 -I yadro-trit/proverka.py [путь к клону drakon-graf]
"""

# === 0. Трит ===
ДА = 1
НЕ_ЗНАЮ = 0
НЕТ = -1
ТРИТЫ = (НЕТ, НЕ_ЗНАЮ, ДА)
ИМЕНА = {ДА: 'да', НЕ_ЗНАЮ: 'не_знаю', НЕТ: 'нет'}
ОТСУТСТВУЕТ = 'отсутствует'


# трит: имя значения (как трит/2 эталона)
def трит(x):
    return ИМЕНА[x]


# это_трит: x — трит (как трит/1 эталона)
def это_трит(x):
    return x in ТРИТЫ


# === 1. Основной базис ===
# не: меняет знак
def не(x):
    return -x


# и: берёт меньшее
def и(x, y):
    return min(x, y)


# ворота: пропускают только 1
def ворота(x):
    ответ = НЕТ
    if x == ДА:
        ответ = ДА
    return ответ


# ноль: число «не знаю»
def ноль():
    return НЕ_ЗНАЮ


# === 2. Следующий уровень ===
# не_и: ¬(x ∧ y)
def не_и(x, y):
    return не(и(x, y))


# или: ¬(¬x ∧ ¬y) — берёт большее
def или(x, y):
    return не_и(не(x), не(y))


# погасло: ¬ворота(x)
def погасло(x):
    return не(ворота(x))


# погасли_оба: a ∧ ¬ворота(x)
def погасли_оба(a, x):
    return и(a, погасло(x))


# не_знаю: пропускает только 0: ¬ворота(x) ∧ ¬ворота(¬x)
def не_знаю(x):
    return погасли_оба(погасло(x), не(x))


# возможно: ¬ворота(¬x) — всё, кроме -1
def возможно(x):
    return погасло(не(x))


# с_нулём: x ∧ 0
def с_нулём(x):
    return и(x, ноль())


# подтвердить: a ∨ (y ∧ 0) — «нет» в a остаётся, только если y = -1
def подтвердить(a, y):
    return или(a, с_нулём(y))


# === 3. Действия ===
# основание: (x ∧ b) ∨ (¬b ∧ 0) — есть основание — x, нет — 0
def основание(x, б):
    return подтвердить(и(x, б), не(б))


# согласие: (x ∧ y) ∨ ((x ∨ y) ∧ 0) — одинаково — значение, разное — 0
def согласие(x, y):
    return подтвердить(и(x, y), или(x, y))


# есть_ли: нашёл ∨ (¬полный ∧ 0) — «нет» только при полном списке
def есть_ли(нашёл, полный):
    return подтвердить(нашёл, не(полный))


# срабатывает: по «отсутствует» правило не запускается
def срабатывает(x):
    ответ = ДА
    if x == ОТСУТСТВУЕТ:
        ответ = НЕТ
    return ответ


# === 4. Стрелка (как chast2-B.pl, Клини) ===
# сл: ¬x ∨ y
def сл(x, y):
    return или(не(x), y)


# экв: (x → y) ∧ (y → x)
def экв(x, y):
    return и(сл(x, y), сл(y, x))


# === 5. Много значений (как chast2-D.pl) ===
# согласие_всех: согласие по списку, слева направо
def согласие_всех(список):
    итог = список[0]
    for x in список[1:]:
        итог = согласие(итог, x)
    return итог


# или_всех: большее по списку; пустой — -1
def или_всех(список):
    итог = НЕТ
    for x in список:
        итог = или(итог, x)
    return итог


# и_всех: меньшее по списку; пустой — 1
def и_всех(список):
    итог = ДА
    for x in список:
        итог = и(итог, x)
    return итог


# неотвратимо: все варианты согласны, и список вариантов полный
def неотвратимо(список, полный):
    return основание(согласие_всех(список), полный)


# может_быть: хоть один вариант — да; «нет» только при полном списке
def может_быть(список, полный):
    return есть_ли(или_всех(список), полный)


# === 6. Таблицы ===
# вектор1: ответы слова с одной буквой при x = -1, 0, 1
def вектор1(слово):
    return [слово(x) for x in ТРИТЫ]


# вектор2: девять ответов слова с двумя буквами, строка за строкой
def вектор2(слово):
    return [слово(x, y) for x in ТРИТЫ for y in ТРИТЫ]
~~~~

## Файл `kolybel/baza.py`

~~~~python
"""Связка: Пролог - основная база (resheniya.pl), Питон читает её факты, ходит по файлам и пополняет. Учитель 26.12.2026 12:47.
Команды - в iskat.py. Правила вывода живут только в Прологе; что Питон читает связи так же, проверяет iskat.py --proverit."""
import json, os, re, subprocess
from pathlib import Path

BAZA = Path('kolybel/resheniya.pl')
ATOM = r"'(?:[^'\\]|\\.|'')*'|[а-яёa-z][а-яёА-ЯЁa-zA-Z0-9_]*"
# перед какой строкой базы вставлять новый факт: факты одного вида лежат вместе
MESTO_FAKTA = {'решили': '% про: ', 'про': '% зовут: ', 'зовут': '% уточняет: ', 'уточняет': '% не_решение: '}

# ---------- чтение фактов ----------
ZNAKI = {'n': '\n', 't': '\t'}

def golyj(a):
    """Атом без кавычек, как его понимает Пролог: \' и '' - кавычка, \\ - черта, \n - перенос."""
    if a[0] != "'": return a
    return re.sub(r"\\(.)|''", lambda m: ZNAKI.get(m[1], m[1]) if m[1] else "'", a[1:-1], flags=re.S)

def bez_primechanij(tekst):
    """Строки с % - примечания, а не факты."""
    return re.sub(r'^%.*$', '', tekst, flags=re.M)

def fakty(tekst, imya, n):
    """fakty(текст, 'про', 2) -> [(решение, тема)]. Берёт только факты: у правил аргументы с большой буквы."""
    tekst = bez_primechanij(tekst)
    obr = rf"(?<![\w]){imya}\(\s*({ATOM})" + rf"\s*,\s*({ATOM})" * (n - 1) + r'\s*\)\s*\.'
    return [tuple(map(golyj, m.groups())) for m in re.finditer(obr, tekst)]

def prochitat(tekst):
    return dict(resheniya={f[0]: f[1:] for f in fakty(tekst, 'решили', 5)}, pro=fakty(tekst, 'про', 2),
                zovut=fakty(tekst, 'зовут', 2), novee=fakty(tekst, 'уточняет', 2))

def temy(b): return {t for _, t in b['pro']}

def po_slovu(b, slovo):
    """То же, что раньше/4 в Прологе: слово -> тема -> решения."""
    t = {x for s, x in b['zovut'] if s == slovo} | ({slovo} & temy(b))
    return {r for r, x in b['pro'] if x in t}

# ---------- замок: слова стоят на названной строке ----------
def zamok(uslovie, beda):
    if not uslovie: raise SystemExit('НЕ ЗАПИСАНО: ' + beda)

def bez_pometok(tekst):
    """Пометка <!-- --> - не слова учителя: вместо неё пробелы, номера строк те же. Чистить весь файл, до разрезания:
    пометка бывает длиннее записи. Незакрытая - до конца файла."""
    return re.sub(r'<!--.*?(?:-->|\Z)', lambda m: re.sub(r'[^\n]', ' ', m[0]), tekst, flags=re.S)

def zapis_na_stroke(razrezat, put, stroka):
    """Запись файла, внутри которой лежит эта строка, и какая она в записи по счёту (с нуля)."""
    p = Path(put); zamok(p.is_file(), f'нет файла {put}')
    for _, n, _, t in razrezat(put, bez_pometok(p.read_text('utf-8'))):
        if n <= stroka <= n + t.count('\n'): return t, stroka - n
    zamok(False, f'{put}:{stroka} - здесь нет записи')

KOROTKIE = 12   # короче - «да», «а», «Да, пиши»: такие буквы есть почти везде

def slova_na_stroke(slova, zapis, nomer):
    """Слова начинаются на названной строке, кончиться могут на следующей: один перенос вместо пробела. Короткие - только целой цитатой в кавычках.
    пример: «Да» при строке с «Да.»; контрпример: «а» - буква в любом слове."""
    ot_stroki = '\n'.join(zapis.split('\n')[nomer:]); pervaya = len(ot_stroki.split('\n')[0])
    obr = r'(?: | *\n *)'.join(map(re.escape, slova.split(' ')))
    if len(slova) < KOROTKIE: obr = r'(?<=«)' + obr + r'(?=[.,;!?…]*»)'
    return any(m.start() < pervaya and m[0].count('\n') < 2 for m in re.finditer(obr, ot_stroki))

# ---------- пополнение ----------
def zamenit_fajl(put, tekst):
    """Сначала рядом целиком, потом одним движением на место: обрыв оставит старую базу целой."""
    ryadom = put.with_name(put.name + '.novaya')
    ryadom.write_text(tekst, 'utf-8'); os.replace(ryadom, put)

def kavychki(s): return "'" + s.replace('\\', '\\\\').replace("'", "\\'") + "'"

def vstavit(tekst, vid, stroki):
    i = tekst.index('\n' + MESTO_FAKTA[vid]) + 1
    return tekst[:i].rstrip('\n') + '\n' + '\n'.join(stroki) + '\n\n' + tekst[i:]

def zapisat(razrezat, imya, data, sut, slova, gde, spisok_tem, *eshche):
    """Новое решение. Темы через запятую, новая тема - с плюсом. Ещё: 'зовут=слово:тема;...' и 'уточняет=старое;...'"""
    tekst = BAZA.read_text('utf-8'); b = prochitat(tekst)
    zamok(re.fullmatch(r'[а-яё][а-яё0-9_]*', imya), 'имя - строчными русскими, цифры и _')
    zamok(not re.search(rf'(?<!\w)решили\(\s*{imya}\s*,', bez_primechanij(tekst)), f'{imya} уже есть: старое не правим, новое - новым именем и «уточняет»')
    zamok(re.fullmatch(r'20\d\d-\d\d-\d\d', data), 'дата - ГГГГ-ММ-ДД')
    zamok(sut.strip() and slova.strip(), 'пустая суть или слова')
    zamok(all(x.isprintable() for x in (sut, slova, gde, spisok_tem, *eshche)), 'перенос строки или невидимый знак')
    m = re.fullmatch(r'(.+):(\d+)', gde); zamok(m, 'место - файл:строка')
    zapis, nomer = zapis_na_stroke(razrezat, m.group(1), int(m.group(2)))
    zamok(slova_na_stroke(slova, zapis, nomer), f'слов «{slova}» нет на {gde} (короткие нужны целой цитатой в «»). Там: {zapis[:300]}')
    if re.fullmatch(r'р\d+', imya): zamok(zapis.startswith(f'| Р{imya[1:]} |'), f'на {gde} не строка Р{imya[1:]}')
    t = [x.strip() for x in spisok_tem.split(',')]
    novye = {x[1:] for x in t if x.startswith('+')}; t = [x.lstrip('+') for x in t]
    zamok(all(re.fullmatch(r'[а-яё][а-яё_]*', x) for x in t), 'тема - одно слово строчными')
    chuzhie = [x for x in t if x not in temy(b) | novye]
    zamok(not chuzhie, f'темы {chuzhie} нет. Есть: {", ".join(sorted(temy(b)))}. Новая - с плюсом')
    dop = dict(x.split('=', 1) for x in eshche); zamok(set(dop) <= {'зовут', 'уточняет'}, 'лишнее: ' + str(set(dop)))
    zovut = [tuple(x.rsplit(':', 1)) for x in dop.get('зовут', '').split(';') if x]
    zamok(all(len(x) == 2 and x[1] in temy(b) | set(t) for x in zovut), 'зовут=слово:тема, тема должна быть')
    starye = [x for x in dop.get('уточняет', '').split(';') if x]
    zamok(all(x in b['resheniya'] for x in starye), 'уточняет: такого решения в базе нет')
    tekst = vstavit(tekst, 'решили', [f"решили({imya}, '{data}', {kavychki(sut)},\n       {kavychki(slova)}, {kavychki(m.group(1))})."])
    tekst = vstavit(tekst, 'про', [f'про({imya}, {x}).' for x in t])
    nado = [x for x in zovut if x not in b['zovut']]
    if nado: tekst = vstavit(tekst, 'зовут', [f'зовут({kavychki(s)}, {x}).' for s, x in nado])
    if starye: tekst = vstavit(tekst, 'уточняет', [f'уточняет({imya}, {x}).' for x in starye])
    stalo = prochitat(tekst)
    zamok(stalo['resheniya'].pop(imya, None) == (data, sut, slova, m.group(1)), 'записанное читается обратно иначе')
    zamok(stalo['resheniya'] == b['resheniya'] and all(set(b[k]) <= set(stalo[k]) for k in ('pro', 'zovut', 'novee')), 'задеты старые факты')
    zamenit_fajl(BAZA, tekst)
    return zapis

# ---------- проверка настоящим Прологом ----------
def proverit(lib):
    """Тесты и слова учителя - resheniya_proverka.cjs; потом все факты по полям и ответы на каждое слово базы."""
    r = subprocess.run(['node', 'kolybel/resheniya_proverka.cjs', lib, '--vse'], capture_output=True, text=True)
    glavnoe, _, svyazi = r.stdout.partition('СВЯЗИ '); print(glavnoe.strip() or r.stderr[-600:])
    if r.returncode or not svyazi: return False
    p = json.loads(svyazi); tekst = BAZA.read_text('utf-8'); b = prochitat(tekst)
    beda = False
    for imya, n in (('решили', 5), ('про', 2), ('зовут', 2), ('уточняет', 2)):
        v_pitone, v_prologe = sorted(fakty(tekst, imya, n)), sorted(map(tuple, p['ФАКТЫ'][imya]))
        print(f'{imya}: в Прологе {len(v_prologe)}, в Питоне {len(v_pitone)}', '- одинаково' if v_pitone == v_prologe else '- РАЗНОЕ: ' + str(set(v_pitone) ^ set(v_prologe))[:300])
        beda |= v_pitone != v_prologe
    p = p['СЛОВА']
    slova = {s for s, _ in b['zovut']} | temy(b)
    raznye = [s for s in slova | set(p) if set(p.get(s, [])) != po_slovu(b, s)]
    print(f'Пролог и Питон отвечают одинаково: {len(slova) - len(raznye)} слов из {len(slova)}', *raznye)
    return not raznye and not beda
~~~~

## Файл `kolybel/iskat.py`

~~~~python
#!/usr/bin/env python3
"""Прологовская база, указатель решений и поиск - одна программа. Учитель 26.12.2026 11:59 и 12:47.
Из корня ii-komanda:
  python3 -I kolybel/iskat.py "вопрос своими словами"      сначала Пролог, потом десять мест из файлов
  python3 -I kolybel/iskat.py "вопрос" 20                  первые двадцать
  python3 -I kolybel/iskat.py --polki                      что на какой полке лежит
  python3 -I kolybel/iskat.py --zapisat имя ГГГГ-ММ-ДД "суть" "слова учителя" файл:строка тема,+новая_тема ["зовут=слово:тема;..."] ["уточняет=старое;..."]
  python3 -I kolybel/iskat.py --proverit <drakon-graf>/site/experiments/prolog/lib   тесты настоящим Прологом
Прочла решение целиком - сразу --zapisat: в следующий раз Пролог подскажет и его, и другие слова.
Указатель собирается заново при каждом запуске: устареть не может, хранить нечего.
Ответ программы - места, а не «решали» или «не решали». Прошлых чатов она не видит."""
import math, re, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import baza as B

# ---------- полки: первая подошедшая; порядок важен ----------
MIMO = r'^(slovar|rezerv|istochniki)/|^forto-prolog/024-otvet-glm/|^komanda/(vstavka/den|zadaniya/proverki|chernoviki/teacher-workpad)/|^kolybel/proba/'
POLKI = [
    ('журнал решений',   r'^komanda/README\.md$|^resheniya/'),
    ('таблица Р',        r'^forto-prolog/sled-shagi\.md$'),
    ('вопросы учителю',  r'^forto-prolog/(voprosy-uchitelyu|otvety-start)\.md$'),
    ('свод и правила ОЧ', r'^logika/(arhiv/|[^/]+$)|^forto-prolog/pravila-ostorozhnogo|^komanda/zadaniya/045/|^komanda/vstavka/claude/|^pravila/OCH'),
    ('книга «Логика»',   r'^logika/kniga/'),
    ('модель и язык',    r'^pravila/|^forto-prolog/postanovka'),
    ('остальное',        r''),
]

CELIKOM = ('журнал решений', 'таблица Р', 'вопросы учителю')   # здесь решение - каждая запись
RAZDELOM = ('вопросы учителю',)                               # вопрос, варианты и ответ - одна запись

# ---------- нижний слой: слова ----------
def osnovy(t):
    """Слова от трёх букв - по первым шести буквам; Р47, О11 и числа (059, 26.12) - целиком."""
    t = t.lower().replace('ё', 'е')
    slova = [w[:6] for w in re.findall(r'[а-яa-z][а-яa-z0-9]*', t) if len(w) > 2 or re.fullmatch(r'р\d+', w)]
    return slova + re.findall(r'(?<![\w.])\d[\d.]*\d(?!\w)', t)

def polka(put): return next(n for n, r in POLKI if re.search(r, put))

def nuzhen(put): return put.endswith('.md') and not re.search(MIMO, put)

# ---------- средний слой: записи ----------
def razrezat(put, tekst):
    """Запись - строка таблицы, пункт или абзац; хранит номер строки и заголовок над собой."""
    vyhod, zag, kopim, nachalo = [], '', [], 0
    def sdat():
        if kopim: vyhod.append((put, nachalo, zag, '\n'.join(kopim)))
        kopim.clear()
    for n, s in enumerate(tekst.split('\n'), 1):
        z = re.match(r'#+ +(.*)', s)
        if z or not s.strip() or re.match(r'\||[-*] |\d+\. ', s): sdat()
        if z: zag = z.group(1)
        if s.strip() and not re.fullmatch(r'[|\-: ]+', s):
            if not kopim: nachalo = n
            kopim.append(s)
    sdat()
    return vyhod

def skleit(zapisi):
    """Все куски под одним заголовком - одна запись. пример: вопрос 12 с вариантами и ответом; контрпример: строки журнала."""
    vyhod = []
    for z in zapisi:
        if vyhod and vyhod[-1][2] == z[2]: vyhod[-1] = (*vyhod[-1][:3], vyhod[-1][3] + '\n' + z[3])
        else: vyhod.append(z)
    return vyhod

def est_reshenie(t):
    """Знак решения: назван учитель или автор, есть дата и дословные слова или «решено», «принято»."""
    return bool(re.search(r'учител|автор', t, re.I) and re.search(r'(?<![\d.])\d{1,2}\.\d\d(?!\d)', t)
                and re.search(r'«[^»]+»|решен|принят|утвержд', t, re.I))

def ukazatel(fajly):
    """fajly: путь -> текст. Ответ: полка -> записи с решениями."""
    u = {n: [] for n, _ in POLKI}
    for p in sorted(fajly):
        if not nuzhen(p): continue
        n, z = polka(p), razrezat(p, fajly[p])
        if n in RAZDELOM: z = skleit(z)
        u[n] += z if n in CELIKOM else [x for x in z if est_reshenie(x[2] + ' ' + x[3])]
    return u

def vystroit(zapisi, vopros, eshche=()):
    """BM25: редкое слово дороже частого, длинная запись не выигрывает длиной. Ответ: (балл, запись).
    eshche - слова, которые подсказал Пролог: вес вдвое меньше, чем у слов самого вопроса."""
    meshki = [Counter(osnovy(z[2] + ' ' + z[3])) for z in zapisi]
    n = len(meshki); sred = sum(sum(m.values()) for m in meshki) / max(n, 1)
    bally = [0.0] * n
    svoi = set(osnovy(vopros))
    for w in svoi | set(eshche):
        df = sum(w in m for m in meshki)
        idf = math.log(1 + (n - df + .5) / (df + .5)) * (1 if w in svoi else .5)
        for i, m in enumerate(meshki):
            if w in m: bally[i] += idf * m[w] * 2.2 / (m[w] + 1.2 * (.25 + .75 * sum(m.values()) / sred))
    return sorted(((b, z) for b, z in zip(bally, zapisi) if b > 0), key=lambda x: -x[0])

# ---------- верхний слой ----------
def pohozhi(a, b):
    """номер - номера, базис - базиса. Короткие слова - только точно: «нет» и «нету» разные."""
    return a == b or (min(len(a), len(b)) >= 5 and a[:5] == b[:5])

def temy_voprosa(b, vopros):
    """Темы, чьё имя или другое слово есть в вопросе: тема -> сработавшие слова."""
    q = set(osnovy(vopros)); t = {}
    for slovo, tema in b['zovut'] + [(x, x) for x in sorted(B.temy(b))]:
        o = osnovy(slovo.replace('_', ' '))
        if o and all(any(pohozhi(x, y) for y in q) for x in o): t.setdefault(tema, []).append(slovo)
    return t

def podskazat(b, vopros):
    """Другие слова той же темы - из фактов зовут/2."""
    t = temy_voprosa(b, vopros)
    return {o for s, x in b['zovut'] if x in t for o in osnovy(s)} - set(osnovy(vopros))

def iz_prologa(b, vopros):
    """Решения базы: слова вопроса в сути и словах учителя, плюс тема; узкая тема весит больше широкой."""
    t = temy_voprosa(b, vopros)
    ves = {x: math.log(1 + len(b['resheniya']) / sum(y == x for _, y in b['pro'])) for x in t}
    bally = {z[0]: s for s, z in vystroit([(i, 0, '', f'{f[1]} {f[2]}') for i, f in b['resheniya'].items()], vopros)}
    for i, x in b['pro']:
        if x in ves: bally[i] = bally.get(i, 0) + ves[x]
    return sorted(bally, key=lambda i: (-bally[i], i))

def iskat(u, vopros, eshche=()):
    """По кругу: сначала лучшее с каждой полки, потом вторые. Большая полка не заслоняет малую."""
    ryady = [vystroit(z, vopros, eshche) for z in u.values()]
    vyhod = []
    for i in range(max(map(len, ryady), default=0)):
        vyhod += [z for _, z in sorted((r[i] for r in ryady if len(r) > i), key=lambda x: -x[0])]
    return vyhod

def s_diska(): return {p.as_posix(): p.read_text('utf-8', 'replace') for p in Path('.').rglob('*.md') if not p.as_posix().startswith('.')}

def pokazat_prolog(b, vopros):
    nashla = iz_prologa(b, vopros)
    print(f'=== Пролог: прочитано раньше, похожих {len(nashla)}, показаны первые пять ===')
    for i in nashla[:5]:
        data, sut, slova, mesto = b['resheniya'][i]
        novee = [n for n, s in b['novee'] if s == i]
        print(f'{i}, {data}: {sut}. «{slova}» -> {mesto}' + (f'; УТОЧНЕНО: {", ".join(novee)}' if novee else ''))

def glavnoe(a):
    if not Path('komanda/README.md').exists(): sys.exit('запускать из корня ii-komanda')
    if not a: sys.exit(__doc__)
    if a[0] == '--zapisat':
        if len(a) < 7: sys.exit(__doc__)
        print('Записано. Место целиком, прочесть до конца:\n' + B.zapisat(razrezat, *a[1:])); return
    if a[0] == '--proverit': sys.exit(0 if len(a) > 1 and B.proverit(a[1]) else 1)
    u = ukazatel(s_diska())
    if a[0] == '--polki':
        for n, z in u.items(): print(f'{n}: записей {len(z)}, файлов {len({x[0] for x in z})}')
        return
    b = B.prochitat(B.BAZA.read_text('utf-8')); eshche = podskazat(b, a[0])
    pokazat_prolog(b, a[0])
    nashla = iskat(u, a[0], eshche)
    print('\n=== Файлы' + (f' (ищу и по подсказке: {", ".join(sorted(eshche))})' if eshche else '') + ' ===')
    if not nashla: print('0 - слов вопроса нет ни в одной записи. Спросить другими словами; чаты смотреть отдельно.'); return
    for i, (p, n, zag, t) in enumerate(nashla[:int(a[1]) if len(a) > 1 else 10], 1):
        print(f'\n{i}. [{polka(p)}] {p}:{n}  § {zag}\n{t}')
    print(f'\nПохожих мест {len(nashla)}. Это не ответ: открыть место и прочесть раздел целиком. Чатов здесь нет.')

if __name__ == '__main__': glavnoe(sys.argv[1:])
~~~~

## Файл `kolybel/baza_proverka.py`

~~~~python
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
    B.BAZA.write_text(do, 'utf-8')

def glavnoe():
    baza = B.BAZA.resolve(); bylo = len(B.prochitat(baza.read_text('utf-8'))['resheniya'])
    with tempfile.TemporaryDirectory() as t:
        os.chdir(t); Path('kolybel').mkdir(); shutil.copy(baza, B.BAZA); Path(FAJL).write_text(TEKST, 'utf-8')
        itog = [(chto, zapisal(i, s, n) == nado) for chto, i, s, n, nado in SLUCHAI]
        itog += [('читает кавычки и переносы как Пролог', chitaet()), *osobye()]
        itog += [('обрыв записи: база цела', obryv()),
                 ('старые решения целы', len(B.prochitat(B.BAZA.read_text('utf-8'))['resheniya']) == bylo + sum(x[4] for x in SLUCHAI))]
        os.chdir(baza.parent)
    for chto, da in itog: print('да ' if da else 'НЕТ', chto)
    return 0 if all(da for _, da in itog) else 1

if __name__ == '__main__': sys.exit(glavnoe())
~~~~

## Файл `kolybel/resheniya_proverka.cjs`

~~~~js
// resheniya_proverka.cjs — тесты resheniya.pl на swipl-wasm и сверка слов учителя с подлинником.
// Запуск из корня ii-komanda: node kolybel/resheniya_proverka.cjs <drakon-graf>/site/experiments/prolog/lib [слово вопроса]
const fs = require('fs');
const path = require('path');

const KOREN = path.join(__dirname, '..');
const FAJLY = ['resheniya.pl', 'resheniya_test.pl'];

// podnyat: загрузить swipl-wasm под Node
function podnyat(lib) {
  const kod = fs.readFileSync(path.join(lib, 'swipl-web.js'), 'utf8') + ';module.exports = SWIPL;';
  const modul = { exports: {} };
  new Function('module', 'exports', 'require', '__dirname', kod)(modul, modul.exports, require, lib);
  return modul.exports({ arguments: ['-q'], locateFile: (f) => path.join(lib, f) });
}

// zagruzit: положить файлы и загрузить тесты вместе со знаниями
function zagruzit(swipl) {
  FAJLY.forEach((f) => swipl.FS.writeFile('/' + f, fs.readFileSync(path.join(__dirname, f), 'utf8')));
  const otvet = swipl.prolog.query("consult('/resheniya_test.pl')").once().success;
  return otvet;
}

// vse: все ответы на запрос
function vse(swipl, zapros) {
  const otvet = [];
  for (const r of swipl.prolog.query(zapros)) otvet.push(r);
  return otvet;
}

// mesto: где искать слова: у решения рNN — его строка таблицы, у остальных — весь файл
function mesto(r) {
  const tekst = fs.readFileSync(path.join(KOREN, r.М), 'utf8');
  const nomer = /^р(\d+)$/.exec(r.И);
  return nomer ? tekst.split('\n').find((s) => s.startsWith('| Р' + nomer[1] + ' |')) || '' : tekst;
}

// est_v_fajle: слова стоят на своём месте дословно; перенос строки в файле считается пробелом, как в baza.py
function est_v_fajle(r) {
  return mesto(r).replace(/ *\n */g, ' ').includes(r.С);
}

// sverit: решения, чьих слов в подлиннике нет
function sverit(swipl) {
  const vsego = vse(swipl, 'решили(И, _, _, С, М)');
  const plohie = vsego.filter((r) => !est_v_fajle(r));
  console.log('слова учителя: ' + (vsego.length - plohie.length) + ' из ' + vsego.length);
  plohie.forEach((r) => console.log('  НЕТ В ФАЙЛЕ ' + r.И + ' → ' + r.М));
  return plohie.length === 0;
}

// sprosit: что решали раньше по слову
function sprosit(swipl, slovo) {
  const zapros = "distinct(И, (раньше('" + slovo + "', И, Д, _), решили(И, _, Суть, _, М)))";
  console.log('есть_ли(' + slovo + '): ' + vse(swipl, "есть_ли('" + slovo + "', Т)").map((r) => r.Т)[0]);
  vse(swipl, zapros).forEach((r) => console.log('  ' + r.Д + ' ' + r.И + ': ' + r.Суть + ' → ' + r.М));
}

// svyazi: все факты Пролога и его ответ на каждое слово базы — для сверки с Питоном (iskat.py --proverit)
function svyazi(swipl) {
  const otvet = {};
  vse(swipl, 'distinct(С-И, раньше(С, И, _, _))').forEach((r) => (otvet[r.С] = otvet[r.С] || []).push(r.И));
  const fakty = {
    решили: vse(swipl, 'решили(А, Б, В, Г, Д)').map((r) => [r.А, r.Б, r.В, r.Г, r.Д]),
    про: vse(swipl, 'про(А, Б)').map((r) => [r.А, r.Б]),
    зовут: vse(swipl, 'зовут(А, Б)').map((r) => [r.А, r.Б]),
    уточняет: vse(swipl, 'уточняет(А, Б)').map((r) => [r.А, r.Б]),
  };
  console.log('СВЯЗИ ' + JSON.stringify({ СЛОВА: otvet, ФАКТЫ: fakty }));
}

// glavnoe: загрузка, тесты, сверка слов, вопрос
async function glavnoe(lib, slovo) {
  const swipl = await podnyat(path.resolve(lib));
  const zagruzheno = zagruzit(swipl);
  const testy = zagruzheno && swipl.prolog.query('run_tests').once().success === true;
  console.log('тесты: ' + (testy ? 'прошли' : 'НЕ ПРОШЛИ'));
  const slova = sverit(swipl);
  if (slovo && slovo !== '--vse') sprosit(swipl, slovo);
  if (slovo === '--vse') svyazi(swipl);
  process.exitCode = testy && slova ? 0 : 1;
}

glavnoe(process.argv[2], process.argv[3]);
~~~~
