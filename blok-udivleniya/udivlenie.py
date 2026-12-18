"""udivlenie.py — блок удивления: три слова ozhidat, sverit, udivitsya (Марьям, 18.12.2026).

Форма записи — komanda/chernoviki/blok-udivleniya-forma.md (принята учителем 18.12 20:40).
Итог не хранится: его считает слово «экв» ядра yadro-trit/trit.py из уверенности и факта.
Замки: время прогноза ставят часы; факт раньше прогноза — отказ; известный факт не меняется;
правка прогноза или известного факта мимо программы (сверка с последним коммитом) — отказ.
Запуск:
  python3 -I udivlenie.py ФАЙЛ ozhidat АВТОР ПРОГНОЗ УВЕРЕННОСТЬ СРОК ИСТОЧНИК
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
import trit  # noqa: E402

# Данные.
POLYA = ['номер', 'когда', 'автор', 'прогноз', 'уверенность', 'срок', 'источник', 'факт', 'когда_факт']
PROGNOZ = POLYA[:7]
TRIT_IZ_TEKSTA = {'1': trit.ДА, '0': trit.НЕ_ЗНАЮ, '-1': trit.НЕТ, '−1': trit.НЕТ}
TEKST_TRITA = {trit.ДА: '1', trit.НЕ_ЗНАЮ: '0', trit.НЕТ: '−1'}
ITOGI = {trit.ДА: 'сбылось', trit.НЕТ: 'удивление', trit.НЕ_ЗНАЮ: '0 получил ответ'}
CHASY = '%d.%m.%Y %H:%M'
GOD_STARYH = '2026'  # записи П-001…П-005 — без года, все сделаны в 2026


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


# otkryt: прочитать файл и проверить, что прошлое не правили
def otkryt(put):
    tekst = put.read_text(encoding='utf-8')
    vse = zapisi(tekst)
    ne_pravili(zapisi(zakommicheno(put)), vse)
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


# prichina: строка «- **П-NNN**…» из файла, если её написали
def prichina(tekst, nomer):
    najdeno = [s for s in tekst.splitlines() if s.startswith(f'- **{nomer}**')]
    return najdeno[0] if najdeno else f'- **{nomer}**: причина не записана'


# === Верхний слой: три слова ===
# ozhidat: записать прогноз и уверенность до события; ответ — номер
def ozhidat(put, avtor, prognoz, uverennost, srok, istochnik):
    tekst, vse = otkryt(put)
    slova = [avtor, prognoz, srok, istochnik]
    zamok(all(s.strip() and not re.search(r'[|\n]', s) for s in slova), 'пустое поле, «|» или перенос строки')
    uverennost = TEKST_TRITA[chitat_trit(uverennost)]
    nomer = sleduyushchij(vse)
    znacheniya = [nomer, seychas().strftime(CHASY), avtor, prognoz, uverennost, srok, istochnik, '0', '—']
    put.write_text(dopisat(tekst, v_stroku(dict(zip(POLYA, znacheniya)))), encoding='utf-8')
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
