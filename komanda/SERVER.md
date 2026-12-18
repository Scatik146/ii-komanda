# Сервер команды (свободный компьютер, Windows 10 + WSL)

Шаг 4 решения учителя 17.11 (`komnata/2026-11-17-limit-claude.md`). Ставится в паузах уроков; урок главнее.
Инструкция — `komanda/vstavka/den/2026-11-17/03-alisa-server.md` (15 шагов).
Репозиторий публичный: **IP-адреса, имена входа и пароли сюда не пишем** — они в приватном `memory_maryam_ai`.

## Конфигурация на 06.12 (скрипт `tools/server-svodka.sh`, вывод учителя 06.12 10:16)

| что | WSL | Windows |
|---|---|---|
| система | Ubuntu 26.04.1 LTS, ядро WSL2 6.18.58.1 | Windows 10 10.0.19045 |
| процессор | Intel Core i3 540 @ 3.07 ГГц, 4 потока | то же; 2 ядра, 4 потока |
| AVX2 / AVX-512 | **нет** (grep по `/proc/cpuinfo` пуст) | — |
| ОЗУ | **1.8 ГиБ** всего, 1.4 свободно | **3.9 ГБ** |
| видеокарта | `nvidia-smi` нет | NVIDIA GeForce GT 430, драйвер 23.21.13.9135 |
| диски | `/` 1007 ГБ виртуальный, 954 свободно | C: 223 ГБ (свободно 163) — ADATA SU650 224 ГБ; D: 55 ГБ (свободно 47) — Intel SSDSC2CW060A 56 ГБ |
| программы есть | gforth 0.7.3 · SWI-Prolog 9.2.9 · Python 3.14.4 · git 2.53.0 | |
| программ нет | pip, gh, node, npm, claude, src, ollama, llama-cli, docker, torch | |

По справочникам (поиск 06.12; не запуском): **i3-540** — 2010 г., 32 нм, 2 ядра / 4 потока, 3.06 ГГц, кеш 4 МБ, расширения
только до SSE4.2 (AVX нет), DDR3 1066/1333, 2 канала, **до 16 ГБ ОЗУ** (сколько держит плата — не знаю), TDP 73 Вт.
**GT 430** — 2010 г., Fermi GF108, 96 ядер CUDA, CUDA 2.1, OpenCL 1.1, Vulkan нет, 512 МБ – 4 ГБ DDR3 по вариантам
(сколько у нас — не знаю), до 49 Вт. Для нейросетей карта бесполезна (прогноз: современные библиотеки такую CUDA не берут).
Подписи блока Windows пришли кракозябрами (кодовая страница консоли) — числа читаются; подписи восстановлены по `tools/server-svodka.sh`.
Что из этого следует для задач — `komanda/chernoviki/server-kolybel.md`.

## Что стоит (17.11: все 15 шагов пройдены)

| шаг | что | итог |
|---|---|---|
| 1–4 | Windows ≥ 2004, виртуализация, частная сеть, без сна | 22H2 (19045) · виртуализация работает (WSL2; CIM пишет False — норма) · сеть частная · сон от сети: **никогда** (`0x00000000`, вывод учителя 18.12 18:27) |
| 5–6 | WSL + Ubuntu, пользователь Linux | есть: **Ubuntu 26.04.1 LTS** (Алиса писала 22.04 — ошибка), ядро WSL2 6.18 |
| 7–8 | пакеты gforth, swi-prolog, python3, venv, git, curl (+ tree) | поставлены |
| 9 | версии | gforth 0.7.3 · SWI-Prolog 9.2.9 · Python 3.14.4 · git 2.53.0 (скрипт, 17.11) |
| 10 | `gforth -e "wordlist drop …"` → `WORDLIST ok` | **WORDLIST ok** |
| 11 | клон ii-komanda в `~/ii-komanda` | есть |
| 12 | OpenSSH-сервер Windows | встроенный сломан (sshd.exe падал с 0xC0000139) → заменён на OpenSSH_for_Windows 10.4p1 из winget (`tools/server-ssh-pochinka.ps1`), автозапуск, порт 22 только для частной сети |
| 13–14 | адрес, вход с ноутбука | адрес — в `memory_maryam_ai`; вход с ноутбука → `wsl` → `gforth 0.7.3` — **работает** (17.11) |

Вне инструкции Алиса завела `~/teacher-workpad/{templates_v6,ideas_v9,drakon,speech_9class}` и черновик ДРАКОН-листа
урока «Распознавание и синтез речи», 9 кл. (`drakon/lesson_speech_9class_draft.txt`). Это **не** клон репозитория
teacher-workpad; черновик лежит только на сервере — решение учителя, куда его перенести.

**SWI-Prolog 9.2.9 — старше 10.0.** Пока оставлен (п. 4 задания). Новее — из PPA `swi-prolog/stable`, когда понадобится.

## Как довести (два скрипта)

1. Windows, PowerShell **от имени администратора**:
   `irm https://raw.githubusercontent.com/Scatik146/ii-komanda/main/tools/server-windows.ps1 | iex`
   — показывает шаги 1–4, ставит и запускает sshd, печатает адрес (адрес — только в чат Марьям).
2. Окно Ubuntu:
   `curl -fsSL https://raw.githubusercontent.com/Scatik146/ii-komanda/main/tools/server-proverka.sh | bash`
   — доставляет пакеты, печатает версии, `WORDLIST ok`, клонирует ii-komanda.
3. С ноутбука (шаг 14): `ssh <пользователь Windows>@<адрес>` → `wsl` → `gforth --version`.

## Как войти

С ноутбука в той же домашней сети: `ssh <пользователь Windows>@<адрес сервера>`, затем `wsl`. Адрес и имя — в `memory_maryam_ai`.

## Шаги а–в (17.11) — все сделаны

Дальше — по решению учителя: зеркала SourceCraft/Китай, холодный архив (пока хватает GitHub, 17.11); закрепить адрес в роутере; проверить «Сон — Никогда».

### Как было

а) git → GitHub: **17.11** ключ ed25519 сервера добавлен в GitHub (`Server-scatikwork`, отдельный от ноутбука), `ssh -T git@github.com` — успешно; имя Serge Vesnin, почта gmail, для `~/max-class-bot*` — yandex (`~/.gitconfig-max-bot`). Алиса вне плана поставила `xclip` (безвредно). ii-komanda переведена на SSH, пробный push — **прошёл**. Шаг «а» закрыт.
б) **сделано 17.11**: `~/.ii-komanda.env` (600) перенесён `tools/server-klyuchi.sh`, ключи YANDEX_API_KEY и YANDEX_FOLDER_ID; `ii.py klyuchi` — alisa, alisa_flash, deepseek, qwen работают. venv не нужен: ii.py без пакетов.
в) **сделано 17.11** (первый прогон 22:38: 11 репозиториев, 254 МБ, без ошибок; задача Windows «ii-komanda rezerv» создана): **все** репозитории Scatik146 — полные зеркала (`git clone --mirror`) в `~/rezerv/github/`, `tools/server-rezerv.sh`; публичные — сам по API GitHub, приватные — список в `~/.ii-rezerv-privatnye` (вне репозитория); журнал `~/rezerv/zhurnal.txt`; расписание Windows 03:00 и при входе — `tools/server-rezerv-raspisanie.ps1`. Дальше по решению 13.11: зеркала SourceCraft и Китай, холодный архив.

## SourceCraft на сервере (проверка учителя 15.12 20:46)
- `~/.ssh/id_ed25519.pub` — один ключ; в `~/.ssh/config`, `~/.gitconfig*`, `~/.git-credentials` слова sourcecraft нет; переменных SourceCraft нет. Строки про `src` в присланном выводе нет — 0.
- Windows SCATIKWORK (PowerShell, учитель 15.12 20:48): `src` нет; ключей `*.pub` в `%USERPROFILE%\.ssh` нет; sourcecraft в настройках git/ssh и переменных нет.
- Windows SCATIKWORK: git для Windows нет, в хранилище паролей (`cmdkey`) записей sourcecraft/git нет (учитель 15.12 20:53). Перенос 13.11 — с ноутбука (учитель 20:54). Ключ WSL `server-scatikwork` (ed25519) — учитель добавляет в SourceCraft 15.12.
- 15.12 21:04: ключ `~/.ssh/id_ed25519_sourcecraft` (`server-scatikwork-sourcecraft`, без пароля) добавлен в профиль SourceCraft `scatik`; `ssh -T -i … ssh://ssh.sourcecraft.dev` → «Hi scatik!». Отпечаток хоста RSA SHA256:Zfz3c1H84JdmkN1PCsoz+imNCMN+TT8IBXnBpxalvpE — совпал с текстом на странице FAQ SourceCraft (sourcecraft-security). Ключ GitHub — отдельный (`id_ed25519`), решение учителя 20:57.
- 15.12 21:41: `tools/server-rezerv.sh` шлёт зеркала на SourceCraft по `~/.ii-rezerv-sourcecraft` (строка «имя адрес», вне репозитория), ключ `~/.ssh/id_ed25519_sourcecraft`, push без силы и удаления. teacher-workpad → `ssh://ssh.sourcecraft.dev/scatik146/teacher-workpad.git` — «отправлен» (прогон учителя). Адреса на сервере до этого не было нигде (grep `.bash_history`, `.git/config` — пусто, учитель 21:39).
- 15.12 22:09–22:13: в `~/.ii-rezerv-sourcecraft` 7 строк (+ ii-komanda, komi-perm-game-calendar, drakon-graf, zhivoj-konspekt, skulpt, qumir); прогон — 7 из 7 на SourceCraft (zhivoj-konspekt — после импорта, ручной push «Everything up-to-date»). Приватные — не на SourceCraft.
- 16.12 00:17: в `~/.ii-rezerv-sourcecraft` 8 строк (+ `scatik146.github.io ssh://ssh.sourcecraft.dev/scatik146/scatik146.git` — имя на SC другое: корень сайта отдаёт только репозиторий `scatik146`); прогон — 8 из 8 отправлены, сайт в корне открылся (учитель 00:19).
- 16.12 00:27: прогон — GitHub 12 из 12 обновлены, SourceCraft 8 из 8 отправлены; teacher-workpad — сайт из ветки `sajt`, учитель проверил 00:30.

## Проверка 18.12.2026, 18:27–18:29 (вывод учителя)
- Сон от сети — «никогда». WSL по команде запускается. `LastBootUpTime` — 04.12 20:37; при быстром запуске Windows выключение на ночь этим временем может не отмечаться (0, не проверено).
- Память Windows во время резерва: свободно 260 МБ из 3959. Рекомендация Claude «ZCode сюда не ставим» пробой не подтвердилась — см. следующую строку.
- **ZCode в Windows работает** (проба учителя, 18:51): задача «сумма 1…100 программой на Python, ответ в файл» — 5050, файл записан, 1 мин 20 с; Python 3.15.2. Свободная память за 13 замеров — от 277 до 609 МБ. Опыт один и маленький: глава книги (у 058 — 38 мин) и работа вместе с резервом — 0, не проверены. WSL перед пробой, «скорее всего», не выгружали (учитель 18:53): точно не известно. В 18:54 работающих дистрибутивов WSL нет, свободно 814 МБ.
- **Резерв в 03:00 идёт не каждую ночь:** за 16–18.12 в журнале есть 16.12 03:00, а 17.12 и 18.12 — нет (в 18:24 18.12 и 20:20 17.12 — похоже, при входе в Windows). Хотя бы раз в день копия была 15, 16, 17 и 18.12. Причина — сервер выключали на ночь (учитель 18.12 18:34: «Выключал сервер»). Для ночного осьминога это препятствие.
- Список зеркал SourceCraft: `drakon-graf` и `scatik146.github.io` есть.
- Автозапуск WSL после перезагрузки — 0, не проверен.
