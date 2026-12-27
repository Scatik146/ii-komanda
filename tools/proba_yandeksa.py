#!/usr/bin/env python3
"""proba_yandeksa.py — живая проба щупальца Яндекса: пускает ли ключ в поиск, принимает ли модель рассуждение (Марьям, 28.12.2026).

Запуск из корня ii-komanda (ключи — ~/.ii-komanda.env, как у ii.py):
  python3 -I tools/proba_yandeksa.py poisk          три вызова: поиск инструментом у двух моделей и готовый ответ поиска
  python3 -I tools/proba_yandeksa.py rassuzhdenie   шесть вызовов: две модели, без рассуждения и с двумя глубинами
Код выхода: 0 — все ответили, 1 — есть отказ (его слова напечатаны), 2 — нет ключей или неизвестное слово.
Ключ и номер каталога не печатает."""
import json
import sys
import time
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ii  # noqa: E402

# === Данные ===
MODELI_API = 'https://ai.api.cloud.yandex.net/v1'
POISK_API = 'https://searchapi.api.cloud.yandex.net/v2/gen/search'
KLYUCH, KATALOG = 'YANDEX_API_KEY', 'YANDEX_FOLDER_ID'
MODELI = ['aliceai-llm', 'yandexgpt-5.1']
VOPROS = 'Какая модель появилась в Yandex AI Studio в декабре 2026 года? Ответь одной фразой и назови источник.'
ZADACHA = 'В классе 27 человек. Шахматами заняты 14, шашками 11, и тем и другим 5. Сколько не заняты ничем? Ответь числом.'
GLUBINY = [None, 'low', 'high']
ZNAKOV, TAJMAUT = 500, 180


# === Слова ===
# bez_tajn: убрать из текста ключ и номер каталога
def bez_tajn(tekst, klyuchi):
    for znach in klyuchi.values():
        tekst = tekst.replace(znach, '***')
    return tekst


# otkaz: ошибка → слова сервиса, а не наша догадка
def otkaz(e):
    slova = str(e)
    if isinstance(e, urllib.error.HTTPError):
        slova = f'HTTP {e.code}: {e.read().decode("utf-8", "replace")[:ZNAKOV]}'
    return slova


# sprosit: адрес, вид ключа, тело → ответ сервиса словарём
def sprosit(adres, vid, telo, klyuchi):
    zagolovki = {'Content-Type': 'application/json', 'Authorization': f'{vid} {klyuchi[KLYUCH]}',
                 'OpenAI-Project': klyuchi[KATALOG]}
    return ii.http_post(adres, zagolovki, telo, TAJMAUT)


# adres_modeli: короткое имя → полное
def adres_modeli(model, klyuchi):
    return f'gpt://{klyuchi[KATALOG]}/{model}'


# poisk_instrumentom: модель сама решает, искать ли → (текст, источники, расход)
def poisk_instrumentom(model, klyuchi):
    telo = {'model': adres_modeli(model, klyuchi), 'input': VOPROS, 'max_output_tokens': 1000,
            'tools': [{'type': 'web_search', 'search_context_size': 'low'}]}
    d = sprosit(MODELI_API + '/responses', 'Bearer', telo, klyuchi)
    chasti = [c for o in d.get('output') or [] for c in o.get('content') or [] if isinstance(c, dict)]
    ssylki = [a.get('url', '') for c in chasti for a in c.get('annotations') or []]
    return ' '.join(c.get('text') or '' for c in chasti), ssylki, d.get('usage')


# poisk_otvetom: готовый ответ поиска → (текст, источники, расход)
def poisk_otvetom(klyuchi):
    telo = {'messages': [{'content': VOPROS, 'role': 'ROLE_USER'}], 'folderId': klyuchi[KATALOG]}
    d = sprosit(POISK_API, 'Api-Key', telo, klyuchi)
    d = d[0] if isinstance(d, list) and d else d
    ssylki = [s.get('url', '') for s in d.get('sources') or [] if s.get('used')]
    return (d.get('message') or {}).get('content') or '', ssylki, None


# s_rassuzhdeniem: задача с заданной глубиной → (текст, рассуждение, расход)
def s_rassuzhdeniem(model, glubina, klyuchi):
    telo = {'model': adres_modeli(model, klyuchi), 'max_tokens': 4000, 'messages': [{'role': 'user', 'content': ZADACHA}]}
    if glubina:
        telo['reasoning_effort'] = glubina
    d = sprosit(MODELI_API + '/chat/completions', 'Bearer', telo, klyuchi)
    s = d['choices'][0]['message']
    dumy = s.get('reasoning_content') or ''
    return s.get('content') or '', [f'рассуждение: {len(dumy)} знаков'], d.get('usage')


# proby: слово запуска → [(подпись, что вызвать)]
def proby(slovo, klyuchi):
    spisok = []
    if slovo == 'poisk':
        spisok = [(f'инструмент, {m}', lambda m=m: poisk_instrumentom(m, klyuchi)) for m in MODELI]
        spisok.append(('готовый ответ поиска', lambda: poisk_otvetom(klyuchi)))
    if slovo == 'rassuzhdenie':
        spisok = [(f'{m}, глубина {g or "не указана"}', lambda m=m, g=g: s_rassuzhdeniem(m, g, klyuchi))
                  for m in MODELI for g in GLUBINY]
    return spisok


# provesti: одна проба, которая не роняет остальные → вышло ли
def provesti(podpis, vyzov, klyuchi):
    nachalo = time.time()
    try:
        tekst, mesta, rashod = vyzov()
        vyshlo = bool(tekst.strip())
        slova = f'{tekst.strip()[:ZNAKOV] or "ПУСТОЙ ОТВЕТ"}\n  места: {mesta or "НЕТ"}\n  расход: {json.dumps(rashod, ensure_ascii=False)}'
    except Exception as e:  # сеть, отказ сервиса, чужой вид ответа
        vyshlo, slova = False, 'ОТКАЗ: ' + otkaz(e)
    print(f'\n[{"1" if vyshlo else "-1"}] {podpis}, {round(time.time() - nachalo)} с\n  {bez_tajn(slova, klyuchi)}', flush=True)
    time.sleep(1)   # у готового ответа предел — один запрос в секунду
    return vyshlo


def glavnoe(argi):
    klyuchi, _ = ii.najti_klyuchi([KLYUCH, KATALOG])
    spisok = proby(argi[0] if argi else '', klyuchi)
    if len(klyuchi) < 2 or not spisok:
        print('нет ключей в ~/.ii-komanda.env' if spisok else __doc__)
        return 2
    itogi = [provesti(p, v, klyuchi) for p, v in spisok]
    print(f'\nИтог: ответили {sum(itogi)} из {len(itogi)}')
    return 0 if all(itogi) else 1


if __name__ == '__main__':
    sys.exit(glavnoe(sys.argv[1:]))
