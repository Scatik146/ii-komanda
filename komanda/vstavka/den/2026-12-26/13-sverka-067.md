# Старт: сверка ответа DeepSeek по 067б

> Включи экономную сессию и осторожного человека. Подключи memory_maryam_ai и удивление. Прочитай в ii-komanda `komanda/vstavka/den/2026-12-26/13-sverka-067.md`. Ответ DeepSeek - ниже.

**Что это:** DeepSeek в новом чате (учитель 26.12 13:45) проверяет исправления `kolybel/baza.py`, `iskat.py`, `resheniya_proverka.cjs` и пробы `baza_proverka.py`. Задание - `komanda/zadaniya/067/zadanie-glm.md`. Его прежние 18 находок сверены 26.12, повторно не разбирать: `komanda/zadaniya/proverki/067/SVODKA.md`.

**Сделать:**
1. Ответ дословно - в `komanda/zadaniya/proverki/067/deepseek-b.md`.
2. Каждую находку воспроизвести на копии, не в настоящей базе. На слово не принимать.
3. **Алиса** (учитель 13:47) придумывает 20 случаев для замка по `komanda/zadaniya/067/zadanie-alisa.md`; ответ - в `proverki/067/alisa.md`. Прогнать все программой на временной папке. Разошлось - сначала решить, кто неправ: сторож, Алиса или само правило. Её «не знаю» - вопросы к правилам.
4. Дорогое исправить, на каждое - проба в `kolybel/baza_proverka.py`; дописать `SVODKA.md`.

**Готово, когда:** `python3 -I kolybel/baza_proverka.py` и `python3 -I kolybel/iskat.py --proverit <drakon-graf>/site/experiments/prolog/lib` - код 0. Потом - `12-zamok-na-chtenie.md`.
