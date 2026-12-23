% Дерево задач — факты (шаг 1, 26.11; источник — shag-0.md, сверен учителем 26.11; обновлено 18.12, учитель 21:26: «Факты верны»;
% 23.12 — узлы kniga_logika, derevo_zadach, derevo_urokov, pravila_och по komanda/SOSTOYANIE.md, учитель ещё не сверял).
% Схема (по-графовски: факт — подписанная связь):
%   узел(Ид, Родитель, Статус)    — связь Ид -> Родитель: «родитель»; корень — атом корень
%   название(Ид, Текст)           — как называем
%   остановились(Ид, Текст)       — один на узел: дата и что
%   не_закрыто(Ид, Текст)         — ноль или несколько на узел
%   источник(Ид, github(Путь) | sourcecraft(Путь)) — только у репозиториев
%   пометка(Ид, Текст)            — принципы, не узлы
%   опирается(Ид, НаЧто)          — зависимость, не родитель (на странице — пунктир)
% Правило (учитель 18.12 21:30): в дереве — все идеи, которые решено делать, даже замороженные.
% Проверки — proverka.pl.

:- encoding(utf8).
:- discontiguous узел/3, название/2, остановились/2, не_закрыто/2, источник/2, пометка/2, опирается/2.

статус(работает_у_нас).
статус(в_работе).
статус(заморожено).
статус(идея).
статус(завершено).

% ---------- 1. ii-komanda ----------
узел(ii_komanda, корень, работает_у_нас).
название(ii_komanda, 'ii-komanda — команда ИИ учителя').
источник(ii_komanda, github('Scatik146/ii-komanda')).
остановились(ii_komanda, '18.12: блок удивления, этапы 0–2 приняты').
не_закрыто(ii_komanda, 'README § 5: открытые вопросы').
не_закрыто(ii_komanda, '11 веток кроме main (новые: navyki-posle-migracii, perenumeraciya-A, perenumeraciya-A-3 и 8 старых)').
пометка(ii_komanda, 'Принцип команды: на каждом этапе — ИИ из трёх стран (США, Россия, Китай), если возможно: гибкость, выживаемость, три взгляда на мир.').

узел(ii_py, ii_komanda, заморожено).
название(ii_py, 'ii.py — конвейер урока').
остановились(ii_py, '29.11: в архиве, без нового решения учителя не брать').
не_закрыто(ii_py, 'klyuchi на ноутбуке').
не_закрыто(ii_py, 'команды sborka, vernut, vydacha').

узел(scatikwork, ii_komanda, работает_у_нас).
название(scatikwork, 'Сервер SCATIKWORK').
остановились(scatikwork, '18.12: опись Windows и Ubuntu принята; ZCode прошёл пробу; зеркала в 03:00').
не_закрыто(scatikwork, 'стать домом дерева задач').

узел(slovar_forto_prologa, ii_komanda, в_работе).
название(slovar_forto_prologa, 'Словарь Форто-Пролога (slovar/, lib/slova)').
остановились(slovar_forto_prologa, '18.12: кандидаты из урока 14 ИИИБ 7 кл.').
не_закрыто(slovar_forto_prologa, 'slovar-iz-koda.py не читает код в HTML').

узел(yadro_trit, ii_komanda, в_работе).
название(yadro_trit, 'Ядро трит').
остановились(yadro_trit, '06.12: сверено с Прологом на сервере — да').
не_закрыто(yadro_trit, 'этапы после ревизора').

узел(revizor, yadro_trit, работает_у_нас).
название(revizor, 'Ревизор навыков и памяти').
остановились(revizor, '25.11: отчёт').
не_закрыто(revizor, 'карточку ОЧ не трогать до ≈ 23.12').

узел(kniga_logika, ii_komanda, в_работе).
название(kniga_logika, 'Логика (книга, ч. 2)').
остановились(kniga_logika, '23.12: ч. 1 смягчена (175 правок), ч. 2 вычитана 22.12; листок Е.8 принят').
не_закрыто(kniga_logika, 'учитель перечитывает книгу').
не_закрыто(kniga_logika, 'шапки «Черновик» в ч. 1 — вопрос учителю').
не_закрыто(kniga_logika, 'задание рецензентам — по слову учителя').
не_закрыто(kniga_logika, 'Д.1 примеры').
не_закрыто(kniga_logika, 'четыре страницы отстали от текста').
не_закрыто(kniga_logika, 'сверка названий с Поляковым').

узел(komnata, ii_komanda, работает_у_нас).
название(komnata, 'Комната переговоров').
остановились(komnata, '12.12: последняя комната закрыта').

узел(brifing, ii_komanda, работает_у_нас).
название(brifing, 'Брифинг').
остановились(brifing, '18.12: брифинг пройден').

узел(algoritm_urokov_v9, ii_komanda, работает_у_нас).
название(algoritm_urokov_v9, 'Алгоритм уроков v9').
остановились(algoritm_urokov_v9, 'работает').

узел(derevo_zadach, ii_komanda, в_работе).
название(derevo_zadach, 'Дерево задач').
остановились(derevo_zadach, '23.12: шаг 3 — страница принята учителем; место — GitHub Pages ii-komanda').
не_закрыто(derevo_zadach, 'включить Pages у ii-komanda (учитель) и проверить адрес').
не_закрыто(derevo_zadach, 'обновление по расписанию на сервере').

узел(avtomatizaciya_dz, ii_komanda, идея).
название(avtomatizaciya_dz, 'Автоматизация ДЗ').
остановились(avtomatizaciya_dz, 'ждёт схему (задание 003)').

узел(pravila_och, ii_komanda, в_работе).
название(pravila_och, 'Правила ОЧ: карточка и испытание').
остановились(pravila_och, '23.12: форма сверена с правилами Е.2–Е.7; срок облегчённого режима вышел').
не_закрыто(pravila_och, 'решить: продлевать облегчённый режим журнала или менять').
не_закрыто(pravila_och, '20.12: второй слепой суд').

узел(sloj_och, yadro_trit, идея).
название(sloj_och, 'Слой ОЧ в ядре').
остановились(sloj_och, 'ждёт конца испытания карточки ОЧ').
не_закрыто(sloj_och, 'после испытания (≈ 23.12)').

% ---------- Связи «опирается» (решение учителя 26.11 20:33) ----------
опирается(derevo_zadach, yadro_trit).     % трит «проверено», шаг 2
опирается(derevo_zadach, drakon_graf).    % стенд swipl-wasm
опирается(yadro_trit, kniga_logika).      % эталон bazis.pl
опирается(yadro_trit, drakon_graf).       % prolog-vektory.cjs на swipl-wasm
опирается(pravila_och, kniga_logika).     % листок Е.8
опирается(sloj_och, pravila_och).

% ---------- 2. teacher-workpad ----------
узел(teacher_workpad, корень, работает_у_нас).
название(teacher_workpad, 'teacher-workpad — сайт уроков').
источник(teacher_workpad, github('Scatik146/teacher-workpad')).
остановились(teacher_workpad, '18.12: урок 14 ИИИБ 7 кл. (OSINT) в каталоге').
не_закрыто(teacher_workpad, '17 веток кроме main и sajt').
не_закрыто(teacher_workpad, 'хвосты 16.11: фото слайдов, «Дело № 6-ИИ», программа 10 кл.').
не_закрыто(teacher_workpad, 'MathJax офлайн').

узел(kurs_ii_ib, teacher_workpad, в_работе).
название(kurs_ii_ib, 'Курс «ИИ и ИБ» (1–11 кл.)').
остановились(kurs_ii_ib, '18.12: урок 14 7 кл. принят').
не_закрыто(kurs_ii_ib, 'разбор уроков 23–26.11').
не_закрыто(kurs_ii_ib, 'урок 15 7 кл. — к 25.12').

узел(drakon_shemy, teacher_workpad, работает_у_нас).
название(drakon_shemy, 'Дракон-схемы на сайте (обёртка 1.4, запись 1.2)').
остановились(drakon_shemy, 'работает').
не_закрыто(drakon_shemy, 'ограды «дракон» (README § 5 п. 6)').

% ---------- 3. drakon-graf ----------
узел(drakon_graf, корень, работает_у_нас).
название(drakon_graf, 'ДРАКОН-ГРАФ').
источник(drakon_graf, github('Scatik146/drakon-graf')).
остановились(drakon_graf, '16.12: сайт и копия SourceCraft на общем скрипте').
не_закрыто(drakon_graf, '5 веток: startovaya-stranica, deps-fetch, stage3, sostoyanie-14-11-vecher, ochistka-docs-komanda').
не_закрыто(drakon_graf, 'план выпуска — зимние каникулы; база примеров').

узел(zhivoj_konspekt, drakon_graf, в_работе).
название(zhivoj_konspekt, 'Живой конспект (родился из drakon-graf 14.11; пока только документы)').
источник(zhivoj_konspekt, github('Scatik146/zhivoj-konspekt')).
остановились(zhivoj_konspekt, 'пункт «а» готов').
не_закрыто(zhivoj_konspekt, '«б» ipaddress (DeepSeek)').
не_закрыто(zhivoj_konspekt, '«в» проверка на ЕГЭ').

узел(skulpt, zhivoj_konspekt, в_работе).
название(skulpt, 'skulpt (форк)').
источник(skulpt, github('Scatik146/skulpt')).
остановились(skulpt, '14.11: ветка zhivoj-konspekt, printLastExpr; 15.12: сверен с оригиналом').

узел(qumir, zhivoj_konspekt, заморожено).
название(qumir, 'qumir (форк, страховка)').
источник(qumir, github('Scatik146/qumir')).
остановились(qumir, '15.12: догнан до оригинала, своих правок нет').
не_закрыто(qumir, 'импорт .fil').
не_закрыто(qumir, 'письмо авторам — «когда дойдем» (учитель 05.12)').

% ---------- 4–8. остальные репозитории ----------
узел(komi_perm_game_calendar, корень, работает_у_нас).
название(komi_perm_game_calendar, 'Коми-пермяцкий игровой календарь').
источник(komi_perm_game_calendar, github('Scatik146/komi-perm-game-calendar')).
остановились(komi_perm_game_calendar, '16.12: ветка sajt для SourceCraft').
не_закрыто(komi_perm_game_calendar, 'шаг 5 РПЦ').
не_закрыто(komi_perm_game_calendar, 'методика зманим — отложена учителем 05.12').
не_закрыто(komi_perm_game_calendar, '30 веток кроме main и sajt').

узел(memory_maryam_ai, корень, работает_у_нас).
название(memory_maryam_ai, 'memory_maryam_ai — резерв ii-komanda').
источник(memory_maryam_ai, github('Scatik146/memory_maryam_ai')).
остановились(memory_maryam_ai, '18.12: навыки обновлены').
не_закрыто(memory_maryam_ai, 'ветка navyki-posle-migracii').

узел(info10_class, корень, заморожено).
название(info10_class, 'info10-class — информатика 10 кл.: учить работать с GitHub (накрыт курсом ИИ 1–11 кл.)').
источник(info10_class, github('Scatik146/info10-class')).
остановились(info10_class, '16.10: уроки проведены').
не_закрыто(info10_class, 'задача #13 «Код Хаффмана»').
не_закрыто(info10_class, 'ветки учеников').

узел(max_class_bot, корень, работает_у_нас).
название(max_class_bot, 'max-class-bot — чат-бот классного руководителя в MAX (очень важен)').
источник(max_class_bot, sourcecraft('max-class-bot')).   % точный адрес на sourcecraft.dev — уточнить
источник(max_class_bot, github('Scatik146/max-class-bot')).   % пуст
остановились(max_class_bot, '26.11: бот запущен, но только шаблон; стоит').
не_закрыто(max_class_bot, 'учитель не может за него взяться').
не_закрыто(max_class_bot, 'код в SourceCraft и в Yandex Cloud, репозиторий GitHub пуст').

узел(drawman, корень, заморожено).
название(drawman, 'drawman — «Чертежник на Пайтоне»').
источник(drawman, github('Scatik146/drawman')).
остановились(drawman, '2017').

% новые узлы 18.12
узел(forto_prolog, ii_komanda, в_работе).
название(forto_prolog, 'Форто-Пролог: модель языка').
остановились(forto_prolog, '19.11: решения Р1–Р75 внесены, черновик').
не_закрыто(forto_prolog, 'внести Р76–Р82').
не_закрыто(forto_prolog, 'сверить с логикой и ядром трит — не раньше 26.12').

узел(ksandra, ii_komanda, в_работе).
название(ksandra, 'Ксандра — ассистент на Форто-Прологе').
остановились(ksandra, '06.12: имя, место и три практики характера записаны').

узел(kolybel, ksandra, в_работе).
название(kolybel, 'Колыбель — дом Ксандры на SCATIKWORK').
остановились(kolybel, '06.12: первый шаг — доска и один осьминог').
не_закрыто(kolybel, 'автозапуск WSL не проверен').
опирается(kolybel, scatikwork).

узел(doska, kolybel, в_работе).
название(doska, 'Доска (kolybel/doska.pl)').
остановились(doska, '06.12: ядро принято, 26 из 26; 18.12: правило «показать» принято').
не_закрыто(doska, 'код и тест «показать» и тест на повтор Id — перед вторым осьминогом').

узел(osminogi, kolybel, идея).
название(osminogi, 'Осьминоги — помощники у доски').
остановились(osminogi, '18.12: отложены до блока удивления').
не_закрыто(osminogi, 'кто первый — не решено').
опирается(osminogi, doska).

узел(blok_udivleniya, ii_komanda, в_работе).
название(blok_udivleniya, 'Блок удивления').
остановились(blok_udivleniya, '18.12: этапы 0–2 приняты').
не_закрыто(blok_udivleniya, 'этап 3: нужно ≈ 20 прогнозов').

узел(kontur_glm, ii_komanda, в_работе).
название(kontur_glm, 'Запасной контур: GLM в ZCode').
остановились(kontur_glm, '18.12: проба 058 — 3 ошибки из 3').
не_закрыто(kontur_glm, 'автопродление подписки — проверить до 25.12').

узел(startovaya, корень, работает_у_нас).
название(startovaya, 'scatik146.github.io — стартовая страница').
источник(startovaya, github('Scatik146/scatik146.github.io')).
остановились(startovaya, '16.12: кнопки стендов').
не_закрыто(startovaya, 'стенды Forth и Prolog: включить кнопки, когда будут готовы').

узел(stend_python, teacher_workpad, работает_у_нас).
название(stend_python, 'Стенд «Python в браузере»').
остановились(stend_python, '24.11: запуск и input, вывод текстом').
опирается(stend_python, skulpt).

узел(mir_knigi, komi_perm_game_calendar, в_работе).
название(mir_knigi, 'Мир книги').
остановились(mir_knigi, '12.12: грех и добро, финальный суд, манифест родов').
не_закрыто(mir_knigi, 'вопросы о грехе (dusha.md § 4в.6)').
не_закрыто(mir_knigi, 'заветы с ангелами, джиннами и людьми — отдельный чат').

% принятые идеи, в том числе замороженные (учитель 18.12 21:30)

узел(xeon, scatikwork, в_работе).
название(xeon, 'Новый сервер SCATIKSERVER (Xeon)').
остановились(xeon, '20.12: куплен, приёмка идёт — komanda/SERVER.md').
не_закрыто(xeon, 'блок питания; удалённый стол, BIOS, загрузка без монитора, перенос резерва').

узел(holodnaya_kopiya, scatikwork, в_работе).
название(holodnaya_kopiya, 'Холодная копия репозиториев').
остановились(holodnaya_kopiya, '18.12: «да» учителя, скрипт готов').
не_закрыто(holodnaya_kopiya, 'первый запуск на сервере').
не_закрыто(holodnaya_kopiya, 'флешка').

узел(utrennij_otchet, scatikwork, идея).
название(utrennij_otchet, 'Утренний отчёт сервера').
остановились(utrennij_otchet, '29.11: решено делать после дерева задач').
опирается(utrennij_otchet, derevo_zadach).

узел(son, kolybel, заморожено).
название(son, '«Сон» — память в весах маленькой модели').
остановились(son, '18.12: отложен до нового сервера').
опирается(son, xeon).

узел(angel, kolybel, заморожено).
название(angel, '«Ангел пробуждения» — проверка «я ли это»').
остановились(angel, '18.12: отложен до нового сервера').
опирается(angel, xeon).

узел(ii_py_perehod, ii_py, заморожено).
название(ii_py_perehod, 'ii.py → Форто-Пролог: карта перехода').
остановились(ii_py_perehod, '29.11: в архиве').

узел(ii_py_noch, ii_py, заморожено).
название(ii_py_noch, 'ii.py 0.3 — ночной цикл сборки').
остановились(ii_py_noch, '29.11: в архиве').

узел(cena_oshibki, pravila_och, в_работе).
название(cena_oshibki, 'Цена ошибки').
остановились(cena_oshibki, '18.12: шестая ячейка журнала 045').
не_закрыто(cena_oshibki, 'забывание по весу: дешёвое в архив первым').

узел(dnevnik, pravila_och, работает_у_нас).
название(dnevnik, 'Дневник рассуждений: строка «Почему»').
остановились(dnevnik, '18.12: введён').

узел(karkasy, algoritm_urokov_v9, в_работе).
название(karkasy, 'Каркасы типов уроков').
остановились(karkasy, '18.12: таблица типов готова').
не_закрыто(karkasy, 'учитель выбирает первый каркас').
не_закрыто(karkasy, 'код слова в lib/slova').
опирается(karkasy, slovar_forto_prologa).

узел(shapka_uroka, teacher_workpad, в_работе).
название(shapka_uroka, 'Шапка урока и паспорт класса').
остановились(shapka_uroka, '23.11: форма шапки сделана; 29.11: паспорт класса — в плане').
не_закрыто(shapka_uroka, 'список настроек паспорта класса').

узел(python_9kl, teacher_workpad, идея).
название(python_9kl, 'Урок Python 9 кл.: спектрограмма своего аудио').
остановились(python_9kl, '05.12: решено, после Нового года').

узел(ikony, drakon_shemy, идея).
название(ikony, 'Недостающие иконы в записи схем (чаты А, Б, В)').
остановились(ikony, '14.11: записано').

узел(graf_sajt, drakon_graf, идея).
название(graf_sajt, 'Сайт ДРАКОН-ГРАФ: справочник, «конспект с ИИ», разработчикам').
остановились(graf_sajt, '05.12: в плане выпуска, зимние каникулы').

узел(graf_uchebniki, drakon_graf, идея).
название(graf_uchebniki, 'Мини-учебники на ДРАКОН-ГРАФе').
остановились(graf_uchebniki, '05.12: в плане выпуска, зимние каникулы').

узел(graf_v_konspekt, zhivoj_konspekt, идея).
название(graf_v_konspekt, 'Генератор ДРАКОН-ГРАФ в «Живом конспекте»').
остановились(graf_v_konspekt, '05.12: в плане выпуска, зимние каникулы').
опирается(graf_v_konspekt, drakon_graf).

узел(python_drakon, zhivoj_konspekt, идея).
название(python_drakon, 'Python ↔ ДРАКОН').
остановились(python_drakon, '13.11: главная подветка ДРАКОНа в редакторе').
опирается(python_drakon, drakon_shemy).

узел(derevo_urokov, teacher_workpad, в_работе).
название(derevo_urokov, 'Уроки: предмет → класс → урок (поддерево teacher-workpad)').
остановились(derevo_urokov, '23.12: ветка уроков на странице дерева, принята').
опирается(derevo_urokov, derevo_zadach).   % уроки сюда не переписывать: ветку достраивает программа
