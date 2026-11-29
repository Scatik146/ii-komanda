| № | слово | папка | слой | состав | что делает |
|---|---|---|---|---|---|
| = 9158 | `golosRusskij` | lib/slova | нижний | — | русский голос системы или null |
| = 9159 | `zapomnitGolos` | lib/slova | средний | 9158 | найти голос сейчас и когда система загрузит список голосов |
| = 9160 | `dlitelnostChteniya` | lib/slova | нижний | — | сколько мс нужно, чтобы реплику успели прочитать вслух |
| = 9161 | `zakonchit` | lib/slova | нижний | — | реплика nomer договорена — через паузу выполнить отложенное |
| = 9162 | `proiznesti` | lib/slova | средний | 9161 | сказать текст голосом, если голос есть; конец речи — zakonchit(nomer) |
| = 9163 | `napisat` | lib/slova | нижний | — | показать реплику в строке Говоруна и встряхнуть птицу |
| = 9164 | `zapasnojSrok` | lib/slova | средний | 9160 | когда продолжить, если конца речи не дождались (голоса нет — время на чтение) |
| = 9165 | `skazat` | lib/slova | верхний | 9161, 9162, 9163, 9164 | реплика Говоруна — текстом и голосом; posle — что сделать, когда договорит |
| = 9166 | `povtorit` | lib/slova | средний | 9162 | повторить последнюю реплику голосом |
| = 9167 | `radost` | lib/slova | нижний | — | птица подпрыгивает |
| = 9168 | `podklyuchit` | lib/slova | верхний | 9159, 9166, 9522 | найти голос и повесить кнопку повтора |
| = 9169 | `el` | lib/slova | нижний | — | элемент страницы по id (нет — null) |
| = 9170 | `sozdat` | lib/slova | нижний | — | новый элемент с классом и текстом; текст 0 и '' тоже ставится |
| = 9171 | `sohranit` | lib/slova | нижний | — | записать состояние в память браузера; памяти нет — урок идёт дальше |
| = 9172 | `prochitat` | lib/slova | нижний | — | сохранённое состояние или null (нет, испорчено, памяти нет) |
| = 9173 | `zagruzit` | lib/slova | средний | 9172 | новое состояние, поверх — сохранённое, если оно годится (goditsya необязательна) |
| = 9174 | `tekushchijEkran` | lib/slova | нижний | — | id открытого экрана из состояния урока |
| = 9175 | `pokazatOdin` | lib/slova | верхний | 9169, 9524 | показать экран id, остальные спрятать; klass — показ классом, без него — hidden |
| = 9176 | `knopkaPechati` | lib/slova | средний | 9169, 9522 | кнопка с данным id печатает страницу; кнопки нет — ничего |
| = 9177 | `podklyuchitMenu` | lib/slova | нижний | — | скрытое меню Ctrl+Alt+M, если модуль меню загружен |
| = 9178 | `narisovatKonspekt` | lib/slova | средний | 9169 | конспект ДРАКОН-ГРАФ в элемент id, если библиотека конспекта загружена |
| = 9179 | `zapustitPrilozhenie` | lib/slova | верхний | 9173, 9177 | шаблон запуска — загрузить → построить → кнопки → меню → показать |
| = 9522 | `knopka` | lib/slova | средний | 9170 | кнопка с надписью и классом; щелчок — действие |
| = 9523 | `zanovo` | lib/slova | средний | 9171 | начать с начала — новое состояние записать в память и отдать уроку |
| = 9524 | `idEkranov` | lib/slova | нижний | — | id экранов из списка экранов урока [{id, nazvanie}] |
| = 9525 | `knopkaDalshe` | lib/slova | средний | 9170, 9522 | блок div.dalshe с кнопкой «Дальше»; нельзя — кнопка выключена |
| = 9526 | `napravlenieKlavishi` | lib/slova | нижний | — | куда листать по нажатой клавише: 1 — вперёд, −1 — назад, 0 — не листать |
| = 9527 | `spisokSlajdov` | lib/slova | нижний | — | слайды [{zagolovok}] → пункты меню [{id: номер строкой, nazvanie: «N. заголовок»}] |
| = 9528 | `napisat` | lib/slova | верхний | 9169 | реплика текстом в элемент по id; элемента нет — ничего |
| ? 9439 | `pustyeVesa` | lib/nejron | нижний | — | девять весов, все равны 0 |
| ? 9440 | `kopiya` | lib/nejron | нижний | — | независимая копия сетки 3×3 (веса или буква) |
| ? 9441 | `summaS` | lib/nejron | нижний | — | сумма весов тех клеток, где на входе 1 (вход × вес) |
| ? 9442 | `vyhod` | lib/nejron | нижний | — | 1, если S не меньше порога, иначе 0 |
| ? 9443 | `vetka` | lib/nejron | нижний | — | что делать после ответа нейрона — 'ok', 'nuzhen1' (вышел 0) или 'nuzhen0' (вышел 1) |
| ? 9444 | `shagVesa` | lib/nejron | нижний | — | сдвиг веса и порога по ветке: +1 / −1 / 0 |
| ? 9445 | `popravit` | lib/nejron | средний | 9440, 9444 | правило Розенблатта — ±1 к весам клеток с 1, порог в обратную сторону |
| ? 9446 | `shag` | lib/nejron | средний | 9441, 9442, 9443, 9445, 9449 | один пример через нейрон — S, выход, ветка и веса после поправки |
| ? 9447 | `krug` | lib/nejron | средний | 9446 | все примеры по одному разу — строки журнала, итоговые веса и число ошибок |
| ? 9448 | `obuchit` | lib/nejron | верхний | 9439, 9447 | круги, пока не будет круга без ошибок (не больше maks кругов) |
| ? 9449 | `primer` | lib/nejron | нижний | — | буква из BUKVY с правильным ответом (разметкой) для выборки |
| ? 9450 | `raznica` | lib/nejron | нижний | — | сколько клеток у двух сеток не совпадает (0–9) |
| ? 9451 | `soedinit` | lib/nejron | нижний | — | в списке групп слить группу клавиши b с группой клавиши a |
| ? 9452 | `gruppy` | lib/nejron | верхний | 9453, 9454 | без разметки — буквы, отличающиеся не больше чем на porog клеток, в одну кучку |
| ? 9453 | `prisoedinitPohozhih` | lib/nejron | средний | 9450, 9451 | букву номер a слить со всеми следующими, похожими не дальше porog клеток |
| ? 9454 | `razlozhit` | lib/nejron | нижний | — | номера групп → список кучек (порядок — как у первых букв) |
| ? 9455 | `kletka` | lib/nejron | нижний | — | ячейка входа — 1 закрашена, 0 пустая |
| ? 9456 | `narisovatSetku` | lib/nejron | средний | 9455, 9457 | сетка 3×3 в таблице; priNazhatii(i, j) — щелчок по клетке (можно не давать) |
| ? 9457 | `svyazatKletku` | lib/nejron | нижний | — | повесить на ячейку щелчок с её номером строки и столбца |
| ? 9458 | `poleVesa` | lib/nejron | нижний | — | ячейка с полем ввода веса (−10…10) или с числом, если менять нельзя |
| ? 9459 | `narisovatVesa` | lib/nejron | верхний | 9458 | девять весов в таблице |
| ? 9460 | `prochitatVesa` | lib/nejron | верхний | 9439 | веса из таблицы с полями (пусто или не число — 0) |
| = 9180 | `bukva` | 1-klass/iiib-11-cvet | нижний | — | буква имени — пустая, с обводкой |
| = 9181 | `sdelatImya` | 1-klass/iiib-11-cvet | средний | 9180 | имя по буквам; пробел — новая строка |
| = 9182 | `zalitBukvu` | 1-klass/iiib-11-cvet | нижний | — | одна буква заливается цветом |
| = 9183 | `zakrasit` | 1-klass/iiib-11-cvet | средний | 9169, 9182 | буквы заливаются по очереди, потом говорит Говорун |
| = 9184 | `piksel` | 1-klass/iiib-11-cvet | нижний | — | один пиксель экрана — три лампочки; gorit — какие горят |
| = 9185 | `sdelatPikseli` | 1-klass/iiib-11-cvet | средний | 9169, 9184 | что видно в лупу — красная буква на белом фоне |
| = 9186 | `prismotretsya` | 1-klass/iiib-11-cvet | средний | 9169, 9185 | лупа показывает лампочки, Говорун задаёт вопрос урока |
| = 9187 | `vojtiNaSlajd` | 1-klass/iiib-11-cvet | средний | 9169, 9178 | что происходит при открытии слайда |
| = 9188 | `pokazatSlajd` | 1-klass/iiib-11-cvet | средний | 9169, 9187 | показать один слайд, остальные спрятать |
| = 9189 | `listat` | 1-klass/iiib-11-cvet | средний | 9188, 9446 | на шаг вперёд или назад |
| = 9190 | `klavisha` | 1-klass/iiib-11-cvet | средний | 9189 | стрелки и пробел листают |
| = 9191 | `perejtiPoId` | 1-klass/iiib-11-cvet | верхний | 9188 | переход из скрытого меню |
| = 9192 | `tekushchijSlajd` | 1-klass/iiib-11-cvet | нижний | — | id открытого слайда |
| = 9193 | `slajdGotov` | 1-klass/iiib-11-cvet | нижний | — | слайд пройден (первый — когда имя закрашено) |
| = 9194 | `podpisiUchitelyu` | 1-klass/iiib-11-cvet | средний | 9169 | мелкие подсказки учителю на каждом слайде |
| = 9195 | `privyazatKnopki` | 1-klass/iiib-11-cvet | средний | 9169, 9183, 9186, 9189, 9190 | кнопки и клавиши к словам |
| = 9196 | `zapusk` | 1-klass/iiib-11-cvet | верхний | 9169, 9177, 9181, 9182, 9188, 9194, 9195 | слайды готовы к уроку |
| ≠ 9197 | `novoeSostoyanie` | 1-klass/iiib-11-cvet | нижний | — | состояние урока с нуля |
| = 9198 | `cvetSveta` | 1-klass/iiib-11-cvet | нижний | — | CSS-цвет, который дают лампы (свет складывается) |
| ≠ 9199 | `kraskaPoId` | 1-klass/iiib-11-cvet | нижний | — | краска из обоих наборов по её id |
| 9529 | `dolyaSveta` | 1-klass/iiib-11-cvet | нижний | — | какую долю света краска оставляет; с водой — корень из доли (светлее) |
| ≠ 9200 | `cvetBumagi` | 1-klass/iiib-11-cvet | средний | 9199, 9529 | CSS-цвет бумаги под каплями (каждая краска забирает часть света, вода не красит) |
| = 9201 | `teZheLampy` | 1-klass/iiib-11-cvet | нижний | — | лампы горят одинаково |
| = 9202 | `estVse` | 1-klass/iiib-11-cvet | нижний | — | среди капель есть все нужные краски |
| = 9203 | `teZheKraski` | 1-klass/iiib-11-cvet | средний | 9202 | на бумаге ровно нужные краски |
| = 9204 | `sluchajnoe` | 1-klass/iiib-11-cvet | нижний | — | случайный элемент списка |
| = 9205 | `migat` | 1-klass/iiib-11-cvet | нижний | — | перезапустить мигание элемента |
| = 9206 | `pokazatEkran` | 1-klass/iiib-11-cvet | средний | 9169, 9171 | показать один экран, остальные спрятать |
| = 9207 | `sdelatLampy` | 1-klass/iiib-11-cvet | средний | 9215 | три кнопки-лампы в контейнере |
| = 9208 | `pokazatLampy` | 1-klass/iiib-11-cvet | средний | 9169, 9198, 9447 | лампы и круг экрана показывают текущие уровни |
| ≠ 9209 | `zadaniePerevodchika` | 1-klass/iiib-11-cvet | нижний | — | текущий цвет переводчика (запасной, основной или трудный) или null |
| = 9210 | `zadanieSveta` | 1-klass/iiib-11-cvet | средний | 9209 | текущее задание с лампами или null, если экран пройден |
| = 9211 | `pervayaNevernaya` | 1-klass/iiib-11-cvet | нижний | — | первая лампа, которая горит не так, как надо |
| = 9212 | `frazaPodskazki` | 1-klass/iiib-11-cvet | нижний | — | что сказать про лампу — ярче, тусклее или выключить |
| = 9213 | `podskazatLampu` | 1-klass/iiib-11-cvet | средний | 9169, 9205, 9211, 9212 | мигает неверная лампа, Говорун говорит, что с ней сделать |
| 9530 | `nazhatijDo` | 1-klass/iiib-11-cvet | нижний | — | сколько нажатий нужно, чтобы лампы стали как в цели (лампа идёт по кругу 0 → 1 → 2 → 0) |
| 9531 | `naugad` | 1-klass/iiib-11-cvet | нижний | — | цвет переводчика собран с лишними нажатиями — дать запасной цвет (не больше zapasMaks) |
| = 9214 | `proveritSvet` | 1-klass/iiib-11-cvet | средний | 9201, 9210, 9213, 9216 | цвет собран — успех; долго не выходит — подсказка |
| = 9215 | `nazhatLampu` | 1-klass/iiib-11-cvet | средний | 9208, 9214 | лампа переходит на следующий уровень |
| ≠ 9216 | `uspehSveta` | 1-klass/iiib-11-cvet | средний | 9204, 9218, 9531 | похвала; когда Говорун договорит — следующее задание |
| ≠ 9217 | `sdvinutPerevodchik` | 1-klass/iiib-11-cvet | средний | 9532 | следующий цвет переводчика |
| 9532 | `zasschitatOsnovnoj` | 1-klass/iiib-11-cvet | нижний | — | основной или трудный цвет переводчика собран |
| = 9218 | `sleduyushcheeSveta` | 1-klass/iiib-11-cvet | средний | 9171, 9217, 9221 | перейти к следующему заданию с лампами |
| = 9219 | `pokazatObrazec` | 1-klass/iiib-11-cvet | средний | 9169, 9198 | капля-образец и название цвета в переводчике |
| = 9220 | `zavershitSvet` | 1-klass/iiib-11-cvet | средний | 9169, 9171, 9208 | экран с лампами пройден — итог и кнопка «Дальше» |
| ≠ 9221 | `nachatZadanieSveta` | 1-klass/iiib-11-cvet | средний | 9208, 9210, 9219, 9220, 9530 | дать задание, лампы горят как были (pristavka — слова перед заданием) |
| = 9222 | `nachatBonus` | 1-klass/iiib-11-cvet | средний | 9169, 9171, 9221 | трудный цвет в переводчике |
| ≠ 9223 | `naborBanok` | 1-klass/iiib-11-cvet | нижний | — | какие банки стоят сейчас — как у лампочек или как у принтера |
| = 9224 | `sdelatBanki` | 1-klass/iiib-11-cvet | средний | 9169, 9223, 9235 | кнопки-банки текущего набора |
| ≠ 9225 | `zadanieCeha` | 1-klass/iiib-11-cvet | нижний | — | проба, задание принтера или null, если цех пройден |
| = 9226 | `tekstZadaniyaCeha` | 1-klass/iiib-11-cvet | средний | 9225 | что говорит Говорун про текущее задание цеха |
| = 9227 | `pokazatBumagu` | 1-klass/iiib-11-cvet | средний | 9169, 9200 | круг бумаги показывает смесь капель |
| = 9228 | `uronitKaplyu` | 1-klass/iiib-11-cvet | средний | 9169, 9199, 9205 | капля краски падает на бумагу |
| = 9229 | `proveritProbu` | 1-klass/iiib-11-cvet | средний | 9169, 9202 | красная и зелёная на бумаге — грязь, а не жёлтый |
| = 9230 | `podskazatBanki` | 1-klass/iiib-11-cvet | средний | 9169, 9205 | мигают нужные банки |
| = 9231 | `oshibkaPechati` | 1-klass/iiib-11-cvet | средний | 9230 | не тот цвет — совет, со второго раза — подсказка |
| = 9232 | `uspehPechati` | 1-klass/iiib-11-cvet | средний | 9238 | похвала; когда Говорун договорит — следующее задание |
| = 9233 | `proveritPechat` | 1-klass/iiib-11-cvet | средний | 9203, 9231, 9232 | нужные краски — успех, лишние или не те — ошибка |
| = 9234 | `proveritBumagu` | 1-klass/iiib-11-cvet | средний | 9225, 9229, 9233 | проверка после каждой капли |
| = 9235 | `kapnut` | 1-klass/iiib-11-cvet | средний | 9227, 9228, 9234 | капля краски на бумагу (одна краска — одна капля) |
| = 9236 | `smyt` | 1-klass/iiib-11-cvet | средний | 9227 | чистая бумага |
| = 9237 | `zavershitCeh` | 1-klass/iiib-11-cvet | средний | 9169, 9171 | цех пройден — итог и кнопка «Дальше» |
| ≠ 9238 | `sleduyushcheePechati` | 1-klass/iiib-11-cvet | средний | 9171, 9225, 9226, 9227, 9237, 9533 | следующее задание цеха; последний цвет остаётся на бумаге |
| 9533 | `perejtiKVode` | 1-klass/iiib-11-cvet | средний | 9171, 9224, 9226, 9227 | к краскам принтера добавляется вода — краски светлее |
| = 9239 | `perejtiKPrinteru` | 1-klass/iiib-11-cvet | средний | 9169, 9171, 9224, 9226, 9227 | банки как у лампочек меняются на краски принтера |
| = 9240 | `otkrytPrivet` | 1-klass/iiib-11-cvet | средний | 9169, 9206 | заставка; «Начать заново» — если урок уже начат |
| = 9241 | `pogasitLampy` | 1-klass/iiib-11-cvet | нижний | — | все лампы выключены |
| = 9242 | `otkrytLaboratoriyu` | 1-klass/iiib-11-cvet | верхний | 9169, 9206, 9221, 9241 | лаборатория света |
| = 9243 | `otkrytPerevodchik` | 1-klass/iiib-11-cvet | верхний | 9169, 9206, 9221, 9241 | переводчик цвета |
| = 9244 | `otkrytFizpauzu` | 1-klass/iiib-11-cvet | верхний | 9206 | зарядка — Говорун командует |
| = 9245 | `otkrytCeh` | 1-klass/iiib-11-cvet | верхний | 9169, 9206, 9224, 9226, 9227 | печатный цех с текущими банками |
| 9534 | `zadanieImeni` | 1-klass/iiib-11-cvet | нижний | — | текущее имя цвета или null, если экран пройден |
| 9535 | `sdelatObrazcy` | 1-klass/iiib-11-cvet | средний | 9169, 9538 | три кнопки-образца текущего имени |
| 9536 | `zamorozitObrazcy` | 1-klass/iiib-11-cvet | средний | 9169 | образцы не нажимаются (или снова нажимаются) |
| 9537 | `oshibkaImeni` | 1-klass/iiib-11-cvet | средний | 9169, 9522, 9536 | не тот образец — подсказка; образцы спят 2 секунды (наугад не прощёлкать) |
| 9538 | `vybratObrazec` | 1-klass/iiib-11-cvet | средний | 9534, 9536, 9537, 9539 | верный образец — пояснение и следующее имя |
| 9539 | `sleduyushcheeImya` | 1-klass/iiib-11-cvet | средний | 9171, 9540 | перейти к следующему имени |
| 9540 | `datImya` | 1-klass/iiib-11-cvet | средний | 9169, 9534, 9535, 9541 | показать имя и образцы (pristavka — слова перед заданием) или завершить экран |
| 9541 | `zavershitImena` | 1-klass/iiib-11-cvet | средний | 9169, 9171 | все имена найдены — кнопка «Дальше» |
| 9542 | `otkrytImena` | 1-klass/iiib-11-cvet | верхний | 9169, 9206, 9540 | экран «Имена цветов» |
| = 9246 | `otkrytFinal` | 1-klass/iiib-11-cvet | верхний | 9171, 9206 | секрет разгадан |
| = 9247 | `iskra` | 1-klass/iiib-11-cvet | нижний | — | одна искра салюта |
| = 9248 | `salyut` | 1-klass/iiib-11-cvet | средний | 9169, 9247 | искры только трёх цветов света |
| = 9249 | `otkryt` | 1-klass/iiib-11-cvet | нижний | — | открыть экран по id |
| = 9250 | `nachat` | 1-klass/iiib-11-cvet | средний | 9249 | «Поехали!» — с того места, где остановились |
| = 9252 | `otdyhZakonchen` | 1-klass/iiib-11-cvet | средний | 9249 | после физпаузы — в цех |
| ≠ 9253 | `zapolnitPropusk` | 1-klass/iiib-11-cvet | нижний | — | данные по умолчанию для экранов, пропущенных через меню |
| = 9254 | `ekranGotov` | 1-klass/iiib-11-cvet | нижний | — | экран уже пройден |
| ≠ 9255 | `privyazatKnopki` | 1-klass/iiib-11-cvet | верхний | 9169, 9222, 9236, 9239, 9248, 9249, 9250, 9252, 9523 | кнопки экранов к словам |
| = 9256 | `zapusk` | 1-klass/iiib-11-cvet | верхний | 9169, 9173, 9177, 9195, 9207, 9240 | тренажёр готов к уроку |
| ? 9461 | `stroka` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | строка таблицы из ячеек (th, если zagolovok) |
| ? 9462 | `tablicaEtapov` | 10-klass/iiib-11-mashinnoe-obuchenie | верхний | 9169, 9461 | этапы с минутами и минутой окончания; сумма минут |
| ? 9463 | `tablicaVydumok` | 10-klass/iiib-11-mashinnoe-obuchenie | верхний | 9169, 9461, 9545 | ключ — где выдумка, как на самом деле, чем проверить |
| 9543 | `tablicaSootvetstviya` | 10-klass/iiib-11-mashinnoe-obuchenie | верхний | 9169, 9461 | ключ к таблице введения «живой → формальный» |
| 9544 | `idVydumki` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | id абзаца, где стоит выдумка с этим номером |
| 9545 | `nomerShaga` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9544 | шаг тетради урока, во вставке которого стоит выдумка |
| 9546 | `plyusMinuty` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | время «чч:мм» плюс m минут |
| 9547 | `yachejka` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | ячейка таблицы с классом и текстом |
| 9548 | `strokaMarshruta` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9546, 9547 | шаг — закончить к, минуты, что делать, пусто для «на деле» |
| 9549 | `abzac` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | абзац текста по id |
| 9550 | `vstavka` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9549 | блок «Читай и думай» — абзацы шага и строка для выдумки |
| 9551 | `shapkaShaga` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9546 | номер и название шага, минуты и «закончить к» |
| 9552 | `blokDelaj` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | что делать и где |
| 9553 | `blokDumaj` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | вопрос «Подумай» с линией для ответа |
| 9554 | `sobratShag` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9546, 9550, 9551, 9552, 9553 | секция шага — шапка, делай, вставка, подумай, поля, контроль времени |
| 9555 | `zapolnitMarshrut` | 10-klass/iiib-11-mashinnoe-obuchenie | верхний | 9169, 9548, 9554 | маршрут и все шаги по этапам урока |
| 9556 | `zapolnitPustuyu` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | пустые строки таблицы по data-strok и data-stolbcov |
| ? 9466 | `bukvaBezImeni` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | номер и маленькая сетка буквы экрана 3, строчка для кучки |
| 9557 | `strokaSootvetstviya` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9547 | строка «живой → формальный»: левая ячейка с текстом, правая пустая — ученику |
| 9558 | `zapolnitPolya` | 10-klass/iiib-11-mashinnoe-obuchenie | верхний | 9169, 9466, 9556, 9557 | пустые сетки и таблицы, буквы без имён, выводы, ДЗ |
| ? 9469 | `novoeObuchenie` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | обучение экрана 2 с нуля — веса 0, порог 0, круг 1, ждём S |
| ? 9470 | `novoeSostoyanie` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9469 | начало урока — экран 1, буква C₁ на входе |
| ? 9471 | `zapomnit` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | записать состояние урока в память браузера |
| ? 9472 | `stroka` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | строка таблицы из ячеек (th, если zagolovok) |
| ? 9473 | `otmetka` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | ✓ или ✗ с цветом |
| ? 9474 | `tablicaProverki` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9461, 9473 | буквы [ключ, нужно] через нейрон — таблица; число верных |
| ? 9475 | `peremeshat` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | новый список в случайном порядке |
| ? 9476 | `risovatVhod` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9169, 9477 | сетка входа, щелчок переключает клетку |
| ? 9477 | `perevernutKletku` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9476, 9480 | клетка входа 0 ↔ 1 |
| ? 9478 | `vzyatBukvu` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9476, 9480 | букву из набора — на вход |
| ? 9479 | `knopkiBukv` | 10-klass/iiib-11-mashinnoe-obuchenie | верхний | 9169, 9478 | кнопки семи букв под сеткой входа |
| ? 9480 | `pereschitat1` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9169, 9471 | прочитать веса и порог, показать S и выход |
| ? 9481 | `risovatVesa1` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9169, 9480 | веса и порог экрана 1 из состояния |
| ? 9482 | `spisokRekorda` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | семь букв с ответами задания «Рекорд» |
| ? 9483 | `proveritRekord` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9169, 9471, 9474, 9480, 9482 | веса ученика на всех 7 буквах — счёт и лучший результат |
| ? 9484 | `vzyatVesaMashiny` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9169, 9481 | веса, которые машина нашла на экране 2 (подсказка) |
| ? 9485 | `tekushchijPrimer` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | пример обучающей выборки, на котором стоим |
| ? 9486 | `soobshchit2` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9169 | надпись под ходом (verno: true — зелёная, false — красная) |
| ? 9487 | `hodS` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9493 | ученик вводит сумму S |
| ? 9488 | `hodVyhod` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9485, 9494 | ученик выбирает выход 1 или 0 |
| ? 9489 | `hodVetka` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9485, 9495, 9496 | ученик выбирает поправку (порядок кнопок перемешан) |
| ? 9490 | `risovatHod` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9169, 9487, 9488, 9489 | блок «Твой ход» по фазе обучения |
| ? 9491 | `risovatZhurnal` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9169, 9461 | строки журнала шагов |
| ? 9492 | `risovat2` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9169, 9485, 9490, 9491 | весь экран 2 из состояния |
| ? 9493 | `proveritS` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9471, 9485, 9486, 9492 | сверить S ученика с суммой нейрона |
| ? 9494 | `proveritVyhod` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9471, 9475, 9485, 9486, 9492 | сверить выход ученика с выходом нейрона |
| ? 9495 | `proveritVetku` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9485, 9486, 9497 | сверить поправку ученика с правилом Розенблатта |
| ? 9496 | `chtoMenyaem` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9443 | подпись поправки для журнала |
| ? 9497 | `primenitShag` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9485, 9496, 9498 | шаг нейрона на текущем примере — журнал, веса, переход дальше |
| ? 9498 | `sleduyushchij` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9471, 9492, 9499 | следующий пример; конец круга — обучен или новый круг |
| ? 9499 | `zakonchitKrug` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | круг без ошибок — обучен, иначе следующий круг с начала выборки |
| ? 9500 | `doschitat` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9486, 9497 | машина доделывает шаги сама (не больше 100 шагов) |
| ? 9501 | `spisokPar` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | пары [ключ, нужно] из tekst.js |
| ? 9502 | `proveritNaNovyh` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9169, 9471, 9474, 9501 | обученный нейрон на тестовой выборке — буквах, которых он не видел |
| ? 9503 | `primeryVyborki` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | пары [ключ, нужно] → примеры нейрона с разметкой |
| ? 9504 | `uchitNaVseh` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9169, 9471, 9474, 9501, 9503 | машина учит нейрон на всех 7 размеченных буквах |
| ? 9505 | `risovatPosle` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9502, 9504 | таблица «После обучения» по тому, что нажимали |
| ? 9506 | `bukvaBezImeni` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | ключ буквы экрана 3 по её номеру (1–7) |
| ? 9507 | `knopkaKuchki` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9471, 9511 | кнопка «А/Б/В/Г» под буквой |
| ? 9508 | `kartochka` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9466, 9507 | буква без имени — номер, маленькая сетка, кнопки кучек |
| ? 9509 | `kuchkaMashiny` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | одна кучка машины — буквы с номерами и именами |
| ? 9510 | `pokazatMashinu` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9169, 9471, 9509 | кучки машины при текущем пороге сходства |
| ? 9511 | `risovat3` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9169, 9508, 9510 | весь экран 3 из состояния |
| ? 9512 | `smenitPorog` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9169, 9510 | ползунок сходства — перерисовать кучки машины |
| ? 9514 | `pokazatEkran` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9169, 9471, 9524 | открыть экран урока и подсветить его кнопку |
| ? 9515 | `postroitNav` | 10-klass/iiib-11-mashinnoe-obuchenie | верхний | 9169, 9514 | кнопки экранов в шапке |
| ? 9516 | `kopirovatKarkas` | 10-klass/iiib-11-mashinnoe-obuchenie | нижний | — | каркас конспекта — в буфер обмена, генератор — в новой вкладке |
| 9559 | `pokazatZadachu` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9169 | строка «Задача» вверху экрана |
| ? 9517 | `postroitVse` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9169, 9476, 9481, 9492, 9505, 9511, 9559 | нарисовать все три экрана из состояния |
| ? 9518 | `novayaSmena` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9169, 9470, 9486, 9514, 9517 | всё с начала — для следующего ученика |
| ? 9519 | `privyazatKnopki` | 10-klass/iiib-11-mashinnoe-obuchenie | верхний | 9169, 9480, 9483, 9484, 9500, 9504, 9510, 9512, 9516, 9518, 9520 | кнопки и поля всех экранов |
| ? 9520 | `proveritNaNovyhPosleObucheniya` | 10-klass/iiib-11-mashinnoe-obuchenie | средний | 9169, 9502 | проверка на новых буквах — только когда нейрон обучен |
| ? 9521 | `zapolnenie` | 10-klass/iiib-11-mashinnoe-obuchenie | верхний | 9500 | данные по умолчанию для меню Ctrl+Alt+M — пропущенное обучение досчитать |
| 9560 | `obrazec` | 10-klass/rpz-13-python-pervaya-programma | нижний | — | открыт ли образец учителя |
| 9561 | `konspektPoId` | 10-klass/rpz-13-python-pervaya-programma | нижний | — | текст конспекта ДРАКОН-ГРАФ по id |
| 9562 | `pustyeStroki` | 10-klass/rpz-13-python-pervaya-programma | средний | 9169, 9170 | n линеек для письма |
| 9563 | `grafFormuly` | 10-klass/rpz-13-python-pervaya-programma | средний | 9169, 9170, 9560, 9561, 9562 | место под ДРАКОН-ГРАФ формулы (в образце — рисунок) |
| 9564 | `tablicaPeremennyh` | 10-klass/rpz-13-python-pervaya-programma | средний | 9169, 9170, 9560 | имя · тип · что хранит · пример |
| 9565 | `vpisatPoVysote` | 10-klass/rpz-13-python-pervaya-programma | средний | 9169 | схема выше maxH — уменьшить целиком (виджет ужимает только по ширине);
// ждёт, пока высота рамки перестанет меняться (виджет дорисовывает после шрифтов) |
| 9566 | `shemaIKod` | 10-klass/rpz-13-python-pervaya-programma | средний | 9169, 9170, 9560, 9562, 9565 | ДРАКОН-схема слева, строки Python справа |
| 9567 | `zagolovokChasti` | 10-klass/rpz-13-python-pervaya-programma | средний | 9170 | номер и название части листа |
| 9568 | `storonaLista` | 10-klass/rpz-13-python-pervaya-programma | средний | 9169, 9170, 9560, 9563, 9564, 9566, 9567 | первая сторона — ДРАКОН-лист |
| 9569 | `storonaDz` | 10-klass/rpz-13-python-pervaya-programma | средний | 9169, 9170 | вторая сторона — домашнее задание |
| 9570 | `zapustit` | 10-klass/rpz-13-python-pervaya-programma | верхний | 9568, 9569 | обе стороны листа, кнопка печати |
| 9571 | `konspektPoId` | 10-klass/rpz-13-python-pervaya-programma | нижний | — | текст конспекта ДРАКОН-ГРАФ по id |
| 9572 | `risunokKonspekta` | 10-klass/rpz-13-python-pervaya-programma | средний | 9169, 9170, 9561 | конспект ДРАКОН-ГРАФ на «листе бумаги» |
| 9573 | `vpisatPoVysote` | 10-klass/rpz-13-python-pervaya-programma | верхний | 9169 | схема выше maxH — уменьшить целиком (виджет ужимает только по ширине);
// ждёт, пока высота рамки перестанет меняться (виджет дорисовывает после шрифтов) |
| 9574 | `risunokShemy` | 10-klass/rpz-13-python-pervaya-programma | средний | 9169, 9170, 9565 | ДРАКОН-схема (просмотр, шрифт кода) |
| 9575 | `blokKoda` | 10-klass/rpz-13-python-pervaya-programma | средний | 9170 | текст программы моноширинным шрифтом |
| 9576 | `tablicaSvyazki` | 10-klass/rpz-13-python-pervaya-programma | средний | 9169, 9170 | икона ДРАКОН → строка Python |
| 9577 | `gdePisat` | 10-klass/rpz-13-python-pervaya-programma | средний | 9169, 9170 | наша страница Python, иначе запасной сайт |
| 9578 | `osobayaChast` | 10-klass/rpz-13-python-pervaya-programma | средний | 9572, 9574, 9575, 9576, 9577 | что рисует слайд своего вида |
| 9579 | `narisovatSlajd` | 10-klass/rpz-13-python-pervaya-programma | средний | 9170, 9578 | заголовок, особая часть, строки |
| 9580 | `perejti` | 10-klass/rpz-13-python-pervaya-programma | средний | 9579 | на слайд n в пределах колоды |
| 9581 | `klavishi` | 10-klass/rpz-13-python-pervaya-programma | средний | 9580 | стрелки, пробел и PageUp/PageDown (пульт) |
| 9582 | `spisokDlyaMenu` | 10-klass/rpz-13-python-pervaya-programma | нижний | — | слайды для меню Ctrl+Alt+M |
| 9583 | `perejtiPoId` | 10-klass/rpz-13-python-pervaya-programma | средний | 9580 | переход из меню (id — номер слайда строкой) |
| 9584 | `zapustit` | 10-klass/rpz-13-python-pervaya-programma | верхний | 9580, 9581, 9582, 9583 | первый слайд, кнопки, клавиши, меню |
| 9585 | `sozdat` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | создать — новый элемент с классом и текстом |
| 9586 | `yachejka` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9585, 9612 | ячейка — знак, русская клавиша, название буквы |
| 9587 | `setkaAlfavita` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9585, 9586 | сетка алфавита — все 33 русские буквы и их знаки |
| 9588 | `klavishiFinikii` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9612 | клавиши финикийского знака — какие русские буквы его дают |
| 9589 | `yachejkaFinikii` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9585, 9586, 9588 | ячейка финикийской буквы — знак, клавиши, название, предмет |
| 9590 | `setkaFinikii` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9585, 9589 | сетка финикийского письма — 22 буквы |
| 9591 | `liceRazdatki` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9585, 9587, 9590 | лицо раздатки — свой алфавит, алфавит друга, финикийский |
| 9592 | `nomerMemoslova` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | номер мемослова, в котором прячется буква (0 — нет) |
| 9593 | `klavishaKarty` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9585, 9592 | клавиша карты — латиница цветом, кириллица крупно, номер мемослова |
| 9594 | `ryadKarty` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9585, 9593 | ряд карты — клавиши одного ряда |
| 9595 | `nizhnijRyad` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9585 | нижний ряд — Win и Пробел |
| 9596 | `legendaMemoslov` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9585 | легенда — номер, мемослово, где на клавиатуре |
| 9597 | `spisokPravil` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9585 | список правил клавиатуры |
| 9598 | `oborotRazdatki` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9585, 9594, 9595, 9596, 9597 | оборот раздатки — карта клавиатуры с мемословами |
| 9599 | `razdatka` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9591, 9598 | раздатка — лицо и оборот выбранных вариантов |
| 9600 | `nazhatVariant` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9599 | нажать вариант — отметить кнопку и собрать листы |
| 9601 | `vyborVarianta` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9600 | выбор варианта — кнопки на панели |
| 9602 | `moyPut` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9585 | мой путь — квадратики, где ребёнок отмечает свой выбор |
| 9603 | `kopiyaVkleyki` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9585, 9602, 9604 | копия вклейки — конспект и мой путь между линиями разреза |
| 9604 | `razrez` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9585 | разрез — пунктир с ножницами |
| 9605 | `vkleyka` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9603, 9604 | вклейка — две копии на листе |
| 9606 | `shpargalka` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9163, 9169, 9597 | шпаргалка — реплики терминала из tekst.js |
| 9607 | `start` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | верхний | 9176, 9599, 9601, 9605, 9606 | старт — собрать нужный лист |
| 9608 | `sozdat` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | создать — новый элемент с классом и текстом |
| 9609 | `pokazat` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169 | показать — открывает или прячет элемент |
| 9610 | `novoeSostoyanie` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | новое состояние — урок с самого начала |
| 9611 | `zhdat` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | ждать — выполняет действие позже, если ученик не ушёл с экрана |
| 9612 | `znak` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | знак — древний знак русской буквы в алфавите |
| 9613 | `zapisat` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9612 | записать — строка русских букв древними знаками |
| 9614 | `drugoj` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | другой алфавит — алфавит квеста |
| 9615 | `bukvaNazhatiya` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | буква нажатия — что нажал ученик — русская буква, латинская, пробел или ничего |
| 9616 | `skazat` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169 | сказать — Говорун говорит реплику |
| 9617 | `schet` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169 | счёт — строка прогресса на панели Говоруна |
| 9618 | `vzmah` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | взмах — Говорун машет крыльями |
| 9619 | `pechatat` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9611, 9710 | печатать — выводит текст по букве, как терминал |
| 9620 | `pechatatStroki` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9621, 9707 | печатать строки — строки одна за другой с паузой |
| 9621 | `pechatatSnomera` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9611, 9619, 9707 | печатать с номера — строка за строкой, начиная с i |
| 9622 | `strazh` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169 | страж — сразу дописывает реплику в терминал квеста |
| 9623 | `strazhGovorit` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9620, 9707 | страж говорит — строки печатаются в терминале квеста |
| 9624 | `klavisha` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9585, 9612 | клавиша — кнопка-картинка с русской буквой и древним знаком |
| 9625 | `klaviatura` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9585, 9624 | клавиатура — рисует ряды ЙЦУКЕН в алфавите ученика |
| 9626 | `podsvetit` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9627 | подсветить — зажигает на экранных клавиатурах нажатую клавишу |
| 9627 | `zazhech` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | зажечь — клавиша на миг становится нажатой |
| 9628 | `novoePole` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169 | новое поле — поле, куда ученик набирает слово или фразу |
| 9629 | `narisovatBukvu` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9585, 9612 | нарисовать букву — буква появляется русской и превращается в древнюю |
| 9630 | `uvernulsya` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9585, 9612, 9616, 9633 | увернулся — не та буква — механизм уворачивается, знак улетает |
| 9631 | `memoslovo` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | мемослово клавиатуры, в котором прячется буква |
| 9632 | `mercat` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | мерцать — клавиши мемослова мягко мерцают на экранной клавиатуре |
| 9633 | `podskazka` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9616, 9618, 9631, 9632 | подсказка Говоруна — мемослово и мерцание его клавиш |
| 9634 | `prinyat` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9611, 9616, 9629, 9630, 9632 | принять — проверяет букву и кладёт её в поле |
| 9635 | `nazhatie` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9615, 9616, 9626, 9634 | нажатие — всё, что ученик нажимает на клавиатуре |
| 9636 | `vybratAlfavit` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9171, 9637 | выбрать алфавит — ученик берёт буквы своего листа |
| 9637 | `vojtiStol` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9616, 9617 | войти на стол — приветствие и выбор листа |
| 9638 | `novayaSmena` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9171, 9610, 9693 | новая смена — всё с начала для следующей пары |
| 9639 | `kartochkaSlova` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9585, 9613 | слово послания — древние знаки и место для русских букв |
| 9640 | `narisovatPoslanie` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9617, 9639 | нарисовать послание — все слова, текущее выделено |
| 9641 | `slovoGotovo` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9171, 9616, 9618, 9640, 9642 | слово готово — подсветка и следующее слово |
| 9642 | `nachatSlovo` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9609, 9616, 9628, 9641 | начать слово — поле для текущего слова или итог послания |
| 9643 | `vojtiRasshifrovku` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | верхний | 9609, 9616, 9625, 9640, 9642 | войти в расшифровку — послание, поле и клавиатура |
| 9644 | `obrazecShrifta` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9585, 9616 | образец шрифта — карточка полочки |
| 9645 | `polochka` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9609, 9613, 9614, 9616, 9644 | полочка — какой шрифт похож на твои буквы |
| 9646 | `tikPauzy` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9611, 9647 | тик паузы — оставшееся время и кнопка в конце |
| 9647 | `vhodVSistemu` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9609, 9616, 9618, 9620 | вход в систему — терминал печатает подключение, как по SSH, потом кнопка |
| 9648 | `vojtiPauzu` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | верхний | 9169, 9609, 9616, 9617, 9646 | войти в паузу — механизм думает, глаза отдыхают |
| 9649 | `frazaUchenika` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | фраза ученика — выбранный ответ другу |
| 9650 | `shagRedaktora` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9171, 9446, 9651 | шаг редактора — переходит к шагу и перерисовывает окно |
| 9651 | `obnovitRedaktor` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9609, 9616 | обновить редактор — показывает части окна по шагу |
| 9652 | `vybratShrift` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9609, 9616, 9650 | выбрать шрифт — свой древний — дальше, остальные — подсказка |
| 9653 | `spisokShriftov` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9585, 9613, 9652 | список шрифтов — обычные и древние, каждый со своим образцом |
| 9654 | `knopkiFraz` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9585, 9650, 9656 | кнопки фраз — три ответа другу |
| 9655 | `obrazecFrazy` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9585, 9616 | образец фразы — сколько уже набрано |
| 9656 | `nachatNabor` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9628, 9649, 9650, 9655 | начать набор — поле для фразы ответа |
| 9657 | `vojtiRedaktor` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | верхний | 9169, 9613, 9617, 9625, 9649, 9651, 9653, 9654, 9656 | войти в редактор — окно на нужном шаге |
| 9658 | `otpravit` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9616, 9693 | отправить — Говорун уносит послание, начинается квест |
| 9659 | `obnovitKvest` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9609 | показать квест — части экрана по шагу |
| 9660 | `shagKvesta` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9171, 9446, 9659 | шаг квеста — переходит к шагу |
| 9661 | `strokiHahaha` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9649 | строки хвастовства — «ха-ха-ха» и прочитанная фраза |
| 9662 | `strokaNazlo` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9613, 9614 | строка назло — реакция механизма и открытая буква |
| 9663 | `knopkiVybora` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9585 | кнопки выбора — варианты точки квеста |
| 9664 | `tochka1` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9623, 9660, 9662, 9665 | точка 1 — ответ механизму |
| 9665 | `nachatPoslanieKvesta` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9585, 9613, 9614, 9616, 9625, 9628, 9634, 9666 | послание квеста — друг пишет другим алфавитом, первая буква уже открыта |
| 9666 | `zhduNabrano` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9616, 9623, 9660 | «ЖДУ» расшифровано — страж дразнится, потом точка 2 |
| 9667 | `uletet` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9440, 9585, 9612 | улететь — знак улетает к другу |
| 9668 | `tochka2` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9660, 9669 | точка 2 — как передать ответ |
| 9669 | `nachatOtvet` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9609, 9614, 9616, 9625, 9628, 9658, 9670, 9671, 9673 | начать ответ — «ЛЕТИМ» новыми буквами, сразу или по букве |
| 9670 | `obrazecOtveta` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9585 | образец ответа — слово «ЛЕТИМ», набранное зелёным |
| 9671 | `bukvaOtveta` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9622, 9667, 9670, 9672 | буква ответа — образец растёт, при «по одной букве» знак улетает |
| 9672 | `lovitBukvu` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9622 | страж ловит букву — дописывает её в строку «ЛОВЛЮ БУКВЫ: …» |
| 9673 | `otvetNabran` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9609, 9611, 9658, 9675 | ответ набран — по букве сразу в финал, целиком — ждём кнопку |
| 9674 | `otpravitOtvet` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9609, 9611, 9658, 9675 | отправить ответ — всё слово улетает разом |
| 9675 | `posleOtveta` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9623, 9660, 9676, 9680 | после ответа — механизм читает «ЛЕТИМ», друг даёт финикийский шифр |
| 9676 | `strokaChitaet` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | строка «читаю» — как страж прочитал «ЛЕТИМ»: целиком или по букве |
| 9677 | `finNabor` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9625, 9628, 9678, 9679 | финикийский набор — слово финикийскими буквами с образцом |
| 9678 | `bukvaFinikija` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9622, 9679 | финикийская буква — образец растёт, на первую букву страж настораживается |
| 9679 | `obrazecFinikija` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9585 | образец финикийского слова — набранное зелёным |
| 9680 | `nachatDrug` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9616, 9660, 9677, 9681 | начать «Я ДРУГ» — друг просит написать механизму финикийскими буквами |
| 9681 | `drugNabran` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9623, 9660, 9682 | «Я ДРУГ» набрано — механизм узнаёт язык создателя и просит главное слово |
| 9682 | `nachatShlm` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9616, 9618, 9660, 9677, 9693 | начать ШЛМ — подсказка Говоруна и набор главного слова |
| 9683 | `vojtiKvest` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | верхний | 9169, 9616, 9617, 9623, 9659, 9660, 9661, 9663, 9664, 9668, 9685 | войти в квест — механизм хвастается или продолжаем с места |
| 9684 | `gotovoePoslanieKvesta` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9613, 9614, 9665 | готовое послание квеста — «ЖДУ» уже расшифровано (для продолжения с места) |
| 9685 | `prodolzhitKvest` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9616, 9661, 9662, 9665, 9669, 9676, 9680, 9682, 9684, 9707 | продолжить квест — шаг после перехода через меню или перезагрузки |
| 9686 | `klyuchPuti` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | путь — ключ пути ученика, например «a,b» |
| 9687 | `pechatatFinikijskoe` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9611 | финикийское — слово печатается справа налево |
| 9688 | `drugUletaet` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9609, 9616, 9618, 9686 | друг улетает — самолёт, история письма и путь |
| 9689 | `vojtiFinal` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | верхний | 9169, 9609, 9617, 9620, 9686, 9690 | войти в финал — очистить терминал и напечатать реплику пути |
| 9690 | `finalYantar` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9611, 9620, 9691 | финал, янтарь — терминал плавно меняет цвет |
| 9691 | `finalShlm` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9687, 9692 | финал, ШЛМ — слово создателя справа налево |
| 9692 | `finalOtpuskayu` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9620, 9688 | финал, «ОТПУСКАЮ» — механизм отпускает друга |
| 9693 | `perejti` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9171, 9609 | перейти — показывает экран урока |
| 9694 | `spisokEkranov` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | список экранов — для меню учителя |
| 9695 | `ekranProjden` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | экран пройден — он раньше текущего |
| 9696 | `menyuEkranov` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9174, 9693, 9694, 9695 | меню экранов — скрытое меню учителя Ctrl+Alt+M |
| 9697 | `knopki` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9609, 9636, 9638, 9645, 9650, 9658, 9674, 9693 | кнопки — связывает кнопки страницы с действиями |
| 9698 | `zapusk` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | верхний | 9173, 9610, 9635, 9693, 9696, 9697 | запуск — состояние, кнопки, меню, первый экран |
| 9699 | `segodnya` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | сегодня — дата урока по-русски |
| 9700 | `audio` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | аудио — звуковой движок браузера, создаётся по первому нажатию |
| 9701 | `shum` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | шум — короткий отрезок белого шума |
| 9702 | `stuk` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9700, 9701 | стук — удар клавиши печатной машинки |
| 9703 | `zvonok` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9700 | звонок — звоночек каретки в конце строки |
| 9704 | `pokazatScenu` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169 | показать сцену — открывает одну сцену, прячет остальные |
| 9705 | `ochistitTerminal` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169 | очистить терминал — остаётся только курсор |
| 9706 | `ostanovitPechat` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169 | остановить печать — старые таймеры больше ничего не печатают |
| 9707 | `stroki` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | строки — что печатает терминал, по порядку |
| 9708 | `novayaStroka` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169 | новая строка — пустой блок перед курсором |
| 9709 | `pechatatBukvy` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9702, 9703 | печатать буквы — строка по букве со стуком |
| 9710 | `sleduyushchaya` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9711 | следующая — после паузы печатает строку n + 1 |
| 9711 | `pechatatStroku` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9708, 9709, 9710 | печатать строку — номер n из списка, потом следующую |
| 9712 | `pechat` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9169, 9700, 9705, 9706, 9707, 9711 | печать — терминал печатает реплики стража и друга |
| 9713 | `pereklyuchitZvuk` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9163, 9169 | переключить звук — вкл/выкл на видном месте |
| 9714 | `sboj` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9700, 9704, 9706, 9715 | сбой — глитч около 2 секунд, затем терминал |
| 9715 | `terminal` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9704, 9705, 9706 | терминал — чёрный экран с курсором, ждёт кнопку «Печать» |
| 9716 | `titul` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9704, 9705, 9706 | титул — начало урока; «СБРОС» возвращает сюда для репетиции |
| 9717 | `perejti` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | верхний | 9714, 9715, 9716 | перейти — для меню Ctrl+Alt+M |
| 9718 | `zapolnitTeksty` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9163, 9699 | заполнить тексты — подписи из tekst.js |
| 9719 | `knopki` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | верхний | 9169, 9712, 9713, 9714, 9716 | кнопки — связывает кнопки с действиями |
| 9720 | `spisokScen` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | список сцен — для меню учителя |
| 9721 | `tekushchaya` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | текущая сцена — подсветка в меню |
| 9722 | `otkrytList` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | нижний | — | открыть лист — действие кнопки меню |
| 9723 | `sluzhebnoe` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9722 | служебное — ссылки на печатные листы |
| 9724 | `menyu` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | средний | 9693, 9720, 9721, 9723 | меню — скрытое меню сцен Ctrl+Alt+M |
| 9725 | `start` | 2-klass/iiib-11-sozdat-tekstovyj-dokument | верхний | 9697, 9716, 9718, 9724 | старт — приложение учителя готово к уроку |
| 9726 | `novayaDoska` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | табло новой смены — у каждой бригады пустые блоки, нет Светляков |
| 9727 | `zapisat` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9736 | сохранить табло и перерисовать |
| 9728 | `plitkaBrigady` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9170, 9522, 9727, 9729 | номер, огоньки блоков, Светляки бригады |
| 9729 | `svetlyakovBrigady` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | собранный Светляк и его дублёры |
| 9730 | `panelDejstvij` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9169, 9170, 9731 | что отметить выбранной бригаде |
| 9731 | `knopkiBrigady` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9170, 9522, 9727, 9732 | блоки 1–4, «Светляк собран», «+ дублёр», «Готово» |
| 9732 | `knopkaBloka` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9522, 9727 | отметить блок k (повторное нажатие ничего не меняет) |
| 9733 | `gotovnost` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9729 | доля готовности — блоки, Светляки и дублёры всех бригад вместе |
| 9734 | `vsegoSvetlyakov` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9729 | сколько Светляков и дублёров в работе |
| 9735 | `poleZadach` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9169, 9170, 9734 | ряды видов задач; горит по ряду на каждого Светляка |
| 9736 | `narisovat` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9169, 9728, 9730, 9733, 9734, 9735 | всё табло по состоянию |
| 9737 | `novayaSmena` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9726, 9727 | чистое табло для следующего класса |
| 9738 | `imenaVidov` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | «Голос и умный дом · Текст и ответы · …» |
| 9739 | `idEkrana` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | id экрана урока |
| 9740 | `punktMenu` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | экран урока → пункт меню учителя |
| 9741 | `novoeSostoyanie` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9742 | состояние новой смены |
| 9742 | `dobavitEkrany` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | начальное состояние каждого экрана |
| 9743 | `abzac` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9170 | блок с текстом и классом |
| 9744 | `podstavit` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | заменить {ключ} в шаблоне на значения |
| 9745 | `poryadok` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | номера вариантов со сдвигом по длине текста (верный не всегда первый, порядок не прыгает) |
| 9746 | `minut` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | сколько минут идёт смена |
| 9747 | `skazat` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | реплика Светляка в боковой панели |
| 9748 | `oshibka` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9747 | счёт ошибок для тона финала и реплика |
| 9749 | `dobavitPravilo` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9747 | правило мастерской появляется один раз |
| 9750 | `zakrytBlok` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | блок для доски (один раз) |
| 9751 | `blokDoski` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9743, 9744 | плашка «иди к доске», если блок закрыт |
| 9752 | `perejtiNa` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9171, 9747 | следующий экран и реплика Светляка по умолчанию |
| 9753 | `vybory` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9522, 9743, 9745, 9754, 9884 | варианты ответа (перемешаны); верный — dalee(i), неверный — объяснение |
| 9754 | `otvetit` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9171, 9748 | верно — dalee(i), неверно — ошибка с объяснением |
| 9755 | `podskazkiEkrana` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | лестница подсказок открытого экрана |
| 9756 | `klyuchPodskazki` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | у крутилок на экране 2 — своя лестница |
| 9757 | `vzyatPodskazku` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9171, 9747, 9755, 9756, 9758 | следующая ступень лестницы за одну искру |
| 9758 | `tekstPodskazki` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | ступень лестницы, «не нужна» или «искры кончились» |
| 9759 | `panel` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9169, 9170, 9756, 9760 | реплика Светляка, кнопки, правила мастерской |
| 9760 | `spisokPravil` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9169, 9170 | правила мастерской, новое — со вспышкой |
| 9761 | `ekran1` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9170, 9522, 9525, 9737, 9743, 9762, 9884 | мастер рассказывает, стажёр выбирает номер бригады |
| 9762 | `knopkaNomera` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9171, 9522 | номер бригады; первый выбор запускает часы смены |
| 9763 | `ekran2` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9170, 9525, 9743, 9764, 9768, 9776 | цепочка слуха как в «Эхо-Узле», крутилки на шумной кухне, просьбы жителей |
| 9764 | `cepochkaSluha` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9743, 9745, 9765, 9766, 9884 | блоки слуха — нажимать по порядку |
| 9765 | `opisanieBloka` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | «Микрофон (звук)» |
| 9766 | `knopkaSluha` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9522, 9767 | блок слуха; верный следующий — засчитать, иначе — подсказка |
| 9767 | `nazhatSluh` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9171, 9748 | тот ли блок следующий |
| 9768 | `kuhnya` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9522, 9743, 9769, 9775 | две крутилки и «Слушать»; Светляк слышит, если обе в своём окне |
| 9769 | `krutilka` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9170, 9522, 9743, 9770, 9773 | ручка с циферблатом, «−» и «+»; тянуть мышью — тоже крутит |
| 9770 | `ciferblat` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9743, 9771 | SVG ручки — стрелка по значению |
| 9771 | `tyanut` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9171, 9772 | поворот ручки мышью или пальцем — вверх и вправо больше |
| 9772 | `ustanovit` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | значение ручки в своих пределах |
| 9773 | `povernut` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9171, 9772 | шаг ручки кнопкой |
| 9774 | `slyshno` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | что расслышал Светляк при этих ручках |
| 9775 | `slushat` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9171, 9747, 9774 | попытка услышать просьбу на кухне |
| 9776 | `prosbyZhitelej` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9743, 9749, 9753, 9777 | ещё три просьбы и вопрос «почему две не выполнены» |
| 9777 | `strokaProsby` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9170, 9743 | просьба жителя и ответ помощника с отметкой |
| 9778 | `ekran3` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9170, 9525, 9743, 9750, 9751, 9779, 9782, 9784, 9785 | пейджер специалистов, прогноз → проверка, «кто умнее», открытие |
| 9779 | `pejdzherSpecialistov` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9743, 9780, 9884 | кнопки специалистов |
| 9780 | `knopkaSpecialista` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9171, 9522 | специалист; уже подключённый — не нажимается |
| 9781 | `imyaSpecialista` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | имя специалиста по id |
| 9782 | `prognoz` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9522, 9743, 9744, 9781, 9783, 9884 | «как думаешь, что выйдет?» — до проверки |
| 9783 | `sdelatPrognoz` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9171, 9747, 9749 | запомнить прогноз, подключить специалиста, сравнить |
| 9784 | `itogSpecialista` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9170, 9743, 9777, 9781 | что сделал подключённый специалист |
| 9785 | `kartaVoprosa` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9743, 9747, 9753 | вопрос экрана с разбором; ответ — в S[ekran].otvet |
| 9786 | `ekran4` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9170, 9525, 9743, 9788, 9789 | икона крупно — для чего она? Шесть икон подряд |
| 9787 | `variantyIkony` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | верный ответ и ответы двух других икон |
| 9788 | `zadanieIkony` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9743, 9747, 9753, 9787 | очередная икона и три варианта |
| 9789 | `vseIkony` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9743, 9790 | шесть узнанных икон с подписями — памятка |
| 9790 | `kartochkaIkony` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9743 | икона и её дело |
| 9791 | `ekran5` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9170, 9743, 9792, 9793, 9794, 9796 | схема слева, маршрут и счётчик сбоку; три маршрута, потом «шампур» |
| 9792 | `klassyMarshruta` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | пройденные блоки — зелёные |
| 9793 | `tekushchijMarshrut` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9170, 9522, 9743, 9744, 9795 | просьба, счётчик, ошибка, «следующий маршрут» |
| 9794 | `nazhatMarshrut` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9171, 9748 | верный следующий блок — в путь, иначе — подсказка |
| 9795 | `sledMarshrut` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9171 | записать число команд и начать следующий маршрут |
| 9796 | `itogMarshrutov` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9525, 9743, 9785 | сколько команд в каждом маршруте, вопрос о самом быстром, правило шампура |
| 9797 | `ekran6` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9170, 9525, 9743, 9750, 9751, 9798, 9799, 9800, 9801 | рассказ о выборе, схема с флажками, четыре просьбы — куда пойдёт |
| 9798 | `rasskazVybora` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9170 | как работает икона «Выбор» |
| 9799 | `klassyVybora` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | последний нажатый флажок и его команда — зелёные (верно) или красные (неверно) |
| 9800 | `zadanieVybora` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9743 | просьба — нажать вариант на схеме |
| 9801 | `nazhatVariant` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9171, 9747, 9748 | флажок совпал с просьбой — следующая просьба |
| 9802 | `ekran7` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9170, 9525, 9743, 9803 | схема помощника слева, вопросы по ней сбоку |
| 9803 | `voprosKapota` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9743, 9747, 9753 | очередной вопрос по схеме |
| 9804 | `ekran8` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9170, 9525, 9743, 9750, 9751, 9805, 9806, 9811 | ученик сам заполняет выводы, потом тетрадь и генератор |
| 9805 | `vsePropuski` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | все пропуски заполнены верно |
| 9806 | `shablonKonspekta` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9743, 9807 | строки конспекта; пропуски — кнопки выбора |
| 9807 | `strokaShablona` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9170, 9743, 9808 | строка с пропуском {n} — текст до, варианты, текст после |
| 9808 | `propusk` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9170, 9745, 9809 | заполненный пропуск или три варианта |
| 9809 | `knopkaSlova` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9522, 9810 | слово-кандидат для пропуска |
| 9810 | `zapolnit` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9171, 9747, 9748 | верное слово — в пропуск, неверное — подсказка, где это было |
| 9811 | `tetradIGenerator` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9170, 9522, 9743, 9812, 9813, 9884 | шаги, готовый текст, копирование, генератор, «сделал» |
| 9812 | `otmetitTetrad` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9171, 9749 | текст и схема в тетради — новое правило «готово после проверки» |
| 9813 | `skopirovatKonspekt` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9171, 9747 | текст конспекта — в буфер обмена (нет буфера — ничего) |
| 9814 | `ekran9` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9170, 9525, 9743, 9744, 9815, 9817, 9821, 9822, 9824 | карточки моделей, сборка, ★ дублёр |
| 9815 | `kartochkiModelej` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9743, 9816 | семь карточек: кто сделал, для чего, чем силён |
| 9816 | `kartochkaModeli` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9170, 9743 | карточка одной модели |
| 9817 | `sborka` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9170, 9743, 9818 | для каждого вида задач — выбор модели; pole — набор, pNe — отказы |
| 9818 | `strokaVida` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9522, 9743, 9819 | вид задачи и кнопки моделей; чужая модель — отказ «не моё дело» |
| 9819 | `postavitModel` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9171, 9744, 9820 | модель подходит виду и не проверяет сама себя — поставить, иначе — её отказ |
| 9820 | `samaSebya` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9744, 9749 | на проверку нельзя ставить ту же модель, что пишет программы |
| 9821 | `sobrano` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | у всех видов задач есть модель |
| 9822 | `raznyhModelej` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | сколько разных моделей под капотом |
| 9823 | `otlichij` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | сколько видов задач у дублёра закрыто другой моделью |
| 9824 | `dubler` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9743, 9817, 9821, 9823 | ★ резерв для быстрых — другой состав |
| 9825 | `ekran10` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9170, 9525, 9743, 9746, 9750, 9751, 9826, 9827, 9837 | два заказа через общий файл и посредника; при нехватке времени — один |
| 9826 | `speshim` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9171, 9522, 9743 | мастер предлагает пропустить второй заказ |
| 9827 | `tekushchijZakaz` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9522, 9743, 9828, 9835, 9884 | заказ, его шаг и варианты действий |
| 9828 | `variantyShaga` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9829, 9830 | готовые варианты шага или «действие → модель» |
| 9829 | `poAlfavitu` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | порядок вариантов по тексту (верный не всегда первый) |
| 9830 | `variantyModelej` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9744, 9831, 9833 | своя модель из сборки (верно) и до двух моделей, которых этому не учили (неверно) |
| 9831 | `dobavitChuzhuyu` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9832 | модель, которую этому не учили, — неверный вариант (всего не больше трёх) |
| 9832 | `chuzhojVariant` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9744, 9834 | неверный вариант — модель и её отказ |
| 9833 | `modelPoId` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | карточка модели по id (нет — заглушка) |
| 9834 | `imyaVida` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | название вида задач по id |
| 9835 | `vypolnitShag` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9171, 9747, 9748, 9749, 9836 | верно — строка в общий файл и следующий шаг, неверно — объяснение |
| 9836 | `sledShag` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | следующий шаг заказа или следующий заказ |
| 9837 | `okoshkoFajla` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9743 | общий файл — строки «кто: что» |
| 9838 | `ekran11` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9170, 9743, 9839, 9840, 9842 | сломанная схема слева, шаги ремонта сбоку; после ремонта — эталон |
| 9839 | `klassyRemonta` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | найденная поломка подсвечена |
| 9840 | `shagRemonta` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9525, 9743, 9753, 9841 | что делать на этом шаге ремонта |
| 9841 | `zakonchitRemont` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9747 | схема починена — открыть эталон для сверки |
| 9842 | `nazhatRemont` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9171, 9748 | шаг 1 — найти блок не на месте, шаг 2 — место, куда он встаёт |
| 9843 | `ekran12` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9170, 9743, 9844, 9845, 9848 | вопросы по своей ДРАКОН-ГРАФ-схеме, сборка вывода, ДЗ и концовка |
| 9844 | `voprosItoga` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9743, 9747, 9753 | вопрос по схеме в тетради |
| 9845 | `sobratVyvod` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9743, 9745, 9846, 9884 | части вывода (с лишними) — нажимать по порядку |
| 9846 | `knopkaChasti` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9522, 9847 | часть вывода; уже взятая — серая |
| 9847 | `vzyatChast` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9171, 9748 | следующая по порядку часть — в вывод, иначе — подсказка |
| 9848 | `final` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9743, 9849 | вывод — в тетрадь, мост, ДЗ, концовка по скрытому счёту |
| 9849 | `koncovka` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | тон финала по искрам и ошибкам |
| 9850 | `pokazatEkran` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9169, 9759, 9851 | построить экран заново по состоянию и показать только его |
| 9851 | `shapka` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9169, 9746, 9852 | экран, точки, часы, искры, звёзды, бригада |
| 9852 | `tochki` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9853 | точки всех экранов для шапки |
| 9853 | `tochkaEkrana` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | точка в шапке — пройден, открыт, впереди |
| 9854 | `novayaSmena` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9171, 9741 | начать заново для следующего стажёра |
| 9855 | `zapolnenie` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9856, 9857, 9858, 9859, 9860, 9862, 9863, 9864, 9865, 9867, 9868 | данные по умолчанию для пропущенных экранов (меню учителя) |
| 9856 | `zap1` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | номер бригады и часы |
| 9857 | `zap2` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9749 | слух, крутилки и вопрос пройдены |
| 9858 | `zap3` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9749, 9750 | оба специалиста испробованы, ответ верный |
| 9859 | `zap4` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | все иконы узнаны |
| 9860 | `zap5` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9861 | три маршрута пройдены, ответ верный |
| 9861 | `dlinaPuti` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | число команд маршрута |
| 9862 | `zap6` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9750 | все просьбы разведены по вариантам |
| 9863 | `zap7` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | вопросы под капотом пройдены |
| 9864 | `zap8` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9749, 9750 | пропуски заполнены, конспект в тетради |
| 9865 | `zap9` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9822, 9866 | Светляк собран из первых подходящих моделей |
| 9866 | `pervayaModel` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | первая модель, которая подходит виду задач (кроме krome) |
| 9867 | `zap10` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9749, 9750 | заказы выполнены |
| 9868 | `zap11` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | схема починена |
| 9869 | `pejdzherMastera` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9171, 9747 | пейджер — общий совет мастера, без искр |
| 9870 | `obnovitChasy` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9851 | часы в шапке раз в полминуты |
| 9871 | `strokaModeli` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | строка таблицы — модель, кто сделал, упор, роль у нас |
| 9872 | `zapolnitList` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9871 | схема-эталон, тексты конспектов, таблица моделей |
| 9873 | `svgEl` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | элемент SVG с атрибутами |
| 9874 | `stroki` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9875 | текст иконы по строкам не длиннее n знаков |
| 9875 | `dobavitSlovo` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | слово — в последнюю строку, если влезает, иначе в новую |
| 9876 | `tochki` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9877 | контур иконы по её типу (центр x, верх y) |
| 9877 | `para` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | точка [x, y] → «x,y» для SVG |
| 9878 | `kontur` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9852, 9873 | фигура иконы — овал, прямоугольник или многоугольник |
| 9879 | `nadpis` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9873, 9874 | текст иконы по центру, в одну-три строки |
| 9880 | `liniya` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9873, 9877 | ломаная по точкам |
| 9881 | `metka` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9873 | подпись «Да» / «Нет» у развилки |
| 9882 | `novayaRaskladka` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | накопитель раскладки — узлы, линии, подписи, правый край |
| 9883 | `postavit` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9446 | узел в точку (x — центр, y — верх) |
| 9884 | `ryad` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9446 | простые шаги столбиком под точкой (x, y); возвращает низ последнего |
| 9885 | `prostoj` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9883 | ввод, действие, вывод — линия сверху и икона |
| 9886 | `vopros` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9881, 9884, 9885 | развилка — «да» вниз по шампуру, «нет» вправо в ветку и обратно ниже ветки |
| 9887 | `vybor` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9885, 9888 | выбор — шина, варианты столбцами, общий стык ниже самого длинного |
| 9888 | `variant` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9883, 9884 | флажок варианта и его шаги; низ запоминается для стыка |
| 9889 | `rasstavit` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9882, 9883, 9884, 9885 | заголовок, шаги по шампуру, конец |
| 9890 | `stil` | 5-klass/iiib-08-ii-pomoshchniki | нижний | — | оформление схемы (один раз на страницу) |
| 9891 | `gruppaUzla` | 5-klass/iiib-08-ii-pomoshchniki | средний | 9873, 9878, 9879 | икона с надписью; нажимается, если задан najat |
| 9892 | `narisovat` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9169, 9873, 9880, 9889, 9890, 9891 | схема в элемент el (содержимое заменяется) |
| 9893 | `ikona` | 5-klass/iiib-08-ii-pomoshchniki | верхний | 9169, 9873, 9890, 9891 | одна икона крупно (азбука икон) |
| 9894 | `kartochkaSleda` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | один след из досье; ложный след — записка |
| 9895 | `kartochkaMifa` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | утверждение, ответ раскрывается щелчком |
| 9896 | `postroitDosye` | 6-klass/iiib-13-zashchita-akkauntov | верхний | 9894, 9895 | следы, вопросы, мифы и шаблон генератора |
| 9897 | `prostoj` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | открыт ли лист с подсказкой |
| 9898 | `strokaTreka` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | строка карты; в простом листе — трек и сервис заполнены |
| 9899 | `risovatTreki` | 6-klass/iiib-13-zashchita-akkauntov | средний | 9897, 9898 | шапка «трек → сервис → защита → риск» и три строки |
| 9900 | `risovatBatarejku` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | пять пустых делений и плюс |
| 9901 | `risovatSpiski` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | чек-лист и задания домой |
| 9902 | `risovatGraf` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | три схемы конспекта — по своим местам |
| 9903 | `pechatProstogo` | 6-klass/iiib-13-zashchita-akkauntov | средний | 9897 | открыть лист с подсказкой и напечатать |
| 9904 | `risovatList` | 6-klass/iiib-13-zashchita-akkauntov | верхний | 9897, 9899, 9900, 9901, 9902, 9903 | всё на листе и кнопки печати |
| 9905 | `punktMifa` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | ключ к карточке «правда или выдумка» |
| 9906 | `postroitShpargalku` | 6-klass/iiib-13-zashchita-akkauntov | верхний | 9905 | ключи и сверка из общих текстов урока |
| 9907 | `znachenie` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | текст из TEKST по пути «paroli.vyvod» |
| 9908 | `podstavitTeksty` | 6-klass/iiib-13-zashchita-akkauntov | средний | 9169, 9907 | элементы с data-t получают текст урока |
| 9909 | `zapolnitSpisok` | 6-klass/iiib-13-zashchita-akkauntov | средний | 9169 | пункты списка из массива строк |
| 9910 | `podstavitSpiski` | 6-klass/iiib-13-zashchita-akkauntov | средний | 9169, 9907, 9909 | элементы с data-spisok получают пункты |
| 9911 | `kadr` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | один кадр комикса |
| 9912 | `risovatKadry` | 6-klass/iiib-13-zashchita-akkauntov | средний | 9911 | кадры комикса по номерам из data-kadry |
| 9913 | `karta` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | карточка «правда или выдумка»; ответ — по щелчку |
| 9914 | `risovatMify` | 6-klass/iiib-13-zashchita-akkauntov | средний | 9913 | четыре карточки П-16 |
| 9915 | `stroka` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | строка таблицы из ячеек (th — для шапки) |
| 9916 | `tablica` | 6-klass/iiib-13-zashchita-akkauntov | средний | 9915 | шапка и строки в таблицу id |
| 9917 | `pary` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | из списка записей — строки из двух полей |
| 9918 | `risovatTablicy` | 6-klass/iiib-13-zashchita-akkauntov | средний | 9909, 9916, 9917 | образец треков, защита, единые ID, правила пароля |
| 9919 | `vpisat` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | высокая схема вписывается в слайд по высоте |
| 9920 | `slajdGrafa` | 6-klass/iiib-13-zashchita-akkauntov | средний | 9919 | слайд одной схемы конспекта — рисунок и что за схема, из чего, зачем |
| 9921 | `risovatGrafSlajdy` | 6-klass/iiib-13-zashchita-akkauntov | средний | 9920 | каждая схема конспекта — на своё место graf-1…graf-3 |
| 9922 | `skrytye` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | ещё не показанные по щелчку элементы слайда |
| 9923 | `pokazat` | 6-klass/iiib-13-zashchita-akkauntov | нижний | — | показывает слайд n |
| 9924 | `vpered` | 6-klass/iiib-13-zashchita-akkauntov | средний | 9922, 9923 | следующий щелчок слайда или следующий слайд |
| 9925 | `nazad` | 6-klass/iiib-13-zashchita-akkauntov | средний | 9923 | предыдущий слайд |
| 9926 | `klavisha` | 6-klass/iiib-13-zashchita-akkauntov | средний | 9924, 9925 | стрелки, пробел, PageUp/PageDown |
| 9927 | `postroit` | 6-klass/iiib-13-zashchita-akkauntov | средний | 9908, 9910, 9912, 9914, 9918, 9921 | все тексты, кадры, карточки, таблицы и схемы |
| 9928 | `nachat` | 6-klass/iiib-13-zashchita-akkauntov | верхний | 9923, 9924, 9925, 9926, 9927 | подготовить слайды и кнопки |
| = 9257 | `dobavitEsliEst` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | букву в список, если у неё есть знак в алфавите |
| = 9258 | `bukvyAlfavita` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9257 | порядок букв таблицы — финикийское по своим именам, остальные по русскому алфавиту |
| = 9260 | `tablicaAlfavita` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9258, 9455 | сетка «знак — русская буква» (у финикийского — и имя) |
| = 9261 | `grecheskij` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9455 | 24 буквы, гласные подчёркнуты |
| = 9262 | `shifr` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | слово древними знаками (финикийское — справа налево само) |
| = 9263 | `konspekty` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9264 | три схемы ДРАКОН-ГРАФ и что писать в генераторе |
| = 9264 | `blokKonspekta` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9170 | заголовок, рисунок и текст для генератора |
| = 9265 | `otvetZadaniya` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | правильный ответ задания врат |
| = 9266 | `otvety` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9170, 9265, 9267 | таблица ответов приложения для шпаргалки |
| = 9267 | `stroka` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9170 | строка таблицы из ячеек |
| = 9268 | `zapustit` | 7-klass/inf-11-alfavity-i-yazyki | верхний | 9169, 9260, 9261, 9262, 9263, 9266 | заполнить все места листа и кнопку печати |
| = 9269 | `ryadZnakov` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9169, 9170 | слово или весь алфавит древними знаками |
| = 9270 | `grecheskij` | 7-klass/inf-11-alfavity-i-yazyki | верхний | 9169, 9170 | 24 буквы, гласные выделены |
| = 9271 | `pometkaRoditelya` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | от кого пошёл алфавит; глаголица — отдельная ветка |
| = 9272 | `kletkaDereva` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9169, 9170, 9271 | алфавит дерева — имя, век, число знаков, примета |
| = 9273 | `derevo` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9169, 9170, 9272 | дерево письменности по TEKST.DEREVO — ряд на каждое поколение |
| = 9274 | `risunokKonspekta` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9169, 9170 | конспект ДРАКОН-ГРАФ по номеру |
| = 9275 | `osobayaChast` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9261, 9269, 9273, 9274 | что рисует слайд своего вида |
| = 9276 | `narisovatSlajd` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9170, 9275 | заголовок, особая часть, строки и фраза об авторстве |
| = 9277 | `perejti` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9276 | на слайд n в пределах колоды |
| = 9278 | `klavishi` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9277 | стрелки, пробел и PageUp/PageDown (пульт) |
| = 9279 | `spisokDlyaMenu` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | слайды для меню Ctrl+Alt+M |
| = 9280 | `perejtiPoId` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9277 | переход из меню (id — номер слайда строкой) |
| = 9281 | `zapustit` | 7-klass/inf-11-alfavity-i-yazyki | верхний | 9277, 9278, 9279, 9280 | первый слайд, кнопки, клавиши, меню |
| = 9282 | `novoeSostoyanie` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | чистый путь — ни ключей, ни решений, все искры на месте |
| = 9283 | `resheno` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | решено ли задание |
| = 9284 | `otmetitResheno` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9171 | записать решение и сохранить путь |
| = 9285 | `knopka` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9170 | кнопка с надписью и действием |
| = 9286 | `pokazatOtklik` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9169 | текст отклика с оттенком verno / neverno / podskazka |
| = 9287 | `normalizovat` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | ответ ученика без пробелов, заглавными, ё как е |
| = 9288 | `obnovitShapku` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9170 | звание, связка ключей и искры подсказок |
| = 9289 | `nazvanieEkrana` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | название экрана по id |
| = 9290 | `pokazatEkran` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9171, 9288, 9289 | показать один экран, спрятать остальные |
| = 9291 | `vydatKlyuch` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9171, 9288 | ключ в связку и новое звание |
| = 9292 | `podskazkaSCenoj` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9171, 9286, 9288 | следующий шаг подсказки за одну искру |
| = 9293 | `knopkaPodskazki` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9285, 9292 | кнопка «подсказка за искру» |
| = 9294 | `zadanieNabor` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9170, 9267, 9283, 9285, 9293, 9295, 9297, 9303 | вопрос, поле ввода, проверка и подсказка |
| = 9295 | `proveritNabor` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9284, 9286, 9287, 9296, 9297 | сравнить набранное с ответом |
| = 9296 | `otklikNevernogo` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9287 | ответ цифрами вместо слова — «верно по смыслу», иначе — «пока не то» |
| = 9297 | `prinyat` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9286 | отметить блок решённым |
| = 9298 | `zadanieVybor` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9170, 9283, 9285, 9293, 9297, 9299 | вопрос с вариантами; verno === undefined — подходит любой ответ |
| = 9299 | `proveritVybor` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9284, 9286, 9297 | верный вариант принимаем, неверный подсвечиваем |
| = 9300 | `cepochka` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9283, 9301 | задания по очереди — следующее видно, когда решено предыдущее |
| = 9301 | `prokrutitKNovomu` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9302 | показать первое открытое и ещё не решённое задание |
| = 9302 | `pokazatBlok` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | плавно докрутить колонку до блока |
| = 9303 | `znakiNadpisi` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9170, 9304 | надпись древними знаками; под знаком — русская буква, если уже прочитана |
| = 9304 | `znakNadpisi` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9170 | древний знак и под ним русская буква (если открыта); пробел — промежуток |
| = 9305 | `dobavitEsliEst` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | букву в список, если у неё есть знак в алфавите |
| = 9306 | `bukvyTablicy` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9257 | финикийское — по своим именам; остальные — весь русский алфавит, где есть знак |
| = 9307 | `podpisBukvy` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | «имя — Б», если имя известно, иначе просто буква |
| = 9308 | `tablicaAlfavita` | 7-klass/inf-11-alfavity-i-yazyki | верхний | 9170, 9306, 9307, 9455 | знак, имя и русская буква; опорная буква подсвечена |
| = 9309 | `postroitVrata` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9170, 9291, 9300, 9310, 9311, 9312, 9313, 9314, 9316 | экран врат — рассказ, надпись, задания, ключ |
| = 9310 | `aktivnayaNadpis` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9283 | надпись последнего открытого задания с надписью — к ней и таблица |
| = 9311 | `panelTablicy` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9170, 9260 | таблица алфавита надписи с заголовком |
| = 9312 | `klyuchiVrat` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | ключи заданий врат по порядку |
| = 9313 | `blokiVrat` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9309, 9315 | блоки заданий врат; после решения экран перестраивается |
| = 9314 | `rasskazVrat` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9170, 9283 | заголовок врат, рассказ и тень следующей двери |
| = 9315 | `sozdatZadanie` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9294, 9298 | задание нужного вида |
| = 9316 | `knopkaDalshe` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9283, 9285, 9290 | переход к следующим вратам, когда всё решено |
| = 9317 | `kartochka` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9170, 9283, 9285, 9297, 9318, 9319 | запись и три ответа «что с ней» |
| = 9318 | `perevesti` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | русское слово — древними знаками |
| = 9319 | `proveritKartochku` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9284, 9286, 9297 | верный вид ответа принимаем |
| = 9320 | `strokaKonspekta` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9170, 9283, 9285, 9297, 9321, 9322, 9323 | ученик дописывает строку ДРАКОН-ГРАФ и видит схему |
| = 9321 | `poleKonspekta` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9170 | поле для строки ученика с прошлым ответом |
| = 9322 | `narisovat` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | схема по строке ученика |
| = 9323 | `proveritKonspekt` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9284, 9286, 9297 | в ответе должно быть главное слово |
| = 9324 | `finalnyjBlok` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9170 | золотой ключ и звание |
| = 9325 | `postroitVrata3` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9170, 9298, 9317, 9320, 9326, 9327 | карточки, парадокс, языки, строка конспекта, мост, финал |
| = 9326 | `rasskazTretih` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9170 | правило третьих врат |
| = 9327 | `cepochkaTretih` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9283, 9291, 9301, 9324 | правые блоки открываются после всех карточек и друг за другом |
| = 9328 | `postroitVse` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9309, 9325 | все экраны по текущему состоянию |
| = 9329 | `reshitEkranZaUchenika` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9284, 9291 | для меню учителя — заполнить пропущенный экран ответами |
| = 9330 | `ekranGotov` | 7-klass/inf-11-alfavity-i-yazyki | нижний | — | все задания экрана решены |
| = 9331 | `nachatZanovo` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9171, 9282, 9290, 9328 | новая смена — чистый путь |
| = 9332 | `zapolnenie` | 7-klass/inf-11-alfavity-i-yazyki | средний | 9329 | как меню учителя решает пропущенные врата |
| = 9333 | `nastrojkiMenu` | 7-klass/inf-11-alfavity-i-yazyki | верхний | 9174, 9290, 9328, 9330, 9331, 9332 | экраны и заполнение пропущенных для меню учителя |
| = 9334 | `zapustit` | 7-klass/inf-11-alfavity-i-yazyki | верхний | 9177, 9290, 9328, 9331 | собрать экраны, повесить кнопки, вернуть ученика на его экран |
| 9929 | `novoeSostoyanie` | 8-klass/iiib-09-restavraciya | нижний | — | пустое состояние смены |
| 9930 | `minutOtStarta` | 8-klass/iiib-09-restavraciya | нижний | — | целых минут от начала испытания 1 (до старта — 0) |
| 9931 | `zapisatShag` | 8-klass/iiib-09-restavraciya | средний | 9171, 9446, 9930 | шаг схемы «Экспертиза» → в журнал с минутой и в строку статуса |
| 9932 | `ochki` | 8-klass/iiib-09-restavraciya | средний | 9955 | очки многоборья по сданным испытаниям, прогонам и задачам |
| 9933 | `proveritPorog` | 8-klass/iiib-09-restavraciya | верхний | 9930, 9952 | прошло porogSerediny минут, «Середины» не сданы — они становятся ★ (решение автора 5) |
| 9934 | `obnovitStatus` | 8-klass/iiib-09-restavraciya | верхний | 9930, 9932 | строка статуса сверху |
| 9935 | `postroitKody` | 8-klass/iiib-09-restavraciya | средний | 9171, 9937 | кнопки кодов экспертов |
| 9936 | `postroitGipotezy` | 8-klass/iiib-09-restavraciya | средний | 9171, 9937 | кнопки гипотез |
| 9937 | `postroitStart` | 8-klass/iiib-09-restavraciya | средний | 9935, 9936 | экран старта заново по состоянию |
| 9938 | `nachatIspytaniya` | 8-klass/iiib-09-restavraciya | средний | 9931, 9967 | старт часов и переход к сетке |
| 9939 | `kletkaYarkosti` | 8-klass/iiib-09-restavraciya | средний | 9943 | ячейка таблицы с числом и серым цветом |
| 9940 | `tablicaYarkosti` | 8-klass/iiib-09-restavraciya | средний | 9939 | картинка (или функция клетки и размер) → таблица с серыми клетками |
| 9941 | `narisovatIshodnik` | 8-klass/iiib-09-restavraciya | средний | 9940 | исходник 4 × 4 в таблицу id |
| 9942 | `narisovatPrimer` | 8-klass/iiib-09-restavraciya | средний | 9940 | разобранный пример — картинка 2 × 2, результат и пояснения |
| 9943 | `cvet` | 8-klass/iiib-09-restavraciya | нижний | — | яркость 0–8 → серый цвет |
| 9944 | `proveritKletku` | 8-klass/iiib-09-restavraciya | средний | 9943 | поле ввода → отметка верно/неверно, цвет, запись в состояние |
| 9945 | `sleduyushcheePole` | 8-klass/iiib-09-restavraciya | нижний | — | после цифры — фокус на следующую клетку |
| 9946 | `kletkaVvoda` | 8-klass/iiib-09-restavraciya | верхний | 9944, 9945, 9949 | клетка таблицы с полем ввода |
| 9947 | `kletkaVerna` | 8-klass/iiib-09-restavraciya | нижний | — | в клетке (i, j) испытания стоит верное число |
| 9948 | `skolkoVerno` | 8-klass/iiib-09-restavraciya | средний | 9947 | число верных клеток испытания |
| 9949 | `proveritSetku` | 8-klass/iiib-09-restavraciya | средний | 9171, 9948, 9950 | все клетки верны → испытание сдано (минута в журнал) |
| 9950 | `sdatIspytanie` | 8-klass/iiib-09-restavraciya | средний | 9930, 9931, 9952 | отметить сдачу, решить про «Середины» по порогу |
| 9951 | `pokazatPodskazku` | 8-klass/iiib-09-restavraciya | средний | 9171 | следующая подсказка испытания (−1 очко) |
| 9952 | `pokazatSetku` | 8-klass/iiib-09-restavraciya | нижний | — | кнопки перехода с испытаний 1 и 2, пометки ★ |
| 9953 | `postroitFoto` | 8-klass/iiib-09-restavraciya | средний | 9171, 9954 | выбор фото и ссылки на файлы |
| 9954 | `ssylkaFajla` | 8-klass/iiib-09-restavraciya | нижний | — | ссылка «скачать» на файл фото |
| 9955 | `progonGotov` | 8-klass/iiib-09-restavraciya | нижний | — | у прогона есть вердикт и слово |
| 9956 | `knopkaVerdikta` | 8-klass/iiib-09-restavraciya | средний | 9171, 9960 | одна кнопка вердикта v у прогона id |
| 9957 | `knopkiVerdikta` | 8-klass/iiib-09-restavraciya | средний | 9956 | кнопки вердиктов прогона |
| 9958 | `vseProgony` | 8-klass/iiib-09-restavraciya | средний | 9955 | все прогоны протокола заполнены |
| 9959 | `poleSlova` | 8-klass/iiib-09-restavraciya | средний | 9171, 9960 | одно слово к прогону |
| 9960 | `postroitProgony` | 8-klass/iiib-09-restavraciya | средний | 9955, 9957, 9958, 9959 | строки протокола и кнопка «Вскрыть подлинник» |
| 9961 | `vskryt` | 8-klass/iiib-09-restavraciya | средний | 9931 | показать подлинник выбранного фото |
| 9962 | `postroitObratnuyu` | 8-klass/iiib-09-restavraciya | средний | 9171, 9963 | поля обратной задачи с проверкой |
| 9963 | `otmetka` | 8-klass/iiib-09-restavraciya | нижний | — | ✔ / ✘ / пусто для ответа задачи |
| 9964 | `podskazkaObratnoj` | 8-klass/iiib-09-restavraciya | средний | 9171 | следующая ступень лестницы подсказок |
| 9965 | `mozhnoZakonchit` | 8-klass/iiib-09-restavraciya | средний | 9958 | протокол, вывод (≥ 6 слов) и обе галочки |
| 9966 | `pokazatFinal` | 8-klass/iiib-09-restavraciya | средний | 9930, 9932 | блок «Протокол эксперта» |
| 9967 | `perejtiNa` | 8-klass/iiib-09-restavraciya | средний | 9171, 9953, 9960, 9962, 9965, 9966 | показать экран, сохранить |
| 9968 | `zapolnitZagolovok` | 8-klass/iiib-09-restavraciya | нижний | — | название и правило испытания k ('Sosed' / 'Serediny') |
| 9969 | `postroitVse` | 8-klass/iiib-09-restavraciya | верхний | 9456, 9941, 9942, 9968, 9998 | тексты, схемы, сетки |
| 9970 | `privyazatKnopki` | 8-klass/iiib-09-restavraciya | верхний | 9171, 9938, 9951, 9961, 9964, 9967, 9971, 9973 | обработчики кнопок и полей |
| 9971 | `privyazatItog` | 8-klass/iiib-09-restavraciya | средний | 9161, 9171, 9965 | поля вывода, галочки, кнопка «Протокол готов» |
| 9972 | `vosstanovitPolya` | 8-klass/iiib-09-restavraciya | верхний | 9949 | значения полей из состояния |
| 9973 | `novayaSmena` | 8-klass/iiib-09-restavraciya | средний | 9929 | чистое состояние для следующей пары |
| 9974 | `zapolnitStart` | 8-klass/iiib-09-restavraciya | нижний | — | код, гипотеза и старт часов по умолчанию (служебное меню) |
| 9975 | `zapolnenie` | 8-klass/iiib-09-restavraciya | верхний | 9974, 9976 | данные по умолчанию для пропущенных экранов (меню Ctrl+Alt+M) |
| 9976 | `zapolnitSetku` | 8-klass/iiib-09-restavraciya | средний | 9930 | эталон во все клетки испытания (служебное меню) |
| 9977 | `zapolnitHod` | 8-klass/iiib-09-restavraciya | нижний | — | таблица хода урока с нарастающими минутами |
| 9978 | `zapolnitSetku` | 8-klass/iiib-09-restavraciya | нижний | — | таблица ответов испытания kak |
| 9979 | `zapolnitOtvety` | 8-klass/iiib-09-restavraciya | верхний | 9976 | сетки, обратная задача, пороги |
| 9980 | `zapolnitList` | 8-klass/iiib-09-restavraciya | нижний | — | конспект ДРАКОН-ГРАФ для печати (схемы — картинками из kartinki/, их снимает shemy_png.py по tekst.js) |
| 9981 | `sluchajnoe` | 8-klass/iiib-09-restavraciya | нижний | — | генератор псевдослучайных чисел от зерна (один код — одна и та же картинка) |
| 9982 | `sl` | 8-klass/iiib-09-restavraciya | нижний | — | следующее псевдослучайное число 0…1 генератора g |
| 9983 | `pryamougolnik` | 8-klass/iiib-09-restavraciya | средний | 9943 | залитый прямоугольник цветом |
| 9984 | `mnogougolnik` | 8-klass/iiib-09-restavraciya | средний | 9943 | залитый многоугольник по точкам [[x, y], …] |
| 9985 | `nebo` | 8-klass/iiib-09-restavraciya | средний | 9983 | небо и земля сцены |
| 9986 | `dom` | 8-klass/iiib-09-restavraciya | средний | 9447, 9983, 9984, 9985 | дом с крышей, окнами и деревом |
| 9987 | `mayak` | 8-klass/iiib-09-restavraciya | средний | 9983, 9984, 9985 | маяк на скале у моря |
| 9988 | `most` | 8-klass/iiib-09-restavraciya | средний | 9447, 9983, 9985 | каменный мост через реку |
| 9989 | `gory` | 8-klass/iiib-09-restavraciya | средний | 9983, 9984, 9985 | горы со снежными вершинами и озеро |
| 9990 | `narisovatScenu` | 8-klass/iiib-09-restavraciya | средний | 9986, 9987, 9988, 9989 | сцена по виду |
| 9991 | `sepiya` | 8-klass/iiib-09-restavraciya | средний | 9982 | перевести пиксели в старую коричневатую фотографию с зерном |
| 9992 | `carapiny` | 8-klass/iiib-09-restavraciya | средний | 9447, 9982 | светлые царапины и тёмные пятна |
| 9993 | `ugol` | 8-klass/iiib-09-restavraciya | средний | 9984 | оторванный угол — белая бумага на месте части снимка |
| 9994 | `umenshit` | 8-klass/iiib-09-restavraciya | нижний | — | уменьшить картинку вдвое — мелкая и мутная, как старый снимок |
| 9995 | `isporchennaya` | 8-klass/iiib-09-restavraciya | верхний | 9981, 9990, 9991, 9992, 9993, 9994 | холст со старой испорченной картинкой (вид сцены, зерно) |
| 9996 | `skachat` | 8-klass/iiib-09-restavraciya | нижний | — | сохранить холст файлом PNG |
| 9997 | `novoeSostoyanie` | 8-klass/iiib-09-restavraciya | нижний | — | состояние новой смены |
| 9998 | `vidKletki` | 8-klass/iiib-09-restavraciya | нижний | — | какая клетка 7×7 — 'ishodnaya' (обе координаты чётные), 'liniya' или 'kvadrat' |
| 9999 | `staraya` | 8-klass/iiib-09-restavraciya | нижний | — | яркость старой клетки 4×4 |
| 10000 | `poSosedu` | 8-klass/iiib-09-restavraciya | средний | 9999 | верная клетка 7×7 по ближайшему соседу — копия старой (⌊i/2⌋, ⌊j/2⌋) |
| 10001 | `billinejno` | 8-klass/iiib-09-restavraciya | средний | 9999 | верная клетка 7×7 по билинейной — среднее старых соседей (одна, две или четыре клетки) |
| 10002 | `klyuch` | 8-klass/iiib-09-restavraciya | нижний | — | имя клетки «i,j» для хранения ввода |
| 10003 | `minutOtStarta` | 8-klass/iiib-09-restavraciya | нижний | — | сколько минут прошло от старта экспертизы (по часам ученического ноутбука) |
| 10004 | `abzac` | 8-klass/iiib-09-restavraciya | средний | 9170 | абзац текста с классом |
| 10005 | `pole` | 8-klass/iiib-09-restavraciya | средний | 9170 | поле ввода с подсказкой, значением и действием при вводе |
| 10006 | `zagolovok` | 8-klass/iiib-09-restavraciya | средний | 9170 | заголовок раздела экрана |
| 10007 | `otmetka` | 8-klass/iiib-09-restavraciya | верхний | 9170 | строка «✓ сделано» или «… впереди» для чекера |
| 10008 | `soobshchit` | 8-klass/iiib-09-restavraciya | нижний | — | короткое сообщение под действием (ок — зелёное, иначе розовое) |
| 10009 | `cvetKletki` | 8-klass/iiib-09-restavraciya | нижний | — | серый цвет по яркости 0…100 |
| 10010 | `risunokSetki` | 8-klass/iiib-09-restavraciya | средний | 9170, 10009 | холст с картинкой из клеток (размер n, функция яркости) |
| 10011 | `podpisannyjRisunok` | 8-klass/iiib-09-restavraciya | средний | 9170 | картинка с подписью снизу |
| 10012 | `chisloVvoda` | 8-klass/iiib-09-restavraciya | нижний | — | число из клетки ввода или NaN |
| 10013 | `yachejkaSoseda` | 8-klass/iiib-09-restavraciya | средний | 9170, 9171, 9998, 9999, 10000, 10002, 10009 | клетка таблицы соседа — старая (число) или поле ввода |
| 10014 | `tablicaSoseda` | 8-klass/iiib-09-restavraciya | средний | 9170, 10013 | таблица 7×7 для ближайшего соседа |
| 10015 | `oshibkiStroki` | 8-klass/iiib-09-restavraciya | средний | 9998, 10000, 10002, 10012 | клетки строки i, где ввод не совпал с соседом |
| 10016 | `proveritStroku` | 8-klass/iiib-09-restavraciya | средний | 9171, 10008, 10015, 10060 | проверить текущую строку соседа; верно — следующая строка |
| 10017 | `bilRukami` | 8-klass/iiib-09-restavraciya | средний | 10002 | клетки, которые ученик считает сам |
| 10018 | `bilNeverna` | 8-klass/iiib-09-restavraciya | средний | 10001, 10012 | клетка билинейной посчитана неверно |
| 10019 | `vSkobkah` | 8-klass/iiib-09-restavraciya | нижний | — | «(i,j)» для сообщения |
| 10020 | `poleBil` | 8-klass/iiib-09-restavraciya | средний | 9170, 9171, 9998, 10005 | поле ввода для клетки билинейной (i, j) |
| 10021 | `proveritBil` | 8-klass/iiib-09-restavraciya | средний | 9171, 10008, 10017, 10018, 10019, 10060 | проверить три клетки билинейной; верно — алгоритм достраивает остальные |
| 10022 | `blokBil` | 8-klass/iiib-09-restavraciya | средний | 9170, 9930, 10004, 10006, 10023, 10024 | блок второго алгоритма — по времени от старта (решение автора № 4) |
| 10023 | `reshenieUchitelya` | 8-klass/iiib-09-restavraciya | средний | 9170, 9171, 9522, 9930, 10004, 10060 | прошло больше 18 минут — второй алгоритм даёт или нет учитель |
| 10024 | `zadanieBil` | 8-klass/iiib-09-restavraciya | средний | 9170, 9522, 10004, 10017, 10020, 10021 | три клетки руками (по строке, по столбцу, по квадрату) и проверка |
| 10025 | `voprosyZhetonov` | 8-klass/iiib-09-restavraciya | нижний | — | вопросы этапа 3 — откуда взялась клетка (билинейная — если её давали) |
| 10026 | `knopkaZhetona` | 8-klass/iiib-09-restavraciya | средний | 9171, 9522, 10060, 10073 | кнопка жетона для вопроса |
| 10027 | `strokaZhetonov` | 8-klass/iiib-09-restavraciya | средний | 9170, 10004, 10026, 10029 | вопрос и три жетона |
| 10028 | `zhetonyVerny` | 8-klass/iiib-09-restavraciya | средний | 10025, 10029 | все вопросы жетонов отвечены верно |
| 10029 | `zhetonVeren` | 8-klass/iiib-09-restavraciya | нижний | — | на вопрос жетона дан верный ответ |
| 10030 | `tekushchayaOperaciya` | 8-klass/iiib-09-restavraciya | средний | 10031 | первая незаписанная операция (все записаны — '') |
| 10031 | `operaciyaZapisana` | 8-klass/iiib-09-restavraciya | нижний | — | в протоколе операции есть итог («не умеет» или жетон + слово) |
| 10032 | `kartaOperacii` | 8-klass/iiib-09-restavraciya | средний | 9170, 10004, 10006, 10030, 10031, 10033, 10039 | карточка операции — прогноз, «Студия», вердикт, слово |
| 10033 | `shagiOperacii` | 8-klass/iiib-09-restavraciya | средний | 10004, 10034, 10035, 10038 | шаги текущей операции по схеме «Экспертиза»: прогноз → «Студия» → вердикт → слово |
| 10034 | `shagStudii` | 8-klass/iiib-09-restavraciya | средний | 9170, 9522, 10004, 10038, 10047 | просьба для «Студии» с кнопкой копирования и выбор «справилась / не умеет» |
| 10035 | `shagSlova` | 8-klass/iiib-09-restavraciya | средний | 9170, 9171, 9522, 10005, 10036 | одно слово — что именно угадал или выдумал (без слова не засчитано) |
| 10036 | `zapisatSlovo` | 8-klass/iiib-09-restavraciya | средний | 9171, 10037, 10063 | засчитать операцию, если слово есть |
| 10037 | `alertNet` | 8-klass/iiib-09-restavraciya | средний | 10073 | напоминание в облачке помощника, что слово обязательно |
| 10038 | `ryadVyborov` | 8-klass/iiib-09-restavraciya | средний | 9170, 9171, 9522, 10065 | ряд кнопок-вариантов; выбор записывается действием и перестраивает экран |
| 10039 | `strokaProtokola` | 8-klass/iiib-09-restavraciya | нижний | — | итог операции одной строкой |
| 10040 | `polyaZadachi` | 8-klass/iiib-09-restavraciya | средний | 9170, 9171, 10005 | четыре поля обратной задачи |
| 10041 | `proveritZadachu` | 8-klass/iiib-09-restavraciya | средний | 9171, 10008, 10042, 10043, 10063, 10073 | проверить ответы задачи; все верны — задача решена |
| 10042 | `otvetNeveren` | 8-klass/iiib-09-restavraciya | средний | 10012 | ответ на вопрос задачи неверный |
| 10043 | `tekstVoprosa` | 8-klass/iiib-09-restavraciya | нижний | — | текст вопроса задачи |
| 10044 | `blokZadachi` | 8-klass/iiib-09-restavraciya | средний | 9170, 9522, 10004, 10006, 10040, 10041, 10045 | обратная задача и ★ для быстрых |
| 10045 | `blokZvezdy` | 8-klass/iiib-09-restavraciya | средний | 9170, 9171, 9522, 10004, 10005, 10008 | ★-задание — формулы для n×n; ответ открывается после записи |
| 10046 | `tekstPodpisi` | 8-klass/iiib-09-restavraciya | нижний | — | подпись под обработанным фото с кодом эксперта |
| 10047 | `skopirovat` | 8-klass/iiib-09-restavraciya | средний | 10073 | скопировать текст в буфер; не вышло — показать его в облачке |
| 10048 | `blokAvtorstva` | 8-klass/iiib-09-restavraciya | средний | 9170, 9171, 9522, 10004, 10006, 10046, 10047, 10049, 10063 | подпись «обработано ИИ» и сохранение картинки для занятия 10 |
| 10049 | `galochka` | 8-klass/iiib-09-restavraciya | средний | 9170, 9171, 10071 | флажок с подписью; изменение записывается действием |
| 10050 | `blokVyvoda` | 8-klass/iiib-09-restavraciya | средний | 9170, 9171, 9522, 10004, 10006, 10051 | вывод своими словами и сдача протокола |
| 10051 | `sdatProtokol` | 8-klass/iiib-09-restavraciya | средний | 9171, 10063, 10073 | протокол сдан, если вывод не короче 20 знаков |
| 10052 | `zapisana` | 8-klass/iiib-09-restavraciya | средний | 10031 | операция записана в протокол (для фильтра) |
| 10053 | `blokProtokola` | 8-klass/iiib-09-restavraciya | средний | 9170, 10004, 10006, 10039, 10052 | «Мой протокол» — всё записанное экспертом |
| 10054 | `blokKonspekta` | 8-klass/iiib-09-restavraciya | средний | 9170, 9522, 10004, 10006, 10047 | конспект ДРАКОН-ГРАФ урока в тетрадь и вход в генератор (после сдачи протокола) |
| 10055 | `postroitE1` | 8-klass/iiib-09-restavraciya | средний | 9169, 9170, 9522, 9525, 9973, 10004, 10056, 10057, 10059, 10071 | бюро экспертизы — код, старт, гипотеза, картинка |
| 10056 | `blokKoda` | 8-klass/iiib-09-restavraciya | средний | 9170, 9171, 9522, 10006, 10055 | выбор кода эксперта; выбор запускает часы экспертизы |
| 10057 | `blokGipotezy` | 8-klass/iiib-09-restavraciya | средний | 9170, 10004, 10006, 10038 | гипотеза бюро до проверки |
| 10058 | `vidSceny` | 8-klass/iiib-09-restavraciya | нижний | — | сцена картинки по коду эксперта (у соседей разные) |
| 10059 | `blokKartinki` | 8-klass/iiib-09-restavraciya | средний | 9170, 9171, 9522, 10004, 10006, 10055, 10058 | испорченная картинка эксперта и кнопка «Скачать» |
| 10060 | `postroitE2` | 8-klass/iiib-09-restavraciya | средний | 9169, 9170, 9525, 10004, 10022, 10028, 10061, 10062, 10071 | увеличение руками — сосед, второй алгоритм по времени, жетоны |
| 10061 | `blokSoseda` | 8-klass/iiib-09-restavraciya | средний | 9170, 9522, 9999, 10004, 10006, 10010, 10011, 10014, 10016 | таблица ближайшего соседа и проверка строки |
| 10062 | `blokSravneniya` | 8-klass/iiib-09-restavraciya | средний | 9170, 9999, 10000, 10001, 10006, 10010, 10011, 10025, 10027 | три картинки рядом и вопросы жетонов (этап 3 — затруднение) |
| 10063 | `postroitE3` | 8-klass/iiib-09-restavraciya | средний | 9169, 9170, 10030, 10032, 10044, 10048, 10050, 10053, 10054, 10064, 10071 | экспертиза в «Студии» — операции по схеме, задача, подпись, вывод |
| 10064 | `blokStudii` | 8-klass/iiib-09-restavraciya | средний | 9170, 10004 | вход в «Студию» и своя картинка рядом |
| 10065 | `perestroitTekushchij` | 8-klass/iiib-09-restavraciya | средний | 10055, 10060, 10063 | перерисовать открытый экран |
| 10066 | `idEkrana` | 8-klass/iiib-09-restavraciya | нижний | — | id экрана из описания |
| 10067 | `shagChekhera` | 8-klass/iiib-09-restavraciya | средний | 10031 | шаг чекера для операции «Студии» |
| 10068 | `imyaEkrana` | 8-klass/iiib-09-restavraciya | нижний | — | название открытого экрана |
| 10069 | `perejtiNa` | 8-klass/iiib-09-restavraciya | верхний | 9171, 10065, 10066, 10072 | открыть экран id |
| 10070 | `shagiChekhera` | 8-klass/iiib-09-restavraciya | средний | 10028, 10067 | шаги ДРАКОН-схемы экрана и сделан ли каждый |
| 10071 | `obnovitChekher` | 8-klass/iiib-09-restavraciya | средний | 9169, 9930, 9963, 10068, 10070 | чекер процесса, часы и код в шапке |
| 10072 | `pokazatShemu` | 8-klass/iiib-09-restavraciya | средний | 9169 | ДРАКОН-схема шага рядом с работой (экран 2 — «Увеличение», иначе — «Экспертиза») |
| 10073 | `skazat` | 8-klass/iiib-09-restavraciya | средний | 9169 | реплика помощника в облачке |
| 10074 | `klyuchPodskazki` | 8-klass/iiib-09-restavraciya | средний | 10030 | какая лестница подсказок сейчас (по экрану и шагу) |
| 10075 | `vzyatPodskazku` | 8-klass/iiib-09-restavraciya | верхний | 9171, 10073, 10074 | следующая ступень лестницы (до 3 подсказок, П-2) |
| 10076 | `novayaSmena` | 8-klass/iiib-09-restavraciya | верхний | 9171, 9929, 9967, 10073 | новая смена — чистое состояние, первый экран |
| 10077 | `zapolnenie` | 8-klass/iiib-09-restavraciya | верхний | 10078, 10079 | данные по умолчанию для пропущенных экранов (меню Ctrl+Alt+M) |
| 10078 | `zapolnitE1` | 8-klass/iiib-09-restavraciya | нижний | — | пропущенный экран 1 — код A, старт сейчас, гипотеза «не знаю», картинка скачана |
| 10079 | `zapolnitE2` | 8-klass/iiib-09-restavraciya | нижний | — | пропущенный экран 2 — сосед готов, билинейная пропущена, жетоны верные |
| 10080 | `os` | 8-klass/iiib-09-restavraciya | нижний | — | новая координата сетки «Середины» → старые (одна — копия, две — середина) |
| 10081 | `sosedIz` | 8-klass/iiib-09-restavraciya | нижний | — | картинка, клетка (i, j) увеличенной вдвое → яркость родителя |
| 10082 | `seredinyIz` | 8-klass/iiib-09-restavraciya | средний | 10080 | картинка, клетка (i, j) сетки «Середины» → среднее соседей |
| 10083 | `vidKletki` | 8-klass/iiib-09-restavraciya | нижний | — | клетка (i, j) «Середин» → 'kopiya', 'sr2' или 'sr4' |
| 10084 | `etalonSosed` | 8-klass/iiib-09-restavraciya | верхний | 10081 | клетка (i, j) сетки 8 × 8 — яркость родителя |
| 10085 | `etalonSerediny` | 8-klass/iiib-09-restavraciya | верхний | 10082 | клетка (i, j) сетки 7 × 7 — среднее соседей |
| 10086 | `sohranitKod` | instrumenty/python | средний | 9169 | записать код в localStorage; памяти нет — работаем дальше |
| 10087 | `prochitatKod` | instrumenty/python | нижний | — | сохранённый код или начальный |
| 10088 | `napisat` | instrumenty/python | средний | 9169 | добавить текст в окно вывода |
| 10089 | `prochitatModul` | instrumenty/python | нижний | — | файл стандартной библиотеки Skulpt |
| 10090 | `vvod` | instrumenty/python | средний | 9169, 10088 | input() — поле ввода прямо в окне вывода, ответ по Enter |
| 10091 | `nastroit` | instrumenty/python | средний | 10088, 10089, 10090 | Skulpt — вывод, модули, ввод, Python 3 |
| 10092 | `zapustit` | instrumenty/python | средний | 9169, 10086, 10088, 10091 | выполнить код из редактора |
| 10093 | `tabulyaciya` | instrumenty/python | нижний | — | Tab в редакторе — 4 пробела, а не переход к кнопке |
| 10094 | `start` | instrumenty/python | верхний | 9169, 10086, 10087, 10092, 10093 | код в редактор, кнопки, Ctrl+Enter, меню |
| = 9336 | `prochitatHranilishche` | instrumenty/shapka-uroka | нижний | — | сохранённые ответы или null |
| = 9337 | `zapisatHranilishche` | instrumenty/shapka-uroka | нижний | — | сохранить ответы |
| = 9338 | `steretHranilishche` | instrumenty/shapka-uroka | нижний | — | забыть ответы |
| = 9339 | `vsePolya` | instrumenty/shapka-uroka | нижний | — | все поля всех разделов по порядку |
| = 9340 | `pustoe` | instrumenty/shapka-uroka | нижний | — | строка без текста |
| = 9341 | `prochitatShablony` | instrumenty/shapka-uroka | нижний | — | сохранённые шаблоны {имя: значения} |
| = 9342 | `zapisatShablony` | instrumenty/shapka-uroka | нижний | — | сохранить все шаблоны |
| 10095 | `prochitatSvoiPriemy` | instrumenty/shapka-uroka | нижний | — | приёмы, которые учитель внёс из своих механик [{id, podpis, gde}] |
| 10096 | `zapisatSvoiPriemy` | instrumenty/shapka-uroka | нижний | — | сохранить свои приёмы |
| 10097 | `prochitatSvoiPredmety` | instrumenty/shapka-uroka | нижний | — | свои предметы учителя (список строк) |
| 10098 | `zapisatSvoiPredmety` | instrumenty/shapka-uroka | нижний | — | сохранить свои предметы |
| = 9343 | `nachalnye` | instrumenty/shapka-uroka | средний | 9339, 9440 | значения по умолчанию для всех полей |
| = 9344 | `zagruzit` | instrumenty/shapka-uroka | средний | 9336, 9339, 9343 | значения по умолчанию, поверх — сохранённые ответы |
| 10099 | `variantyPolya` | instrumenty/shapka-uroka | средний | 9340, 10097 | варианты списка; у предмета — ещё свои предметы и сохранённое значение |
| ≠ 9345 | `spisokVyborov` | instrumenty/shapka-uroka | верхний | 9169, 9170, 10099 | выпадающий список с пустым пунктом «—» |
| 10100 | `knopkiSvoih` | instrumenty/shapka-uroka | средний | 9170 | «+ свой» и «− убрать свой» у списка со своими вариантами |
| = 9346 | `stroka` | instrumenty/shapka-uroka | верхний | 9169, 9170 | однострочное поле нужного типа |
| = 9347 | `abzac` | instrumenty/shapka-uroka | верхний | 9169, 9170 | многострочное поле |
| = 9348 | `strokaSpiska` | instrumenty/shapka-uroka | средний | 9170 | одна строка нумерованного списка с кнопкой «убрать» |
| = 9349 | `nomerSpisok` | instrumenty/shapka-uroka | верхний | 9170, 9348 | нумерованный список строк и кнопка «добавить» |
| = 9350 | `galochka` | instrumenty/shapka-uroka | средний | 9170, 9351 | одна галочка артефакта, у приложения — число экранов |
| = 9351 | `chisloRyadom` | instrumenty/shapka-uroka | средний | 9170 | поле числа рядом с галочкой («экранов») |
| ≠ 9352 | `galochki` | instrumenty/shapka-uroka | средний | 9170, 9350, 10101 | все галочки артефактов |
| 10101 | `variantyGalochek` | instrumenty/shapka-uroka | средний | 10095 | варианты галочек; у приёмов — ещё свои приёмы учителя |
| 10102 | `svodkaGalochek` | instrumenty/shapka-uroka | средний | 10101 | «Выбрано: 2 — П-1 …; П-11 …» для свёрнутого списка |
| 10103 | `knopka` | instrumenty/shapka-uroka | средний | 9170 | кнопка type=button с текстом и меткой действия |
| 10104 | `okno` | instrumenty/shapka-uroka | средний | 9170, 9352, 10103 | экранное окно со списком галочек столбиком и прокруткой |
| 10105 | `galochkiVOkne` | instrumenty/shapka-uroka | верхний | 9170, 10102, 10103, 10104 | свёрнутый список — сводка, кнопка «Выбрать…» и окно |
| ≠ 9353 | `kartochkaPolya` | instrumenty/shapka-uroka | средний | 9170, 10100, 10103 | подпись и поле ввода |
| = 9354 | `kartochkaRazdela` | instrumenty/shapka-uroka | средний | 9170, 9353 | раздел формы с номером и полями |
| = 9355 | `narisovatFormu` | instrumenty/shapka-uroka | средний | 9354 | построить все разделы заново |
| = 9356 | `znachenieSpiska` | instrumenty/shapka-uroka | нижний | — | строки нумерованного списка |
| = 9357 | `znachenieGalochek` | instrumenty/shapka-uroka | средний | 9169 | галочки и число экранов |
| = 9358 | `znachenieIz` | instrumenty/shapka-uroka | средний | 9169, 9356, 9357 | значение поля из формы |
| = 9359 | `prochitatFormu` | instrumenty/shapka-uroka | средний | 9339, 9358 | все значения из формы в состояние |
| = 9360 | `formatDaty` | instrumenty/shapka-uroka | нижний | — | «2026-11-23» → «23.11.2026 (пн)» |
| = 9361 | `tekstSpiska` | instrumenty/shapka-uroka | средний | 9340 | строки списка с номерами, каждая с новой строки |
| = 9362 | `tekstArtefakta` | instrumenty/shapka-uroka | средний | 9340 | «приложение — да (экранов: 5)» или «слайды — нет» |
| ≠ 9363 | `tekstResursov` | instrumenty/shapka-uroka | средний | 10101 | отмеченные ресурсы с адресами, каждый с новой строки |
| = 9364 | `tekstPolya` | instrumenty/shapka-uroka | средний | 9340, 9360 | значение поля для шапки |
| 10106 | `dopolnenieSpiska` | instrumenty/shapka-uroka | средний | 9363 | галочки после списка (приёмы в разделе механик) — отмеченные с адресами |
| ≠ 9365 | `strokaRazdela` | instrumenty/shapka-uroka | средний | 9361, 9362, 9364, 9366, 10106 | одна строка шапки «N) Раздел. Поле: …; Поле: …» |
| = 9366 | `strokaResursov` | instrumenty/shapka-uroka | средний | 9363, 9364 | раздел «Наши ресурсы» — отмеченные и «ещё» |
| = 9367 | `tekstShapki` | instrumenty/shapka-uroka | средний | 9365 | вся шапка одним блоком |
| = 9368 | `skolkoPustyh` | instrumenty/shapka-uroka | средний | 9365 | сколько пометок «не заполнено» в строках разделов |
| = 9369 | `polyaShablona` | instrumenty/shapka-uroka | средний | 9339 | поля, которые входят в шаблон (не свои у урока) |
| = 9370 | `snimokShablona` | instrumenty/shapka-uroka | средний | 9369, 9440 | значения полей шаблона из состояния |
| = 9371 | `narisovatShablony` | instrumenty/shapka-uroka | средний | 9169, 9341 | список шаблонов в выпадающем меню |
| = 9372 | `pokazatShapku` | instrumenty/shapka-uroka | средний | 9367, 9368 | текст шапки и счётчик пустых полей справа |
| 10107 | `obnovitSvodki` | instrumenty/shapka-uroka | средний | 9339, 10102 | сводки свёрнутых списков по текущим значениям |
| ≠ 9373 | `obnovit` | instrumenty/shapka-uroka | средний | 9337, 9359, 9372, 10107 | форма → состояние → хранилище → текст шапки |
| = 9374 | `perestroit` | instrumenty/shapka-uroka | средний | 9337, 9355, 9372 | нарисовать форму по состоянию и обновить шапку |
| = 9375 | `soobshchit` | instrumenty/shapka-uroka | средний | 9169 | короткая надпись у кнопок на 3 секунды |
| = 9376 | `kopirovatZapasnoj` | instrumenty/shapka-uroka | нижний | — | копировать выделением поля (старые браузеры, file://) |
| = 9377 | `skopirovat` | instrumenty/shapka-uroka | средний | 9367, 9373, 9375, 9376 | шапку в буфер обмена |
| 10108 | `kopirovatTekstZapasnoj` | instrumenty/shapka-uroka | нижний | — | копировать текст через временное поле (file://, старые браузеры) |
| 10109 | `skopirovatPromt` | instrumenty/shapka-uroka | средний | 9375, 10108 | промт Алисы в буфер обмена |
| 10110 | `podklyuchitPromt` | instrumenty/shapka-uroka | средний | 10103, 10109 | кнопка промта, если промт собран (promt-dannye.js) |
| = 9378 | `ochistit` | instrumenty/shapka-uroka | средний | 9379 | спросить и сбросить форму |
| = 9379 | `sbrosit` | instrumenty/shapka-uroka | средний | 9338, 9343, 9355, 9372, 9375 | вернуть значения по умолчанию и забыть ответы |
| = 9380 | `vybratShablon` | instrumenty/shapka-uroka | средний | 9341, 9374, 9375, 9440 | подставить выбранный шаблон, свои поля урока не трогать |
| = 9381 | `sohranitShablon` | instrumenty/shapka-uroka | средний | 9373, 9382 | сохранить текущие ответы как шаблон под именем |
| = 9382 | `zapisatShablon` | instrumenty/shapka-uroka | средний | 9341, 9342, 9370, 9371, 9375 | добавить или заменить шаблон и показать его в списке |
| = 9383 | `udalitShablon` | instrumenty/shapka-uroka | средний | 9341, 9342, 9371 | удалить выбранный шаблон после подтверждения |
| = 9384 | `dobavitStroku` | instrumenty/shapka-uroka | средний | 9359, 9374 | новая пустая строка в нумерованном списке |
| = 9385 | `ubratStroku` | instrumenty/shapka-uroka | средний | 9359, 9374 | убрать строку списка механик по номеру |
| 10111 | `dobavitPredmet` | instrumenty/shapka-uroka | средний | 9359, 9374, 9375, 10097, 10098 | спросить новый предмет, добавить в свои и выбрать |
| 10112 | `ubratPredmet` | instrumenty/shapka-uroka | средний | 9359, 9374, 9375, 10097, 10098 | убрать выбранный свой предмет (готовые из формы не убираются) |
| 10113 | `novyePriemy` | instrumenty/shapka-uroka | нижний | — | строки механик, которых ещё нет среди приёмов → новые приёмы учителя |
| 10114 | `vnestiMehaniki` | instrumenty/shapka-uroka | средний | 9359, 9374, 9375, 10095, 10096, 10113 | механики учителя → свои приёмы (отмечены в шапке, ждут обобщения Claude) |
| 10115 | `dobavitPriem` | instrumenty/shapka-uroka | средний | 9359, 9374, 10095, 10096, 10113, 10116 | спросить и добавить свой приём |
| 10116 | `otkrytOkno` | instrumenty/shapka-uroka | нижний | — | показать окно со списком поля |
| ≠ 9386 | `nazhatie` | instrumenty/shapka-uroka | средний | 9384, 9385, 10111, 10112, 10114, 10115, 10116 | кнопки внутри формы («+ механика», «×», «+ свой», «− убрать свой», окна списков) |
| 10117 | `kursPoFajlu` | instrumenty/shapka-uroka | нижний | — | курс плана по имени файла или null |
| 10118 | `kursyPredmeta` | instrumenty/shapka-uroka | средний | 10117 | файлы курсов для предмета и класса (нет связи — пусто) |
| 10119 | `klassKursa` | instrumenty/shapka-uroka | средний | 10117 | класс для уроков курса — выбранный в форме, а если у курса его нет и класс в курсе один — этот один |
| 10120 | `urokiKursa` | instrumenty/shapka-uroka | средний | 10117 | уроки курса для класса (нет — пустой список) |
| 10121 | `spisokKursov` | instrumenty/shapka-uroka | средний | 9169 | список курсов плана, выбран — fajl |
| 10122 | `strokaUroka` | instrumenty/shapka-uroka | нижний | — | текст пункта списка «✅ 11. Цвет» |
| 10123 | `spisokUrokov` | instrumenty/shapka-uroka | средний | 9169, 10119, 10120, 10122 | уроки выбранного курса и класса |
| 10124 | `gotovnost` | instrumenty/shapka-uroka | нижний | — | строка о готовности урока для поля «Место в блоке» |
| 10125 | `mestoIzPlana` | instrumenty/shapka-uroka | средний | 10117, 10119, 10124 | строка «урок N из M по плану …; в журнале …; готовность …» |
| 10126 | `bezKodov` | instrumenty/shapka-uroka | нижний | — | текст опоры без кодов пунктов («B2 · типы данных» → «типы данных») |
| 10127 | `dataIzPlana` | instrumenty/shapka-uroka | нижний | — | «01.02» из плана → «2027-02-01» по учебному году (не дата — пусто) |
| 10128 | `doIzPlana` | instrumenty/shapka-uroka | нижний | — | тема прошлого урока и его итог, если записан |
| 10129 | `obyazatelnoIzPlana` | instrumenty/shapka-uroka | средний | 10126 | содержание урока и опора из плана «на деле» (нет их — значение prezhnee) |
| 10130 | `pustyeUroka` | instrumenty/shapka-uroka | средний | 9339, 9440 | поля урока (свои у урока и «Обязательно») — значения по умолчанию |
| 10131 | `znacheniyaIzPlana` | instrumenty/shapka-uroka | средний | 10119, 10125, 10127, 10128, 10129, 10130 | поля урока очищены, затем заполнены из урока плана номер i |
| 10132 | `vzyatIzPlana` | instrumenty/shapka-uroka | средний | 9359, 9374, 9375, 10119, 10120, 10131 | выбранный урок плана → тема, место, до и после, обязательно, дата |
| 10133 | `obnovitPlan` | instrumenty/shapka-uroka | средний | 10118, 10121, 10123 | курс по предмету и классу, список уроков (если план подключён) |
| 10134 | `podklyuchitPlan` | instrumenty/shapka-uroka | средний | 10123, 10132, 10133 | блок «Урок из плана» |
| = 9387 | `pustoeZnachenie` | instrumenty/shapka-uroka | средний | 9340 | поле ещё не заполнено (для меню Ctrl+Alt+M) |
| = 9388 | `zapolnitRazdel` | instrumenty/shapka-uroka | средний | 9359, 9374, 9387, 9440 | пустые поля раздела — примером (меню Ctrl+Alt+M) |
| = 9389 | `razdelGotov` | instrumenty/shapka-uroka | средний | 9387 | в разделе нет пустых полей |
| = 9390 | `nastrojkiMenu` | instrumenty/shapka-uroka | верхний | 9388, 9389 | разделы формы как экраны меню Ctrl+Alt+M |
| = 9391 | `podklyuchitShablony` | instrumenty/shapka-uroka | средний | 9371, 9380, 9381, 9383 | список шаблонов и его кнопки |
| ≠ 9392 | `zapusk` | instrumenty/shapka-uroka | верхний | 9177, 9344, 9355, 9372, 9373, 9377, 9378, 9386, 9391, 10110, 10134 | загрузить ответы, нарисовать форму, повесить кнопки |

Копии общих слов в уроках (атомов не дают): 58 — 1-klass/iiib-11-cvet/govorun.js:dlitelnostChteniya, 1-klass/iiib-11-cvet/govorun.js:golosRusskij, 1-klass/iiib-11-cvet/govorun.js:napisat, 1-klass/iiib-11-cvet/govorun.js:podklyuchit, 1-klass/iiib-11-cvet/govorun.js:povtorit, 1-klass/iiib-11-cvet/govorun.js:proiznesti, 1-klass/iiib-11-cvet/govorun.js:radost, 1-klass/iiib-11-cvet/govorun.js:skazat, 1-klass/iiib-11-cvet/govorun.js:zakonchit, 1-klass/iiib-11-cvet/govorun.js:zapasnojSrok, 1-klass/iiib-11-cvet/govorun.js:zapomnitGolos, 1-klass/iiib-11-cvet/kanva.js:knopkaPechati, 1-klass/iiib-11-cvet/kanva.js:narisovatKonspekt, 1-klass/iiib-11-cvet/slajdy.js:el, 1-klass/iiib-11-cvet/slajdy.js:narisovatKonspekt, 1-klass/iiib-11-cvet/slajdy.js:podklyuchitMenu, 1-klass/iiib-11-cvet/trenazher.js:el, 1-klass/iiib-11-cvet/trenazher.js:podklyuchitMenu, 1-klass/iiib-11-cvet/trenazher.js:sohranit, 1-klass/iiib-11-cvet/trenazher.js:tekushchijEkran, 1-klass/iiib-11-cvet/trenazher.js:zagruzit, 1-klass/iiib-11-cvet/trenazher.js:zanovo, 10-klass/iiib-11-mashinnoe-obuchenie/prilozhenie.js:idEkranov, 10-klass/rpz-13-python-pervaya-programma/list.js:sozdat, 10-klass/rpz-13-python-pervaya-programma/slajdy.js:sozdat, 2-klass/iiib-11-sozdat-tekstovyj-dokument/listy.js:el, 2-klass/iiib-11-sozdat-tekstovyj-dokument/listy.js:knopkaPechati, 2-klass/iiib-11-sozdat-tekstovyj-dokument/listy.js:napisat, 2-klass/iiib-11-sozdat-tekstovyj-dokument/ostrov.js:el, 2-klass/iiib-11-sozdat-tekstovyj-dokument/ostrov.js:sohranit, 2-klass/iiib-11-sozdat-tekstovyj-dokument/ostrov.js:tekushchijEkran, 2-klass/iiib-11-sozdat-tekstovyj-dokument/ostrov.js:zagruzit, 2-klass/iiib-11-sozdat-tekstovyj-dokument/uchitel.js:el, 2-klass/iiib-11-sozdat-tekstovyj-dokument/uchitel.js:napisat, 5-klass/iiib-08-ii-pomoshchniki/html-doska.js:knopka, 5-klass/iiib-08-ii-pomoshchniki/html-index.js:knopka, 5-klass/iiib-08-ii-pomoshchniki/html-index.js:knopkaDalshe, 5-klass/iiib-08-ii-pomoshchniki/html-index.js:sohranit, 5-klass/iiib-08-ii-pomoshchniki/shema.js:shag, 7-klass/inf-11-alfavity-i-yazyki/listy.js:kletka, 7-klass/inf-11-alfavity-i-yazyki/listy.js:sozdat, 7-klass/inf-11-alfavity-i-yazyki/slajdy.js:sozdat, 7-klass/inf-11-alfavity-i-yazyki/vrata.js:podklyuchitMenu, 7-klass/inf-11-alfavity-i-yazyki/vrata.js:sohranit, 7-klass/inf-11-alfavity-i-yazyki/vrata.js:sozdat, 7-klass/inf-11-alfavity-i-yazyki/vrata.js:tekushchijEkran, 7-klass/inf-11-alfavity-i-yazyki/vrata.js:zagruzit, 8-klass/iiib-09-restavraciya/html-index.js:narisovatSetku, 8-klass/iiib-09-restavraciya/html-index.js:sohranit, 8-klass/iiib-09-restavraciya/html-index.js:zakonchit, 8-klass/iiib-09-restavraciya/kartinka.js:krug, 8-klass/iiib-09-restavraciya/prilozhenie.js:knopka, 8-klass/iiib-09-restavraciya/prilozhenie.js:knopkaDalshe, 8-klass/iiib-09-restavraciya/prilozhenie.js:sohranit, instrumenty/python/python.js:el, instrumenty/shapka-uroka/shapka.js:kopiya, instrumenty/shapka-uroka/shapka.js:podklyuchitMenu, instrumenty/shapka-uroka/shapka.js:sozdat
