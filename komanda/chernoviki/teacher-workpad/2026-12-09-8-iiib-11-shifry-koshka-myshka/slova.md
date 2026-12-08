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
| ? 9523 | `zanovo` | lib/slova | верхний | 9171 | начать с начала — новое состояние записать в память и отдать уроку |
| ? 9524 | `idEkranov` | lib/slova | нижний | — | id экранов из списка экранов урока [{id, nazvanie}] |
| ? 9525 | `knopkaDalshe` | lib/slova | верхний | 9170, 9522 | блок div.dalshe с кнопкой «Дальше»; нельзя — кнопка выключена |
| ? 9526 | `napravlenieKlavishi` | lib/slova | нижний | — | куда листать по нажатой клавише: 1 — вперёд, −1 — назад, 0 — не листать |
| ? 9527 | `spisokSlajdov` | lib/slova | нижний | — | слайды [{zagolovok}] → пункты меню [{id: номер строкой, nazvanie: «N. заголовок»}] |
| ? 9158 | `golosRusskij` | lib/slova | нижний | — | русский голос браузера или null (список голосов браузер может отдать не сразу) |
| ? 9162 | `proiznesti` | lib/slova | средний | 9158 | сказать текст русским голосом; голоса нет — false, урок идёт дальше |
| ? 10160 | `golosaZaranee` | lib/slova | нижний | — | попросить список голосов при загрузке — к первой реплике браузер его подготовит (Яндекс Браузер 29.11) |
| ? 10161 | `vstryahnut` | lib/slova | нижний | — | коротко встряхнуть элемент; анимации в браузере нет — ничего |
| = 9528 | `napisat` | lib/slova | верхний | 9162, 9169, 10161 | реплика в элемент по id — показать, сказать, встряхнуть (kak); голоса нет — текст на экран |
| 11303 | `svg` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | новый элемент SVG с атрибутами |
| 11304 | `tekstSvg` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11303 | надпись SVG |
| 11305 | `sluchajnoe` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | следующее число 0…n-1 из зерна R (одна и та же карта на каждом запуске) |
| 11306 | `segodnya` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | дата 'ГГГГ-ММ-ДД' по часам компьютера |
| 11307 | `sosedi` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | непосещённые соседи клетки |
| 11308 | `prohody` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11305, 11307 | проходы лабиринта обходом в глубину (ключ 'x,y/x,y') |
| 11309 | `stenyKletki` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | стена справа и стена снизу клетки (x, y), если там нет прохода |
| 11310 | `steny` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11309 | стены между клетками без прохода, плюс внешняя рамка |
| 11311 | `vzlomat` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 11320 | касание — начать взлом свободного терминала |
| 11312 | `pokazatKod` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | взлом кончился — логин и пароль текущей минуты |
| 11313 | `zablokirovat` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | код спрятан; терминал закрыт до новой минуты (новый пароль) |
| 11314 | `shagTerminala` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11312, 11313 | смена состояния по времени |
| 11315 | `risovatSteny` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11303 | стены лабиринта |
| 11316 | `nadpisTerminala` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | номер, «…» при взломе, секунды при блокировке |
| 11317 | `risovatTerminal` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11303, 11304, 11311, 11316 | квадрат терминала, касание — взлом |
| 11318 | `risovatKartochku` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11303, 11304 | адрес, логин, пароль — крупно рядом с терминалом |
| 11319 | `risovatKota` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11303 | глаза Кошки |
| 11320 | `narisovat` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 11315, 11317, 11318, 11319 | вся карта заново (карточки — поверх всего) |
| 11321 | `formatMinut` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | мс → 'ММ:СС' |
| 11322 | `pokazatTajmer` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 11321 | сколько осталось работать в приложении |
| 11323 | `pauzaUroka` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | остановить или продолжить таймер |
| 11324 | `pokazatAvariyu` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 11306 | аварийный вход на случай, если часы ноутбука сильно расходятся с доской |
| 11325 | `shagKota` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 11305 | Кошка бродит по лабиринту и бормочет |
| 11326 | `takt` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11314, 11320, 11322 | раз в четверть секунды — состояния терминалов, таймер, рисунок |
| 11327 | `zapustit` | 8-klass/iiib-11-shifry-koshka-myshka | верхний | 9169, 11308, 11310, 11323, 11324, 11325, 11326 | построить карту, кнопки, часы |
| 11328 | `stroka` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | строка таблицы из ячеек |
| 11329 | `punkt` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | пункт списка |
| 11330 | `imenaInstrumentov` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | имена инструментов через запятую |
| 11331 | `zapolnitUzly` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 11328, 11330 | таблица узлов |
| 11332 | `zapolnitBazu` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169 | секунды Кошки на слой |
| 11333 | `zapolnitKoncovki` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 11328 | концовки и пороги следов |
| 11334 | `zapolnitOtvety` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 11328 | ответы мастерской и записок Кошки |
| 11335 | `zapustit` | 8-klass/iiib-11-shifry-koshka-myshka | верхний | 9169, 11329, 11331, 11332, 11333, 11334 | заполнить конспект |
| 11336 | `novoeSostoyanie` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | состояние новой смены |
| 11337 | `segodnya` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | дата 'ГГГГ-ММ-ДД' по часам ноутбука |
| 11338 | `podstavit` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | строка с {i} и {n} |
| 11339 | `vyvesti` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 9170 | строка в терминал (klass: 'vvod', 'kot-replika', 'zhelt', 'sin', 'err') |
| 11340 | `sprosit` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169 | перевести строку ввода в режим вопроса (логин, пароль) |
| 11341 | `nomerPoIp` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | номер терминала из адреса 10.13.0.N (1–12; иначе 0) |
| 11342 | `ostavlennyeChasti` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | части настоящего сообщения, которые ученик оставил |
| 11343 | `soobshchenieUzla` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11342 | что отправляем на этом узле (на узле 5 — оставленные части) |
| 11344 | `raznyhInstrumentov` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | сколько разных инструментов в слотах |
| 11345 | `oshibkaSlotov` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | что не так в машинке ('' — всё в порядке) |
| 11346 | `polozhit` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9171, 11338, 11339 | инструмент в первый свободный слот (нет места — сказать) |
| 11347 | `sdvinutSlot` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9171 | поменять слот i с соседом (shag = -1 или 1) |
| 11348 | `poleKlyucha` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9170, 9171, 11356 | поле ввода ключа слота (izmenit(znachenie) — записать) |
| 11349 | `imenaVarianty` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | [id, подпись] для списка ключей |
| 11350 | `polyaKlyuchej` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9170, 11348, 11349, 11351 | поля ключей для одного слота |
| 11351 | `polyaTablicy` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11348, 11349 | три ключа таблицы и ширина |
| 11352 | `kartochkaSlota` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9170, 11347, 11350 | слот с инструментом, ключами и кнопками |
| 11353 | `knopkaInstrumenta` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11346 | кнопка «+ инструмент» или ничего, если он не выучен |
| 11354 | `pokazatPaletu` | 8-klass/iiib-11-shifry-koshka-myshka | верхний | 9169, 11353 | кнопки выученных инструментов |
| 11355 | `pokazatSloty` | 8-klass/iiib-11-shifry-koshka-myshka | верхний | 9169, 9170, 11352 | открытые и закрытые слоты |
| 11356 | `pokazatProsmotr` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 9170, 11343, 11345 | сообщение → после каждого слоя → что уйдёт в канал |
| 11357 | `pokazatChasti` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 9170, 11358 | галочки частей настоящего сообщения |
| 11358 | `galochkaChasti` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9170, 9171, 11356 | одна часть сообщения (нужные — без снятия) |
| 11359 | `novyjInstrument` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | первый невыученный инструмент узла ('' — все выучены) |
| 11360 | `tablicaHtml` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9170, 11328 | таблица знаков (массив строк) → <table> |
| 11361 | `slovarHtml` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9170 | пары «что → чем» в одну таблицу |
| 11362 | `knigaPary` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | пары «слово — слово книги бункера» |
| 11363 | `primerTablicy` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9170, 11360 | пример таблицы «по кольцу → по столбцам» |
| 11364 | `primerZadaniya` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9170, 11361, 11362, 11363 | что показать к заданию (таблица, словарь, книга, шифровка) |
| 11365 | `pokazatMasterskuyu` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 9170, 9171, 11359, 11364, 11366, 11394 | карточка нового инструмента с заданием; работа закрыта, пока не решено |
| 11366 | `poleOtveta` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9170, 11367 | поле, кнопка «Проверить», отклик; верно — gotovo() |
| 11367 | `podskazkaOtveta` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | после двух ошибок — первые буквы ответа |
| 11368 | `komandaTelnet` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11339, 11340, 11341 | подключиться без защиты (только узел 1) |
| 11369 | `razobratSsh` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11341 | 'lis4@10.13.0.7' → { login, n } (n = 0 — адрес неверный) |
| 11370 | `nachatSsh` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11339, 11340, 11369 | спросить пароль для ssh (cel — 'sv' связь или 'klyuch' второй канал) |
| 11371 | `komandaKey` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9171, 11339, 11370, 11392 | как ключи поедут к адресату |
| 11372 | `komandaStatus` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11339 | задача узла |
| 11373 | `vypolnit` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11328, 11339, 11368, 11371, 11372, 11381 | разобрать и выполнить команду |
| 11374 | `prinyatParol` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9171, 11306, 11339, 11340, 11375, 11392 | проверить пароль терминала и открыть связь или второй канал |
| 11375 | `otkrytSvyaz` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11339 | связь с терминалом открыта |
| 11376 | `vvodStroki` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 11339, 11340, 11373, 11374 | Enter в строке терминала |
| 11377 | `dostavkaUzla` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | способ доставки ключей для расчёта охоты |
| 11378 | `mozhnoOtpravit` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11344, 11345 | '' — можно; иначе — почему нельзя |
| 11379 | `zapomnitInstrument` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11338 | на засвеченном терминале Кошка запоминает самый сильный инструмент |
| 11380 | `raschetOhoty` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11343, 11377 | секунды Кошки по слоям для текущей машинки |
| 11381 | `otpravit` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11339, 11343, 11377, 11378, 11379, 11380, 11382 | команда send — начать гонку пакета и Кошки |
| 11382 | `shagGonki` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11383, 11389 | полосы доставки и Кошки; реплика на каждый снятый слой; конец — доставка или перехват |
| 11383 | `pokazatGonku` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 9170, 11384 | две полосы — пакет и Кошка |
| 11384 | `polosa` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9170 | полоса прогресса (dolya 0…1) |
| 11385 | `faktyPaketa` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11342 | что Кошка узнаёт, прочитав этот пакет |
| 11386 | `estVDosye` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | такой факт уже в досье? |
| 11387 | `dobavitFakt` | 8-klass/iiib-11-shifry-koshka-myshka | верхний | 11386 | факт в досье, если его там нет |
| 11388 | `uchestOpyt` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | Кошка видела эти инструменты ещё раз |
| 11389 | `zavershitGonku` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9171, 11388, 11390, 11391, 11394 | доставка (dostavlen) или перехват |
| 11390 | `dostavka` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11339, 11385 | пакет дошёл; Кошка может дочитать его позже |
| 11391 | `perehvat` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11338, 11339, 11385 | Кошка вскрыла пакет; терминал засвечен, связь оборвана, Кошка идёт по следу |
| 11392 | `pokazatStatus` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169 | строка состояния сверху |
| 11393 | `pokazatVhod` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 9170, 11402 | заставка, загрузка терминала, сюжет |
| 11394 | `pokazatUzel` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 11357, 11365, 11395 | экран узла — задача, мастерская, терминал и машинка, кнопка дальше |
| 11395 | `sleduyushchij` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11402 | следующий узел или финал |
| 11396 | `koncovka` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | концовка по скрытому счётчику следов |
| 11397 | `pokazatFinal` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 9170, 11396, 11398 | концовка, досье Кошки, записки для самопроверки |
| 11398 | `pokazatZapiski` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 9170, 11366, 11399, 11400 | записки Кошки по очереди, после трёх — бесконечные бонусные |
| 11399 | `bonusZapiska` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11338 | следующая бонусная записка (сдвиг меняется) |
| 11400 | `zapiskaReshena` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9171, 11398 | отметить записку (i < 0 — бонусная) |
| 11401 | `pokazatEkran` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 11392, 11393, 11394, 11397 | показать экран id |
| 11402 | `perejti` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 9171, 11372, 11401 | перейти на экран и запомнить |
| 11403 | `zapolnitUzel` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | для меню — узел k пройден, его инструменты выучены |
| 11404 | `privyazatKnopki` | 8-klass/iiib-11-shifry-koshka-myshka | верхний | 9169, 11376, 11392 | Enter в терминале, таймер строки состояния (s — загруженное состояние) |
| 11405 | `nastrojkiMenu` | 8-klass/iiib-11-shifry-koshka-myshka | верхний | 9174, 11402, 11403 | меню Ctrl+Alt+M с заполнением пропущенных узлов |
| 11406 | `stroka` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | строка таблицы из ячеек (teg — 'td' или 'th') |
| 11407 | `zapolnitKomandy` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 11328 | команды терминала из справки |
| 11408 | `zapolnitInstrumenty` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 11328 | инструменты, как работают и как вскрываются |
| 11409 | `zapolnitKrug` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 11328 | буквы алфавита и их номера (А = 0) |
| 11410 | `zapolnitSetku` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 9169, 11328 | пустая таблица 4 × 8 для черновика |
| 11411 | `zapustit` | 8-klass/iiib-11-shifry-koshka-myshka | верхний | 9169, 11407, 11408, 11409, 11410 | заполнить обе страницы |
| 11412 | `sdvinut` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | буква, сдвинутая по кругу алфавита на k (не буква — как есть) |
| 11413 | `normalizovat` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | заглавные буквы, лишние знаки убраны, пробелы одиночные |
| 11414 | `cezar` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11412 | каждая буква сдвинута на k (k < 0 — назад) |
| 11415 | `sdvigiSlova` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11413 | сдвиги по буквам слова-ключа (А — 0, Б — 1, …) |
| 11416 | `vizhener` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11412, 11415 | очередная буква текста сдвинута на очередную букву ключа (znak — 1 или -1) |
| 11417 | `smeshannyjAlfavit` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11413 | буквы слова-ключа без повторов, затем остальные буквы по порядку |
| 11418 | `znakZameny` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | каким знаком пишется буква с местом m в смешанном алфавите |
| 11419 | `tablicaZameny` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11417, 11418 | буква → знак (объект) |
| 11420 | `zamena` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11419 | каждая буква заменена знаком |
| 11421 | `razobratChisla` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | «05-12-» → ['05-','12-'], прочие знаки по одному |
| 11422 | `zamenaNazad` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11419, 11421 | знаки → буквы |
| 11423 | `marshrutStroki` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | клетки по строкам слева направо |
| 11424 | `marshrutStolbcy` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | клетки по столбцам сверху вниз |
| 11425 | `marshrutZmejka` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11423 | по строкам, каждая вторая строка — справа налево |
| 11426 | `shagKolca` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | следующая клетка кольца или null, если клетка занята или вне таблицы |
| 11427 | `marshrutKolco` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11426 | по кольцу по часовой стрелке от левого верхнего угла к середине |
| 11428 | `marshrut` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11423, 11424, 11425, 11427 | клетки таблицы h×w по имени ключа |
| 11429 | `ranee` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | какой столбец раньше — буква ключа раньше по алфавиту, при равенстве — левее |
| 11430 | `poryadokStolbcov` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11413, 11429 | порядок столбцов по слову-ключу (буквы по алфавиту; нет слова — как есть) |
| 11431 | `razmerTablicy` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | строки и столбцы под длину текста |
| 11432 | `pustayaTablica` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | h строк по w пустых клеток |
| 11433 | `zapolnitTablicu` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11432 | знаки по маршруту в таблицу (на сколько хватит) |
| 11434 | `prochitatTablicu` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | знаки таблицы по маршруту |
| 11435 | `perestavitStroku` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11328 | новый j-й знак — старый por[j] (nazad — обратно) |
| 11436 | `perestavitStolbcy` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11328, 11435 | переставить столбцы во всех строках |
| 11437 | `tablicaShifra` | 8-klass/iiib-11-shifry-koshka-myshka | верхний | 11428, 11430, 11431, 11433, 11434, 11436 | таблица шифра по шагам { razmer, zapolnena, perestavlena, vyhod } |
| 11438 | `tablicaNazad` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11428, 11430, 11431, 11433, 11434, 11436 | записать по ключу 2, вернуть столбцы, прочитать по ключу 1, убрать пустые клетки |
| 11439 | `shum` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | после каждых shag знаков — лишняя буква |
| 11440 | `shumNazad` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | убрать каждый (shag+1)-й знак |
| 11441 | `chastoty` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | сколько раз встречается каждый знак |
| 11442 | `uzelRaneshe` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | какой узел брать первым — реже встречается, при равенстве — раньше создан |
| 11443 | `listyHaffmana` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11441 | по узлу на каждый знак (знаки по алфавиту) |
| 11444 | `slitUzly` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11442 | два самых редких узла → один; кодам первого спереди 0, второго 1 |
| 11445 | `slovarHaffmana` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11443, 11444 | знак → код из 0 и 1 (редкий знак — длинный код) |
| 11446 | `haffman` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | каждый знак — его код |
| 11447 | `haffmanNazad` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | читать 0 и 1, пока набранное не совпадёт с кодом из словаря |
| 11448 | `heshStroki` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | число из строки (FNV-1a, 32 бита) |
| 11449 | `slovoBunkera` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11448 | слово выдуманного языка — по слогу на каждые две-три буквы |
| 11450 | `knigaBunkera` | 8-klass/iiib-11-shifry-koshka-myshka | верхний | 11449 | словарь «слово бункера → русское» для списка русских слов |
| 11451 | `yazykNazad` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | перевод обратно по книге |
| 11452 | `primenit` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11414, 11416, 11420, 11439, 11446 | один инструмент к тексту (slovar — для Хаффмана) |
| 11453 | `zashifrovat` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11413, 11445, 11452 | применить слоты по порядку → { sloi:[{id, vyhod, propushchen}], itog, slovar } |
| 11454 | `otkatit` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11414, 11416, 11422, 11438, 11440, 11447, 11451 | снять один инструмент (знают ключи) |
| 11455 | `rasshifrovat` | 8-klass/iiib-11-shifry-koshka-myshka | верхний | 11454 | снять слоты с конца (так читает адресат, у которого есть все ключи) |
| 11456 | `otvetZadaniya` | 8-klass/iiib-11-shifry-koshka-myshka | верхний | 11445, 11446, 11453 | верный ответ задания мастерской (считает shifry.js) |
| 11457 | `mnozhitelDostavki` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11390 | как ключи доступны Кошке (в пакете — читает их вместе с сообщением) |
| 11458 | `mnozhitelDliny` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | длинный текст — больше материала, ломать быстрее (частотные — сильнее всех) |
| 11459 | `mnozhitelOpyta` | 8-klass/iiib-11-shifry-koshka-myshka | нижний | — | Кошка учится — каждый прошлый пакет с этим инструментом ускоряет её |
| 11460 | `sekundySloya` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11430, 11457, 11458, 11459 | секунды на один слой |
| 11461 | `vremyaVzloma` | 8-klass/iiib-11-shifry-koshka-myshka | верхний | 11460 | слои снимаются с последнего → { sloi:[{id, sekund}], vsego } |
| 11462 | `loginTerminala` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11448 | логин терминала n в окне w |
| 11463 | `parolTerminala` | 8-klass/iiib-11-shifry-koshka-myshka | средний | 11448 | пароль из 5 знаков терминала n в окне w |
| 11464 | `proveritVhod` | 8-klass/iiib-11-shifry-koshka-myshka | верхний | 11462, 11463 | подходит ли логин и пароль терминала n сейчас (окна: 3 назад, 1 вперёд — часы ноутбуков расходятся) |

Копии общих слов в уроках (атомов не дают): 0 — 
