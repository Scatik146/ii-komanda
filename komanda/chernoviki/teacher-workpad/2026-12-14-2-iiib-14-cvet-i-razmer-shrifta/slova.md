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
| 11743 | `novoeSostoyanie` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | ёлка вся во льду, снежинок нет |
| 11744 | `svg` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | новый элемент SVG с атрибутами |
| 11745 | `formaShara` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11744 | шарик с бликом |
| 11746 | `formaOgonka` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11744 | лампочка гирлянды |
| 11747 | `formaPodarka` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11744 | коробка с лентой |
| 11748 | `element` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11744, 11745, 11746, 11747, 11752 | элемент ёлки i с зоной нажатия больше самого элемента |
| 11749 | `teplyj` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | элемент i уже разморожен |
| 11750 | `pokrasit` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11749 | тёплый элемент — своим цветом, ледяной — льдом |
| 11751 | `zvon` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | короткий звон (до 0,6 с); звука нет — тихо |
| 11752 | `razmorozit` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11749, 11750, 11751, 11753 | нажатие — ледяной элемент оттаивает; тёплый — ничего |
| 11753 | `pokazatSchet` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | счёт и ожившая ёлка |
| 11754 | `snezhinka` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11755 | кнопка рефлексии; нажатие — счёт +1 |
| 11755 | `schetSnezhinki` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | число на кнопке снежинки |
| 11756 | `postroit` | 2-klass/iiib-14-cvet-i-razmer-shrifta | верхний | 11748, 11754 | ёлка, надписи, снежинки |
| 11757 | `pokazat` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11750, 11753, 11755 | всё по состоянию |
| 11758 | `zamorozit` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11743, 11757 | ёлка снова во льду — для следующего урока |
| 11759 | `tekushchij` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | на доске один экран |
| 11760 | `menu` | 2-klass/iiib-14-cvet-i-razmer-shrifta | верхний | 11757, 11758, 11759 | меню Ctrl+Alt+M — один экран и служебное «заморозить заново» |
| 11761 | `novoeSostoyanie` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | урок с самого начала |
| 11762 | `norm` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | строка для сравнения — маленькие буквы, ё как е, без лишних пробелов и точки в конце |
| 11763 | `neProbel` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | знак виден — не пробел |
| 11764 | `vidimye` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11763 | знаки строки n без пробелов |
| 11765 | `vseVidimye` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11764, 11896 | видимые знаки всех строк письма |
| 11766 | `skolko` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11765 | сколько видимых знаков письма подходит под uslovie(d) |
| 11767 | `vSugrobe` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | знак в сугробе — мельче обычного |
| 11768 | `voLdu` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | знак ледяной или белый — не виден, не оттаял |
| 11769 | `vseZnaki` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11764 | все видимые знаки строки n подходят под uslovie(d) (пустая строка — нет) |
| 11770 | `krupnyj` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | знак не мельче размера обращения |
| 11771 | `cvetnoj` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11768 | знак цветной — не лёд, не белый, не чёрный |
| 11772 | `belyj` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | знак белый |
| 11773 | `zhirnyj` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | знак полужирный |
| 11774 | `teplyj` | 2-klass/iiib-14-cvet-i-razmer-shrifta | верхний | 11767, 11768 | знак не в сугробе и не во льду |
| 11775 | `strokaVerna` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11762 | текст строки n совпадает с верным (подпись — проверяется отдельно) |
| 11776 | `slovPoMestu` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11762 | сколько слов строки n совпадает с верными по порядку |
| 11777 | `nedopechatana` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11762, 11776 | в строке n не хватает слов — набрано верно, но меньше нужного |
| 11778 | `zamechanieTeksta` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11775, 11779 | первая строка с ошибкой → {klyuch, n} или null |
| 11779 | `zamechanie` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11777 | что не так в строке n — не допечатана или ошибка |
| 11780 | `imyaVPodpisi` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11762, 11781 | после «Твой друг» дописано имя (не меньше 2 букв) |
| 11781 | `podpisN` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | номер строки подписи |
| 11782 | `podarokPodcherknut` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11762, 11783 | все буквы подарка «санки» подчёркнуты |
| 11783 | `podcherknuto` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | все знаки подчёркнуты |
| 11784 | `proverkiE1` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11766, 11767, 11769, 11770, 11896 | экран 1 — сугробов нет, обращение крупное |
| 11785 | `proverkiE2` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11766, 11768, 11769, 11771, 11772, 11778, 11896 | экран 2 — льда нет, обращение цветное, текст без ошибок |
| 11786 | `proverkiE3` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11769, 11773, 11780, 11781, 11782, 11896 | экран 3 — имя, подпись полужирная, подарок подчёркнут, рамка, сохранено |
| 11787 | `proverkiEkrana` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11784, 11785, 11786, 11896 | проверки экрана вместе с проверками прошлых экранов (письмо не должно испортиться) |
| 11788 | `pervoeNevypolnennoe` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11787 | первая невыполненная проверка экрана или null |
| 11789 | `rech` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11790 | что сказать по невыполненной проверке (подсказка зависит от выделения) |
| 11790 | `podstavit` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | значения в шаблон реплики: {n} → 3 |
| 11791 | `skazatOdin` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | сказать реплику, если она новая (не повторять одно и то же на каждую букву) |
| 11792 | `strokaGotova` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11749, 11769, 11770, 11771, 11773, 11775, 11780 | строка n в порядке — текст верный, без сугроба и льда (обращение — крупное и цветное) |
| 11793 | `zvon` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | короткий звон (не дольше 0,4 с); звука нет — тихо |
| 11794 | `zazhechOgni` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11751, 11792 | огонёк у готовых строк; новый огонёк — звон |
| 11795 | `otmetitSpany` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11768 | сугроб и лёд — классами на span (вид из CSS) |
| 11796 | `ozhivit` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11766, 11767, 11768, 11797 | после правки вида — выделенные буквы «выросли» или «оттаяли» (вспышка до 1 с) |
| 11797 | `vspyshka` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | выделенный span вспыхивает классом klass |
| 11798 | `dalshe` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11831 | кнопка «Дальше» под письмом, когда экран сделан |
| 11799 | `pokazatMesto` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | строка, о которой говорит Говорун, мигает рамкой в самом письме (читать и править — в одном месте) |
| 11800 | `ekranSdelan` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11751, 11791 | экран сделан впервые — радость и к доске |
| 11801 | `proverit` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 9171, 11788, 11789, 11791, 11794, 11795, 11798, 11799, 11800, 11802 | письмо поменялось — огни, Говорун, «Дальше», память |
| 11802 | `razmerVPole` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | поле размера показывает размер выделенного |
| 11803 | `postavitRazmer` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11804 | число из поля — выделенным буквам |
| 11804 | `izmenitVidSEffektom` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11766, 11767, 11768, 11796 | поменять вид выделенного и показать, что ожило |
| 11805 | `postavitCvet` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11804 | цвет выделенным буквам; белый — Говорун предупредит |
| 11806 | `narisovatPalitru` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11805 | клетки цветов; щелчок — цвет и палитра закрывается |
| 11807 | `neTerjatVydelenie` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | щелчок по кнопке панели не снимает выделение в письме |
| 11808 | `knopkaFormata` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11807 | кнопка Ж, К или Ч — как Ctrl + B, I, U |
| 11809 | `poleRazmera` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11803, 11896 | размер — Enter, выбор из списка или уход из поля |
| 11810 | `panel` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11805, 11806, 11807, 11808, 11809 | вся панель форматирования |
| 11811 | `vybratRamku` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11801 | рамка письма |
| 11812 | `knopkiRamok` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11811 | кнопка на каждую рамку |
| 11813 | `stranicaPisma` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | письмо в рамке — отдельная HTML-страница (стиль рамки — из moroz.css при скачивании не нужен) |
| 11814 | `skachatHtml` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11813, 11816 | скачать письмо в рамке файлом .html |
| 11815 | `pechatPdf` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11816 | окно печати — письмо в рамке на A4 (там же «Сохранить как PDF») |
| 11816 | `sohranenoPismo` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11801 | письмо сохранено (HTML или PDF) |
| 11817 | `dobavitVSlovo` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11763 | видимый знак — в последнее слово, пробел — начать новое слово |
| 11818 | `nePustoe` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | в слове есть знаки |
| 11819 | `slovaZnakov` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11817, 11818 | знаки строки → слова (списки знаков) |
| 11820 | `vseRazmera` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | все знаки слова — размера r |
| 11821 | `stupenkiGotovy` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11819, 11820 | четыре слова — размеры 14, 20, 28, 40 по порядку |
| 11822 | `bukva` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | знак — буква |
| 11823 | `imyaRaznocvetnoe` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11768, 11822 | в имени не меньше 2 букв и не меньше 3 цветов, без белого и льда |
| 11824 | `proveritZvezdy` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 9171, 11821, 11823 | ★ решены — звёзды горят |
| 11825 | `peredelatLiniyu` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | строка n — izmenit(d, i) меняет копию вида каждого знака |
| 11826 | `zapolnitE1` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11825 | сугробы — в обычный размер, обращение — 28 |
| 11827 | `vidStroki` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | вид исправленной строки n — обращение крупное красное, остальное обычное |
| 11828 | `znakiTeksta` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11896 | каждый знак текста — с видом d |
| 11829 | `zapolnitE2` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11827, 11828 | строки — верный текст, лёд — чёрный, обращение — красное |
| 11830 | `zapolnitE3` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11780, 11781, 11825 | имя, полужирная подпись, подчёркнутые «санки», рамка, сохранено |
| 11831 | `pokazatEkran` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11801, 11824, 11832, 11837 | заставка, рабочий экран (одно письмо на три экрана) или финал |
| 11832 | `vybratRamkuTiho` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | показать выбранную раньше рамку (без проверки) |
| 11833 | `netVstavki` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | вставка закрыта — Говорун говорит почему |
| 11834 | `otmenaSkazat` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | после Ctrl + Z — Говорун называет сочетание |
| 11835 | `dvizheniePisma` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11801, 11802 | выделение в письме сдвинулось — размер в поле и подсказка Говоруна |
| 11836 | `redaktor` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11802, 11833, 11834 | редактор на элементе id; izmenenie — после правки, dvizhenie — после сдвига выделения |
| 11837 | `panelNaEkran` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11810 | панель Writer — над письмом или над заданиями ★ на финале |
| 11838 | `postroitVse` | 2-klass/iiib-14-cvet-i-razmer-shrifta | верхний | 11801, 11810, 11812, 11824, 11835, 11836, 11839 | три редактора; письмо и ★ — из памяти или с начала |
| 11839 | `napolnit` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | письмо и ★ — из памяти или из данных урока |
| 11840 | `novayaSmena` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11743, 11831, 11839 | всё с начала для следующего ученика |
| 11841 | `teksty` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 9523 | надписи заставки, финала и ★ |
| 11842 | `privyazatKnopki` | 2-klass/iiib-14-cvet-i-razmer-shrifta | верхний | 9523, 11814, 11815, 11831, 11840, 11841 | кнопки заставки, рамки, сохранения, финала |
| 11843 | `tekushchij` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | открытый экран — для меню |
| 11844 | `gotov` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | экран пройден — для меню (заставку заполнять не нужно) |
| 11845 | `menu` | 2-klass/iiib-14-cvet-i-razmer-shrifta | верхний | 11759, 11826, 11829, 11830, 11831, 11840, 11844 | меню Ctrl+Alt+M — экраны и заполнение пропущенных |
| 11846 | `vidPoUmolchaniyu` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | вид обычного знака письма |
| 11847 | `vidKuska` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11846 | вид куска из данных письма {t, r, c} |
| 11848 | `vidSpana` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | вид из атрибутов span.z |
| 11849 | `odinVid` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | два вида одинаковы |
| 11850 | `span` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | span.z с текстом и видом d (атрибуты и стиль) |
| 11851 | `spanZnaka` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | ближайший span.z над текстовым узлом в строке (нет — null) |
| 11852 | `tekstovye` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 9169, 11896 | текстовые узлы внутри элемента по порядку |
| 11853 | `simvoly` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11828, 11846, 11848, 11851, 11852, 11896 | знаки строки с видом; узел без span.z берёт вид предыдущего знака |
| 11854 | `znakiTeksta` | 2-klass/iiib-14-cvet-i-razmer-shrifta | верхний | 11896 | каждый знак текста — с видом d |
| 11855 | `otrezki` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11856, 11896 | подряд идущие знаки одного вида — в отрезки {t, d} |
| 11856 | `dobavitVOtrezok` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11849, 11896 | знак того же вида — в последний отрезок, другого — новый отрезок |
| 11857 | `postroitLiniyu` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11850, 11855 | строка заново из знаков |
| 11858 | `chistaya` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | строка уже собрана как надо — только span.z с одним текстом |
| 11859 | `linii` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11896 | все строки редактора |
| 11860 | `tekstLinii` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11859 | текст строки n |
| 11861 | `znakiLinii` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11853, 11859 | знаки строки n |
| 11862 | `liniyaUzla` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | строка, в которой лежит узел (нет — null) |
| 11863 | `mestoTochki` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11859, 11862 | узел и смещение браузера → {l, n} |
| 11864 | `tochkaMesta` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11852, 11859, 11865 | {l, n} → узел и смещение браузера |
| 11865 | `tochka` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | узел и смещение |
| 11866 | `prochitatVydelenie` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11867 | выделение браузера внутри редактора → {a, b} или null |
| 11867 | `vydelenieDiapazona` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11863 | диапазон браузера → {a, b} или null |
| 11868 | `postavitVydelenie` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11864 | выделить {a, b} в браузере |
| 11869 | `pustoe` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | выделение пустое (просто курсор) |
| 11870 | `kuskiVydeleniya` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11860, 11871, 11896 | по строкам — какие знаки выделены: [{l, s, e}] |
| 11871 | `kusok` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | выделенные знаки строки l — с s до e |
| 11872 | `vydelennyeZnaki` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11861, 11870, 11896 | все выделенные знаки |
| 11873 | `novyjZnak` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | тот же знак с изменённой копией вида |
| 11874 | `izmenitKusok` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11857, 11859, 11861, 11873 | поменять вид знаков куска k и собрать его строку заново |
| 11875 | `izmenitVid` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11868, 11869, 11870, 11874, 11881 | каждому выделенному знаку — izmenit(d) меняет копию его вида; выделение остаётся |
| 11876 | `neProbel` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | знак виден — не пробел |
| 11877 | `vseS` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11763, 11872 | у всех выделенных видимых знаков признак priznak включён |
| 11878 | `pereklyuchit` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11875, 11877 | Ж, К, Ч — все уже с признаком → снять, иначе поставить (как в Writer) |
| 11879 | `shag` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11896 | следующий размер в списке поля (kuda 1 — больше, −1 — меньше); край списка — остаётся краем |
| 11880 | `razmerVydelennogo` | 2-klass/iiib-14-cvet-i-razmer-shrifta | верхний | 11861, 11869 | размер первого выделенного знака (курсор — знака перед ним) или '' |
| 11881 | `zapomnit` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | снимок письма перед правкой |
| 11882 | `izmenennayaLiniya` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11859 | первая строка, которая отличается от снимка (нет — 0) |
| 11883 | `otmenit` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11860, 11868, 11882 | вернуть последний снимок; курсор — в конец изменённой строки |
| 11884 | `naKraeLinii` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11860, 11866, 11869 | курсор в начале строки (kraj 'nachalo') или в конце ('konec') |
| 11885 | `cherezLinii` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11866 | выделение захватывает больше одной строки |
| 11886 | `komandaKlavishi` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | что делает сочетание с Ctrl (по физической клавише — работает и в русской раскладке) |
| 11887 | `vypolnit` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11866, 11875, 11878, 11879, 11883 | выполнить команду клавиши |
| 11888 | `zakrytaKlavisha` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11884 | Enter, Backspace в начале строки, Delete в конце — закрыты |
| 11889 | `naKlavishu` | 2-klass/iiib-14-cvet-i-razmer-shrifta | верхний | 11886, 11887, 11888 | нажата клавиша в редакторе |
| 11890 | `zakrytyjVvod` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11885 | ввод, который не пускаем (вставка, браузерное оформление и отмена, правка через строки) |
| 11891 | `pered` | 2-klass/iiib-14-cvet-i-razmer-shrifta | верхний | 11881, 11890 | перед вводом — закрыть запретное или снять снимок |
| 11892 | `posleVvoda` | 2-klass/iiib-14-cvet-i-razmer-shrifta | верхний | 11853, 11857, 11858, 11859, 11866, 11868 | после ввода — собрать строки заново (курсор на месте) и сообщить уроку |
| 11893 | `narisovat` | 2-klass/iiib-14-cvet-i-razmer-shrifta | верхний | 11847, 11850 | строки письма из данных [{kuski}] |
| 11894 | `zapomnitVydelenie` | 2-klass/iiib-14-cvet-i-razmer-shrifta | верхний | 11866 | при каждом движении выделения внутри редактора — запомнить его |
| 11895 | `vernutVydelenie` | 2-klass/iiib-14-cvet-i-razmer-shrifta | верхний | 11868 | вернуть запомненное выделение (после щелчка по полю размера или палитре) |
| 11896 | `spisok` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | пункты списка в элемент id |
| 11897 | `stroka` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | строка таблицы из ячеек |
| 11898 | `estKusok` | 2-klass/iiib-14-cvet-i-razmer-shrifta | нижний | — | в строке есть кусок в сугробе (priznak 'r') или во льду ('c') |
| 11899 | `chtoIsporcheno` | 2-klass/iiib-14-cvet-i-razmer-shrifta | средний | 11898 | что испорчено в строке письма — текст, сугроб, лёд |
| 11900 | `pokazatStranicu` | 2-klass/iiib-14-cvet-i-razmer-shrifta | верхний | 11896, 11897, 11899 | всё на страницу; итог минут — счётом |

Копии общих слов в уроках (атомов не дают): 2 — 2-klass/iiib-14-cvet-i-razmer-shrifta/moroz.js:sohranit, 2-klass/iiib-14-cvet-i-razmer-shrifta/redaktor.js:podklyuchit
