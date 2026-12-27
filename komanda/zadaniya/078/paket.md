# Задание 078: проверь обёртку Яндекса

Ты проверяющий. Код и тесты писала Марьям (Claude). Правило команды: автор и проверяющий - разные. Всё нужное лежит в этом файле. Код не переписывай: нужны находки, исправляет автор кода.

## Что это

`tools/yandeks.py` спрашивает модели Яндекса по сети: простой вопрос, вопрос с рассуждением, поиск с источниками, вызов наших функций, выполнение кода, ответ по схеме, картинка. Цены, имена моделей и отказы она читает из `kolybel/osminog_alisa.pl`. Из `tools/ii.py` берёт две функции, они приложены выдержкой; их самих не проверяем. `tools/test_yandeks.py` - тесты без сети, сервис подменён.

Дорогие ошибки: напечатать ключ или номер каталога; отдать наружу ответ поиска без источника; выдать отказ, обрезанный или пустой ответ за удачный; сказать «программа выполнена», когда она не выполнена; отдать модели файл, которого нет в открытом репозитории; выполнить чужой код; потратить деньги сверх обещанного.

## Вопросы

- **А.** Пройди по дорогим ошибкам из списка выше. По каждой: можно ли её получить, каким ответом сервиса или каким вводом? Да, нет или не знаю.
- **Б.** Какой ответ сервиса уронит программу с `Traceback` вместо строки «ОТКАЗ»? Дай сам ответ: словарь или вид сбоя сети.
- **В.** `rashod`: посчитай сам по ценам из `osminog_alisa.pl` - алиса_модель, входящих 1000, из них из кеша 400, от инструментов 500, исходящих 200, один поиск. Сошлось ли с кодом? Где счёт рублей будет меньше настоящего?
- **Г.** `funkcii`, `poschitat`, `prochitat`: модель на том конце может прислать любые имя и поля. Что самое плохое она может сделать?
- **Д.** Разбор строки запуска (`dobavka`, `vypolnit`): какая команда молча сделает не то, что просили?
- **Е.** `fakty` читает Пролог регулярным выражением. Какая правильная строка Пролога прочтётся неверно и молча? Есть ли такая сейчас в приложенном файле?
- **Ж.** Какую поломку `yandeks.py` тесты не заметят? Дай замену: было - стало. Важнее всего поломки из списка дорогих.

**Уже знаем, не пиши:** виды ответов в тестах взяты из документации, а не с живого сервиса; живых проб каждого вида - по одной; у Алисы нет скрытого рассуждения и не выполняется код; `po_skheme` не считает рубли; цены поиска и картинки стоят числами в коде; счёт рублей со счётом Яндекса не сверяли.

## Как отвечать

Начни с одной строки: «Принять», «Принять после исправлений» или «Не принимать». Второй строкой назови себя: какая ты модель. Третьей - перепиши дословно последнюю строку кода в этом файле: так видно, что он дошёл целиком. Потом ответы А-Ж и находки, важные первыми. У находки: строка кода дословно; точный вход; что ждём и что выйдет; дорого или дёшево; уверенность 1 (проследил по коду до конца или запустил) или 0 (подозреваю). О том, как ведёт себя сервис Яндекса на самом деле, суди только по приложенному: остальное - 0. Запускал - вставь вывод как есть, не запускал - так и напиши. Не нашёл - «не нашёл» и что именно смотрел. Не придумывай находки ради числа, о стиле не пиши.

---

## Файл `tools/yandeks.py`

~~~~python
#!/usr/bin/env python3
"""yandeks.py — обёртка щупальца Яндекса (Марьям, 28.12.2026): спросить, найти, дать функции, выполнить код, нарисовать.

Знания (цены, отказы, имена моделей) — kolybel/osminog_alisa.pl: программа читает их оттуда, здесь не повторяет.
Запуск из корня ii-komanda (ключи — ~/.ii-komanda.env, как у ii.py):
  python3 -I tools/yandeks.py modeli                      какие модели доступны нашему ключу (бесплатно)
  python3 -I tools/yandeks.py sprosit "вопрос"            ответ модели
  python3 -I tools/yandeks.py najti "вопрос" [сайт ...]   ответ с источниками; без источника не показывает
  python3 -I tools/yandeks.py funkcii "вопрос"            модель сама зовёт наши слова: посчитать, прочитать файл ii-komanda
  python3 -I tools/yandeks.py kod "задача"                модель пишет и выполняет Python на стороне Яндекса
  python3 -I tools/yandeks.py kartinka "что нарисовать"   картинка в файл
Добавки: --model алиса_модель|алиса_быстрая|yandexgpt|deepseek|qwen, --glubina none|low|medium|high.
Код выхода: 0 — ответ есть, 1 — отказ или ответа нет, 2 — нет ключей или неверный вызов.
Каждый запрос просит Яндекс не хранить его и не брать «для улучшения сервиса». Данные учеников всё равно не слать.
Ключ и номер каталога не печатает."""
import ast
import base64
import json
import operator
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ii  # noqa: E402

# === Данные ===
API = 'https://ai.api.cloud.yandex.net/v1'
ZNANIE = ii.KOREN / 'kolybel' / 'osminog_alisa.pl'
KLYUCH, KATALOG = 'YANDEX_API_KEY', 'YANDEX_FOLDER_ID'
OBYCHNAYA, PROGRAMMIST, HUDOZHNIK = 'алиса_модель', 'deepseek', 'aliceai-image-art-3.0'
TOKENOV, SHAGOV, TAJMAUT, ZNAKOV_FAJLA = 4000, 5, 600, 6000
CENA_POISKA, CENA_KARTINKI = 0.915, 2.23   # рублей за вызов, страница цен 28.12.2026
DEJSTVIYA = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
             ast.FloorDiv: operator.floordiv, ast.Mod: operator.mod, ast.USub: operator.neg}


class Otkaz(Exception):
    """Ответа нет: причина словами сервиса и что делать."""
    vyhod = 1


class NetKlyuchej(Otkaz):
    """Спросить нечем: ключа или номера каталога нет."""
    vyhod = 2


# === Нижний слой: знания из Пролога ===
# fakty: имя факта → список наборов полей (простые факты в одну строку)
def fakty(imya):
    stroki = re.findall(rf'^{imya}\((.*)\)\.', ZNANIE.read_text(encoding='utf-8'), re.M)
    return [[x.strip().strip("'") for x in re.findall(r"'[^']*'|[^,]+", s)] for s in stroki]


# hvost: имя модели у нас → имя у Яндекса
def hvost(model):
    nashlos = [f[1] for f in fakty('модель') if f[0] == model]
    if not nashlos:
        raise Otkaz(f'модели «{model}» нет в osminog_alisa.pl')
    return nashlos[0]


# cena: модель → рублей за 1000 токенов: вход, кеш, инструменты, выход
def cena(model):
    return [[float(x) for x in f[1:5]] for f in fakty('цена') if f[0] == model][0]


# lechenie: код HTTP или слова беды → что делать
def lechenie(slova, kod=None):
    po_kodu = [f'{f[1]}: {f[2]}' for f in fakty('отказ') if f[0] == str(kod)]
    po_slovam = [f'{f[1]}: {f[2]}' for f in fakty('беда_ответа') if f[0] in slova]
    return (po_slovam + po_kodu + ['незнакомая беда: прочесть слова сервиса'])[0].replace('_', ' ')


# === Нижний слой: сеть ===
# klyuchi: ключ и каталог; нет — Otkaz
def klyuchi():
    znach, _ = ii.najti_klyuchi([KLYUCH, KATALOG])
    if len(znach) < 2:
        raise NetKlyuchej('нет ключей в ~/.ii-komanda.env')
    return znach


# bez_tajn: убрать из текста ключ и номер каталога
def bez_tajn(tekst, k):
    for znach in k.values():
        tekst = tekst.replace(znach, '***')
    return tekst


# zagolovki: ключ, каталог и просьба не хранить запрос
def zagolovki(k):
    return {'Content-Type': 'application/json', 'Authorization': 'Bearer ' + k[KLYUCH],
            'OpenAI-Project': k[KATALOG], 'x-data-logging-enabled': 'false'}


# http_get: адрес → словарь (подменяют тесты)
def http_get(adres, zag):
    with urllib.request.urlopen(urllib.request.Request(adres, headers=zag), timeout=60) as otvet:
        dannye = json.loads(otvet.read().decode('utf-8'))
    return dannye


# s_lecheniem: выполнить вызов; отказ сети и сервиса → Otkaz с лечением
def s_lecheniem(vyzov, k):
    try:
        dannye = vyzov()
    except urllib.error.HTTPError as e:
        slova = bez_tajn(e.read().decode('utf-8', 'replace'), k)[:400]   # сначала убрать ключ: обрезка оставит его начало
        raise Otkaz(f'HTTP {e.code}, {lechenie(slova, e.code)}. Слова сервиса: {slova}') from None
    except OSError as e:
        raise Otkaz(f'сеть: {e}') from None
    return dannye


# poslat: путь и тело → ответ сервиса
def poslat(put, telo):
    k = klyuchi()
    telo = {**telo, 'model': telo['model'].replace('<каталог>', k[KATALOG])}
    return s_lecheniem(lambda: ii.http_post(API + put, zagolovki(k), telo, TAJMAUT), k)


# === Средний слой: Responses API ===
# telo_zaprosa: вопрос или история и добавки → тело; пустые добавки не шлём
def telo_zaprosa(vhod, model, glubina=None, instrumenty=None, ukazanie=None):
    dobavki = {'instructions': ukazanie, 'tools': instrumenty, 'reasoning': {'effort': glubina} if glubina else None}
    telo = {'model': f'gpt://<каталог>/{hvost(model)}', 'input': vhod, 'max_output_tokens': TOKENOV, 'store': False}
    telo.update({imya: znach for imya, znach in dobavki.items() if znach})
    return telo


# beda: чем плох ответ с кодом 200; '' — хорош
def beda(d):
    slova = ''
    if d.get('error'):
        slova = json.dumps(d['error'], ensure_ascii=False)
    elif d.get('status') == 'incomplete':
        slova = 'incomplete: ' + str((d.get('incomplete_details') or {}).get('reason'))
    elif d.get('status') not in ('completed', None):
        slova = 'состояние ' + str(d.get('status'))
    return slova


# otvetit: один запрос → проверенный ответ сервиса
def otvetit(telo):
    d = poslat('/responses', telo)
    slova = beda(d)
    if slova:
        raise Otkaz(f'{lechenie(slova)}. Слова сервиса: {bez_tajn(slova, klyuchi())[:400]}')
    return d


# vida: части ответа одного вида
def vida(d, vid):
    return [x for x in d.get('output') or [] if x.get('type') == vid]


# tekst: последнее сообщение; раньше него бывают служебные фразы
def tekst(d):
    soobshcheniya = vida(d, 'message')
    chasti = soobshcheniya[-1].get('content') or [] if soobshcheniya else []
    return ''.join(c.get('text') or '' for c in chasti).strip()


# istochniki: ссылки ответа без повторов, по порядку
def istochniki(d):
    ssylki = [a.get('url') for m in vida(d, 'message') for c in m.get('content') or [] for a in c.get('annotations') or []]
    return list(dict.fromkeys(s for s in ssylki if s))


# rashod: сколько рублей стоил ответ; кеш входит во входящие, токены инструментов — отдельно
def rashod(d, model):
    u = d.get('usage') or {}
    vhod = u.get('input_tokens_details') or {}
    kesh, instr = vhod.get('cached_tokens') or 0, vhod.get('tool_tokens') or 0
    kolichestva = [(u.get('input_tokens') or 0) - kesh, kesh, instr, u.get('output_tokens') or 0]
    za_tokeny = sum(n * c for n, c in zip(kolichestva, cena(model))) / 1000
    return za_tokeny + CENA_POISKA * len(vida(d, 'web_search_call'))


# dumala: сколько токенов ушло на рассуждение — след работы, а не обещание
def dumala(d):
    return ((d.get('usage') or {}).get('output_tokens_details') or {}).get('reasoning_tokens') or 0


# === Средний слой: слова, которые модель может звать ===
# znachenie: дерево выражения → число; чужое — ValueError
def znachenie(uzel):
    if isinstance(uzel, ast.Constant) and type(uzel.value) in (int, float):
        itog = uzel.value
    elif isinstance(uzel, ast.BinOp) and type(uzel.op) in DEJSTVIYA:
        itog = DEJSTVIYA[type(uzel.op)](znachenie(uzel.left), znachenie(uzel.right))
    elif isinstance(uzel, ast.UnaryOp) and type(uzel.op) in DEJSTVIYA:
        itog = DEJSTVIYA[type(uzel.op)](znachenie(uzel.operand))
    else:
        raise ValueError('можно только числа, скобки и + - * / // %')
    return itog


# poschitat: строка «(14+11-5)*2» → число
def poschitat(vyrazhenie):
    return znachenie(ast.parse(vyrazhenie[:200], mode='eval').body)


# prochitat: файл открытого репозитория → начало текста; чего нет в git — не отдаём
def prochitat(put):
    v_git = subprocess.run(['git', 'ls-files', '-z'], cwd=ii.KOREN, capture_output=True, text=True).stdout.split('\0')
    if not put or put not in v_git:
        raise ValueError(f'в ii-komanda нет файла {put}')
    polnyj = ii.KOREN / put
    if polnyj.is_symlink():
        raise ValueError('ссылки не читаю')
    return polnyj.read_text(encoding='utf-8', errors='replace')[:ZNAKOV_FAJLA]


# opisanie: имя, смысл, поле, смысл поля → описание функции для модели
def opisanie(imya, smysl, pole, smysl_polya):
    polya = {'type': 'object', 'properties': {pole: {'type': 'string', 'description': smysl_polya}}, 'required': [pole]}
    return {'type': 'function', 'name': imya, 'description': smysl, 'parameters': polya}


SLOVA = {'calculate_expression': poschitat, 'read_repository_file': prochitat}
OPISANIYA = [opisanie('calculate_expression', 'Точно вычислить арифметическое выражение. Звать при любом счёте.',
                      'vyrazhenie', 'Числа, скобки и знаки + - * / // %, например (14+11-5)*2'),
             opisanie('read_repository_file', 'Прочитать начало файла открытого репозитория ii-komanda.',
                      'put', 'Путь от корня, например kolybel/README.md')]


# pozvat: просьба модели → запись с итогом; ошибка тоже итог, чтобы модель исправилась
def pozvat(prosba):
    try:
        itog = SLOVA[prosba['name']](**json.loads(prosba['arguments']))
    except Exception as e:  # чужое имя, кривые поля, плохое выражение: модель увидит слова ошибки
        itog = f'ошибка: {type(e).__name__}: {e}'
    return {'type': 'function_call_output', 'call_id': prosba['call_id'], 'output': json.dumps(itog, ensure_ascii=False)}


# === Верхний слой ===
# itog: ответ сервиса → что отдаём: текст, места, рубли, токены рассуждения
def itog(d, model):
    slova = tekst(d)
    if not slova:
        raise Otkaz('пустой ответ: ' + lechenie(''))
    return {'текст': slova, 'места': istochniki(d), 'рублей': round(rashod(d, model), 3), 'думала': dumala(d)}


# sprosit: вопрос → ответ модели
def sprosit(vopros, model=OBYCHNAYA, glubina=None):
    return itog(otvetit(telo_zaprosa(vopros, model, glubina)), model)


# najti: вопрос → ответ с источниками; без источника — Otkaz: наружу такое не идёт
def najti(vopros, model=OBYCHNAYA, glubina=None, sajty=(), razmah='low'):
    instrument = {'type': 'web_search', 'search_context_size': razmah}
    if sajty:
        instrument['filters'] = {'allowed_domains': list(sajty)[:5]}
    otvet = itog(otvetit(telo_zaprosa(vopros, model, glubina, [instrument])), model)
    if not otvet['места']:
        raise Otkaz('ответ без источника, не показываю: ' + otvet['текст'][:200])
    return otvet


# funkcii: вопрос → ответ; модель зовёт наши слова, пока нужно, но не больше SHAGOV раз
def funkcii(vopros, model=OBYCHNAYA, glubina=None):
    istoriya, pozvali, rublej = [{'role': 'user', 'content': vopros}], [], 0
    for _ in range(SHAGOV):
        d = otvetit(telo_zaprosa(istoriya, model, glubina, OPISANIYA))
        rublej += rashod(d, model)
        prosby = vida(d, 'function_call')
        if not prosby:
            break
        pozvali += [p['name'] for p in prosby]
        istoriya += d['output'] + [pozvat(p) for p in prosby]
    if prosby:
        raise Otkaz(f'за {SHAGOV} шагов не ответила, звала: {pozvali}')
    return {**itog(d, model), 'рублей': round(rublej, 3), 'звала': pozvali}


# kod: задача → ответ и выполненная программа; не выполнена — Otkaz. У Алисы 28.12 не вышло, поэтому DeepSeek
def kod(zadacha, model=PROGRAMMIST, glubina=None):
    instrument = {'type': 'code_interpreter', 'container': {'type': 'auto'}}
    d = otvetit(telo_zaprosa(zadacha, model, glubina, [instrument], 'Реши задачу программой на Python и выполни её.'))
    programmy = [x.get('code') or '' for x in vida(d, 'code_interpreter_call')]
    if not programmy:
        raise Otkaz(f'программа не выполнена, {lechenie(tekst(d))}. Ответ: {tekst(d)[:200]}')
    return {**itog(d, model), 'программы': programmy}


# po_skheme: вопрос и схема JSON → словарь; инструменты сюда нельзя
def po_skheme(vopros, skhema, model=OBYCHNAYA):
    vid = {'type': 'json_schema', 'json_schema': {'name': 'otvet', 'schema': skhema}}
    d = poslat('/chat/completions', {'model': f'gpt://<каталог>/{hvost(model)}', 'max_tokens': TOKENOV,
                                     'messages': [{'role': 'user', 'content': vopros}], 'response_format': vid})
    slova = d['choices'][0]['message'].get('content') or ''
    try:
        otvet = json.loads(slova)
    except ValueError:
        raise Otkaz(f'не JSON: {slova[:200]}') from None
    return otvet


# kartinka: описание (до 500 знаков) → файл
def kartinka(opis, kuda='kartinka.png'):
    d = poslat('/images/generations', {'model': f'art://<каталог>/{HUDOZHNIK}', 'prompt': opis[:500], 'size': '1024x1024'})
    Path(kuda).write_bytes(base64.b64decode(d['data'][0]['b64_json']))
    return {'текст': f'картинка: {Path(kuda).resolve()}', 'рублей': CENA_KARTINKI}


# modeli: имена моделей, доступных ключу
def modeli():
    k = klyuchi()
    d = s_lecheniem(lambda: http_get(API + '/models', zagolovki(k)), k)
    return {'текст': '\n'.join(sorted(bez_tajn(m['id'], k) for m in d.get('data') or [])), 'рублей': 0}


# === Запуск ===
# dobavka: вынуть «--имя значение» из аргументов
def dobavka(argi, imya, obychno):
    znach = obychno
    if imya in argi[:-1]:
        mesto = argi.index(imya)
        znach = argi[mesto + 1]
        del argi[mesto:mesto + 2]
    return znach


# vypolnit: слово и аргументы → ответ; незнакомое слово или пустой вопрос — None
def vypolnit(slovo, argi, model, glubina):
    m = model or OBYCHNAYA
    dela = {'sprosit': lambda: sprosit(argi[0], m, glubina), 'funkcii': lambda: funkcii(argi[0], m, glubina),
            'najti': lambda: najti(argi[0], m, glubina, argi[1:]), 'kod': lambda: kod(argi[0], model or PROGRAMMIST, glubina),
            'kartinka': lambda: kartinka(argi[0])}
    otvet = None
    if slovo == 'modeli':
        otvet = modeli()
    elif slovo in dela and argi:
        otvet = dela[slovo]()
    return otvet


# pokazat: ответ → экран
def pokazat(otvet):
    print(otvet.pop('текст'))
    for imya, znach in otvet.items():
        print(f'  {imya}: {znach}')


# glavnoe: строка запуска → код выхода
def glavnoe(argi):
    argi = list(argi)
    model, glubina = dobavka(argi, '--model', None), dobavka(argi, '--glubina', None)
    vyhod = 0
    try:
        otvet = vypolnit(argi[0] if argi else '', argi[1:], model, glubina)
        if otvet is None:
            print(__doc__)
            vyhod = 2
        else:
            pokazat(otvet)
    except Otkaz as e:
        print('ОТКАЗ:', e)
        vyhod = e.vyhod
    return vyhod


if __name__ == '__main__':
    sys.exit(glavnoe(sys.argv[1:]))
~~~~

## Файл `tools/test_yandeks.py`

~~~~python
"""Тесты yandeks.py без сети: сервис подменён, виды ответов — из документации Яндекса 28.12.2026.
Запуск из корня ii-komanda: python3 -I tools/test_yandeks.py"""
import base64
import io
import json
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ii  # noqa: E402
import yandeks as ya  # noqa: E402

KLYUCHI = {ya.KLYUCH: 'SEKRET', ya.KATALOG: 'KATALOG9'}


# soobshchenie: ответ сервиса с текстом и ссылками
def soobshchenie(slova, ssylki=(), **dobavki):
    chast = {'type': 'output_text', 'text': slova, 'annotations': [{'type': 'url_citation', 'url': s} for s in ssylki]}
    return {'status': 'completed', 'output': [{'type': 'message', 'content': [chast]}], 'usage': {}, **dobavki}


# prosba: модель зовёт функцию
def prosba(imya, **polya):
    vyzov = {'type': 'function_call', 'name': imya, 'arguments': json.dumps(polya), 'call_id': 'c1'}
    return {'status': 'completed', 'output': [vyzov], 'usage': {}}


class Obertka(unittest.TestCase):
    def setUp(self):
        self.poslano, self.otvety = [], []
        self.bylo = ii.http_post, ii.najti_klyuchi
        ii.najti_klyuchi = lambda imena: (dict(KLYUCHI), {})
        ii.http_post = self.servis

    def tearDown(self):
        ii.http_post, ii.najti_klyuchi = self.bylo

    def servis(self, adres, zagolovki, telo, tajmaut):
        self.poslano.append((adres, zagolovki, json.loads(json.dumps(telo))))
        otvet = self.otvety.pop(0)
        if isinstance(otvet, Exception):
            raise otvet
        return otvet

    def test_vopros_prosit_ne_hranit(self):
        self.otvety = [soobshchenie('да')]
        self.assertEqual(ya.sprosit('?')['текст'], 'да')
        adres, zag, telo = self.poslano[0]
        self.assertEqual((zag['x-data-logging-enabled'], telo['store']), ('false', False))
        self.assertEqual(telo['model'], 'gpt://KATALOG9/aliceai-llm')
        self.assertNotIn('reasoning', telo)

    def test_glubina(self):
        self.otvety = [soobshchenie('7', usage={'output_tokens_details': {'reasoning_tokens': 12}})]
        self.assertEqual(ya.sprosit('?', glubina='high')['думала'], 12)
        self.assertEqual(self.poslano[0][2]['reasoning'], {'effort': 'high'})

    def test_poisk_s_istochnikom(self):
        self.otvety = [soobshchenie('Пермь', ['a.ru', 'a.ru', 'b.ru'])]
        self.assertEqual(ya.najti('?', sajty=['a.ru'])['места'], ['a.ru', 'b.ru'])
        self.assertEqual(self.poslano[0][2]['tools'][0]['filters'], {'allowed_domains': ['a.ru']})

    def test_poisk_bez_istochnika_ne_idyot(self):
        self.otvety = [soobshchenie('Пермь')]
        self.assertRaisesRegex(ya.Otkaz, 'без источника', ya.najti, '?')

    def test_cena_zhivogo_otveta(self):
        """Числа — из живой пробы 28.12: 275 входящих, 944 от поиска, 96 исходящих, один поиск."""
        usage = {'input_tokens': 275, 'input_tokens_details': {'cached_tokens': 0, 'tool_tokens': 944}, 'output_tokens': 96}
        d = soobshchenie('x', usage=usage)
        d['output'].insert(0, {'type': 'web_search_call'})
        self.assertAlmostEqual(ya.rashod(d, 'алиса_модель'), 0.1375 + 0.12272 + 0.1152 + 0.915)

    def test_kesh_ne_schitaem_dvazhdy(self):
        d = soobshchenie('x', usage={'input_tokens': 1000, 'input_tokens_details': {'cached_tokens': 1000}})
        self.assertAlmostEqual(ya.rashod(d, 'deepseek'), 0.075)

    def test_kod_200_bez_otveta(self):
        self.otvety = [{'status': 'incomplete', 'incomplete_details': {'reason': 'max_output_tokens'}, 'output': []}]
        self.assertRaisesRegex(ya.Otkaz, 'удвоить предел', ya.sprosit, '?')

    def test_oshibka_vnutri_200(self):
        self.otvety = [{'status': 'failed', 'error': {'code': 'rate_limit_exceeded'}}]
        self.assertRaisesRegex(ya.Otkaz, 'подождать', ya.sprosit, '?')

    def test_pusto(self):
        self.otvety = [soobshchenie('  ')]
        self.assertRaisesRegex(ya.Otkaz, 'пустой', ya.sprosit, '?')

    def test_otkaz_bez_tajn(self):
        self.otvety = [urllib.error.HTTPError('u', 403, 'x', {}, io.BytesIO(b'no KATALOG9 SEKRET'))]
        with self.assertRaises(ya.Otkaz) as lovushka:
            ya.sprosit('?')
        self.assertIn('проверить роли', str(lovushka.exception))
        self.assertNotRegex(str(lovushka.exception), 'SEKRET|KATALOG9')

    def test_klyuch_na_krayu_obrezki(self):
        self.otvety = [urllib.error.HTTPError('u', 403, 'x', {}, io.BytesIO(b'x' * 397 + b'SEKRET'))]
        with self.assertRaises(ya.Otkaz) as lovushka:
            ya.sprosit('?')
        self.assertNotIn('SEK', str(lovushka.exception))

    def test_net_klyuchej(self):
        ii.najti_klyuchi = lambda imena: ({ya.KLYUCH: 'SEKRET'}, {})
        self.assertEqual(ya.glavnoe(['sprosit', '?']), 2)

    def test_set_upala(self):
        self.otvety = [urllib.error.URLError('нет сети')]
        self.assertRaisesRegex(ya.Otkaz, 'сеть', ya.sprosit, '?')

    def test_poslednee_soobshchenie(self):
        d = soobshchenie('итог')
        d['output'].insert(0, soobshchenie('Let me read…')['output'][0])
        self.assertEqual(ya.tekst(d), 'итог')

    def test_funkcii(self):
        self.otvety = [prosba('calculate_expression', vyrazhenie='27-(14+11-5)'), soobshchenie('Семь')]
        otvet = ya.funkcii('?')
        self.assertEqual((otvet['текст'], otvet['звала']), ('Семь', ['calculate_expression']))
        self.assertEqual(self.poslano[1][2]['input'][-1], {'type': 'function_call_output', 'call_id': 'c1', 'output': '7'})

    def test_funkcii_po_krugu(self):
        self.otvety = [prosba('calculate_expression', vyrazhenie='1') for _ in range(ya.SHAGOV)]
        self.assertRaisesRegex(ya.Otkaz, 'шагов не ответила', ya.funkcii, '?')

    def test_oshibku_vidit_model(self):
        for polya in ({'name': 'udalit_vsyo', 'arguments': '{}'}, {'name': 'calculate_expression', 'arguments': 'не json'}):
            self.assertIn('ошибка', ya.pozvat({**polya, 'call_id': 'c'})['output'])

    def test_schet_bez_chuzhogo_koda(self):
        for plohoe in ('__import__("os")', '2**999999', 'a+1', '"а"*9', 'True+1'):
            self.assertRaises((ValueError, SyntaxError), ya.poschitat, plohoe)

    def test_chitaem_tolko_iz_git(self):
        self.assertIn('Ксандр', ya.prochitat('kolybel/README.md'))
        for chuzhoe in ('../memory_maryam_ai/README.md', '/etc/passwd', 'tools/.env', ''):
            self.assertRaises(ValueError, ya.prochitat, chuzhoe)

    def test_kod(self):
        d = soobshchenie('4')
        d['output'].insert(0, {'type': 'code_interpreter_call', 'code': 'print(2+2)'})
        self.otvety = [d]
        self.assertEqual(ya.kod('?')['программы'], ['print(2+2)'])

    def test_kod_ne_vypolnen(self):
        self.otvety = [soobshchenie('План… execute_python_code {"code": "print(1)"}')]
        self.assertRaisesRegex(ya.Otkaz, 'не выполнена.*взять deepseek', ya.kod, '?', 'алиса_модель')

    def test_kod_iz_stroki_u_deepseek(self):
        self.otvety = [soobshchenie('нет')]
        self.assertEqual(ya.glavnoe(['kod', '?']), 1)
        self.assertIn('deepseek', self.poslano[-1][2]['model'])

    def test_skhema(self):
        self.otvety = [{'choices': [{'message': {'content': '{"god": 1723}'}}]}, {'choices': [{'message': {'content': 'год 1723'}}]}]
        self.assertEqual(ya.po_skheme('?', {'type': 'object'}), {'god': 1723})
        self.assertNotIn('tools', self.poslano[0][2])
        self.assertRaisesRegex(ya.Otkaz, 'не JSON', ya.po_skheme, '?', {'type': 'object'})

    def test_kartinka(self):
        self.otvety = [{'data': [{'b64_json': base64.b64encode(b'PNG').decode()}]}]
        with tempfile.TemporaryDirectory() as papka:
            ya.kartinka('кот', papka + '/k.png')
            self.assertEqual(Path(papka, 'k.png').read_bytes(), b'PNG')
        self.assertTrue(self.poslano[0][2]['model'].startswith('art://KATALOG9/'))

    def test_kody_vyhoda(self):
        self.assertEqual(ya.glavnoe([]), 2)
        self.assertEqual(ya.glavnoe(['sprosit']), 2)
        self.assertEqual(ya.glavnoe(['sprosit', '?', '--model', 'нет_такой']), 1)
        self.otvety = [soobshchenie('да')]
        self.assertEqual(ya.glavnoe(['sprosit', '--model', 'yandexgpt', '?']), 0)
        self.assertIn('yandexgpt-5.1', self.poslano[-1][2]['model'])


if __name__ == '__main__':
    unittest.main()
~~~~

## Файл `kolybel/osminog_alisa.pl`

~~~~prolog
% osminog_alisa.pl — что Ксандра знает о щупальце Яндекса: Alice AI LLM, YandexGPT 5.1 Pro и поиск. Только ЗНАНИЯ: без !, ->, assert/retract.
% Алиса в приложении и модель по API — РАЗНЫЕ помощники: алиса_приложение и алиса_модель. Ответ одной не приписывать другой.
% Уверенность — трит: 1 — сработало у нас; 0 — только прочитали в документации; -1 — нет: сказано хозяином сервиса или не вышло у нас.
% Страницы открыты живым браузером 28.12.2026. Примеры и контрпримеры — osminog_alisa_test.pl (номера в строках «пример:»).

:- ensure_loaded('reshenie.pl').

% === Откуда знаем ===
% источник: имя, место, когда открывали. пример: 1.
источник(модели, 'https://aistudio.yandex.ru/ru/docs/ai-studio/concepts/generation/models', '2026-12-28').
источник(рассуждения, 'https://aistudio.yandex.ru/ru/docs/ai-studio/concepts/generation/chain-of-thought', '2026-12-28').
источник(выпуски, 'https://aistudio.yandex.ru/ru/docs/ai-studio/release-notes/', '2026-12-28').
источник(отключения, 'https://aistudio.yandex.ru/ru/docs/ai-studio/release-notes/deprecations', '2026-12-28').
источник(инструмент_поиска, 'https://aistudio.yandex.ru/ru/docs/ai-studio/concepts/agents/tools/websearch', '2026-12-28').
источник(ответ_поиска, 'https://aistudio.yandex.ru/ru/docs/search-api/concepts/generative-response', '2026-12-28').
источник(поля_поиска, 'https://aistudio.yandex.ru/ru/docs/search-api/api-ref/GenSearch/search', '2026-12-28').
источник(цены_моделей, 'https://aistudio.yandex.ru/ru/docs/ai-studio/pricing', '2026-12-28').
источник(цены_поиска, 'https://aistudio.yandex.ru/ru/docs/search-api/pricing', '2026-12-28').
источник(коды, 'https://aistudio.yandex.ru/ru/docs/ai-studio/troubleshooting/error-codes', '2026-12-28').
источник(вопросы, 'https://aistudio.yandex.ru/ru/docs/ai-studio/qa/', '2026-12-28').
источник(квоты, 'https://aistudio.yandex.ru/ru/docs/ai-studio/concepts/limits', '2026-12-28').
источник(хранение, 'https://aistudio.yandex.ru/ru/docs/ai-studio/concepts/security/data-storage', '2026-12-28').
источник(инструменты, 'https://aistudio.yandex.ru/ru/docs/ai-studio/concepts/agents/tools/', '2026-12-28').
источник(вид_ответа, 'https://aistudio.yandex.ru/ru/docs/ai-studio/concepts/generation/structured-output', '2026-12-28').
источник(живая_проба, 'komanda/zadaniya/proverki/osminog-alisa/PROBA-1.md', '2026-12-28').
источник(вторая_проба, 'komanda/zadaniya/proverki/osminog-alisa/PROBA-2.md', '2026-12-28').
источник(проба_077, 'komanda/zadaniya/proverki/077/SVODKA.md', '2026-12-28').

% === Модели ===
% модель: имя, хвост адреса gpt://<каталог>/…, сколько токенов держит сейчас, трит, источник. пример: 2.
% Трит — об окне: имена алиса_модель и yandexgpt отвечали у нас с хвостом /latest, окно мы не меряли.
модель(алиса_модель, 'aliceai-llm', 65536, 0, модели).       % обещано 131072, временно ограничено
модель(алиса_быстрая, 'aliceai-llm-flash', 65536, 0, модели).
модель(yandexgpt, 'yandexgpt-5.1', 32768, 0, модели).
модель(deepseek, 'deepseek-v4.1-flash', 1048576, 0, модели).   % для сравнения: рассуждение у неё описано
модель(qwen, 'qwen4-35b-a3b', 1048576, 0, модели).

% цена: модель, рублей за 1000 токенов — входящих, из кеша, от инструментов, исходящих; источник. пример: 3.
% Эти строки читает обёртка tools/yandeks.py: цену менять только здесь.
цена(алиса_модель, 0.5, 0.5, 0.13, 1.2, цены_моделей).
цена(алиса_быстрая, 0.1, 0.025, 0.025, 0.2, цены_моделей).
цена(yandexgpt, 0.8, 0.8, 0.2, 0.8, цены_моделей).
цена(deepseek, 0.3, 0.075, 0.075, 0.5, цены_моделей).
цена(qwen, 0.1, 0.025, 0.025, 0.3, цены_моделей).

% === Что умеет ===
% умеет: кто, что, трит, источник. пример: 4, 5, 6; контрпример: 7.
умеет(алиса_модель, отвечать, 1, проба_077).
умеет(yandexgpt, отвечать, 1, проба_077).
умеет(алиса_модель, рассуждать, -1, вторая_проба). % глубину принимает, но скрытого рассуждения 0; решает по шагам прямо в ответе, верно 3 из 3
умеет(yandexgpt, рассуждать, -1, вторая_проба).    % high приняла, следа нет, ответ неверный; и в журнале «не поддерживает»
умеет(алиса_модель, дообучаться, -1, отключения).
умеет(yandexgpt, дообучаться, -1, отключения).
умеет(алиса_модель, искать, 1, живая_проба).       % 28.12: назвала три новинки декабря из трёх
умеет(yandexgpt, искать, 1, живая_проба).          % 28.12: назвала две из трёх
умеет(алиса_модель, вызывать_функции, 1, вторая_проба).
умеет(yandexgpt, вызывать_функции, 1, вторая_проба).
умеет(алиса_модель, отвечать_по_схеме, 1, вторая_проба).
умеет(yandexgpt, отвечать_по_схеме, 0, вид_ответа).
умеет(алиса_модель, выполнять_код, -1, вторая_проба). % программу написала, а вызов прислала текстом: не выполнена
умеет(deepseek, выполнять_код, 1, вторая_проба).
умеет(deepseek, рассуждать, 1, вторая_проба).

% ход_щупальца: просим модель о деле — делать, узнать или не делать. пример: 4, 5, 6; контрпример: 7.
ход_щупальца(Кто, Дело, Ход) :-
    умеет(Кто, Дело, Т, _),
    ход(Т, Ход).

% === Рассуждение перед ответом ===
% ручка: куда шлём, имя поля, вид значения, трит, источник. пример: 8.
ручка(completions, reasoning_effort, строка, 0, рассуждения).
ручка(responses, reasoning, 'объект {effort: …}', 1, вторая_проба).   % сработала у deepseek

% глубина: допустимое значение. пример: 9; контрпример: 10.
% none — выключить рассуждение; его знают не все модели, отказ: Input should be 'low', 'medium' or 'high'.
глубина(none).
глубина(low).
глубина(medium).
глубина(high).

% === Что закрыто ===
% закрыто: что, с какого дня, чем заменить, источник. пример: 11, 12; контрпример: 13.
закрыто(дообучение, '2026-11-15', 'готовая модель и хороший промпт', отключения).
закрыто(датасеты, '2026-11-15', 'данные прямо в запросе', отключения).
закрыто(пакетный_режим, '2026-11-15', 'фоновые запросы Responses API', отключения).
закрыто('yandexgpt-lite', '2026-11-15', 'deepseek-v4.1-flash', отключения).
закрыто('qwen3.6-35b-a3b', '2027-01-29', 'другая модель каталога', отключения).

% работает_в_день: день раньше дня закрытия (дни — атомы ГГГГ-ММ-ДД). пример: 12; контрпример: 13.
работает_в_день(Что, День) :-
    закрыто(Что, Конец, _, _),
    День @< Конец.

% === Поиск ===
% поиск: вид, адрес, рублей за вызов, трит, источник. пример: 14.
% инструмент: модель сама решает, искать ли, а токены модели платим отдельно. ответ: ищет всегда.
поиск(инструмент, 'https://ai.api.cloud.yandex.net/v1/responses', 0.915, 1, живая_проба).
поиск(ответ, 'https://searchapi.api.cloud.yandex.net/v2/gen/search', 5.08, 1, живая_проба).

% предел: у какого поиска, чего, сколько. пример: 15.
предел(ответ, запросов_в_секунду, 1).
предел(ответ, сайтов, 5).
предел(ответ, страниц, 10).
предел(ответ, знаков_в_сообщении, 16384).
предел(инструмент, сайтов, 5).

% размах: search_context_size инструмента и когда он нужен; не указан — medium. пример: 16.
размах(low, один_факт).
размах(medium, обзор).
размах(high, исследование).

% право: что нужно ключу, трит — есть ли оно у нашего. пример: 17.
право(ответ, 'search-api.webSearch.user', 1).   % 28.12 наш ключ поиск пустил

% где_источники: в каком поле ответа лежат ссылки. пример: 18.
где_источники(инструмент, 'annotations: url').
где_источники(ответ, 'sources: url, title, used').

% === Беды поиска ===
% беда_поиска: примета в тексте ответа, что случилось, что делать. пример: 19, 20; контрпример: 21.
беда_поиска('Ничего не нашлось', пусто, переформулировать).
беда_поиска('Не удалось извлечь информацию', нашёл_но_не_прочёл, открыть_источники).
беда_поиска('доступна различная информация', не_уверен, сверить_источники).

% лечение_поиска: по тексту ответа (Текст связан). пример: 19, 20; контрпример: 21.
лечение_поиска(Текст, Причина, Действие) :-
    беда_поиска(Примета, Причина, Действие),
    sub_atom(Текст, _, _, _, Примета).

% === Отказы сервиса ===
% отказ: код HTTP, что случилось, что делать. Источник — коды. пример: 25, 26; контрпример: 27.
% Эти строки читает обёртка tools/yandeks.py.
отказ(400, запрос_неверный, проверить_имя_модели_и_поля).
отказ(401, ключ_не_принят, проверить_ключ_и_срок).
отказ(403, прав_не_хватает, проверить_роли_и_оплату).
отказ(404, адреса_нет, проверить_адрес).
отказ(429, квота_кончилась, подождать).
отказ(500, поломка_сервиса, написать_в_поддержку).
отказ(501, поломка_сервиса, написать_в_поддержку).
отказ(503, сервис_занят, повторить).
отказ(504, не_дождались, повторить).

% можно_повторить: сам пройдёт со временем. пример: 26; контрпример: 25.
можно_повторить(Код) :- отказ(Код, _, повторить).
можно_повторить(Код) :- отказ(Код, _, подождать).

% беда_ответа: код 200, а ответа нет: примета, причина, лечение. Источник — вопросы. пример: 28; контрпример: 29.
% Код 200 не значит «ответила»: смотреть status, error, incomplete_details.
беда_ответа(max_output_tokens, рассуждение_или_ответ_съели_предел, удвоить_предел).
беда_ответа(content_filter, сработала_модерация, смягчить_или_сменить_модель).
беда_ответа(rate_limit_exceeded, слишком_много_сразу, подождать).
беда_ответа(context_length_exceeded, не_влезло_в_окно, разбить_запрос).
беда_ответа(execute_python_code, вызов_пришёл_текстом, взять_deepseek).
беда_ответа('Input should be', глубину_не_знает, взять_low_или_убрать).
беда_ответа('Я не могу обсуждать эту тему', сработала_модерация, смягчить_или_сменить_модель).

% лечение_ответа: по тексту беды (Текст связан). пример: 28; контрпример: 29.
лечение_ответа(Текст, Причина, Действие) :-
    беда_ответа(Примета, Причина, Действие),
    sub_atom(Текст, _, _, _, Примета).

% нельзя_вместе: две возможности в одном запросе. Источник — вид_ответа. пример: 30.
нельзя_вместе(схема_ответа, инструменты).

% === Что сервис хранит ===
% хранит: что, сколько дней (0 — срок не назван), чем отключить. Источник — хранение. пример: 31.
% По умолчанию запросы могут взять «для улучшения сервиса»: обёртка всегда шлёт оба отключения.
хранит(запросы_для_улучшения, 0, 'заголовок x-data-logging-enabled: false').
хранит(ответы_responses, 30, 'store: false').
хранит(диалоги_conversations, 365, 'не заводить, историю слать самой').

% === Наружу ===
% трит_найденного: сколько источников использовано → трит. Источник есть — ещё не проверено: 0. пример: 22; контрпример: 23.
трит_найденного(0, -1).
трит_найденного(Сколько, 0) :-
    integer(Сколько),
    Сколько > 0.

% можно_показать: ответ со ссылкой показываем с пометкой «не проверено», без ссылки — нет. пример: 22; контрпример: 23.
можно_показать(Сколько) :-
    трит_найденного(Сколько, 0).
~~~~

## Выдержка из `tools/ii.py`

~~~~python
def chitat_env(put):
    znacheniya = {}
    try:
        tekst = Path(put).read_text(encoding="utf-8-sig")
    except OSError:
        return znacheniya
    for stroka in tekst.splitlines():
        stroka = stroka.strip()
        if not stroka or stroka.startswith("#") or "=" not in stroka:
            continue
        imya, _, znach = stroka.partition("=")
        znach = znach.strip().strip('"').strip("'")
        if znach:
            znacheniya[imya.strip()] = znach
    return znacheniya


def najti_klyuchi(imena):
    """Ищет значения по порядку: окружение → II_ENV → ~/.ii-komanda.env → tools/.env.
    Возвращает {имя: значение} и {имя: откуда} (откуда — для экрана, без значения)."""
    istochniki = []
    if os.environ.get("II_ENV"):
        istochniki.append(Path(os.environ["II_ENV"]))
    istochniki.append(Path.home() / ".ii-komanda.env")
    istochniki.append(TOOLS / ".env")
    fajly = [(p, chitat_env(p)) for p in istochniki]
    znach, otkuda = {}, {}
    for imya in imena:
        if os.environ.get(imya):
            znach[imya], otkuda[imya] = os.environ[imya], "окружение"
            continue
        for p, d in fajly:
            if imya in d:
                znach[imya], otkuda[imya] = d[imya], str(p)
                break
    return znach, otkuda


def tajmaut_chteniya(telo, tajmaut):
    sekund = tajmaut
    if telo.get("stream"):
        sekund = min(tajmaut, PAUZA_POTOKA)
    return sekund


def prochitat_otvet(otvet):
    vid = otvet.headers.get("Content-Type", "")
    if "event-stream" in vid:
        dannye = sobrat_potok(otvet)
    else:
        dannye = json.loads(otvet.read().decode("utf-8"))
    return dannye


def http_post(adres, zagolovki, telo, tajmaut=300):
    """Отдельная функция — её подменяют тесты."""
    zapros = urllib.request.Request(adres, data=json.dumps(telo).encode("utf-8"), method="POST")
    for k, v in zagolovki.items():
        zapros.add_header(k, v)
    with urllib.request.urlopen(zapros, timeout=tajmaut_chteniya(telo, tajmaut)) as otvet:
        dannye = prochitat_otvet(otvet)
    return dannye
~~~~
