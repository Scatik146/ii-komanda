| № | слово | папка | слой | состав | что делает |
|---|---|---|---|---|---|
| ? 9158 | `golosRusskij` | lib/slova | нижний | — | русский голос системы или null |
| ? 9159 | `zapomnitGolos` | lib/slova | средний | 9158 | найти голос сейчас и когда система загрузит список голосов |
| ? 9160 | `dlitelnostChteniya` | lib/slova | нижний | — | сколько мс нужно, чтобы реплику успели прочитать вслух |
| ? 9161 | `zakonchit` | lib/slova | нижний | — | реплика nomer договорена — через паузу выполнить отложенное |
| ? 9162 | `proiznesti` | lib/slova | средний | 9161 | сказать текст голосом, если голос есть; конец речи — zakonchit(nomer) |
| ? 9163 | `napisat` | lib/slova | нижний | — | показать реплику в строке Говоруна и встряхнуть птицу |
| ? 9164 | `zapasnojSrok` | lib/slova | средний | 9160 | когда продолжить, если конца речи не дождались (голоса нет — время на чтение) |
| ? 9165 | `skazat` | lib/slova | верхний | 9161, 9162, 9163, 9164 | реплика Говоруна — текстом и голосом; posle — что сделать, когда договорит |
| ? 9166 | `povtorit` | lib/slova | средний | 9162 | повторить последнюю реплику голосом |
| ? 9167 | `radost` | lib/slova | нижний | — | птица подпрыгивает |
| ? 9168 | `podklyuchit` | lib/slova | верхний | 9159, 9166, 9522 | найти голос и повесить кнопку повтора |
| ? 9169 | `el` | lib/slova | нижний | — | элемент страницы по id (нет — null) |
| ? 9170 | `sozdat` | lib/slova | нижний | — | новый элемент с классом и текстом; текст 0 и '' тоже ставится |
| ? 9171 | `sohranit` | lib/slova | нижний | — | записать состояние в память браузера; памяти нет — урок идёт дальше |
| ? 9172 | `prochitat` | lib/slova | нижний | — | сохранённое состояние или null (нет, испорчено, памяти нет) |
| ? 9173 | `zagruzit` | lib/slova | средний | 9172 | новое состояние, поверх — сохранённое, если оно годится (goditsya необязательна) |
| ? 9174 | `tekushchijEkran` | lib/slova | нижний | — | id открытого экрана из состояния урока |
| ? 9175 | `pokazatOdin` | lib/slova | верхний | 9169, 9524 | показать экран id, остальные спрятать; klass — показ классом, без него — hidden |
| ? 9176 | `knopkaPechati` | lib/slova | верхний | 9169, 9522 | кнопка с данным id печатает страницу; кнопки нет — ничего |
| ? 9177 | `podklyuchitMenu` | lib/slova | нижний | — | скрытое меню Ctrl+Alt+M, если модуль меню загружен |
| ? 9178 | `narisovatKonspekt` | lib/slova | верхний | 9169 | конспект ДРАКОН-ГРАФ в элемент id, если библиотека конспекта загружена |
| ? 9179 | `zapustitPrilozhenie` | lib/slova | верхний | 9173, 9177 | шаблон запуска — загрузить → построить → кнопки → меню → показать |
| ? 9522 | `knopka` | lib/slova | средний | 9170 | кнопка с надписью и классом; щелчок — действие |
| ? 9523 | `zanovo` | lib/slova | средний | 9171 | начать с начала — новое состояние записать в память и отдать уроку |
| ? 9524 | `idEkranov` | lib/slova | нижний | — | id экранов из списка экранов урока [{id, nazvanie}] |
| ? 9525 | `knopkaDalshe` | lib/slova | верхний | 9170, 9522 | блок div.dalshe с кнопкой «Дальше»; нельзя — кнопка выключена |
| ? 9526 | `napravlenieKlavishi` | lib/slova | нижний | — | куда листать по нажатой клавише: 1 — вперёд, −1 — назад, 0 — не листать |
| ? 9527 | `spisokSlajdov` | lib/slova | нижний | — | слайды [{zagolovok}] → пункты меню [{id: номер строкой, nazvanie: «N. заголовок»}] |
| ? 9158 | `golosRusskij` | lib/slova | нижний | — | русский голос браузера или null (список голосов браузер может отдать не сразу) |
| ? 9162 | `proiznesti` | lib/slova | средний | 9158 | сказать текст русским голосом; голоса нет — false, урок идёт дальше |
| ? 10160 | `golosaZaranee` | lib/slova | нижний | — | попросить список голосов при загрузке — к первой реплике браузер его подготовит (Яндекс Браузер 29.11) |
| ? 10161 | `vstryahnut` | lib/slova | нижний | — | коротко встряхнуть элемент; анимации в браузере нет — ничего |
| ? 9528 | `napisat` | lib/slova | верхний | 9162, 9169, 10161 | реплика в элемент по id — показать, сказать, встряхнуть (kak); голоса нет — текст на экран |
| 10640 | `nachalnoe` | 7-klass/prog-vsosh-trenirovka | нижний | — | пустое состояние новой смены |
| 10641 | `sohranit` | 7-klass/prog-vsosh-trenirovka | нижний | — | состояние — в память браузера |
| 10642 | `nomer` | 7-klass/prog-vsosh-trenirovka | нижний | — | номер открытой задачи (0 — не задача) |
| 10643 | `zadacha` | 7-klass/prog-vsosh-trenirovka | нижний | — | тексты задачи по номеру |
| 10644 | `otkrytyj` | 7-klass/prog-vsosh-trenirovka | нижний | — | тест открыт ученику |
| 10645 | `vidimyeTesty` | 7-klass/prog-vsosh-trenirovka | средний | 10644 | открытые тесты задачи (у задачи 7 — все) |
| 10646 | `sostoyanieZadachi` | 7-klass/prog-vsosh-trenirovka | нижний | — | 'reshena' / 'nachata' / '' |
| 10647 | `knopkaShkaly` | 7-klass/prog-vsosh-trenirovka | средний | 10675 | кнопка перехода на экран |
| 10648 | `narisovatShkalu` | 7-klass/prog-vsosh-trenirovka | средний | 9169, 10646, 10647 | кнопки «Начало», 1…7, «Итог» |
| 10649 | `yachejka` | 7-klass/prog-vsosh-trenirovka | средний | 9170 | ячейка таблицы с текстом |
| 10650 | `poleOtveta` | 7-klass/prog-vsosh-trenirovka | средний | 10641 | поле ответа на тест i; ввод сохраняется |
| 10651 | `vVvod` | 7-klass/prog-vsosh-trenirovka | средний | 9169, 10641 | кнопка «в ввод» — ввод теста в поле запуска программы |
| 10652 | `stroka` | 7-klass/prog-vsosh-trenirovka | нижний | — | строка таблицы — ячейки по порядку |
| 10653 | `obernut` | 7-klass/prog-vsosh-trenirovka | средний | 10649 | ячейка td вокруг элемента |
| 10654 | `strokaTesta` | 7-klass/prog-vsosh-trenirovka | средний | 10649, 10650, 10651, 10652, 10653 | тест задачи 1–6 — №, ввод, ответ, «в ввод», итог |
| 10655 | `strokaVyoder` | 7-klass/prog-vsosh-trenirovka | средний | 10649, 10650, 10652, 10653 | тест задачи 7 — №, вёдра, налито, X, план, итог |
| 10656 | `zagolovki` | 7-klass/prog-vsosh-trenirovka | средний | 10649, 10652 | строка заголовков из текстов |
| 10657 | `shapkaTablicy` | 7-klass/prog-vsosh-trenirovka | средний | 10656 | строка заголовков таблицы тестов |
| 10658 | `narisovatTesty` | 7-klass/prog-vsosh-trenirovka | средний | 9169, 9170, 10645, 10654, 10655, 10657 | таблица открытых тестов задачи |
| 10659 | `hod` | 7-klass/prog-vsosh-trenirovka | нижний | — | одно переливание «ij» → новое состояние вёдер или null, если ход неверный или пустой |
| 10660 | `proveritPlan` | 7-klass/prog-vsosh-trenirovka | средний | 10659 | план переливаний → {verno, tekst} |
| 10661 | `proveritOdin` | 7-klass/prog-vsosh-trenirovka | средний | 10660 | ответ на тест i → {verno, tekst} |
| 10662 | `pokazatItog` | 7-klass/prog-vsosh-trenirovka | средний | 9169 | итог в ячейку теста |
| 10663 | `otmetitProverku` | 7-klass/prog-vsosh-trenirovka | средний | 10670 | проверка была — разбор доступен |
| 10664 | `proveritOtvety` | 7-klass/prog-vsosh-trenirovka | средний | 9169, 10641, 10642, 10645, 10648, 10661, 10662, 10663 | все ответы задачи — итог по строкам и общий |
| 10665 | `napisatVyvod` | 7-klass/prog-vsosh-trenirovka | средний | 9169, 9170 | результат запуска — в окно вывода |
| 10666 | `zapustitRuchnoj` | 7-klass/prog-vsosh-trenirovka | средний | 9169, 10665 | запуск кода на вводе из поля |
| 10667 | `opisanieTesta` | 7-klass/prog-vsosh-trenirovka | нижний | — | что показать о тесте i в итоге прогона |
| 10668 | `progonTestov` | 7-klass/prog-vsosh-trenirovka | средний | 9169, 9170, 10642, 10667, 10669, 10699 | программа на всех тестах задачи — по строке на тест |
| 10669 | `zavershitProgon` | 7-klass/prog-vsosh-trenirovka | средний | 9169, 9170, 10641, 10648, 10663, 10699 | итог прогона — запомнить и показать |
| 10670 | `obnovitRazbor` | 7-klass/prog-vsosh-trenirovka | средний | 9169 | кнопка разбора — доступна после первой проверки |
| 10671 | `pokazatRazbor` | 7-klass/prog-vsosh-trenirovka | средний | 9169, 10642, 10643 | текст разбора под программой |
| 10672 | `otkrytZadachu` | 7-klass/prog-vsosh-trenirovka | средний | 9169, 10643, 10645, 10658, 10670, 10699 | заполнить экран задачи n |
| 10673 | `tablicaItoga` | 7-klass/prog-vsosh-trenirovka | средний | 9169, 9170, 10643, 10649, 10652, 10656 | строка на задачу — ответы и прогон |
| 10674 | `pokazat` | 7-klass/prog-vsosh-trenirovka | средний | 10642, 10648, 10672, 10673 | показать экран из S.ekran |
| 10675 | `perejti` | 7-klass/prog-vsosh-trenirovka | средний | 10641, 10674 | на экран (zastavka, z1…z7, itog) |
| 10676 | `zapomnitPole` | 7-klass/prog-vsosh-trenirovka | средний | 9169, 10641, 10642 | поле редактора — в состояние при каждом вводе |
| 10677 | `klavishiRedaktora` | 7-klass/prog-vsosh-trenirovka | средний | 10666 | Tab — 4 пробела, Ctrl+Enter — запуск |
| 10678 | `novayaSmena` | 7-klass/prog-vsosh-trenirovka | средний | 10640, 10674 | всё с начала |
| 10679 | `knopki` | 7-klass/prog-vsosh-trenirovka | верхний | 9169, 9523, 10664, 10666, 10668, 10671, 10675, 10676, 10677, 10678 | обработчики кнопок и полей |
| 10680 | `razborDostupen` | 7-klass/prog-vsosh-trenirovka | нижний | — | пропущенная через меню задача — разбор открыт |
| 10681 | `tekushchij` | 7-klass/prog-vsosh-trenirovka | нижний | — | открытый экран — для меню |
| 10682 | `gotov` | 7-klass/prog-vsosh-trenirovka | нижний | — | задача уже проверялась — для меню |
| 10683 | `menu` | 7-klass/prog-vsosh-trenirovka | верхний | 10643, 10675, 10680, 10681, 10682 | скрытое меню Ctrl+Alt+M — все экраны |
| 10684 | `nachat` | 7-klass/prog-vsosh-trenirovka | верхний | 10674 | состояние из памяти — показать экран |
| 10685 | `stroki` | 7-klass/prog-vsosh-trenirovka | нижний | — | ввод теста → список строк, которые по очереди отдаст input() |
| 10686 | `sleduyushchaya` | 7-klass/prog-vsosh-trenirovka | нижний | — | следующая строка ввода (кончились — пустая) |
| 10687 | `chitatel` | 7-klass/prog-vsosh-trenirovka | средний | 10686 | функция для input() — отдаёт строки по одной |
| 10688 | `modul` | 7-klass/prog-vsosh-trenirovka | нижний | — | файл стандартной библиотеки Skulpt |
| 10689 | `nastroit` | 7-klass/prog-vsosh-trenirovka | средний | 10685, 10687, 10688 | Skulpt — вывод в список, ввод из теста, предел времени |
| 10690 | `ponyatnayaOshibka` | 7-klass/prog-vsosh-trenirovka | нижний | — | текст ошибки Skulpt → строка для ученика |
| 10691 | `bezOshibki` | 7-klass/prog-vsosh-trenirovka | нижний | — | программа закончилась без ошибки |
| 10692 | `rezultat` | 7-klass/prog-vsosh-trenirovka | нижний | — | что программа вывела, ошибка и время |
| 10693 | `zapustit` | 7-klass/prog-vsosh-trenirovka | средний | 10689, 10690, 10691, 10692 | выполнить код с вводом → Promise результата |
| 10694 | `nePusto` | 7-klass/prog-vsosh-trenirovka | нижний | — | непустая строка |
| 10695 | `slova` | 7-klass/prog-vsosh-trenirovka | средний | 10694 | текст → слова через пробелы и переводы строк |
| 10696 | `sovpalo` | 7-klass/prog-vsosh-trenirovka | средний | 10695 | вывод совпал с ответом (лишние пробелы и пустые строки не важны) |
| 10697 | `uchest` | 7-klass/prog-vsosh-trenirovka | средний | 10696 | итог теста — в прогон, сообщить, перейти к следующему |
| 10698 | `sleduyushchijTest` | 7-klass/prog-vsosh-trenirovka | средний | 10693, 10697 | запустить очередной тест; тестов нет — Promise числа верных |
| 10699 | `progon` | 7-klass/prog-vsosh-trenirovka | средний | 10698 | прогнать код на тестах по очереди → Promise числа верных |
| 10700 | `stroka` | 7-klass/prog-vsosh-trenirovka | верхний | 9170 | строка таблицы из текстов ячеек; последняя — пустая графа ответа |
| 10701 | `vse` | 7-klass/prog-vsosh-trenirovka | нижний | — | любой тест годится (задача 7) |
| 10702 | `otkrytyj` | 7-klass/prog-vsosh-trenirovka | нижний | — | тест открыт ученику |
| 10703 | `tablicaTestov` | 7-klass/prog-vsosh-trenirovka | средний | 9170, 10644, 10652 | открытые тесты задачи n |
| 10704 | `blokZadachi` | 7-klass/prog-vsosh-trenirovka | средний | 9170 | заголовок и HTML-текст в одном блоке |
| 10705 | `postroit` | 7-klass/prog-vsosh-trenirovka | верхний | 9169, 10703, 10704 | условия и разборы всех задач |
| 10706 | `galochka` | 7-klass/prog-vsosh-trenirovka | верхний | 9169 | флажок прячет или показывает свой раздел |

Копии общих слов в уроках (атомов не дают): 0 — 
