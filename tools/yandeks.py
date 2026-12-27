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
import http.client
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
# pole: поле факта → слово без кавычек; '' внутри кавычек — это одна '
def pole(slovo):
    v_kavychkah = slovo.startswith("'")
    return slovo[1:-1].replace("''", "'") if v_kavychkah else slovo.strip()


# fakty: имя факта → список наборов полей (простые факты в одну строку)
def fakty(imya):
    stroki = re.findall(rf'^{imya}\((.*)\)\.', ZNANIE.read_text(encoding='utf-8'), re.M)
    return [[pole(x) for x in re.findall(r"\s*('(?:[^']|'')*'|[^,]+)", s)] for s in stroki]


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


# dostat: пройти по ответу сервиса; нет такого места — Otkaz, а не падение
def dostat(d, *put):
    for shag in put:
        try:
            d = d[shag]
        except (KeyError, IndexError, TypeError):
            raise Otkaz(f'незнакомый вид ответа: нет «{shag}»') from None
    return d


# s_lecheniem: выполнить вызов; отказ сети и сервиса, в том числе с кодом 200 → Otkaz с лечением
def s_lecheniem(vyzov, k):
    try:
        dannye = vyzov()
    except urllib.error.HTTPError as e:
        slova = bez_tajn(e.read().decode('utf-8', 'replace'), k)[:400]   # сначала убрать ключ: обрезка оставит его начало
        raise Otkaz(f'HTTP {e.code}, {lechenie(slova, e.code)}. Слова сервиса: {slova}') from None
    except (OSError, http.client.HTTPException) as e:
        raise Otkaz(f'сеть: {e}') from None
    except ValueError:
        raise Otkaz('сервис прислал не JSON') from None
    slova = beda(dannye) if isinstance(dannye, dict) else 'незнакомый вид ответа'
    if slova:
        raise Otkaz(f'{lechenie(slova)}. Слова сервиса: {bez_tajn(slova, k)[:400]}')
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


# otvetit: один запрос → ответ сервиса; беды отсеял s_lecheniem
def otvetit(telo):
    return poslat('/responses', telo)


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
    return {'type': 'function_call_output', 'call_id': dostat(prosba, 'call_id'), 'output': json.dumps(itog, ensure_ascii=False)}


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
        pozvali += [dostat(p, 'name') for p in prosby]
        istoriya += d['output'] + [pozvat(p) for p in prosby]
    if prosby:
        raise Otkaz(f'за {SHAGOV} шагов не ответила, звала: {pozvali}')
    return {**itog(d, model), 'рублей': round(rublej, 3), 'звала': pozvali}


# vypolnennye: программы, которые дошли до конца; пустые и сорванные не считаем
def vypolnennye(d):
    return [x['code'] for x in vida(d, 'code_interpreter_call') if x.get('code') and x.get('status') in ('completed', None)]


# kod: задача → ответ и выполненная программа; не выполнена — Otkaz. У Алисы 28.12 не вышло, поэтому DeepSeek
def kod(zadacha, model=PROGRAMMIST, glubina=None):
    instrument = {'type': 'code_interpreter', 'container': {'type': 'auto'}}
    d = otvetit(telo_zaprosa(zadacha, model, glubina, [instrument], 'Реши задачу программой на Python и выполни её.'))
    programmy = vypolnennye(d)
    if not programmy:
        raise Otkaz(f'программа не выполнена, {lechenie(tekst(d))}. Ответ: {tekst(d)[:200]}')
    return {**itog(d, model), 'программы': programmy}


# po_skheme: вопрос и схема JSON → словарь; инструменты сюда нельзя
def po_skheme(vopros, skhema, model=OBYCHNAYA):
    vid = {'type': 'json_schema', 'json_schema': {'name': 'otvet', 'schema': skhema}}
    d = poslat('/chat/completions', {'model': f'gpt://<каталог>/{hvost(model)}', 'max_tokens': TOKENOV,
                                     'messages': [{'role': 'user', 'content': vopros}], 'response_format': vid})
    slova = dostat(d, 'choices', 0, 'message', 'content') or ''
    try:
        otvet = json.loads(slova)
    except (ValueError, TypeError):
        raise Otkaz(f'не JSON: {str(slova)[:200]}') from None
    return otvet


# raskodirovat: base64 (переносы строк можно) → байты; чужие знаки или пусто — Otkaz, пустой файл картинкой не назовём
def raskodirovat(slova):
    try:
        bajty = base64.b64decode(re.sub(r'\s', '', slova), validate=True)
    except (ValueError, TypeError):
        bajty = b''
    if not bajty:
        raise Otkaz('картинка не пришла: вместо неё незнакомые знаки')
    return bajty


# kartinka: описание (до 500 знаков) → файл
def kartinka(opis, kuda='kartinka.png'):
    d = poslat('/images/generations', {'model': f'art://<каталог>/{HUDOZHNIK}', 'prompt': opis[:500], 'size': '1024x1024'})
    Path(kuda).write_bytes(raskodirovat(dostat(d, 'data', 0, 'b64_json')))
    return {'текст': f'картинка: {Path(kuda).resolve()}', 'рублей': CENA_KARTINKI}


# modeli: имена моделей, доступных ключу
def modeli():
    k = klyuchi()
    d = s_lecheniem(lambda: http_get(API + '/models', zagolovki(k)), k)
    return {'текст': '\n'.join(sorted(bez_tajn(dostat(m, 'id'), k) for m in d.get('data') or [])), 'рублей': 0}


# === Запуск ===
# dobavka: вынуть «--имя значение» из аргументов
def dobavka(argi, imya, obychno):
    znach = obychno
    if imya in argi[:-1]:
        mesto = argi.index(imya)
        znach = argi[mesto + 1]
        del argi[mesto:mesto + 2]
    return znach


# argi_verny: вопрос один и в кавычках, после него только сайты для najti (до пяти); забытое значение добавки — нет
def argi_verny(slovo, argi):
    sajty = argi[1:]
    mozhno_sajty = slovo == 'najti' and len(sajty) <= 5 and all('.' in s for s in sajty)
    return bool(argi) and not any(a.startswith('--') for a in argi) and (not sajty or mozhno_sajty)


# vypolnit: слово и аргументы → ответ; незнакомое слово или неверные аргументы — None, ничего не послано
def vypolnit(slovo, argi, model, glubina):
    m = model or OBYCHNAYA
    dela = {'sprosit': lambda: sprosit(argi[0], m, glubina), 'funkcii': lambda: funkcii(argi[0], m, glubina),
            'najti': lambda: najti(argi[0], m, glubina, argi[1:]), 'kod': lambda: kod(argi[0], model or PROGRAMMIST, glubina),
            'kartinka': lambda: kartinka(argi[0])}
    otvet = None
    if slovo == 'modeli':
        otvet = modeli()
    elif slovo in dela and argi_verny(slovo, argi):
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
