# test_slovar: тест модуля словаря по таблицам заданий 021 (части S1 и S2), 065 (часть S3) и 066 (часть S4)
# Запуск из корня репозитория:  python3 ii-py/slovar/test_slovar.py
# Код выхода: 0 — всё прошло, 1 — есть провалы.
# Образцы — учебные, без людей; собираются во временной папке внутри ii-py/slovar/ и убираются после теста.
# Разделы: «Таблица S1» — каждая строка таблицы задания S1; «Таблица S2» — каждая строка таблицы задания S2;
#          «Образцы § 11» — испорченные образцы постановки; «Свои образцы»;
#          «Слова» — прочитать, счёт «проверено», реестр, поиск; «Настоящий словарь» — реестр на копии;
#          «Таблица S3» — каждая строка таблицы задания S3: ворота наружу и О19;
#          «Таблица S4» — каждая строка таблицы задания S4: случаи, которых не было в постановке (бывшие находки — тоже);
#          «Находки, ждут решения» — входы, на которые у постановки и заданий нет ответа; закреплены как есть, без починки.
import os
import shutil
import stat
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

# Атом, на который ведёт ссылка § 4: тот же id, лежит в архивном словаре репозитория ii-komanda (этап 2а, О19)
ATOM_IZ_4 = kartochka(shapka('0007', 'fakt-roditel-ivan-petr', 'факт', 'родство', 'Иван — родитель Петра',
                             'факт родства для вывода и составления слов', 'нет', 'связь Иван -> Пётр: родитель')
                      + [('изменяет', 'нет'), ('истинность', '0001 = 1'), ('источник', '[П] учебный пример'),
                          ('статус', STATUS), ('версия', VERSIYA), ('автор', 'учитель'), ('состав', 'нет'),
                          ('история', istoriya('создан как учебный атом в архиве'))])
IMJA_SSYLKI_0007 = '0007-fakt-roditel-ivan-petr.md'
PUT_ARHIVA_0007 = 'slovar/arhiv/0007-fakt-roditel-ivan-petr.md'  # путь из адреса ссылки § 4
STROKA_O19_NET = 'О19 ' + IMJA_SSYLKI_0007 + ': архив: атома по адресу нет'
STROKA_O19_NE_OTKRYVAETSYA = 'О19 ' + IMJA_SSYLKI_0007 + ': архив: адрес не открывается'


# ---------- Образцы S3 (ворота наружу): проверенный факт и проверенная страница с частями ----------
# Ссылка на архив в месте атома, шапка — по образцу § 4; адрес — «репозиторий | коммит | путь»
def ssylka_s3(nomer, imja, tip, vyhod, adres):
    polya = [('id', f'{nomer}-{imja}'), ('тип', tip), ('тема', 'учебный урок'), ('описание', 'учебный атом для ворот'),
             ('назначение', 'проверить ворота наружу'), ('вход', 'нет'), ('выход', vyhod), ('изменяет', 'нет'),
             ('состав', 'нет'), ('архив', adres)]
    return kartochka(polya)


def s3_kartochka(nomer, imja, tip, tema, vyhod, *seredina, status='ручная проверка', kto='тест-страж'):
    # учебная карточка для ворот: автор «учитель», кто поставил статус — тот же в последней записи истории (О15 молчит)
    polya = shapka(nomer, imja, tip, tema, f'учебный атом для ворот: {tema}', 'проверить ворота наружу', 'нет', vyhod)
    polya += list(seredina) + [('статус', f'{status} | {DATA} | {kto}'), ('версия', VERSIYA), ('автор', 'учитель'),
                               ('история', istoriya('создан как учебный атом образца S3', kto))]
    return kartochka(polya)


def s3_fakt(status='ручная проверка', kto='тест-страж', ekspertiza='1', istinnost='0001 = 1',
            istochnik='[П] учебник арифметики, учебный пример', **eshchyo):
    # факт 0007 для ворот; по умолчанию проверен (ручная проверка не автором, экспертиза 1) и в Реальности 1
    seredina = [('изменяет', 'нет'), ('истинность', istinnost)]
    if istochnik is not None:
        seredina.append(('источник', istochnik))
    seredina += [('экспертиза', ekspertiza), ('состав', 'нет')] + list(eshchyo.items())
    return s3_kartochka('0007', 'fakt-delit', 'факт', 'арифметика', 'значение 1', *seredina, status=status, kto=kto)


# страница 0015 собрана из кода 0016 (в нём факт 0019), правила 0017 и абзаца 0018: всё проверено, утверждения — 1
S3_STRANICA = s3_kartochka('0015', 'stranica-s3', 'страница HTML', 'учебный урок', 'готовая страница',
                           ('изменяет', 'нет'), ('истинность', '—'), ('экспертиза', '-1'), ('состав', '0016, 0017, 0018'),
                           status='автопроверка', kto='тест')
S3_KOD = s3_kartochka('0016', 'kod-s3', 'код', 'учебный урок', 'собранная часть страницы',
                      ('изменяет', 'нет'), ('экспертиза', '-1'), ('состав', '0019'), status='автопроверка', kto='тест')
S3_PRAVILO = s3_kartochka('0017', 'pravilo-s3', 'правило', 'учебный урок', 'троичное значение',
                          ('изменяет', 'нет'), ('истинность', '0001 = 1'), ('источник', '[А] учебный пример'),
                          ('экспертиза', '1'), ('состав', 'нет'), ('пример', 'пример правила'),
                          ('контрпример', 'контрпример правила'))
S3_ABZAC = s3_kartochka('0018', 'abzac-s3', 'абзац печатного материала', 'учебный урок', 'значение 1',
                        ('изменяет', 'нет'), ('истинность', '0001 = 1'), ('источник', '[П] учебный пример'),
                        ('экспертиза', '1'), ('состав', 'нет'))
S3_FAKT = s3_kartochka('0019', 'fakt-s3', 'факт', 'учебный урок', 'значение 1',
                       ('изменяет', 'нет'), ('истинность', '0001 = 1'), ('источник', '[П] учебный пример'),
                       ('экспертиза', '1'), ('состав', 'нет'))
P_S3_STRANICA = '0001-realnost/0015-stranica-s3.md'
P_S3_KOD = '0001-realnost/0016-kod-s3.md'
P_S3_PRAVILO = '0001-realnost/0017-pravilo-s3.md'
P_S3_ABZAC = '0001-realnost/0018-abzac-s3.md'
P_S3_FAKT = '0001-realnost/0019-fakt-s3.md'
S3_OBRAZCY = {P_S3_STRANICA: S3_STRANICA, P_S3_KOD: S3_KOD, P_S3_PRAVILO: S3_PRAVILO, P_S3_ABZAC: S3_ABZAC,
              P_S3_FAKT: S3_FAKT}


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


def slovar_ryadom(imya):
    # учебный словарь <временная папка>/<имя>/rabochaya-kopiya/slovar — отдельно от репозиториев: они лежат на два уровня
    # выше, в <временная папка>/<имя> (папка по умолчанию для адресов архива), у каждого теста своя
    koren = os.path.join(novaja_papka(imya), 'rabochaya-kopiya', 'slovar')
    os.makedirs(koren, exist_ok=True)
    return koren


def sozdat_repozitorij(koren, repozitorij='ii-komanda'):
    # пустая папка репозитория ii-komanda в папке репозиториев словаря → её путь
    put = os.path.join(os.path.dirname(os.path.dirname(koren)), repozitorij)
    os.makedirs(put, exist_ok=True)
    return put


def slovar_v_repozitorii(imya):
    # учебный словарь как в жизни: <временная папка>/<имя>/ii-komanda/slovar — внутри репозитория, архив — в его slovar/arhiv
    koren = os.path.join(novaja_papka(imya), 'ii-komanda', 'slovar')
    os.makedirs(koren, exist_ok=True)
    return koren


def zapisat_v_arhive(koren, tekst, put=PUT_ARHIVA_0007, repozitorij='ii-komanda'):
    # файл в репозитории по пути из адреса ссылки: <папка репозиториев, два уровня выше словаря>/<репозиторий>/<путь> → путь файла
    put = os.path.join(os.path.dirname(os.path.dirname(koren)), repozitorij, put)
    zapisat(put, tekst)
    return put


def ssylka_v_slovare(koren, tekst):
    # ссылка на архив, записанная в словарь внутри мира 0001 (воротам нужен мир выдачи) → путь файла
    put = os.path.join(koren, '0001-realnost', IMJA_SSYLKI_0007)
    zapisat(put, tekst)
    return put


def sobrat_papku(imya, izmenit=None, dobavit=None, chernoviki=False, koren=None):
    # izmenit: {файл: [действия]}, dobavit: {файл: текст}; chernoviki — все статусы сделать черновиком;
    # koren — где собрать словарь (иначе <временная папка>/<имя>)
    izmenit, dobavit = izmenit or {}, dobavit or {}
    koren = koren or novaja_papka(imya)
    for otnositelnyj, tekst in OBRAZCY.items():
        if otnositelnyj in izmenit:
            tekst = isporchit(tekst, *izmenit[otnositelnyj])
        if chernoviki:
            tekst = tekst.replace('статус: автопроверка |', 'статус: черновик |')
        zapisat(os.path.join(koren, otnositelnyj), tekst)
    for otnositelnyj, tekst in dobavit.items():
        zapisat(os.path.join(koren, otnositelnyj), tekst)
    return koren


def slovar_s_faktom(imya, fakt):
    # учебный словарь образцов, где вместо 0007 — факт для ворот
    return sobrat_papku(imya, dobavit={P_FAKT: fakt})


def sobrat_s3(imya, izmenit=None, dobavit=None, koren=None):
    # учебный словарь образцов + семья S3 (страница 0015 с частями); izmenit — {файл семьи: [действия]}, dobavit — {файл: текст}
    izmenit, dobavit = izmenit or {}, dobavit or {}
    semja = dict(S3_OBRAZCY)
    for put, dejstviya in izmenit.items():
        semja[put] = isporchit(semja[put], *dejstviya)
    semja.update(dobavit)
    return sobrat_papku(imya, dobavit=semja, koren=koren)


def git_zapros(papka, *argumenty):
    # местный git без сети → стандартный вывод; программы git нет — Propusk: строку с настоящим коммитом проверить нельзя
    try:
        protsess = subprocess.run(['git', '-C', papka] + list(argumenty), capture_output=True, text=True,
                                  encoding='utf-8')
    except FileNotFoundError:
        raise Propusk('на этой машине нет программы git — строка с настоящим коммитом не проверена') from None
    uslovie(protsess.returncode == 0, f'git {" ".join(argumenty)}: {protsess.stderr.strip()}')
    return protsess.stdout.strip()


def git_kommit(repo, soobshchenie):
    # репозиторий во временной папке с одним коммитом всего, что в нём лежит → номер коммита
    git_zapros(repo, 'init', '-q', '.')
    git_zapros(repo, 'add', '-A')
    git_zapros(repo, '-c', 'user.name=test', '-c', 'user.email=test@example.invalid', 'commit', '-q', '-m', soobshchenie)
    return git_zapros(repo, 'rev-parse', 'HEAD')


def razreshit_udalenie(papka):
    # снимает «только чтение» с файлов временной папки: git так хранит объекты, иначе Windows не даст убрать папку
    for papka_tek, _, imena in os.walk(papka):
        for imya in imena:
            os.chmod(os.path.join(papka_tek, imya), stat.S_IREAD | stat.S_IWRITE)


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


class Propusk(Exception):
    """строку таблицы на этой машине проверить нельзя (нет программы git) — не провал: печатается отдельно"""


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
    """настоящий словарь slovar/ — `словарь в порядке: 3002 атомов`, код 0, не дольше 10 секунд"""
    nachalo = time.monotonic()
    kod, vyvod, oshibki = zapustit('proverit', NASTOYASHCHIJ)
    sekund = time.monotonic() - nachalo
    otmetit(f'вывод: {vyvod.strip()}')
    otmetit(f'время: {sekund:.2f} с')
    raven(oshibki, '', 'вывод ошибок')
    raven(kod, 0, 'код возврата')
    raven(vyvod, 'словарь в порядке: 3002 атомов\n', 'вывод')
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
    # этап 2а: ссылке нужен атом в архиве (О19) — словарь лежит на два уровня ниже папки репозиториев, атом — в архиве ii-komanda
    papka = slovar_ryadom('ssylka')
    zapisat(os.path.join(papka, IMJA_SSYLKI_0007), SSYLKA_IZ_4)
    zapisat_v_arhive(papka, ATOM_IZ_4)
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
    # этап 2а: словарь — внутри репозитория ii-komanda, так что slovar/arhiv/ из адреса и есть папка arhiv словаря
    papka = sobrat_papku('ssylka-i-atom', dobavit={
        '0001-realnost/0002-mir-knigi/0016-fakt-rodstvo.md': ssylka,
        'arhiv/0016-fakt-rodstvo.md': atom}, koren=slovar_v_repozitorii('ssylka-i-atom'))
    kod, vyvod, _ = zapustit('proverit', papka)
    raven((kod, vyvod), (0, 'словарь в порядке: 17 атомов\n'), 'запуск proverit')
    # вторая ссылка с тем же номером — уже повтор номера; «файлом …» — путь внутри словаря;
    # её атом лежит вне словаря (иначе был бы ещё одним повтором), О19 о ней молчит
    ssylka2 = isporchit(ssylka, ('заменить', 'id', '0016-fakt-rodstvo2'),
                        ('заменить', 'архив', 'ii-komanda | — | drugoe/0016-fakt-rodstvo2.md'))
    papka2 = sobrat_papku('ssylka-dve', dobavit={
        '0001-realnost/0002-mir-knigi/0016-fakt-rodstvo.md': ssylka,
        '0001-realnost/0003-uchebnyj-urok/0016-fakt-rodstvo2.md': ssylka2,
        'arhiv/0016-fakt-rodstvo.md': atom}, koren=slovar_v_repozitorii('ssylka-dve'))
    zapisat_v_arhive(papka2, isporchit(atom, ('заменить', 'id', '0016-fakt-rodstvo2')), put='drugoe/0016-fakt-rodstvo2.md')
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
    papka = slovar_ryadom('ssylka-proverki')  # этап 2а: атом в архиве на месте, О19 молчит
    zapisat_v_arhive(papka, ATOM_IZ_4)
    put = os.path.join(papka, IMJA_SSYLKI_0007)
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


# =================== Таблица S3: каждая строка (ворота наружу и О19) ===================

CHERNOVIK_STRAZHA = f'черновик | {DATA} | тест-страж'  # черновик, поставленный тем же, кто стоит в истории карточек S3
O14_STRANITSY = ('О14 0015-stranica-s3.md: доступ: в составе есть приватное, '
                 'составной атом не может быть публичное')


def zapustit_vorota(papka, *argumenty):
    # командная строка vorota; сегодняшний день компьютера заменён на SEGODNYA → (код, вывод, вывод ошибок)
    return zapustit('vorota', papka, *argumenty, '--data', SEGODNYA)


def test_s3_nastoyashchij_vorota():
    """S3: настоящий словарь, `vorota slovar 9074` — `наружу можно: 9074-zapolnit-tehkartu.md, мир 0001`, код 0"""
    raven(zapustit('vorota', NASTOYASHCHIJ, '9074'),
          (0, 'наружу можно: 9074-zapolnit-tehkartu.md, мир 0001\n', ''), 'запуск vorota')


def test_s3_fakt_proveren():
    """S3: факт `0001 = 1`, источник `[П]`, `экспертиза: 1`, ручная проверка не автором — можно"""
    papka = slovar_s_faktom('s3-fakt-proveren', s3_fakt())
    raven(slovar.proverit(papka), [], 'словарь без ошибок')
    raven(slovar.vorota(papka, 7, segodnya=SEGODNYA), [], 'ворота')
    raven(zapustit_vorota(papka, '7'), (0, 'наружу можно: 0007-fakt-delit.md, мир 0001\n', ''), 'запуск vorota')


def test_s3_fakt_chernovik():
    """S3: он же, `черновик` — одна строка `проверено -1`"""
    papka = slovar_s_faktom('s3-fakt-chernovik', s3_fakt(status='черновик'))
    raven(slovar.vorota(papka, 7, segodnya=SEGODNYA), ['0007-fakt-delit.md: проверено -1'], 'ворота')
    raven(zapustit_vorota(papka, '7'),
          (1, 'наружу нельзя: 0007-fakt-delit.md, мир 0001\n0007-fakt-delit.md: проверено -1\n', ''), 'запуск vorota')


def test_s3_fakt_ekspertiza_nol():
    """S3: он же, `экспертиза: 0` — одна строка `проверено 0`"""
    papka = slovar_s_faktom('s3-fakt-ekspertiza-nol', s3_fakt(ekspertiza='0'))
    raven(slovar.vorota(papka, 7, segodnya=SEGODNYA), ['0007-fakt-delit.md: проверено 0'], 'ворота')


def test_s3_fakt_sam_avtor():
    """S3: он же, ручную проверку поставил сам автор — одна строка `проверено -1`"""
    papka = slovar_s_faktom('s3-fakt-sam-avtor', s3_fakt(kto='учитель'))
    raven(slovar.vorota(papka, 7, segodnya=SEGODNYA), ['0007-fakt-delit.md: проверено -1'], 'ворота')


def test_s3_fakt_goden_do():
    """S3: он же, `годен до` вчера — одна строка `истинность 0 в мире 0001`"""
    papka = slovar_s_faktom('s3-fakt-goden-do', s3_fakt(**{'годен до': '2026-12-25'}))
    raven(slovar.vorota(papka, 7, segodnya=SEGODNYA), ['0007-fakt-delit.md: истинность 0 в мире 0001'], 'ворота')
    raven(slovar.vorota(papka, 7, segodnya='2026-12-25'), [], 'в последний годный день')


def test_s3_fakt_bez_istochnika():
    """S3: он же, без источника — одна строка О16"""
    papka = slovar_s_faktom('s3-fakt-bez-istochnika', s3_fakt(istochnik=None))
    raven(slovar.vorota(papka, 7, segodnya=SEGODNYA),
          ['О16 0007-fakt-delit.md: факту / абзацу нужен источник с пометкой [Н], [П], [В] или [Д]'], 'ворота')


def test_s3_fakt_nol():
    """S3: факт `0001 = 0`, `экспертиза: -1`, автопроверка — одна строка `истинность 0 в мире 0001`"""
    fakt = s3_fakt(status='автопроверка', kto='тест', ekspertiza='-1', istinnost='0001 = 0')
    papka = slovar_s_faktom('s3-fakt-nol', fakt)
    raven(slovar.vorota(papka, 7, segodnya=SEGODNYA), ['0007-fakt-delit.md: истинность 0 в мире 0001'], 'ворота')


def test_s3_fakt_mir_0002():
    """S3: факт `0002 = 1`, проверен: мир выдачи не назван — одна строка `в мире 0001 записи нет`; мир выдачи `2` — можно"""
    fakt = s3_fakt(istinnost='0002 = 1', istochnik='[П] учебный пример календаря')
    papka = slovar_s_faktom('s3-fakt-mir-0002', fakt)
    raven(slovar.vorota(papka, 7, segodnya=SEGODNYA), ['0007-fakt-delit.md: в мире 0001 записи нет'], 'мир 0001')
    raven(slovar.vorota(papka, 7, mir=2, segodnya=SEGODNYA), [], 'мир 0002')
    raven(zapustit_vorota(papka, '7', '2'), (0, 'наружу можно: 0007-fakt-delit.md, мир 0002\n', ''), 'запуск vorota')


def test_s3_fakt_dva_mira():
    """S3: факт `0001 = 1, 0002 = -1`, проверен: мир `1` — можно; мир `2` — `истинность -1 в мире 0002`"""
    papka = slovar_s_faktom('s3-fakt-dva-mira', s3_fakt(istinnost='0001 = 1, 0002 = -1'))
    raven(slovar.vorota(papka, 7, mir=1, segodnya=SEGODNYA), [], 'мир 1')
    raven(slovar.vorota(papka, 7, mir=2, segodnya=SEGODNYA), ['0007-fakt-delit.md: истинность -1 в мире 0002'], 'мир 2')


def test_s3_stranica_proverena():
    """S3: проверенная страница, все части проверены, утверждения с 1 — можно"""
    papka = sobrat_s3('s3-stranica-proverena')
    raven(slovar.proverit(papka), [], 'словарь без ошибок')
    raven(slovar.vorota(papka, 15, segodnya=SEGODNYA), [], 'ворота')
    raven(slovar.vorota(papka, 15, mir=3, segodnya=SEGODNYA), [], 'мир выдачи 0003: значение наследуется от Реальности')
    raven(zapustit_vorota(papka, '15'), (0, 'наружу можно: 0015-stranica-s3.md, мир 0001\n', ''), 'запуск vorota')


def test_s3_chast_chasti_chernovik():
    """S3: она же, часть части — черновик — одна строка, об этой части"""
    papka = sobrat_s3('s3-chast-chasti-chernovik', {P_S3_FAKT: [('заменить', 'статус', CHERNOVIK_STRAZHA)]})
    raven(slovar.vorota(papka, 15, segodnya=SEGODNYA), ['0019-fakt-s3.md: проверено -1'], 'ворота')


def test_s3_chernovik_v_dvuh_chastyah():
    """S3: она же, один черновик входит в две части — одна строка"""
    papka = sobrat_s3('s3-chernovik-v-dvuh-chastyah', {P_S3_FAKT: [('заменить', 'статус', CHERNOVIK_STRAZHA)],
                                                      P_S3_STRANICA: [('заменить', 'состав', '0016, 0017, 0018, 0019')]})
    raven(slovar.vorota(papka, 15, segodnya=SEGODNYA), ['0019-fakt-s3.md: проверено -1'], 'ворота')


def test_s3_chast_ssylka():
    """S3: она же, часть — исправная ссылка на архив — одна строка `лежит в архиве`"""
    koren = slovar_v_repozitorii('s3-chast-ssylka')
    zapisat_v_arhive(koren, S3_PRAVILO, put='slovar/arhiv/0017-pravilo-s3.md')
    ssylka = ssylka_s3('0017', 'pravilo-s3', 'правило', 'троичное значение', 'ii-komanda | — | slovar/arhiv/0017-pravilo-s3.md')
    papka = sobrat_s3('s3-chast-ssylka', dobavit={P_S3_PRAVILO: ssylka}, koren=koren)
    raven(slovar.proverit(papka), [], 'ссылка исправная: ошибок нет')
    raven(slovar.vorota(papka, 15, segodnya=SEGODNYA), ['0017-pravilo-s3.md: лежит в архиве'], 'ворота')


def test_s3_dostup_privatnoe():
    """S3: проверенный факт с `доступ: приватное` — одна строка `доступ приватное`; он же, `обезличенное` — можно"""
    papka = slovar_s_faktom('s3-dostup-privatnoe', s3_fakt(**{'доступ': 'приватное'}))
    raven(slovar.vorota(papka, 7, segodnya=SEGODNYA), ['0007-fakt-delit.md: доступ приватное'], 'приватное')
    raven(zapustit_vorota(papka, '7'),
          (1, 'наружу нельзя: 0007-fakt-delit.md, мир 0001\n0007-fakt-delit.md: доступ приватное\n', ''), 'запуск vorota')
    papka = slovar_s_faktom('s3-dostup-obezlichennye', s3_fakt(**{'доступ': 'обезличенное'}))
    raven(slovar.vorota(papka, 7, segodnya=SEGODNYA), [], 'обезличенное')


def test_s3_dostup_stranica_i_chast():
    """S3: проверенная страница с `доступ: приватное`, одна часть приватная — две строки `доступ приватное`: страница и часть;
    она же, у страницы поля `доступ` нет — две строки: О14 у страницы, `доступ приватное` у части"""
    chast = [('добавить', 'доступ', 'приватное')]
    papka = sobrat_s3('s3-dostup-stranica-i-chast', {P_S3_STRANICA: chast, P_S3_PRAVILO: chast})
    raven(slovar.vorota(papka, 15, segodnya=SEGODNYA),
          ['0015-stranica-s3.md: доступ приватное', '0017-pravilo-s3.md: доступ приватное'], 'страница и часть приватные')
    papka = sobrat_s3('s3-dostup-tolko-chast', {P_S3_PRAVILO: chast})
    raven(slovar.vorota(papka, 15, segodnya=SEGODNYA),
          [O14_STRANITSY, '0017-pravilo-s3.md: доступ приватное'], 'приватная только часть')


def test_s3_dostup_po_papke():
    """S3, свой образец: часть лежит в папке `vhod/` — приватная по папке, поля `доступ` нет:
    О14 у страницы и `доступ приватное` у части"""
    fakt = s3_kartochka('0020', 'fakt-vhoda', 'факт', 'учебный урок', 'значение 1',
                        ('изменяет', 'нет'), ('истинность', '0001 = 1'), ('источник', '[П] учебный пример'),
                        ('экспертиза', '1'), ('состав', 'нет'))
    papka = sobrat_s3('s3-dostup-po-papke', {P_S3_STRANICA: [('заменить', 'состав', '0016, 0017, 0018, 0020')]},
                      {'vhod/0020-fakt-vhoda.md': fakt})
    raven(slovar.vorota(papka, 15, segodnya=SEGODNYA), [O14_STRANITSY, '0020-fakt-vhoda.md: доступ приватное'], 'ворота')


def test_s3_sostav_atoma_net():
    """S3: `состав` с номером, которого нет — одна строка О09"""
    papka = sobrat_s3('s3-sostav-atoma-net', {P_S3_STRANICA: [('заменить', 'состав', '0016, 0017, 0018, 7777')]})
    raven(slovar.vorota(papka, 15, segodnya=SEGODNYA), ['О09 0015-stranica-s3.md: состав: атома 7777 нет'], 'ворота')


def test_s3_krug_v_sostave():
    """S3: круг в составе — одна строка О10, программа не виснет"""
    papka = sobrat_s3('s3-krug-v-sostave', {P_S3_FAKT: [('заменить', 'состав', '0016')]})
    raven(slovar.vorota(papka, 15, segodnya=SEGODNYA), ['О10 0016-kod-s3.md: круг в составе: 0016 → 0019 → 0016'], 'ворота')


def test_s3_net_atoma_net_mira():
    """S3: нет атома / нет мира — `атома 7777 нет` / `мира 0099 нет`, код 2"""
    papka = sobrat_s3('s3-net-atoma-net-mira')
    raven(slovar.vorota(papka, 7777, segodnya=SEGODNYA), ['атома 7777 нет'], 'ворота: атома нет')
    raven(slovar.vorota(papka, 15, mir=99, segodnya=SEGODNYA), ['мира 0099 нет'], 'ворота: мира нет')
    raven(zapustit_vorota(papka, '7777'), (2, 'атома 7777 нет\n', ''), 'запуск vorota: атома нет')
    raven(zapustit_vorota(papka, '15', '99'), (2, 'мира 0099 нет\n', ''), 'запуск vorota: мира нет')


def test_s3_o19_atoma_po_adresu_net():
    """S3: она же, в архиве файла нет / другой `id` / снова ссылка / путь `../…` — `О19 … атома по адресу нет`"""
    put_mimo = '../drugoe/' + IMJA_SSYLKI_0007
    sluchai = (('файла нет', None, PUT_ARHIVA_0007),
               ('другой id', isporchit(ATOM_IZ_4, ('заменить', 'id', '0008-drugoj-atom')), PUT_ARHIVA_0007),
               ('снова ссылка', SSYLKA_IZ_4, PUT_ARHIVA_0007),
               ('путь ../', ATOM_IZ_4, put_mimo))  # файл по этому пути на диске есть — путь выводит из папки репозитория
    for i, (nazvanie, tekst, put) in enumerate(sluchai):
        koren = slovar_ryadom('s3-o19-net-%d' % i)
        sozdat_repozitorij(koren)  # папка репозитория есть — адрес открывается, а вот атома по нему нет
        ssylka_v_slovare(koren, isporchit(SSYLKA_IZ_4, ('заменить', 'архив', 'ii-komanda | — | ' + put)))
        if tekst is not None:
            zapisat_v_arhive(koren, tekst, put=put)
        raven(slovar.proverit(koren), [STROKA_O19_NET], nazvanie)


def test_s3_o19_adres_ne_otkryvaetsya():
    """S3: она же, нет папки репозитория / коммит `netseta` / коммита нет — `О19 … адрес не открывается`;
    имя репозитория `../…` выводит из папки репозиториев — то же самое"""
    sluchai = (('netu-takogo-repozitoriya', '—'), ('ii-komanda', 'netseta'), ('ii-komanda', '0123abcd'),
               ('../drugoj', '—'))  # файл лежит в соседнем репозитории drugoj — но имя выводит из папки репозиториев
    for i, (repozitorij, kommit) in enumerate(sluchai):
        koren = slovar_ryadom('s3-o19-ne-otkryvaetsya-%d' % i)
        sozdat_repozitorij(koren)
        ssylka_v_slovare(koren, isporchit(SSYLKA_IZ_4, ('заменить', 'архив', f'{repozitorij} | {kommit} | {PUT_ARHIVA_0007}')))
        zapisat_v_arhive(koren, ATOM_IZ_4)  # файл в ii-komanda на диске есть — по коммиту-номеру его с диска не берут
        zapisat_v_arhive(koren, ATOM_IZ_4, repozitorij='drugoj')
        raven(slovar.proverit(koren), [STROKA_O19_NE_OTKRYVAETSYA], f'репозиторий {repozitorij}, коммит {kommit}')


def ssylka_s_kommitom(koren, kommit):
    # словарь только со ссылкой § 4, где вместо «—» стоит номер коммита
    ssylka_v_slovare(koren, isporchit(SSYLKA_IZ_4, ('заменить', 'архив', f'ii-komanda | {kommit} | {PUT_ARHIVA_0007}')))


def test_s3_o19_kommit_nastoyashchij():
    """S3: она же, коммит настоящий, файл в нём есть, на диске уже нет — ошибок нет"""
    koren = slovar_ryadom('s3-ssylka-git')
    put_arhiva = zapisat_v_arhive(koren, ATOM_IZ_4)
    kommit = git_kommit(os.path.join(os.path.dirname(os.path.dirname(koren)), 'ii-komanda'), 'arhiv')
    os.remove(put_arhiva)
    uslovie(not os.path.exists(put_arhiva), 'файл убран с диска')
    ssylka_s_kommitom(koren, kommit)
    raven(slovar.proverit(koren), [], 'полный номер коммита, 40 знаков')
    ssylka_s_kommitom(koren, kommit[:7])
    raven(slovar.proverit(koren), [], 'первые семь знаков коммита')
    ssylka_s_kommitom(koren, '0123abcd')
    raven(slovar.proverit(koren), [STROKA_O19_NE_OTKRYVAETSYA], 'коммита нет')


def test_s3_o19_v_kommite_fajla_net():
    """S3, свой образец: коммит настоящий, но файла в нём нет (закоммичен без архива) — `О19 … атома по адресу нет`"""
    koren = slovar_ryadom('s3-ssylka-git-net-fajla')
    repo = sozdat_repozitorij(koren)
    os.remove(zapisat_v_arhive(koren, ATOM_IZ_4))
    zapisat(os.path.join(repo, 'README.md'), '# репозиторий без архива\n')  # есть что коммитить
    kommit = git_kommit(repo, 'bez arhiva')
    ssylka_s_kommitom(koren, kommit)
    raven(slovar.proverit(koren), [STROKA_O19_NET], 'коммит есть, файла в нём нет')


def test_s3_o19_chuzhoj_git_vyshe():
    """S3, свой образец: у папки репозитория нет своего `.git`, а выше лежит чужой git с таким коммитом —
    `О19 … адрес не открывается`: git не должен найти чужой репозиторий выше"""
    koren = slovar_ryadom('s3-chuzhoj-git-vyshe')
    repozitorii = os.path.dirname(os.path.dirname(koren))
    repo = os.path.join(repozitorii, 'ii-komanda')
    put_arhiva = zapisat_v_arhive(koren, ATOM_IZ_4)
    kommit = git_kommit(repo, 'svoj')
    ssylka_s_kommitom(koren, kommit)
    raven(slovar.proverit(koren), [], 'свой git у репозитория есть')
    shutil.rmtree(os.path.join(repo, '.git'))
    kommit_chuzhoj = git_kommit(repozitorii, 'chuzhoj')  # тот же файл лежит и в git папки выше
    uslovie(os.path.exists(put_arhiva), 'файл архива на месте')
    ssylka_s_kommitom(koren, kommit_chuzhoj)
    raven(slovar.proverit(koren), [STROKA_O19_NE_OTKRYVAETSYA], 'коммит из чужого git выше')
    ssylka_s_kommitom(koren, kommit)
    raven(slovar.proverit(koren), [STROKA_O19_NE_OTKRYVAETSYA], 'свой .git убран — прежний коммит тоже не открывается')


def test_s3_karta_bez_arhiva():
    """S3: карточка без поля `архив` — О19 молчит"""
    papka = sobrat_s3('s3-karta-bez-arhiva')
    raven(slovar.proverit(papka), [], 'список ошибок')


def test_s3_o19_blok_v_arhive():
    """S3, свой образец: в файле по адресу два блока / нет блока / файл не в UTF-8 — `О19 … атома по адресу нет`"""
    for i, tekst in enumerate((ATOM_IZ_4 + '\n' + ATOM_IZ_4, '# блока атом здесь нет\n')):
        koren = slovar_ryadom('s3-o19-blok-%d' % i)
        ssylka_v_slovare(koren, SSYLKA_IZ_4)
        zapisat_v_arhive(koren, tekst)
        raven(slovar.proverit(koren), [STROKA_O19_NET], f'образец {i}')
    koren = slovar_ryadom('s3-o19-blok-ne-utf8')
    ssylka_v_slovare(koren, SSYLKA_IZ_4)
    put = zapisat_v_arhive(koren, ATOM_IZ_4)
    with open(put, 'rb') as fajl:
        bajty = fajl.read()
    with open(put, 'wb') as fajl:
        fajl.write(bajty.decode('utf-8').encode('cp1251'))
    raven(slovar.proverit(koren), [STROKA_O19_NET], 'не UTF-8')


def test_s3_o19_odna_polomka_odna_stroka():
    """S3, свой образец: адрес не по образцу — одна строка О05, О19 молчит; у ссылки нет `id` — одна строка О04"""
    koren = slovar_ryadom('s3-o19-dve-chasti')
    ssylka_v_slovare(koren, isporchit(SSYLKA_IZ_4, ('заменить', 'архив', 'ii-komanda | ' + PUT_ARHIVA_0007)))
    raven(slovar.proverit(koren), ['О05 ' + IMJA_SSYLKI_0007 + ': поле архив: недопустимое значение ii-komanda | ' + PUT_ARHIVA_0007],
          'адрес из двух частей')
    koren = slovar_ryadom('s3-o19-bez-id')
    ssylka_v_slovare(koren, isporchit(SSYLKA_IZ_4, ('убрать', 'id')))
    zapisat_v_arhive(koren, ATOM_IZ_4)
    raven(slovar.proverit(koren), ['О04 ' + IMJA_SSYLKI_0007 + ': нет поля id'], 'ссылка без id')


def test_s3_klyuch_repozitorii():
    """S3, свой образец: ключ `--repozitorii <папка>` у proverit и vorota — адрес архива ищется в другой папке репозиториев"""
    koren = slovar_ryadom('s3-klyuch-repozitorii')  # в папке репозиториев по умолчанию репозитория ii-komanda нет
    ssylka_v_slovare(koren, SSYLKA_IZ_4)
    drugie = novaja_papka('s3-klyuch-repozitorii-drugie')
    zapisat(os.path.join(drugie, 'ii-komanda', PUT_ARHIVA_0007), ATOM_IZ_4)
    raven(slovar.proverit(koren), [STROKA_O19_NE_OTKRYVAETSYA], 'без ключа папки репозитория нет')
    raven(slovar.proverit(koren, repozitorii=drugie), [], 'с папкой репозиториев')
    raven(zapustit('proverit', koren, '--repozitorii', drugie), (0, 'словарь в порядке: 1 атомов\n', ''),
          'запуск proverit с ключом')
    # задание 066, пункт 1: мир есть, если есть его карточка, — воротам нужна Реальность; ожидания ворот прежние
    zapisat(os.path.join(koren, '0001-realnost', '0001-realnost.md'), MIR_0001)
    zapisat(os.path.join(koren, '0001-realnost', '0004-ogovorka-realnosti.md'),
            ogovorka('0004', '0001', 'realnosti', 'у Реальности расхождений нет'))
    nelzya = 'наружу нельзя: ' + IMJA_SSYLKI_0007 + ', мир 0001\n'
    lezhit = IMJA_SSYLKI_0007 + ': лежит в архиве\n'
    raven(zapustit_vorota(koren, '7'), (1, nelzya + STROKA_O19_NE_OTKRYVAETSYA + '\n' + lezhit, ''), 'запуск vorota без ключа')
    raven(zapustit_vorota(koren, '7', '--repozitorii', drugie), (1, nelzya + lezhit, ''), 'запуск vorota с ключом')


def test_s3_vorota_argumenty():
    """S3, свой образец: `vorota` с неверными аргументами — справка, код 2; папки нет — `нет папки <путь>`, код 2"""
    papka = sobrat_s3('s3-vorota-argumenty')
    for nomer, mir in (('sem', None), ('15', 'mir'), ('15', '-1')):
        argumenty = (papka, nomer) if mir is None else (papka, nomer, mir)
        kod, vyvod, oshibki = zapustit('vorota', *argumenty)
        raven((kod, oshibki), (2, ''), f'аргументы {nomer}, {mir}: код возврата и вывод ошибок')
        uslovie(vyvod.startswith('словарь «Форто-Прол'), f'печатается справка: {vyvod!r}')
    put = os.path.join(VREMENNOE, 'takoj-papki-net')
    raven(zapustit('vorota', put, '15'), (2, f'нет папки {put}\n', ''), 'папки нет')


razdel('Таблица S3 — каждая строка (первые две — те же тесты, что в S1 и S2: настоящий словарь и ссылка из § 4)',
       test_nastoyashchij_slovar, test_s3_nastoyashchij_vorota,
       test_s3_fakt_proveren, test_s3_fakt_chernovik, test_s3_fakt_ekspertiza_nol, test_s3_fakt_sam_avtor,
       test_s3_fakt_goden_do, test_s3_fakt_bez_istochnika, test_s3_fakt_nol, test_s3_fakt_mir_0002, test_s3_fakt_dva_mira,
       test_s3_stranica_proverena, test_s3_chast_chasti_chernovik, test_s3_chernovik_v_dvuh_chastyah, test_s3_chast_ssylka,
       test_s3_dostup_privatnoe, test_s3_dostup_stranica_i_chast, test_s3_sostav_atoma_net, test_s3_krug_v_sostave,
       test_s3_net_atoma_net_mira, test_ssylka_na_arhiv,
       test_s3_o19_atoma_po_adresu_net, test_s3_o19_adres_ne_otkryvaetsya, test_s3_o19_kommit_nastoyashchij,
       test_s3_karta_bez_arhiva,
       test_s3_dostup_po_papke, test_s3_o19_v_kommite_fajla_net, test_s3_o19_chuzhoj_git_vyshe,
       test_s3_o19_blok_v_arhive, test_s3_o19_odna_polomka_odna_stroka, test_s3_klyuch_repozitorii, test_s3_vorota_argumenty)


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
    raven(len(stroki_tablicy), 3002, 'число строк реестра')
    raven(os.path.isfile(os.path.join(papka, 'REESTR.md')), True, 'файл REESTR.md')
    for nomer_kolonki, nazvanie in ((7, 'проверено'), (11, 'утверждено')):
        znacheniya = [s.split(' | ')[nomer_kolonki].strip('| ') for s in stroki_tablicy]
        schet = {z: znacheniya.count(z) for z in sorted(set(znacheniya))}
        otmetit(f'«{nazvanie}» по словарю: {schet}')


razdel('Настоящий словарь — реестр на копии', test_reestr_nastoyashchij)


# =================== Таблица S4: каждая строка ===================
# Задание 066: случаи, которых не было в постановке. Первые две строки таблицы — те же тесты, что в S1 и S3 (настоящий словарь).
# Строки пунктов 1–6 — новое поведение; пункты 7–10 «Оставить как есть» — прежние находки, ставшие правилами.

MESTA_ARHIVA = ('arhiv', 'drugoe', 'git')  # где лежит атом ссылки: в slovar/arhiv/ того же словаря / в другой папке / в коммите
GDE_ATOM = {'arhiv': 'атом в slovar/arhiv/', 'drugoe': 'атом в другой папке', 'git': 'атом в коммите git'}
CHAST_0017 = ('0017', 'pravilo-s3', 'правило', S3_PRAVILO)  # часть страницы 0015 — правило, лежащее в архиве
CHAST_0016 = ('0016', 'kod-s3', 'код', S3_KOD)  # то же для кода 0016 (в его составе факт 0019)
STROKA_SSYLKI_0017 = '| 0017 | pravilo-s3 | правило | 0001 | - | - | - | - | публичное | - | нет | - |'


def fakt_dlya_mira(nomer, imja):
    # проверенный факт для образцов мира 0007
    return s3_kartochka(nomer, imja, 'факт', 'учебный урок', 'значение 1',
                        ('изменяет', 'нет'), ('истинность', '0001 = 1'), ('источник', '[П] учебный пример'),
                        ('экспертиза', '1'), ('состав', 'нет'))


def mir_0007_bez_kartochki(imya, lezhit=None):
    # учебный словарь: Реальность с оговоркой, семья S3 и папка мира 0007, в которой лежит lezhit ({имя файла: текст});
    # без образцов § 11: в них номер 0007 занят фактом, а здесь он должен быть свободен
    koren = novaja_papka(imya)
    fajly = {'0001-realnost/0001-realnost.md': MIR_0001,
             '0001-realnost/0004-ogovorka-realnosti.md': ogovorka('0004', '0001', 'realnosti', 'у Реальности расхождений нет')}
    fajly.update(S3_OBRAZCY)
    for otnositelnyj, tekst in fajly.items():
        zapisat(os.path.join(koren, otnositelnyj), tekst)
    papka_mira = os.path.join(koren, '0001-realnost', '0007-pustoj-mir')
    os.makedirs(papka_mira, exist_ok=True)
    for imja_fajla, tekst in (lezhit or {}).items():
        zapisat(os.path.join(papka_mira, imja_fajla), tekst)
    return koren


def proverit_mir_0007_net(papka):
    # мир 0007 без карточки «описание мира»: словарь без ошибок, ворота и reestr отвечают «мира 0007 нет», код 2
    raven(slovar.proverit(papka), [], 'список ошибок: папка без карточки мира — не ошибка')
    raven(slovar.vorota(papka, 15, mir=7, segodnya=SEGODNYA), ['мира 0007 нет'], 'ворота: мир выдачи 0007')
    raven(zapustit_vorota(papka, '15', '7'), (2, 'мира 0007 нет\n', ''), 'запуск vorota')
    raven(zapustit('reestr', papka, '7'), (2, 'мира 0007 нет\n', ''), 'запуск reestr')


def test_s4_mir_net_papka_pusta():
    """S4: папка `0007-pustoj-mir` пуста: `vorota … 7` и `reestr … 7` — `мира 0007 нет`, код 2, оба"""
    proverit_mir_0007_net(mir_0007_bez_kartochki('s4-mir-pusta'))  # номера 0007 в словаре нет вовсе
    papka = sobrat_s3('s4-mir-pusta-v-obrazcah')  # прежний вход находки S3-1: образцы § 11 + пустая папка (0007 там — факт)
    os.makedirs(os.path.join(papka, '0001-realnost', '0007-pustoj-mir'), exist_ok=True)
    proverit_mir_0007_net(papka)


def test_s4_mir_net_v_papke_fakt():
    """S4: в ней лежит факт, карточки мира нет — то же"""
    proverit_mir_0007_net(mir_0007_bez_kartochki('s4-mir-s-faktom', {'0020-fakt-lishnij.md': fakt_dlya_mira('0020', 'fakt-lishnij')}))


def test_s4_mir_net_kartochka_tipa_fakt():
    """S4: карточка с номером мира есть, но её тип `факт` — то же;
    она же с типом `описание мира` — мир есть: `reestr … 7` печатает сводку, код 0"""
    proverit_mir_0007_net(mir_0007_bez_kartochki('s4-mir-kartochka-fakt', {'0007-fakt-v-meste-mira.md': fakt_dlya_mira('0007', 'fakt-v-meste-mira')}))
    mir = s3_kartochka('0007', 'mir-v-papke', 'описание мира', 'учебный мир', 'правила мира',
                       ('изменяет', 'нет'), ('истинность', '0001 = 1'), ('источник', '[А] учебный пример'),
                       ('экспертиза', '1'), ('состав', 'нет'), ('пример', 'пример мира'), ('контрпример', 'контрпример мира'))
    papka = mir_0007_bez_kartochki('s4-mir-kartochka-opisanie', {'0007-mir-v-papke.md': mir})
    raven(slovar.proverit(papka), [], 'список ошибок: карточка мира на месте')
    raven(zapustit('reestr', papka, '7'), (0, 'Сводка расхождений мира 0007 с опорой 0001\n\nРасхождений нет.\n', ''),
          'запуск reestr: тип «описание мира» — мир есть')


def test_s4_reestr_mira_kak_ranshe():
    """S4: `reestr … 2` на исправном словаре — как раньше, код 0"""
    papka = sobrat_papku('s4-reestr-mira')
    svodka = ['Сводка расхождений мира 0002 с опорой 0001', '', '| Номер | Имя | В мире | В опоре |', '|---|---|---|---|',
              '| 0011 | fakt-god-1190 | 1 | -1 |', '| 0012 | pravilo-igrovoe | 1 | нет записи |']
    raven(zapustit('reestr', papka, '2'), (0, '\n'.join(svodka) + '\n', ''), 'запуск reestr <папка> 2')
    for mir in ('1', '3'):
        kod, _, oshibki = zapustit('reestr', papka, mir)
        raven((kod, oshibki), (0, ''), f'запуск reestr <папка> {mir}: код возврата и вывод ошибок')


SVODKA_0002 = 'Сводка расхождений мира 0002 с опорой 0001\n\n| Номер | Имя | В мире | В опоре |\n|---|---|---|---|\n' \
              '| 0011 | fakt-god-1190 | 1 | -1 |\n| 0012 | pravilo-igrovoe | 1 | нет записи |\n'


def mir_0002_v_arhive(imya, atom_v_slovare):
    # учебный словарь образцов + семья S3, где на месте мира 0002 стоит ссылка на архив; atom_v_slovare — сам мир лежит
    # в slovar/arhiv/ того же словаря (иначе папки репозитория нет — адрес не открывается)
    ssylka = ssylka_s3('0002', 'mir-knigi', 'описание мира', 'календарная система', 'ii-komanda | — | slovar/arhiv/0002-mir-knigi.md')
    koren = slovar_v_repozitorii(imya) if atom_v_slovare else slovar_ryadom(imya)
    dobavit = {'0001-realnost/0002-mir-knigi/0002-mir-knigi.md': ssylka}
    if atom_v_slovare:
        dobavit['arhiv/0002-mir-knigi.md'] = MIR_0002
    return sobrat_s3(imya, dobavit=dobavit, koren=koren)


def test_s4_mir_v_arhive():
    """S4, свой образец: мир 0002 в архиве — на его месте ссылка, сам мир в slovar/arhiv/ того же словаря (пункт 4) —
    мир есть по карточке на его месте: `vorota … 2` и `reestr … 2` отвечают как прежде; то же, когда атом по адресу не достать"""
    for atom_v_slovare in (True, False):
        papka = mir_0002_v_arhive('s4-mir-v-arhive-%s' % atom_v_slovare, atom_v_slovare)
        oshibki = [] if atom_v_slovare else ['О19 0002-mir-knigi.md: архив: адрес не открывается']
        raven(slovar.proverit(papka), oshibki, 'список ошибок')
        raven(slovar.vorota(papka, 19, mir=2, segodnya=SEGODNYA), [], 'ворота: мир выдачи 0002 в архиве')
        raven(zapustit_vorota(papka, '19', '2'), (0, 'наружу можно: 0019-fakt-s3.md, мир 0002\n', ''), 'запуск vorota')
        raven(zapustit('reestr', papka, '2'), (0, SVODKA_0002, ''), 'запуск reestr 2')


def test_s4_o19_atom_drugogo_tipa():
    """S4: ссылка на `факт`, по адресу `правило` с тем же `id` — одна строка О19 `атома по адресу нет`"""
    koren = slovar_ryadom('s4-o19-drugoj-tip')
    ssylka_v_slovare(koren, SSYLKA_IZ_4)
    zapisat_v_arhive(koren, isporchit(ATOM_IZ_4, ('заменить', 'тип', 'правило')))
    proverit_odnu(koren, STROKA_O19_NET)


def test_s4_o19_fajl_ne_po_id():
    """S4: файл по адресу `0016-….md`, `id` в нём и в ссылке `0007-…` — одна строка О19 `атома по адресу нет`"""
    koren = slovar_ryadom('s4-o19-fajl-ne-po-id')
    ssylka_v_slovare(koren, isporchit(SSYLKA_IZ_4, ('заменить', 'архив', 'ii-komanda | — | slovar/arhiv/0016-fakt-rodstvo.md')))
    zapisat_v_arhive(koren, ATOM_IZ_4, put='slovar/arhiv/0016-fakt-rodstvo.md')
    proverit_odnu(koren, STROKA_O19_NET)


def test_s4_o19_to_zhe_po_kommitu():
    """S4: то же, что две строки выше, но по коммиту git — то же"""
    sluchai = (('другой тип', isporchit(ATOM_IZ_4, ('заменить', 'тип', 'правило')), PUT_ARHIVA_0007),
               ('файл назван не по id', ATOM_IZ_4, 'slovar/arhiv/0016-fakt-rodstvo.md'))
    for i, (nazvanie, tekst, put) in enumerate(sluchai):
        koren = slovar_ryadom('s4-o19-po-kommitu-%d' % i)
        repo = sozdat_repozitorij(koren)
        zapisat_v_arhive(koren, tekst, put=put)
        kommit = git_kommit(repo, nazvanie)
        ssylka_v_slovare(koren, isporchit(SSYLKA_IZ_4, ('заменить', 'архив', f'ii-komanda | {kommit} | {put}')))
        proverit_odnu(koren, STROKA_O19_NET)


def test_s4_ssylka_bez_tipa():
    """S4: у ссылки нет поля `тип`, атом на месте — одна строка О04; тип не из списка, атом по адресу другого типа — одна строка О05"""
    koren = slovar_ryadom('s4-ssylka-bez-tipa')
    ssylka_v_slovare(koren, isporchit(SSYLKA_IZ_4, ('убрать', 'тип')))
    zapisat_v_arhive(koren, ATOM_IZ_4)
    proverit_odnu(koren, 'О04 ' + IMJA_SSYLKI_0007 + ': нет поля тип')
    ssylka_v_slovare(koren, isporchit(SSYLKA_IZ_4, ('заменить', 'тип', 'выдумка')))
    zapisat_v_arhive(koren, isporchit(ATOM_IZ_4, ('заменить', 'тип', 'правило')))
    proverit_odnu(koren, 'О05 ' + IMJA_SSYLKI_0007 + ': поле тип: недопустимое значение выдумка')


def test_s4_repozitorii_papki_net():
    """S4: `--repozitorii` с папкой, которой нет: `proverit`, `vorota` — `нет папки <путь>`, код 2, оба"""
    papka = sobrat_papku('s4-repozitorii-papki-net')
    put = os.path.join(VREMENNOE, 'takoj-papki-net')
    raven(zapustit('proverit', papka, '--repozitorii', put), (2, f'нет папки {put}\n', ''), 'запуск proverit')
    raven(zapustit_vorota(papka, '7', '--repozitorii', put), (2, f'нет папки {put}\n', ''), 'запуск vorota')


def s4_stranica_so_ssylkoj(imya, mesto, chast=CHAST_0017, izmenit=None, ssylka_izmenit=None):
    # учебный словарь S3, где часть chast = (номер, имя, тип, текст атома) страницы 0015 — ссылка на атом в архиве;
    # mesto: «arhiv» — атом в slovar/arhiv/ того же словаря, «drugoe» — в другой папке репозитория, «git» — в коммите (на диске его нет);
    # ssylka_izmenit — действия isporchit для самой ссылки (по умолчанию она верная: тот же номер, имя и тип, состав «нет»)
    nomer, imja_atoma, tip, atom = chast
    koren = slovar_v_repozitorii(imya) if mesto == 'arhiv' else slovar_ryadom(imya)
    put = f'drugoe/{nomer}-{imja_atoma}.md' if mesto == 'drugoe' else f'slovar/arhiv/{nomer}-{imja_atoma}.md'
    kommit = '—'
    if mesto == 'git':
        repo = sozdat_repozitorij(koren)
        zapisat_v_arhive(koren, atom, put=put)
        kommit = git_kommit(repo, 'arhiv')
        os.remove(os.path.join(repo, put))
    else:
        zapisat_v_arhive(koren, atom, put=put)
    ssylka = ssylka_s3(nomer, imja_atoma, tip, 'учебный атом в архиве', f'ii-komanda | {kommit} | {put}')
    if ssylka_izmenit:
        ssylka = isporchit(ssylka, *ssylka_izmenit)
    return sobrat_s3(imya, izmenit, {f'0001-realnost/{nomer}-{imja_atoma}.md': ssylka}, koren)


def kolonka_reestra(tekst, nomer, nomer_kolonki=7):
    # ячейки одной колонки (счёт от 0; 7 — «проверено») строк реестра атомов с этим номером
    return [s.split(' | ')[nomer_kolonki].strip('| ') for s in tekst.splitlines() if s.startswith('| %04d ' % nomer)]


def schitat_stranicu(papka):
    # «проверено» страницы 0015 словами модуля, как его спрашивает реестр
    dannye = slovar.chitat_slivar(papka)
    karta = [k for k in dannye['kartochki'] if k['nomer'] == 15][0]
    return slovar.schitat_provereno(karta['kartochka'], SEGODNYA, dannye)


def test_s4_provereno_ssylka_atom_proveren():
    """S4: проверенная страница, часть — ссылка, атом проверен: в `slovar/arhiv/` / в другой папке / в коммите —
    «проверено» страницы `1`, все три; у самой строки ссылки в реестре — прочерк"""
    for mesto in MESTA_ARHIVA:
        papka = s4_stranica_so_ssylkoj('s4-provereno-' + mesto, mesto)
        raven(schitat_stranicu(papka), 1, 'проверено страницы, ' + GDE_ATOM[mesto])
        tekst = slovar.reestr(papka, segodnya=SEGODNYA)
        raven(kolonka_reestra(tekst, 15), ['1'], 'колонка «проверено» страницы, ' + GDE_ATOM[mesto])
        uslovie(STROKA_SSYLKI_0017 in tekst.splitlines(), 'строка ссылки в реестре — прочерк, ' + GDE_ATOM[mesto])


def test_s4_provereno_atom_v_arhive_chernovik():
    """S4: она же, атом в архиве — черновик — `-1`, все три"""
    chast = ('0017', 'pravilo-s3', 'правило', isporchit(S3_PRAVILO, ('заменить', 'статус', CHERNOVIK_STRAZHA)))
    for mesto in MESTA_ARHIVA:
        papka = s4_stranica_so_ssylkoj('s4-atom-chernovik-' + mesto, mesto, chast)
        raven(schitat_stranicu(papka), -1, GDE_ATOM[mesto])
        raven(kolonka_reestra(slovar.reestr(papka, segodnya=SEGODNYA), 15), ['-1'], 'колонка «проверено», ' + GDE_ATOM[mesto])


def test_s4_provereno_chast_atoma_iz_arhiva_chernovik():
    """S4: она же, часть атома из архива — черновик — `-1`"""
    izmenit = {P_S3_FAKT: [('заменить', 'статус', CHERNOVIK_STRAZHA)]}  # факт 0019 — часть кода 0016, лежащего в архиве
    for mesto in MESTA_ARHIVA:
        papka = s4_stranica_so_ssylkoj('s4-chast-atoma-chernovik-' + mesto, mesto, CHAST_0016, izmenit)
        raven(schitat_stranicu(papka), -1, GDE_ATOM[mesto])
        raven(kolonka_reestra(slovar.reestr(papka, segodnya=SEGODNYA), 15), ['-1'], 'колонка «проверено», ' + GDE_ATOM[mesto])


def test_s4_provereno_atoma_po_adresu_net():
    """S4: она же, атома по адресу нет / адрес не открывается — `0`"""
    adres = 'ii-komanda | — | slovar/arhiv/0017-pravilo-s3.md'
    # папку репозитория не создаём вовсе: записать в неё атом — значит создать её, и адрес открылся бы
    sluchai = (('файла по адресу нет', 'ii-komanda', adres, None),
               ('папки репозитория нет — адрес не открывается', None, adres, None),
               ('атом по адресу другого типа — О19 «атома по адресу нет»', 'ii-komanda', adres,
                isporchit(S3_PRAVILO, ('заменить', 'тип', 'факт'))))
    for i, (nazvanie, repozitorij, adres_ssylki, atom) in enumerate(sluchai):
        koren = slovar_ryadom('s4-atoma-po-adresu-net-%d' % i)
        if repozitorij is not None:
            sozdat_repozitorij(koren)
        if atom is not None:
            zapisat_v_arhive(koren, atom, put='slovar/arhiv/0017-pravilo-s3.md')
        ssylka = ssylka_s3('0017', 'pravilo-s3', 'правило', 'учебный атом в архиве', adres_ssylki)
        papka = sobrat_s3('s4-atoma-po-adresu-net-%d' % i, None, {P_S3_PRAVILO: ssylka}, koren)
        raven(schitat_stranicu(papka), 0, nazvanie)
        raven(kolonka_reestra(slovar.reestr(papka, segodnya=SEGODNYA), 15), ['0'], 'колонка «проверено»: ' + nazvanie)


def test_s4_provereno_krug_cherez_arhiv():
    """S4: круг через атом в архиве — не `1`, программа не виснет"""
    chast = ('0016', 'kod-s3', 'код', isporchit(S3_KOD, ('заменить', 'состав', '0015')))  # атом из архива называет частью саму страницу
    for mesto in ('drugoe', 'arhiv'):
        papka = s4_stranica_so_ssylkoj('s4-krug-cherez-arhiv-' + mesto, mesto, chast)
        provereno = schitat_stranicu(papka)
        uslovie(provereno != 1, f'проверено страницы с кругом через {GDE_ATOM[mesto]}: {provereno!r}')
        raven(kolonka_reestra(slovar.reestr(papka, segodnya=SEGODNYA), 15), [str(provereno)], 'колонка «проверено» та же')
        otmetit(f'{GDE_ATOM[mesto]}: проверено {provereno}')


def test_s4_vorota_ssylka_lezhit_v_arhive():
    """S4: она же, атом проверен: `vorota` — одна строка `лежит в архиве`"""
    for mesto in MESTA_ARHIVA:
        papka = s4_stranica_so_ssylkoj('s4-vorota-ssylka-' + mesto, mesto)
        raven(zapustit_vorota(papka, '15'),
              (1, 'наружу нельзя: 0015-stranica-s3.md, мир 0001\n0017-pravilo-s3.md: лежит в архиве\n', ''),
              'запуск vorota, ' + GDE_ATOM[mesto])


def test_s4_versiya_bez_kogo_chernovik():
    """S4: `версия: 2026-11-18`, черновик — одна строка О05 (статус не важен: при `автопроверке` — та же строка)"""
    ozhidaetsya = 'О05 0007-fakt-delit.md: поле версия: недопустимое значение 2026-11-18'
    proverit_odnu(sobrat_papku('s4-versiya-bez-kogo-chernovik', {P_FAKT: [('заменить', 'версия', DATA)]}, chernoviki=True), ozhidaetsya)
    proverit_odnu(sobrat_papku('s4-versiya-bez-kogo-avtoproverka', {P_FAKT: [('заменить', 'версия', DATA)]}), ozhidaetsya)


def test_s4_versiya_vchera():
    """S4: `версия: вчера | GLM` — одна строка О05"""
    papka = sobrat_papku('s4-versiya-vchera', {P_FAKT: [('заменить', 'версия', 'вчера | GLM')]})
    proverit_odnu(papka, 'О05 0007-fakt-delit.md: поле версия: недопустимое значение вчера | GLM')


def zapisat_utf16_bez_bom(put):
    # файл → он же в UTF-16 без BOM; годится текст из латиницы и кирилницы U+0400–U+047F: его байты читались бы как UTF-8,
    # если бы не нулевые — иначе образец проверял бы не нулевой байт, а чужие байты
    with open(put, encoding='utf-8') as fajl:
        bajty = fajl.read().encode('utf-16-le')
    try:
        chitaetsya = '\x00' in bajty.decode('utf-8')
    except UnicodeDecodeError:
        chitaetsya = False
    uslovie(chitaetsya, 'образец не годится: без нулевых байтов он не читается как UTF-8')
    with open(put, 'wb') as fajl:
        fajl.write(bajty)


def test_s4_utf16_bez_bom():
    """S4: файл в UTF-16 без BOM: `proverit` / `reestr` / `najti` — одна строка О01 / файла там нет, код 0;
    так же читается файл по адресу архива — О19 `атома по адресу нет`"""
    papka = sobrat_papku('s4-utf16-bez-bom', dobavit={'0001-realnost/0016-nechitaemyj-utf16.md': kartochka_koda('0016', 'nechitaemyj-utf16')})
    zapisat_utf16_bez_bom(os.path.join(papka, '0001-realnost', '0016-nechitaemyj-utf16.md'))
    raven(zapustit('proverit', papka), (1, 'О01 0016-nechitaemyj-utf16.md: нет блока атом\n', ''), 'запуск proverit')
    kod, vyvod, oshibki = zapustit('reestr', papka, '--data', SEGODNYA)
    raven((kod, vyvod, oshibki), (0, 'реестр записан: REESTR.md, атомов: 15\n', ''), 'запуск reestr')
    with open(os.path.join(papka, 'REESTR.md'), encoding='utf-8') as fajl:
        uslovie('nechitaemyj' not in fajl.read(), 'файл в UTF-16 попал в реестр')
    raven(zapustit('najti', papka, 'nechitaemyj'), (0, 'ничего не найдено\n', ''), 'запуск najti')
    koren = slovar_ryadom('s4-utf16-v-arhive')
    ssylka_v_slovare(koren, SSYLKA_IZ_4)
    zapisat_utf16_bez_bom(zapisat_v_arhive(koren, ATOM_IZ_4))
    proverit_odnu(koren, STROKA_O19_NET)


def test_s4_vorota_mir_sam_sebya():
    """S4 (пункт 10): `vorota` мира 0002 самого себя — строка `истинность -1 в мире 0002`"""
    mir = MIR_0002.replace(f'статус: {STATUS}', f'статус: {STRAZH}')  # мир проверен чужими глазами: мешает только значение
    mir = mir.replace(istoriya('создан как учебный образец мира')[0], istoriya('создан как учебный образец мира', 'тест-страж')[0])
    papka = sobrat_papku('s4-mir-sam-sebya', dobavit={'0001-realnost/0002-mir-knigi/0002-mir-knigi.md': mir})
    raven(slovar.proverit(papka), [], 'список ошибок')
    raven(slovar.vorota(papka, 2, mir=2, segodnya=SEGODNYA), ['0002-mir-knigi.md: истинность -1 в мире 0002'], 'ворота: мир 0002')
    raven(slovar.vorota(papka, 2, mir=1, segodnya=SEGODNYA), ['0002-mir-knigi.md: истинность -1 в мире 0001'], 'ворота: мир 0001')
    raven(zapustit_vorota(papka, '2', '2'),
          (1, 'наружу нельзя: 0002-mir-knigi.md, мир 0002\n0002-mir-knigi.md: истинность -1 в мире 0002\n', ''), 'запуск vorota')


def test_s4_vorota_chasti_ssylki():
    """S4 (пункт 7, была находкой S3-4): ссылка с `состав` — ворота, кроме «лежит в архиве», обходят и называют части атома из архива"""
    koren = slovar_v_repozitorii('s4-vorota-chasti-ssylki')
    zapisat_v_arhive(koren, S3_KOD, put='slovar/arhiv/0016-kod-s3.md')
    ssylka = isporchit(ssylka_s3('0016', 'kod-s3', 'код', 'собранная часть страницы', 'ii-komanda | — | slovar/arhiv/0016-kod-s3.md'),
                       ('заменить', 'состав', '0019'))
    papka = sobrat_s3('s4-vorota-chasti-ssylki', {P_S3_FAKT: [('заменить', 'статус', CHERNOVIK_STRAZHA)]}, {P_S3_KOD: ssylka}, koren)
    raven(slovar.vorota(papka, 15, segodnya=SEGODNYA), ['0016-kod-s3.md: лежит в архиве', '0019-fakt-s3.md: проверено -1'], 'ворота')


def test_s4_stroka_bez_dvoetochiya():
    """S4 (пункт 8, была находкой 4): строка блока без двоеточия — О04 `лишнее поле <первое слово>`"""
    papka = sobrat_papku('s4-stroka-bez-dvoetochiya')
    put = os.path.join(papka, P_FAKT)
    with open(put, encoding='utf-8') as fajl:
        tekst = fajl.read().replace('вход: нет\n', 'вход: нет\nпросто текст в блоке\n')
    zapisat(put, tekst)
    proverit_odnu(papka, 'О04 0007-fakt-delit.md: лишнее поле просто')


def test_s4_kartochka_vne_papki_mira():
    """S4 (пункт 9, была находкой 1): карточки лежат прямо в словаре, без папок-миров (так лежат `vhod/`, `biblioteka/`, `arhiv/`) —
    сама по себе карточка вне папки мира не ошибка; Реальность вне своей папки — О07 (Р22)"""
    koren = novaja_papka('s4-kartochka-vne-papki-mira')
    for otnositelnyj, tekst in OBRAZCY.items():
        zapisat(os.path.join(koren, os.path.basename(otnositelnyj)), tekst)
    raven(slovar.proverit(koren), ['О07 0001-realnost.md: истинность: мира 0001 нет'], 'список ошибок')


razdel('Таблица S4 — каждая строка (первые две — те же тесты, что в S1 и S3: настоящий словарь; последние три — пункты 7–9, прежние находки;'
       ' ещё свой образец — мир в архиве)',
       test_nastoyashchij_slovar, test_s3_nastoyashchij_vorota,
       test_s4_mir_net_papka_pusta, test_s4_mir_net_v_papke_fakt, test_s4_mir_net_kartochka_tipa_fakt, test_s4_reestr_mira_kak_ranshe,
       test_s4_mir_v_arhive,
       test_s4_o19_atom_drugogo_tipa, test_s4_o19_fajl_ne_po_id, test_s4_o19_to_zhe_po_kommitu, test_s4_ssylka_bez_tipa,
       test_s4_repozitorii_papki_net,
       test_s4_provereno_ssylka_atom_proveren, test_s4_provereno_atom_v_arhive_chernovik,
       test_s4_provereno_chast_atoma_iz_arhiva_chernovik, test_s4_provereno_atoma_po_adresu_net, test_s4_provereno_krug_cherez_arhiv,
       test_s4_vorota_ssylka_lezhit_v_arhive,
       test_s4_versiya_bez_kogo_chernovik, test_s4_versiya_vchera, test_s4_utf16_bez_bom, test_s4_vorota_mir_sam_sebya,
       test_s4_vorota_chasti_ssylki, test_s4_stroka_bez_dvoetochiya, test_s4_kartochka_vne_papki_mira)


# =================== Находки, ждут решения ===================
# Входы, на которые постановка и задания ответа не дают или дают спорный.
# Здесь закреплено, как программа себя ведёт сейчас, — без починки; решение за автором.

def test_nahodka_s4_mir_bez_opory():
    """находка S4-1: карточка мира лежит прямо в словаре, вне папок-миров, — опоры у неё нет (постановка § 7: «Мира без опоры не существует»):
    О07 молчит — мир-атом есть, а `vorota … 22` и `reestr … 22` отвечают `мира 0022 нет`, код 2, оба"""
    mir = s3_kartochka('0022', 'mir-ploskij', 'описание мира', 'учебный мир', 'правила мира',
                       ('изменяет', 'нет'), ('истинность', '0001 = 1'), ('источник', '[А] учебный пример'),
                       ('экспертиза', '1'), ('состав', 'нет'), ('пример', 'пример мира'), ('контрпример', 'контрпример мира'))
    fakt = s3_kartochka('0020', 'fakt-v-mire-22', 'факт', 'учебный урок', 'значение 1',
                        ('изменяет', 'нет'), ('истинность', '0022 = 1, 0001 = 1'), ('источник', '[П] учебный пример'),
                        ('экспертиза', '1'), ('состав', 'нет'))
    papka = sobrat_papku('nahodka-s4-mir-bez-opory', dobavit={'0022-mir-ploskij.md': mir, '0001-realnost/0020-fakt-v-mire-22.md': fakt})
    raven(slovar.proverit(papka), [], 'список ошибок: О07 молчит — карточка мира есть')
    raven(zapustit_vorota(papka, '20', '22'), (2, 'мира 0022 нет\n', ''), 'запуск vorota: мир выдачи без опоры')
    raven(zapustit('reestr', papka, '22'), (2, 'мира 0022 нет\n', ''), 'запуск reestr 22')


def test_nahodka_s4_palka_v_kom_versii():
    """находка S4-2: в «кто» стоит «|» без пробелов — `статус` и `история` такую запись принимают (делят строку по « | »),
    а `версия` — нет: одна строка О05; грамматика о «кто» говорит только «без « | » внутри»"""
    papka = sobrat_papku('nahodka-s4-palka-v-kom-versii')
    put = os.path.join(papka, P_FAKT)
    with open(put, encoding='utf-8') as fajl:
        tekst = fajl.read().replace(f'статус: {STATUS}', f'статус: ручная проверка | {DATA} | {KTO}|страж')
    tekst = tekst.replace(f'- {DATA} | {KTO} |', f'- {DATA} | {KTO}|страж |').replace(f'версия: {VERSIYA}', f'версия: {DATA} | GLM|тест')
    zapisat(put, tekst)
    raven(slovar.proverit(papka), [f'О05 0007-fakt-delit.md: поле версия: недопустимое значение {DATA} | GLM|тест'], 'список ошибок')


def test_nahodka_s4_sostav_ssylki_i_atoma():
    """находка S4-3: `состав` ссылки и `состав` атома в архиве расходятся — ни одна проверка об этом не говорит:
    ворота идут по `составу` ссылки (пункт 7), счёт «проверено» — по `составу` атома (пункт 4): в реестре `1`, а ворота не пускают"""
    # ссылка на правило 0017 называет частью черновик 0020, атом в другой папке репозитория частей не имеет; 0019 оставлен проверенным
    ssylka_izmenit = [('заменить', 'состав', '0020')]
    papka = s4_stranica_so_ssylkoj('nahodka-s4-sostav-ssylki-i-atoma', 'drugoe', CHAST_0017, None, ssylka_izmenit)
    chernovik = s3_kartochka('0020', 'fakt-chernovik', 'факт', 'учебный урок', 'значение 1',
                             ('изменяет', 'нет'), ('истинность', '0001 = 1'), ('источник', '[П] учебный пример'),
                             ('экспертиза', '1'), ('состав', 'нет'), status='черновик', kto='тест')
    zapisat(os.path.join(papka, '0001-realnost', '0020-fakt-chernovik.md'), chernovik)
    raven(slovar.proverit(papka), [], 'список ошибок')
    raven(schitat_stranicu(papka), 1, 'проверено страницы: у атома в архиве состава нет')
    raven(kolonka_reestra(slovar.reestr(papka, segodnya=SEGODNYA), 15), ['1'], 'колонка «проверено» страницы')
    raven(slovar.vorota(papka, 15, segodnya=SEGODNYA), ['0017-pravilo-s3.md: лежит в архиве', '0020-fakt-chernovik.md: проверено -1'], 'ворота')


def test_nahodka_s4_v_sostave_atoma_iz_arhiva_net_atoma():
    """находка S4-4: в `составе` атома из архива (в другой папке репозитория) назван номер, которого в словаре нет, —
    О09 молчит (она читает `состав` ссылки), «проверено» целого `0`, ворота — только «лежит в архиве»"""
    chast = ('0017', 'pravilo-s3', 'правило', isporchit(S3_PRAVILO, ('заменить', 'состав', '7777')))
    papka = s4_stranica_so_ssylkoj('nahodka-s4-v-sostave-atoma-iz-arhiva-net-atoma', 'drugoe', chast)
    raven(slovar.proverit(papka), [], 'список ошибок')
    raven(schitat_stranicu(papka), 0, 'проверено страницы')
    raven(kolonka_reestra(slovar.reestr(papka, segodnya=SEGODNYA), 15), ['0'], 'колонка «проверено» страницы')
    raven(slovar.vorota(papka, 15, segodnya=SEGODNYA), ['0017-pravilo-s3.md: лежит в архиве'], 'ворота')


def test_nahodka_s4_repozitorii_u_reestr_i_najti():
    """находка S4-5: ключ `--repozitorii` называет папку, которой нет, у `reestr` и `najti` — ключ молча не замечается:
    код 0, как без ключа (задание называет `нет папки` только у proverit и vorota)"""
    papka = sobrat_papku('nahodka-s4-repozitorii-u-reestr-i-najti')
    put = os.path.join(VREMENNOE, 'takoj-papki-net')
    raven(zapustit('reestr', papka, '--repozitorii', put, '--data', SEGODNYA), (0, 'реестр записан: REESTR.md, атомов: 15\n', ''),
          'запуск reestr')
    kod, vyvod, oshibki = zapustit('najti', papka, 'учебный', '--repozitorii', put)
    raven((kod, oshibki, vyvod.endswith('найдено: 6 атомов\n')), (0, '', True), 'запуск najti')


razdel('Находки, ждут решения — закреплено как есть, без починки',
       test_nahodka_s4_mir_bez_opory, test_nahodka_s4_palka_v_kom_versii, test_nahodka_s4_sostav_ssylki_i_atoma,
       test_nahodka_s4_v_sostave_atoma_iz_arhiva_net_atoma, test_nahodka_s4_repozitorii_u_reestr_i_najti)


# ---------- Запуск ----------

def main():
    proshlo, upalo, propushcheno = 0, 0, 0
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
                except Propusk as prichina:  # строку на этой машине проверить нельзя — не провал
                    propushcheno += 1
                    print(f'ПРОПУЩЕНО {stroki_imeni[0]}\n        {prichina}')
                except Exception as oshibka:  # тест должен показать любое падение
                    upalo += 1
                    print(f'СЛОМАЛОСЬ {stroki_imeni[0]}\n        {type(oshibka).__name__}: {oshibka}')
                for stroka in stroki_imeni[1:] + ZAMETKI:
                    print(f'        {stroka.strip()}')
    finally:
        razreshit_udalenie(VREMENNOE)
        shutil.rmtree(VREMENNOE, ignore_errors=True)
    itog = f'\nитог: прошло {proshlo}, провалов {upalo}'
    if propushcheno:
        itog += f', пропущено {propushcheno}'
    print(itog)
    return int(upalo > 0)


if __name__ == '__main__':
    sys.exit(main())
