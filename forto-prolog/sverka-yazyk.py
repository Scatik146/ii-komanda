"""Сверка описания языка с постановкой (Р1-Р88). Только читает.
Запуск из корня ii-komanda: python3 -I forto-prolog/sverka-yazyk.py"""
import re
from pathlib import Path

YAZYK = Path('pravila/FORTO-PROLOG-YAZYK.md').read_text(encoding='utf8')
POST = Path('forto-prolog/postanovka.md').read_text(encoding='utf8')
DATA = r'\d{4}-\d\d-\d\d'
MIR = r'\d{4,}\s*=\s*(-1|0|1)'
TRIT = r'(-1|0|1)'
# тип → подставляемая экспертиза (постановка § 5)
TIPY = {'факт': '0', 'правило': '0', 'утверждение': '0', 'описание мира': '1', 'абзац печатного материала': '0',
        'код': '-1', 'страница HTML': '-1', 'данные': '-1', 'состояние игры': '-1',
        'правило-условность': '-1', 'форма': '-1', 'элемент формы': '-1'}
UTV = list(TIPY)[:5]
ZNACH = {  # ключ → образец значения (предлагаемая грамматика)
    'id': r'\d{4,}-[a-z][a-z0-9-]*', 'тип': '|'.join(TIPY), 'истинность': rf'—|{MIR}(\s*,\s*{MIR})*',
    'срок': rf'{DATA}|неизвестен', 'годен до': DATA, 'источник': rf'\[0\]|\[А\]|\[[НПВДА]\] .+|\[У\] {DATA}, .+',
    'доступ': 'публичное|обезличенное|приватное', 'статус': rf'[^|]+ \| {DATA} \| [^|]+',
    'версия': rf'{DATA} \| [^|]+', 'экспертиза': TRIT, 'состав': r'нет|\d{4,}(\s*,\s*\d{4,})*',
    'обязательно': TRIT, 'архив': r'[^|]+ \| [^|]+ \| [^|]+'}
TEKST = ['тема', 'описание', 'назначение', 'вход', 'выход', 'изменяет', 'лицензия', 'автор',
         'пример', 'контрпример', 'вид', 'условие']
VSEGDA = ['id', 'тип', 'тема', 'описание', 'назначение', 'вход', 'выход', 'изменяет', 'истинность',
          'статус', 'версия', 'автор', 'экспертиза', 'состав', 'история']
SSYLKA = ['id', 'тип', 'тема', 'описание', 'назначение', 'вход', 'выход', 'изменяет', 'состав', 'архив']


FAKT = ('id: 0007-fakt\nтема: т\nтип: факт\nописание: о\nназначение: н\nвход: нет\nвыход: в\nистинность: 0001 = 1\n'
            'источник: [Н] 0123, с. 45\nстатус: автопроверка | 2026-12-26 | Марьям\nверсия: 2026-12-26 | Марьям\nавтор: учитель\n'
            'история:\n- 2026-12-26 | Марьям | создан\n')
GRAFA = re.sub('(?m)^(истинность|источник):.*\n', '', FAKT.replace('тип: факт', 'тип: элемент формы\nвид: графа\nобязательно: 1'))
CHERNOVIK = FAKT.replace('статус: автопроверка', 'статус: черновик')
SSYLKA_POST = re.search(r'(?s)### Ссылка на атом.*?```атом\n(.*?)```', POST)[1]
PROBY = [('факт без умолчаний типа', FAKT, ''), ('срок датой', FAKT + 'срок: 2026-12-28\n', ''),
             ('срок неизвестен', FAKT + 'срок: неизвестен\n', ''), ('срок словом', FAKT + 'срок: к пятнице\n', 'О05'),
             ('годен до', FAKT + 'годен до: 2027-05-31\n', ''), ('тип с опечаткой', FAKT.replace('факт\nоп', 'фокт\nоп'), 'О05'),
             ('номер из пяти цифр', FAKT.replace('0007', '10157'), ''),
             ('экспертиза -1', FAKT + 'экспертиза: -1\n', 'О05'), ('повтор ключа', FAKT + 'тема: ещё\n', 'О04'),
             ('старое поле', FAKT + 'критичный: 1\n', 'О04'), ('источник не известен', FAKT.replace('[Н] 0123, с. 45', '[0]'), 'О16'),
             ('черновик без источника', CHERNOVIK.replace('[Н] 0123, с. 45', '[0]'), ''),
             ('правило без примера', FAKT.replace('тип: факт', 'тип: правило') + 'пример: п\n', 'О13'),
             ('черновик с опечаткой в типе', CHERNOVIK.replace('факт\nоп', 'фокт\nоп'), 'О05'),
             ('нет без источника', FAKT.replace('0001 = 1', '0001 = -1').replace('[Н] 0123, с. 45', '[0]'), 'О16'),
             ('нет с источником', FAKT.replace('0001 = 1', '0001 = -1'), ''),
             ('не знаю без источника', FAKT.replace('0001 = 1', '0001 = 0').replace('[Н] 0123, с. 45', '[0]'), ''),
             ('графа без контрпримера', GRAFA + 'пример: 7\n', 'О13'), ('графа с примерами', GRAFA + 'пример: 7\nконтрпример: семь с половиной\n', ''),
             ('своё о Реальности', FAKT.replace('[Н] 0123, с. 45', '[А] урок'), 'О16'),
             ('своё о мире книги', FAKT.replace('[Н] 0123, с. 45', '[А] календарь').replace('0001 = 1', '0002 = 1'), ''),
             ('источник словом нет', FAKT.replace('[Н] 0123, с. 45', 'нет').replace('0001 = 1', '0001 = 0'), 'О05'),
             ('старая пометка О', FAKT.replace('[Н] 0123, с. 45', '[О] урок').replace('0001 = 1', '0001 = 0'), 'О05'),
             ('ссылка из постановки', SSYLKA_POST, ''), ('ссылка с доступом', SSYLKA_POST + 'доступ: приватное\n', ''),
             ('ссылка без темы', SSYLKA_POST.replace('тема: родство\n', ''), 'О04'), ('ссылка с лишним полем', SSYLKA_POST + 'лицензия: неизвестно\n', 'О04'), ('ссылка, адрес из двух частей', SSYLKA_POST.replace(' | — | ', ' | '), 'О05')]


# razdel: текст между двумя метками
def razdel(tekst, ot, do):
    nachalo = tekst.index(ot)
    return tekst[nachalo:tekst.index(do, nachalo + 1)]


# stolbec: первый столбец таблицы, без кавычек кода
def stolbec(kusok):
    return [m.strip('`') for m in re.findall(r'(?m)^\| (.+?) \|', kusok) if m not in ('Ключ', 'Тип', 'Код')]


# raznica: чего нет в описании и что в нём лишнее
def raznica(imya, yaz, post):
    print(f'{imya}: в описании {len(yaz)}, в постановке {len(post)}')
    print('  нет в описании:', ', '.join(x for x in post if x not in yaz) or '-')
    print('  лишнее:', ', '.join(x for x in yaz if x not in post) or '-')


# prochitat: блок «атом» → карточка и замечания записи
def prochitat(blok):
    karta, bedy = {}, []
    for stroka in blok.strip().splitlines():
        klyuch, dvoetochie, znach = stroka.partition(':')
        if stroka.startswith('- '):
            karta.setdefault('история', []).append(stroka)
        elif not dvoetochie or klyuch not in [*ZNACH, *TEKST, 'история']:
            bedy.append(f'О04: лишнее поле {klyuch}')
        elif klyuch != 'история':
            bedy += [f'О04: поле {klyuch} повторено'] if klyuch in karta else []
            karta[klyuch] = znach.strip()
    return karta, bedy


# podstavit: одинаковые поля типа (Р44)
def podstavit(karta):
    tip = karta.get('тип')
    obrazec = {'экспертиза': TIPY.get(tip, '0'), 'изменяет': 'нет', 'состав': 'нет'}
    obrazec.update({} if tip in UTV else {'истинность': '—'})
    return karta if 'архив' in karta else {**obrazec, **karta}


# polya: О04 и О05 - поля на месте, значения из списка
def polya(k):
    nuzhno = SSYLKA if 'архив' in k else VSEGDA + (['пример', 'контрпример'] if k.get('тип') in ('правило', 'описание мира', 'элемент формы') else [])
    bedy = [('О13' if x.endswith('пример') else 'О04') + f': нет поля {x}' for x in nuzhno if not k.get(x)]
    bedy += [f'О04: лишнее поле {x}' for x in k if 'архив' in k and x not in SSYLKA + ['доступ']]
    for x, obrazec in ZNACH.items():
        if x in k and not re.fullmatch(obrazec, k[x]):
            bedy.append(f"{ {'id': 'О02', 'статус': 'О11'}.get(x, 'О05') }: {x} = {k[x]}")
    return bedy


# osnovanie: О16 - «да» и «нет» с источником (Р94): Реальности (0001 = 1 или -1) нужна [Н], [П], [В] или [Д]; другому миру хватает [А] (Р89)
def osnovanie(k, ist):
    nuzhna = 'НПВД' if re.search('0001 = -?1', ist) else 'НПВДА' if re.search('= -?1', ist) else ''
    return not nuzhna or re.search(rf'\[[{nuzhna}]\]', k.get('источник', '')) is not None


# smysl: О02, О05 (Р36), О06, О11, О15, О16 - связи между полями
def smysl(k, fajl):
    ist, chasti = k.get('истинность', ''), k.get('статус', '').split(' | ')
    posled = k.get('история', [''])[-1][2:].split(' | ')[:2]
    pravila = [
        ('О02', k.get('id') != fajl),
        ('О05 экспертиза -1 при 0001 = 1', '0001 = 1' in ist and k.get('экспертиза') == '-1'),
        ('О06', k.get('тип') in TIPY and (ist == '—') == (k['тип'] in UTV)),
        ('О11', chasti[0] not in ('черновик', 'автопроверка', 'ручная проверка')),
        ('О15', posled != chasti[1:]),
        ('О16', k.get('тип') in ('факт', 'абзац печатного материала') and not osnovanie(k, ist))]
    return [] if 'архив' in k else [imya for imya, beda in pravila if beda]


# molchit: у черновика молчат О13, О16 и О17 (Р92)
def molchit(k, beda):
    return k.get('статус', '').startswith('черновик') and beda[:3] in ('О13', 'О16', 'О17')


# proverit: все замечания одной карточки
def proverit(blok, fajl):
    karta, bedy = prochitat(blok)
    karta = podstavit(karta)
    vse = bedy + polya(karta) + smysl(karta, fajl)
    return [b for b in vse if not molchit(karta, b)]


# obnovit: правки карточки по таблице (Р36, Р79)
def obnovit(blok):
    return re.sub(r'(?m)^проверено:.*\n', '', blok).replace('критичный:', 'экспертиза:')


# primery: целые карточки описания, как есть и после правок
def primery():
    for blok in re.findall(r'(?s)```атом\n(.*?)```', YAZYK):
        nomer = re.search(r'id: (\S+)', blok)[1]
        fajl = '0004-fakt-delit' if nomer == '0004-drugoe' else nomer
        if '…\n' in blok:
            print(f'{nomer}: пример сокращён, целиком не прогнать')
            continue
        print(f'{nomer}\n  как есть:', '; '.join(proverit(blok, fajl)) or 'чисто')
        print('  после правок полей:', '; '.join(proverit(obnovit(blok), fajl)) or 'чисто')


# obrazcy: свои пробы новых полей - ожидание против вывода
def obrazcy():
    for imya, blok, zhdu in PROBY:
        vyshlo = proverit(blok, re.search(r'id: (\S+)', blok)[1])
        horosho = vyshlo == [] if not zhdu else len(vyshlo) == 1 and vyshlo[0].startswith(zhdu)
        print('  ок ' if horosho else '  НЕТ', imya, '→', '; '.join(vyshlo) or 'чисто')


# glavnoe: сверка списков, примеры, пробы
def glavnoe():
    klyuchi = stolbec(razdel(YAZYK, '## 2. Таблица значений', '**Составной атом**'))
    polya_post = stolbec(razdel(POST, '| Ключ | Что записано', 'Поле `допустимость` убрано'))
    raznica('поля', klyuchi, [x for x in polya_post if x != 'проверено'])  # вычисляется (Р79)
    raznica('типы', stolbec(razdel(YAZYK, '## 3. Таблица типов', '## 4.')), stolbec(razdel(POST, '| Тип | Утверждение?', '### Поля, которые')))
    kody = sorted(set(re.findall(r'О\d\d', YAZYK)))
    raznica('проверки', kody, stolbec(razdel(POST, '| Код | Что проверяется', 'О19 утверждена')))
    print('\nПримеры описания:')
    primery()
    print('\nПробы предлагаемой записи:')
    obrazcy()


if __name__ == '__main__':  # проверки берёт и karty-perevod.py
    glavnoe()
