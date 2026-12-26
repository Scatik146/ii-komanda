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
