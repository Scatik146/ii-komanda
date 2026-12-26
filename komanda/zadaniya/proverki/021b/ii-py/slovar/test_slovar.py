# test_slovar: тест модуля словаря по таблицам задания 021, части S1 и S2
# Запуск из корня репозитория:  python3 ii-py/slovar/test_slovar.py
# Код выхода: 0 — всё прошло, 1 — есть провалы.
# Образцы — учебные, без людей; собираются во временной папке внутри ii-py/slovar/ и убираются после теста.
# Разделы: «Таблица S1» — каждая строка таблицы задания S1; «Таблица S2» — каждая строка таблицы задания S2;
#          «Образцы § 11» — испорченные образцы постановки; «Свои образцы»;
#          «Слова» — прочитать, счёт «проверено», реестр, поиск; «Настоящий словарь» — реестр на копии;
#          «Находки, ждут решения» — входы, на которые у постановки нет ответа; закреплены как есть, без починки.
import os
import shutil
import subprocess
import sys
import tempfile
import time

ZDES = os.path.dirname(os.path.abspath(__file__))
KOREN = os.path.normpath(os.path.join(ZDES, '..', '..'))
sys.dont_write_bytecode = True  # тест не оставляет после себя __pycache__
sys.path.insert(0, ZDES)
import slovar  # noqa: E402

SKRIPT = os.path.join(ZDES, 'slovar.py')
NASTOYASHCHIJ = os.path.join(KOREN, 'slovar')
SEGODNYA = '2026-12-26'
VREMENNOE = tempfile.mkdtemp(prefix='.test-vremenno-', dir=ZDES)


# ---------- Образцы (постановка § 11: миры, оговорки, факт, правило, абзац, страница) ----------

DATA, KTO = '2026-11-18', 'тест'
STATUS = f'автопроверка | {DATA} | {KTO}'
VERSIYA = f'{DATA} | {KTO}'
STRAZH = f'ручная проверка | {DATA} | тест-страж'


def istoriya(chto, kto=KTO):
    return [f'- {DATA} | {kto} | {chto}']


def kartochka(polya, soderzhanie=''):
    # polya — список (ключ, значение); у «история» значение — список записей
    stroki = ['```атом']
    for klyuch, znachenie in polya:
        if klyuch == 'история':
            stroki.append('история:')
            stroki += znachenie
        else:
            stroki.append(f'{klyuch}: {znachenie}')
    stroki.append('```')
    tekst = '\n'.join(stroki) + '\n'
    if soderzhanie:
        tekst += '\n' + soderzhanie + '\n'
    return tekst


def shapka(nomer, imya, tip, tema, opisanie, naznachenie, vhod, vyhod):
    return [('id', f'{nomer}-{imya}'), ('тип', tip), ('тема', tema), ('описание', opisanie),
            ('назначение', naznachenie), ('вход', vhod), ('выход', vyhod)]


def ogovorka(nomer, mir, tema, chto, polnaya=False):
    # правило-условность; короткая запись — без подставляемых полей, полная — со всеми
    polya = shapka(nomer, f'ogovorka-{tema}', 'правило-условность', tema.replace('-', ' '), f'оговорка {tema.replace("-", " ")}',
                   'показывает, расходится ли мир со своей опорой; вычисляет программа', f'мир {mir}',
                   'троичное «расходится ли мир с опорой»')
    if polnaya:
        polya += [('изменяет', 'нет'), ('источник', '[А] учебный образец'), ('экспертиза', '-1'), ('состав', 'нет')]
    polya += [('истинность', '—'), ('статус', STATUS), ('версия', VERSIYA), ('автор', 'учитель'),
              ('история', istoriya(f'создана вместе с миром {mir}: {chto}'))]
    return kartochka(polya, 'Расхождений нет: −1 всегда.' if polnaya else '')


MIR_0001 = kartochka(shapka('0001', 'realnost', 'описание мира', 'мир',
                            'Реальность — корневой мир словаря; все остальные миры опираются на неё прямо или через других',
                            'мерило истинности: значения в Реальности наследуют все миры, пока не переопределят',
                            'нет', 'значения атомов в Реальности')
                    + [('изменяет', 'нет'), ('истинность', '0001 = 1'), ('источник', '[А] учебный образец постановки § 4'),
                        ('лицензия', 'неизвестно'), ('статус', STATUS), ('версия', VERSIYA), ('автор', 'учитель'),
                        ('состав', '0004'), ('история', istoriya('создан как учебный образец Реальности')),
                        ('пример', '«2·2 = 4» — в Реальности 1'), ('контрпример', '«2·2 = 5» — в Реальности −1')],
                    'Корень словаря. Папка Реальности лежит прямо в словаре, поэтому Реальность опирается сама на себя.')

MIR_0002 = kartochka(shapka('0002', 'mir-knigi', 'описание мира', 'мир книги',
                            'Вымышленный календарь «Восьмёрка»: игровая реконструкция',
                            'основа мира книги; читается перед работой с любым его разделом',
                            'нет', 'календарная система как набор решений автора')
                    + [('изменяет', 'нет'), ('истинность', '0001 = -1'), ('источник', '[А] учебный образец постановки § 4'),
                        ('лицензия', 'CC BY 4.0'), ('статус', STATUS), ('версия', VERSIYA), ('автор', 'учитель'),
                        ('состав', '0005'), ('история', istoriya('создан как учебный образец мира')),
                        ('пример', '«год 1190 по счёту календаря» — в мире книги 1'),
                        ('контрпример', '«календарь существовал в крае» — в Реальности −1')],
                    'Игровая реконструкция. Такого календаря не было.')

MIR_0003 = kartochka(shapka('0003', 'uchebnyj-urok', 'описание мира', 'учебный урок',
                            'Мир учебного урока: то, что верно на уроке',
                            'основа учебного урока; читается перед работой с его атомами',
                            'нет', 'правила учебного урока')
                    + [('изменяет', 'нет'), ('истинность', '0001 = 0'), ('источник', '[А] учебный образец'),
                        ('лицензия', 'неизвестно'), ('статус', STATUS), ('версия', VERSIYA), ('автор', 'учитель'),
                        ('состав', '0006'), ('история', istoriya('создан как учебный образец мира')),
                        ('пример', '«12 кратно 3» — на уроке 1'), ('контрпример', '«3 кратно 12» — на уроке −1')],
                    'Мир учебного урока.')

FAKT_0007 = kartochka(shapka('0007', 'fakt-delit', 'факт', 'арифметика', '12 кратно 3',
                             'учебный факт для примеров', 'нет', 'значение 1')
                      + [('изменяет', 'нет'), ('истинность', '0001 = 1'),
                          ('источник', '[П] учебник арифметики, учебный пример'), ('лицензия', 'неизвестно'),
                          ('статус', STATUS), ('версия', VERSIYA), ('автор', 'учитель'), ('состав', 'нет'),
                          ('история', istoriya('создан как учебный факт образца § 11'))],
                      '12 = 3 · 4.')

PRAVILO_0008 = kartochka(shapka('0008', 'pravilo-kratnosti', 'правило', 'арифметика',
                                'транзитивность отношения «кратно»',
                                'показывает, как из двух фактов «кратно» выводится третий',
                                'нет', 'троичное значение следствия')
                        + [('изменяет', 'нет'), ('истинность', '0003 = 1'), ('источник', '[А] учебный пример этого словаря'),
                            ('лицензия', 'неизвестно'), ('статус', STATUS), ('версия', VERSIYA), ('автор', 'учитель'),
                            ('экспертиза', '0'), ('состав', 'нет'),
                            ('история', istoriya('создан как учебное правило образца § 11')),
                            ('пример', '12 кратно 3'), ('контрпример', '3 кратно 12')])

ABZAC_0009 = kartochka(shapka('0009', 'abzac-tekst', 'абзац печатного материала', 'арифметика',
                              'абзац учебного текста о кратности',
                              'учебный абзац для примеров', 'нет', 'значение 0')
                       + [('изменяет', 'нет'), ('истинность', '0003 = 0'), ('источник', '[А] учебный пример этого словаря'),
                           ('лицензия', 'неизвестно'), ('статус', STATUS), ('версия', VERSIYA), ('автор', 'учитель'),
                           ('состав', 'нет'), ('история', istoriya('создан как учебный абзац образца § 11'))],
                       'Если число кратно второму, а второе — третьему, то первое кратно третьему.')

UROK_0010 = kartochka(shapka('0010', 'urok-raspoznavanie-rechi', 'страница HTML', 'учебный урок',
                             'страница учебного урока',
                             'открывается ученику на уроке; собирается из кирпичиков по составу',
                             'нет', 'готовая HTML-страница урока')
                      + [('изменяет', 'нет'), ('истинность', '—'),
                          ('источник', '[А] teacher-workpad/9-klass/raspoznavanie-rechi/index.html'),
                          ('лицензия', 'неизвестно'), ('статус', STATUS), ('версия', VERSIYA), ('автор', 'учитель'),
                          ('экспертиза', '-1'), ('состав', '0007, 0008, 0009'),
                          ('история', istoriya('создан как учебный составной атом образца § 11'))],
                      'файл: teacher-workpad/9-klass/raspoznavanie-rechi/index.html')

FAKT_0011 = kartochka(shapka('0011', 'fakt-god-1190', 'факт', 'мир книги', 'год 1190 по счёту календаря',
                             'учебный факт мира книги для сводки расхождений', 'нет', 'значение по миру')
                      + [('изменяет', 'нет'), ('истинность', '0002 = 1, 0001 = -1'),
                          ('источник', '[П] учебный пример календаря'), ('лицензия', 'неизвестно'),
                          ('статус', STATUS), ('версия', VERSIYA), ('автор', 'учитель'), ('состав', 'нет'),
                          ('история', istoriya('создан как учебный факт мира книги'))])

PRAVILO_0012 = kartochka(shapka('0012', 'pravilo-igrovoe', 'правило', 'мир книги', 'правило игрового мира',
                                'правило мира книги для сводки расхождений', 'нет', 'троичное значение')
                         + [('изменяет', 'нет'), ('истинность', '0002 = 1'), ('источник', '[А] учебный пример'),
                             ('лицензия', 'неизвестно'), ('статус', STATUS), ('версия', VERSIYA), ('автор', 'учитель'),
                             ('состав', 'нет'), ('история', istoriya('создан как учебное правило мира книги')),
                             ('пример', 'год начинается весной'), ('контрпример', 'год начинается осенью')])

# элемент формы, короткая запись — грамматика § 4.5: истинность, изменяет, состав, экспертиза подставит программа
GRAFA_0013 = kartochka(shapka('0013', 'grafa-klass', 'элемент формы', 'анкета', 'графа «Класс»',
                              'показывает, в каком классе учится тот, кто заполняет анкету', 'нет', 'номер класса')
                       + [('вид', 'графа'), ('обязательно', '1'), ('условие', 'анкету заполняет ученик'),
                           ('статус', STATUS), ('версия', VERSIYA), ('автор', 'учитель'),
                           ('история', istoriya('создан как учебный пример короткой записи')),
                           ('пример', '7'), ('контрпример', 'семь с половиной')])

# утверждение с чужой ручной проверкой: проверено 1, утверждено «да»
UTVERZHDENIE_0014 = kartochka(shapka('0014', 'utverzhdenie-opyt', 'утверждение', 'опыт', 'учебное утверждение',
                                     'проверить «утверждено» и «годен до»', 'нет', 'нет')
                              + [('изменяет', 'нет'), ('истинность', '0001 = 1'), ('источник', '[П] учебный пример'),
                                  ('лицензия', 'неизвестно'), ('статус', STRAZH), ('версия', VERSIYA), ('автор', 'учитель'),
                                  ('экспертиза', '1'), ('состав', 'нет'),
                                  ('история', istoriya('ручная проверка чужими глазами', 'тест-страж'))])

# кандидат в папке kandidaty мира Реальность
KANDIDAT_9001 = kartochka(shapka('9001', 'uchebnyj-opyt', 'данные', 'учебный опыт', 'учебные данные кандидата',
                                 'проверить порядок поиска: кандидаты после постоянных', 'нет', 'набор чисел')
                          + [('статус', STATUS), ('версия', VERSIYA), ('автор', 'учитель'),
                              ('история', istoriya('создан как учебный кандидат'))])

OBRAZCY = {
    '0001-realnost/0001-realnost.md': MIR_0001,
    '0001-realnost/0004-ogovorka-realnosti.md': ogovorka('0004', '0001', 'realnosti', 'у Реальности расхождений нет'),
    '0001-realnost/0007-fakt-delit.md': FAKT_0007,
    '0001-realnost/0002-mir-knigi/0002-mir-knigi.md': MIR_0002,
    '0001-realnost/0002-mir-knigi/0005-ogovorka-mira-knigi.md': ogovorka('0005', '0002', 'mira-knigi', 'вымышленная реконструкция', polnaya=True),
    '0001-realnost/0002-mir-knigi/0011-fakt-god-1190.md': FAKT_0011,
    '0001-realnost/0002-mir-knigi/0012-pravilo-igrovoe.md': PRAVILO_0012,
    '0001-realnost/0003-uchebnyj-urok/0003-uchebnyj-urok.md': MIR_0003,
    '0001-realnost/0003-uchebnyj-urok/0006-ogovorka-uchebnogo-uroka.md': ogovorka('0006', '0003', 'uchebnogo-uroka', 'урок ни с чем не расходится'),
    '0001-realnost/0003-uchebnyj-urok/0008-pravilo-kratnosti.md': PRAVILO_0008,
    '0001-realnost/0003-uchebnyj-urok/0009-abzac-tekst.md': ABZAC_0009,
    '0001-realnost/0003-uchebnyj-urok/0010-urok-raspoznavanie-rechi.md': UROK_0010,
    '0001-realnost/0003-uchebnyj-urok/0013-grafa-klass.md': GRAFA_0013,
    '0001-realnost/0014-utverzhdenie-opyt.md': UTVERZHDENIE_0014,
    '0001-realnost/kandidaty/9001-uchebnyj-opyt.md': KANDIDAT_9001,
}

P_FAKT = '0001-realnost/0007-fakt-delit.md'
P_PRAVILO = '0001-realnost/0003-uchebnyj-urok/0008-pravilo-kratnosti.md'
P_ABZAC = '0001-realnost/0003-uchebnyj-urok/0009-abzac-tekst.md'
P_UROK = '0001-realnost/0003-uchebnyj-urok/0010-urok-raspoznavanie-rechi.md'
P_GRAFA = '0001-realnost/0003-uchebnyj-urok/0013-grafa-klass.md'
P_UTVERZHDENIE = '0001-realnost/0014-utverzhdenie-opyt.md'
P_OGOVORKA_4 = '0001-realnost/0004-ogovorka-realnosti.md'
P_OGOVORKA_5 = '0001-realnost/0002-mir-knigi/0005-ogovorka-mira-knigi.md'
P_OGOVORKA_6 = '0001-realnost/0003-uchebnyj-urok/0006-ogovorka-uchebnogo-uroka.md'


def kartochka_koda(nomer, imya, ident=None):
    # правильная карточка типа «код», короткая запись; ident — если id нужно сделать другим
    polya = shapka(nomer, imya, 'код', 'опыт', 'учебный атом кода',
                   'быть правильной карточкой рядом с испорченной', 'нет', 'нет')
    if ident is not None:
        polya[0] = ('id', ident)
    return kartochka(polya + [('изменяет', 'нет'), ('статус', STATUS), ('версия', VERSIYA), ('автор', 'учитель'),
                              ('история', istoriya('создан как учебный образец'))])


# Ссылка на атом в архиве — постановка § 4, буква в букву (строки 152–163 файла): id, тип, тема, шапка, состав, архив
SSYLKA_IZ_4 = kartochka([
    ('id', '0007-fakt-roditel-ivan-petr'), ('тип', 'факт'), ('тема', 'родство'),
    ('описание', 'Иван — родитель Петра'), ('назначение', 'факт родства для вывода и составления слов'),
    ('вход', 'нет'), ('выход', 'связь Иван -> Пётр: родитель'), ('изменяет', 'нет'), ('состав', 'нет'),
    ('архив', 'ii-komanda | — | slovar/arhiv/0007-fakt-roditel-ivan-petr.md')])


# ---------- Сборка образцов во временной папке ----------

def nomer_polya(stroki, klyuch):
    for i, stroka in enumerate(stroki):
        if stroka == f'{klyuch}:' or stroka.startswith(f'{klyuch}: '):
            return i
    raise ValueError(f'нет поля {klyuch}')


def isporchit(tekst, *dejstviya):
    # dejstvie: ('заменить', ключ, значение) | ('убрать', ключ) | ('добавить', ключ, значение) | ('повторить', ключ)
    stroki = tekst.split('\n')
    for dejstvie in dejstviya:
        vid, klyuch = dejstvie[0], dejstvie[1]
        if vid == 'добавить':  # нового поля в тексте ещё нет — ставим после id
            stroki.insert(nomer_polya(stroki, 'id') + 1, f'{klyuch}: {dejstvie[2]}')
            continue
        i = nomer_polya(stroki, klyuch)
        if vid == 'заменить':
            stroki[i] = f'{klyuch}: {dejstvie[2]}'
        elif vid == 'убрать':
            del stroki[i]
        elif vid == 'повторить':
            stroki.insert(i + 1, stroki[i])
        else:
            raise ValueError(vid)
    return '\n'.join(stroki)


def zapisat(put, tekst):
    os.makedirs(os.path.dirname(put), exist_ok=True)
    with open(put, 'w', encoding='utf-8', newline='\n') as fajl:
        fajl.write(tekst)


def novaja_papka(imya):
    put = os.path.join(VREMENNOE, imya)
    os.makedirs(put, exist_ok=True)
    return put


def sobrat_papku(imya, izmenit=None, dobavit=None, chernoviki=False):
    # izmenit: {файл: [действия]}, dobavit: {файл: текст}; chernoviki — все статусы сделать черновиком
    izmenit, dobavit = izmenit or {}, dobavit or {}
    koren = novaja_papka(imya)
    for otnositelnyj, tekst in OBRAZCY.items():
        if otnositelnyj in izmenit:
            tekst = isporchit(tekst, *izmenit[otnositelnyj])
        if chernoviki:
            tekst = tekst.replace('статус: автопроверка |', 'статус: черновик |')
        zapisat(os.path.join(koren, otnositelnyj), tekst)
    for otnositelnyj, tekst in dobavit.items():
        zapisat(os.path.join(koren, otnositelnyj), tekst)
    return koren


def zapustit(*argumenty):
    # командная строка модуля → (код возврата, стандартный вывод, вывод ошибок)
    protsess = subprocess.run([sys.executable, '-X', 'utf8', SKRIPT] + [str(a) for a in argumenty],
                              capture_output=True, text=True, encoding='utf-8')
    return protsess.returncode, protsess.stdout, protsess.stderr


# ---------- Движок теста ----------

RAZDELY = []


def razdel(nazvanie, *funkcii):
    RAZDELY.append((nazvanie, funkcii))


class Proval(Exception):
    pass


ZAMETKI = []


def otmetit(tekst):
    ZAMETKI.append(tekst)


def raven(est, ozhidaetsya, chto=''):
    if est != ozhidaetsya:
        raise Proval(f'{chto}\n   ожидалось: {ozhidaetsya!r}\n   получилось: {est!r}')


def uslovie(verno, chto):
    if not verno:
        raise Proval(chto)


def proverit_odnu(papka, ozhidaemaya_stroka, publichnyj=False):
    # ровно одна строка, буква в букву
    raven(slovar.proverit(papka, publichnyj), [ozhidaemaya_stroka], 'список ошибок')


# =================== Таблица S1: каждая строка ===================

def test_nastoyashchij_slovar():
    """настоящий словарь slovar/ — `словарь в порядке: 2994 атомов`, код 0, не дольше 10 секунд"""
    nachalo = time.monotonic()
    kod, vyvod, oshibki = zapustit('proverit', NASTOYASHCHIJ)
    sekund = time.monotonic() - nachalo
    otmetit(f'вывод: {vyvod.strip()}')
    otmetit(f'время: {sekund:.2f} с')
    raven(oshibki, '', 'вывод ошибок')
    raven(kod, 0, 'код возврата')
    raven(vyvod, 'словарь в порядке: 2994 атомов\n', 'вывод')
    uslovie(sekund <= 10, f'дольше 10 секунд: {sekund:.2f} с')


def test_pustaja_papka():
    """пустая папка — `словарь в порядке: 0 атомов`, код 0"""
    papka = novaja_papka('pustaja')
    kod, vyvod, oshibki = zapustit('proverit', papka)
    raven((kod, vyvod, oshibki), (0, 'словарь в порядке: 0 атомов\n', ''), 'запуск proverit')


def test_papki_net():
    """папки нет — `нет папки <путь>`, код 2"""
    put = os.path.join(VREMENNOE, 'takoj-papki-net')
    kod, vyvod, oshibki = zapustit('proverit', put)
    raven((kod, vyvod, oshibki), (2, f'нет папки {put}\n', ''), 'запуск proverit')


def test_pravilo_bez_kontrprimera_chernovik():
    """правило без контрпримера, статус `черновик` — ошибок нет"""
    papka = sobrat_papku('pravilo-chernovik', {P_PRAVILO: [('убрать', 'контрпример')]}, chernoviki=True)
    kod, vyvod, _ = zapustit('proverit', papka)
    raven((kod, vyvod), (0, 'словарь в порядке: 15 атомов\n'), 'запуск proverit')


def test_pravilo_bez_kontrprimera_avtoproverska():
    """оно же, статус `автопроверка` — одна строка О13"""
    papka = sobrat_papku('pravilo-avtoproverska', {P_PRAVILO: [('убрать', 'контрпример')]})
    kod, vyvod, _ = zapustit('proverit', papka)
    raven((kod, vyvod), (1, 'О13 0008-pravilo-kratnosti.md: нет поля контрпример\n'), 'запуск proverit')


def test_fakt_nol_istochnik_nol():
    """факт `0001 = 0`, `источник: [0]`, статус `автопроверка` — ошибок нет"""
    papka = sobrat_papku('fakt-nol', {P_FAKT: [('заменить', 'истинность', '0001 = 0'), ('заменить', 'источник', '[0]')]})
    raven(slovar.proverit(papka), [], 'список ошибок')


def test_ssylka_na_arhiv():
    """ссылка на архив из постановки § 4 — ошибок нет"""
    papka = novaja_papka('ssylka')
    zapisat(os.path.join(papka, '0007-fakt-roditel-ivan-petr.md'), SSYLKA_IZ_4)
    kod, vyvod, _ = zapustit('proverit', papka)
    raven((kod, vyvod), (0, 'словарь в порядке: 1 атомов\n'), 'запуск proverit')


def test_sostav_bez_probelov():
    """`состав: 0004,0005` без пробела, оба есть — ошибок нет"""
    papka = sobrat_papku('sostav-bez-probelov', {P_UROK: [('заменить', 'состав', '0004,0005')]})
    raven(slovar.proverit(papka), [], 'список ошибок')


def kartochka_dlya_scheta(status, ekspertiza, **polya):
    # карточка руками, без файла: статус, экспертиза и что ещё нужно
    kartochka = {'тип': 'код', 'статус': status, 'экспертиза': ekspertiza, 'автор': 'автор', 'состав': 'нет',
                 'история': [{'дата': '2026-12-26', 'кто': 'проверяющий', 'что': 'тест'}]}
    kartochka.update(polya)
    return kartochka


def test_provereno_chernovik():
    """проверено: черновик, `экспертиза: -1` — `-1`"""
    kartochka = kartochka_dlya_scheta('черновик | 2026-12-26 | проверяющий', '-1')
    raven(slovar.schitat_provereno(kartochka, SEGODNYA), -1, 'проверено')


def test_provereno_avtoproverska():
    """проверено: автопроверка, `экспертиза: -1` — `1`"""
    kartochka = kartochka_dlya_scheta('автопроверка | 2026-12-26 | проверяющий', '-1')
    raven(slovar.schitat_provereno(kartochka, SEGODNYA), 1, 'проверено')


def test_provereno_ruchnaya_ekspertiza_nol():
    """проверено: ручная проверка, `экспертиза: 0` — `0`"""
    kartochka = kartochka_dlya_scheta('ручная проверка | 2026-12-26 | проверяющий', '0')
    raven(slovar.schitat_provereno(kartochka, SEGODNYA), 0, 'проверено')


def test_provereno_sam_avtor():
    """проверено: `экспертиза: 1`, ручную проверку поставил сам автор — `-1`"""
    kartochka = kartochka_dlya_scheta('ручная проверка | 2026-12-26 | автор', '1')
    raven(slovar.schitat_provereno(kartochka, SEGODNYA), -1, 'проверено')


def test_provereno_srok_ne_nastupil():
    """проверено: `срок: 2026-12-28`, автопроверка 2026-12-26, сегодня 2026-12-26 — `0`"""
    kartochka = kartochka_dlya_scheta('автопроверка | 2026-12-26 | проверяющий', '-1', срок='2026-12-28')
    raven(slovar.schitat_provereno(kartochka, '2026-12-26'), 0, 'проверено')


def test_provereno_proverka_ranshe_sroka():
    """проверено: она же, сегодня 2026-12-29 — `-1`: проверка раньше срока не считается"""
    kartochka = kartochka_dlya_scheta('автопроверка | 2026-12-26 | проверяющий', '-1', срок='2026-12-28')
    raven(slovar.schitat_provereno(kartochka, '2026-12-29'), -1, 'проверено')


def test_provereno_srok_neizvesten():
    """проверено: `срок: неизвестен`, автопроверка — `0`"""
    kartochka = kartochka_dlya_scheta('автопроверка | 2026-12-26 | проверяющий', '-1', срок='неизвестен')
    raven(slovar.schitat_provereno(kartochka, SEGODNYA), 0, 'проверено')


def test_publichnyj_privatnoe():
    """`--publichnyj` и карточка с `доступ: приватное` — строка О18, код 1"""
    papka = sobrat_papku('publichnyj', {P_GRAFA: [('добавить', 'доступ', 'приватное')]})
    kod, vyvod, _ = zapustit('proverit', papka)
    raven((kod, vyvod), (0, 'словарь в порядке: 15 атомов\n'), 'без --publichnyj')
    kod, vyvod, _ = zapustit('proverit', papka, '--publichnyj')
    raven((kod, vyvod), (1, 'О18 0013-grafa-klass.md: приватному атому не место в публичном словаре\n'), 'с --publichnyj')


def test_reestr_dvazhdy():
    """`reestr` дважды в один день — второй запуск файл не меняет"""
    papka = sobrat_papku('reestr-dvazhdy')
    put = os.path.join(papka, 'REESTR.md')
    kod1, vyvod1, oshibki1 = zapustit('reestr', papka, '--data', SEGODNYA)
    with open(put, 'rb') as fajl:
        pervyj, vremya1 = fajl.read(), os.stat(put).st_mtime_ns
    time.sleep(0.05)
    kod2, vyvod2, oshibki2 = zapustit('reestr', papka, '--data', SEGODNYA)
    with open(put, 'rb') as fajl:
        vtoroj, vremya2 = fajl.read(), os.stat(put).st_mtime_ns
    otmetit(f'первый запуск: код {kod1}, {vyvod1.strip()}')
    otmetit(f'второй запуск: код {kod2}, {vyvod2.strip()}')
    raven((oshibki1, oshibki2), ('', ''), 'вывод ошибок')
    raven((kod1, kod2), (0, 0), 'код возврата')
    raven(vtoroj, pervyj, 'содержание REESTR.md после второго запуска')
    raven(vremya2, vremya1, 'время изменения REESTR.md после второго запуска')


def test_najti_net_slova():
    """`najti` со словом, которого нет — `ничего не найдено`, код 0"""
    papka = sobrat_papku('najti-net')
    kod, vyvod, oshibki = zapustit('najti', papka, 'такогослованигденет')
    raven((kod, vyvod, oshibki), (0, 'ничего не найдено\n', ''), 'запуск najti')


razdel('Таблица S1 — каждая строка',
       test_nastoyashchij_slovar, test_pustaja_papka, test_papki_net,
       test_pravilo_bez_kontrprimera_chernovik, test_pravilo_bez_kontrprimera_avtoproverska,
       test_fakt_nol_istochnik_nol, test_ssylka_na_arhiv, test_sostav_bez_probelov,
       test_provereno_chernovik, test_provereno_avtoproverska, test_provereno_ruchnaya_ekspertiza_nol,
       test_provereno_sam_avtor, test_provereno_srok_ne_nastupil, test_provereno_proverka_ranshe_sroka,
       test_provereno_srok_neizvesten,
       test_publichnyj_privatnoe, test_reestr_dvazhdy, test_najti_net_slova)


# =================== Таблица S2: каждая строка ===================

def test_s2_istochnik_net_nol():
    """S2: `источник: нет`, `0001 = 0`, автопроверка — одна строка О05"""
    papka = sobrat_papku('s2-istochnik-net-nol', {P_FAKT: [('заменить', 'истинность', '0001 = 0'), ('заменить', 'источник', 'нет')]})
    proverit_odnu(papka, 'О05 0007-fakt-delit.md: поле источник: недопустимое значение нет')


def test_s2_istochnik_net_odin():
    """S2: `источник: нет`, `0001 = 1`, автопроверка — одна строка О05, без О16"""
    papka = sobrat_papku('s2-istochnik-net-odin', {P_FAKT: [('заменить', 'источник', 'нет')]})
    kod, vyvod, oshibki = zapustit('proverit', papka)
    raven((kod, vyvod, oshibki), (1, 'О05 0007-fakt-delit.md: поле источник: недопустимое значение нет\n', ''), 'запуск proverit')


def test_s2_istochnik_chuzhaya_pometka_chernovik():
    """S2: `источник: [О] урок`, черновик — одна строка О05"""
    papka = sobrat_papku('s2-istochnik-chernovik', {P_FAKT: [('заменить', 'источник', '[О] урок')]}, chernoviki=True)
    proverit_odnu(papka, 'О05 0007-fakt-delit.md: поле источник: недопустимое значение [О] урок')


def test_s2_istochnik_pometka_bez_teksta():
    """S2: `источник: [Н]` без текста — одна строка О05"""
    papka = sobrat_papku('s2-istochnik-bez-teksta', {P_FAKT: [('заменить', 'источник', '[Н]')]})
    proverit_odnu(papka, 'О05 0007-fakt-delit.md: поле источник: недопустимое значение [Н]')


def test_s2_istochnik_odin_bez_teksta():
    """S2: `источник: [А]` и `источник: [0]` одни, `0001 = 0` — ошибок нет"""
    for pometka, imja in (('[А]', 'avtora'), ('[0]', 'nol')):
        dejstviya = [('заменить', 'истинность', '0001 = 0'), ('заменить', 'источник', pometka)]
        raven(slovar.proverit(sobrat_papku('s2-istochnik-odin-' + imja, {P_FAKT: dejstviya})), [], f'список ошибок, источник {pometka}')


def test_s2_istochnik_nol_pri_edinice():
    """S2: `источник: [0]`, `0001 = 1`, автопроверка — одна строка О16, как раньше"""
    papka = sobrat_papku('s2-istochnik-nol-pri-edinice', {P_FAKT: [('заменить', 'источник', '[0]')]})
    proverit_odnu(papka, 'О16 0007-fakt-delit.md: факту / абзацу нужен источник с пометкой [Н], [П], [В] или [Д]')


def test_s2_istochnik_u_koda():
    """S2: у типа `код` `источник: где-то` — одна строка О05"""
    karta = isporchit(kartochka_koda('0015', 'opyt'), ('добавить', 'источник', 'где-то'))
    papka = sobrat_papku('s2-istochnik-u-koda', dobavit={'0001-realnost/0015-opyt.md': karta})
    proverit_odnu(papka, 'О05 0015-opyt.md: поле источник: недопустимое значение где-то')


def slovar_s_ne_utf8(imja):
    # учебный словарь + 0007 с `источник: нет` + один файл в Windows-1251 (0015-nechitaemyj)
    papka = sobrat_papku(imja, {P_FAKT: [('заменить', 'источник', 'нет')]},
                         dobavit={'0001-realnost/0015-nechitaemyj.md': kartochka_koda('0015', 'nechitaemyj')})
    put = os.path.join(papka, '0001-realnost', '0015-nechitaemyj.md')
    with open(put, 'rb') as fajl:
        bajty = fajl.read()
    with open(put, 'wb') as fajl:
        fajl.write(bajty.decode('utf-8').encode('cp1251'))
    return papka


def test_s2_ne_utf8_proverit():
    """S2: словарь, где один файл в Windows-1251 и один с `источник: нет` — две строки: О01 и О05, код 1
    (порядок по имени файла: сначала 0007, потом 0015)"""
    papka = slovar_s_ne_utf8('s2-ne-utf8-proverit')
    kod, vyvod, oshibki = zapustit('proverit', papka)
    raven((kod, oshibki), (1, ''), 'код возврата и вывод ошибок')
    raven(vyvod, 'О05 0007-fakt-delit.md: поле источник: недопустимое значение нет\n'
                 'О01 0015-nechitaemyj.md: нет блока атом\n', 'вывод proverit')


def test_s2_ne_utf8_reestr_najti():
    """S2: `reestr` и `najti` на том же словаре — код 0, без сообщений Питона об ошибке;
    файл не в UTF-8 в реестр и в поиск не попадает, остальные атомы — как прежде"""
    papka = slovar_s_ne_utf8('s2-ne-utf8-reestr')
    kod, vyvod, oshibki = zapustit('reestr', papka, '--data', SEGODNYA)
    raven((kod, oshibki), (0, ''), 'запуск reestr: код возврата и вывод ошибок')
    raven(vyvod, 'реестр записан: REESTR.md, атомов: 15\n', 'запуск reestr: вывод')
    with open(os.path.join(papka, 'REESTR.md'), encoding='utf-8') as fajl:
        stroki = fajl.read().splitlines()
    raven(stroki[2], f'Построен {SEGODNYA} программой ii-py/slovar/slovar.py: 15 атомов. Руками не править.', 'шапка реестра')
    raven(len(stroki[6:]), 15, 'число строк реестра')
    uslovie(all('nechitaemyj' not in stroka for stroka in stroki), 'файл не в UTF-8 попал в реестр')
    kod, vyvod, oshibki = zapustit('najti', papka, 'nechitaemyj')
    raven((kod, vyvod, oshibki), (0, 'ничего не найдено\n', ''), 'запуск najti')
    raven([k['imja'] for k in slovar.najti(papka, 'учебный')],
          ['0003-uchebnyj-urok.md', '0007-fakt-delit.md', '0009-abzac-tekst.md', '0010-urok-raspoznavanie-rechi.md',
           '0011-fakt-god-1190.md', '9001-uchebnyj-opyt.md'], 'поиск по остальным атомам')


razdel('Таблица S2 — каждая строка (последние две — те же тесты, что в S1: ссылка из § 4 и настоящий словарь)',
       test_s2_istochnik_net_nol, test_s2_istochnik_net_odin, test_s2_istochnik_chuzhaya_pometka_chernovik,
       test_s2_istochnik_pometka_bez_teksta, test_s2_istochnik_odin_bez_teksta, test_s2_istochnik_nol_pri_edinice,
       test_s2_istochnik_u_koda, test_s2_ne_utf8_proverit, test_s2_ne_utf8_reestr_najti,
       test_ssylka_na_arhiv, test_nastoyashchij_slovar)


# =================== Образцы § 11 постановки (кроме снятой О12 и О19 этапа 2) ===================

def test_obrazec_bez_oshibok():
    """§ 11: сам учебный словарь образцов (15 атомов) — ошибок нет"""
    papka = sobrat_papku('obrazec-chistyj')
    kod, vyvod, _ = zapustit('proverit', papka)
    raven((kod, vyvod), (0, 'словарь в порядке: 15 атомов\n'), 'запуск proverit')


def test_o07_mir_0099():
    """§ 11: в 0007 `истинность: 0099 = 1` — О07"""
    papka = sobrat_papku('o7-0099', {P_FAKT: [('заменить', 'истинность', '0099 = 1')]})
    proverit_odnu(papka, 'О07 0007-fakt-delit.md: истинность: мира 0099 нет')


def test_o07_samosslka_fakta():
    """§ 11: в 0007 `истинность: 0001 = 1, 0007 = 1` — О07 (0007 — факт, не мир)"""
    papka = sobrat_papku('o7-samosylka', {P_FAKT: [('заменить', 'истинность', '0001 = 1, 0007 = 1')]})
    proverit_odnu(papka, 'О07 0007-fakt-delit.md: истинность: мира 0007 нет')


def test_o06_stranica_s_istinnostyu():
    """§ 11: в 0010 `истинность: 0001 = 1` — О06 (у страницы HTML — `—`)"""
    papka = sobrat_papku('o6-stranica', {P_UROK: [('заменить', 'истинность', '0001 = 1')]})
    proverit_odnu(papka, 'О06 0010-urok-raspoznavanie-rechi.md: истинность у типа страница HTML должна быть —')


def test_o10_krug_sam_v_sebe():
    """§ 11: в 0010 `состав: 0007, 0010` — О10"""
    papka = sobrat_papku('o10-sam-v-sebe', {P_UROK: [('заменить', 'состав', '0007, 0010')]})
    proverit_odnu(papka, 'О10 0010-urok-raspoznavanie-rechi.md: круг в составе: 0010 → 0010')


def test_o14_privatnaya_chast():
    """§ 11: 0009 сделан `приватное`, 0010 остался `публичное` — О14"""
    papka = sobrat_papku('o14-privatnoe', {P_ABZAC: [('добавить', 'доступ', 'приватное')]})
    proverit_odnu(papka, 'О14 0010-urok-raspoznavanie-rechi.md: доступ: в составе есть приватное, составной атом не может быть публичное')


def test_o16_net_istochnika():
    """§ 11: в 0007 убран `источник` — О16"""
    papka = sobrat_papku('o16-net-istochnika', {P_FAKT: [('убрать', 'источник')]})
    proverit_odnu(papka, 'О16 0007-fakt-delit.md: факту / абзацу нужен источник с пометкой [Н], [П], [В] или [Д]')


def test_o16_istochnik_nol():
    """§ 11: в 0007 `истинность: 0001 = -1` и `источник: [0]` — О16"""
    papka = sobrat_papku('o16-istochnik-nol', {P_FAKT: [('заменить', 'истинность', '0001 = -1'), ('заменить', 'источник', '[0]')]})
    proverit_odnu(papka, 'О16 0007-fakt-delit.md: факту / абзацу нужен источник с пометкой [Н], [П], [В] или [Д]')


def test_o04_lishnee_pole():
    """§ 11: в 0007 добавлено `критичный: 0` — О04 (лишнее поле)"""
    papka = sobrat_papku('o4-lishnee', {P_FAKT: [('добавить', 'критичный', '0')]})
    proverit_odnu(papka, 'О04 0007-fakt-delit.md: лишнее поле критичный')


def test_o04_pole_povtoreno():
    """§ 11: в 0007 `тема` записана дважды — О04 (поле повторено)"""
    papka = sobrat_papku('o4-povtor', {P_FAKT: [('повторить', 'тема')]})
    proverit_odnu(papka, 'О04 0007-fakt-delit.md: поле тема повторено')


def test_o05_ekspertiza_protiv_pravdy():
    """§ 11: в 0007 `экспертиза: -1` при `0001 = 1` — О05"""
    papka = sobrat_papku('o5-ekspertiza', {P_FAKT: [('добавить', 'экспертиза', '-1')]})
    proverit_odnu(papka, 'О05 0007-fakt-delit.md: поле экспертиза: значение -1 недопустимо — это правда о реальном мире')


razdel('Образцы § 11 постановки — ровно одна строка (кроме снятой О12 и О19 этапа 2)',
       test_obrazec_bez_oshibok,
       test_o07_mir_0099, test_o07_samosslka_fakta, test_o06_stranica_s_istinnostyu, test_o10_krug_sam_v_sebe,
       test_o14_privatnaya_chast, test_o16_net_istochnika, test_o16_istochnik_nol,
       test_o04_lishnee_pole, test_o04_pole_povtoreno, test_o05_ekspertiza_protiv_pravdy)


# =================== Свои образцы ===================

def test_o01_net_bloka():
    """свой образец: файл без блока `атом` — О01"""
    papka = sobrat_papku('o1-net-bloka', dobavit={'0001-realnost/0015-bez-bloka.md': 'Здесь блока «атом» нет.\n'})
    proverit_odnu(papka, 'О01 0015-bez-bloka.md: нет блока атом')


def test_o01_dva_bloka():
    """свой образец: файл с двумя блоками `атом` — О01 `блоков атом больше одного`"""
    papka = sobrat_papku('o1-dva-bloka', dobavit={'0001-realnost/0015-dva-bloka.md': kartochka_koda('0015', 'dva-bloka') + '\n' + kartochka_koda('0015', 'dva-bloka')})
    proverit_odnu(papka, 'О01 0015-dva-bloka.md: блоков атом больше одного')


def test_o02_id_ne_tot():
    """свой образец: `id` не совпадает с именем файла — О02"""
    papka = sobrat_papku('o2-id', dobavit={'0001-realnost/0015-opyt.md': kartochka_koda('0015', 'opyt', ident='0015-drugoe')})
    proverit_odnu(papka, 'О02 0015-opyt.md: id не совпадает с именем файла')


def test_o02_malo_cifr():
    """свой образец: в `id` меньше четырёх цифр (`12-opyt`) — О02"""
    papka = sobrat_papku('o2-malo-cifr', dobavit={'0001-realnost/12-opyt.md': kartochka_koda('12', 'opyt')})
    proverit_odnu(papka, 'О02 12-opyt.md: id не совпадает с именем файла')


def test_o03_nomer_zanyat():
    """свой образец: три файла с номером 0015 — О03 у каждого следующего («файлом …» — путь внутри словаря)"""
    papka = sobrat_papku('o3-nomer', dobavit={'0001-realnost/0015-opyt.md': kartochka_koda('0015', 'opyt'),
                                              '0001-realnost/0015-vtoroj.md': kartochka_koda('0015', 'vtoroj'),
                                              '0001-realnost/0002-mir-knigi/0015-tretij.md': kartochka_koda('0015', 'tretij')})
    raven(slovar.proverit(papka), ['О03 0015-tretij.md: номер 0015 уже занят файлом 0001-realnost/0015-opyt.md',
                                   'О03 0015-vtoroj.md: номер 0015 уже занят файлом 0001-realnost/0015-opyt.md'], 'список ошибок')


def test_ne_kartochki_propuskayutsya():
    """свой образец: README.md, REESTR.md, sistema/PAMYAT.md, файлы не .md и .md без номера пропускаются молча"""
    papka = sobrat_papku('propusk', dobavit={'README.md': '# словарь\n', 'REESTR.md': '# реестр\n', 'sistema/PAMYAT.md': '# память\n',
                                             '0001-realnost/kandidaty/9070-pechatnaya-forma.html': '<html></html>\n',
                                             '0001-realnost/kandidaty/zametka.md': 'не карточка: нет номера\n'})
    kod, vyvod, _ = zapustit('proverit', papka)
    raven((kod, vyvod), (0, 'словарь в порядке: 15 атомов\n'), 'запуск proverit')


def test_poryadok_strok():
    """свой образец: строки идут по имени файла, затем по коду"""
    papka = sobrat_papku('poryadok', {P_PRAVILO: [('убрать', 'контрпример')],
                                      P_FAKT: [('добавить', 'критичный', '0'), ('добавить', 'экспертиза', '-1')]})
    raven(slovar.proverit(papka), [
        'О04 0007-fakt-delit.md: лишнее поле критичный',
        'О05 0007-fakt-delit.md: поле экспертиза: значение -1 недопустимо — это правда о реальном мире',
        'О13 0008-pravilo-kratnosti.md: нет поля контрпример'], 'список ошибок')


def test_o09_atoma_net():
    """свой образец: в `состав` назван атом, которого нет — О09"""
    papka = sobrat_papku('o9-atoma-net', {P_UROK: [('заменить', 'состав', '0007, 9999')]})
    proverit_odnu(papka, 'О09 0010-urok-raspoznavanie-rechi.md: состав: атома 9999 нет')


def test_o11_status():
    """свой образец: статус `готово | 2026-11-18 | тест` — О11"""
    papka = sobrat_papku('o11-status', {P_PRAVILO: [('заменить', 'статус', f'готово | {DATA} | {KTO}')]})
    proverit_odnu(papka, 'О11 0008-pravilo-kratnosti.md: статус: нужно «значение | дата | кто»')


def test_o15_istoriya():
    """свой образец: дата статуса не совпадает с последней записью истории — О15"""
    papka = sobrat_papku('o15-istoriya', {P_PRAVILO: [('заменить', 'статус', f'автопроверка | 2026-11-19 | {KTO}')]})
    proverit_odnu(papka, 'О15 0008-pravilo-kratnosti.md: история не совпадает со статусом')


def test_ssylka_i_atom_v_arhive_ne_povtor():
    """свой образец: пара «ссылка — её атом в архиве» с номером 0016 — не повтор номера (Р95), ошибок нет"""
    ssylka = isporchit(SSYLKA_IZ_4, ('заменить', 'id', '0016-fakt-rodstvo'), ('заменить', 'архив', 'ii-komanda | — | slovar/arhiv/0016-fakt-rodstvo.md'))
    atom = kartochka(shapka('0016', 'fakt-rodstvo', 'факт', 'родство', 'Иван — родитель Петра',
                            'факт родства для вывода и составления слов', 'нет', 'связь Иван -> Пётр: родитель')
                     + [('изменяет', 'нет'), ('истинность', '0001 = 1'), ('источник', '[П] учебный пример'),
                         ('статус', STATUS), ('версия', VERSIYA), ('автор', 'учитель'), ('состав', 'нет'),
                         ('история', istoriya('создан как учебный атом в архиве'))])
    papka = sobrat_papku('ssylka-i-atom', dobavit={
        '0001-realnost/0002-mir-knigi/0016-fakt-rodstvo.md': ssylka,
        'arhiv/0016-fakt-rodstvo.md': atom})
    kod, vyvod, _ = zapustit('proverit', papka)
    raven((kod, vyvod), (0, 'словарь в порядке: 17 атомов\n'), 'запуск proverit')
    # вторая ссылка с тем же номером — уже повтор номера; «файлом …» — путь внутри словаря
    papka2 = sobrat_papku('ssylka-dve', dobavit={
        '0001-realnost/0002-mir-knigi/0016-fakt-rodstvo.md': ssylka,
        '0001-realnost/0003-uchebnyj-urok/0016-fakt-rodstvo2.md': isporchit(ssylka, ('заменить', 'id', '0016-fakt-rodstvo2')),
        'arhiv/0016-fakt-rodstvo.md': atom})
    proverit_odnu(papka2, 'О03 0016-fakt-rodstvo2.md: номер 0016 уже занят файлом arhiv/0016-fakt-rodstvo.md')


razdel('Свои образцы — по одному на О01, О02, О03, О09, О11, О15',
       test_o01_net_bloka, test_o01_dva_bloka, test_o02_id_ne_tot, test_o02_malo_cifr, test_o03_nomer_zanyat,
       test_o09_atoma_net, test_o11_status, test_o15_istoriya, test_ssylka_i_atom_v_arhive_ne_povtor,
       test_ne_kartochki_propuskayutsya, test_poryadok_strok)


# =================== Слова: прочитать, счёт «проверено», реестр, найти ===================

def test_prochitat_umolchaniya():
    """прочитать: подставляет умолчания типа, «история» — список записей, содержание — текст ниже блока"""
    papka = sobrat_papku('prochitat')
    kartochka, soderzhanie = slovar.prochitat(os.path.join(papka, P_FAKT))
    raven((kartochka['изменяет'], kartochka['состав'], kartochka['экспертиза'], kartochka['истинность']),
          ('нет', 'нет', '0', '0001 = 1'), 'умолчания факта')
    raven(kartochka['история'], [{'дата': DATA, 'кто': KTO, 'что': 'создан как учебный факт образца § 11'}], 'история')
    raven(soderzhanie.strip(), '12 = 3 · 4.', 'содержание')
    kartochka, _ = slovar.prochitat(os.path.join(papka, P_GRAFA))
    raven((kartochka['истинность'], kartochka['изменяет'], kartochka['состав'], kartochka['экспертиза'], kartochka['обязательно']),
          ('—', 'нет', 'нет', '-1', '1'), 'умолчания элемента формы (обязательно: 1 записано руками)')
    kartochka, _ = slovar.prochitat(os.path.join(papka, P_OGOVORKA_4))
    raven((kartochka['источник'], kartochka['экспертиза']), ('[А]', '-1'), 'умолчания правило-условность')


def test_prochitat_ssylka_bez_umolchanij():
    """прочитать: в ссылку на архив умолчания не подставляются"""
    papka = novaja_papka('prochitat-ssylka')
    put = os.path.join(papka, '0007-fakt-roditel-ivan-petr.md')
    zapisat(put, SSYLKA_IZ_4)
    kartochka, _ = slovar.prochitat(put)
    raven(sorted(kartochka), sorted(['id', 'тип', 'тема', 'описание', 'назначение', 'вход', 'выход', 'изменяет', 'состав', 'архив']), 'поля ссылки')
    raven(kartochka['архив'], 'ii-komanda | — | slovar/arhiv/0007-fakt-roditel-ivan-petr.md', 'архив')


def test_ssylka_tolko_svoi_proverki():
    """ссылка: положены только О01–О05, О09, О10, О14, О18 (Р95) — статус и историю у неё не спрашивают"""
    papka = novaja_papka('ssylka-proverki')
    put = os.path.join(papka, '0007-fakt-roditel-ivan-petr.md')
    zapisat(put, isporchit(SSYLKA_IZ_4, ('заменить', 'состав', '9999')))
    proverit_odnu(papka, 'О09 0007-fakt-roditel-ivan-petr.md: состав: атома 9999 нет')
    zapisat(put, isporchit(SSYLKA_IZ_4, ('добавить', 'статус', STATUS)))
    proverit_odnu(papka, 'О04 0007-fakt-roditel-ivan-petr.md: лишнее поле статус')
    zapisat(put, isporchit(SSYLKA_IZ_4, ('заменить', 'тип', 'выдумка')))
    proverit_odnu(papka, 'О05 0007-fakt-roditel-ivan-petr.md: поле тип: недопустимое значение выдумка')


def test_sostavnoe_provereno():
    """счёт «проверено»: у составного — «и» по частям (меньшее); часть в круге — 0"""
    schitat = slovar.schitat_provereno
    # 0010 сам по себе 1 (автопроверка, экспертиза -1), но его части с экспертизой 0 → целое 0
    slovar_dannye = slovar.chitat_slivar(sobrat_papku('schitat-sostav'))
    karta = {k['nomer']: k for k in slovar_dannye['kartochki']}
    raven(schitat(karta[10]['kartochka'], SEGODNYA), 1, '0010 без словаря — только своё значение')
    raven(schitat(karta[10]['kartochka'], SEGODNYA, slovar_dannye), 0, '0010 с частями')
    # 0006 собран из 0004; пока 0004 не в круге — 1, в круге (0004 → 0005 → 0004) — 0
    papka = sobrat_papku('schitat-krug', {P_OGOVORKA_4: [('добавить', 'состав', '0005')],
                                         P_OGOVORKA_5: [('заменить', 'состав', '0004')],
                                         P_OGOVORKA_6: [('добавить', 'состав', '0004')]})
    slovar_krug = slovar.chitat_slivar(papka)
    karta = {k['nomer']: k for k in slovar_krug['kartochki']}
    raven(schitat(karta[6]['kartochka'], SEGODNYA, slovar_krug), 0, '0006: часть 0004 в круге')
    proverit_odnu(papka, 'О10 0004-ogovorka-realnosti.md: круг в составе: 0004 → 0005 → 0004')


def test_provereno_ruchnaya_chuzhimi():
    """счёт «проверено»: ручная проверка чужими глазами при экспертизе 1 — 1 (Р87)"""
    kartochka, _ = slovar.prochitat(os.path.join(sobrat_papku('schitat-chuzhimi'), P_UTVERZHDENIE))
    raven(slovar.schitat_provereno(kartochka, SEGODNYA), 1, 'проверено 0014')


def test_reestr_tablica():
    """реестр: файл REESTR.md — по возрастанию номера, колонки и «утверждено» по § 6"""
    papka = sobrat_papku('reestr-tablica')
    tekst = slovar.reestr(papka, segodnya=SEGODNYA)
    with open(os.path.join(papka, 'REESTR.md'), encoding='utf-8') as fajl:
        raven(fajl.read(), tekst, 'файл REESTR.md совпадает с тем, что вернуло слово')
    stroki = tekst.splitlines()
    raven(stroki[:4], ['# Реестр словаря', '', f'Построен {SEGODNYA} программой ii-py/slovar/slovar.py: 15 атомов. Руками не править.', ''], 'шапка')
    raven(stroki[4], '| Номер | Имя | Тип | Мир | Истинность | Экспертиза | Статус | Проверено | Доступ | Версия | Состав | Утверждено |', 'заголовок')
    raven(stroki[5], '|---|---|---|---|---|---|---|---|---|---|---|---|', 'разделитель')
    stroki_tablicy = stroki[6:]
    raven([s.split(' | ')[0].strip('| ') for s in stroki_tablicy],
          ['0001', '0002', '0003', '0004', '0005', '0006', '0007', '0008', '0009', '0010', '0011', '0012', '0013', '0014', '9001'], 'порядок номеров')
    status = STATUS.replace(' | ', ' \\| ')
    versiya = VERSIYA.replace(' | ', ' \\| ')
    raven(stroki_tablicy[0], f'| 0001 | realnost | описание мира | 0001 | 0001 = 1 | 1 | {status} | -1 | публичное | {versiya} | 0004 | нет |', 'строка 0001')
    raven(stroki_tablicy[3], f'| 0004 | ogovorka-realnosti | правило-условность | 0001 | — | -1 | {status} | 1 | публичное | {versiya} | нет | - |', 'строка 0004')
    raven(stroki_tablicy[6], f'| 0007 | fakt-delit | факт | 0001 | 0001 = 1 | 0 | {status} | 0 | публичное | {versiya} | нет | нет |', 'строка 0007')
    raven(stroki_tablicy[9], f'| 0010 | urok-raspoznavanie-rechi | страница HTML | 0003 | — | -1 | {status} | 0 | публичное | {versiya} | 0007, 0008, 0009 | - |', 'строка 0010')
    raven(stroki_tablicy[13], f'| 0014 | utverzhdenie-opyt | утверждение | 0001 | 0001 = 1 | 1 | {STRAZH.replace(" | ", " \\| ")} | 1 | публичное | {versiya} | нет | да |', 'строка 0014')
    raven(stroki_tablicy[14], f'| 9001 | uchebnyj-opyt | данные | 0001 | — | -1 | {status} | 1 | публичное | {versiya} | нет | - |', 'строка 9001')
    kod, vyvod, _ = zapustit('reestr', papka, '--data', SEGODNYA)
    raven((kod, vyvod), (0, 'реестр записан: REESTR.md, атомов: 15\n'), 'запуск reestr')


def test_reestr_goden_do():
    """реестр: после `годен до` истинность считается 0 — «утверждено» уже не «да» (Р86)"""
    papka = sobrat_papku('reestr-goden-do', {P_UTVERZHDENIE: [('добавить', 'годен до', '2026-12-25')]})
    raven(slovar.reestr(papka, segodnya='2026-12-25').splitlines()[6 + 13].split(' | ')[-1].strip('| '), 'да', 'в последний годный день')
    raven(slovar.reestr(papka, segodnya='2026-12-26').splitlines()[6 + 13].split(' | ')[-1].strip('| '), 'нет', 'после годен до')


def test_reestr_svodka():
    """реестр <номер мира>: сводка расхождений мира с опорой (Р14); в опоре записи нет — `нет записи`"""
    papka = sobrat_papku('reestr-svodka')
    raven(slovar.reestr(papka, 2, segodnya=SEGODNYA).splitlines(), [
        'Сводка расхождений мира 0002 с опорой 0001', '',
        '| Номер | Имя | В мире | В опоре |', '|---|---|---|---|',
        '| 0011 | fakt-god-1190 | 1 | -1 |', '| 0012 | pravilo-igrovoe | 1 | нет записи |'], 'сводка мира 0002')
    raven(slovar.reestr(papka, 3, segodnya=SEGODNYA).splitlines(), [
        'Сводка расхождений мира 0003 с опорой 0001', '',
        '| Номер | Имя | В мире | В опоре |', '|---|---|---|---|',
        '| 0008 | pravilo-kratnosti | 1 | нет записи |', '| 0009 | abzac-tekst | 0 | нет записи |'], 'сводка мира 0003')
    raven(slovar.reestr(papka, 1, segodnya=SEGODNYA).splitlines(), [
        'Сводка расхождений мира 0001 с опорой 0001', '', 'Расхождений нет.'], 'сводка Реальности')
    kod, vyvod, oshibki = zapustit('reestr', papka, '2')
    raven((kod, oshibki), (0, ''), 'запуск reestr <папка> 2')
    uslovie(vyvod.startswith('Сводка расхождений мира 0002 с опорой 0001'), f'запуск печатает сводку на экран: {vyvod!r}')


def test_reestr_mir_net():
    """реестр <номер мира>: мира с таким номером в словаре нет — `мира 0099 нет`, код 2"""
    papka = sobrat_papku('reestr-mir-net')
    kod, vyvod, oshibki = zapustit('reestr', papka, '99')
    raven((kod, vyvod, oshibki), (2, 'мира 0099 нет\n', ''), 'запуск reestr <папка> 99')


def test_najti_poryadok():
    """найти: без учёта регистра, ё = е; сначала постоянные, потом кандидаты, внутри — по номеру"""
    papka = sobrat_papku('najti')
    ozhidaemye = ['0003-uchebnyj-urok.md', '0007-fakt-delit.md', '0009-abzac-tekst.md',
                  '0010-urok-raspoznavanie-rechi.md', '0011-fakt-god-1190.md', '9001-uchebnyj-opyt.md']
    raven([k['imja'] for k in slovar.najti(papka, 'УЧЁБНЫЙ')], ozhidaemye, 'порядок найденного')
    raven([k['imja'] for k in slovar.najti(papka, 'учебный')], ozhidaemye, 'то же без ё и с прописной')
    raven(slovar.najti(papka, 'nigde-takogo-slova'), [], 'слово не найдено')
    kod, vyvod, _ = zapustit('najti', papka, 'УЧЁБНЫЙ')
    raven((kod, vyvod), (0, '\n'.join([
        '0003-uchebnyj-urok · описание мира · учебный урок',
        '0007-fakt-delit · факт · арифметика',
        '0009-abzac-tekst · абзац печатного материала · арифметика',
        '0010-urok-raspoznavanie-rechi · страница HTML · учебный урок',
        '0011-fakt-god-1190 · факт · мир книги',
        '9001-uchebnyj-opyt · данные · учебный опыт', 'найдено: 6 атомов']) + '\n'), 'запуск najti')


def test_izvestnaya_dyra_dostup():
    """известная дыра (S1): поле «доступ» открыто слабее папки — постановка § 9 зовёт ошибкой, кода нет;
    программа здесь молчит, но доступ не слабее папки: О18 с --publichnyj срабатывает, в реестре — приватное"""
    karta = isporchit(kartochka_koda('0017', 'iz-vhoda'), ('добавить', 'доступ', 'публичное'))
    papka = sobrat_papku('dyra-dostup', dobavit={'vhod/0017-iz-vhoda.md': karta})
    raven(slovar.proverit(papka, publichnyj=True),
          ['О18 0017-iz-vhoda.md: приватному атому не место в публичном словаре'], 'список ошибок с --publichnyj')
    status = STATUS.replace(' | ', ' \\| ')
    versiya = VERSIYA.replace(' | ', ' \\| ')
    stroki = [s for s in slovar.reestr(papka, segodnya=SEGODNYA).splitlines() if s.startswith('| 0017 ')]
    raven(stroki, [f'| 0017 | iz-vhoda | код | - | — | -1 | {status} | 1 | приватное | {versiya} | нет | - |'], 'строка реестра')


def test_dlinnaya_tsepochka_sostava():
    """счёт «проверено»: цепочка состава из 1500 звеньев считается до низу, без ошибки рекурсии"""
    koren = 2000
    dobavit = {}
    for i in range(1500):
        nomer = '%04d' % (koren + i)
        dejstviya = [('добавить', 'состав', '%04d' % (koren + i + 1))] if i < 1499 else [('добавить', 'экспертиза', '0')]
        dobavit['0001-realnost/tsep/%s-zveno.md' % nomer] = isporchit(kartochka_koda(nomer, 'zveno'), *dejstviya)
    dannye = slovar.chitat_slivar(sobrat_papku('dlinnaya-tsepochka', dobavit=dobavit))
    verh = [k for k in dannye['kartochki'] if k['nomer'] == koren][0]
    raven(slovar.schitat_provereno(verh['kartochka'], SEGODNYA, dannye), 0, 'проверено верхнего звена: в самом низу экспертиза 0')
    niz = [k for k in dannye['kartochki'] if k['nomer'] == koren + 1499][0]
    raven(slovar.schitat_provereno(niz['kartochka'], SEGODNYA, dannye), 0, 'проверено нижнего звена')


razdel('Слова — прочитать, счёт «проверено», реестр, найти',
       test_prochitat_umolchaniya, test_prochitat_ssylka_bez_umolchanij, test_ssylka_tolko_svoi_proverki,
       test_sostavnoe_provereno, test_provereno_ruchnaya_chuzhimi, test_dlinnaya_tsepochka_sostava,
       test_reestr_tablica, test_reestr_goden_do, test_reestr_svodka, test_reestr_mir_net, test_najti_poryadok,
       test_izvestnaya_dyra_dostup)


def test_reestr_nastoyashchij():
    """реестр на копии настоящего словаря: построен, строк столько же, сколько атомов"""
    nachalo = time.monotonic()
    papka = shutil.copytree(NASTOYASHCHIJ, os.path.join(VREMENNOE, 'kopiya-nastoyashchego'))
    tekst = slovar.reestr(papka, segodnya=SEGODNYA)
    stroki_tablicy = tekst.splitlines()[6:]
    otmetit(f'время вместе с копированием: {time.monotonic() - nachalo:.2f} с')
    otmetit(tekst.splitlines()[2])
    for stroka in stroki_tablicy[:3]:
        otmetit(stroka)
    raven(len(stroki_tablicy), 2994, 'число строк реестра')
    raven(os.path.isfile(os.path.join(papka, 'REESTR.md')), True, 'файл REESTR.md')
    for nomer_kolonki, nazvanie in ((7, 'проверено'), (11, 'утверждено')):
        znacheniya = [s.split(' | ')[nomer_kolonki].strip('| ') for s in stroki_tablicy]
        schet = {z: znacheniya.count(z) for z in sorted(set(znacheniya))}
        otmetit(f'«{nazvanie}» по словарю: {schet}')


razdel('Настоящий словарь — реестр на копии', test_reestr_nastoyashchij)


# =================== Находки, ждут решения ===================
# Входы, на которые постановка ответа не даёт или даёт спорный.
# Здесь закреплено, как программа себя ведёт сейчас, — без починки; решение за автором.

def test_nahodka_1_ploskij_slovar():
    """находка 1: карточки лежат прямо в словаре, без папок-миров (как таблица § 11) —
    Реальность не узнаётся, самоссылка `0001 = 1` даёт О07; кода «карточка вне мира» нет"""
    koren = novaja_papka('nahodka-1-ploskij')
    for otnositelnyj, tekst in OBRAZCY.items():
        zapisat(os.path.join(koren, os.path.basename(otnositelnyj)), tekst)
    raven(slovar.proverit(koren), ['О07 0001-realnost.md: истинность: мира 0001 нет'], 'список ошибок')


def test_nahodka_3_versiya_bez_kogo():
    """находка 3: `версия` без «кто» (`2026-11-18`) — программа молчит:
    грамматика говорит «не принимает», но кода не называет"""
    papka = sobrat_papku('nahodka-3-versiya', {P_FAKT: [('заменить', 'версия', DATA)]})
    raven(slovar.proverit(papka), [], 'список ошибок')


def test_nahodka_4_stroka_bez_dvoetochiya():
    """находка 4: строка блока без двоеточия — О04 `лишнее поле <первое слово>`;
    что считать «началом строки», задание не говорит"""
    papka = sobrat_papku('nahodka-4-stroka')
    put = os.path.join(papka, P_FAKT)
    with open(put, encoding='utf-8') as fajl:
        tekst = fajl.read().replace('вход: нет\n', 'вход: нет\nпросто текст в блоке\n')
    zapisat(put, tekst)
    raven(slovar.proverit(papka), ['О04 0007-fakt-delit.md: лишнее поле просто'], 'список ошибок')


razdel('Находки, ждут решения — закреплено как есть, без починки',
       test_nahodka_1_ploskij_slovar, test_nahodka_3_versiya_bez_kogo, test_nahodka_4_stroka_bez_dvoetochiya)


# ---------- Запуск ----------

def main():
    proshlo, upalo = 0, 0
    try:
        for nazvanie, funkcii in RAZDELY:
            print(f'\n== {nazvanie}')
            for funkciya in funkcii:
                del ZAMETKI[:]
                stroki_imeni = (funkciya.__doc__ or funkciya.__name__).strip().splitlines()
                try:
                    funkciya()
                    proshlo += 1
                    print(f'ок      {stroki_imeni[0]}')
                except Proval as oshibka:
                    upalo += 1
                    print(f'ПРОВАЛ  {stroki_imeni[0]}\n        {oshibka}')
                except Exception as oshibka:  # тест должен показать любое падение
                    upalo += 1
                    print(f'СЛОМАЛОСЬ {stroki_imeni[0]}\n        {type(oshibka).__name__}: {oshibka}')
                for stroka in stroki_imeni[1:] + ZAMETKI:
                    print(f'        {stroka.strip()}')
    finally:
        shutil.rmtree(VREMENNOE, ignore_errors=True)
    print(f'\nитог: прошло {proshlo}, провалов {upalo}')
    return int(upalo > 0)


if __name__ == '__main__':
    sys.exit(main())
