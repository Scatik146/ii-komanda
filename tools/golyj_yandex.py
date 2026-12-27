#!/usr/bin/env python3
"""golyj_yandex.py — те же вопросы, что Алисе, модели Яндекса без надстройки (Марьям, 28.12.2026; задание 077).

Вопросы и ответы Алисы — komanda/zadaniya/077/. Каждой модели:
  вопрос 1 — трижды с чистого листа (видно, что в ответе случайно);
  вопросы 2–4 — по разу, в истории стоят настоящие ответы Алисы: иначе письма 3 и 4 говорили бы о том, чего не было.
Запуск из корня ii-komanda (ключи — ~/.ii-komanda.env, как у ii.py):
  python3 -I tools/golyj_yandex.py              ответы — в ~/otvety-077.md
  python3 -I tools/golyj_yandex.py --bez-seti   ничего не вызывать, показать, что уйдёт
Код выхода: 0 — ответили все, 1 — есть отказ, 2 — нет ключей или файлов.
Ключи и номер каталога не печатает и в файл не пишет."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ii  # noqa: E402

# === Данные ===
PAPKA = ii.KOREN / 'komanda' / 'zadaniya' / '077'
VYHOD = Path.home() / 'otvety-077.md'
ADRES = 'https://ai.api.cloud.yandex.net/v1/chat/completions'
KLYUCH, KATALOG = 'YANDEX_API_KEY', 'YANDEX_FOLDER_ID'
# модель → имена у Яндекса, по порядку: первое ответившее
MODELI = {'Alice AI LLM (модель Алисы без надстройки)': ['aliceai-llm/latest', 'aliceai-llm'],
          'YandexGPT 5.1 Pro': ['yandexgpt-5.1/latest', 'yandexgpt-5.1', 'yandexgpt/rc']}
VOPROSOV, POVTOROV, TOKENOV, TEMPERATURA = 4, 3, 4000, 0.3
NET_MODELI = ('HTTP 404', 'HTTP 400')   # чужое имя модели: пробуем следующее


# === Слова ===
# chitat: имя файла задания → текст
def chitat(imya):
    return (PAPKA / imya).read_text(encoding='utf-8').strip()


# istoriya: вопросы до n-го с ответами Алисы, затем сам вопрос n
def istoriya(n):
    soobshcheniya = []
    for k in range(1, n):
        soobshcheniya += [{'role': 'user', 'content': chitat(f'vopros-{k}.md')},
                          {'role': 'assistant', 'content': chitat(f'alisa-{k}.md')}]
    return soobshcheniya + [{'role': 'user', 'content': chitat(f'vopros-{n}.md')}]


# zadachi: [(подпись, сообщения)] — что спросить у каждой модели
def zadachi():
    pervye = [(f'Вопрос 1, попытка {p}', istoriya(1)) for p in range(1, POVTOROV + 1)]
    return pervye + [(f'Вопрос {n}', istoriya(n)) for n in range(2, VOPROSOV + 1)]


# bez_tajn: убрать из текста ключ и номер каталога
def bez_tajn(tekst, klyuchi):
    for znach in klyuchi.values():
        tekst = tekst.replace(znach, '***')
    return tekst


# sprosit: один вызов → (текст, причина обрыва, токены)
def sprosit(imya, soobshcheniya, klyuchi):
    zagolovki = {'Content-Type': 'application/json', 'Authorization': 'Bearer ' + klyuchi[KLYUCH],
                 'OpenAI-Project': klyuchi[KATALOG]}
    telo = {'model': f'gpt://{klyuchi[KATALOG]}/{imya}', 'messages': soobshcheniya,
            'max_tokens': TOKENOV, 'temperature': TEMPERATURA, 'stream': False}
    dannye = ii.http_post(ADRES, zagolovki, telo)
    vybor = dannye['choices'][0]
    tokeny = (dannye.get('usage') or {}).get('total_tokens', '?')
    return vybor['message'].get('content') or '', vybor.get('finish_reason'), tokeny


# popytka: вызов, который не роняет программу → (вышло ли, что писать, токены)
def popytka(imya, soobshcheniya, klyuchi):
    try:
        tekst, konec, tokeny = sprosit(imya, soobshcheniya, klyuchi)
    except Exception as e:  # сеть, HTTP, чужой вид ответа
        return False, 'ОТКАЗ: ' + bez_tajn(ii.prichina_http(e), klyuchi), 0
    if not tekst.strip():
        return False, f'ОТКАЗ: пустой ответ ({konec})', tokeny
    pometka = '\n\n[ОБРЕЗАНО по длине]' if konec == 'length' else ''
    return True, bez_tajn(tekst.strip(), klyuchi) + pometka, tokeny


# najti_imya: первое имя, которое Яндекс знает; остальные отказы — не повод менять имя
def najti_imya(imena, klyuchi):
    for imya in imena:
        vyshlo, tekst, _ = popytka(imya, [{'role': 'user', 'content': 'Ответь одним словом: да'}], klyuchi)
        if vyshlo or not any(k in tekst for k in NET_MODELI):
            return imya
    return None


# oprosit: все задачи одной модели → (раздел файла, сколько отказов)
def oprosit(nazvanie, imena, klyuchi):
    imya = najti_imya(imena, klyuchi)
    if imya is None:
        print(f'{nazvanie}: такой модели нет ({", ".join(imena)})', flush=True)
        return f'# {nazvanie}\n\nОТКАЗ: модели нет\n', 1
    chasti, otkazov = [f'# {nazvanie} — `{imya}`\n'], 0
    for podpis, soobshcheniya in zadachi():
        nachalo = time.time()
        vyshlo, tekst, tokeny = popytka(imya, soobshcheniya, klyuchi)
        otkazov += not vyshlo
        sekund = round(time.time() - nachalo)
        print(f'{nazvanie}: {podpis} — {"есть" if vyshlo else tekst}, {sekund} с, токенов {tokeny}', flush=True)
        chasti.append(f'## {podpis}\n\n*токенов {tokeny}, секунд {sekund}*\n\n{tekst}\n')
    return '\n'.join(chasti), otkazov


# pokazat: режим без сети
def pokazat():
    for podpis, s in zadachi():
        print(f'{podpis}: сообщений {len(s)}, знаков {sum(len(x["content"]) for x in s)}')
    print(f'моделей {len(MODELI)}, вызовов {len(MODELI) * len(zadachi())} и до {sum(map(len, MODELI.values()))} пробных')


def glavnoe(argi):
    try:
        zadachi()
    except OSError as e:
        print('нет файла задания:', e)
        return 2
    if '--bez-seti' in argi:
        pokazat()
        return 0
    klyuchi, _ = ii.najti_klyuchi([KLYUCH, KATALOG])
    if len(klyuchi) < 2:
        print('нет ключей в ~/.ii-komanda.env:', KLYUCH, KATALOG)
        return 2
    razdely, otkazov = [], 0
    for nazvanie, imena in MODELI.items():
        razdel, n = oprosit(nazvanie, imena, klyuchi)
        razdely.append(razdel)
        otkazov += n
        VYHOD.write_text('\n'.join(razdely), encoding='utf-8')   # после каждой модели: обрыв не съест готовое
    print(f'Готово: {VYHOD}, отказов {otkazov}')
    return 1 if otkazov else 0


if __name__ == '__main__':
    sys.exit(glavnoe(sys.argv[1:]))
