# Задание 078, повтор: проверь правки обёртки Яндекса

Ты проверяющий. Код и правки писала Марьям (Claude). Правило команды: автор и проверяющий - разные. Первый круг проверки уже был, здесь только правки. Сначала правки (diff), потом файлы целиком, уже с правками. Код не переписывай.

Что исправлено (слова Марьям, проверь):
1. `error` в ответе с кодом 200 - отказ для всех запросов: `s_lecheniem` и `beda`.
2. Нет нужного места в ответе, не JSON, обрыв - отказ, а не падение: `dostat`, `s_lecheniem`.
3. Пустая или сорванная программа не считается выполненной: `vypolnennye`.
4. Неверная строка запуска - подсказка, код 2, запрос не послан: `argi_verny`.
5. Запятая и двойная кавычка внутри кавычек Пролога: `fakty`, `pole`.
6. Тест на символическую ссылку: `test_ssylku_ne_chitaem`.

## Вопросы

- **А.** Закрывает ли каждая правка свою ошибку? По номерам: да, нет или не знаю.
- **Б.** Что правка сломала: где раньше было верно, а теперь ложный отказ или падение?
- **В.** Какую поломку именно этих правок тесты не заметят? Дай замену: было - стало.

**Уже знаем, не пиши:** рубли неудачного запроса не показаны; ошибка внутри выполненной программы не видна; какой `status` приходит вживую, не видели; `po_skheme` не считает рубли.

## Как отвечать

Первая строка: «Принять», «Принять после исправлений» или «Не принимать». Вторая: какая ты модель. Третья: дословно последняя строка кода в этом файле. Потом ответы А-В и находки, важные первыми: строка кода дословно; точный вход; что ждём и что выйдет (проследи до конца, до напечатанного); дорого или дёшево; уверенность 1 или 0. Не запускал - так и напиши. Не нашёл - «не нашёл» и что смотрел. О стиле не пиши.

---

## Правки

~~~~diff
diff --git a/tools/yandeks.py b/tools/yandeks.py
index f2671b9..73fb20b 100644
--- a/tools/yandeks.py
+++ b/tools/yandeks.py
@@ -16,4 +16,5 @@
 import ast
 import base64
+import http.client
 import json
 import operator
@@ -50,8 +51,14 @@ class NetKlyuchej(Otkaz):
 
 # === Нижний слой: знания из Пролога ===
+# pole: поле факта → слово без кавычек; '' внутри кавычек — это одна '
+def pole(slovo):
+    v_kavychkah = slovo.startswith("'")
+    return slovo[1:-1].replace("''", "'") if v_kavychkah else slovo.strip()
+
+
 # fakty: имя факта → список наборов полей (простые факты в одну строку)
 def fakty(imya):
     stroki = re.findall(rf'^{imya}\((.*)\)\.', ZNANIE.read_text(encoding='utf-8'), re.M)
-    return [[x.strip().strip("'") for x in re.findall(r"'[^']*'|[^,]+", s)] for s in stroki]
+    return [[pole(x) for x in re.findall(r"\s*('(?:[^']|'')*'|[^,]+)", s)] for s in stroki]
 
 
@@ -105,5 +112,27 @@ def http_get(adres, zag):
 
 
-# s_lecheniem: выполнить вызов; отказ сети и сервиса → Otkaz с лечением
+# beda: чем плох ответ с кодом 200; '' — хорош
+def beda(d):
+    slova = ''
+    if d.get('error'):
+        slova = json.dumps(d['error'], ensure_ascii=False)
+    elif d.get('status') == 'incomplete':
+        slova = 'incomplete: ' + str((d.get('incomplete_details') or {}).get('reason'))
+    elif d.get('status') not in ('completed', None):
+        slova = 'состояние ' + str(d.get('status'))
+    return slova
+
+
+# dostat: пройти по ответу сервиса; нет такого места — Otkaz, а не падение
+def dostat(d, *put):
+    for shag in put:
+        try:
+            d = d[shag]
+        except (KeyError, IndexError, TypeError):
+            raise Otkaz(f'незнакомый вид ответа: нет «{shag}»') from None
+    return d
+
+
+# s_lecheniem: выполнить вызов; отказ сети и сервиса, в том числе с кодом 200 → Otkaz с лечением
 def s_lecheniem(vyzov, k):
     try:
@@ -112,6 +141,11 @@ def s_lecheniem(vyzov, k):
         slova = bez_tajn(e.read().decode('utf-8', 'replace'), k)[:400]   # сначала убрать ключ: обрезка оставит его начало
         raise Otkaz(f'HTTP {e.code}, {lechenie(slova, e.code)}. Слова сервиса: {slova}') from None
-    except OSError as e:
+    except (OSError, http.client.HTTPException) as e:
         raise Otkaz(f'сеть: {e}') from None
+    except ValueError:
+        raise Otkaz('сервис прислал не JSON') from None
+    slova = beda(dannye) if isinstance(dannye, dict) else 'незнакомый вид ответа'
+    if slova:
+        raise Otkaz(f'{lechenie(slova)}. Слова сервиса: {bez_tajn(slova, k)[:400]}')
     return dannye
 
@@ -133,23 +167,7 @@ def telo_zaprosa(vhod, model, glubina=None, instrumenty=None, ukazanie=None):
 
 
-# beda: чем плох ответ с кодом 200; '' — хорош
-def beda(d):
-    slova = ''
-    if d.get('error'):
-        slova = json.dumps(d['error'], ensure_ascii=False)
-    elif d.get('status') == 'incomplete':
-        slova = 'incomplete: ' + str((d.get('incomplete_details') or {}).get('reason'))
-    elif d.get('status') not in ('completed', None):
-        slova = 'состояние ' + str(d.get('status'))
-    return slova
-
-
-# otvetit: один запрос → проверенный ответ сервиса
+# otvetit: один запрос → ответ сервиса; беды отсеял s_lecheniem
 def otvetit(telo):
-    d = poslat('/responses', telo)
-    slova = beda(d)
-    if slova:
-        raise Otkaz(f'{lechenie(slova)}. Слова сервиса: {bez_tajn(slova, klyuchi())[:400]}')
-    return d
+    return poslat('/responses', telo)
 
 
@@ -236,5 +254,5 @@ def pozvat(prosba):
     except Exception as e:  # чужое имя, кривые поля, плохое выражение: модель увидит слова ошибки
         itog = f'ошибка: {type(e).__name__}: {e}'
-    return {'type': 'function_call_output', 'call_id': prosba['call_id'], 'output': json.dumps(itog, ensure_ascii=False)}
+    return {'type': 'function_call_output', 'call_id': dostat(prosba, 'call_id'), 'output': json.dumps(itog, ensure_ascii=False)}
 
 
@@ -273,5 +291,5 @@ def funkcii(vopros, model=OBYCHNAYA, glubina=None):
         if not prosby:
             break
-        pozvali += [p['name'] for p in prosby]
+        pozvali += [dostat(p, 'name') for p in prosby]
         istoriya += d['output'] + [pozvat(p) for p in prosby]
     if prosby:
@@ -280,9 +298,14 @@ def funkcii(vopros, model=OBYCHNAYA, glubina=None):
 
 
+# vypolnennye: программы, которые дошли до конца; пустые и сорванные не считаем
+def vypolnennye(d):
+    return [x['code'] for x in vida(d, 'code_interpreter_call') if x.get('code') and x.get('status') in ('completed', None)]
+
+
 # kod: задача → ответ и выполненная программа; не выполнена — Otkaz. У Алисы 28.12 не вышло, поэтому DeepSeek
 def kod(zadacha, model=PROGRAMMIST, glubina=None):
     instrument = {'type': 'code_interpreter', 'container': {'type': 'auto'}}
     d = otvetit(telo_zaprosa(zadacha, model, glubina, [instrument], 'Реши задачу программой на Python и выполни её.'))
-    programmy = [x.get('code') or '' for x in vida(d, 'code_interpreter_call')]
+    programmy = vypolnennye(d)
     if not programmy:
         raise Otkaz(f'программа не выполнена, {lechenie(tekst(d))}. Ответ: {tekst(d)[:200]}')
@@ -295,5 +318,5 @@ def po_skheme(vopros, skhema, model=OBYCHNAYA):
     d = poslat('/chat/completions', {'model': f'gpt://<каталог>/{hvost(model)}', 'max_tokens': TOKENOV,
                                      'messages': [{'role': 'user', 'content': vopros}], 'response_format': vid})
-    slova = d['choices'][0]['message'].get('content') or ''
+    slova = dostat(d, 'choices', 0, 'message', 'content') or ''
     try:
         otvet = json.loads(slova)
@@ -306,5 +329,5 @@ def po_skheme(vopros, skhema, model=OBYCHNAYA):
 def kartinka(opis, kuda='kartinka.png'):
     d = poslat('/images/generations', {'model': f'art://<каталог>/{HUDOZHNIK}', 'prompt': opis[:500], 'size': '1024x1024'})
-    Path(kuda).write_bytes(base64.b64decode(d['data'][0]['b64_json']))
+    Path(kuda).write_bytes(base64.b64decode(dostat(d, 'data', 0, 'b64_json')))
     return {'текст': f'картинка: {Path(kuda).resolve()}', 'рублей': CENA_KARTINKI}
 
@@ -328,5 +351,12 @@ def dobavka(argi, imya, obychno):
 
 
-# vypolnit: слово и аргументы → ответ; незнакомое слово или пустой вопрос — None
+# argi_verny: вопрос один и в кавычках, после него только сайты для najti (до пяти); забытое значение добавки — нет
+def argi_verny(slovo, argi):
+    sajty = argi[1:]
+    mozhno_sajty = slovo == 'najti' and len(sajty) <= 5 and all('.' in s for s in sajty)
+    return bool(argi) and not any(a.startswith('--') for a in argi) and (not sajty or mozhno_sajty)
+
+
+# vypolnit: слово и аргументы → ответ; незнакомое слово или неверные аргументы — None, ничего не послано
 def vypolnit(slovo, argi, model, glubina):
     m = model or OBYCHNAYA
@@ -337,5 +367,5 @@ def vypolnit(slovo, argi, model, glubina):
     if slovo == 'modeli':
         otvet = modeli()
-    elif slovo in dela and argi:
+    elif slovo in dela and argi_verny(slovo, argi):
         otvet = dela[slovo]()
     return otvet
~~~~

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
    except ValueError:
        raise Otkaz(f'не JSON: {slova[:200]}') from None
    return otvet


# kartinka: описание (до 500 знаков) → файл
def kartinka(opis, kuda='kartinka.png'):
    d = poslat('/images/generations', {'model': f'art://<каталог>/{HUDOZHNIK}', 'prompt': opis[:500], 'size': '1024x1024'})
    Path(kuda).write_bytes(base64.b64decode(dostat(d, 'data', 0, 'b64_json')))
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
~~~~

## Файл `tools/test_yandeks.py`

~~~~python
"""Тесты yandeks.py без сети: сервис подменён, виды ответов — из документации Яндекса 28.12.2026.
Запуск из корня ii-komanda: python3 -I tools/test_yandeks.py"""
import base64
import http.client
import io
import json
import subprocess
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

    def test_error_v_200_u_vseh(self):
        dela = [lambda: ya.po_skheme('?', {}), lambda: ya.kartinka('?'), lambda: ya.sprosit('?'), lambda: ya.kod('?')]
        for delo in dela:
            self.otvety = [{'error': {'code': 'rate_limit_exceeded'}}]
            self.assertRaisesRegex(ya.Otkaz, 'подождать', delo)

    def test_modeli_s_error(self):
        bylo, ya.http_get = ya.http_get, lambda adres, zag: {'error': {'code': 'rate_limit_exceeded'}}
        try:
            self.assertEqual(ya.glavnoe(['modeli']), 1)
        finally:
            ya.http_get = bylo

    def test_chuzhoj_vid_otveta(self):
        bez_id = {'status': 'completed', 'output': [{'type': 'function_call', 'name': 'x', 'arguments': '{}'}]}
        sluchai = [({'choices': []}, lambda: ya.po_skheme('?', {})), ({'data': []}, lambda: ya.kartinka('?')),
                   ({'status': 'completed', 'output': [{'type': 'function_call'}]}, lambda: ya.funkcii('?')),
                   (bez_id, lambda: ya.funkcii('?')), ([], lambda: ya.sprosit('?'))]
        for otvet, delo in sluchai:
            self.otvety = [otvet]
            self.assertRaisesRegex(ya.Otkaz, 'незнакомый вид', delo)

    def test_ne_json_i_obryv(self):
        for sboj, slova in ((json.JSONDecodeError('x', '<html>', 0), 'не JSON'), (http.client.IncompleteRead(b''), 'сеть')):
            self.otvety = [sboj]
            self.assertRaisesRegex(ya.Otkaz, slova, ya.sprosit, '?')

    def test_kod_pustoj_ili_sorvannyj(self):
        for vyzov in ({}, {'code': ''}, {'code': 'print(1)', 'status': 'failed'}):
            d = soobshchenie('4')
            d['output'].insert(0, {'type': 'code_interpreter_call', **vyzov})
            self.otvety = [d]
            self.assertRaisesRegex(ya.Otkaz, 'не выполнена', ya.kod, '?')

    def test_nevernaya_stroka_ne_tratit(self):
        for argi in (['sprosit', '?', '--glubina'], ['najti', '?', '--model'], ['sprosit', 'сколько', 'будет'],
                     ['najti', 'что', 'нового'], ['najti', '?'] + ['a.ru'] * 6):
            self.assertEqual(ya.glavnoe(argi), 2)
        self.assertEqual(self.poslano, [])

    def test_ssylku_ne_chitaem(self):
        bylo = ii.KOREN
        with tempfile.TemporaryDirectory() as papka:
            Path(papka, 'tajna').write_text('личное', encoding='utf-8')
            repo = Path(papka, 'repo')
            repo.mkdir()
            (repo / 'ssylka').symlink_to('../tajna')
            subprocess.run(['git', 'init', '-q'], cwd=repo, check=True)
            subprocess.run(['git', 'add', 'ssylka'], cwd=repo, check=True)
            ii.KOREN = repo
            try:
                self.assertRaisesRegex(ValueError, 'ссылки', ya.prochitat, 'ssylka')
            finally:
                ii.KOREN = bylo

    def test_kavychki_prologa(self):
        self.assertIn(['ответ', 'sources: url, title, used'], ya.fakty('где_источники'))
        self.assertEqual(ya.pole("'a''b'"), "a'b")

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
