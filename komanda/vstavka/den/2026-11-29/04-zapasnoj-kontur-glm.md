Используем экономную сессию, осторожного человека. Задача одна: запасной контур на случай, когда лимит Claude кончается посреди сборки урока, — Claude Code (или ZCode) на модели GLM по подписке z.ai учителя; проверить до 27.12 (конец оплаты) и решить, продлевать ли.

Все находки — `komanda/Z-AI.md`. Факты (брифинг 29.11, BRIFING.md; README § 5 «Подписки»):
- Подписка учителя: «Developer Professional Edition», действует до 27.12.2026. Такого названия в docs.z.ai не нашли — первым делом учителю открыть в консоли z.ai страницу «My plan» (Coding Plan) и назвать тариф: Legacy V1 / V2 или новый (кредиты).
- Квота Coding Plan тратится только в поддерживаемых агентах (Claude Code, Cline, OpenCode, ZCode, Codex…), не в веб-чате. Учитель работал с GLM в веб-чате, 20:00–04:00 МСК (вне пика z.ai: пик — будни 09–13 МСК).
- Модели: GLM-5.3 и GLM-5.3-Flash (Flash расходует квоту ~втрое медленнее). В плане — MCP: Vision Understanding, Web Search, Web Reader, Zread.
- Риски: данные идут на серверы z.ai (Китай) — у нас открытые репозитории, данных учеников нет; при очень интенсивной работе бывают блокировки «за общий аккаунт» (отзыв V2EX) — не гнать без пауз.

Список агентов (docs.z.ai/devpack/tool/others, 29.11): кодинг — ZCode, Claude Code, Claude for IDE, Codex, OpenCode, Pi, Cursor, Cline, TRAE, Qoder, Droid, Kilo Code, Roo Code, Crush, Goose, Eigent; общие (поддержка «по возможности») — AutoClaw, OpenClaw, Hermes Agent, SillyTavern. Мастер настройки — npm `@z_ai/coding-helper` (Claude Code, OpenCode, Crush, Factory Droid). Кандидаты для нас: Claude Code (те же навыки и CLAUDE.md) и ZCode (просмотр страницы).

GitHub и SourceCraft (29.11): агент работает через git и `gh` на машине учителя, с его входом. У SourceCraft есть CLI `src` (sourcecraft.dev/portal/docs/ru/cli-ref/src): `src auth setup` (PAT или IAM), `src auth setup-git` (git без ручных ключей), `src clone`, `src api`, `src code` — запускает OpenCode с настройкой SourceCraft; есть «AI skills». OpenCode есть и в списке z.ai — проверить, можно ли в нём GLM по подписке и SourceCraft одновременно. Для нашего агента — навык «как работать с SourceCraft» в ii-komanda. Токены — не в репозиторий и не в чат.

Порядок:
1. Настройку взять из docs.z.ai/devpack (Claude Code или ZCode), не по памяти. Где ставить — спросить учителя (ноутбук или SCATIKWORK, WSL Ubuntu). Ключ API не писать в репозиторий и в чат.
2. Пробная задача: одна небольшая реальная задача из ii-komanda или teacher-workpad по готовому ТЗ (например, один экран урока); навыки и CLAUDE.md репозитория должны подхватиться.
3. Сравнить с тем, что делает Claude: смысл «что и зачем делает ученик», стиль кода (`tri-stilya-koda`), сколько квоты ушло (страница Usage).
4. Итог учителю: годится ли как запасной сборщик; продлевать ли 27.12 и какой тариф.

Критерий «готово»: пробная задача сделана в запасном контуре, расход квоты известен, учитель принял решение о продлении.

Модель: Claude (Sonnet) — инструкция и разбор; сам прогон — GLM у учителя.
