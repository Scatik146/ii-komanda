#!/usr/bin/env python3
# slovar: модуль словаря «Форто-Пролога», этап 1 — задание 021, части S1 и S2; этап 2а — задание 065, часть S3;
#   задание 066, часть S4 — случаи, которых не было в постановке
#   прочитать · проверить (О01–О07, О09–О11, О13–О16, О18, О19) · счёт «проверено» · реестр · найти · ворота наружу
# Запуск:
#   python3 ii-py/slovar/slovar.py proverit <папка> [--publichnyj] [--data ГГГГ-ММ-ДД] [--repozitorii <папка>]
#   python3 ii-py/slovar/slovar.py reestr <папка> [номер мира] [--data ГГГГ-ММ-ДД]
#   python3 ii-py/slovar/slovar.py najti <папка> <слово>
#   python3 ii-py/slovar/slovar.py vorota <папка> <номер> [номер мира] [--data ГГГГ-ММ-ДД] [--repozitorii <папка>]
# Слои снизу вверх: разбор файла → значения полей → словарь (карточки, номера, круги) → проверки-таблица →
#   счёт «проверено», реестр, поиск → ворота наружу → командная строка. Данные — вверху и между слоями, отдельно от слов.
# Только стандартная библиотека. Файлы читаются и пишутся в UTF-8 явно.
# Источники: spravka/postanovka.md § 4–9, 12; spravka/FORTO-PROLOG-YAZYK.md (грамматика).
import datetime
import os
import re
import subprocess
import sys


# =============================== Данные ===============================

# KLYUCHI: ключи блока «атом» по порядку раздела 5 постановки
KLYUCHI = ('id', 'тип', 'тема', 'описание', 'назначение', 'вход', 'выход', 'изменяет', 'истинность', 'срок',
           'годен до', 'источник', 'лицензия', 'доступ', 'статус', 'версия', 'автор', 'экспертиза', 'состав',
           'история', 'пример', 'контрпример', 'вид', 'обязательно', 'условие', 'архив')

# TIPY: закрытый список типов (Р47)
TIPY = ('факт', 'правило', 'утверждение', 'описание мира', 'абзац печатного материала', 'код', 'страница HTML',
        'данные', 'состояние игры', 'правило-условность', 'форма', 'элемент формы')

# TIPY_UTVERZHDENIJ: типы-утверждения — у них «истинность» записи по мирам; у остальных прочерк
TIPY_UTVERZHDENIJ = ('факт', 'правило', 'утверждение', 'описание мира', 'абзац печатного материала')

# UMOLCHANIYA: что программа подставляет по типу — постановка § 5, таблица «Поля, которые программа подставляет по типу»
UMOLCHANIYA = {
    'факт': {'изменяет': 'нет', 'состав': 'нет', 'экспертиза': '0'},
    'правило': {'изменяет': 'нет', 'состав': 'нет', 'экспертиза': '0'},
    'утверждение': {'изменяет': 'нет', 'состав': 'нет', 'экспертиза': '0'},
    'описание мира': {'изменяет': 'нет', 'экспертиза': '1'},
    'абзац печатного материала': {'изменяет': 'нет', 'состав': 'нет', 'экспертиза': '0'},
    'код': {'истинность': '—', 'состав': 'нет', 'экспертиза': '-1'},
    'страница HTML': {'истинность': '—', 'изменяет': 'нет', 'экспертиза': '-1'},
    'данные': {'истинность': '—', 'изменяет': 'нет', 'состав': 'нет', 'экспертиза': '-1'},
    'состояние игры': {'истинность': '—', 'изменяет': 'нет', 'состав': 'нет', 'экспертиза': '-1'},
    'правило-условность': {'изменяет': 'нет', 'истинность': '—', 'источник': '[А]', 'экспертиза': '-1', 'состав': 'нет'},
    'форма': {'истинность': '—', 'изменяет': 'нет', 'экспертиза': '-1'},
    'элемент формы': {'истинность': '—', 'изменяет': 'нет', 'состав': 'нет', 'экспертиза': '-1', 'обязательно': '0'},
}

# OBYAZATELNYE_VEZDE: поля «всегда», которые автор пишет у любого типа (раздел 5).
# «доступ» здесь нет: он считается по папке, поле может только закрыть сильнее (Р34).
OBYAZATELNYE_VEZDE = ('id', 'тип', 'тема', 'описание', 'назначение', 'вход', 'выход', 'статус', 'версия', 'автор', 'история')

# OBYAZATELNYE: обязательные поля карточки по типам после подстановки.
# «источник» у факта и абзаца спрашивает О16 (черновику молчит), поэтому здесь его нет.
OBYAZATELNYE = {
    'факт': OBYAZATELNYE_VEZDE + ('истинность',),
    'правило': OBYAZATELNYE_VEZDE + ('истинность', 'источник'),
    'утверждение': OBYAZATELNYE_VEZDE + ('истинность', 'источник'),
    'описание мира': OBYAZATELNYE_VEZDE + ('истинность', 'источник', 'состав'),
    'абзац печатного материала': OBYAZATELNYE_VEZDE + ('истинность',),
    'код': OBYAZATELNYE_VEZDE + ('изменяет',),
    'страница HTML': OBYAZATELNYE_VEZDE + ('состав',),
    'данные': OBYAZATELNYE_VEZDE,
    'состояние игры': OBYAZATELNYE_VEZDE,
    'правило-условность': OBYAZATELNYE_VEZDE,
    'форма': OBYAZATELNYE_VEZDE + ('состав',),
    'элемент формы': OBYAZATELNYE_VEZDE + ('вид',),
}

# POLYA_ELEMENTA_FORMY: только у элемента формы (Р38, Р59)
POLYA_ELEMENTA_FORMY = ('вид', 'обязательно', 'условие')

# POLYA_SSYLKI: обязательные поля ссылки на атом в архиве (Р68, Р95); «доступ» — если был в карточке
POLYA_SSYLKI = ('id', 'тип', 'тема', 'описание', 'назначение', 'вход', 'выход', 'изменяет', 'состав', 'архив')
POLYA_SSYLKI_VSE = POLYA_SSYLKI + ('доступ',)

# POLYA_KARTOCHKI: какие ключи может нести обычная карточка
POLYA_KARTOCHKI = tuple(p for p in KLYUCHI if p != 'архив')
POLYA_BEZ_ELEMENTA_FORMY = tuple(p for p in POLYA_KARTOCHKI if p not in POLYA_ELEMENTA_FORMY)

STATUSY = {'черновик': -1, 'автопроверка': 0, 'ручная проверка': 1}
TROICHNYE = ('1', '0', '-1')

# DOSTUPY: порядок доступа от открытого к закрытому (постановка § 8)
DOSTUPY = ('публичное', 'обезличенное', 'приватное')
DOSTUP_PAPKI = {'vhod': 'приватное', 'biblioteka': 'приватное'}  # постановка § 9; остальные папки публичные

TIPY_S_PRIMEROM = ('правило', 'описание мира', 'элемент формы')  # О13 (Р39, Р96)
TIPY_S_ISTOCHNIKOM = ('факт', 'абзац печатного материала')  # О16 (Р31, Р94)
POMETKI_REALNOSTI = ('[Н]', '[П]', '[В]', '[Д]')
POMETKI_DRUGOGO_MIRA = POMETKI_REALNOSTI + ('[А]',)

# PROVERKI_SSYLKI: какие проверки положены ссылке на архив (Р95, О19); PROVERKI_PO_SMYSLU молчат черновику (Р92)
PROVERKI_SSYLKI = ('О01', 'О02', 'О03', 'О04', 'О05', 'О09', 'О10', 'О14', 'О18', 'О19')
PROVERKI_PO_SMYSLU = ('О13', 'О16')

# Образцы значений (грамматика § 1)
RE_KARTOCHKA = re.compile(r'^\d+-')  # имя файла-карточки: цифры и дефис
RE_NOMER = re.compile(r'^(\d{4,})-')  # номер: четыре цифры или больше, затем дефис
RE_CHISLO = re.compile(r'^\d+$')
RE_ID = re.compile(r'^\d{4,}-[a-z][a-z0-9-]*$')  # NNNN-imya: строчная латиница, цифры, дефис
RE_ZAPIS_ISTINNOSTI = re.compile(r'^(\d{4,})\s*=\s*(-1|0|1)$')
RE_NOMER_V_SPISKE = re.compile(r'^\d{4,}$')
RE_DATA = re.compile(r'^\d{4}-\d{2}-\d{2}$')
RE_SOSTAV = re.compile(r'^(нет|\d{4,}(\s*,\s*\d{4,})*)$')
RE_ARHIV = re.compile(r'^[^|\s][^|]* \| [^|\s][^|]* \| [^|\s][^|]*$')  # репозиторий | коммит | путь
RE_KOMMIT = re.compile(r'^[0-9a-f]{7,40}$')  # номер коммита в адресе архива: 7–40 знаков 0-9a-f
KOMMIT_DISK = '—'  # коммит «—» в адресе архива: атом лежит в архивном словаре, файл читается с диска
RE_POLE = re.compile(r'^([^:]+):(.*)$')  # строка блока «ключ: значение»
RE_POMETKA = re.compile(r'^\[[^\]]*\]')
RE_ISTOCHNIK = re.compile(r'^(\[[НПВДА]\] .+|\[А\]|\[0\])$')  # пометка, пробел и текст; [А] и [0] — ещё и одни
RE_VERSIYA = re.compile(r'^\d{4}-\d{2}-\d{2} \| [^|]+$')  # «дата | кто»: кто не пуст и без «|» (грамматика: значение-версия)


# =============================== Слой 1. Разбор файла ===============================

# pusto: пустой разбор блока — когда блока «атом» в файле нет
def pusto():
    return {'polya': {}, 'povtory': [], 'lishnie': [], 'istoriya': [], 'istoriya_slomana': False}


# gruppa_ili_none: группа совпадения, или None, если совпадения нет
def gruppa_ili_none(sovpadenie, nomer=0):
    itog = None
    if sovpadenie is not None:
        itog = sovpadenie.group(nomer)
    return itog


# nomer_iz_imeni: номер в начале имени файла или папки; меньше четырёх цифр — None
def nomer_iz_imeni(imya):
    nomer = gruppa_ili_none(RE_NOMER.match(imya), 1)
    itog = None
    if nomer is not None:
        itog = int(nomer)
    return itog


# razobrat_zapis: строка «- дата | кто | что» → запись истории; не по образцу — None
def razobrat_zapis(stroka):
    chasti = stroka[2:].split(' | ', 2)
    zapis = None
    if len(chasti) == 3 and RE_DATA.fullmatch(chasti[0].strip()) and chasti[1].strip():
        zapis = {'дата': chasti[0].strip(), 'кто': chasti[1].strip(), 'что': chasti[2].strip()}
    return zapis


# zapis_istorii: запись истории, только если мы внутри поля «история»
def zapis_istorii(stroka, v_istorii):
    zapis = None
    if v_istorii and stroka.startswith('- '):
        zapis = razobrat_zapis(stroka)
    return zapis


# vid_stroki: чем является строка блока — ('zapis', запись), ('pole', (ключ, значение)) или ('lishnyaya', строка)
def vid_stroki(stroka, v_istorii):
    vid, dannye = 'lishnyaya', stroka
    zapis = zapis_istorii(stroka, v_istorii)
    sovpadenie = RE_POLE.match(stroka)
    if zapis is not None:
        vid, dannye = 'zapis', zapis
    elif not stroka.startswith('- ') and sovpadenie is not None:
        vid, dannye = 'pole', (sovpadenie.group(1).strip(), sovpadenie.group(2).strip())
    return vid, dannye


# dobavit_pole: кладёт поле в разбор, повтор — в список повторов; говорит, началась ли здесь история
def dobavit_pole(blok, pole):
    klyuch, znachenie = pole
    v_istorii = False
    if klyuch in blok['polya']:
        blok['povtory'].append(klyuch)
    else:
        blok['polya'][klyuch] = znachenie
        v_istorii = (klyuch == 'история')
    return v_istorii


# dobavit_lishnyuyu: запоминает лишнюю строку блока; внутри истории — история сломана
def dobavit_lishnyuyu(blok, stroka, v_istorii):
    blok['lishnie'].append(stroka)
    if v_istorii:
        blok['istoriya_slomana'] = True
    return v_istorii


# razobrat_blok: строки блока «атом» → поля, повторы, лишние строки, история
def razobrat_blok(stroki):
    blok = pusto()
    v_istorii = False
    for ishodnaya in stroki:
        vid, dannye = vid_stroki(ishodnaya.strip(), v_istorii)
        if vid == 'zapis':
            blok['istoriya'].append(dannye)
        elif vid == 'pole':
            v_istorii = dobavit_pole(blok, dannye)
        else:
            v_istorii = dobavit_lishnyuyu(blok, dannye, v_istorii)
    return blok


# sleduyushchaya_ograda: номер строки с закрывающей оградой после начала блока; нет — конец файла
def sleduyushchaya_ograda(stroki, nachalo):
    konec = len(stroki)
    for i in range(nachalo + 1, len(stroki)):
        if stroki[i].strip() == '```':
            konec = i
            break
    return konec


# razbor — разбор файла, одна форма у всех:
#   blokov — сколько блоков «атом»; blok — разбор первого блока; soderzhanie — текст ниже блока;
#   ne_utf8 — файл не в UTF-8: блока «атом» нет (О01), в реестр и поиск файл не попадает
# pustoj_razbor: пустой разбор файла — блока «атом» нет, текст ниже блока пуст
def pustoj_razbor():
    return {'blokov': 0, 'blok': pusto(), 'soderzhanie': '', 'ne_utf8': False}


# razobrat_tekst: текст файла → разбор
def razobrat_tekst(tekst):
    stroki = tekst.split('\n')
    nachala = [i for i, s in enumerate(stroki) if s.strip() == '```атом']
    razbor = pustoj_razbor()
    if nachala:
        konec = sleduyushchaya_ograda(stroki, nachala[0])
        razbor['blokov'] = len(nachala)
        razbor['blok'] = razobrat_blok(stroki[nachala[0] + 1:konec])
        razbor['soderzhanie'] = '\n'.join(stroki[konec + 1:])
    return razbor


# bez_nulej: текст, в котором нет нулевого байта; есть — None: так читался бы UTF-16 без BOM, а это не UTF-8
def bez_nulej(tekst):
    itog = tekst
    if itog is not None and '\x00' in itog:
        itog = None
    return itog


# tekst_fajla: файл → текст в UTF-8 (с BOM или без); файл не в UTF-8 или с нулевым байтом — None
def tekst_fajla(put):
    tekst = None
    try:
        with open(put, encoding='utf-8-sig') as fajl:
            tekst = fajl.read()
    except UnicodeDecodeError:
        pass
    return bez_nulej(tekst)


# razobrat_fajla: файл → разбор (UTF-8, с BOM или без); файл не в UTF-8 — блока «атом» нет и помечено ne_utf8
def razobrat_fajla(put):
    tekst = tekst_fajla(put)
    razbor = pustoj_razbor()
    if tekst is None:
        razbor['ne_utf8'] = True
    else:
        razbor = razobrat_tekst(tekst)
    return razbor


# podstavit_umolchaniya: подставляет поля типа, одинаковые у всех атомов типа; ссылке на архив не подставляются
def podstavit_umolchaniya(polya):
    kartochka = dict(polya)
    if 'архив' not in polya and polya.get('тип') in UMOLCHANIYA:
        for klyuch, znachenie in UMOLCHANIYA[polya['тип']].items():
            kartochka.setdefault(klyuch, znachenie)
    return kartochka


# kartochka_iz_razbora: разбор файла → карточка: словарь «ключ → значение», «история» — список записей
def kartochka_iz_razbora(razbor):
    kartochka = podstavit_umolchaniya(razbor['blok']['polya'])
    if 'история' in kartochka:
        kartochka['история'] = razbor['blok']['istoriya']
    return kartochka


# prochitat: файл → карточка (с умолчаниями типа) и содержание — текст ниже блока
def prochitat(put):
    razbor = razobrat_fajla(put)
    return kartochka_iz_razbora(razbor), razbor['soderzhanie']


# =============================== Слой 2. Значения полей ===============================

# perechen_po_obrazcu: значение-перечень через запятую → совпадения с образцом; хоть одна часть не по образцу — None
def perechen_po_obrazcu(znachenie, obrazec):
    sovpadeniya = [obrazec.fullmatch(chast.strip()) for chast in znachenie.split(',')]
    itog = None
    if None not in sovpadeniya:
        itog = sovpadeniya
    return itog


# spisok_istinnosti: значение «истинность» → {мир: значение}; прочерк — пусто; не по образцу — None
def spisok_istinnosti(znachenie):
    itog = {}
    if znachenie.strip() != '—':
        sovpadeniya = perechen_po_obrazcu(znachenie, RE_ZAPIS_ISTINNOSTI)
        if sovpadeniya is None:
            itog = None
        else:
            itog = {int(m.group(1)): int(m.group(2)) for m in sovpadeniya}
    return itog


# spisok_sostava: значение «состав» → список номеров; «нет» — пустой; не по образцу — None
def spisok_sostava(znachenie):
    itog = None
    if znachenie.strip() == 'нет':
        itog = []
    else:
        sovpadeniya = perechen_po_obrazcu(znachenie, RE_NOMER_V_SPISKE)
        if sovpadeniya is not None:
            itog = [int(m.group(0)) for m in sovpadeniya]
    return itog


# nomera_chastej: номера частей по «состав» карточки; поля нет или запись не по образцу (об этом говорит О05) — пусто
def nomera_chastej(kartochka):
    return spisok_sostava(kartochka.get('состав', 'нет')) or []


# chasti_statusa: значение «статус» → (значение, дата, кто); не три части или первое слово не из списка — None
def chasti_statusa(znachenie):
    chasti = [chast.strip() for chast in znachenie.split(' | ')]
    itog = None
    if len(chasti) == 3 and all(chasti) and chasti[0] in STATUSY:
        itog = tuple(chasti)
    return itog


# pometka_istochnika: пометка в начале источника («[Н]», «[А]», «[0]»…); нет — пустая строка
def pometka_istochnika(kartochka):
    sovpadenie = RE_POMETKA.match(kartochka.get('источник', '').strip())
    itog = ''
    if sovpadenie is not None:
        itog = sovpadenie.group(0)
    return itog


# dostup_po_papke: доступ по папке, где лежит атом (постановка § 9): vhod и biblioteka приватны, остальные публичны
def dostup_po_papke(put_ot):
    dostup = 'публичное'
    for papka in put_ot.replace('\\', '/').split('/')[:-1]:
        if papka in DOSTUP_PAPKI:
            dostup = DOSTUP_PAPKI[papka]
    return dostup


# =============================== Слой 3. Словарь ===============================

# tsep_mirov: номера папок-миров в пути файла, от ближайшей к Реальности
def tsep_mirov(put_ot):
    miry = []
    for chast in put_ot.replace('\\', '/').split('/')[:-1]:
        nomer = nomer_iz_imeni(chast)
        if nomer is not None:
            miry.insert(0, nomer)
    return miry


# mir_i_opora: мир карточки — ближайшая папка-мир; опора мира — папка-мир над ним; Реальность опирается сама на себя
def mir_i_opora(tsep):
    mir = opora = None
    if tsep:
        mir, opora = tsep[0], tsep[0]
        if len(tsep) > 1:
            opora = tsep[1]
    return mir, opora


# K — карточка в словаре, одна форма у всех:
#   put, put_ot — путь к файлу и путь внутри словаря; imja — имя файла; nomer — номер из имени файла или None
#   tsep_mirov — мир карточки и опоры до Реальности; mir, opora — мир карточки и опора этого мира
#   realnost — карточка Реальности (её папка-мир — самая внешняя); ssylka — ссылка на атом в архиве
#   razbor — разбор файла (слой 1); kartochka — поля с умолчаниями типа; povtor — путь файла, занявшего этот номер
# kartochka_iz_fajla: файл → карточка словаря K
def kartochka_iz_fajla(put, put_ot):
    razbor = razobrat_fajla(put)
    tsep = tsep_mirov(put_ot)
    mir, opora = mir_i_opora(tsep)
    nomer = nomer_iz_imeni(os.path.basename(put))
    realnost = bool(tsep) and nomer == tsep[0] and len(tsep) == 1
    return {'put': put, 'put_ot': put_ot, 'imja': os.path.basename(put), 'nomer': nomer, 'tsep_mirov': tsep,
            'mir': mir, 'opora': opora, 'realnost': realnost, 'ssylka': 'архив' in razbor['blok']['polya'],
            'razbor': razbor, 'kartochka': kartochka_iz_razbora(razbor), 'povtor': None}


# kartochki_papki: карточки одной папки — (имя файла, путь внутри словаря)
def kartochki_papki(papka_tek, imena, papka):
    fajly = []
    for imya in imena:
        if imya.endswith('.md') and RE_KARTOCHKA.match(imya):
            fajly.append((imya, os.path.relpath(os.path.join(papka_tek, imya), papka)))
    return fajly


# najti_fajly: карточки словаря — файлы .md, чьё имя начинается с цифр и дефиса; остальное пропускается молча
def najti_fajly(papka):
    if not os.path.isdir(papka):
        raise FileNotFoundError(papka)
    fajly = []
    for papka_tek, podpapki, imena in os.walk(papka):
        fajly += kartochki_papki(papka_tek, imena, papka)
    return sorted(fajly)


# zanyat_nomer: очередной файл с номером: кто владеет номером, какая ссылка — пара к атому в архиве (Р95), кто повтор
def zanyat_nomer(mesto, k):
    vladelec = mesto['vladelec']
    if vladelec is None:
        mesto['vladelec'] = k
    elif k['ssylka'] and not vladelec['ssylka'] and not mesto['para']:
        mesto['para'] = True
    elif not k['ssylka'] and vladelec['ssylka']:
        mesto['vladelec'], mesto['para'] = k, True
    else:
        mesto['povtory'].append(k)


# ukazatel_po_nomeru: для каждого номера — владелец, пара «ссылка — атом», повторы
def ukazatel_po_nomeru(kartochki):
    mesta = {}
    for k in kartochki:
        if k['nomer'] is not None:
            zanyat_nomer(mesta.setdefault(k['nomer'], {'vladelec': None, 'para': False, 'povtory': []}), k)
    return mesta


# pometit_povtory: повторам номера — путь владельца; выдаёт указатель «номер → владелец»
def pometit_povtory(mesta):
    po_nomeru = {}
    for nomer, mesto in mesta.items():
        po_nomeru[nomer] = mesto['vladelec']
        for k in mesto['povtory']:
            k['povtor'] = mesto['vladelec']['put_ot'].replace('\\', '/')
    return po_nomeru


# chasti_v_slovare: карточки частей по номерам состава, которые есть в словаре (владелец номера, как у проверок)
def chasti_v_slovare(s, nomera):
    return [s['po_nomeru'][n] for n in nomera if n in s['po_nomeru']]


# sosedi_sostava: граф состава «номер → номера частей», только для атомов с составом по образцу
def sosedi_sostava(kartochki, po_nomeru):
    sosedi = {}
    for k in kartochki:
        nomera = spisok_sostava(k['kartochka'].get('состав', 'нет'))
        if nomera and k['nomer'] is not None:
            sosedi[k['nomer']] = [n for n in nomera if n in po_nomeru]
    return sosedi


# perevernut: граф наоборот — «номер → у кого он в составе»
def perevernut(sosedi):
    obratnye = {}
    for nomer, chasti in sosedi.items():
        for chast in chasti:
            obratnye.setdefault(chast, []).append(nomer)
    return obratnye


# obojti_ot: обход в глубину от корня → номера в порядке выхода; vidennye — уже пройденные (пополняется)
def obojti_ot(koren, sosedi, vidennye):
    stek = [(koren, iter(sosedi.get(koren, ())))]
    vyhody = []
    vidennye.add(koren)
    while stek:
        nomer, sleduyushchie = stek[-1]
        sled = next(sleduyushchie, None)
        if sled is None:
            vyhody.append(nomer)
            stek.pop()
        elif sled not in vidennye:
            vidennye.add(sled)
            stek.append((sled, iter(sosedi.get(sled, ()))))
    return vyhody


# poryadok_vyhoda: все номера графа в порядке выхода из обхода в глубину
def poryadok_vyhoda(sosedi):
    vidennye = set()
    poryadok = []
    for nomer in sorted(sosedi):
        if nomer not in vidennye:
            poryadok += obojti_ot(nomer, sosedi, vidennye)
    return poryadok


# komponenty: компоненты сильной связности графа состава (Косараю: прямой обход, обратный — в обратном порядке)
def komponenty(sosedi):
    obratnye = perevernut(sosedi)
    vidennye = set()
    spisok = []
    for nomer in reversed(poryadok_vyhoda(sosedi)):
        if nomer not in vidennye:
            spisok.append(obojti_ot(nomer, obratnye, vidennye))
    return spisok


# krugi_ot: простые круги через nachalo по доступным номерам; put — пройденный путь от nachalo
def krugi_ot(nachalo, tekushchij, dostupnye, sosedi, put):
    krugi = []
    for sled in sosedi.get(tekushchij, ()):
        if sled == nachalo:
            krugi.append(put + [nachalo])
        elif sled in dostupnye and sled not in put:
            krugi += krugi_ot(nachalo, sled, dostupnye, sosedi, put + [sled])
    return krugi


# krugi_komponenty: простые круги компоненты; каждый круг начинается с наименьшего своего номера
def krugi_komponenty(chleny, sosedi):
    krugi = []
    for nachalo in sorted(chleny):
        dostupnye = [n for n in chleny if n >= nachalo]
        krugi += krugi_ot(nachalo, nachalo, dostupnye, sosedi, [nachalo])
    return krugi


# komponenty_s_krugom: компоненты графа состава, в которых есть круг, — из больше одного номера или с самоссылкой
def komponenty_s_krugom(sosedi):
    return [chleny for chleny in komponenty(sosedi) if len(chleny) > 1 or chleny[0] in sosedi.get(chleny[0], ())]


# najti_krugi: все простые круги состава словаря (пути номеров)
def najti_krugi(kartochki, po_nomeru):
    sosedi = sosedi_sostava(kartochki, po_nomeru)
    krugi = []
    for chleny in komponenty_s_krugom(sosedi):
        krugi += krugi_komponenty(chleny, sosedi)
    return krugi


# S — словарь, одна форма у всех:
#   kartochki — карточки K по порядку «имя файла, путь»; po_nomeru — номер → владелец номера (карточка K)
#   ssylka_po_nomeru — номер → ссылка на архив с этим номером (карточка K): стоит в месте атома, а сам атом — в архиве
#   krugi — круги состава (пути номеров); publichnyj — ключ --publichnyj
#   repozitorii — папка репозиториев для адресов архива (О19): ключ --repozitorii, без него — на два уровня выше словаря
#   atomi_arhiva — номер ссылки → атом по её адресу (карточка с умолчаниями типа или None); пуст, заполняется при первом
#     счёте «проверено» атома со ссылкой-частью: адрес каждой ссылки читается один раз на словарь
# nad_slovarem: папка репозиториев по умолчанию — на два уровня выше словаря (…/ii-komanda/slovar → …/)
def nad_slovarem(papka):
    return os.path.dirname(os.path.dirname(os.path.abspath(papka)))


# ssylki_po_nomeru: номер → ссылка на архив с этим номером; у пары «ссылка — атом» владельцем номера остаётся атом
def ssylki_po_nomeru(kartochki):
    return {k['nomer']: k for k in kartochki if k['ssylka'] and k['nomer'] is not None}


# chitat_slivar: папка словаря → словарь S; repozitorii — папка репозиториев для адресов архива
def chitat_slivar(papka, repozitorii=None):
    kartochki = [kartochka_iz_fajla(os.path.join(papka, put_ot), put_ot) for imja, put_ot in najti_fajly(papka)]
    po_nomeru = pometit_povtory(ukazatel_po_nomeru(kartochki))
    return {'kartochki': kartochki, 'po_nomeru': po_nomeru, 'ssylka_po_nomeru': ssylki_po_nomeru(kartochki),
            'krugi': najti_krugi(kartochki, po_nomeru), 'publichnyj': False, 'atomi_arhiva': {},
            'repozitorii': repozitorii or nad_slovarem(papka)}


# chitannye: карточки, чей файл прочитан в UTF-8; непрочитанный знает только проверка (О01) — в реестр и поиск не входит
def chitannye(kartochki):
    return [k for k in kartochki if not k['razbor']['ne_utf8']]


# в месте атома стоит ссылка на архив — берётся она, иначе владелец номера; атома нет — None
# karta_v_meste: карточка атома с номером так, как он стоит в словаре
def karta_v_meste(s, nomer):
    return s['ssylka_po_nomeru'].get(nomer) or s['po_nomeru'].get(nomer)


# Одно слово на всех: им мир спрашивают О07, ворота и «reestr <мир>»; папка мира без карточки — ещё не мир (§ 3: мир — атом).
# Карточка берётся в месте атома: мир в архиве — там стоит ссылка, и цепочка опор мира — по месту ссылки (Р73)
# kartochka_mira: карточка мира — карточка в месте его номера типа «описание мира»; мира в словаре нет — None
def kartochka_mira(s, mir):
    karta = karta_v_meste(s, mir)
    itog = None
    if karta is not None and karta['kartochka'].get('тип') == 'описание мира':
        itog = karta
    return itog


# =============================== Слой 4. Проверки ===============================
# Каждое слово проверки: (карточка K, словарь S) → список словарей-параметров текста; пустой список — ошибки нет.
# «Одна поломка — одна строка»: нет поля или значение не из списка — слово молчит.

# esli: одно пустое нарушение, если условие верно, иначе ничего
def esli(uslovie):
    oshibki = []
    if uslovie:
        oshibki = [{}]
    return oshibki


# status_govorit: статус читается и это не черновик — проверки по смыслу могут спрашивать (Р92)
def status_govorit(k):
    chasti = chasti_statusa(k['kartochka'].get('статус', ''))
    return chasti is not None and chasti[0] != 'черновик'


# godna_proverka: положена ли проверка карточке: без блока — только О01; ссылке — её список (Р95); черновику молчат О13 и О16
def godna_proverka(k, kod):
    godna = True
    if k['razbor']['blokov'] == 0:
        godna = (kod == 'О01')
    elif k['ssylka']:
        godna = kod in PROVERKI_SSYLKI
    elif kod in PROVERKI_PO_SMYSLU:
        godna = status_govorit(k)
    return godna


# bloka_net: О01 — в файле нет блока «атом»; файл не в UTF-8 читается так же
def bloka_net(k, s):
    return esli(k['razbor']['blokov'] == 0)


# blokov_bolshe: О01 — в файле больше одного блока «атом»
def blokov_bolshe(k, s):
    return esli(k['razbor']['blokov'] > 1)


# id_ne_sovpadaet: О02 — id не по образцу «NNNN-imya» или не совпадает с именем файла
def id_ne_sovpadaet(k, s):
    ident = k['kartochka'].get('id')
    return esli(ident is not None and (RE_ID.fullmatch(ident) is None or ident != os.path.splitext(k['imja'])[0]))


# nomer_zanyat: О03 — номер карточки занят другим файлом (пара «ссылка — её атом в архиве» — не повтор, Р95)
def nomer_zanyat(k, s):
    oshibki = []
    if k['povtor'] is not None:
        oshibki = [{'nomer': f"{k['nomer']:04d}", 'zanyal': k['povtor']}]
    return oshibki


# razreshennye_polya: какие ключи может нести карточка: ссылке — её список; вид, обязательно, условие — только элементу формы
def razreshennye_polya(k):
    razreshennye = POLYA_KARTOCHKI
    tip = k['kartochka'].get('тип')
    if k['ssylka']:
        razreshennye = POLYA_SSYLKI_VSE
    elif tip in TIPY and tip != 'элемент формы':
        razreshennye = POLYA_BEZ_ELEMENTA_FORMY
    return razreshennye


# nachalo_stroki: первое слово строки, без маркера списка «- » — для текста «лишнее поле <начало строки>»
def nachalo_stroki(stroka):
    slova = stroka.strip().lstrip('-').split()
    itog = ''
    if slova:
        itog = slova[0]
    return itog


# net_polya: О04 — обязательных полей нет после подстановки умолчаний; у ссылки — её обязательные (Р95)
def net_polya(k, s):
    nuzhnye = OBYAZATELNYE.get(k['kartochka'].get('тип'), OBYAZATELNYE_VEZDE)
    if k['ssylka']:
        nuzhnye = POLYA_SSYLKI
    return [{'klyuch': p} for p in nuzhnye if p not in k['kartochka']]


# lishnee_pole: О04 — ключи не из раздела 5 или не своего типа и строки блока, которые не поле и не запись истории
def lishnee_pole(k, s):
    razreshennye = razreshennye_polya(k)
    oshibki = [{'klyuch': p} for p in k['razbor']['blok']['polya'] if p not in razreshennye]
    oshibki += [{'klyuch': nachalo_stroki(stroka)} for stroka in k['razbor']['blok']['lishnie']]
    return oshibki


# pole_povtoreno: О04 — ключ записан в блоке больше одного раза
def pole_povtoreno(k, s):
    return [{'klyuch': p} for p in k['razbor']['blok']['povtory']]


# SPISKI_ZNACHENIJ: у каких полей значение — закрытый список (постановка § 5); у ссылки спрашиваются только тип и доступ
SPISKI_ZNACHENIJ = {'тип': TIPY, 'доступ': DOSTUPY, 'экспертиза': TROICHNYE, 'обязательно': TROICHNYE}
SPISKI_SSYLKI = ('тип', 'доступ')


# spiski_kartochki: закрытые списки, которые спрашиваются у этой карточки
def spiski_kartochki(k):
    spiski = SPISKI_ZNACHENIJ
    if k['ssylka']:
        spiski = {p: SPISKI_ZNACHENIJ[p] for p in SPISKI_SSYLKI}
    return spiski


# znachenie_ne_iz_spiska: О05 — поле с закрытым списком значений содержит другое значение
def znachenie_ne_iz_spiska(k, s):
    oshibki = []
    for klyuch, spisok in spiski_kartochki(k).items():
        znachenie = k['kartochka'].get(klyuch)
        if znachenie is not None and znachenie not in spisok:
            oshibki.append({'klyuch': klyuch, 'znachenie': znachenie})
    return oshibki


# OBRAZCY_ZNACHENIJ: у каких полей значение — по образцу (грамматика § 1)
OBRAZCY_ZNACHENIJ = {'срок': re.compile(r'^(\d{4}-\d{2}-\d{2}|неизвестен)$'), 'версия': RE_VERSIYA, 'состав': RE_SOSTAV,
                     'архив': RE_ARHIV, 'источник': RE_ISTOCHNIK}


# znachenie_ne_po_obrazcu: О05 — срок, версия, состав, архив или источник не по образцу значения
def znachenie_ne_po_obrazcu(k, s):
    oshibki = []
    for klyuch, obrazec in OBRAZCY_ZNACHENIJ.items():
        znachenie = k['kartochka'].get(klyuch)
        if znachenie is not None and obrazec.fullmatch(znachenie.strip()) is None:
            oshibki.append({'klyuch': klyuch, 'znachenie': znachenie})
    return oshibki


# chasti_ne_po_obrazcu: части перечня через запятую, которые не по образцу
def chasti_ne_po_obrazcu(znachenie, obrazec):
    return [chast.strip() for chast in znachenie.split(',') if obrazec.fullmatch(chast.strip()) is None]


# istinnost_ne_po_obrazcu: О05 — записи истинности не вида «NNNN = 1 | 0 | -1» и не прочерк; поля нет — молчит
def istinnost_ne_po_obrazcu(k, s):
    znachenie = k['kartochka'].get('истинность')
    oshibki = []
    if znachenie is not None and znachenie.strip() != '—':
        oshibki = [{'klyuch': 'истинность', 'znachenie': chast} for chast in chasti_ne_po_obrazcu(znachenie, RE_ZAPIS_ISTINNOSTI)]
    return oshibki


# ekspertiza_protiv_pravdy: О05 — «экспертиза: -1» при «0001 = 1» у утверждения: правда о реальном мире (Р36)
def ekspertiza_protiv_pravdy(k, s):
    zapisi = spisok_istinnosti(k['kartochka'].get('истинность', ''))
    pravda = zapisi is not None and zapisi.get(1) == 1 and k['kartochka'].get('тип') in TIPY_UTVERZHDENIJ
    return esli(pravda and k['kartochka'].get('экспертиза') == '-1')


# istinnost_ne_togo_tipa: О06 — утверждение без записей по мирам или не-утверждение с записью (условность ждёт прочерк, Р40)
def istinnost_ne_togo_tipa(k, s):
    tip = k['kartochka'].get('тип')
    zapisi = spisok_istinnosti(k['kartochka'].get('истинность', ''))
    oshibki = []
    if tip in TIPY and zapisi is not None:
        if tip in TIPY_UTVERZHDENIJ and not zapisi:
            oshibki = [{'tip': tip, 'dolzhna': '1, 0, -1'}]
        elif tip not in TIPY_UTVERZHDENIJ and zapisi:
            oshibki = [{'tip': tip, 'dolzhna': '—'}]
    return oshibki


# spisok_mirov_bez_mira: записи истинности, чей мир не карточка «описание мира» или самоссылка не Реальности
def spisok_mirov_bez_mira(k, s, zapisi):
    oshibki = []
    for mir in zapisi:
        na_sebya = mir == k['nomer'] and not k['realnost']
        if kartochka_mira(s, mir) is None or na_sebya:
            oshibki.append({'nomer': f'{mir:04d}'})
    return oshibki


# mira_net: О07 — мир из «истинность» не существует как мир, или атом ссылается на себя, не будучи Реальностью (Д2)
def mira_net(k, s):
    zapisi = spisok_istinnosti(k['kartochka'].get('истинность', ''))
    oshibki = []
    if zapisi is not None:
        oshibki = spisok_mirov_bez_mira(k, s, zapisi)
    return oshibki


# atoma_net: О09 — в составе названы номера, которых нет в словаре
def atoma_net(k, s):
    nomera = spisok_sostava(k['kartochka'].get('состав', 'нет'))
    oshibki = []
    if nomera is not None:
        oshibki = [{'nomer': f'{n:04d}'} for n in nomera if n not in s['po_nomeru']]
    return oshibki


# krug_v_sostave: О10 — круг состава, начатый номером этой карточки; строка — у наименьшего номера круга
def krug_v_sostave(k, s):
    puti = [krug for krug in s['krugi'] if krug[0] == k['nomer']]
    return [{'put': ' → '.join(f'{n:04d}' for n in krug)} for krug in puti]


# status_ne_po_obrazcu: О11 — статус не из трёх частей «значение | дата | кто» или первое слово не из списка
def status_ne_po_obrazcu(k, s):
    return esli('статус' in k['kartochka'] and chasti_statusa(k['kartochka']['статус']) is None)


# net_primera: О13 — у правила, мира и элемента формы нет примера (Р39, Р96)
def net_primera(k, s):
    return esli(k['kartochka'].get('тип') in TIPY_S_PRIMEROM and 'пример' not in k['kartochka'])


# net_kontrprimera: О13 — у правила, мира и элемента формы нет контрпримера (Р39, Р96)
def net_kontrprimera(k, s):
    return esli(k['kartochka'].get('тип') in TIPY_S_PRIMEROM and 'контрпример' not in k['kartochka'])


# uroven_dostupa: доступ карточки числом 0–2: поле «доступ» или папка, сильнее из двух; поле не из списка — None
def uroven_dostupa(k):
    pole = k['razbor']['blok']['polya'].get('доступ')
    papka = DOSTUPY.index(dostup_po_papke(k['put_ot']))
    uroven = papka
    if pole in DOSTUPY:
        uroven = max(papka, DOSTUPY.index(pole))
    elif pole is not None:
        uroven = None
    return uroven


# uroveni_chastej: уровни доступа частей состава, которые есть в словаре и у которых доступ читается
def uroveni_chastej(s, nomera):
    urovni = []
    for chast in chasti_v_slovare(s, nomera):
        if uroven_dostupa(chast) is not None:
            urovni.append(uroven_dostupa(chast))
    return urovni


# dostup_slabee_chastej: О14 — доступ составного атома слабее доступа самой закрытой части
def dostup_slabee_chastej(k, s):
    nomera = spisok_sostava(k['kartochka'].get('состав', 'нет'))
    svoj = uroven_dostupa(k)
    oshibki = []
    if nomera and svoj is not None:
        chasti = uroveni_chastej(s, nomera)
        if chasti and max(chasti) > svoj:
            oshibki = [{'v_sostave': DOSTUPY[max(chasti)], 'atom': DOSTUPY[svoj]}]
    return oshibki


# sravnit_s_istoriej: последняя запись истории против даты и «кто» статуса
def sravnit_s_istoriej(zapisi, chasti):
    oshibki = [{}]
    if zapisi and (zapisi[-1]['дата'], zapisi[-1]['кто']) == (chasti[1], chasti[2]):
        oshibki = []
    return oshibki


# istoriya_ne_sovpadaet: О15 — в истории нет записи или последняя расходится со статусом; версию не трогает (Р41)
def istoriya_ne_sovpadaet(k, s):
    kartochka = k['kartochka']
    chasti = chasti_statusa(kartochka.get('статус', ''))
    slomana = k['razbor']['blok']['istoriya_slomana']
    oshibki = []
    if 'история' in kartochka and chasti is not None and not slomana:
        oshibki = sravnit_s_istoriej(kartochka['история'], chasti)
    return oshibki


# kakoj_istochnik_nuzhen: факту или абзацу с истинностью 1/-1 нужен источник: о Реальности или о другом мире; иначе None
def kakoj_istochnik_nuzhen(k):
    vid = None
    zapisi = spisok_istinnosti(k['kartochka'].get('истинность', ''))
    if k['kartochka'].get('тип') in TIPY_S_ISTOCHNIKOM and zapisi:
        vid = 'nikakoj'
        if zapisi.get(1) in (1, -1):
            vid = 'реальность'
        elif 1 in zapisi.values() or -1 in zapisi.values():
            vid = 'другой мир'
    return vid


# istochnik_po_obrazcu: записан ли «источник» по образцу значения (иначе говорит О05); поля нет — записан
def istochnik_po_obrazcu(kartochka):
    itog = True
    znachenie = kartochka.get('источник')
    if znachenie is not None:
        itog = RE_ISTOCHNIK.fullmatch(znachenie.strip()) is not None
    return itog


# istochnik_ne_podoshel: источника нет или его пометка не из нужных; записанный неверно источник — дело О05, О16 молчит
def istochnik_ne_podoshel(k, pometki):
    kartochka = k['kartochka']
    itog = 'источник' not in kartochka
    if not itog:
        itog = istochnik_po_obrazcu(kartochka) and pometka_istochnika(kartochka) not in pometki
    return itog


# istochnik_o_realnosti: О16 — факту или абзацу с «0001 = 1» или «0001 = -1» нужен источник [Н], [П], [В] или [Д] (Р31, Р94)
def istochnik_o_realnosti(k, s):
    return esli(kakoj_istochnik_nuzhen(k) == 'реальность' and istochnik_ne_podoshel(k, POMETKI_REALNOSTI))


# istochnik_o_drugom_mire: О16 — тому же с 1 или -1 в другом мире хватает и [А] (Р89)
def istochnik_o_drugom_mire(k, s):
    return esli(kakoj_istochnik_nuzhen(k) == 'другой мир' and istochnik_ne_podoshel(k, POMETKI_DRUGOGO_MIRA))


# privatnyj_v_publichnom: О18 — приватный атом в словаре, который объявлен публичным (--publichnyj)
def privatnyj_v_publichnom(k, s):
    return esli(s['publichnyj'] and uroven_dostupa(k) == DOSTUPY.index('приватное'))


# ---- О19: адрес архива «репозиторий | коммит | путь» ----
# Репозитории лежат рядом в одной папке (s['repozitorii']). Коммит «—» — файл на диске; коммит-номер — из местного git.
# Итог поиска по адресу — пара (открылся ли, текст файла или None): не открылся — «адрес не открывается»;
# открылся, а текста нет или это не тот атом — «атома по адресу нет».
# Тот атом — файл <id>.md (Д1), в нём ровно один блок «атом», не ссылка снова, id и тип те же, что у ссылки (§ 4);
# тип не сверяется, только когда у ссылки его нет или он не из списка, — об этом говорят О04 и О05.

# razobrat_adres: значение «архив» → (репозиторий, коммит, путь); не по образцу — None (об этом говорит О05)
def razobrat_adres(znachenie):
    itog = None
    if RE_ARHIV.fullmatch(znachenie.strip()) is not None:
        itog = tuple(chast.strip() for chast in znachenie.split(' | '))
    return itog


# put_v_papke: остаётся ли «папка/путь» внутри папки: путь с «..» или абсолютный из неё выводит
def put_v_papke(papka, put):
    koren = os.path.abspath(papka)
    polnyj = os.path.abspath(os.path.join(koren, put))
    return polnyj == koren or polnyj.startswith(koren + os.sep)


# выход — (вышло ли, стандартный вывод); нет программы git, она не запустилась или думает дольше 10 секунд — (False, b'')
# zapros_gita: местный git репозитория без сети — свой .git назван прямо, чужой репозиторий выше не найдётся
def zapros_gita(repo, *argumenty):
    komanda = ['git', '--git-dir', os.path.join(repo, '.git')] + list(argumenty)
    itog = (False, b'')
    try:
        protsess = subprocess.run(komanda, cwd=repo, capture_output=True, timeout=10)
        itog = (protsess.returncode == 0, protsess.stdout)
    except (OSError, subprocess.TimeoutExpired):
        pass
    return itog


# tekst_iz_bajtov: байты файла → текст в UTF-8 (с BOM или без); не UTF-8 или есть нулевой байт — None
def tekst_iz_bajtov(bajty):
    tekst = None
    try:
        tekst = bajty.decode('utf-8-sig')
    except UnicodeDecodeError:
        pass
    return bez_nulej(tekst)


# kommit_est: есть ли в местном git репозитория такой коммит; своего .git у папки нет или git не ответил — False
def kommit_est(repo, kommit):
    est = False
    if os.path.exists(os.path.join(repo, '.git')):
        est = zapros_gita(repo, 'cat-file', '-e', kommit + '^{commit}')[0]
    return est


# blob_iz_gita: файл из коммита местного git → текст; файла в коммите нет или путь выводит из папки репозитория — None
def blob_iz_gita(repo, kommit, put):
    tekst = None
    if put_v_papke(repo, put):
        vyshlo, bajty = zapros_gita(repo, 'cat-file', 'blob', kommit + ':' + put)
        if vyshlo:
            tekst = tekst_iz_bajtov(bajty)
    return tekst


# файла в коммите нет — (True, None); коммита нет, своего .git у папки нет, программы git нет — (False, None)
# tekst_iz_gita: адрес с коммитом-номером → (открылся ли, текст файла или None)
def tekst_iz_gita(repo, kommit, put):
    itog = (False, None)
    if kommit_est(repo, kommit):
        itog = (True, blob_iz_gita(repo, kommit, put))
    return itog


# tekst_s_diska: адрес с коммитом «—» → (True, текст файла на диске); файла нет или путь выводит из папки — (True, None)
def tekst_s_diska(repo, put):
    tekst = None
    if put_v_papke(repo, put) and os.path.isfile(os.path.join(repo, put)):
        tekst = tekst_fajla(os.path.join(repo, put))
    return (True, tekst)


# tekst_iz_kommita: коммит «—» читает файл с диска, номер (7–40 знаков 0-9a-f) — из местного git; иное — не открывается
def tekst_iz_kommita(repo, kommit, put):
    itog = (False, None)
    if kommit == KOMMIT_DISK:
        itog = tekst_s_diska(repo, put)
    elif RE_KOMMIT.fullmatch(kommit) is not None:
        itog = tekst_iz_gita(repo, kommit, put)
    return itog


# путь репозитория — абсолютный: git запускается внутри него, а относительный путь считался бы уже от него
# tekst_po_adresu: адрес архива → (открылся ли, текст); папки репозитория нет в папке репозиториев — не открывается
def tekst_po_adresu(adres, repozitorii):
    imja_repo, kommit, put = adres
    repo = os.path.abspath(os.path.join(repozitorii, imja_repo))
    itog = (False, None)
    if put_v_papke(repozitorii, imja_repo) and os.path.isdir(repo):
        itog = tekst_iz_kommita(repo, kommit, put)
    return itog


# polya_atoma_v_tekste: поля блока файла по адресу, если там атом — ровно один блок «атом» и не ссылка снова; иначе пусто
def polya_atoma_v_tekste(tekst):
    razbor = pustoj_razbor()
    if tekst is not None:
        razbor = razobrat_tekst(tekst)
    polya = {}
    if razbor['blokov'] == 1 and 'архив' not in razbor['blok']['polya']:
        polya = razbor['blok']['polya']
    return polya


# tip_tot_zhe: тип атома по адресу тот же, что у ссылки (§ 4); у ссылки он не из списка — не сверяется, О19 тут молчит
def tip_tot_zhe(polya, tip):
    return tip not in TIPY or polya.get('тип', '').strip() == tip


# файл назван <id>.md, в нём тот же id и тип, что у ссылки, и это не ссылка снова; атома по адресу нет (и когда текста нет) — None
# kartochka_po_adresu: карточка атома по адресу с умолчаниями типа
def kartochka_po_adresu(tekst, ident, tip, put):
    polya = polya_atoma_v_tekste(tekst)
    tot_atom = (os.path.basename(put.replace('\\', '/')) == ident + '.md' and polya.get('id', '').strip() == ident
                and tip_tot_zhe(polya, tip))
    kartochka = None
    if tot_atom:
        kartochka = podstavit_umolchaniya(polya)
    return kartochka


# ocenit_adresa: (открылся ли, карточка атома по адресу) → «не открывается», «нет атома» или «атом»
def ocenit_adresa(otkrylsya, kartochka):
    sostoyanie = 'не открывается'
    if otkrylsya:
        sostoyanie = 'нет атома'
        if kartochka is not None:
            sostoyanie = 'атом'
    return sostoyanie


# это не ссылка, у неё нет id или адрес не по образцу — (None, None): об этом говорят О04 и О05; карточка — атом по адресу
#   с умолчаниями типа или None
# naidennoe_po_adresu: что нашлось по адресу ссылки — (состояние, карточка); состояние — «не открывается», «нет атома» или «атом»
def naidennoe_po_adresu(k, s):
    sostoyanie, kartochka = None, None
    adres = razobrat_adres(k['kartochka'].get('архив', ''))
    ident = k['kartochka'].get('id')
    if adres is not None and ident is not None:
        otkrylsya, tekst = tekst_po_adresu(adres, s['repozitorii'])
        kartochka = kartochka_po_adresu(tekst, ident, k['kartochka'].get('тип'), adres[2])
        sostoyanie = ocenit_adresa(otkrylsya, kartochka)
    return sostoyanie, kartochka


# sostoyanie_adresa: куда ведёт адрес ссылки — «не открывается», «нет атома» или «атом»; не ссылка или адрес не по образцу — None
def sostoyanie_adresa(k, s):
    return naidennoe_po_adresu(k, s)[0]


# kartochka_iz_arhiva: карточка атома, на который ведёт ссылка (с умолчаниями типа); не достать — None, и часть даёт 0 (Р67)
def kartochka_iz_arhiva(ssylka, s):
    return naidennoe_po_adresu(ssylka, s)[1]


# нет папки репозитория, коммит не «—» и не номер, такого коммита нет, программы git нет
# adres_ne_otkryvaetsya: О19 — по адресу архива не добраться
def adres_ne_otkryvaetsya(k, s):
    return esli(sostoyanie_adresa(k, s) == 'не открывается')


# файла нет, путь выводит из папки репозитория, файл назван не <id>.md, в файле не ровно один блок «атом», id или тип не те,
# снова ссылка
# atoma_po_adresu_net: О19 — адрес открылся, а атома по нему нет
def atoma_po_adresu_net(k, s):
    return esli(sostoyanie_adresa(k, s) == 'нет атома')


# PROVERKI: таблица проверок (код, слово, текст); тексты — из постановка § 8 буква в букву
PROVERKI = (
    ('О01', bloka_net, 'нет блока атом'),
    ('О01', blokov_bolshe, 'блоков атом больше одного'),
    ('О02', id_ne_sovpadaet, 'id не совпадает с именем файла'),
    ('О03', nomer_zanyat, 'номер {nomer} уже занят файлом {zanyal}'),
    ('О04', net_polya, 'нет поля {klyuch}'),
    ('О04', lishnee_pole, 'лишнее поле {klyuch}'),
    ('О04', pole_povtoreno, 'поле {klyuch} повторено'),
    ('О05', znachenie_ne_iz_spiska, 'поле {klyuch}: недопустимое значение {znachenie}'),
    ('О05', znachenie_ne_po_obrazcu, 'поле {klyuch}: недопустимое значение {znachenie}'),
    ('О05', istinnost_ne_po_obrazcu, 'поле {klyuch}: недопустимое значение {znachenie}'),
    ('О05', ekspertiza_protiv_pravdy, 'поле экспертиза: значение -1 недопустимо — это правда о реальном мире'),
    ('О06', istinnost_ne_togo_tipa, 'истинность у типа {tip} должна быть {dolzhna}'),
    ('О07', mira_net, 'истинность: мира {nomer} нет'),
    ('О09', atoma_net, 'состав: атома {nomer} нет'),
    ('О10', krug_v_sostave, 'круг в составе: {put}'),
    ('О11', status_ne_po_obrazcu, 'статус: нужно «значение | дата | кто»'),
    ('О13', net_primera, 'нет поля пример'),
    ('О13', net_kontrprimera, 'нет поля контрпример'),
    ('О14', dostup_slabee_chastej, 'доступ: в составе есть {v_sostave}, составной атом не может быть {atom}'),
    ('О15', istoriya_ne_sovpadaet, 'история не совпадает со статусом'),
    ('О16', istochnik_o_realnosti, 'факту / абзацу нужен источник с пометкой [Н], [П], [В] или [Д]'),
    ('О16', istochnik_o_drugom_mire, 'факту / абзацу нужен источник с пометкой [Н], [П], [В] или [Д] или [А]'),
    ('О18', privatnyj_v_publichnom, 'приватному атому не место в публичном словаре'),
    ('О19', adres_ne_otkryvaetsya, 'архив: адрес не открывается'),
    ('О19', atoma_po_adresu_net, 'архив: атома по адресу нет'),
)


# stroki_proverki: строки одной проверки карточки — (код, текст); неположенная проверка молчит
def stroki_proverki(proverka, k, s):
    kod, slovo, tekst = proverka
    oshibki = []
    if godna_proverka(k, kod):
        for parametry in slovo(k, s):
            oshibki.append((kod, tekst.format(**parametry)))
    return oshibki


# proverit_kartochku: все проверки одной карточки → список «код, текст»
def proverit_kartochku(k, s):
    oshibki = []
    for proverka in PROVERKI:
        oshibki += stroki_proverki(proverka, k, s)
    return oshibki


# stroka_oshibki: строка одной ошибки карточки — «код имя-файла: текст»
def stroka_oshibki(k, oshibka):
    kod, tekst = oshibka
    return kod + ' ' + k['imja'] + ': ' + tekst


# stroki_oshibok: строки проверок карточки в том же виде и порядке, что печатает proverit, — «код имя-файла: текст»
def stroki_oshibok(k, s):
    return [stroka_oshibki(k, oshibka) for oshibka in sorted(proverit_kartochku(k, s))]


# proverit_slovar: словарь S → строки «код имя-файла: текст», по имени файла, затем по коду
def proverit_slovar(s, publichnyj=False):
    s['publichnyj'] = publichnyj
    chetverki = []
    for k in s['kartochki']:
        for oshibka in proverit_kartochku(k, s):
            chetverki.append((k['imja'], k['put_ot'], oshibka[0], stroka_oshibki(k, oshibka)))
    chetverki.sort()
    return [chetvorka[3] for chetvorka in chetverki]


# repozitorii — папка репозиториев для адресов архива (без неё — на два уровня выше словаря)
# proverit: папка словаря → список строк «код имя-файла: текст» (О01–О07, О09–О11, О13–О16, О18, О19)
def proverit(papka, publichnyj=False, repozitorii=None):
    return proverit_slovar(chitat_slivar(papka, repozitorii), publichnyj)


# =============================== Слой 5. Счёт «проверено» ===============================

# esli_chernovik: статус не читается или черновик — проверять ещё рано, при любой экспертизе (Р53, Р75, Р77)
def esli_chernovik(kartochka, segodnya):
    chasti = chasti_statusa(kartochka.get('статус', ''))
    return chasti is None or chasti[0] == 'черновик'


# esli_avtor_ne_reshil: экспертиза 0 (или не из списка) — проверено быть не может (Р77)
def esli_avtor_ne_reshil(kartochka, segodnya):
    return kartochka.get('экспертиза') not in ('1', '-1')


# esli_rano: срок стоит и ещё не наступил или неизвестен (Р84)
def esli_rano(kartochka, segodnya):
    srok = kartochka.get('срок')
    return srok == 'неизвестен' or (srok is not None and segodnya < srok)


# esli_ranshe_sroka: срок наступил, а проверка поставлена раньше него — не считается (Р84)
def esli_ranshe_sroka(kartochka, segodnya):
    srok = kartochka.get('срок')
    chasti = chasti_statusa(kartochka.get('статус', ''))
    itog = False
    if srok is not None and srok != 'неизвестен' and srok <= segodnya:
        itog = RE_DATA.fullmatch(chasti[1]) is None or chasti[1] < srok
    return itog


# esli_malo: пройдено меньше, чем нужно (статус ниже экспертизы) — проверки не было (Р54)
def esli_malo(kartochka, segodnya):
    chasti = chasti_statusa(kartochka.get('статус', ''))
    return STATUSY[chasti[0]] < int(kartochka.get('экспертиза'))


# esli_sam_sebya: при экспертизе 1 ручную проверку ставит не автор атома; имена совпали — чужой проверки не было (Р87)
def esli_sam_sebya(kartochka, segodnya):
    chasti = chasti_statusa(kartochka.get('статус', ''))
    return kartochka.get('экспертиза') == '1' and chasti[2] == kartochka.get('автор', '').strip()


# PRAVILA_PROVERENO: правила «проверено» постановка § 6 — по порядку; первое сработавшее даёт ответ, не сработало ни одно — 1
PRAVILA_PROVERENO = (
    (esli_chernovik, -1),
    (esli_avtor_ne_reshil, 0),
    (esli_rano, 0),
    (esli_ranshe_sroka, -1),
    (esli_malo, -1),
    (esli_sam_sebya, -1),
)


# provereno_odnogo: «проверено» одного атома по § 6, без состава
def provereno_odnogo(kartochka, segodnya):
    itog = 1
    for uslovie, znachenie in PRAVILA_PROVERENO:
        if uslovie(kartochka, segodnya):
            itog = znachenie
            break
    return itog


# ---- Часть-ссылка: атом читают там, где он лежит (Р70, Р73) ----
# Ссылка-часть считается по атому по её адресу, части — по его «составу»; атом не достать (сказала бы О19) — часть даёт 0 (Р67).
# Так всегда: атом в slovar/arhiv/ того же словаря, в другой папке или в коммите git. Самой ссылке в реестре — прочерк.
# Круг ищется в графе частей до счёта: там есть и круг через атом в архиве, которого О10 не видит — та читает «состав» из ссылки.

# atom_ssylki: атом по адресу ссылки с этим номером; адрес читается один раз на словарь, ответ лежит в s['atomi_arhiva']
def atom_ssylki(karta, s):
    if karta['nomer'] not in s['atomi_arhiva']:
        s['atomi_arhiva'][karta['nomer']] = kartochka_iz_arhiva(karta, s)
    return s['atomi_arhiva'][karta['nomer']]


# карточка в месте атома, а если там ссылка — атом по её адресу (Р73); атома нет или ссылка его не достаёт — None
# kartochka_chasti: карточка, по которой считается часть с номером
def kartochka_chasti(nomer, s):
    kartochka = None
    karta = karta_v_meste(s, nomer)
    if karta is not None:
        kartochka = karta['kartochka']
        if karta['ssylka']:
            kartochka = atom_ssylki(karta, s)
    return kartochka


# у ссылки части — по «составу» атома из архива; атома нет или ссылка его не достаёт — пусто
# chasti_nomera: номера частей атома с этим номером так, как он стоит в словаре
def chasti_nomera(nomer, s):
    kartochka = kartochka_chasti(nomer, s)
    chasti = []
    if kartochka is not None:
        chasti = nomera_chastej(kartochka)
    return chasti


# граф «номер → номера его частей» от названных номеров до низу, каждая часть один раз
# sosedi_chastej: граф состава по карточкам в месте атома и атомам ссылок в архиве
def sosedi_chastej(nomera, s):
    sosedi = {}
    ochered = list(nomera)
    while ochered:
        nomer = ochered.pop()
        if nomer not in sosedi:
            sosedi[nomer] = chasti_nomera(nomer, s)
            ochered += sosedi[nomer]
    return sosedi


# v_kruge_chastej: номера, сидящие в круге графа частей от названных номеров до низу
def v_kruge_chastej(nomera, s):
    sosedi = sosedi_chastej(nomera, s)
    v_kruge = set()
    for chleny in komponenty_s_krugom(sosedi):
        v_kruge.update(chleny)
    return v_kruge


# «и» по всем частям состава до низу — меньшее; часть в круге, атома нет или ссылка не достаёт атом из архива — 0 (Р67).
# Обход без рекурсии: каждая часть разбирается один раз, цепочка любой длины.
# menshee_po_chastyam: меньшее из «проверено» всех частей состава и их частей
def menshee_po_chastyam(nomera, s, segodnya):
    itog = 1
    ochered = list(nomera)
    razobrannye = set()
    v_kruge = v_kruge_chastej(nomera, s)
    while ochered and itog != -1:
        nomer = ochered.pop()
        chast = kartochka_chasti(nomer, s)
        if chast is None or nomer in v_kruge:
            itog = 0
        elif nomer not in razobrannye:
            razobrannye.add(nomer)
            itog = min(itog, provereno_odnogo(chast, segodnya))
            ochered += nomera_chastej(chast)
    return itog


# schitat_provereno: «проверено» атома: 1, 0 или -1 по § 6; у составного — ещё «и» по частям; s — словарь, без него только своё
def schitat_provereno(kartochka, segodnya, s=None):
    itog = provereno_odnogo(kartochka, segodnya)
    nomera = spisok_sostava(kartochka.get('состав', 'нет')) or []
    if itog != -1 and s is not None and nomera:
        itog = min(itog, menshee_po_chastyam(nomera, s, segodnya))
    return itog


# =============================== Слой 6. Реестр и поиск ===============================

# segodnya_kompjutera: сегодняшняя дата компьютера, ГГГГ-ММ-ДД
def segodnya_kompjutera():
    return datetime.date.today().isoformat()


# segodnya_ili_kompjutera: сегодняшняя дата запуска — данная (--data), иначе дата компьютера
def segodnya_ili_kompjutera(data):
    return data or segodnya_kompjutera()


# yachejka: значение в ячейку таблицы Markdown: пустого нет, «|» экранирован, переносов нет
def yachejka(znachenie):
    tekst = str(znachenie)
    if znachenie is None:
        tekst = '-'
    return tekst.replace('|', '\\|').replace('\n', ' ')


# первой берётся запись ближайшего мира цепочки; записи нет ни в одном мире цепочки — None
# znachenie_po_tsepi: значение атома по цепочке миров (ближайший мир первым); после «годен до» — 0 (Р86)
def znachenie_po_tsepi(kartochka, zapisi, tsep, segodnya):
    itog = None
    for mir in tsep:
        if mir in zapisi:
            itog = zapisi[mir]
            break
    goden_do = kartochka.get('годен до')
    if itog in (1, -1) and goden_do is not None and segodnya > goden_do:
        itog = 0
    return itog


# znachenie_v_mire: значение атома в его мире по цепочке опор; после «годен до» — 0 (Р86); записи нигде нет — None
def znachenie_v_mire(k, segodnya):
    zapisi = spisok_istinnosti(k['kartochka'].get('истинность', ''))
    itog = None
    if zapisi is not None:
        itog = znachenie_po_tsepi(k['kartochka'], zapisi, k['tsep_mirov'], segodnya)
    return itog


# utverzhdeno: «да» — истинность 1 в мире карточки и проверено 1; «-» — у типа нет истинности; иначе «нет»
def utverzhdeno(k, provereno, segodnya):
    otvet = '-'
    if not k['ssylka'] and k['kartochka'].get('тип') in TIPY_UTVERZHDENIJ:
        otvet = 'нет'
        if znachenie_v_mire(k, segodnya) == 1 and provereno == 1:
            otvet = 'да'
    return otvet


# provereno_reestra: колонка «проверено»; у ссылки прочерк — её поля лежат в архиве
def provereno_reestra(k, s, segodnya):
    itog = None
    if not k['ssylka']:
        itog = schitat_provereno(k['kartochka'], segodnya, s)
    return itog


# razdelit_imya: имя файла «0007-imya.md» → (номер как записан, имя)
def razdelit_imya(imya):
    nomer, imya = os.path.splitext(imya)[0].split('-', 1)
    return nomer, imya


# klyuch_reestra: порядок строк реестра — по возрастанию номера; без номера (меньше четырёх цифр) — в конце по имени
def klyuch_reestra(k):
    itog = (1, 0, k['imja'])
    if k['nomer'] is not None:
        itog = (0, k['nomer'], k['imja'])
    return itog


# kartochki_po_nomeru: карточки по возрастанию номера
def kartochki_po_nomeru(kartochki):
    return sorted(kartochki, key=klyuch_reestra)


# dostup_reestra: колонка «доступ» — как у проверок: не слабее папки; поле «доступ», если закрывает сильнее
def dostup_reestra(k):
    dostup = dostup_po_papke(k['put_ot'])
    if uroven_dostupa(k) is not None:
        dostup = DOSTUPY[uroven_dostupa(k)]
    return dostup


# KOLONKI_REESTRA: заголовок таблицы реестра (S1, шаг 5)
KOLONKI_REESTRA = ('Номер', 'Имя', 'Тип', 'Мир', 'Истинность', 'Экспертиза', 'Статус', 'Проверено', 'Доступ', 'Версия',
                   'Состав', 'Утверждено')


# stroka_reestra: одна строка таблицы реестра
def stroka_reestra(k, s, segodnya):
    kartochka = k['kartochka']
    provereno = provereno_reestra(k, s, segodnya)
    nomer, imya = razdelit_imya(k['imja'])
    mir = '-'
    if k['mir'] is not None:
        mir = '{:04d}'.format(k['mir'])
    kolonki = (nomer, imya, kartochka.get('тип'), mir, kartochka.get('истинность'), kartochka.get('экспертиза'),
               kartochka.get('статус'), provereno, dostup_reestra(k), kartochka.get('версия'), kartochka.get('состав'),
               utverzhdeno(k, provereno, segodnya))
    return '| ' + ' | '.join(yachejka(z) for z in kolonki) + ' |'


# tekst_reestra: реестр словаря — Markdown-таблица по возрастанию номера; файлы не в UTF-8 в реестр не входят
def tekst_reestra(s, segodnya):
    kartochki = chitannye(s['kartochki'])
    stroki = ['# Реестр словаря', '', 'Построен ' + segodnya + ' программой ii-py/slovar/slovar.py: '
              + str(len(kartochki)) + ' атомов. Руками не править.', '',
              '| ' + ' | '.join(KOLONKI_REESTRA) + ' |', '|' + '---|' * len(KOLONKI_REESTRA)]
    for k in kartochki_po_nomeru(kartochki):
        stroki.append(stroka_reestra(k, s, segodnya))
    return '\n'.join(stroki) + '\n'


# zapisat_esli_drugoe: пишет текст в файл UTF-8, если там лежит не он; говорит, записывала ли
def zapisat_esli_drugoe(put, tekst):
    byloe = None
    if os.path.exists(put):
        with open(put, encoding='utf-8', errors='replace') as fajl:
            byloe = fajl.read()
    izmenilos = (byloe != tekst)
    if izmenilos:
        with open(put, 'w', encoding='utf-8', newline='\n') as fajl:
            fajl.write(tekst)
    return izmenilos


# мира в словаре нет или его карточка лежит вне папок-миров (опоры нет) — None
# opora_mira: опора мира — по его карточке «описание мира»
def opora_mira(s, mir):
    opora = None
    karta = kartochka_mira(s, mir)
    if karta is not None:
        opora = karta['opora']
    return opora


# stroka_svodki: расхождение одной карточки — запись в мире против записи в опоре; расходится — строка, иначе None
def stroka_svodki(k, mir, opora):
    zapisi = spisok_istinnosti(k['kartochka'].get('истинность', ''))
    stroka = None
    if zapisi is not None and mir in zapisi and zapisi[mir] != zapisi.get(opora):
        v_opore = 'нет записи'
        if opora in zapisi:
            v_opore = str(zapisi[opora])
        nomer, imya = razdelit_imya(k['imja'])
        stroka = '| ' + ' | '.join((nomer, imya, str(zapisi[mir]), v_opore)) + ' |'
    return stroka


# stroki_raskhozhdenij: таблица расхождений — заголовок, разделитель, строка на каждую расходящуюся карточку
def stroki_raskhozhdenij(kartochki, mir, opora):
    stroki = ['| Номер | Имя | В мире | В опоре |', '|---|---|---|---|']
    for k in kartochki_po_nomeru(kartochki):
        stroka = stroka_svodki(k, mir, opora)
        if stroka is not None:
            stroki.append(stroka)
    return stroki


# mir_iz_znacheniya: номер мира числом: строка цифр → число; пусто — None
def mir_iz_znacheniya(mir):
    itog = None
    if isinstance(mir, str):
        itog = int(mir)
    elif mir is not None:
        itog = mir
    return itog


# svodka_raskhozhdenij: сводка расхождений мира с опорой (Р14): «номер, имя, в мире, в опоре»; мира нет — «мира NNNN нет»
def svodka_raskhozhdenij(s, mir):
    opora = opora_mira(s, mir)
    stroki = ['мира {:04d} нет'.format(mir)]
    if opora is not None:
        stroki = ['Сводка расхождений мира {:04d} с опорой {:04d}'.format(mir, opora), '']
        stroki += stroki_raskhozhdenij(s['kartochki'], mir, opora)
        if len(stroki) == 4:
            stroki = [stroki[0], '', 'Расхождений нет.']
    return '\n'.join(stroki) + '\n'


# zapisat_reestr: реестр словаря S в файл REESTR.md папки (если там лежит не он) → текст реестра
def zapisat_reestr(s, papka, segodnya):
    itog = tekst_reestra(s, segodnya)
    zapisat_esli_drugoe(os.path.join(papka, 'REESTR.md'), itog)
    return itog


# reestr: папка словаря → текст реестра и файл REESTR.md в папке; с mir — сводка расхождений мира с опорой (Р14)
def reestr(papka, mir=None, segodnya=None):
    s = chitat_slivar(papka)
    segodnya = segodnya_ili_kompjutera(segodnya)
    itog = ''
    if mir is None:
        itog = zapisat_reestr(s, papka, segodnya)
    else:
        itog = svodka_raskhozhdenij(s, mir_iz_znacheniya(mir))
    return itog


# normalizovat: к строчным буквам, «ё» = «е»
def normalizovat(tekst):
    return tekst.lower().replace('ё', 'е')


# slovo_est: есть ли нормализованное слово в id, теме, описании или назначении карточки
def slovo_est(k, slovo):
    kartochka = k['kartochka']
    ident = kartochka.get('id') or os.path.splitext(k['imja'])[0]
    teksty = (ident, kartochka.get('тема', ''), kartochka.get('описание', ''), kartochka.get('назначение', ''))
    return any(slovo in normalizovat(tekst) for tekst in teksty)


# klyuch_najti: порядок поиска — сначала постоянные (номер меньше 9000), потом кандидаты, внутри — по номеру
def klyuch_najti(k):
    itog = (2, 0, k['imja'])
    if k['nomer'] is not None:
        itog = (int(k['nomer'] >= 9000), k['nomer'], k['imja'])
    return itog


# файл не в UTF-8 в поиск не попадает: его поля не прочитаны, ищут только прочитанные карточки
# najti: карточки, где слово есть в id, теме, описании или назначении (без учёта регистра, ё = е); кандидаты — последними
def najti(papka, slovo):
    kartochki = chitannye(chitat_slivar(papka)['kartochki'])
    nuzhnoe = normalizovat(slovo)
    return sorted([k for k in kartochki if slovo_est(k, nuzhnoe)], key=klyuch_najti)


# =============================== Слой 7. Ворота наружу ===============================
# Наружу проходит только атом с истинностью 1 в мире выдачи и «проверено: 1» (Р76), тип без истинности — только
# с «проверено: 1» (Р83); приватное наружу не выходит. Ответ ворот — действие: в карточку и в реестр его не пишут.
# Обход атома и всех его частей по «состав» до низу, каждый атом один раз; каждая часть отвечает за себя.
# Ссылку ворота не достают: для них она «лежит в архиве», а её части — по «состав» из самой ссылки (§ 4).

# мира нет, а карточка лежит вне папок-миров (опоры нет, а мира без опоры не существует — постановка § 7), — None:
#   ворота отвечают «мира нет», как «reestr <мир>» (одно слово на всех)
# tsep_mira: цепочка мира выдачи — сам мир и опоры до Реальности по карточке в месте мира
def tsep_mira(s, mir):
    tsep = None
    karta = kartochka_mira(s, mir)
    if karta is not None and karta['tsep_mirov']:
        tsep = karta['tsep_mirov']
    return tsep


# chasti_atoma: части атома по «состав», которые есть в словаре, — карточками в месте атома
def chasti_atoma(k, s):
    chasti = []
    for nomer in spisok_sostava(k['kartochka'].get('состав', 'нет')) or []:
        karta = karta_v_meste(s, nomer)
        if karta is not None:
            chasti.append(karta)
    return chasti


# dobavit_chasti: новые части атома — в найденные и в очередь на разбор; каждый атом один раз
def dobavit_chasti(k, chasti, ochered, s):
    for chast in chasti_atoma(k, s):
        if chast['nomer'] not in chasti:
            chasti[chast['nomer']] = chast
            ochered.append(chast)


# chasti_do_nizu: атом и все его части по «состав» до низу, каждый один раз, — по номеру атома
def chasti_do_nizu(koren, s):
    chasti = {koren['nomer']: koren}
    ochered = [koren]
    while ochered:
        dobavit_chasti(ochered.pop(), chasti, ochered, s)
    return kartochki_po_nomeru(chasti.values())


# записи нет — «в мире NNNN записи нет»; не 1 — «истинность V в мире NNNN»; 1 — пусто
# stroki_znacheniya: строка о значении утверждения в мире выдачи
def stroki_znacheniya(imja, znachenie, mir):
    mir = '{:04d}'.format(mir)
    if znachenie is None:
        stroki = [imja + ': в мире ' + mir + ' записи нет']
    elif znachenie != 1:
        stroki = [imja + ': истинность ' + str(znachenie) + ' в мире ' + mir]
    else:
        stroki = []
    return stroki


# тип не утверждение или запись не по образцу (об этом говорит О05) — пусто
# stroki_istinnosti: препятствия утверждения по значению в мире выдачи
def stroki_istinnosti(k, tsep, segodnya):
    zapisi = spisok_istinnosti(k['kartochka'].get('истинность', ''))
    stroki = []
    if k['kartochka'].get('тип') in TIPY_UTVERZHDENIJ and zapisi is not None:
        stroki = stroki_znacheniya(k['imja'], znachenie_po_tsepi(k['kartochka'], zapisi, tsep, segodnya), tsep[0])
    return stroki


# своё «проверено» — без частей: части отвечают сами; тип без истинности — только «проверено» (Р83)
# stroki_smysla: препятствия по смыслу — значение утверждения в мире выдачи и своё «проверено»
def stroki_smysla(k, tsep, segodnya):
    stroki = stroki_istinnosti(k, tsep, segodnya)
    provereno = provereno_odnogo(k['kartochka'], segodnya)
    if provereno != 1:
        stroki.append(k['imja'] + ': проверено ' + str(provereno))
    return stroki


# ошибки проверок; ссылка на архив — «лежит в архиве», других строк у неё нет; иначе истинность, «проверено», доступ
# stroki_atoma: препятствия одного атома по порядку таблицы задания
def stroki_atoma(k, s, tsep, segodnya):
    stroki = stroki_oshibok(k, s)
    if k['ssylka']:
        stroki.append(k['imja'] + ': лежит в архиве')
    else:
        stroki += stroki_smysla(k, tsep, segodnya)
        if uroven_dostupa(k) == DOSTUPY.index('приватное'):
            stroki.append(k['imja'] + ': доступ приватное')
    return stroki


# prepyatstviya: строки препятствий атома и всех его частей до низу — по номеру атома, внутри — как в таблице задания
def prepyatstviya(koren, s, tsep, segodnya):
    stroki = []
    for k in chasti_do_nizu(koren, s):
        stroki += stroki_atoma(k, s, tsep, segodnya)
    return stroki


# netu_vorot: атома или мира выдачи нет в словаре — строка об этом; всё есть — None
def netu_vorot(s, nomer, mir):
    netu = None
    if karta_v_meste(s, nomer) is None:
        netu = 'атома {:04d} нет'.format(nomer)
    elif tsep_mira(s, mir) is None:
        netu = 'мира {:04d} нет'.format(mir)
    return netu


# vorota_v_slovare: словарь S, номер атома и мир выдачи → список препятствий, пустой — можно; атома или мира нет — строка об этом
def vorota_v_slovare(s, nomer, mir, segodnya):
    netu = netu_vorot(s, nomer, mir)
    stroki = [netu]
    if netu is None:
        stroki = prepyatstviya(karta_v_meste(s, nomer), s, tsep_mira(s, mir), segodnya)
    return stroki


# атома или мира нет — одна строка об этом; repozitorii — папка репозиториев для адресов архива
# vorota: папка словаря, номер атома и мир выдачи (по умолчанию 0001) → список препятствий наружу; пустой — можно
def vorota(papka, nomer, mir=1, segodnya=None, repozitorii=None):
    s = chitat_slivar(papka, repozitorii)
    return vorota_v_slovare(s, nomer, mir, segodnya_ili_kompjutera(segodnya))


# =============================== Слой 8. Командная строка ===============================

SPRAVKA = """словарь «Форто-Пролога»: прочитать, проверить, реестр, найти, ворота наружу
  python3 ii-py/slovar/slovar.py proverit <папка> [--publichnyj] [--data ГГГГ-ММ-ДД] [--repozitorii <папка>]
  python3 ii-py/slovar/slovar.py reestr <папка> [номер мира] [--data ГГГГ-ММ-ДД]
  python3 ii-py/slovar/slovar.py najti <папка> <слово>
  python3 ii-py/slovar/slovar.py vorota <папка> <номер> [номер мира] [--data ГГГГ-ММ-ДД] [--repozitorii <папка>]
  --publichnyj  считать ошибкой О18 каждый приватный атом
  --data        считать сегодняшним днём эту дату (без ключа — дата компьютера)
  --repozitorii папка, где лежат репозитории для адресов архива (без ключа — на два уровня выше словаря)
Коды возврата: 0 — порядок (ворота: наружу можно); 1 — есть ошибки (ворота: наружу нельзя);
  2 — нет папки, атома, мира или аргументы неверны."""


# nastroit_vyhod: печатать по-русски в UTF-8 на любой платформе — в консоль и в файл
def nastroit_vyhod():
    for potok in (sys.stdout, sys.stderr):
        try:
            potok.reconfigure(encoding='utf-8')
        except AttributeError:
            pass


# KLYUCHI_SO_ZNACHENIEM: ключи командной строки, за которыми идёт значение (в klyuchi попадают без «--»)
KLYUCHI_SO_ZNACHENIEM = ('--data', '--repozitorii')


# razobrat_argumenty: аргументы командной строки → позиционные и ключи (--publichnyj, --data, --repozitorii)
def razobrat_argumenty(argv):
    pozicionnye, klyuchi = [], {'publichnyj': False, 'data': None, 'repozitorii': None}
    i = 0
    while i < len(argv):
        if argv[i] == '--publichnyj':
            klyuchi['publichnyj'] = True
        elif argv[i] in KLYUCHI_SO_ZNACHENIEM and i + 1 < len(argv):
            klyuchi[argv[i][2:]] = argv[i + 1]
            i += 1
        else:
            pozicionnye.append(argv[i])
        i += 1
    return pozicionnye, klyuchi


# nomer_mira_iz_argumentov: второй аргумент команды (номер мира) или «0», если его нет
def nomer_mira_iz_argumentov(argumenty):
    mir = '0'
    if len(argumenty) > 1:
        mir = argumenty[1]
    return mir


# mir_vydachi_iz_argumentov: третий аргумент команды vorota (мир выдачи, после папки и номера) или «0», если его нет
def mir_vydachi_iz_argumentov(argumenty):
    mir = '0'
    if len(argumenty) > 2:
        mir = argumenty[2]
    return mir


# KOLICHESTVO_ARGUMENTOV: сколько всего позиционных аргументов (с командой) положено каждой команде — минимум и максимум
KOLICHESTVO_ARGUMENTOV = {'proverit': (2, 2), 'reestr': (2, 3), 'najti': (3, 3), 'vorota': (3, 4)}

# KOMANDY_S_REPOZITORIEM: команды, которым нужны адреса архива, — только у них есть ключ --repozitorii
KOMANDY_S_REPOZITORIEM = ('proverit', 'vorota')


# chisla_verny: все ли аргументы после команды и папки — числа (у reestr это номер мира, у vorota — номер атома и мир выдачи)
def chisla_verny(pozicionnye):
    return all(RE_CHISLO.fullmatch(a) is not None for a in pozicionnye[2:])


# argumenty_verny: команда известна, аргументов столько, сколько нужно, дата — по образцу, номера — цифры
def argumenty_verny(pozicionnye, klyuchi):
    itog = False
    if pozicionnye and pozicionnye[0] in KOLICHESTVO_ARGUMENTOV:
        minimum, maksimum = KOLICHESTVO_ARGUMENTOV[pozicionnye[0]]
        data = klyuchi['data'] or '0001-01-01'
        itog = minimum <= len(pozicionnye) <= maksimum and RE_DATA.fullmatch(data) is not None
        if pozicionnye[0] in ('reestr', 'vorota'):
            itog = itog and chisla_verny(pozicionnye)
    return itog


# zapusk_proverit: команда proverit — печатает ошибки или «словарь в порядке»; код 1 или 0
def zapusk_proverit(argumenty, klyuchi):
    papka = argumenty[0]
    oshibki = proverit(papka, klyuchi['publichnyj'], klyuchi['repozitorii'])
    if oshibki:
        print('\n'.join(oshibki))
    else:
        print('словарь в порядке: ' + str(len(najti_fajly(papka))) + ' атомов')
    return int(bool(oshibki))


# zapusk_reestr: команда reestr — строит реестр в папке или печатает сводку расхождений мира; мира нет (нет его карточки) — код 2
def zapusk_reestr(argumenty, klyuchi):
    papka = argumenty[0]
    mir = mir_iz_znacheniya(nomer_mira_iz_argumentov(argumenty))
    s = chitat_slivar(papka)
    kod = 0
    if mir != 0 and opora_mira(s, mir) is None:
        print('мира {:04d} нет'.format(mir))
        kod = 2
    elif mir != 0:
        print(svodka_raskhozhdenij(s, mir).rstrip('\n'))
    else:
        zapisat_reestr(s, papka, segodnya_ili_kompjutera(klyuchi['data']))
        print('реестр записан: REESTR.md, атомов: ' + str(len(chitannye(s['kartochki']))))
    return kod


# zapusk_najti: команда najti — печатает найденные атомы или «ничего не найдено»
def zapusk_najti(argumenty, klyuchi):
    najdennye = najti(argumenty[0], argumenty[1])
    stroki = []
    for k in najdennye:
        kolonki = (k['kartochka'].get('id', ''), k['kartochka'].get('тип', ''), k['kartochka'].get('тема', ''))
        stroki.append(' · '.join(kolonki))
    if not stroki:
        stroki = ['ничего не найдено']
    else:
        stroki.append('найдено: ' + str(len(najdennye)) + ' атомов')
    print('\n'.join(stroki))
    return 0


# shapka_vorot: первая строка ответа ворот — «наружу можно» или «наружу нельзя», имя файла атома и мир выдачи
def shapka_vorot(imja, mir, nelzya):
    otvet = 'можно'
    if nelzya:
        otvet = 'нельзя'
    return 'наружу ' + otvet + ': ' + imja + ', мир {:04d}'.format(mir)


# zapusk_vorota: команда vorota — печатает ответ ворот: можно (код 0), нельзя и препятствия (код 1); атома или мира нет — код 2
def zapusk_vorota(argumenty, klyuchi):
    papka = argumenty[0]
    nomer = int(argumenty[1])
    mir = mir_iz_znacheniya(mir_vydachi_iz_argumentov(argumenty)) or 1
    s = chitat_slivar(papka, klyuchi['repozitorii'])
    stroki = vorota_v_slovare(s, nomer, mir, segodnya_ili_kompjutera(klyuchi['data']))
    kod = 2
    if netu_vorot(s, nomer, mir) is None:
        nelzya = bool(stroki)
        stroki = [shapka_vorot(karta_v_meste(s, nomer)['imja'], mir, nelzya)] + stroki
        kod = int(nelzya)
    print('\n'.join(stroki))
    return kod


# KOMANDY: команда → слово запуска
KOMANDY = {'proverit': zapusk_proverit, 'reestr': zapusk_reestr, 'najti': zapusk_najti, 'vorota': zapusk_vorota}


# у proverit и vorota спрашивают обе папки — словаря и репозиториев из ключа --repozitorii: нет хоть одной — путь недостающей
# netu_papki: путь первой из отсутствующих папок — словаря, затем папки репозиториев
def netu_papki(pozicionnye, klyuchi):
    puti = [pozicionnye[1]]
    if pozicionnye[0] in KOMANDY_S_REPOZITORIEM:
        puti.append(klyuchi['repozitorii'])
    netu = [put for put in puti if put is not None and not os.path.isdir(put)]
    itog = None
    if netu:
        itog = netu[0]
    return itog


# zapusk: командная строка → код возврата; печатает на экран результат
def zapusk(argv):
    nastroit_vyhod()
    pozicionnye, klyuchi = razobrat_argumenty(argv)
    kod = 2
    if not argumenty_verny(pozicionnye, klyuchi):
        print(SPRAVKA)
    else:
        netu = netu_papki(pozicionnye, klyuchi)
        if netu is not None:
            print('нет папки ' + netu)
        else:
            kod = KOMANDY[pozicionnye[0]](pozicionnye[1:], klyuchi)
    return kod


# main: точка входа
def main(argv):
    return zapusk(argv)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
