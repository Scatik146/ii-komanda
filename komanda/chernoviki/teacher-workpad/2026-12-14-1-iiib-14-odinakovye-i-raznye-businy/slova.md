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
| ? 9528 | `napisat` | lib/slova | верхний | 9162, 9169, 10161 | реплика в элемент по id — показать, сказать, встряхнуть (kak); голоса нет — текст на экран |
| 11617 | `busina` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | разобрать код бусины в {c, f, r} |
| 11618 | `priznakiPredmeta` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11617 | признаки предмета — у вещи только цвет |
| 11619 | `sovpadaet` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | все названные в условии признаки предмета совпадают |
| 11620 | `podhoditLyuboe` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11621 | предмет подходит хотя бы под одно условие списка |
| 11621 | `podhodit` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11618, 11619, 11620 | предмет подходит под условие (или под любое из ili) |
| 11622 | `skolko` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11621 | сколько предметов подходит под условие |
| 11623 | `zona` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11621 | место предмета в кругах по условиям левого и правого круга |
| 11624 | `zonyVerno` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11623 | верные зоны всех бусин слайда |
| 11625 | `obshchieRyada` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11626 | признаки, одинаковые у всех предметов ряда (вещи — только цвет) |
| 11626 | `odinakovyPriznak` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11618 | у всех предметов признак n есть и он один и тот же |
| 11627 | `odinakovyVMeshke` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11617 | у всех бусин мешочка признак k один и тот же — его значение, иначе null |
| 11628 | `priznakRazbivki` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | признак, одинаковый внутри каждого мешочка и разный у мешочков
// delitPoPriznaku: внутри мешочков признак k одинаковый, а у двух мешочков — разный
function delitPoPriznaku(nabor, k) {
  var a = odinakovyVMeshke(nabor[0], k);
  var b = odinakovyVMeshke(nabor[1], k);
  return a !== null && b !== null && a !== b;
}

// priznakRazbivki: признак, по которому разложены два мешочка (нет — null) |
| 11629 | `slovoScheta` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | один, пара или куча |
| 11630 | `slovoUsloviya` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | «красные», «круглые», «маленькие» — через запятую |
| 11631 | `imyaBusiny` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11617 | «красная круглая» — для ключей конспекта |
| 11632 | `chislaKrugov` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11622, 11624 | в левом всего, в правом всего, в обоих, всего бусин — по слайду с кругами |
| 11633 | `chislaSlajda` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11632 | числа для формул — из кругов или из задачи |
| 11634 | `summa` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11622 | «Всего: 3 + 3 + 3 = 9» |
| 11635 | `raznost` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11622 | «Синих, но не квадратных: 5 − 3 = 2» |
| 11636 | `obedinenie` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11633 | «В объединении: 4 + 4 − 2 = 6» |
| 11637 | `ni` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11633 | «Ни в одном: 7 − 6 = 1» — по кругам, мешочкам таблицы или задаче |
| 11638 | `zadacha` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | «12 − (5 + 6 − 2) = 3» |
| 11639 | `slajdDlyaNi` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | для таблицы мешочков «ни в один» считается как в кругах |
| 11640 | `otvetStroki` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11622, 11629, 11639, 11647 | текст и число строки-счёта; простая строка — сам текст, число null |
| 11641 | `imenaPriznakov` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | «цвет, форма»; все три — «одинаковые (=)» |
| 11642 | `poNomeram` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | «1 — …; 2 — …» по списку и слову-ответу |
| 11643 | `imyaRazbivki` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11628 | признак, по которому разложен набор |
| 11644 | `zonyNomerami` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11624, 11639, 11645 | «в пересечении: № 1, 5; в левом круге: № 3» — по верным зонам; imena — как назвать зоны |
| 11645 | `dobavitZonu` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | номера предметов зоны imya одной частью ответа (зона пустая — ничего) |
| 11646 | `tekstOshibok` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11631, 11648 | «синяя квадратная — её место в левом круге» |
| 11647 | `otvetOsobyj` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11644, 11646 | текст особой строки (значки, ряды, пары, наборы, таблица, зоны); не особая — null |
| 11648 | `oshibkiKrugov` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11624, 11649 | бусины, которые стоят не на своём месте, — номера и верные зоны |
| 11649 | `dobavitOshibku` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | зона z не совпала с верной — записать номер и верную зону |
| 11650 | `svg` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | новый элемент SVG с атрибутами |
| 11651 | `figura` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11650 | форма бусины в квадрате −50…50; m — масштаб размера |
| 11652 | `risunokBusiny` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11617, 11631, 11650, 11651 | SVG бусины — фигура цвета и дырочка для нитки |
| 11653 | `risunokVeshchi` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | вещь — эмодзи |
| 11654 | `risunokPredmeta` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11652, 11653 | бусина или вещь в обёртке-кнопке для щелчка |
| 11655 | `znachok` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11650 | значок признака — цвет (четыре точки), форма (три фигуры), размер (большой и маленький круг) |
| 11656 | `podpisMnozhestva` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11630 | подпись мешочка или круга — слово множества |
| 11657 | `ruka` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11650, 11658 | ладонь — четыре пальца по три фаланги с номерами 1–12 и большой палец |
| 11658 | `palecRuki` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11650 | палец номер 0 (мизинец) … 3 (указательный) — три фаланги снизу вверх |
| 11659 | `mestoVKrugah` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | координаты (в процентах) j-го предмета зоны z |
| 11660 | `fonKrugov` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11650 | SVG двух кругов; obedinenie — круги закрашены |
| 11661 | `podpisKruga` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11655, 11656, 11696 | над кругом — слово множества или три значка признаков, если подписи спрятаны |
| 11662 | `krugi` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11660, 11661, 11663 | круги с подписями и бусинами по зонам; gde — зоны предметов; pri — что делать при щелчке |
| 11663 | `predmetVKrugah` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11654, 11659 | предмет на своём месте в зоне; щелчок — pri(i) |
| 11664 | `zadaniyaLista` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | слайды-задания листа по порядку; номер на листе — место в списке + 1 |
| 11665 | `nomerNaListe` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11664 | номер задания на листе (не задание листа — 0) |
| 11666 | `urokShaga` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | шаги 1–3 — урок 1 и лист 1, шаги 4–6 — урок 2 и лист 2 |
| 11667 | `polozhit` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | новый элемент с классом и текстом внутрь родителя |
| 11668 | `otvetyZadaniya` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11669 | все ответы задания — строки-счёт и особые строки слайда (окна листа они покрывают) |
| 11669 | `dobavitOtvet` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11640 | ответ строки-счёта или особой строки, если его ещё нет в списке; простой текст не берём |
| 11670 | `chtoDelaem` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11665 | кто работает; у задания листа — номер на листе |
| 11671 | `strokaHoda` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11667, 11668, 11670 | строка таблицы — слайд, кто, задание, ответ |
| 11672 | `shagKonspekta` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11667, 11671 | понятие, что говорю, таблица слайдов шага |
| 11673 | `metkaUroka` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11667 | после шага 3 — примерно здесь конец урока 1 |
| 11674 | `otvetyZvezd` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11667, 11675 | «Для быстрых» — что на обороте и ответ, где он есть |
| 11675 | `tekstZvezdy` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11637 | лист, задание и ответ, если он есть |
| 11676 | `postroitKonspekt` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11672, 11673, 11674 | шаги с меткой конца урока 1, звёздочки, печать |
| 11677 | `polozhit` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | новый элемент с классом и текстом внутрь родителя |
| 11678 | `kletka` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11667 | пустая клетка под число |
| 11679 | `formaKletok` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11667, 11678 | «□ + □ − □ = □» по образцу, где «□» — клетка |
| 11680 | `ryadRisunkov` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11667, 11681 | предметы в ряд; nomera — подписать номера |
| 11681 | `predmetSNomerom` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11654, 11667 | рисунок предмета; nomera — с номером |
| 11682 | `znachkiPriznakov` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11655, 11667 | значки цвета, формы, размера; ravno — ещё «=» |
| 11683 | `okno` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11667, 11678, 11679 | подпись и клетки — счёт, формула или слово «один, пара, куча» |
| 11684 | `okna` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11667, 11683 | все окна задания в одну строку с переносом |
| 11685 | `otmetitList` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11680 | ряд предметов |
| 11686 | `vyborList` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11667, 11680, 11682 | ряды, у каждого — значки признаков |
| 11687 | `paryList` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11667, 11680, 11682 | пары, у каждой — «=» и значки |
| 11688 | `razlozhenoList` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11667, 11682, 11689 | наборы из двух мешочков и значки |
| 11689 | `meshokSBusinami` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11667, 11680 | мешочек без подписи |
| 11690 | `tablicaList` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11667, 11691 | две половины таблицы рядом — «бусина, мешочек 1, мешочек 2» |
| 11691 | `polovinaTablicy` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11630, 11667, 11692 | строки с s по s + n − 1 |
| 11692 | `strokaTablicy` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11667, 11681 | бусина с номером и две пустые клетки |
| 11693 | `krugiList` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11624, 11662, 11667, 11680 | круги с бусинами на месте; «соедини линией» — пустые круги и бусины с номерами внизу |
| 11694 | `zadachaList` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11662, 11667 | текст задачи и пустые круги «красные» и «круглые» — рисовать точками |
| 11695 | `zadanieNaListe` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11665, 11667, 11684 | номер в кружке, задание, рисунок, окна |
| 11696 | `storona` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11667 | новая страница листа; lico — с местом для имени и печати |
| 11697 | `zvezdy` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11667, 11698 | «Для быстрых» — задания со звёздочкой листа n |
| 11698 | `zvezda` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11667, 11679 | одно задание со звёздочкой и место для рисунка или ответа |
| 11699 | `list` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11664, 11666, 11695, 11696, 11697 | лицо и оборот листа n |
| 11700 | `postroitListy` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11699 | оба листа и кнопка печати |
| 11701 | `polozhit` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | новый элемент с классом и текстом внутрь родителя |
| 11702 | `zapolnit` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | список из n одинаковых значений z |
| 11703 | `obvesti` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | щелчок по предмету или значку — обвести или снять обводку |
| 11704 | `predmetDlyaShchelchka` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11654, 11667, 11703 | рисунок предмета, щелчок — обвести; nomer — подпись под ним |
| 11705 | `ryadPredmetov` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11667, 11704 | предметы в ряд; nomera — подписать номера |
| 11706 | `znachkiDlyaShchelchka` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11655, 11667, 11703 | значки признаков; щелчок — обвести; ravno — ещё и «=» |
| 11707 | `strokaSlajda` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11640, 11655, 11667 | одна скрытая строка; у строки «признаки» — ещё три значка |
| 11708 | `strokiSlajda` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11667, 11707 | все строки слайда — по щелчку «вперёд» |
| 11709 | `metka` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11665 | кто работает; у задания листа — номер на листе |
| 11710 | `otmetitSlajd` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11705 | предметы, которые можно обвести щелчком |
| 11711 | `vyborSlajd` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11667, 11705, 11706 | ряды предметов, у каждого — три значка признаков |
| 11712 | `paryJSlajd` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11667, 11705, 11706 | пары бусин, у каждой — «=» и три значка |
| 11713 | `rukaSlajd` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11657, 11667 | ладонь с номерами фаланг |
| 11714 | `gruppaPoPriznaku` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11617, 11667, 11715, 11716 | предметы, разложенные по признаку k, — мешочки с подписями |
| 11715 | `odnoUslovie` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | условие из одного признака |
| 11716 | `meshokSPredmetami` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11621, 11654, 11656, 11667 | мешочек с подписью и всеми предметами, которые подходят под условие |
| 11717 | `gruppySlajd` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11667, 11714 | одни и те же бусины, разложенные по двум признакам |
| 11718 | `razlozhenoSlajd` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11667, 11706, 11719 | готовые наборы из двух мешочков и значки, по какому признаку |
| 11719 | `meshokGotovyj` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11654, 11667 | мешочек без подписи с данными бусинами |
| 11720 | `tablicaSlajd` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11630, 11667, 11692 | таблица «бусина — мешочек 1 — мешочек 2»; щелчок по клетке ставит галочку |
| 11721 | `strokaTablicy` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11667, 11678, 11704 | бусина с номером и две клетки для галочки |
| 11722 | `zadachaSlajd` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11662, 11667 | текст задачи и пустые круги «красные» и «круглые» |
| 11723 | `sleduyushchijMeshok` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11724 | куча → мешочек 1 → … → куча |
| 11724 | `narisovatMeshochki` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11667, 11725, 11726, 11727 | куча и мешочки по GDE; щелчок по бусине — в следующий мешочек |
| 11725 | `mestoBusiny` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | мешочек номер g; −1 — куча (она последняя в списке мест) |
| 11726 | `meshokPustoj` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11656, 11667 | мешочек с подписью; бусины кладутся в его .vnutri |
| 11727 | `polozhitVMeshok` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11654, 11723 | бусина в кучу или мешочек; щелчок — дальше |
| 11728 | `meshochkiSlajd` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11667, 11702, 11724 | поле, все бусины в куче |
| 11729 | `sleduyushchayaZona` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11730 | вне → левый → правый → пересечение → вне |
| 11730 | `narisovatKrugi` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11662, 11703, 11729 | круги по GDE; щелчок — обвести (otmechat) или передвинуть; лист — без щелчков |
| 11731 | `nachaloKrugov` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11624, 11702 | где бусины в начале — все вне, все на месте или как разложил Говорун |
| 11732 | `krugiSlajd` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11667, 11705, 11730, 11731 | поле кругов; у листа «соедини линией» — бусины с номерами внизу |
| 11733 | `etapSlajda` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11666 | «Урок 1 · шаг 2 · задание 2.3» |
| 11734 | `perejti` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11667, 11708, 11709, 11733 | показать слайд n с начала |
| 11735 | `otkryt` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | показать следующую скрытую строку |
| 11736 | `vpered` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11734, 11735 | скрытая строка или следующий слайд |
| 11737 | `nazad` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11734 | предыдущий слайд |
| 11738 | `klavisha` | 1-klass/iiib-14-odinakovye-i-raznye-businy | средний | 11736, 11737 | стрелки, пробел, PageUp и PageDown листают колоду |
| 11739 | `vesEkran` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | слайды на всю доску; браузер не умеет или запретил — остаёмся как есть |
| 11740 | `nomerSlajda` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | номер открытого слайда для меню учителя |
| 11741 | `snyatFokus` | 1-klass/iiib-14-odinakovye-i-raznye-businy | нижний | — | кнопка не держит фокус — пробел листает слайды, а не нажимает её снова |
| 11742 | `nachat` | 1-klass/iiib-14-odinakovye-i-raznye-businy | верхний | 11734, 11736, 11737, 11738, 11739, 11740, 11741 | кнопки, клавиши, меню учителя, первый слайд |

Копии общих слов в уроках (атомов не дают): 0 — 
