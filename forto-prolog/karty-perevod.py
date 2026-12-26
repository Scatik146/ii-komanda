"""Карточки slovar/ - в запись по pravila/FORTO-PROLOG-YAZYK.md (Р36-Р38, Р44, Р79, Р90, Р91, Р93).
Проба, ничего не пишет:  python3 -I forto-prolog/karty-perevod.py
Типы 81 «сборки» - в karty-sborka.txt (Р97).
Записать (после «да»):   ... --zapisat
Записано 26.12.2026 по слову учителя «Да, пиши»; на новой записи программа отказывается работать."""
import argparse
import importlib.util
import re
from collections import Counter, defaultdict
from pathlib import Path

SLOVAR = Path('slovar')
SEGODNYA, KTO = '2026-12-26', 'Марьям'
SBORKA = Path('forto-prolog/karty-sborka.txt')   # номер | тип | вид | сомнение (Р97)
KRUGI = Path('forto-prolog/karty-krugi.txt')     # откуда | куда | как | строка кода (О10)
BLOK = re.compile(r'(?s)```атом\n(.*?)\n```')
ZAMENENO = re.compile(r'\| заменено (\d+)')
GRAFA = re.compile(r"(?m)^графа\((\d+),.*, (-?1|0), (?:'[^']*'|\w+)\)\.")
KLYUCH = re.compile(r'^(id|[а-я]+(?: до)?):')

# sverka: проверки одной карточки из sverka-yazyk.py
OPIS = importlib.util.spec_from_file_location('sverka', 'forto-prolog/sverka-yazyk.py')
sverka = importlib.util.module_from_spec(OPIS)
OPIS.loader.exec_module(sverka)


# karta: блок → список пар [ключ, значение]; строки без ключа приклеены к полю выше
def karta(blok):
    pary = []
    for stroka in blok.split('\n'):
        m = KLYUCH.match(stroka)
        v_istorii = pary and pary[-1][0] == 'история'
        if m and not v_istorii or m and m[1] in ('пример', 'контрпример'):
            pary.append([m[1], stroka[m.end():].strip()])
        else:
            pary[-1][1] += '\n' + stroka
    return pary


# tekst: пары → строки блока
def tekst(pary):
    return '\n'.join(f'{k}:{z}' if z.startswith('\n') else f'{k}: {z}' for k, z in pary)


# znach: значение поля или пусто
def znach(pary, klyuch):
    return next((z for k, z in pary if k == klyuch), '')


# postavit: заменить значение поля
def postavit(pary, klyuch, novoe):
    for para in pary:
        para[1] = novoe if para[0] == klyuch else para[1]


# ubrat: выбросить поле
def ubrat(pary, klyuch):
    pary[:] = [p for p in pary if p[0] != klyuch]


# vstavit: новое поле сразу после другого
def vstavit(pary, posle, klyuch, novoe):
    mesto = [k for k, _ in pary].index(posle) + 1
    pary.insert(mesto, [klyuch, novoe])


# nomer: число в начале id
def nomer(pary):
    return re.match(r'\d+', znach(pary, 'id'))[0]


# --- слова перевода: каждое меняет карточку и называет правку (пусто - не тронула) ---

# bez_provereno: поле считается, а не пишется (Р79)
def bez_provereno(pary, _):
    ubrat(pary, 'проверено')
    return 'убрано «проверено»'


# tip: графа, сборка, тип атома → типы закрытого списка (Р37, Р38, Р47)
def tip(pary, sreda):
    staryj = znach(pary, 'тип')
    novyj, vid = sreda['сборка'].get(nomer(pary), (None, '')) if staryj == 'сборка' else (sreda['типы'].get(staryj), 'графа')
    if novyj:
        postavit(pary, 'тип', novyj)
    if novyj == 'элемент формы':
        vstavit(pary, 'тип', 'вид', vid)
    if novyj == 'правило':  # приём - гипотеза, пока не показал урок (Р97)
        postavit(pary, 'истинность', '0001 = 0')
        postavit(pary, 'критичный', '0')
    return f'тип «{staryj}» → «{novyj}»' if novyj else ''


# tip_forma: карточка 9004 о самом типе «форма» - правило (учитель 26.12 02:55; Р27, Р38)
def tip_forma(pary, _):
    ona = znach(pary, 'тип') == 'тип атома'
    if ona:
        postavit(pary, 'тип', 'правило')
        postavit(pary, 'истинность', '0001 = 1')
        postavit(pary, 'критичный', '1')
        postavit(pary, 'описание', 'форма — то, где размещаются элементы формы или формы меньшего порядка; проверяется правилом 9002')
    return 'тип «тип атома» → «правило», описание по Р38' if ona else ''


# obyazatelno: у графы - из факта графа(…) в теле карточки (Р59)
def obyazatelno(pary, sreda):
    najdeno = [t for n, t in GRAFA.findall(sreda['тело']) if n == nomer(pary)]
    odin = znach(pary, 'вид') == 'графа' and len(najdeno) == 1
    if odin:
        vstavit(pary, 'вид', 'обязательно', najdeno[0])
    return 'внесено «обязательно» из тела' if odin else ''


# ekspertiza: 1 - только при 0001 = 1 (Р93); совпало с умолчанием типа - не пишется (Р44)
def ekspertiza(pary, _):
    umolchanie = sverka.TIPY.get(znach(pary, 'тип'), '-1')
    staroe = znach(pary, 'критичный')
    realnost = '0001 = 1' in znach(pary, 'истинность')
    novoe = '0' if staroe == '1' and not realnost else staroe
    novoe = '1' if znach(pary, 'тип') == 'описание мира' else novoe
    vstavit(pary, 'критичный', 'экспертиза', novoe)
    ubrat(pary, 'критичный')
    if novoe == umolchanie:
        ubrat(pary, 'экспертиза')
    itog = 'не пишется, даёт тип' if novoe == umolchanie else 'пишется: ' + novoe
    izmena = f', значение {staroe} → {novoe}' if novoe != staroe else ''
    return f'«критичный» → «экспертиза»: {itog}{izmena}'


# odna_stroka: чужой код из поля убрать, продолжение того же комментария приклеить
def odna_stroka(z):
    stroki = z.split('\n')
    est_kod = any(s.startswith('function') for s in stroki)
    itog = stroki[0] if est_kod else ' '.join([stroki[0]] + [s.lstrip('/ ') for s in stroki[1:]])
    return itog + '»' if itog.count('«') > itog.count('»') else itog


# novyj_nomer: слову «Фишинга» с занятым номером - новый (О03; номера кандидатов: наибольший + 1)
def novyj_nomer(pary, sreda):
    staryj = nomer(pary)
    menyat = znach(pary, 'id').endswith('-fishing') and staryj in sreda['номера']
    if menyat:
        postavit(pary, 'id', znach(pary, 'id').replace(staryj, sreda['номера'][staryj], 1))
    return f"номер {staryj} → {sreda['номера'][staryj]}: был занят дважды" if menyat else ''


# sostav_fishinga: ссылки слов «Фишинга» - на новые номера
def sostav_fishinga(pary, sreda):
    staroe = znach(pary, 'состав')
    novoe = [sreda['номера'].get(n, n) for n in re.findall(r'\d+', staroe)]
    menyat = znach(pary, 'id').endswith('-fishing') and any(n in staroe for n in sreda['номера'])
    if menyat:
        postavit(pary, 'состав', ', '.join(novoe))
    return 'в «составе» новые номера слов «Фишинга»' if menyat else ''


# stroki_polej: описание и источник - одна строка (§ 1)
def stroki_polej(pary, _):
    rvanye = [k for k in ('описание', 'источник') if '\n' in znach(pary, k)]
    for k in rvanye:
        postavit(pary, k, odna_stroka(znach(pary, k)))
    return 'поле в несколько строк → одна' if rvanye else ''


# shov: описание разрезано не по тому тире - сшить, резать по « — когда »
def shov(pary, _):
    naznachenie = znach(pary, 'назначение')
    levo, metka, pravo = naznachenie.rpartition(' — когда ')
    if metka:
        postavit(pary, 'описание', znach(pary, 'описание') + ' — ' + levo)
        postavit(pary, 'назначение', 'когда ' + pravo)
    return 'описание и назначение сшиты по местам' if metka else ''


# sostav: номер заменённой карточки → номер новой (Р17, Р90); сами заменённые не трогать
def sostav(pary, sreda):
    zhivaya = nomer(pary) not in sreda['замены']
    staroe = znach(pary, 'состав')
    novoe = [sreda['замены'].get(n, n) for n in re.findall(r'\d+', staroe)]
    itog = ', '.join(dict.fromkeys(novoe))
    menyat = zhivaya and bool(novoe) and itog != staroe
    if menyat:
        postavit(pary, 'состав', itog)
    return 'в «составе» номер заменённой → новой' if menyat else ''


# pustoj_sostav: прочерк в «составе» → нет (§ 1)
def pustoj_sostav(pary, _):
    procherk = znach(pary, 'состав') == '—'
    if procherk:
        postavit(pary, 'состав', 'нет')
    return '«состав: —» → «нет»' if procherk else ''


# bez_krugov: убрать из «состава» то, что слово отдаёт на потом и чем замыкает круг (О10)
def bez_krugov(pary, sreda):
    ubrat_nomera = sreda['круги'].get(nomer(pary), set())
    staroe = re.findall(r'\d+', znach(pary, 'состав'))
    lishnie = [n for n in staroe if n in ubrat_nomera]
    if lishnie:
        postavit(pary, 'состав', ', '.join(n for n in staroe if n not in lishnie) or 'нет')
    return f"из «состава» убрано {', '.join(lishnie)}: отдаётся на потом, не часть" if lishnie else ''


# imya: заглавные буквы в id → строчные; файл переименует zapisat (Р42: имя живое, номер прежний)
def imya(pary, _):
    staroe = znach(pary, 'id')
    postavit(pary, 'id', staroe.lower())
    return 'имя строчными буквами' if staroe != staroe.lower() else ''


# zapisi: строки истории
def zapisi(pary):
    return re.findall(r'(?m)^- .*', znach(pary, 'история'))


# status_iz_istorii: дата и кто статуса - из последней записи (О15)
def status_iz_istorii(pary, _):
    posled = zapisi(pary)[-1][2:].split(' | ')[:2]
    chasti = znach(pary, 'статус').split(' | ')
    menyat = posled != chasti[1:]
    if menyat:
        postavit(pary, 'статус', ' | '.join(chasti[:1] + posled))
    return 'дата статуса ← последняя запись истории' if menyat else ''


SMYSL = [tip, tip_forma, stroki_polej, shov, sostav, sostav_fishinga, novyj_nomer, bez_krugov]                   # меняют содержание - нужна запись в историю
ZAPIS = [bez_provereno, pustoj_sostav, imya, obyazatelno, ekspertiza]            # меняют только запись


# otmetit: запись в историю, статус и версия (§ 6: сменилось содержание - снова черновик)
def otmetit(pary, pravki):
    if pravki:
        zapis = f'\n- {SEGODNYA} | {KTO} | перевод в новую запись: ' + '; '.join(pravki)
        postavit(pary, 'история', znach(pary, 'история') + zapis)
        postavit(pary, 'статус', f'черновик | {SEGODNYA} | {KTO}')
    postavit(pary, 'версия', f'{SEGODNYA} | {KTO}')


# perevesti: файл → новый текст и список правок
def perevesti(ishodnik, sreda):
    m = BLOK.search(ishodnik)
    pary = karta(m[1])
    sreda = {**sreda, 'тело': ishodnik[m.end():]}
    smysl = [p for p in (slovo(pary, sreda) for slovo in SMYSL) if p]
    zapis = [p for p in (slovo(pary, sreda) for slovo in ZAPIS) if p]
    zapis += [p for p in [status_iz_istorii(pary, sreda)] if p]
    otmetit(pary, smysl)
    return ishodnik[:m.start(1)] + tekst(pary) + ishodnik[m.end(1):], smysl + zapis


# prochest_sborku: номер → (тип, вид)
def prochest_sborku():
    stroki = [s.split('|') for s in SBORKA.read_text(encoding='utf8').splitlines() if s and s[0] != '#']
    return {s[0].strip(): (s[1].strip(), s[2].strip()) for s in stroki}


# prochest_krugi: номер → каких номеров в составе быть не должно
def prochest_krugi():
    krugi = defaultdict(set)
    for s in KRUGI.read_text(encoding='utf8').splitlines():
        if s and s[0] != '#':
            otkuda, kuda = s.split(' | ')[:2]
            krugi[otkuda].add(kuda)
    return krugi


# prochest: все файлы с блоком «атом»
def prochest():
    fajly = {f: f.read_text(encoding='utf8') for f in sorted(SLOVAR.rglob('*.md'))}
    return {f: t for f, t in fajly.items() if BLOK.search(t)}


# zameny: номер заменённой карточки → номер новой, по последней записи истории
def zameny(teksty):
    pary = [karta(BLOK.search(t)[1]) for t in teksty.values()]
    najdeno = [(nomer(p), ZAMENENO.search(zapisi(p)[-1])) for p in pary]
    return {n: m[1] for n, m in najdeno if m}


# novye_nomera: занятые дважды → с наибольшего + 1
def novye_nomera(teksty):
    vse = Counter(re.match(r'\d+', f.stem)[0] for f in teksty)
    dvojnye = sorted(n for n, skolko in vse.items() if skolko > 1)
    pervyj = max(map(int, vse)) + 1
    return {n: str(pervyj + i) for i, n in enumerate(dvojnye)}


# krug: есть ли путь от номера к нему самому
def krug(start, svyazi):
    ochered, videli = list(svyazi[start]), set()
    while ochered and start not in videli:
        n = ochered.pop()
        ochered += [] if n in videli else svyazi.get(n, [])
        videli.add(n)
    return start in videli


# ves_slovar: О03, О07, О09, О10
def ves_slovar(karty):
    mesta, svyazi, bedy = defaultdict(list), defaultdict(list), []
    for f, p in karty.items():
        mesta[nomer(p)].append(f.stem)
        svyazi[nomer(p)] += re.findall(r'\d+', znach(p, 'состав'))
    miry = {nomer(p) for p in karty.values() if znach(p, 'тип') == 'описание мира'}
    bedy += [('О03 номер занят дважды', ' и '.join(v)) for v in mesta.values() if len(v) > 1]
    for f, p in karty.items():
        bedy += [('О07 мира нет', f.stem) for n in re.findall(r'(\d+) =', znach(p, 'истинность')) if n not in miry]
        bedy += [('О09 атома нет', f'{f.stem}: {n}') for n in re.findall(r'\d+', znach(p, 'состав')) if n not in mesta]
    bedy += [('О10 круг в составе', n) for n in list(svyazi) if krug(n, svyazi)]
    return bedy


# proverit_vse: замечания всех карточек - вид беды и файл
def proverit_vse(teksty):
    bedy = []
    for f, t in teksty.items():
        for b in sverka.proverit(BLOK.search(t)[1], f.stem):
            bedy.append((re.sub(r' = 2\d{3}.*', '', b)[:60], f.stem))
    return bedy + ves_slovar({f: karta(BLOK.search(t)[1]) for f, t in teksty.items()})


# novoe_imya: имя файла - по id карточки (О02)
def novoe_imya(f, tekst):
    return f.with_name(znach(karta(BLOK.search(tekst)[1]), 'id') + '.md')


# telo_celo: ниже блока и выше него ничего не изменилось
def telo_celo(bylo, stalo):
    a, b = BLOK.search(bylo), BLOK.search(stalo)
    return bylo[:a.start()] == stalo[:b.start()] and bylo[a.end():] == stalo[b.end():]


# svodka: вид → сколько и пример
def svodka(pary):
    gruppy = defaultdict(list)
    for vid, imya in pary:
        gruppy[re.sub(r'(номер|убрано) [\d, →]+', r'\1 … ', vid)].append(imya)
    return [f'| {v} | {len(i)} | {i[0]} |' for v, i in sorted(gruppy.items(), key=lambda x: -len(x[1]))]


# otchet: таблица «было - стало» учителю
def otchet(bylo, stalo, pravki):
    para = [(p, f.stem) for f, spisok in pravki.items() for p in spisok]
    shapka = ['| что | карточек | пример |', '|---|---|---|']
    chasti = ['## Что меняет программа', *shapka, *svodka(para),
              '', '## Беды до перевода', *shapka, *svodka(proverit_vse(bylo)),
              '', '## Беды после перевода', *shapka, *svodka(proverit_vse({novoe_imya(f, t): t for f, t in stalo.items()}))]
    return '\n'.join(chasti)


# argumenty: ключи запуска
def argumenty():
    r = argparse.ArgumentParser()
    r.add_argument('--zapisat', action='store_true')
    return r.parse_args()


# glavnoe: прочесть → перевести → проверить → показать; писать только с --zapisat
def glavnoe():
    a = argumenty()
    bylo = prochest()
    if not any('\nкритичный:' in t for t in bylo.values()):
        raise SystemExit('карточки уже в новой записи - делать нечего')
    tipy = {'графа': 'элемент формы'}
    sreda = {'номера': novye_nomera(bylo), 'замены': zameny(bylo), 'сборка': prochest_sborku(), 'круги': prochest_krugi(), 'типы': tipy}
    itog = {f: perevesti(t, sreda) for f, t in bylo.items()}
    stalo = {f: t for f, (t, _) in itog.items()}
    print(f'карточек {len(bylo)}, изменится {sum(bylo[f] != stalo[f] for f in bylo)}, '
          f'тело цело у {sum(telo_celo(bylo[f], stalo[f]) for f in bylo)}')
    print(otchet(bylo, stalo, {f: p for f, (_, p) in itog.items()}))
    if a.zapisat:
        for f, t in stalo.items():
            f.unlink()
            novoe_imya(f, t).write_text(t, encoding='utf8')
    return stalo


if __name__ == '__main__':
    glavnoe()
