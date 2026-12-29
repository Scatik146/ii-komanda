# 079. Рецензия ChatGPT на «Логику»: с чего начать

Книга не изменена. Всё, что здесь, - предложения.

| документ | что внутри | кому |
|---|---|---|
| [01-ZAKLYUCHENIE.md](01-ZAKLYUCHENIE.md) | вывод на страницу | автору |
| [02-RESHENIYA-AVTORA.md](02-RESHENIYA-AVTORA.md) | 14 вопросов, у каждого рекомендация и готовый текст | автору, по одному |
| [03-PRAVKI.md](03-PRAVKI.md) | готовые правки «сейчас → станет» по главам | автору, просмотреть |
| [04-FAKTY.md](04-FAKTY.md) | семь фактов | Алисе, вставить целиком |
| [05-NE-VNOSIM.md](05-NE-VNOSIM.md) | отказы с причинами, повторы, работы | для сверки |
| [otvet-chatgpt.md](otvet-chatgpt.md) | ответ оппонента дословно | для сверки |

## Порядок

1. Автор отвечает на В1-В14.
2. Алиса отвечает на семь фактов.
3. Автор говорит «согласен» на готовые правки, можно с исключениями: «согласен, кроме 12.Н2».
4. Марьям вносит: сначала правки, потом каждое решение отдельно.
5. Все проверки книги, потом чтение вслух глава за главой.
6. Отдельные задания: пересчёт П.2-П.3 (В12, 19.Р3, 19.Н2), подписи моделей поломки (20.Р3), среднее 10,1 броска в `proverka_D3.py`, задачник (В14).

## После В1 поправить и вне книги

Код не меняется, только подписи: `forto-prolog/brusentsov.md` § 6, `forto-prolog/literatura.md`, `forto-prolog/sverka-G-model.md`, `logika/svod.md`, `logika/sbor_svoda.py` (из него `svod-fp.md`), `logika/och-pravila.pl`, `logika/proverka.py`, `logika/kniga/prolog/chast2-E.pl`, `proverka_E7.py`, `proverka_G2.py`, `yadro-trit/sloj_och.py`, `yadro-trit/README.md`, `pravila/OCH-SLOVAR.md` (собирается).

## Программы

Из корня ii-komanda:

- `python3 -I komanda/zadaniya/proverki/079/pravki.py` - сверить, что все фразы ещё на месте; ничего не меняет
- `python3 -I komanda/zadaniya/proverki/079/pravki.py vnesti П Ф` - внести группы; решения - по имени: `vnesti В1`. Только после «согласен»
- `python3 -I komanda/zadaniya/proverki/079/sobrat.py` - пересобрать 02, 03, 05 и базу `verdikty.pl`
- `node komanda/zadaniya/proverki/079/voprosy.cjs <lib>` - вопросы к базе на Прологе, 7 тестов

Править вердикты - в `verdikty.py`, вопросы автору - в `resheniya.py`.
