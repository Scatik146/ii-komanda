| № | слово | папка | слой | состав | что делает |
|---|---|---|---|---|---|
| 9522 | `golosRusskij` | lib/slova | нижний | — | русский голос системы или null |
| 9523 | `zapomnitGolos` | lib/slova | средний | 9522 | найти голос сейчас и когда система загрузит список голосов |
| 9524 | `dlitelnostChteniya` | lib/slova | нижний | — | сколько мс нужно, чтобы реплику успели прочитать вслух |
| 9525 | `zakonchit` | lib/slova | нижний | — | реплика nomer договорена — через паузу выполнить отложенное |
| 9526 | `proiznesti` | lib/slova | средний | 9525 | сказать текст голосом, если голос есть; конец речи — zakonchit(nomer) |
| 9527 | `napisat` | lib/slova | нижний | — | показать реплику в строке Говоруна и встряхнуть птицу |
| 9528 | `zapasnojSrok` | lib/slova | средний | 9524 | когда продолжить, если конца речи не дождались (голоса нет — время на чтение) |
| 9529 | `skazat` | lib/slova | средний | 9525, 9526, 9527, 9528 | реплика Говоруна — текстом и голосом; posle — что сделать, когда договорит |
| 9530 | `povtorit` | lib/slova | средний | 9526 | повторить последнюю реплику голосом |
| 9531 | `radost` | lib/slova | нижний | — | птица подпрыгивает |
| 9532 | `podklyuchit` | lib/slova | верхний | 9523, 9530 | найти голос и повесить кнопку повтора |
| 9533 | `el` | lib/slova | нижний | — | элемент страницы по id (нет — null) |
| 9534 | `sozdat` | lib/slova | нижний | — | новый элемент с классом и текстом; текст 0 и '' тоже ставится |
| 9535 | `sohranit` | lib/slova | нижний | — | записать состояние в память браузера; памяти нет — урок идёт дальше |
| 9536 | `prochitat` | lib/slova | нижний | — | сохранённое состояние или null (нет, испорчено, памяти нет) |
| 9537 | `zagruzit` | lib/slova | средний | 9536 | новое состояние, поверх — сохранённое, если оно годится (goditsya необязательна) |
| 9538 | `tekushchijEkran` | lib/slova | нижний | — | id открытого экрана из состояния урока |
| 9539 | `pokazatOdin` | lib/slova | верхний | 9533 | показать экран id, остальные спрятать; klass — показ классом, без него — hidden |
| 9540 | `knopkaPechati` | lib/slova | средний | 9533 | кнопка с данным id печатает страницу; кнопки нет — ничего |
| 9541 | `podklyuchitMenu` | lib/slova | нижний | — | скрытое меню Ctrl+Alt+M, если модуль меню загружен |
| 9542 | `narisovatKonspekt` | lib/slova | средний | 9533 | конспект ДРАКОН-ГРАФ в элемент id, если библиотека конспекта загружена |
| 9543 | `zapustitPrilozhenie` | lib/slova | верхний | 9537, 9541 | шаблон запуска — загрузить → построить → кнопки → меню → показать |
| 9544 | `pustyeVesa` | lib/nejron | нижний | — | девять весов, все равны 0 |
| 9545 | `kopiya` | lib/nejron | нижний | — | независимая копия сетки 3×3 (веса или буква) |
| 9546 | `summaS` | lib/nejron | нижний | — | сумма весов тех клеток, где на входе 1 (вход × вес) |
| 9547 | `vyhod` | lib/nejron | нижний | — | 1, если S не меньше порога, иначе 0 |
| 9548 | `vetka` | lib/nejron | нижний | — | что делать после ответа нейрона — 'ok', 'nuzhen1' (вышел 0) или 'nuzhen0' (вышел 1) |
| 9549 | `shagVesa` | lib/nejron | нижний | — | сдвиг веса и порога по ветке: +1 / −1 / 0 |
| 9550 | `popravit` | lib/nejron | средний | 9545, 9549 | правило Розенблатта — ±1 к весам клеток с 1, порог в обратную сторону |
| 9551 | `shag` | lib/nejron | средний | 9546, 9547, 9548, 9550, 9554 | один пример через нейрон — S, выход, ветка и веса после поправки |
| 9552 | `krug` | lib/nejron | средний | 9551 | все примеры по одному разу — строки журнала, итоговые веса и число ошибок |
| 9553 | `obuchit` | lib/nejron | верхний | 9544, 9552 | круги, пока не будет круга без ошибок (не больше maks кругов) |
| 9554 | `primer` | lib/nejron | нижний | — | буква из BUKVY с правильным ответом (разметкой) для выборки |
| 9555 | `raznica` | lib/nejron | нижний | — | сколько клеток у двух сеток не совпадает (0–9) |
| 9556 | `soedinit` | lib/nejron | нижний | — | в списке групп слить группу клавиши b с группой клавиши a |
| 9557 | `gruppy` | lib/nejron | верхний | 9558, 9559 | без разметки — буквы, отличающиеся не больше чем на porog клеток, в одну кучку |
| 9558 | `prisoedinitPohozhih` | lib/nejron | средний | 9555, 9556 | букву номер a слить со всеми следующими, похожими не дальше porog клеток |
| 9559 | `razlozhit` | lib/nejron | нижний | — | номера групп → список кучек (порядок — как у первых букв) |
| 9560 | `kletka` | lib/nejron | нижний | — | ячейка входа — 1 закрашена, 0 пустая |
| 9561 | `narisovatSetku` | lib/nejron | средний | 9560, 9562 | сетка 3×3 в таблице; priNazhatii(i, j) — щелчок по клетке (можно не давать) |
| 9562 | `svyazatKletku` | lib/nejron | нижний | — | повесить на ячейку щелчок с её номером строки и столбца |
| 9563 | `poleVesa` | lib/nejron | нижний | — | ячейка с полем ввода веса (−10…10) или с числом, если менять нельзя |
| 9564 | `narisovatVesa` | lib/nejron | верхний | 9563 | девять весов в таблице |
| 9565 | `prochitatVesa` | lib/nejron | верхний | 9544 | веса из таблицы с полями (пусто или не число — 0) |
| 9566 | `bukva` | 1-klass/iiib-11-cvet | нижний | — | буква имени — пустая, с обводкой |
| 9567 | `sdelatImya` | 1-klass/iiib-11-cvet | средний | 9566 | имя по буквам; пробел — новая строка |
| 9568 | `zalitBukvu` | 1-klass/iiib-11-cvet | нижний | — | одна буква заливается цветом |
| 9569 | `zakrasit` | 1-klass/iiib-11-cvet | средний | 9533, 9568 | буквы заливаются по очереди, потом говорит Говорун |
| 9570 | `piksel` | 1-klass/iiib-11-cvet | нижний | — | один пиксель экрана — три лампочки; gorit — какие горят |
| 9571 | `sdelatPikseli` | 1-klass/iiib-11-cvet | средний | 9533, 9570 | что видно в лупу — красная буква на белом фоне |
| 9572 | `prismotretsya` | 1-klass/iiib-11-cvet | средний | 9533, 9571 | лупа показывает лампочки, Говорун задаёт вопрос урока |
| 9573 | `vojtiNaSlajd` | 1-klass/iiib-11-cvet | средний | 9533, 9542 | что происходит при открытии слайда |
| 9574 | `pokazatSlajd` | 1-klass/iiib-11-cvet | средний | 9533, 9573 | показать один слайд, остальные спрятать |
| 9575 | `listat` | 1-klass/iiib-11-cvet | средний | 9551, 9574 | на шаг вперёд или назад |
| 9576 | `klavisha` | 1-klass/iiib-11-cvet | средний | 9575 | стрелки и пробел листают |
| 9577 | `perejtiPoId` | 1-klass/iiib-11-cvet | верхний | 9574 | переход из скрытого меню |
| 9578 | `tekushchijSlajd` | 1-klass/iiib-11-cvet | нижний | — | id открытого слайда |
| 9579 | `slajdGotov` | 1-klass/iiib-11-cvet | нижний | — | слайд пройден (первый — когда имя закрашено) |
| 9580 | `podpisiUchitelyu` | 1-klass/iiib-11-cvet | средний | 9533 | мелкие подсказки учителю на каждом слайде |
| 9581 | `privyazatKnopki` | 1-klass/iiib-11-cvet | средний | 9533, 9569, 9572, 9575, 9576 | кнопки и клавиши к словам |
| 9582 | `zapusk` | 1-klass/iiib-11-cvet | верхний | 9533, 9541, 9567, 9568, 9574, 9580, 9581 | слайды готовы к уроку |
| 9583 | `novoeSostoyanie` | 1-klass/iiib-11-cvet | нижний | — | состояние урока с нуля |
| 9584 | `cvetSveta` | 1-klass/iiib-11-cvet | нижний | — | CSS-цвет, который дают лампы (свет складывается) |
| 9585 | `kraskaPoId` | 1-klass/iiib-11-cvet | нижний | — | краска из обоих наборов по её id |
| 9586 | `dolyaSveta` | 1-klass/iiib-11-cvet | нижний | — | какую долю света краска оставляет; с водой — корень из доли (светлее) |
| 9587 | `cvetBumagi` | 1-klass/iiib-11-cvet | средний | 9585, 9586 | CSS-цвет бумаги под каплями (каждая краска забирает часть света, вода не красит) |
| 9588 | `teZheLampy` | 1-klass/iiib-11-cvet | нижний | — | лампы горят одинаково |
| 9589 | `estVse` | 1-klass/iiib-11-cvet | нижний | — | среди капель есть все нужные краски |
| 9590 | `teZheKraski` | 1-klass/iiib-11-cvet | средний | 9589 | на бумаге ровно нужные краски |
| 9591 | `sluchajnoe` | 1-klass/iiib-11-cvet | нижний | — | случайный элемент списка |
| 9592 | `migat` | 1-klass/iiib-11-cvet | нижний | — | перезапустить мигание элемента |
| 9593 | `pokazatEkran` | 1-klass/iiib-11-cvet | средний | 9533, 9535 | показать один экран, остальные спрятать |
| 9594 | `sdelatLampy` | 1-klass/iiib-11-cvet | средний | 9604 | три кнопки-лампы в контейнере |
| 9595 | `pokazatLampy` | 1-klass/iiib-11-cvet | средний | 9533, 9552, 9584 | лампы и круг экрана показывают текущие уровни |
| 9596 | `zadaniePerevodchika` | 1-klass/iiib-11-cvet | нижний | — | текущий цвет переводчика (запасной, основной или трудный) или null |
| 9597 | `zadanieSveta` | 1-klass/iiib-11-cvet | средний | 9596 | текущее задание с лампами или null, если экран пройден |
| 9598 | `pervayaNevernaya` | 1-klass/iiib-11-cvet | нижний | — | первая лампа, которая горит не так, как надо |
| 9599 | `frazaPodskazki` | 1-klass/iiib-11-cvet | нижний | — | что сказать про лампу — ярче, тусклее или выключить |
| 9600 | `podskazatLampu` | 1-klass/iiib-11-cvet | средний | 9533, 9592, 9598, 9599 | мигает неверная лампа, Говорун говорит, что с ней сделать |
| 9601 | `nazhatijDo` | 1-klass/iiib-11-cvet | нижний | — | сколько нажатий нужно, чтобы лампы стали как в цели (лампа идёт по кругу 0 → 1 → 2 → 0) |
| 9602 | `naugad` | 1-klass/iiib-11-cvet | нижний | — | цвет переводчика собран с лишними нажатиями — дать запасной цвет (не больше zapasMaks) |
| 9603 | `proveritSvet` | 1-klass/iiib-11-cvet | средний | 9588, 9597, 9600, 9605 | цвет собран — успех; долго не выходит — подсказка |
| 9604 | `nazhatLampu` | 1-klass/iiib-11-cvet | средний | 9595, 9603 | лампа переходит на следующий уровень |
| 9605 | `uspehSveta` | 1-klass/iiib-11-cvet | средний | 9591, 9602, 9608 | похвала; когда Говорун договорит — следующее задание |
| 9606 | `sdvinutPerevodchik` | 1-klass/iiib-11-cvet | средний | 9607 | следующий цвет переводчика |
| 9607 | `zasschitatOsnovnoj` | 1-klass/iiib-11-cvet | нижний | — | основной или трудный цвет переводчика собран |
| 9608 | `sleduyushcheeSveta` | 1-klass/iiib-11-cvet | средний | 9535, 9606, 9611 | перейти к следующему заданию с лампами |
| 9609 | `pokazatObrazec` | 1-klass/iiib-11-cvet | средний | 9533, 9584 | капля-образец и название цвета в переводчике |
| 9610 | `zavershitSvet` | 1-klass/iiib-11-cvet | средний | 9533, 9535, 9595 | экран с лампами пройден — итог и кнопка «Дальше» |
| 9611 | `nachatZadanieSveta` | 1-klass/iiib-11-cvet | средний | 9595, 9597, 9601, 9609, 9610 | дать задание, лампы горят как были (pristavka — слова перед заданием) |
| 9612 | `nachatBonus` | 1-klass/iiib-11-cvet | средний | 9533, 9535, 9611 | трудный цвет в переводчике |
| 9613 | `naborBanok` | 1-klass/iiib-11-cvet | нижний | — | какие банки стоят сейчас — как у лампочек или как у принтера |
| 9614 | `sdelatBanki` | 1-klass/iiib-11-cvet | средний | 9533, 9613, 9625 | кнопки-банки текущего набора |
| 9615 | `zadanieCeha` | 1-klass/iiib-11-cvet | нижний | — | проба, задание принтера или null, если цех пройден |
| 9616 | `tekstZadaniyaCeha` | 1-klass/iiib-11-cvet | средний | 9615 | что говорит Говорун про текущее задание цеха |
| 9617 | `pokazatBumagu` | 1-klass/iiib-11-cvet | средний | 9533, 9587 | круг бумаги показывает смесь капель |
| 9618 | `uronitKaplyu` | 1-klass/iiib-11-cvet | средний | 9533, 9585, 9592 | капля краски падает на бумагу |
| 9619 | `proveritProbu` | 1-klass/iiib-11-cvet | средний | 9533, 9589 | красная и зелёная на бумаге — грязь, а не жёлтый |
| 9620 | `podskazatBanki` | 1-klass/iiib-11-cvet | средний | 9533, 9592 | мигают нужные банки |
| 9621 | `oshibkaPechati` | 1-klass/iiib-11-cvet | средний | 9620 | не тот цвет — совет, со второго раза — подсказка |
| 9622 | `uspehPechati` | 1-klass/iiib-11-cvet | средний | 9628 | похвала; когда Говорун договорит — следующее задание |
| 9623 | `proveritPechat` | 1-klass/iiib-11-cvet | средний | 9590, 9621, 9622 | нужные краски — успех, лишние или не те — ошибка |
| 9624 | `proveritBumagu` | 1-klass/iiib-11-cvet | средний | 9615, 9619, 9623 | проверка после каждой капли |
| 9625 | `kapnut` | 1-klass/iiib-11-cvet | средний | 9617, 9618, 9624 | капля краски на бумагу (одна краска — одна капля) |
| 9626 | `smyt` | 1-klass/iiib-11-cvet | средний | 9617 | чистая бумага |
| 9627 | `zavershitCeh` | 1-klass/iiib-11-cvet | средний | 9533, 9535 | цех пройден — итог и кнопка «Дальше» |
| 9628 | `sleduyushcheePechati` | 1-klass/iiib-11-cvet | средний | 9535, 9615, 9616, 9617, 9627, 9629 | следующее задание цеха; последний цвет остаётся на бумаге |
| 9629 | `perejtiKVode` | 1-klass/iiib-11-cvet | средний | 9535, 9614, 9616, 9617 | к краскам принтера добавляется вода — краски светлее |
| 9630 | `perejtiKPrinteru` | 1-klass/iiib-11-cvet | средний | 9533, 9535, 9614, 9616, 9617 | банки как у лампочек меняются на краски принтера |
| 9631 | `otkrytPrivet` | 1-klass/iiib-11-cvet | средний | 9533, 9593 | заставка; «Начать заново» — если урок уже начат |
| 9632 | `pogasitLampy` | 1-klass/iiib-11-cvet | нижний | — | все лампы выключены |
| 9633 | `otkrytLaboratoriyu` | 1-klass/iiib-11-cvet | верхний | 9533, 9593, 9611, 9632 | лаборатория света |
| 9634 | `otkrytPerevodchik` | 1-klass/iiib-11-cvet | верхний | 9533, 9593, 9611, 9632 | переводчик цвета |
| 9635 | `otkrytFizpauzu` | 1-klass/iiib-11-cvet | верхний | 9593 | зарядка — Говорун командует |
| 9636 | `otkrytCeh` | 1-klass/iiib-11-cvet | верхний | 9533, 9593, 9614, 9616, 9617 | печатный цех с текущими банками |
| 9637 | `zadanieImeni` | 1-klass/iiib-11-cvet | нижний | — | текущее имя цвета или null, если экран пройден |
| 9638 | `sdelatObrazcy` | 1-klass/iiib-11-cvet | средний | 9533, 9641 | три кнопки-образца текущего имени |
| 9639 | `zamorozitObrazcy` | 1-klass/iiib-11-cvet | средний | 9533 | образцы не нажимаются (или снова нажимаются) |
| 9640 | `oshibkaImeni` | 1-klass/iiib-11-cvet | средний | 9533, 9639 | не тот образец — подсказка; образцы спят 2 секунды (наугад не прощёлкать) |
| 9641 | `vybratObrazec` | 1-klass/iiib-11-cvet | средний | 9637, 9639, 9640, 9642 | верный образец — пояснение и следующее имя |
| 9642 | `sleduyushcheeImya` | 1-klass/iiib-11-cvet | средний | 9535, 9643 | перейти к следующему имени |
| 9643 | `datImya` | 1-klass/iiib-11-cvet | средний | 9533, 9637, 9638, 9644 | показать имя и образцы (pristavka — слова перед заданием) или завершить экран |
| 9644 | `zavershitImena` | 1-klass/iiib-11-cvet | средний | 9533, 9535 | все имена найдены — кнопка «Дальше» |
| 9645 | `otkrytImena` | 1-klass/iiib-11-cvet | верхний | 9533, 9593, 9643 | экран «Имена цветов» |
| 9646 | `otkrytFinal` | 1-klass/iiib-11-cvet | верхний | 9535, 9593 | секрет разгадан |
| 9647 | `iskra` | 1-klass/iiib-11-cvet | нижний | — | одна искра салюта |
| 9648 | `salyut` | 1-klass/iiib-11-cvet | средний | 9533, 9647 | искры только трёх цветов света |
| 9649 | `otkryt` | 1-klass/iiib-11-cvet | нижний | — | открыть экран по id |
| 9650 | `nachat` | 1-klass/iiib-11-cvet | средний | 9649 | «Поехали!» — с того места, где остановились |
| 9651 | `zanovo` | 1-klass/iiib-11-cvet | средний | 9535, 9583, 9649 | новая пара — всё с начала |
| 9652 | `otdyhZakonchen` | 1-klass/iiib-11-cvet | средний | 9649 | после физпаузы — в цех |
| 9653 | `zapolnitPropusk` | 1-klass/iiib-11-cvet | нижний | — | данные по умолчанию для экранов, пропущенных через меню |
| 9654 | `ekranGotov` | 1-klass/iiib-11-cvet | нижний | — | экран уже пройден |
| 9655 | `privyazatKnopki` | 1-klass/iiib-11-cvet | верхний | 9533, 9612, 9626, 9630, 9648, 9649, 9650, 9651, 9652 | кнопки экранов к словам |
| 9656 | `zapusk` | 1-klass/iiib-11-cvet | верхний | 9533, 9537, 9541, 9581, 9594, 9631 | тренажёр готов к уроку |
| 9657 | `dobavitEsliEst` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | букву в список, если у неё есть знак в алфавите |
| 9658 | `bukvyAlfavita` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9657 | порядок букв таблицы — финикийское по своим именам, остальные по русскому алфавиту |
| 9659 | `tablicaAlfavita` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9560, 9658 | сетка «знак — русская буква» (у финикийского — и имя) |
| 9660 | `grecheskij` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9560 | 24 буквы, гласные подчёркнуты |
| 9661 | `shifr` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | слово древними знаками (финикийское — справа налево само) |
| 9662 | `konspekty` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9663 | три схемы ДРАКОН-ГРАФ и что писать в генераторе |
| 9663 | `blokKonspekta` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9534 | заголовок, рисунок и текст для генератора |
| 9664 | `otvetZadaniya` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | правильный ответ задания врат |
| 9665 | `otvety` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9534, 9664, 9666 | таблица ответов приложения для шпаргалки |
| 9666 | `stroka` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9534 | строка таблицы из ячеек |
| 9667 | `zapustit` | 7-klass/inf-11-alfavity-i-yazyki | верхний | 9533, 9659, 9660, 9661, 9662, 9665 | заполнить все места листа и кнопку печати |
| 9668 | `ryadZnakov` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9533, 9534 | слово или весь алфавит древними знаками |
| 9669 | `grecheskij` | 7-klass/inf-11-alfavity-i-yazyki | верхний | 9533, 9534 | 24 буквы, гласные выделены |
| 9670 | `pometkaRoditelya` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | от кого пошёл алфавит; глаголица — отдельная ветка |
| 9671 | `kletkaDereva` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9533, 9534, 9670 | алфавит дерева — имя, век, число знаков, примета |
| 9672 | `derevo` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9533, 9534, 9671 | дерево письменности по TEKST.DEREVO — ряд на каждое поколение |
| 9673 | `risunokKonspekta` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9533, 9534 | конспект ДРАКОН-ГРАФ по номеру |
| 9674 | `osobayaChast` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9660, 9668, 9672, 9673 | что рисует слайд своего вида |
| 9675 | `narisovatSlajd` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9534, 9674 | заголовок, особая часть, строки и фраза об авторстве |
| 9676 | `perejti` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9675 | на слайд n в пределах колоды |
| 9677 | `klavishi` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9676 | стрелки, пробел и PageUp/PageDown (пульт) |
| 9678 | `spisokDlyaMenu` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | слайды для меню Ctrl+Alt+M |
| 9679 | `perejtiPoId` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9676 | переход из меню (id — номер слайда строкой) |
| 9680 | `zapustit` | 7-klass/inf-11-alfavity-i-yazyki | верхний | 9676, 9677, 9678, 9679 | первый слайд, кнопки, клавиши, меню |
| 9681 | `novoeSostoyanie` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | чистый путь — ни ключей, ни решений, все искры на месте |
| 9682 | `resheno` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | решено ли задание |
| 9683 | `otmetitResheno` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9535 | записать решение и сохранить путь |
| 9684 | `knopka` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9534 | кнопка с надписью и действием |
| 9685 | `pokazatOtklik` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9533 | текст отклика с оттенком verno / neverno / podskazka |
| 9686 | `normalizovat` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | ответ ученика без пробелов, заглавными, ё как е |
| 9687 | `obnovitShapku` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9534 | звание, связка ключей и искры подсказок |
| 9688 | `nazvanieEkrana` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | название экрана по id |
| 9689 | `pokazatEkran` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9535, 9687, 9688 | показать один экран, спрятать остальные |
| 9690 | `vydatKlyuch` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9535, 9687 | ключ в связку и новое звание |
| 9691 | `podskazkaSCenoj` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9535, 9685, 9687 | следующий шаг подсказки за одну искру |
| 9692 | `knopkaPodskazki` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9684, 9691 | кнопка «подсказка за искру» |
| 9693 | `zadanieNabor` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9534, 9666, 9682, 9684, 9692, 9694, 9696, 9702 | вопрос, поле ввода, проверка и подсказка |
| 9694 | `proveritNabor` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9683, 9685, 9686, 9695, 9696 | сравнить набранное с ответом |
| 9695 | `otklikNevernogo` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9686 | ответ цифрами вместо слова — «верно по смыслу», иначе — «пока не то» |
| 9696 | `prinyat` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9685 | отметить блок решённым |
| 9697 | `zadanieVybor` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9534, 9682, 9684, 9692, 9696, 9698 | вопрос с вариантами; verno === undefined — подходит любой ответ |
| 9698 | `proveritVybor` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9683, 9685, 9696 | верный вариант принимаем, неверный подсвечиваем |
| 9699 | `cepochka` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9682, 9700 | задания по очереди — следующее видно, когда решено предыдущее |
| 9700 | `prokrutitKNovomu` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9701 | показать первое открытое и ещё не решённое задание |
| 9701 | `pokazatBlok` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | плавно докрутить колонку до блока |
| 9702 | `znakiNadpisi` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9534, 9703 | надпись древними знаками; под знаком — русская буква, если уже прочитана |
| 9703 | `znakNadpisi` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9534 | древний знак и под ним русская буква (если открыта); пробел — промежуток |
| 9704 | `dobavitEsliEst` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | букву в список, если у неё есть знак в алфавите |
| 9705 | `bukvyTablicy` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9657 | финикийское — по своим именам; остальные — весь русский алфавит, где есть знак |
| 9706 | `podpisBukvy` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | «имя — Б», если имя известно, иначе просто буква |
| 9707 | `tablicaAlfavita` | 7-klass/inf-11-alfavity-i-yazyki | верхний | 9534, 9560, 9705, 9706 | знак, имя и русская буква; опорная буква подсвечена |
| 9708 | `postroitVrata` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9534, 9690, 9699, 9709, 9710, 9711, 9712, 9713, 9715 | экран врат — рассказ, надпись, задания, ключ |
| 9709 | `aktivnayaNadpis` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9682 | надпись последнего открытого задания с надписью — к ней и таблица |
| 9710 | `panelTablicy` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9534, 9659 | таблица алфавита надписи с заголовком |
| 9711 | `klyuchiVrat` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | ключи заданий врат по порядку |
| 9712 | `blokiVrat` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9708, 9714 | блоки заданий врат; после решения экран перестраивается |
| 9713 | `rasskazVrat` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9534, 9682 | заголовок врат, рассказ и тень следующей двери |
| 9714 | `sozdatZadanie` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9693, 9697 | задание нужного вида |
| 9715 | `knopkaDalshe` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9682, 9684, 9689 | переход к следующим вратам, когда всё решено |
| 9716 | `kartochka` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9534, 9682, 9684, 9696, 9717, 9718 | запись и три ответа «что с ней» |
| 9717 | `perevesti` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | русское слово — древними знаками |
| 9718 | `proveritKartochku` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9683, 9685, 9696 | верный вид ответа принимаем |
| 9719 | `strokaKonspekta` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9534, 9682, 9684, 9696, 9720, 9721, 9722 | ученик дописывает строку ДРАКОН-ГРАФ и видит схему |
| 9720 | `poleKonspekta` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9534 | поле для строки ученика с прошлым ответом |
| 9721 | `narisovat` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | схема по строке ученика |
| 9722 | `proveritKonspekt` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9683, 9685, 9696 | в ответе должно быть главное слово |
| 9723 | `finalnyjBlok` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9534 | золотой ключ и звание |
| 9724 | `postroitVrata3` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9534, 9697, 9716, 9719, 9725, 9726 | карточки, парадокс, языки, строка конспекта, мост, финал |
| 9725 | `rasskazTretih` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9534 | правило третьих врат |
| 9726 | `cepochkaTretih` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9682, 9690, 9700, 9723 | правые блоки открываются после всех карточек и друг за другом |
| 9727 | `postroitVse` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9708, 9724 | все экраны по текущему состоянию |
| 9728 | `reshitEkranZaUchenika` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9683, 9690 | для меню учителя — заполнить пропущенный экран ответами |
| 9729 | `ekranGotov` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | все задания экрана решены |
| 9730 | `nachatZanovo` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9535, 9681, 9689, 9727 | новая смена — чистый путь |
| 9731 | `zapolnenie` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9728 | как меню учителя решает пропущенные врата |
| 9732 | `nastrojkiMenu` | 7-klass/inf-11-alfavity-i-yazyki | верхний | 9538, 9689, 9727, 9729, 9730, 9731 | экраны и заполнение пропущенных для меню учителя |
| 9733 | `zapustit` | 7-klass/inf-11-alfavity-i-yazyki | верхний | 9541, 9689, 9727, 9730 | собрать экраны, повесить кнопки, вернуть ученика на его экран |
| 9734 | `prochitatHranilishche` | instrumenty/shapka-uroka | нижний | — | сохранённые ответы или null |
| 9735 | `zapisatHranilishche` | instrumenty/shapka-uroka | нижний | — | сохранить ответы |
| 9736 | `steretHranilishche` | instrumenty/shapka-uroka | нижний | — | забыть ответы |
| 9737 | `vsePolya` | instrumenty/shapka-uroka | нижний | — | все поля всех разделов по порядку |
| 9738 | `pustoe` | instrumenty/shapka-uroka | нижний | — | строка без текста |
| 9739 | `prochitatShablony` | instrumenty/shapka-uroka | нижний | — | сохранённые шаблоны {имя: значения} |
| 9740 | `zapisatShablony` | instrumenty/shapka-uroka | нижний | — | сохранить все шаблоны |
| 9741 | `prochitatSvoiPriemy` | instrumenty/shapka-uroka | нижний | — | приёмы, которые учитель внёс из своих механик [{id, podpis, gde}] |
| 9742 | `zapisatSvoiPriemy` | instrumenty/shapka-uroka | нижний | — | сохранить свои приёмы |
| 9743 | `prochitatSvoiPredmety` | instrumenty/shapka-uroka | нижний | — | свои предметы учителя (список строк) |
| 9744 | `zapisatSvoiPredmety` | instrumenty/shapka-uroka | нижний | — | сохранить свои предметы |
| 9745 | `nachalnye` | instrumenty/shapka-uroka | средний | 9545, 9737 | значения по умолчанию для всех полей |
| 9746 | `variantyPolya` | instrumenty/shapka-uroka | средний | 9738, 9743 | варианты списка; у предмета — ещё свои предметы и сохранённое значение |
| 9747 | `spisokVyborov` | instrumenty/shapka-uroka | верхний | 9533, 9534, 9746 | выпадающий список с пустым пунктом «—» |
| 9748 | `knopkiSvoih` | instrumenty/shapka-uroka | средний | 9534 | «+ свой» и «− убрать свой» у списка со своими вариантами |
| 9749 | `stroka` | instrumenty/shapka-uroka | верхний | 9533, 9534 | однострочное поле нужного типа |
| 9750 | `abzac` | instrumenty/shapka-uroka | верхний | 9533, 9534 | многострочное поле |
| 9751 | `strokaSpiska` | instrumenty/shapka-uroka | средний | 9534 | одна строка нумерованного списка с кнопкой «убрать» |
| 9752 | `nomerSpisok` | instrumenty/shapka-uroka | верхний | 9534, 9751 | нумерованный список строк и кнопка «добавить» |
| 9753 | `galochka` | instrumenty/shapka-uroka | средний | 9534, 9754 | одна галочка артефакта, у приложения — число экранов |
| 9754 | `chisloRyadom` | instrumenty/shapka-uroka | средний | 9534 | поле числа рядом с галочкой («экранов») |
| 9755 | `galochki` | instrumenty/shapka-uroka | средний | 9534, 9753, 9756 | все галочки артефактов |
| 9756 | `variantyGalochek` | instrumenty/shapka-uroka | средний | 9741 | варианты галочек; у приёмов — ещё свои приёмы учителя |
| 9757 | `svodkaGalochek` | instrumenty/shapka-uroka | средний | 9756 | «Выбрано: 2 — П-1 …; П-11 …» для свёрнутого списка |
| 9758 | `knopka` | instrumenty/shapka-uroka | средний | 9534 | кнопка type=button с текстом и меткой действия |
| 9759 | `okno` | instrumenty/shapka-uroka | средний | 9534, 9755, 9758 | экранное окно со списком галочек столбиком и прокруткой |
| 9760 | `galochkiVOkne` | instrumenty/shapka-uroka | верхний | 9534, 9757, 9758, 9759 | свёрнутый список — сводка, кнопка «Выбрать…» и окно |
| 9761 | `kartochkaPolya` | instrumenty/shapka-uroka | средний | 9534, 9748, 9758 | подпись и поле ввода |
| 9762 | `kartochkaRazdela` | instrumenty/shapka-uroka | средний | 9534, 9761 | раздел формы с номером и полями |
| 9763 | `narisovatFormu` | instrumenty/shapka-uroka | средний | 9762 | построить все разделы заново |
| 9764 | `znachenieSpiska` | instrumenty/shapka-uroka | нижний | — | строки нумерованного списка |
| 9765 | `znachenieGalochek` | instrumenty/shapka-uroka | средний | 9533 | галочки и число экранов |
| 9766 | `znachenieIz` | instrumenty/shapka-uroka | средний | 9533, 9764, 9765 | значение поля из формы |
| 9767 | `prochitatFormu` | instrumenty/shapka-uroka | средний | 9737, 9766 | все значения из формы в состояние |
| 9768 | `formatDaty` | instrumenty/shapka-uroka | нижний | — | «2026-11-23» → «23.11.2026 (пн)» |
| 9769 | `tekstSpiska` | instrumenty/shapka-uroka | средний | 9738 | строки списка с номерами, каждая с новой строки |
| 9770 | `tekstArtefakta` | instrumenty/shapka-uroka | средний | 9738 | «приложение — да (экранов: 5)» или «слайды — нет» |
| 9771 | `tekstResursov` | instrumenty/shapka-uroka | средний | 9756 | отмеченные ресурсы с адресами, каждый с новой строки |
| 9772 | `tekstPolya` | instrumenty/shapka-uroka | средний | 9738, 9768 | значение поля для шапки |
| 9773 | `dopolnenieSpiska` | instrumenty/shapka-uroka | средний | 9771 | галочки после списка (приёмы в разделе механик) — отмеченные с адресами |
| 9774 | `strokaRazdela` | instrumenty/shapka-uroka | средний | 9769, 9770, 9772, 9773, 9775 | одна строка шапки «N) Раздел. Поле: …; Поле: …» |
| 9775 | `strokaResursov` | instrumenty/shapka-uroka | средний | 9771, 9772 | раздел «Наши ресурсы» — отмеченные и «ещё» |
| 9776 | `tekstShapki` | instrumenty/shapka-uroka | средний | 9774 | вся шапка одним блоком |
| 9777 | `skolkoPustyh` | instrumenty/shapka-uroka | средний | 9774 | сколько пометок «не заполнено» в строках разделов |
| 9778 | `polyaShablona` | instrumenty/shapka-uroka | средний | 9737 | поля, которые входят в шаблон (не свои у урока) |
| 9779 | `snimokShablona` | instrumenty/shapka-uroka | средний | 9545, 9778 | значения полей шаблона из состояния |
| 9780 | `narisovatShablony` | instrumenty/shapka-uroka | средний | 9533, 9739 | список шаблонов в выпадающем меню |
| 9781 | `pokazatShapku` | instrumenty/shapka-uroka | средний | 9776, 9777 | текст шапки и счётчик пустых полей справа |
| 9782 | `obnovitSvodki` | instrumenty/shapka-uroka | средний | 9737, 9757 | сводки свёрнутых списков по текущим значениям |
| 9783 | `obnovit` | instrumenty/shapka-uroka | средний | 9735, 9767, 9781, 9782 | форма → состояние → хранилище → текст шапки |
| 9784 | `perestroit` | instrumenty/shapka-uroka | средний | 9735, 9763, 9781 | нарисовать форму по состоянию и обновить шапку |
| 9785 | `soobshchit` | instrumenty/shapka-uroka | средний | 9533 | короткая надпись у кнопок на 3 секунды |
| 9786 | `kopirovatZapasnoj` | instrumenty/shapka-uroka | нижний | — | копировать выделением поля (старые браузеры, file://) |
| 9787 | `skopirovat` | instrumenty/shapka-uroka | средний | 9776, 9783, 9785, 9786 | шапку в буфер обмена |
| 9788 | `kopirovatTekstZapasnoj` | instrumenty/shapka-uroka | нижний | — | копировать текст через временное поле (file://, старые браузеры) |
| 9789 | `skopirovatPromt` | instrumenty/shapka-uroka | средний | 9785, 9788 | промт Алисы в буфер обмена |
| 9790 | `podklyuchitPromt` | instrumenty/shapka-uroka | средний | 9758, 9789 | кнопка промта, если промт собран (promt-dannye.js) |
| 9791 | `ochistit` | instrumenty/shapka-uroka | средний | 9792 | спросить и сбросить форму |
| 9792 | `sbrosit` | instrumenty/shapka-uroka | средний | 9736, 9745, 9763, 9781, 9785 | вернуть значения по умолчанию и забыть ответы |
| 9793 | `vybratShablon` | instrumenty/shapka-uroka | средний | 9545, 9739, 9784, 9785 | подставить выбранный шаблон, свои поля урока не трогать |
| 9794 | `sohranitShablon` | instrumenty/shapka-uroka | средний | 9783, 9795 | сохранить текущие ответы как шаблон под именем |
| 9795 | `zapisatShablon` | instrumenty/shapka-uroka | средний | 9739, 9740, 9779, 9780, 9785 | добавить или заменить шаблон и показать его в списке |
| 9796 | `udalitShablon` | instrumenty/shapka-uroka | средний | 9739, 9740, 9780 | удалить выбранный шаблон после подтверждения |
| 9797 | `dobavitStroku` | instrumenty/shapka-uroka | средний | 9767, 9784 | новая пустая строка в нумерованном списке |
| 9798 | `ubratStroku` | instrumenty/shapka-uroka | средний | 9767, 9784 | убрать строку списка механик по номеру |
| 9799 | `dobavitPredmet` | instrumenty/shapka-uroka | средний | 9743, 9744, 9767, 9784, 9785 | спросить новый предмет, добавить в свои и выбрать |
| 9800 | `ubratPredmet` | instrumenty/shapka-uroka | средний | 9743, 9744, 9767, 9784, 9785 | убрать выбранный свой предмет (готовые из формы не убираются) |
| 9801 | `novyePriemy` | instrumenty/shapka-uroka | нижний | — | строки механик, которых ещё нет среди приёмов → новые приёмы учителя |
| 9802 | `vnestiMehaniki` | instrumenty/shapka-uroka | средний | 9741, 9742, 9767, 9784, 9785, 9801 | механики учителя → свои приёмы (отмечены в шапке, ждут обобщения Claude) |
| 9803 | `dobavitPriem` | instrumenty/shapka-uroka | средний | 9741, 9742, 9767, 9784, 9801, 9804 | спросить и добавить свой приём |
| 9804 | `otkrytOkno` | instrumenty/shapka-uroka | нижний | — | показать окно со списком поля |
| 9805 | `nazhatie` | instrumenty/shapka-uroka | средний | 9797, 9798, 9799, 9800, 9802, 9803, 9804 | кнопки внутри формы («+ механика», «×», «+ свой», «− убрать свой», окна списков) |
| 9806 | `kursPoFajlu` | instrumenty/shapka-uroka | нижний | — | курс плана по имени файла или null |
| 9807 | `kursyPredmeta` | instrumenty/shapka-uroka | средний | 9806 | файлы курсов для предмета и класса (нет связи — пусто) |
| 9808 | `klassKursa` | instrumenty/shapka-uroka | средний | 9806 | класс для уроков курса — выбранный в форме, а если у курса его нет и класс в курсе один — этот один |
| 9809 | `urokiKursa` | instrumenty/shapka-uroka | средний | 9806 | уроки курса для класса (нет — пустой список) |
| 9810 | `spisokKursov` | instrumenty/shapka-uroka | средний | 9533 | список курсов плана, выбран — fajl |
| 9811 | `strokaUroka` | instrumenty/shapka-uroka | нижний | — | текст пункта списка «✅ 11. Цвет» |
| 9812 | `spisokUrokov` | instrumenty/shapka-uroka | средний | 9533, 9808, 9809, 9811 | уроки выбранного курса и класса |
| 9813 | `gotovnost` | instrumenty/shapka-uroka | нижний | — | строка о готовности урока для поля «Место в блоке» |
| 9814 | `mestoIzPlana` | instrumenty/shapka-uroka | средний | 9806, 9808, 9813 | строка «урок N из M по плану …; в журнале …; готовность …» |
| 9815 | `bezKodov` | instrumenty/shapka-uroka | нижний | — | текст опоры без кодов пунктов («B2 · типы данных» → «типы данных») |
| 9816 | `dataIzPlana` | instrumenty/shapka-uroka | нижний | — | «01.02» из плана → «2027-02-01» по учебному году (не дата — пусто) |
| 9817 | `doIzPlana` | instrumenty/shapka-uroka | нижний | — | тема прошлого урока и его итог, если записан |
| 9818 | `obyazatelnoIzPlana` | instrumenty/shapka-uroka | средний | 9815 | содержание урока и опора из плана «на деле» (нет их — значение prezhnee) |
| 9819 | `pustyeUroka` | instrumenty/shapka-uroka | средний | 9545, 9737 | поля урока (свои у урока и «Обязательно») — значения по умолчанию |
| 9820 | `znacheniyaIzPlana` | instrumenty/shapka-uroka | средний | 9808, 9814, 9816, 9817, 9818, 9819 | поля урока очищены, затем заполнены из урока плана номер i |
| 9821 | `vzyatIzPlana` | instrumenty/shapka-uroka | средний | 9767, 9784, 9785, 9808, 9809, 9820 | выбранный урок плана → тема, место, до и после, обязательно, дата |
| 9822 | `obnovitPlan` | instrumenty/shapka-uroka | средний | 9807, 9810, 9812 | курс по предмету и классу, список уроков (если план подключён) |
| 9823 | `podklyuchitPlan` | instrumenty/shapka-uroka | средний | 9812, 9821, 9822 | блок «Урок из плана» |
| 9824 | `pustoeZnachenie` | instrumenty/shapka-uroka | средний | 9738 | поле ещё не заполнено (для меню Ctrl+Alt+M) |
| 9825 | `zapolnitRazdel` | instrumenty/shapka-uroka | средний | 9545, 9767, 9784, 9824 | пустые поля раздела — примером (меню Ctrl+Alt+M) |
| 9826 | `razdelGotov` | instrumenty/shapka-uroka | средний | 9824 | в разделе нет пустых полей |
| 9827 | `nastrojkiMenu` | instrumenty/shapka-uroka | верхний | 9825, 9826 | разделы формы как экраны меню Ctrl+Alt+M |
| 9828 | `podklyuchitShablony` | instrumenty/shapka-uroka | средний | 9780, 9793, 9794, 9796 | список шаблонов и его кнопки |
| 9829 | `zapusk` | instrumenty/shapka-uroka | верхний | 9537, 9541, 9763, 9781, 9783, 9787, 9790, 9791, 9805, 9823, 9828 | загрузить ответы, нарисовать форму, повесить кнопки |
| 9830 | `yachejka` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9534, 9855 | ячейка — знак, русская клавиша, название буквы |
| 9831 | `setkaAlfavita` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9534, 9830 | сетка алфавита — все 33 русские буквы и их знаки |
| 9832 | `klavishiFinikii` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9855 | клавиши финикийского знака — какие русские буквы его дают |
| 9833 | `yachejkaFinikii` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9534, 9830, 9832 | ячейка финикийской буквы — знак, клавиши, название, предмет |
| 9834 | `setkaFinikii` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9534, 9833 | сетка финикийского письма — 22 буквы |
| 9835 | `liceRazdatki` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9534, 9831, 9834 | лицо раздатки — свой алфавит, алфавит друга, финикийский |
| 9836 | `nomerMemoslova` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | номер мемослова, в котором прячется буква (0 — нет) |
| 9837 | `klavishaKarty` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9534, 9836 | клавиша карты — латиница цветом, кириллица крупно, номер мемослова |
| 9838 | `ryadKarty` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9534, 9837 | ряд карты — клавиши одного ряда |
| 9839 | `nizhnijRyad` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9534 | нижний ряд — Win и Пробел |
| 9840 | `legendaMemoslov` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9534 | легенда — номер, мемослово, где на клавиатуре |
| 9841 | `spisokPravil` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9534 | список правил клавиатуры |
| 9842 | `oborotRazdatki` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9534, 9838, 9839, 9840, 9841 | оборот раздатки — карта клавиатуры с мемословами |
| 9843 | `razdatka` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533, 9835, 9842 | раздатка — лицо и оборот выбранных вариантов |
| 9844 | `nazhatVariant` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9843 | нажать вариант — отметить кнопку и собрать листы |
| 9845 | `vyborVarianta` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9844 | выбор варианта — кнопки на панели |
| 9846 | `moyPut` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9534 | мой путь — квадратики, где ребёнок отмечает свой выбор |
| 9847 | `kopiyaVkleyki` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9534, 9846, 9848 | копия вклейки — конспект и мой путь между линиями разреза |
| 9848 | `razrez` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9534 | разрез — пунктир с ножницами |
| 9849 | `vkleyka` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533, 9847, 9848 | вклейка — две копии на листе |
| 9850 | `shpargalka` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9527, 9533, 9841 | шпаргалка — реплики терминала из tekst.js |
| 9851 | `start` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | верхний | 9540, 9843, 9845, 9849, 9850 | старт — собрать нужный лист |
| 9852 | `pokazat` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533 | показать — открывает или прячет элемент |
| 9853 | `novoeSostoyanie` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | новое состояние — урок с самого начала |
| 9854 | `zhdat` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | ждать — выполняет действие позже, если ученик не ушёл с экрана |
| 9855 | `znak` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | знак — древний знак русской буквы в алфавите |
| 9856 | `zapisat` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9855 | записать — строка русских букв древними знаками |
| 9857 | `drugoj` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | другой алфавит — алфавит квеста |
| 9858 | `bukvaNazhatiya` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | буква нажатия — что нажал ученик — русская буква, латинская, пробел или ничего |
| 9859 | `schet` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533 | счёт — строка прогресса на панели Говоруна |
| 9860 | `vzmah` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | взмах — Говорун машет крыльями |
| 9861 | `pechatat` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9854, 9952 | печатать — выводит текст по букве, как терминал |
| 9862 | `pechatatStroki` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9863, 9949 | печатать строки — строки одна за другой с паузой |
| 9863 | `pechatatSnomera` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9854, 9861, 9949 | печатать с номера — строка за строкой, начиная с i |
| 9864 | `strazh` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533 | страж — сразу дописывает реплику в терминал квеста |
| 9865 | `strazhGovorit` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533, 9862, 9949 | страж говорит — строки печатаются в терминале квеста |
| 9866 | `klavisha` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9534, 9855 | клавиша — кнопка-картинка с русской буквой и древним знаком |
| 9867 | `klaviatura` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533, 9534, 9866 | клавиатура — рисует ряды ЙЦУКЕН в алфавите ученика |
| 9868 | `podsvetit` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9869 | подсветить — зажигает на экранных клавиатурах нажатую клавишу |
| 9869 | `zazhech` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | зажечь — клавиша на миг становится нажатой |
| 9870 | `novoePole` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533 | новое поле — поле, куда ученик набирает слово или фразу |
| 9871 | `narisovatBukvu` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9534, 9855 | нарисовать букву — буква появляется русской и превращается в древнюю |
| 9872 | `uvernulsya` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9534, 9855, 9875 | увернулся — не та буква — механизм уворачивается, знак улетает |
| 9873 | `memoslovo` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | мемослово клавиатуры, в котором прячется буква |
| 9874 | `mercat` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | мерцать — клавиши мемослова мягко мерцают на экранной клавиатуре |
| 9875 | `podskazka` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9860, 9873, 9874 | подсказка Говоруна — мемослово и мерцание его клавиш |
| 9876 | `prinyat` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9854, 9871, 9872, 9874 | принять — проверяет букву и кладёт её в поле |
| 9877 | `nazhatie` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9858, 9868, 9876 | нажатие — всё, что ученик нажимает на клавиатуре |
| 9878 | `vybratAlfavit` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9535, 9879 | выбрать алфавит — ученик берёт буквы своего листа |
| 9879 | `vojtiStol` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9533, 9859 | войти на стол — приветствие и выбор листа |
| 9880 | `novayaSmena` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9535, 9853, 9935 | новая смена — всё с начала для следующей пары |
| 9881 | `kartochkaSlova` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9534, 9856 | слово послания — древние знаки и место для русских букв |
| 9882 | `narisovatPoslanie` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533, 9859, 9881 | нарисовать послание — все слова, текущее выделено |
| 9883 | `slovoGotovo` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9535, 9860, 9882, 9884 | слово готово — подсветка и следующее слово |
| 9884 | `nachatSlovo` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9533, 9852, 9870, 9883 | начать слово — поле для текущего слова или итог послания |
| 9885 | `vojtiRasshifrovku` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | верхний | 9529, 9852, 9867, 9882, 9884 | войти в расшифровку — послание, поле и клавиатура |
| 9886 | `obrazecShrifta` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9534 | образец шрифта — карточка полочки |
| 9887 | `polochka` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9533, 9852, 9856, 9857, 9886 | полочка — какой шрифт похож на твои буквы |
| 9888 | `tikPauzy` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533, 9854, 9889 | тик паузы — оставшееся время и кнопка в конце |
| 9889 | `vhodVSistemu` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9533, 9852, 9860, 9862 | вход в систему — терминал печатает подключение, как по SSH, потом кнопка |
| 9890 | `vojtiPauzu` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | верхний | 9529, 9533, 9852, 9859, 9888 | войти в паузу — механизм думает, глаза отдыхают |
| 9891 | `frazaUchenika` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | фраза ученика — выбранный ответ другу |
| 9892 | `shagRedaktora` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9535, 9551, 9893 | шаг редактора — переходит к шагу и перерисовывает окно |
| 9893 | `obnovitRedaktor` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9533, 9852 | обновить редактор — показывает части окна по шагу |
| 9894 | `vybratShrift` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9533, 9852, 9892 | выбрать шрифт — свой древний — дальше, остальные — подсказка |
| 9895 | `spisokShriftov` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533, 9534, 9856, 9894 | список шрифтов — обычные и древние, каждый со своим образцом |
| 9896 | `knopkiFraz` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533, 9534, 9892, 9898 | кнопки фраз — три ответа другу |
| 9897 | `obrazecFrazy` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9533, 9534 | образец фразы — сколько уже набрано |
| 9898 | `nachatNabor` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9870, 9891, 9892, 9897 | начать набор — поле для фразы ответа |
| 9899 | `vojtiRedaktor` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | верхний | 9533, 9856, 9859, 9867, 9891, 9893, 9895, 9896, 9898 | войти в редактор — окно на нужном шаге |
| 9900 | `otpravit` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9935 | отправить — Говорун уносит послание, начинается квест |
| 9901 | `obnovitKvest` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9852 | показать квест — части экрана по шагу |
| 9902 | `shagKvesta` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9535, 9551, 9901 | шаг квеста — переходит к шагу |
| 9903 | `strokiHahaha` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9891 | строки хвастовства — «ха-ха-ха» и прочитанная фраза |
| 9904 | `strokaNazlo` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9856, 9857 | строка назло — реакция механизма и открытая буква |
| 9905 | `knopkiVybora` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533, 9534 | кнопки выбора — варианты точки квеста |
| 9906 | `tochka1` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9865, 9902, 9904, 9907 | точка 1 — ответ механизму |
| 9907 | `nachatPoslanieKvesta` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9533, 9534, 9856, 9857, 9867, 9870, 9876, 9908 | послание квеста — друг пишет другим алфавитом, первая буква уже открыта |
| 9908 | `zhduNabrano` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9865, 9902 | «ЖДУ» расшифровано — страж дразнится, потом точка 2 |
| 9909 | `uletet` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533, 9534, 9545, 9855 | улететь — знак улетает к другу |
| 9910 | `tochka2` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9902, 9911 | точка 2 — как передать ответ |
| 9911 | `nachatOtvet` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9533, 9852, 9857, 9867, 9870, 9900, 9912, 9913, 9915 | начать ответ — «ЛЕТИМ» новыми буквами, сразу или по букве |
| 9912 | `obrazecOtveta` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533, 9534 | образец ответа — слово «ЛЕТИМ», набранное зелёным |
| 9913 | `bukvaOtveta` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9864, 9909, 9912, 9914 | буква ответа — образец растёт, при «по одной букве» знак улетает |
| 9914 | `lovitBukvu` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9864 | страж ловит букву — дописывает её в строку «ЛОВЛЮ БУКВЫ: …» |
| 9915 | `otvetNabran` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9852, 9854, 9900, 9917 | ответ набран — по букве сразу в финал, целиком — ждём кнопку |
| 9916 | `otpravitOtvet` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9852, 9854, 9900, 9917 | отправить ответ — всё слово улетает разом |
| 9917 | `posleOtveta` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9865, 9902, 9918, 9922 | после ответа — механизм читает «ЛЕТИМ», друг даёт финикийский шифр |
| 9918 | `strokaChitaet` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | строка «читаю» — как страж прочитал «ЛЕТИМ»: целиком или по букве |
| 9919 | `finNabor` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9867, 9870, 9920, 9921 | финикийский набор — слово финикийскими буквами с образцом |
| 9920 | `bukvaFinikija` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9864, 9921 | финикийская буква — образец растёт, на первую букву страж настораживается |
| 9921 | `obrazecFinikija` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533, 9534 | образец финикийского слова — набранное зелёным |
| 9922 | `nachatDrug` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9533, 9902, 9919, 9923 | начать «Я ДРУГ» — друг просит написать механизму финикийскими буквами |
| 9923 | `drugNabran` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9865, 9902, 9924 | «Я ДРУГ» набрано — механизм узнаёт язык создателя и просит главное слово |
| 9924 | `nachatShlm` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9533, 9860, 9902, 9919, 9935 | начать ШЛМ — подсказка Говоруна и набор главного слова |
| 9925 | `vojtiKvest` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | верхний | 9529, 9533, 9859, 9865, 9901, 9902, 9903, 9905, 9906, 9910, 9927 | войти в квест — механизм хвастается или продолжаем с места |
| 9926 | `gotovoePoslanieKvesta` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533, 9856, 9857, 9907 | готовое послание квеста — «ЖДУ» уже расшифровано (для продолжения с места) |
| 9927 | `prodolzhitKvest` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9903, 9904, 9907, 9911, 9918, 9922, 9924, 9926, 9949 | продолжить квест — шаг после перехода через меню или перезагрузки |
| 9928 | `klyuchPuti` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | путь — ключ пути ученика, например «a,b» |
| 9929 | `pechatatFinikijskoe` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533, 9854 | финикийское — слово печатается справа налево |
| 9930 | `drugUletaet` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9529, 9533, 9852, 9860, 9928 | друг улетает — самолёт, история письма и путь |
| 9931 | `vojtiFinal` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | верхний | 9533, 9852, 9859, 9862, 9928, 9932 | войти в финал — очистить терминал и напечатать реплику пути |
| 9932 | `finalYantar` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533, 9854, 9862, 9933 | финал, янтарь — терминал плавно меняет цвет |
| 9933 | `finalShlm` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9929, 9934 | финал, ШЛМ — слово создателя справа налево |
| 9934 | `finalOtpuskayu` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533, 9862, 9930 | финал, «ОТПУСКАЮ» — механизм отпускает друга |
| 9935 | `perejti` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9535, 9852 | перейти — показывает экран урока |
| 9936 | `spisokEkranov` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | список экранов — для меню учителя |
| 9937 | `ekranProjden` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | экран пройден — он раньше текущего |
| 9938 | `menyuEkranov` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9538, 9935, 9936, 9937 | меню экранов — скрытое меню учителя Ctrl+Alt+M |
| 9939 | `knopki` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533, 9852, 9878, 9880, 9887, 9892, 9900, 9916, 9935 | кнопки — связывает кнопки страницы с действиями |
| 9940 | `zapusk` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | верхний | 9537, 9853, 9877, 9935, 9938, 9939 | запуск — состояние, кнопки, меню, первый экран |
| 9941 | `segodnya` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | сегодня — дата урока по-русски |
| 9942 | `audio` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | аудио — звуковой движок браузера, создаётся по первому нажатию |
| 9943 | `shum` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | шум — короткий отрезок белого шума |
| 9944 | `stuk` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9942, 9943 | стук — удар клавиши печатной машинки |
| 9945 | `zvonok` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9942 | звонок — звоночек каретки в конце строки |
| 9946 | `pokazatScenu` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533 | показать сцену — открывает одну сцену, прячет остальные |
| 9947 | `ochistitTerminal` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533 | очистить терминал — остаётся только курсор |
| 9948 | `ostanovitPechat` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533 | остановить печать — старые таймеры больше ничего не печатают |
| 9949 | `stroki` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | строки — что печатает терминал, по порядку |
| 9950 | `novayaStroka` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533 | новая строка — пустой блок перед курсором |
| 9951 | `pechatatBukvy` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9944, 9945 | печатать буквы — строка по букве со стуком |
| 9952 | `sleduyushchaya` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9953 | следующая — после паузы печатает строку n + 1 |
| 9953 | `pechatatStroku` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533, 9950, 9951, 9952 | печатать строку — номер n из списка, потом следующую |
| 9954 | `pechat` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9533, 9942, 9947, 9948, 9949, 9953 | печать — терминал печатает реплики стража и друга |
| 9955 | `pereklyuchitZvuk` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9527, 9533 | переключить звук — вкл/выкл на видном месте |
| 9956 | `sboj` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9942, 9946, 9948, 9957 | сбой — глитч около 2 секунд, затем терминал |
| 9957 | `terminal` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9946, 9947, 9948 | терминал — чёрный экран с курсором, ждёт кнопку «Печать» |
| 9958 | `titul` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9946, 9947, 9948 | титул — начало урока; «СБРОС» возвращает сюда для репетиции |
| 9959 | `perejti` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | верхний | 9956, 9957, 9958 | перейти — для меню Ctrl+Alt+M |
| 9960 | `zapolnitTeksty` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9527, 9941 | заполнить тексты — подписи из tekst.js |
| 9961 | `knopki` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | верхний | 9533, 9954, 9955, 9956, 9958 | кнопки — связывает кнопки с действиями |
| 9962 | `spisokScen` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | список сцен — для меню учителя |
| 9963 | `tekushchaya` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | текущая сцена — подсветка в меню |
| 9964 | `otkrytList` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | открыть лист — действие кнопки меню |
| 9965 | `sluzhebnoe` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9964 | служебное — ссылки на печатные листы |
| 9966 | `menyu` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9935, 9962, 9963, 9965 | меню — скрытое меню сцен Ctrl+Alt+M |
| 9967 | `start` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | верхний | 9939, 9958, 9960, 9966 | старт — приложение учителя готово к уроку |
| 9968 | `obrazec` | 10-klass/rpz-13-python-pervaya-programma | нижний | — | открыт ли образец учителя |
| 9969 | `konspektPoId` | 10-klass/rpz-13-python-pervaya-programma | нижний | — | текст конспекта ДРАКОН-ГРАФ по id |
| 9970 | `pustyeStroki` | 10-klass/rpz-13-python-pervaya-programma | средний | 9533, 9534 | n линеек для письма |
| 9971 | `grafFormuly` | 10-klass/rpz-13-python-pervaya-programma | средний | 9533, 9534, 9968, 9969, 9970 | место под ДРАКОН-ГРАФ формулы (в образце — рисунок) |
| 9972 | `tablicaPeremennyh` | 10-klass/rpz-13-python-pervaya-programma | средний | 9533, 9534, 9968 | имя · тип · что хранит · пример |
| 9973 | `vpisatPoVysote` | 10-klass/rpz-13-python-pervaya-programma | средний | 9533 | схема выше maxH — уменьшить целиком (виджет ужимает только по ширине);
// ждёт, пока высота рамки перестанет меняться (виджет дорисовывает после шрифтов) |
| 9974 | `shemaIKod` | 10-klass/rpz-13-python-pervaya-programma | средний | 9533, 9534, 9968, 9970, 9973 | ДРАКОН-схема слева, строки Python справа |
| 9975 | `zagolovokChasti` | 10-klass/rpz-13-python-pervaya-programma | средний | 9534 | номер и название части листа |
| 9976 | `storonaLista` | 10-klass/rpz-13-python-pervaya-programma | средний | 9533, 9534, 9968, 9971, 9972, 9974, 9975 | первая сторона — ДРАКОН-лист |
| 9977 | `storonaDz` | 10-klass/rpz-13-python-pervaya-programma | средний | 9533, 9534 | вторая сторона — домашнее задание |
| 9978 | `zapustit` | 10-klass/rpz-13-python-pervaya-programma | верхний | 9976, 9977 | обе стороны листа, кнопка печати |
| 9979 | `konspektPoId` | 10-klass/rpz-13-python-pervaya-programma | нижний | — | текст конспекта ДРАКОН-ГРАФ по id |
| 9980 | `risunokKonspekta` | 10-klass/rpz-13-python-pervaya-programma | средний | 9533, 9534, 9969 | конспект ДРАКОН-ГРАФ на «листе бумаги» |
| 9981 | `vpisatPoVysote` | 10-klass/rpz-13-python-pervaya-programma | верхний | 9533 | схема выше maxH — уменьшить целиком (виджет ужимает только по ширине);
// ждёт, пока высота рамки перестанет меняться (виджет дорисовывает после шрифтов) |
| 9982 | `risunokShemy` | 10-klass/rpz-13-python-pervaya-programma | средний | 9533, 9534, 9973 | ДРАКОН-схема (просмотр, шрифт кода) |
| 9983 | `blokKoda` | 10-klass/rpz-13-python-pervaya-programma | средний | 9534 | текст программы моноширинным шрифтом |
| 9984 | `tablicaSvyazki` | 10-klass/rpz-13-python-pervaya-programma | средний | 9533, 9534 | икона ДРАКОН → строка Python |
| 9985 | `gdePisat` | 10-klass/rpz-13-python-pervaya-programma | средний | 9533, 9534 | наша страница Python, иначе запасной сайт |
| 9986 | `osobayaChast` | 10-klass/rpz-13-python-pervaya-programma | средний | 9980, 9982, 9983, 9984, 9985 | что рисует слайд своего вида |
| 9987 | `narisovatSlajd` | 10-klass/rpz-13-python-pervaya-programma | средний | 9534, 9986 | заголовок, особая часть, строки |
| 9988 | `perejti` | 10-klass/rpz-13-python-pervaya-programma | средний | 9987 | на слайд n в пределах колоды |
| 9989 | `klavishi` | 10-klass/rpz-13-python-pervaya-programma | средний | 9988 | стрелки, пробел и PageUp/PageDown (пульт) |
| 9990 | `spisokDlyaMenu` | 10-klass/rpz-13-python-pervaya-programma | нижний | — | слайды для меню Ctrl+Alt+M |
| 9991 | `perejtiPoId` | 10-klass/rpz-13-python-pervaya-programma | средний | 9988 | переход из меню (id — номер слайда строкой) |
| 9992 | `zapustit` | 10-klass/rpz-13-python-pervaya-programma | верхний | 9988, 9989, 9990, 9991 | первый слайд, кнопки, клавиши, меню |
| 9993 | `sohranitKod` | instrumenty/python | средний | 9533 | записать код в localStorage; памяти нет — работаем дальше |
| 9994 | `prochitatKod` | instrumenty/python | нижний | — | сохранённый код или начальный |
| 9995 | `prochitatModul` | instrumenty/python | нижний | — | файл стандартной библиотеки Skulpt |
| 9996 | `vvod` | instrumenty/python | средний | 9527, 9533 | input() — поле ввода прямо в окне вывода, ответ по Enter |
| 9997 | `nastroit` | instrumenty/python | средний | 9527, 9995, 9996 | Skulpt — вывод, модули, ввод, Python 3 |
| 9998 | `zapustit` | instrumenty/python | средний | 9527, 9533, 9993, 9997 | выполнить код из редактора |
| 9999 | `tabulyaciya` | instrumenty/python | нижний | — | Tab в редакторе — 4 пробела, а не переход к кнопке |
| 10000 | `start` | instrumenty/python | верхний | 9533, 9993, 9994, 9998, 9999 | код в редактор, кнопки, Ctrl+Enter, меню |
| 10001 | `novayaDoska` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | табло новой смены — у каждой бригады пустые блоки, нет Светляков |
| 10002 | `knopka` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9534 | кнопка с текстом и действием |
| 10003 | `zapisat` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10012 | сохранить табло и перерисовать |
| 10004 | `plitkaBrigady` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9534, 10002, 10003, 10005 | номер, огоньки блоков, Светляки бригады |
| 10005 | `svetlyakovBrigady` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | собранный Светляк и его дублёры |
| 10006 | `panelDejstvij` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9533, 9534, 10007 | что отметить выбранной бригаде |
| 10007 | `knopkiBrigady` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9534, 10002, 10003, 10008 | блоки 1–4, «Светляк собран», «+ дублёр», «Готово» |
| 10008 | `knopkaBloka` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10002, 10003 | отметить блок k (повторное нажатие ничего не меняет) |
| 10009 | `gotovnost` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10005 | доля готовности — блоки, Светляки и дублёры всех бригад вместе |
| 10010 | `vsegoSvetlyakov` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10005 | сколько Светляков и дублёров в работе |
| 10011 | `poleZadach` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9533, 9534, 10010 | ряды видов задач; горит по ряду на каждого Светляка |
| 10012 | `narisovat` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9533, 10004, 10006, 10009, 10010, 10011 | всё табло по состоянию |
| 10013 | `novayaSmena` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10001, 10003 | чистое табло для следующего класса |
| 10014 | `imenaVidov` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | «Голос и умный дом · Текст и ответы · …» |
| 10015 | `idEkrana` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | id экрана урока |
| 10016 | `punktMenu` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | экран урока → пункт меню учителя |
| 10017 | `novoeSostoyanie` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10018 | состояние новой смены |
| 10018 | `dobavitEkrany` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | начальное состояние каждого экрана |
| 10019 | `knopka` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9534 | кнопка с текстом и действием |
| 10020 | `abzac` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9534 | блок с текстом и классом |
| 10021 | `podstavit` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | заменить {ключ} в шаблоне на значения |
| 10022 | `poryadok` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | номера вариантов со сдвигом по длине текста (верный не всегда первый, порядок не прыгает) |
| 10023 | `minut` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | сколько минут идёт смена |
| 10024 | `oshibka` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9529 | счёт ошибок для тона финала и реплика |
| 10025 | `dobavitPravilo` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9529 | правило мастерской появляется один раз |
| 10026 | `zakrytBlok` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | блок для доски (один раз) |
| 10027 | `blokDoski` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10020, 10021 | плашка «иди к доске», если блок закрыт |
| 10028 | `knopkaDalshe` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10002, 10020, 10029 | переход на следующий экран; активна, когда экран пройден |
| 10029 | `perejtiNa` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9529, 9535 | следующий экран и реплика Светляка по умолчанию |
| 10030 | `vybory` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10002, 10020, 10022, 10031, 10161 | варианты ответа (перемешаны); верный — dalee(i), неверный — объяснение |
| 10031 | `otvetit` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9535, 10024 | верно — dalee(i), неверно — ошибка с объяснением |
| 10032 | `podskazkiEkrana` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | лестница подсказок открытого экрана |
| 10033 | `klyuchPodskazki` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | у крутилок на экране 2 — своя лестница |
| 10034 | `vzyatPodskazku` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9529, 9535, 10032, 10033, 10035 | следующая ступень лестницы за одну искру |
| 10035 | `tekstPodskazki` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | ступень лестницы, «не нужна» или «искры кончились» |
| 10036 | `panel` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9533, 9534, 10033, 10037 | реплика Светляка, кнопки, правила мастерской |
| 10037 | `spisokPravil` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9533, 9534 | правила мастерской, новое — со вспышкой |
| 10038 | `ekran1` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9534, 10002, 10013, 10020, 10028, 10039, 10161 | мастер рассказывает, стажёр выбирает номер бригады |
| 10039 | `knopkaNomera` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9535, 10002 | номер бригады; первый выбор запускает часы смены |
| 10040 | `ekran2` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9534, 10020, 10028, 10041, 10045, 10053 | цепочка слуха как в «Эхо-Узле», крутилки на шумной кухне, просьбы жителей |
| 10041 | `cepochkaSluha` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10020, 10022, 10042, 10043, 10161 | блоки слуха — нажимать по порядку |
| 10042 | `opisanieBloka` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | «Микрофон (звук)» |
| 10043 | `knopkaSluha` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10002, 10044 | блок слуха; верный следующий — засчитать, иначе — подсказка |
| 10044 | `nazhatSluh` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9535, 10024 | тот ли блок следующий |
| 10045 | `kuhnya` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10002, 10020, 10046, 10052 | две крутилки и «Слушать»; Светляк слышит, если обе в своём окне |
| 10046 | `krutilka` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9534, 10002, 10020, 10047, 10050 | ручка с циферблатом, «−» и «+»; тянуть мышью — тоже крутит |
| 10047 | `ciferblat` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10020, 10048 | SVG ручки — стрелка по значению |
| 10048 | `tyanut` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9535, 10049 | поворот ручки мышью или пальцем — вверх и вправо больше |
| 10049 | `ustanovit` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | значение ручки в своих пределах |
| 10050 | `povernut` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9535, 10049 | шаг ручки кнопкой |
| 10051 | `slyshno` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | что расслышал Светляк при этих ручках |
| 10052 | `slushat` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9529, 9535, 10051 | попытка услышать просьбу на кухне |
| 10053 | `prosbyZhitelej` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10020, 10025, 10030, 10054 | ещё три просьбы и вопрос «почему две не выполнены» |
| 10054 | `strokaProsby` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9534, 10020 | просьба жителя и ответ помощника с отметкой |
| 10055 | `ekran3` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9534, 10020, 10026, 10027, 10028, 10056, 10059, 10061, 10062 | пейджер специалистов, прогноз → проверка, «кто умнее», открытие |
| 10056 | `pejdzherSpecialistov` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10020, 10057, 10161 | кнопки специалистов |
| 10057 | `knopkaSpecialista` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9535, 10002 | специалист; уже подключённый — не нажимается |
| 10058 | `imyaSpecialista` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | имя специалиста по id |
| 10059 | `prognoz` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10002, 10020, 10021, 10058, 10060, 10161 | «как думаешь, что выйдет?» — до проверки |
| 10060 | `sdelatPrognoz` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9529, 9535, 10025 | запомнить прогноз, подключить специалиста, сравнить |
| 10061 | `itogSpecialista` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9534, 10020, 10054, 10058 | что сделал подключённый специалист |
| 10062 | `kartaVoprosa` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9529, 10020, 10030 | вопрос экрана с разбором; ответ — в S[ekran].otvet |
| 10063 | `ekran4` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9534, 10020, 10028, 10065, 10066 | икона крупно — для чего она? Шесть икон подряд |
| 10064 | `variantyIkony` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | верный ответ и ответы двух других икон |
| 10065 | `zadanieIkony` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9529, 10020, 10030, 10064 | очередная икона и три варианта |
| 10066 | `vseIkony` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10020, 10067 | шесть узнанных икон с подписями — памятка |
| 10067 | `kartochkaIkony` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10020 | икона и её дело |
| 10068 | `ekran5` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9534, 10020, 10069, 10070, 10071, 10073 | схема слева, маршрут и счётчик сбоку; три маршрута, потом «шампур» |
| 10069 | `klassyMarshruta` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | пройденные блоки — зелёные |
| 10070 | `tekushchijMarshrut` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9534, 10002, 10020, 10021, 10072 | просьба, счётчик, ошибка, «следующий маршрут» |
| 10071 | `nazhatMarshrut` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9535, 10024 | верный следующий блок — в путь, иначе — подсказка |
| 10072 | `sledMarshrut` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9535 | записать число команд и начать следующий маршрут |
| 10073 | `itogMarshrutov` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10020, 10028, 10062 | сколько команд в каждом маршруте, вопрос о самом быстром, правило шампура |
| 10074 | `ekran6` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9534, 10020, 10026, 10027, 10028, 10075, 10076, 10077, 10078 | рассказ о выборе, схема с флажками, четыре просьбы — куда пойдёт |
| 10075 | `rasskazVybora` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9534 | как работает икона «Выбор» |
| 10076 | `klassyVybora` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | последний нажатый флажок и его команда — зелёные (верно) или красные (неверно) |
| 10077 | `zadanieVybora` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10020 | просьба — нажать вариант на схеме |
| 10078 | `nazhatVariant` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9529, 9535, 10024 | флажок совпал с просьбой — следующая просьба |
| 10079 | `ekran7` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9534, 10020, 10028, 10080 | схема помощника слева, вопросы по ней сбоку |
| 10080 | `voprosKapota` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9529, 10020, 10030 | очередной вопрос по схеме |
| 10081 | `ekran8` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9534, 10020, 10026, 10027, 10028, 10082, 10083, 10088 | ученик сам заполняет выводы, потом тетрадь и генератор |
| 10082 | `vsePropuski` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | все пропуски заполнены верно |
| 10083 | `shablonKonspekta` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10020, 10084 | строки конспекта; пропуски — кнопки выбора |
| 10084 | `strokaShablona` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9534, 10020, 10085 | строка с пропуском {n} — текст до, варианты, текст после |
| 10085 | `propusk` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9534, 10022, 10086 | заполненный пропуск или три варианта |
| 10086 | `knopkaSlova` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10002, 10087 | слово-кандидат для пропуска |
| 10087 | `zapolnit` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9529, 9535, 10024 | верное слово — в пропуск, неверное — подсказка, где это было |
| 10088 | `tetradIGenerator` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9534, 10002, 10020, 10089, 10090, 10161 | шаги, готовый текст, копирование, генератор, «сделал» |
| 10089 | `otmetitTetrad` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9535, 10025 | текст и схема в тетради — новое правило «готово после проверки» |
| 10090 | `skopirovatKonspekt` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9529, 9535 | текст конспекта — в буфер обмена (нет буфера — ничего) |
| 10091 | `ekran9` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9534, 10020, 10021, 10028, 10092, 10094, 10098, 10099, 10101 | карточки моделей, сборка, ★ дублёр |
| 10092 | `kartochkiModelej` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10020, 10093 | семь карточек: кто сделал, для чего, чем силён |
| 10093 | `kartochkaModeli` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9534, 10020 | карточка одной модели |
| 10094 | `sborka` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9534, 10020, 10095 | для каждого вида задач — выбор модели; pole — набор, pNe — отказы |
| 10095 | `strokaVida` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10002, 10020, 10096 | вид задачи и кнопки моделей; чужая модель — отказ «не моё дело» |
| 10096 | `postavitModel` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9535, 10021, 10097 | модель подходит виду и не проверяет сама себя — поставить, иначе — её отказ |
| 10097 | `samaSebya` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10021, 10025 | на проверку нельзя ставить ту же модель, что пишет программы |
| 10098 | `sobrano` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | у всех видов задач есть модель |
| 10099 | `raznyhModelej` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | сколько разных моделей под капотом |
| 10100 | `otlichij` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | сколько видов задач у дублёра закрыто другой моделью |
| 10101 | `dubler` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10020, 10094, 10098, 10100 | ★ резерв для быстрых — другой состав |
| 10102 | `ekran10` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9534, 10020, 10023, 10026, 10027, 10028, 10103, 10104, 10114 | два заказа через общий файл и посредника; при нехватке времени — один |
| 10103 | `speshim` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9535, 10002, 10020 | мастер предлагает пропустить второй заказ |
| 10104 | `tekushchijZakaz` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10002, 10020, 10105, 10112, 10161 | заказ, его шаг и варианты действий |
| 10105 | `variantyShaga` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10106, 10107 | готовые варианты шага или «действие → модель» |
| 10106 | `poAlfavitu` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | порядок вариантов по тексту (верный не всегда первый) |
| 10107 | `variantyModelej` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10021, 10108, 10110 | своя модель из сборки (верно) и до двух моделей, которых этому не учили (неверно) |
| 10108 | `dobavitChuzhuyu` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10109 | модель, которую этому не учили, — неверный вариант (всего не больше трёх) |
| 10109 | `chuzhojVariant` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10021, 10111 | неверный вариант — модель и её отказ |
| 10110 | `modelPoId` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | карточка модели по id (нет — заглушка) |
| 10111 | `imyaVida` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | название вида задач по id |
| 10112 | `vypolnitShag` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9529, 9535, 10024, 10025, 10113 | верно — строка в общий файл и следующий шаг, неверно — объяснение |
| 10113 | `sledShag` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | следующий шаг заказа или следующий заказ |
| 10114 | `okoshkoFajla` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10020 | общий файл — строки «кто: что» |
| 10115 | `ekran11` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9534, 10020, 10116, 10117, 10119 | сломанная схема слева, шаги ремонта сбоку; после ремонта — эталон |
| 10116 | `klassyRemonta` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | найденная поломка подсвечена |
| 10117 | `shagRemonta` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10020, 10028, 10030, 10118 | что делать на этом шаге ремонта |
| 10118 | `zakonchitRemont` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9529 | схема починена — открыть эталон для сверки |
| 10119 | `nazhatRemont` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9535, 10024 | шаг 1 — найти блок не на месте, шаг 2 — место, куда он встаёт |
| 10120 | `ekran12` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9534, 10020, 10121, 10122, 10125 | вопросы по своей ДРАКОН-ГРАФ-схеме, сборка вывода, ДЗ и концовка |
| 10121 | `voprosItoga` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9529, 10020, 10030 | вопрос по схеме в тетради |
| 10122 | `sobratVyvod` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10020, 10022, 10123, 10161 | части вывода (с лишними) — нажимать по порядку |
| 10123 | `knopkaChasti` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10002, 10124 | часть вывода; уже взятая — серая |
| 10124 | `vzyatChast` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9535, 10024 | следующая по порядку часть — в вывод, иначе — подсказка |
| 10125 | `final` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10020, 10126 | вывод — в тетрадь, мост, ДЗ, концовка по скрытому счёту |
| 10126 | `koncovka` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | тон финала по искрам и ошибкам |
| 10127 | `pokazatEkran` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9533, 10036, 10128 | построить экран заново по состоянию и показать только его |
| 10128 | `shapka` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9533, 10023, 10129 | экран, точки, часы, искры, звёзды, бригада |
| 10129 | `tochki` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10130 | точки всех экранов для шапки |
| 10130 | `tochkaEkrana` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | точка в шапке — пройден, открыт, впереди |
| 10131 | `novayaSmena` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9535, 10017 | начать заново для следующего стажёра |
| 10132 | `zapolnenie` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 10133, 10134, 10135, 10136, 10137, 10139, 10140, 10141, 10142, 10144, 10145 | данные по умолчанию для пропущенных экранов (меню учителя) |
| 10133 | `zap1` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | номер бригады и часы |
| 10134 | `zap2` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10025 | слух, крутилки и вопрос пройдены |
| 10135 | `zap3` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10025, 10026 | оба специалиста испробованы, ответ верный |
| 10136 | `zap4` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | все иконы узнаны |
| 10137 | `zap5` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10138 | три маршрута пройдены, ответ верный |
| 10138 | `dlinaPuti` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | число команд маршрута |
| 10139 | `zap6` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10026 | все просьбы разведены по вариантам |
| 10140 | `zap7` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | вопросы под капотом пройдены |
| 10141 | `zap8` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10025, 10026 | пропуски заполнены, конспект в тетради |
| 10142 | `zap9` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10099, 10143 | Светляк собран из первых подходящих моделей |
| 10143 | `pervayaModel` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | первая модель, которая подходит виду задач (кроме krome) |
| 10144 | `zap10` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10025, 10026 | заказы выполнены |
| 10145 | `zap11` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | схема починена |
| 10146 | `pejdzherMastera` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9529, 9535 | пейджер — общий совет мастера, без искр |
| 10147 | `obnovitChasy` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 10128 | часы в шапке раз в полминуты |
| 10148 | `strokaModeli` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | строка таблицы — модель, кто сделал, упор, роль у нас |
| 10149 | `zapolnitList` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 10148 | схема-эталон, тексты конспектов, таблица моделей |
| 10150 | `svgEl` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | элемент SVG с атрибутами |
| 10151 | `stroki` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10152 | текст иконы по строкам не длиннее n знаков |
| 10152 | `dobavitSlovo` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | слово — в последнюю строку, если влезает, иначе в новую |
| 10153 | `tochki` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 10154 | контур иконы по её типу (центр x, верх y) |
| 10154 | `para` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | точка [x, y] → «x,y» для SVG |
| 10155 | `kontur` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10129, 10150 | фигура иконы — овал, прямоугольник или многоугольник |
| 10156 | `nadpis` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10150, 10151 | текст иконы по центру, в одну-три строки |
| 10157 | `liniya` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10150, 10154 | ломаная по точкам |
| 10158 | `metka` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10150 | подпись «Да» / «Нет» у развилки |
| 10159 | `novayaRaskladka` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | накопитель раскладки — узлы, линии, подписи, правый край |
| 10160 | `postavit` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9551 | узел в точку (x — центр, y — верх) |
| 10161 | `ryad` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9551 | простые шаги столбиком под точкой (x, y); возвращает низ последнего |
| 10162 | `prostoj` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10160 | ввод, действие, вывод — линия сверху и икона |
| 10163 | `vopros` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 10158, 10161, 10162 | развилка — «да» вниз по шампуру, «нет» вправо в ветку и обратно ниже ветки |
| 10164 | `vybor` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 10162, 10165 | выбор — шина, варианты столбцами, общий стык ниже самого длинного |
| 10165 | `variant` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10160, 10161 | флажок варианта и его шаги; низ запоминается для стыка |
| 10166 | `rasstavit` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10159, 10160, 10161, 10162 | заголовок, шаги по шампуру, конец |
| 10167 | `stil` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | оформление схемы (один раз на страницу) |
| 10168 | `gruppaUzla` | 5-klass/iiib-08-ii-pomoshchniki | средний | 10150, 10155, 10156 | икона с надписью; нажимается, если задан najat |
| 10169 | `narisovat` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9533, 10150, 10157, 10166, 10167, 10168 | схема в элемент el (содержимое заменяется) |
| 10170 | `ikona` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9533, 10150, 10167, 10168 | одна икона крупно (азбука икон) |
| 10171 | `kartochkaSleda` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | один след из досье; ложный след — записка |
| 10172 | `kartochkaMifa` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | утверждение, ответ раскрывается щелчком |
| 10173 | `postroitDosye` | 6-klass/iiib-13-zashchita-akkauntov | верхний | 10171, 10172 | следы, вопросы, мифы и шаблон генератора |
| 10174 | `prostoj` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | открыт ли лист с подсказкой |
| 10175 | `strokaTreka` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | строка карты; в простом листе — трек и сервис заполнены |
| 10176 | `risovatTreki` | 6-klass/iiib-13-zashchita-akkauntov | средний | 10174, 10175 | шапка «трек → сервис → защита → риск» и три строки |
| 10177 | `risovatBatarejku` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | пять пустых делений и плюс |
| 10178 | `risovatSpiski` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | чек-лист и задания домой |
| 10179 | `risovatGraf` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | три схемы конспекта — по своим местам |
| 10180 | `pechatProstogo` | 6-klass/iiib-13-zashchita-akkauntov | средний | 10174 | открыть лист с подсказкой и напечатать |
| 10181 | `risovatList` | 6-klass/iiib-13-zashchita-akkauntov | верхний | 10174, 10176, 10177, 10178, 10179, 10180 | всё на листе и кнопки печати |
| 10182 | `punktMifa` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | ключ к карточке «правда или выдумка» |
| 10183 | `postroitShpargalku` | 6-klass/iiib-13-zashchita-akkauntov | верхний | 10182 | ключи и сверка из общих текстов урока |
| 10184 | `znachenie` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | текст из TEKST по пути «paroli.vyvod» |
| 10185 | `podstavitTeksty` | 6-klass/iiib-13-zashchita-akkauntov | средний | 9533, 10184 | элементы с data-t получают текст урока |
| 10186 | `zapolnitSpisok` | 6-klass/iiib-13-zashchita-akkauntov | средний | 9533 | пункты списка из массива строк |
| 10187 | `podstavitSpiski` | 6-klass/iiib-13-zashchita-akkauntov | средний | 9533, 10184, 10186 | элементы с data-spisok получают пункты |
| 10188 | `kadr` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | один кадр комикса |
| 10189 | `risovatKadry` | 6-klass/iiib-13-zashchita-akkauntov | средний | 10188 | кадры комикса по номерам из data-kadry |
| 10190 | `karta` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | карточка «правда или выдумка»; ответ — по щелчку |
| 10191 | `risovatMify` | 6-klass/iiib-13-zashchita-akkauntov | средний | 10190 | четыре карточки П-16 |
| 10192 | `stroka` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | строка таблицы из ячеек (th — для шапки) |
| 10193 | `tablica` | 6-klass/iiib-13-zashchita-akkauntov | средний | 10192 | шапка и строки в таблицу id |
| 10194 | `pary` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | из списка записей — строки из двух полей |
| 10195 | `risovatTablicy` | 6-klass/iiib-13-zashchita-akkauntov | средний | 10186, 10193, 10194 | образец треков, защита, единые ID, правила пароля |
| 10196 | `vpisat` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | высокая схема вписывается в слайд по высоте |
| 10197 | `slajdGrafa` | 6-klass/iiib-13-zashchita-akkauntov | средний | 10196 | слайд одной схемы конспекта — рисунок и что за схема, из чего, зачем |
| 10198 | `risovatGrafSlajdy` | 6-klass/iiib-13-zashchita-akkauntov | средний | 10197 | каждая схема конспекта — на своё место graf-1…graf-3 |
| 10199 | `skrytye` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | ещё не показанные по щелчку элементы слайда |
| 10200 | `pokazat` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | показывает слайд n |
| 10201 | `vpered` | 6-klass/iiib-13-zashchita-akkauntov | средний | 10199, 10200 | следующий щелчок слайда или следующий слайд |
| 10202 | `nazad` | 6-klass/iiib-13-zashchita-akkauntov | средний | 10200 | предыдущий слайд |
| 10203 | `klavisha` | 6-klass/iiib-13-zashchita-akkauntov | средний | 10201, 10202 | стрелки, пробел, PageUp/PageDown |
| 10204 | `postroit` | 6-klass/iiib-13-zashchita-akkauntov | средний | 10185, 10187, 10189, 10191, 10195, 10198 | все тексты, кадры, карточки, таблицы и схемы |
| 10205 | `nachat` | 6-klass/iiib-13-zashchita-akkauntov | верхний | 10200, 10201, 10202, 10203, 10204 | подготовить слайды и кнопки |
| 10206 | `novoeSostoyanie` | 8-klass/iiib-09-restavraciya | нижний | — | пустое состояние смены |
| 10207 | `minutOtStarta` | 8-klass/iiib-09-restavraciya | нижний | — | целых минут от начала испытания 1 (до старта — 0) |
| 10208 | `zapisatShag` | 8-klass/iiib-09-restavraciya | средний | 9535, 9551, 10207 | шаг схемы «Экспертиза» → в журнал с минутой и в строку статуса |
| 10209 | `ochki` | 8-klass/iiib-09-restavraciya | средний | 10232 | очки многоборья по сданным испытаниям, прогонам и задачам |
| 10210 | `proveritPorog` | 8-klass/iiib-09-restavraciya | верхний | 10207, 10229 | прошло porogSerediny минут, «Середины» не сданы — они становятся ★ (решение автора 5) |
| 10211 | `obnovitStatus` | 8-klass/iiib-09-restavraciya | верхний | 10207, 10209 | строка статуса сверху |
| 10212 | `postroitKody` | 8-klass/iiib-09-restavraciya | средний | 9535, 10214 | кнопки кодов экспертов |
| 10213 | `postroitGipotezy` | 8-klass/iiib-09-restavraciya | средний | 9535, 10214 | кнопки гипотез |
| 10214 | `postroitStart` | 8-klass/iiib-09-restavraciya | средний | 10212, 10213 | экран старта заново по состоянию |
| 10215 | `nachatIspytaniya` | 8-klass/iiib-09-restavraciya | средний | 10208, 10244 | старт часов и переход к сетке |
| 10216 | `kletkaYarkosti` | 8-klass/iiib-09-restavraciya | средний | 10220 | ячейка таблицы с числом и серым цветом |
| 10217 | `tablicaYarkosti` | 8-klass/iiib-09-restavraciya | средний | 10216 | картинка (или функция клетки и размер) → таблица с серыми клетками |
| 10218 | `narisovatIshodnik` | 8-klass/iiib-09-restavraciya | средний | 10217 | исходник 4 × 4 в таблицу id |
| 10219 | `narisovatPrimer` | 8-klass/iiib-09-restavraciya | средний | 10217 | разобранный пример — картинка 2 × 2, результат и пояснения |
| 10220 | `cvet` | 8-klass/iiib-09-restavraciya | нижний | — | яркость 0–8 → серый цвет |
| 10221 | `proveritKletku` | 8-klass/iiib-09-restavraciya | средний | 10220 | поле ввода → отметка верно/неверно, цвет, запись в состояние |
| 10222 | `sleduyushcheePole` | 8-klass/iiib-09-restavraciya | нижний | — | после цифры — фокус на следующую клетку |
| 10223 | `kletkaVvoda` | 8-klass/iiib-09-restavraciya | верхний | 10221, 10222, 10226 | клетка таблицы с полем ввода |
| 10224 | `kletkaVerna` | 8-klass/iiib-09-restavraciya | нижний | — | в клетке (i, j) испытания стоит верное число |
| 10225 | `skolkoVerno` | 8-klass/iiib-09-restavraciya | средний | 10224 | число верных клеток испытания |
| 10226 | `proveritSetku` | 8-klass/iiib-09-restavraciya | средний | 9535, 10225, 10227 | все клетки верны → испытание сдано (минута в журнал) |
| 10227 | `sdatIspytanie` | 8-klass/iiib-09-restavraciya | средний | 10207, 10208, 10229 | отметить сдачу, решить про «Середины» по порогу |
| 10228 | `pokazatPodskazku` | 8-klass/iiib-09-restavraciya | средний | 9535 | следующая подсказка испытания (−1 очко) |
| 10229 | `pokazatSetku` | 8-klass/iiib-09-restavraciya | нижний | — | кнопки перехода с испытаний 1 и 2, пометки ★ |
| 10230 | `postroitFoto` | 8-klass/iiib-09-restavraciya | средний | 9535, 10231 | выбор фото и ссылки на файлы |
| 10231 | `ssylkaFajla` | 8-klass/iiib-09-restavraciya | нижний | — | ссылка «скачать» на файл фото |
| 10232 | `progonGotov` | 8-klass/iiib-09-restavraciya | нижний | — | у прогона есть вердикт и слово |
| 10233 | `knopkaVerdikta` | 8-klass/iiib-09-restavraciya | средний | 9535, 10237 | одна кнопка вердикта v у прогона id |
| 10234 | `knopkiVerdikta` | 8-klass/iiib-09-restavraciya | средний | 10233 | кнопки вердиктов прогона |
| 10235 | `vseProgony` | 8-klass/iiib-09-restavraciya | средний | 10232 | все прогоны протокола заполнены |
| 10236 | `poleSlova` | 8-klass/iiib-09-restavraciya | средний | 9535, 10237 | одно слово к прогону |
| 10237 | `postroitProgony` | 8-klass/iiib-09-restavraciya | средний | 10232, 10234, 10235, 10236 | строки протокола и кнопка «Вскрыть подлинник» |
| 10238 | `vskryt` | 8-klass/iiib-09-restavraciya | средний | 10208 | показать подлинник выбранного фото |
| 10239 | `postroitObratnuyu` | 8-klass/iiib-09-restavraciya | средний | 9535, 10240 | поля обратной задачи с проверкой |
| 10240 | `otmetka` | 8-klass/iiib-09-restavraciya | нижний | — | ✔ / ✘ / пусто для ответа задачи |
| 10241 | `podskazkaObratnoj` | 8-klass/iiib-09-restavraciya | средний | 9535 | следующая ступень лестницы подсказок |
| 10242 | `mozhnoZakonchit` | 8-klass/iiib-09-restavraciya | средний | 10235 | протокол, вывод (≥ 6 слов) и обе галочки |
| 10243 | `pokazatFinal` | 8-klass/iiib-09-restavraciya | средний | 10207, 10209 | блок «Протокол эксперта» |
| 10244 | `perejtiNa` | 8-klass/iiib-09-restavraciya | средний | 9535, 10230, 10237, 10239, 10242, 10243 | показать экран, сохранить |
| 10245 | `zapolnitZagolovok` | 8-klass/iiib-09-restavraciya | нижний | — | название и правило испытания k ('Sosed' / 'Serediny') |
| 10246 | `postroitVse` | 8-klass/iiib-09-restavraciya | верхний | 9561, 10218, 10219, 10245, 10275 | тексты, схемы, сетки |
| 10247 | `privyazatKnopki` | 8-klass/iiib-09-restavraciya | верхний | 9535, 10215, 10228, 10238, 10241, 10244, 10248, 10250 | обработчики кнопок и полей |
| 10248 | `privyazatItog` | 8-klass/iiib-09-restavraciya | средний | 9525, 9535, 10242 | поля вывода, галочки, кнопка «Протокол готов» |
| 10249 | `vosstanovitPolya` | 8-klass/iiib-09-restavraciya | верхний | 10226 | значения полей из состояния |
| 10250 | `novayaSmena` | 8-klass/iiib-09-restavraciya | средний | 10206 | чистое состояние для следующей пары |
| 10251 | `zapolnitStart` | 8-klass/iiib-09-restavraciya | нижний | — | код, гипотеза и старт часов по умолчанию (служебное меню) |
| 10252 | `zapolnenie` | 8-klass/iiib-09-restavraciya | верхний | 10251, 10253 | данные по умолчанию для пропущенных экранов (меню Ctrl+Alt+M) |
| 10253 | `zapolnitSetku` | 8-klass/iiib-09-restavraciya | средний | 10207 | эталон во все клетки испытания (служебное меню) |
| 10254 | `zapolnitHod` | 8-klass/iiib-09-restavraciya | нижний | — | таблица хода урока с нарастающими минутами |
| 10255 | `zapolnitSetku` | 8-klass/iiib-09-restavraciya | нижний | — | таблица ответов испытания kak |
| 10256 | `zapolnitOtvety` | 8-klass/iiib-09-restavraciya | верхний | 10253 | сетки, обратная задача, пороги |
| 10257 | `zapolnitList` | 8-klass/iiib-09-restavraciya | нижний | — | конспект ДРАКОН-ГРАФ для печати (схемы — картинками из kartinki/, их снимает shemy_png.py по tekst.js) |
| 10258 | `sluchajnoe` | 8-klass/iiib-09-restavraciya | нижний | — | генератор псевдослучайных чисел от зерна (один код — одна и та же картинка) |
| 10259 | `sl` | 8-klass/iiib-09-restavraciya | нижний | — | следующее псевдослучайное число 0…1 генератора g |
| 10260 | `pryamougolnik` | 8-klass/iiib-09-restavraciya | средний | 10220 | залитый прямоугольник цветом |
| 10261 | `mnogougolnik` | 8-klass/iiib-09-restavraciya | средний | 10220 | залитый многоугольник по точкам [[x, y], …] |
| 10262 | `nebo` | 8-klass/iiib-09-restavraciya | средний | 10260 | небо и земля сцены |
| 10263 | `dom` | 8-klass/iiib-09-restavraciya | средний | 9552, 10260, 10261, 10262 | дом с крышей, окнами и деревом |
| 10264 | `mayak` | 8-klass/iiib-09-restavraciya | средний | 10260, 10261, 10262 | маяк на скале у моря |
| 10265 | `most` | 8-klass/iiib-09-restavraciya | средний | 9552, 10260, 10262 | каменный мост через реку |
| 10266 | `gory` | 8-klass/iiib-09-restavraciya | средний | 10260, 10261, 10262 | горы со снежными вершинами и озеро |
| 10267 | `narisovatScenu` | 8-klass/iiib-09-restavraciya | средний | 10263, 10264, 10265, 10266 | сцена по виду |
| 10268 | `sepiya` | 8-klass/iiib-09-restavraciya | средний | 10259 | перевести пиксели в старую коричневатую фотографию с зерном |
| 10269 | `carapiny` | 8-klass/iiib-09-restavraciya | средний | 9552, 10259 | светлые царапины и тёмные пятна |
| 10270 | `ugol` | 8-klass/iiib-09-restavraciya | средний | 10261 | оторванный угол — белая бумага на месте части снимка |
| 10271 | `umenshit` | 8-klass/iiib-09-restavraciya | нижний | — | уменьшить картинку вдвое — мелкая и мутная, как старый снимок |
| 10272 | `isporchennaya` | 8-klass/iiib-09-restavraciya | верхний | 10258, 10267, 10268, 10269, 10270, 10271 | холст со старой испорченной картинкой (вид сцены, зерно) |
| 10273 | `skachat` | 8-klass/iiib-09-restavraciya | нижний | — | сохранить холст файлом PNG |
| 10274 | `novoeSostoyanie` | 8-klass/iiib-09-restavraciya | нижний | — | состояние новой смены |
| 10275 | `vidKletki` | 8-klass/iiib-09-restavraciya | нижний | — | какая клетка 7×7 — 'ishodnaya' (обе координаты чётные), 'liniya' или 'kvadrat' |
| 10276 | `staraya` | 8-klass/iiib-09-restavraciya | нижний | — | яркость старой клетки 4×4 |
| 10277 | `poSosedu` | 8-klass/iiib-09-restavraciya | средний | 10276 | верная клетка 7×7 по ближайшему соседу — копия старой (⌊i/2⌋, ⌊j/2⌋) |
| 10278 | `billinejno` | 8-klass/iiib-09-restavraciya | средний | 10276 | верная клетка 7×7 по билинейной — среднее старых соседей (одна, две или четыре клетки) |
| 10279 | `klyuch` | 8-klass/iiib-09-restavraciya | нижний | — | имя клетки «i,j» для хранения ввода |
| 10280 | `minutOtStarta` | 8-klass/iiib-09-restavraciya | нижний | — | сколько минут прошло от старта экспертизы (по часам ученического ноутбука) |
| 10281 | `knopka` | 8-klass/iiib-09-restavraciya | средний | 9534 | кнопка с текстом и действием |
| 10282 | `abzac` | 8-klass/iiib-09-restavraciya | средний | 9534 | абзац текста с классом |
| 10283 | `pole` | 8-klass/iiib-09-restavraciya | средний | 9534 | поле ввода с подсказкой, значением и действием при вводе |
| 10284 | `zagolovok` | 8-klass/iiib-09-restavraciya | средний | 9534 | заголовок раздела экрана |
| 10285 | `otmetka` | 8-klass/iiib-09-restavraciya | верхний | 9534 | строка «✓ сделано» или «… впереди» для чекера |
| 10286 | `soobshchit` | 8-klass/iiib-09-restavraciya | нижний | — | короткое сообщение под действием (ок — зелёное, иначе розовое) |
| 10287 | `cvetKletki` | 8-klass/iiib-09-restavraciya | нижний | — | серый цвет по яркости 0…100 |
| 10288 | `risunokSetki` | 8-klass/iiib-09-restavraciya | средний | 9534, 10287 | холст с картинкой из клеток (размер n, функция яркости) |
| 10289 | `podpisannyjRisunok` | 8-klass/iiib-09-restavraciya | средний | 9534 | картинка с подписью снизу |
| 10290 | `chisloVvoda` | 8-klass/iiib-09-restavraciya | нижний | — | число из клетки ввода или NaN |
| 10291 | `yachejkaSoseda` | 8-klass/iiib-09-restavraciya | средний | 9534, 9535, 10275, 10276, 10277, 10279, 10287 | клетка таблицы соседа — старая (число) или поле ввода |
| 10292 | `tablicaSoseda` | 8-klass/iiib-09-restavraciya | средний | 9534, 10291 | таблица 7×7 для ближайшего соседа |
| 10293 | `oshibkiStroki` | 8-klass/iiib-09-restavraciya | средний | 10275, 10277, 10279, 10290 | клетки строки i, где ввод не совпал с соседом |
| 10294 | `proveritStroku` | 8-klass/iiib-09-restavraciya | средний | 9535, 10286, 10293, 10338 | проверить текущую строку соседа; верно — следующая строка |
| 10295 | `bilRukami` | 8-klass/iiib-09-restavraciya | средний | 10279 | клетки, которые ученик считает сам |
| 10296 | `bilNeverna` | 8-klass/iiib-09-restavraciya | средний | 10278, 10290 | клетка билинейной посчитана неверно |
| 10297 | `vSkobkah` | 8-klass/iiib-09-restavraciya | нижний | — | «(i,j)» для сообщения |
| 10298 | `poleBil` | 8-klass/iiib-09-restavraciya | средний | 9534, 9535, 10275, 10283 | поле ввода для клетки билинейной (i, j) |
| 10299 | `proveritBil` | 8-klass/iiib-09-restavraciya | средний | 9535, 10286, 10295, 10296, 10297, 10338 | проверить три клетки билинейной; верно — алгоритм достраивает остальные |
| 10300 | `blokBil` | 8-klass/iiib-09-restavraciya | средний | 9534, 10207, 10282, 10284, 10301, 10302 | блок второго алгоритма — по времени от старта (решение автора № 4) |
| 10301 | `reshenieUchitelya` | 8-klass/iiib-09-restavraciya | средний | 9534, 9535, 10207, 10281, 10282, 10338 | прошло больше 18 минут — второй алгоритм даёт или нет учитель |
| 10302 | `zadanieBil` | 8-klass/iiib-09-restavraciya | средний | 9534, 10281, 10282, 10295, 10298, 10299 | три клетки руками (по строке, по столбцу, по квадрату) и проверка |
| 10303 | `voprosyZhetonov` | 8-klass/iiib-09-restavraciya | нижний | — | вопросы этапа 3 — откуда взялась клетка (билинейная — если её давали) |
| 10304 | `knopkaZhetona` | 8-klass/iiib-09-restavraciya | средний | 9529, 9535, 10281, 10338 | кнопка жетона для вопроса |
| 10305 | `strokaZhetonov` | 8-klass/iiib-09-restavraciya | средний | 9534, 10282, 10304, 10307 | вопрос и три жетона |
| 10306 | `zhetonyVerny` | 8-klass/iiib-09-restavraciya | средний | 10303, 10307 | все вопросы жетонов отвечены верно |
| 10307 | `zhetonVeren` | 8-klass/iiib-09-restavraciya | нижний | — | на вопрос жетона дан верный ответ |
| 10308 | `tekushchayaOperaciya` | 8-klass/iiib-09-restavraciya | средний | 10309 | первая незаписанная операция (все записаны — '') |
| 10309 | `operaciyaZapisana` | 8-klass/iiib-09-restavraciya | нижний | — | в протоколе операции есть итог («не умеет» или жетон + слово) |
| 10310 | `kartaOperacii` | 8-klass/iiib-09-restavraciya | средний | 9534, 10282, 10284, 10308, 10309, 10311, 10317 | карточка операции — прогноз, «Студия», вердикт, слово |
| 10311 | `shagiOperacii` | 8-klass/iiib-09-restavraciya | средний | 10282, 10312, 10313, 10316 | шаги текущей операции по схеме «Экспертиза»: прогноз → «Студия» → вердикт → слово |
| 10312 | `shagStudii` | 8-klass/iiib-09-restavraciya | средний | 9534, 10281, 10282, 10316, 10325 | просьба для «Студии» с кнопкой копирования и выбор «справилась / не умеет» |
| 10313 | `shagSlova` | 8-klass/iiib-09-restavraciya | средний | 9534, 9535, 10281, 10283, 10314 | одно слово — что именно угадал или выдумал (без слова не засчитано) |
| 10314 | `zapisatSlovo` | 8-klass/iiib-09-restavraciya | средний | 9535, 10315, 10341 | засчитать операцию, если слово есть |
| 10315 | `alertNet` | 8-klass/iiib-09-restavraciya | средний | 9529 | напоминание в облачке помощника, что слово обязательно |
| 10316 | `ryadVyborov` | 8-klass/iiib-09-restavraciya | средний | 9534, 9535, 10281, 10344 | ряд кнопок-вариантов; выбор записывается действием и перестраивает экран |
| 10317 | `strokaProtokola` | 8-klass/iiib-09-restavraciya | нижний | — | итог операции одной строкой |
| 10318 | `polyaZadachi` | 8-klass/iiib-09-restavraciya | средний | 9534, 9535, 10283 | четыре поля обратной задачи |
| 10319 | `proveritZadachu` | 8-klass/iiib-09-restavraciya | средний | 9529, 9535, 10286, 10320, 10321, 10341 | проверить ответы задачи; все верны — задача решена |
| 10320 | `otvetNeveren` | 8-klass/iiib-09-restavraciya | средний | 10290 | ответ на вопрос задачи неверный |
| 10321 | `tekstVoprosa` | 8-klass/iiib-09-restavraciya | нижний | — | текст вопроса задачи |
| 10322 | `blokZadachi` | 8-klass/iiib-09-restavraciya | средний | 9534, 10281, 10282, 10284, 10318, 10319, 10323 | обратная задача и ★ для быстрых |
| 10323 | `blokZvezdy` | 8-klass/iiib-09-restavraciya | средний | 9534, 9535, 10281, 10282, 10283, 10286 | ★-задание — формулы для n×n; ответ открывается после записи |
| 10324 | `tekstPodpisi` | 8-klass/iiib-09-restavraciya | нижний | — | подпись под обработанным фото с кодом эксперта |
| 10325 | `skopirovat` | 8-klass/iiib-09-restavraciya | средний | 9529 | скопировать текст в буфер; не вышло — показать его в облачке |
| 10326 | `blokAvtorstva` | 8-klass/iiib-09-restavraciya | средний | 9534, 9535, 10281, 10282, 10284, 10324, 10325, 10327, 10341 | подпись «обработано ИИ» и сохранение картинки для занятия 10 |
| 10327 | `galochka` | 8-klass/iiib-09-restavraciya | средний | 9534, 9535, 10350 | флажок с подписью; изменение записывается действием |
| 10328 | `blokVyvoda` | 8-klass/iiib-09-restavraciya | средний | 9534, 9535, 10281, 10282, 10284, 10329 | вывод своими словами и сдача протокола |
| 10329 | `sdatProtokol` | 8-klass/iiib-09-restavraciya | средний | 9529, 9535, 10341 | протокол сдан, если вывод не короче 20 знаков |
| 10330 | `zapisana` | 8-klass/iiib-09-restavraciya | средний | 10309 | операция записана в протокол (для фильтра) |
| 10331 | `blokProtokola` | 8-klass/iiib-09-restavraciya | средний | 9534, 10282, 10284, 10317, 10330 | «Мой протокол» — всё записанное экспертом |
| 10332 | `blokKonspekta` | 8-klass/iiib-09-restavraciya | средний | 9534, 10281, 10282, 10284, 10325 | конспект ДРАКОН-ГРАФ урока в тетрадь и вход в генератор (после сдачи протокола) |
| 10333 | `postroitE1` | 8-klass/iiib-09-restavraciya | средний | 9533, 9534, 10250, 10281, 10282, 10334, 10335, 10337, 10343, 10350 | бюро экспертизы — код, старт, гипотеза, картинка |
| 10334 | `blokKoda` | 8-klass/iiib-09-restavraciya | средний | 9534, 9535, 10281, 10284, 10333 | выбор кода эксперта; выбор запускает часы экспертизы |
| 10335 | `blokGipotezy` | 8-klass/iiib-09-restavraciya | средний | 9534, 10282, 10284, 10316 | гипотеза бюро до проверки |
| 10336 | `vidSceny` | 8-klass/iiib-09-restavraciya | нижний | — | сцена картинки по коду эксперта (у соседей разные) |
| 10337 | `blokKartinki` | 8-klass/iiib-09-restavraciya | средний | 9534, 9535, 10281, 10282, 10284, 10333, 10336 | испорченная картинка эксперта и кнопка «Скачать» |
| 10338 | `postroitE2` | 8-klass/iiib-09-restavraciya | средний | 9533, 9534, 10282, 10300, 10306, 10339, 10340, 10343, 10350 | увеличение руками — сосед, второй алгоритм по времени, жетоны |
| 10339 | `blokSoseda` | 8-klass/iiib-09-restavraciya | средний | 9534, 10276, 10281, 10282, 10284, 10288, 10289, 10292, 10294 | таблица ближайшего соседа и проверка строки |
| 10340 | `blokSravneniya` | 8-klass/iiib-09-restavraciya | средний | 9534, 10276, 10277, 10278, 10284, 10288, 10289, 10303, 10305 | три картинки рядом и вопросы жетонов (этап 3 — затруднение) |
| 10341 | `postroitE3` | 8-klass/iiib-09-restavraciya | средний | 9533, 9534, 10308, 10310, 10322, 10326, 10328, 10331, 10332, 10342, 10350 | экспертиза в «Студии» — операции по схеме, задача, подпись, вывод |
| 10342 | `blokStudii` | 8-klass/iiib-09-restavraciya | средний | 9534, 10282 | вход в «Студию» и своя картинка рядом |
| 10343 | `knopkaDalshe` | 8-klass/iiib-09-restavraciya | средний | 9534, 10244, 10281 | кнопка перехода на следующий экран, пока шаг не сделан — неактивна |
| 10344 | `perestroitTekushchij` | 8-klass/iiib-09-restavraciya | средний | 10333, 10338, 10341 | перерисовать открытый экран |
| 10345 | `idEkrana` | 8-klass/iiib-09-restavraciya | нижний | — | id экрана из описания |
| 10346 | `shagChekhera` | 8-klass/iiib-09-restavraciya | средний | 10309 | шаг чекера для операции «Студии» |
| 10347 | `imyaEkrana` | 8-klass/iiib-09-restavraciya | нижний | — | название открытого экрана |
| 10348 | `perejtiNa` | 8-klass/iiib-09-restavraciya | верхний | 9535, 10344, 10345, 10351 | открыть экран id |
| 10349 | `shagiChekhera` | 8-klass/iiib-09-restavraciya | средний | 10306, 10346 | шаги ДРАКОН-схемы экрана и сделан ли каждый |
| 10350 | `obnovitChekher` | 8-klass/iiib-09-restavraciya | средний | 9533, 10207, 10240, 10347, 10349 | чекер процесса, часы и код в шапке |
| 10351 | `pokazatShemu` | 8-klass/iiib-09-restavraciya | средний | 9533 | ДРАКОН-схема шага рядом с работой (экран 2 — «Увеличение», иначе — «Экспертиза») |
| 10352 | `klyuchPodskazki` | 8-klass/iiib-09-restavraciya | средний | 10308 | какая лестница подсказок сейчас (по экрану и шагу) |
| 10353 | `vzyatPodskazku` | 8-klass/iiib-09-restavraciya | верхний | 9529, 9535, 10352 | следующая ступень лестницы (до 3 подсказок, П-2) |
| 10354 | `novayaSmena` | 8-klass/iiib-09-restavraciya | верхний | 9529, 9535, 10206, 10244 | новая смена — чистое состояние, первый экран |
| 10355 | `zapolnenie` | 8-klass/iiib-09-restavraciya | верхний | 10356, 10357 | данные по умолчанию для пропущенных экранов (меню Ctrl+Alt+M) |
| 10356 | `zapolnitE1` | 8-klass/iiib-09-restavraciya | нижний | — | пропущенный экран 1 — код A, старт сейчас, гипотеза «не знаю», картинка скачана |
| 10357 | `zapolnitE2` | 8-klass/iiib-09-restavraciya | нижний | — | пропущенный экран 2 — сосед готов, билинейная пропущена, жетоны верные |
| 10358 | `os` | 8-klass/iiib-09-restavraciya | нижний | — | новая координата сетки «Середины» → старые (одна — копия, две — середина) |
| 10359 | `sosedIz` | 8-klass/iiib-09-restavraciya | нижний | — | картинка, клетка (i, j) увеличенной вдвое → яркость родителя |
| 10360 | `seredinyIz` | 8-klass/iiib-09-restavraciya | средний | 10358 | картинка, клетка (i, j) сетки «Середины» → среднее соседей |
| 10361 | `vidKletki` | 8-klass/iiib-09-restavraciya | нижний | — | клетка (i, j) «Середин» → 'kopiya', 'sr2' или 'sr4' |
| 10362 | `etalonSosed` | 8-klass/iiib-09-restavraciya | верхний | 10359 | клетка (i, j) сетки 8 × 8 — яркость родителя |
| 10363 | `etalonSerediny` | 8-klass/iiib-09-restavraciya | верхний | 10360 | клетка (i, j) сетки 7 × 7 — среднее соседей |
| 10364 | `stroka` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | строка таблицы из ячеек (th, если zagolovok) |
| 10365 | `tablicaEtapov` | 10-klass/iiib-11-mashinnoe-obuchenie | верхний | 9533, 10364 | этапы с минутами и минутой окончания; сумма минут |
| 10366 | `tablicaVydumok` | 10-klass/iiib-11-mashinnoe-obuchenie | верхний | 9533, 10364, 10369 | ключ — где выдумка, как на самом деле, чем проверить |
| 10367 | `tablicaSootvetstviya` | 10-klass/iiib-11-mashinnoe-obuchenie | верхний | 9533, 10364 | ключ к таблице введения «живой → формальный» |
| 10368 | `idVydumki` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | id абзаца, где стоит выдумка с этим номером |
| 10369 | `nomerShaga` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10368 | шаг тетради урока, во вставке которого стоит выдумка |
| 10370 | `plyusMinuty` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | время «чч:мм» плюс m минут |
| 10371 | `yachejka` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | ячейка таблицы с классом и текстом |
| 10372 | `strokaMarshruta` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10370, 10371 | шаг — закончить к, минуты, что делать, пусто для «на деле» |
| 10373 | `abzac` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | абзац текста по id |
| 10374 | `vstavka` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10373 | блок «Читай и думай» — абзацы шага и строка для выдумки |
| 10375 | `shapkaShaga` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10370 | номер и название шага, минуты и «закончить к» |
| 10376 | `blokDelaj` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | что делать и где |
| 10377 | `blokDumaj` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | вопрос «Подумай» с линией для ответа |
| 10378 | `sobratShag` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10370, 10374, 10375, 10376, 10377 | секция шага — шапка, делай, вставка, подумай, поля, контроль времени |
| 10379 | `zapolnitMarshrut` | 10-klass/iiib-11-mashinnoe-obuchenie | верхний | 9533, 10372, 10378 | маршрут и все шаги по этапам урока |
| 10380 | `zapolnitPustuyu` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | пустые строки таблицы по data-strok и data-stolbcov |
| 10381 | `bukvaBezImeni` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | номер и маленькая сетка буквы экрана 3, строчка для кучки |
| 10382 | `strokaSootvetstviya` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10371 | строка «живой → формальный»: левая ячейка с текстом, правая пустая — ученику |
| 10383 | `zapolnitPolya` | 10-klass/iiib-11-mashinnoe-obuchenie | верхний | 9533, 10380, 10381, 10382 | пустые сетки и таблицы, буквы без имён, выводы, ДЗ |
| 10384 | `novoeObuchenie` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | обучение экрана 2 с нуля — веса 0, порог 0, круг 1, ждём S |
| 10385 | `novoeSostoyanie` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10384 | начало урока — экран 1, буква C₁ на входе |
| 10386 | `zapomnit` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | записать состояние урока в память браузера |
| 10387 | `stroka` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | строка таблицы из ячеек (th, если zagolovok) |
| 10388 | `otmetka` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | ✓ или ✗ с цветом |
| 10389 | `tablicaProverki` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10364, 10388 | буквы [ключ, нужно] через нейрон — таблица; число верных |
| 10390 | `peremeshat` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | новый список в случайном порядке |
| 10391 | `risovatVhod` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9533, 10392 | сетка входа, щелчок переключает клетку |
| 10392 | `perevernutKletku` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10391, 10395 | клетка входа 0 ↔ 1 |
| 10393 | `vzyatBukvu` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10391, 10395 | букву из набора — на вход |
| 10394 | `knopkiBukv` | 10-klass/iiib-11-mashinnoe-obuchenie | верхний | 9533, 10393 | кнопки семи букв под сеткой входа |
| 10395 | `pereschitat1` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9533, 10386 | прочитать веса и порог, показать S и выход |
| 10396 | `risovatVesa1` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9533, 10395 | веса и порог экрана 1 из состояния |
| 10397 | `spisokRekorda` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | семь букв с ответами задания «Рекорд» |
| 10398 | `proveritRekord` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9533, 10386, 10389, 10395, 10397 | веса ученика на всех 7 буквах — счёт и лучший результат |
| 10399 | `vzyatVesaMashiny` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9533, 10396 | веса, которые машина нашла на экране 2 (подсказка) |
| 10400 | `tekushchijPrimer` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | пример обучающей выборки, на котором стоим |
| 10401 | `soobshchit2` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9533 | надпись под ходом (verno: true — зелёная, false — красная) |
| 10402 | `hodS` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10408 | ученик вводит сумму S |
| 10403 | `hodVyhod` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10400, 10409 | ученик выбирает выход 1 или 0 |
| 10404 | `hodVetka` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10400, 10410, 10411 | ученик выбирает поправку (порядок кнопок перемешан) |
| 10405 | `risovatHod` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9533, 10402, 10403, 10404 | блок «Твой ход» по фазе обучения |
| 10406 | `risovatZhurnal` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9533, 10364 | строки журнала шагов |
| 10407 | `risovat2` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9533, 10400, 10405, 10406 | весь экран 2 из состояния |
| 10408 | `proveritS` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10386, 10400, 10401, 10407 | сверить S ученика с суммой нейрона |
| 10409 | `proveritVyhod` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10386, 10390, 10400, 10401, 10407 | сверить выход ученика с выходом нейрона |
| 10410 | `proveritVetku` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10400, 10401, 10412 | сверить поправку ученика с правилом Розенблатта |
| 10411 | `chtoMenyaem` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9548 | подпись поправки для журнала |
| 10412 | `primenitShag` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10400, 10411, 10413 | шаг нейрона на текущем примере — журнал, веса, переход дальше |
| 10413 | `sleduyushchij` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10386, 10407, 10414 | следующий пример; конец круга — обучен или новый круг |
| 10414 | `zakonchitKrug` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | круг без ошибок — обучен, иначе следующий круг с начала выборки |
| 10415 | `doschitat` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10401, 10412 | машина доделывает шаги сама (не больше 100 шагов) |
| 10416 | `spisokPar` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | пары [ключ, нужно] из tekst.js |
| 10417 | `proveritNaNovyh` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9533, 10386, 10389, 10416 | обученный нейрон на тестовой выборке — буквах, которых он не видел |
| 10418 | `primeryVyborki` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | пары [ключ, нужно] → примеры нейрона с разметкой |
| 10419 | `uchitNaVseh` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9533, 10386, 10389, 10416, 10418 | машина учит нейрон на всех 7 размеченных буквах |
| 10420 | `risovatPosle` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10417, 10419 | таблица «После обучения» по тому, что нажимали |
| 10421 | `bukvaBezImeni` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | ключ буквы экрана 3 по её номеру (1–7) |
| 10422 | `knopkaKuchki` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10386, 10426 | кнопка «А/Б/В/Г» под буквой |
| 10423 | `kartochka` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 10381, 10422 | буква без имени — номер, маленькая сетка, кнопки кучек |
| 10424 | `kuchkaMashiny` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | одна кучка машины — буквы с номерами и именами |
| 10425 | `pokazatMashinu` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9533, 10386, 10424 | кучки машины при текущем пороге сходства |
| 10426 | `risovat3` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9533, 10423, 10425 | весь экран 3 из состояния |
| 10427 | `smenitPorog` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9533, 10425 | ползунок сходства — перерисовать кучки машины |
| 10428 | `idEkranov` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | id экранов урока по порядку |
| 10429 | `pokazatEkran` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9533, 10386, 10428 | открыть экран урока и подсветить его кнопку |
| 10430 | `postroitNav` | 10-klass/iiib-11-mashinnoe-obuchenie | верхний | 9533, 10429 | кнопки экранов в шапке |
| 10431 | `kopirovatKarkas` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | каркас конспекта — в буфер обмена, генератор — в новой вкладке |
| 10432 | `pokazatZadachu` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9533 | строка «Задача» вверху экрана |
| 10433 | `postroitVse` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9533, 10391, 10396, 10407, 10420, 10426, 10432 | нарисовать все три экрана из состояния |
| 10434 | `novayaSmena` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9533, 10385, 10401, 10429, 10433 | всё с начала — для следующего ученика |
| 10435 | `privyazatKnopki` | 10-klass/iiib-11-mashinnoe-obuchenie | верхний | 9533, 10395, 10398, 10399, 10415, 10419, 10425, 10427, 10431, 10434, 10436 | кнопки и поля всех экранов |
| 10436 | `proveritNaNovyhPosleObucheniya` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9533, 10417 | проверка на новых буквах — только когда нейрон обучен |
| 10437 | `zapolnenie` | 10-klass/iiib-11-mashinnoe-obuchenie | верхний | 10415 | данные по умолчанию для меню Ctrl+Alt+M — пропущенное обучение досчитать |

Копии общих слов в уроках (атомов не дают): 58 — 1-klass/iiib-11-cvet/govorun.js:dlitelnostChteniya, 1-klass/iiib-11-cvet/govorun.js:golosRusskij, 1-klass/iiib-11-cvet/govorun.js:napisat, 1-klass/iiib-11-cvet/govorun.js:podklyuchit, 1-klass/iiib-11-cvet/govorun.js:povtorit, 1-klass/iiib-11-cvet/govorun.js:proiznesti, 1-klass/iiib-11-cvet/govorun.js:radost, 1-klass/iiib-11-cvet/govorun.js:skazat, 1-klass/iiib-11-cvet/govorun.js:zakonchit, 1-klass/iiib-11-cvet/govorun.js:zapasnojSrok, 1-klass/iiib-11-cvet/govorun.js:zapomnitGolos, 1-klass/iiib-11-cvet/kanva.js:knopkaPechati, 1-klass/iiib-11-cvet/kanva.js:narisovatKonspekt, 1-klass/iiib-11-cvet/slajdy.js:el, 1-klass/iiib-11-cvet/slajdy.js:narisovatKonspekt, 1-klass/iiib-11-cvet/slajdy.js:podklyuchitMenu, 1-klass/iiib-11-cvet/trenazher.js:el, 1-klass/iiib-11-cvet/trenazher.js:podklyuchitMenu, 1-klass/iiib-11-cvet/trenazher.js:sohranit, 1-klass/iiib-11-cvet/trenazher.js:tekushchijEkran, 1-klass/iiib-11-cvet/trenazher.js:zagruzit, 10-klass/rpz-13-python-pervaya-programma/list.js:sozdat, 10-klass/rpz-13-python-pervaya-programma/slajdy.js:sozdat, 2-klass/iiib-11-sozdat-tekstovyj-dokument/listy.js:el, 2-klass/iiib-11-sozdat-tekstovyj-dokument/listy.js:knopkaPechati, 2-klass/iiib-11-sozdat-tekstovyj-dokument/listy.js:napisat, 2-klass/iiib-11-sozdat-tekstovyj-dokument/listy.js:sozdat, 2-klass/iiib-11-sozdat-tekstovyj-dokument/ostrov.js:el, 2-klass/iiib-11-sozdat-tekstovyj-dokument/ostrov.js:skazat, 2-klass/iiib-11-sozdat-tekstovyj-dokument/ostrov.js:sohranit, 2-klass/iiib-11-sozdat-tekstovyj-dokument/ostrov.js:sozdat, 2-klass/iiib-11-sozdat-tekstovyj-dokument/ostrov.js:tekushchijEkran, 2-klass/iiib-11-sozdat-tekstovyj-dokument/ostrov.js:zagruzit, 2-klass/iiib-11-sozdat-tekstovyj-dokument/uchitel.js:el, 2-klass/iiib-11-sozdat-tekstovyj-dokument/uchitel.js:napisat, 5-klass/iiib-08-ii-pomoshchniki/html-index.js:skazat, 5-klass/iiib-08-ii-pomoshchniki/html-index.js:sohranit, 5-klass/iiib-08-ii-pomoshchniki/shema.js:shag, 7-klass/inf-11-alfavity-i-yazyki/listy.js:kletka, 7-klass/inf-11-alfavity-i-yazyki/listy.js:sozdat, 7-klass/inf-11-alfavity-i-yazyki/slajdy.js:sozdat, 7-klass/inf-11-alfavity-i-yazyki/vrata.js:podklyuchitMenu, 7-klass/inf-11-alfavity-i-yazyki/vrata.js:sohranit, 7-klass/inf-11-alfavity-i-yazyki/vrata.js:sozdat, 7-klass/inf-11-alfavity-i-yazyki/vrata.js:tekushchijEkran, 7-klass/inf-11-alfavity-i-yazyki/vrata.js:zagruzit, 8-klass/iiib-09-restavraciya/html-index.js:narisovatSetku, 8-klass/iiib-09-restavraciya/html-index.js:sohranit, 8-klass/iiib-09-restavraciya/html-index.js:zakonchit, 8-klass/iiib-09-restavraciya/kartinka.js:krug, 8-klass/iiib-09-restavraciya/prilozhenie.js:skazat, 8-klass/iiib-09-restavraciya/prilozhenie.js:sohranit, instrumenty/python/python.js:el, instrumenty/python/python.js:napisat, instrumenty/shapka-uroka/shapka.js:kopiya, instrumenty/shapka-uroka/shapka.js:podklyuchitMenu, instrumenty/shapka-uroka/shapka.js:sozdat, instrumenty/shapka-uroka/shapka.js:zagruzit

