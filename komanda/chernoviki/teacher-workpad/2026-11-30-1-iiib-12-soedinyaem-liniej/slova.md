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
| = 9522 | `knopka` | lib/slova | средний | 9170 | кнопка с надписью и классом; щелчок — действие |
| = 9523 | `zanovo` | lib/slova | верхний | 9171 | начать с начала — новое состояние записать в память и отдать уроку |
| = 9524 | `idEkranov` | lib/slova | нижний | — | id экранов из списка экранов урока [{id, nazvanie}] |
| = 9525 | `knopkaDalshe` | lib/slova | верхний | 9170, 9522 | блок div.dalshe с кнопкой «Дальше»; нельзя — кнопка выключена |
| = 9526 | `napravlenieKlavishi` | lib/slova | нижний | — | куда листать по нажатой клавише: 1 — вперёд, −1 — назад, 0 — не листать |
| = 9527 | `spisokSlajdov` | lib/slova | нижний | — | слайды [{zagolovok}] → пункты меню [{id: номер строкой, nazvanie: «N. заголовок»}] |
| ? 9158 | `golosRusskij` | lib/slova | нижний | — | русский голос браузера или null (список голосов браузер может отдать не сразу) |
| ? 9162 | `proiznesti` | lib/slova | средний | 9158 | сказать текст русским голосом; голоса нет — false, урок идёт дальше |
| 10160 | `golosaZaranee` | lib/slova | нижний | — | попросить список голосов при загрузке — к первой реплике браузер его подготовит (Яндекс Браузер 29.11) |
| 10161 | `vstryahnut` | lib/slova | нижний | — | коротко встряхнуть элемент; анимации в браузере нет — ничего |
| ≠ 9528 | `napisat` | lib/slova | верхний | 9162, 9169, 10161 | реплика в элемент по id — показать, сказать, встряхнуть (kak); голоса нет — текст на экран |
| 10162 | `tekushchaya` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | номер точки, от которой можно вести линию |
| 10163 | `sleduyushchaya` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | номер точки, к которой надо вести линию |
| 10164 | `otmetitTekushchuyu` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10162 | мигает точка, от которой ведём |
| 10165 | `narisovatTochki` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | точки рисунка с буквами |
| 10166 | `nachat` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10164, 10165 | построить рисунок nomer |
| 10167 | `nazhal` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10162 | начать линию от последней точки или продолжить уснувшую |
| 10168 | `vedet` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | линия тянется за мышью |
| 10169 | `otpustil` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10162, 10170 | отпустили — на нужную букву, на другую или в пустоту |
| 10170 | `postavit` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10163, 10164, 10171 | линия до точки kuda — верная (зелёная) или неверная (красная) |
| 10171 | `risunokGotov` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | рисунок замкнулся — заливка и имя рисунка |
| 10172 | `tychok` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | ткнули — линии нет |
| 10173 | `podskazka` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10163 | застрял — мигает следующая буква |
| 10174 | `novoeSostoyanie` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | состояние в начале урока |
| 10175 | `sohranit` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | записать состояние урока |
| 10176 | `chisloUrovnej` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | сколько уровней на экране (у мастера — без конца) |
| 10177 | `opisanieEkrana` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | строка экрана из TEKST.ekrany |
| 10178 | `igrovoj` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | идёт ли на экране игра на поле |
| 10179 | `sloi` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | слои поля — фон, линии, точки, верх |
| 10180 | `skazat` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | реплика Говоруна (текст и голос); posle — что сделать, когда договорит |
| 10181 | `postavitRobota` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10183 | перенести робота в блок id |
| 10182 | `zhiznChasti` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10176 | насколько ожила часть робота экрана (0…1) |
| 10183 | `obnovitRobota` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10182 | части робота светятся по пройденным уровням |
| 10184 | `narisovatShkalu` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10176 | точки уровней экрана в шапке (без счёта очков и сравнения с другими) |
| 10185 | `spryatatKnopki` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | убрать кнопки перехода |
| 10186 | `nachatUroven` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10176, 10179, 10184, 10187 | поле чистое — экран строит свой уровень |
| 10187 | `zapustitZastryal` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | через 90 с без успеха — подсказка экрана (П-3 «застрял?») |
| 10188 | `pohvala` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | случайная похвала Говоруна |
| 10189 | `urovenProjden` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10175, 10176, 10180, 10183, 10184, 10186, 10188, 10190 | уровень решён (fraza — своя похвала, false — молча) — похвала, робот ярче, дальше следующий уровень или конец экрана |
| 10190 | `ekranProjden` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10175, 10180, 10183 | экран пройден — часть робота ожила, кнопки перехода |
| 10191 | `pokazatMain` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | показать один блок main |
| 10192 | `pokazatEkran` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10175, 10177, 10178, 10181, 10185, 10186, 10191, 10193 | открыть экран урока id |
| 10193 | `otkrytOzhil` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10180, 10181, 10191 | основной проход пройден — робот ожил и танцует |
| 10194 | `pokazatPravilo` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10175 | правило урока — в шапке до конца урока |
| 10195 | `praviloOtkryto` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | открыли ли уже правило на этой смене |
| 10196 | `poehali` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10192 | с заставки — на первый экран или туда, где остановились |
| 10197 | `novayaSmena` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10174, 10192 | начать урок заново (следующая группа) |
| 10198 | `povtorCvetami` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10192 | экран 1 ещё раз — другими цветами (для тех, кому нужен повтор) |
| 10199 | `privyazatKnopki` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10192, 10196, 10197, 10198 | кнопки заставки, перехода и звёздочек |
| 10200 | `zapolnitEkran` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10176 | меню учителя перескочило экран — он считается пройденным |
| 10201 | `nastrojkiMenu` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10192, 10197, 10198, 10200 | меню Ctrl+Alt+M — экраны урока и «Новая смена» |
| 10202 | `postroit` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | состояние загружено — правило в шапке, если уже открыто |
| 10203 | `zapusk` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10174, 10192, 10199, 10201, 10202 | урок готов к работе — заставка (продолжить можно с того же места) |
| 10204 | `strokaEkrana` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | строка таблицы экранов |
| 10205 | `zapolnitKonspekt` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10204 | правило и таблица экранов из tekst.js |
| 10206 | `svg` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | новый элемент SVG с атрибутами, внутри roditel |
| 10207 | `rasstoyanie` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | расстояние между точками a и b |
| 10208 | `blizhajshaya` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10207 | номер ближайшей к t точки списка не дальше radius; нет такой — -1 |
| 10209 | `liniya` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10206, 10212 | отрезок a → b в слое; sostoyanie — vedu, verno, neverno, spit |
| 10210 | `dotyanut` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | конец линии — в точку b |
| 10211 | `konecLinii` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | точка конца линии |
| 10212 | `pokrasit` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10209 | состояние линии классом (vedu — жёлтая, verno — зелёная, neverno — красная, spit — тень) |
| 10213 | `kruzhok` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10206 | круг в точке t радиуса r с классом |
| 10214 | `podpis` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10206 | надпись в точке t с классом |
| 10215 | `ubrat` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | убрать элемент со страницы (нет элемента — ничего) |
| 10216 | `ochistit` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | убрать всё из слоя |
| 10217 | `peremeshat` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | новый список в случайном порядке |
| 10218 | `tochkaSobytiya` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | где мышь, в единицах поля |
| 10219 | `nazhatie` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10218 | кнопку нажали на поле — запомнить и сказать экрану |
| 10220 | `dvizhenie` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10207, 10218 | мышь движется с нажатой кнопкой — экран тянет линию |
| 10221 | `otpuskanie` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10218 | кнопку отпустили — линия, если вели; тычок, если не вели |
| 10222 | `podklyuchitMysh` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10219, 10220, 10221 | поле слушает мышь; kto() — экран, который сейчас играет |
| 10223 | `beregX` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | номер берега для точки x (сколько рек левее) |
| 10224 | `slomannyj` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | сломан ли столбик i |
| 10225 | `narisovatReki` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | земля и реки |
| 10226 | `narisovatStolby` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10224, 10227 | столбики; сломанные — с крестом |
| 10227 | `nizhe` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | точка на dy ниже (для надписей по центру точки) |
| 10228 | `narisovatDom` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | дом робота у финиша и робот на старте |
| 10229 | `nachat` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10223, 10225, 10226, 10228 | построить уровень мостов (экран mosty1 или mosty2) |
| 10230 | `stolbPod` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | номер столбика под t (radius — как далеко ловить); нет — -1 |
| 10231 | `konchikPod` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | номер столбика, от которого уснувший мост кончается под t; нет — -1 |
| 10232 | `nazhal` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10224, 10230, 10231 | начать мост от столбика или продолжить уснувший |
| 10233 | `magnit` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10230, 10235 | куда тянуть конец моста — к годному столбику рядом (экран 3) или прямо в мышь |
| 10234 | `vedet` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10233 | мост тянется за мышью (с магнитом — прилипает к столбику) |
| 10235 | `oshibkaMosta` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10224 | что не так с мостом i → j (пустая строка — всё так) |
| 10236 | `otpustil` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10170, 10230, 10238 | отпустили — на столбик (мост или ошибка) или в пустоту (мост уснул) |
| 10237 | `postavit` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10235, 10242 | мост до столбика kuda — встал (зелёный) или ошибка (красный, остаётся до следующей попытки) |
| 10238 | `usnut` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | мост отпустили над водой или землёй — уснул тенью |
| 10239 | `sosedi` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10224 | узлы, куда можно пройти из узла a (по земле своего берега и по мостам); узлы — номера столбиков, 's' и 'f' |
| 10240 | `najtiPut` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10239, 10241 | путь узлов от старта до дома (поиск в ширину); пути нет — null |
| 10241 | `sobratPut` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | точки пути от старта до дома по записям «откуда пришли» |
| 10242 | `proveritDorogu` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10240, 10243 | дорога до дома есть — робот едет |
| 10243 | `ehat` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | робот едет по пути от точки i; doshel — доля отрезка; приехал — уровень пройден |
| 10244 | `tychok` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | ткнули — моста нет |
| 10245 | `podskazka` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10224 | застрял — мигают столбики берега робота |
| 10246 | `ryadY` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | высота i-й клеммы из n по столбцу |
| 10247 | `poryadokPravyh` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | номера рядов правого столбца вперемешку (при n > 1 — не как слева) |
| 10248 | `sdelatKlemmy` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10246, 10247 | клеммы уровня — пара на каждый цвет |
| 10249 | `narisovatPanel` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | ночная панель робота — две колодки клемм |
| 10250 | `narisovatKlemmu` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | клемма своего цвета |
| 10251 | `nachat` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10248, 10249, 10250 | построить уровень nomer экрана 1 |
| 10252 | `klemmaPod` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | номер свободной клеммы под точкой t; нет — -1 |
| 10253 | `konchikPod` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | номер клеммы, чей уснувший провод кончается под t; нет — -1 |
| 10254 | `nazhal` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10231, 10252 | начать провод от клеммы или продолжить уснувший |
| 10255 | `vedet` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | провод тянется за мышью |
| 10256 | `usnut` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | провод отпустили в пустоте — уснул, тень осталась |
| 10257 | `podklyuchit` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10258, 10259 | провод встал на клемму kuda — свой цвет или чужой |
| 10258 | `provodVstal` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10260 | верный провод — клеммы связаны, провод своего цвета |
| 10259 | `provodChuzhoj` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | цвета разные — провод красный и остаётся, пока не поведут заново |
| 10260 | `otkrytPravilo` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10261 | первый провод — дети говорят, как сделали; Говорун подтверждает, правило в шапке; vse — уровень решён |
| 10261 | `praviloVsluh` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | Говорун говорит правило, оно встаёт в шапку; после — уровень пройден |
| 10262 | `otpustil` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10238, 10252, 10257 | отпустили — на клемму или в пустоту |
| 10263 | `tychok` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | ткнули без движения — провода нет, подсказка по лестнице |
| 10264 | `podskazka` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | застрял — мигают обе клеммы первой несвязанной пары |
| 10265 | `zadatPovtor` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | следующий проход экрана 1 — другими цветами (для тех, кому нужен повтор) |
| 10266 | `ryadY` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | высота i-го конца из n |
| 10267 | `sluchajno` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | случайное число от a до b |
| 10268 | `putPuchka` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | путь провода, стянутого в тугой пучок; svdig — место провода в пучке |
| 10269 | `putZaputannyj` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10267 | путь провода с изгибом; zaputat — насколько гнуть (0…1) |
| 10270 | `tochkiPuti` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | точки вдоль пути через SHAG единиц |
| 10271 | `sdelatProvod` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10246, 10268, 10269, 10270 | провод i из n — от левого конца к лампе pravyj |
| 10272 | `narisovatKoncy` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10246 | вилки слева и лампы справа; мигает лампа cel |
| 10273 | `vperemeshku` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | к какой лампе идёт каждый провод — не все прямо (при n > 1) |
| 10274 | `nachat` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10271, 10272, 10273, 10275 | построить уровень пучка (экран 2) или пучок мастера |
| 10275 | `frazaNachala` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | что сказать в начале уровня |
| 10276 | `konecPod` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | {provod, napr} — конец свободного провода под точкой t; нет — null |
| 10277 | `tochkaSleda` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | точка провода, до которой дошёл след (с учётом направления) |
| 10278 | `sonPod` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10277 | уснувший след, чей кончик под t; нет — null |
| 10279 | `nazhal` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10276, 10278, 10280, 10281 | продолжить уснувший след или начать новый с конца провода |
| 10280 | `ubratSon` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | стереть старый уснувший след провода |
| 10281 | `narisovatSled` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10277 | след от начала до места, куда дошли |
| 10282 | `blizhePoProvodu` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10277 | {nomer, d} — ближайшая к t точка провода чуть впереди следа |
| 10283 | `vedet` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10238, 10281, 10282, 10285 | след идёт за мышью, пока мышь у провода; отошёл далеко — сорвался |
| 10284 | `usnut` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10277 | след уснул — остаётся тенью, на кончике светящаяся точка |
| 10285 | `doveli` | 1-klass/iiib-12-soedinyaem-liniej | средний | 10286 | провод пройден до конца — та ли лампа |
| 10286 | `lampaZagorelas` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | нашли провод мигающей лампы — след зелёный, лампа горит |
| 10287 | `otpustil` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10238 | отпустили до конца провода — след уснул |
| 10288 | `tychok` | 1-klass/iiib-12-soedinyaem-liniej | верхний | 10238 | ткнули — следа нет; пустой след убрать |
| 10289 | `podskazka` | 1-klass/iiib-12-soedinyaem-liniej | нижний | — | застрял — мигает и вилка нужного провода |

Копии общих слов в уроках (атомов не дают): 0 — 
