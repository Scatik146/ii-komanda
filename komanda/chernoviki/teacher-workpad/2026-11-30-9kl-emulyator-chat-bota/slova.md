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
| = 9523 | `zanovo` | lib/slova | средний | 9171 | начать с начала — новое состояние записать в память и отдать уроку |
| = 9524 | `idEkranov` | lib/slova | нижний | — | id экранов из списка экранов урока [{id, nazvanie}] |
| = 9525 | `knopkaDalshe` | lib/slova | верхний | 9170, 9522 | блок div.dalshe с кнопкой «Дальше»; нельзя — кнопка выключена |
| = 9526 | `napravlenieKlavishi` | lib/slova | нижний | — | куда листать по нажатой клавише: 1 — вперёд, −1 — назад, 0 — не листать |
| = 9527 | `spisokSlajdov` | lib/slova | нижний | — | слайды [{zagolovok}] → пункты меню [{id: номер строкой, nazvanie: «N. заголовок»}] |
| ? 9158 | `golosRusskij` | lib/slova | нижний | — | русский голос браузера или null (список голосов браузер может отдать не сразу) |
| ? 9162 | `proiznesti` | lib/slova | средний | 9158 | сказать текст русским голосом; голоса нет — false, урок идёт дальше |
| = 10160 | `golosaZaranee` | lib/slova | нижний | — | попросить список голосов при загрузке — к первой реплике браузер его подготовит (Яндекс Браузер 29.11) |
| = 10161 | `vstryahnut` | lib/slova | нижний | — | коротко встряхнуть элемент; анимации в браузере нет — ничего |
| ≠ 9528 | `napisat` | lib/slova | верхний | 9162, 9169, 10161 | реплика в элемент по id — показать, сказать, встряхнуть (kak); голоса нет — текст на экран |
| 10290 | `slovaFrazy` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | слова фразы маленькими буквами, ё как е |
| 10291 | `najti` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | значение первого слова фразы, которое начинается с ключа словаря (нет — '') |
| 10292 | `est` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | есть ли во фразе слово, начинающееся с одного из начал |
| 10293 | `razobrat` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10290, 10291 | что во фразе — мастер, услуга, день, время |
| 10294 | `pravilo` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10292, 10352 | какое правило бота сработает (первое подходящее по ключевым словам) |
| 10295 | `podstavit` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | шаблон ответа с подстановкой {m} {u} {d} {t} {c}… |
| 10296 | `zanyat` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | занято ли у мастера это время |
| 10297 | `zapisat` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | поставить запись в расписание |
| 10298 | `snyat` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | снять одну запись мастера на день и время (если есть) |
| 10299 | `otvetZapis` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10295, 10296, 10297 | правило «записать» по варианту ветки |
| 10300 | `cenaPoVariantu` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | цена из прайса так, как написано в блоке ветки |
| 10301 | `otvetCena` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10295, 10300 | правило «сколько стоит» — с мастером одна цена, без мастера три |
| 10302 | `otvetOtmena` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10295, 10298 | правило «отменить» по варианту ветки ('' — бот молчит) |
| 10303 | `polnaya` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10352 | в фразе есть всё нужное правилу (иначе — образец) |
| 10304 | `otvetDrugoj` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10295, 10296, 10352 | правила вне схемы (★) и «не понимаю» |
| 10305 | `otvetit` | 9-klass/iiib-11-emulyator-chat-bota | верхний | 10293, 10294, 10299, 10301, 10302, 10303, 10304, 10352 | ответ бота на фразу; {pravilo, polnaya, otvet} ('' — бот промолчал) |
| 10306 | `shema` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | ДРАКОН-схема бота из выбранных вариантов веток (короткий формат DrakonShema) |
| 10307 | `novyjBot` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | бот, как он пришёл в ремонт |
| 10308 | `nabor` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | фразы дата-сета (5, со ★ — 10) |
| 10309 | `razmechennyj` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10308 | дата-сет с метками группы |
| 10310 | `soobshchit` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9169 | строка под экраном |
| 10311 | `tablica` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9170, 10312 | таблица из заголовков и строк ячеек [{t, k}] |
| 10312 | `stroka` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9170, 10340 | строка таблицы; ячейка — текст или узел |
| 10313 | `knopkiMetok` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9170, 9522, 10323 | выбор ярлыка для фразы i (порядок перемешан один раз) |
| 10314 | `shagSbor` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9522, 10308, 10311, 10323 | этап 1 — фразы клиентов |
| 10315 | `shagRazmetka` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9522, 10308, 10309, 10311, 10313, 10323 | этап 2 — ярлык на каждую фразу |
| 10316 | `shagObuchenie` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9522, 10311, 10323 | этап 3 — что бот запомнил (основы слов по ярлыкам) |
| 10317 | `strokaItoga` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | ячейки строки проверки — фраза, счёт, решение бота, верно ли |
| 10318 | `shagProverka` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9522, 10310, 10311, 10317, 10323 | этап 4 — угадывание на новых фразах, итог, ★ и переразметка |
| 10319 | `nazhatEtap` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10310, 10323 | карточка этапа — верная следующая встаёт в ряд |
| 10320 | `shagEtapy` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9170, 9522, 10319 | этап 8 урока — назвать 4 этапа машинного обучения по порядку |
| 10321 | `poyasnenie` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | текст над этапом |
| 10322 | `shkalaEtapov` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9169, 9170 | полоска из 4 этапов |
| 10323 | `pokazat` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9169, 9171, 10310, 10314, 10315, 10316, 10318, 10320, 10321, 10322 | нарисовать текущий этап экрана |
| 10324 | `novoe` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | часть состояния для экрана обучения |
| 10325 | `zapolnitVerno` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | для меню учителя — 5 фраз размечены верно, обучено, проверено, этапы названы |
| 10326 | `novoeSostoyanie` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | начало смены |
| 10327 | `shkala` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9169, 9170 | ход смены в шапке |
| 10328 | `roliSejchas` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10348 | строка ролей на эту минуту; смена через 3 минуты |
| 10329 | `tikRolej` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9169, 10328 | роли в шапке на эту секунду; сменились — мигнуть; отдаёт сдвиг ролей |
| 10330 | `chasyRolej` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10329 | каждую секунду — роли в шапке; смена — мигнуть |
| 10331 | `koncovka` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10352 | какая концовка по попаданиям и скрытому счётчику |
| 10332 | `pokazatFinal` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9169, 9170, 10331, 10352 | текст концовки и итог смены |
| 10333 | `pokazatEkran` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9171, 10327, 10332 | показать экран и заполнить его |
| 10334 | `vybratSostav` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9169, 9170, 9171 | пара или тройка — роли на заставке |
| 10335 | `postroitVse` | 9-klass/iiib-11-emulyator-chat-bota | верхний | 9169, 10334 | тексты заставки и выбор состава |
| 10336 | `privyazatKnopki` | 9-klass/iiib-11-emulyator-chat-bota | верхний | 9169, 9171, 9523, 10330, 10333 | начало смены, заново, переходы между экранами |
| 10337 | `gotovEkran` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | пройден ли экран (для меню учителя) |
| 10338 | `zapolnitMenu` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | данные по умолчанию для пропущенных экранов |
| 10339 | `menu` | 9-klass/iiib-11-emulyator-chat-bota | верхний | 9523, 10333, 10337, 10338 | скрытое меню учителя (Ctrl+Alt+M) с заполнением пропущенного |
| 10340 | `yachejki` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10341, 10348 | строка таблицы из текстов (pre — моноширинный блок) |
| 10341 | `yachejka` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | ячейка с текстом или моноширинным блоком |
| 10342 | `minuty` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10348 | «0–3», «3–9»… по длительностям этапов |
| 10343 | `tekstBloka` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | один блок строкой (▭ действие, ▷ вывод, ◇ вопрос) |
| 10344 | `tekstBlokov` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10343 | блоки варианта ветки строками |
| 10345 | `otvetBota` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | ответ бота на фразу при варианте ветки (молчание — «… молчит …») |
| 10346 | `strokaBaga` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10340, 10344, 10345 | ветка, блок с багом, фраза и ответ, верный блок и ответ |
| 10347 | `tekstV` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | текст в элемент по id |
| 10348 | `spisok` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | пункты списка в элемент |
| 10349 | `istochniki` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | ссылки на источники фактов |
| 10350 | `zapolnitKonspekt` | 9-klass/iiib-11-emulyator-chat-bota | верхний | 10340, 10342, 10346, 10347, 10348, 10349 | все таблицы и списки конспекта |
| 10351 | `peremeshat` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10348 | перемешанная копия списка (кандидат в lib — «Водопровод», «Почини робота», этот урок) |
| 10352 | `imya` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | имя ветки в кавычках для сообщений |
| 10353 | `soobshchit` | 9-klass/iiib-11-emulyator-chat-bota | верхний | 9169 | строка под починкой (kak — '', 'horosho', 'plokho') |
| 10354 | `vZhurnal` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9169, 9170 | строка в журнал гипотез и починок |
| 10355 | `narisovatShemu` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9169 | схема бота из выбранных вариантов |
| 10356 | `yachejkaPrajsa` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | цена мастера i за услугу j, ★ — лучшее качество |
| 10357 | `narisovatPrajs` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9169, 10356 | таблица мастер × услуга, ★ — лучшее качество |
| 10358 | `narisovatRaspisanie` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9169, 9170 | занятые слоты; двойная запись — красным, новая — зелёным |
| 10359 | `replika` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9169, 9170 | строка чата |
| 10360 | `otvetBezBaga` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | что ответил бы бот с прежним, сломанным блоком (для проверки починки) |
| 10361 | `zametitSkrytoe` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10294, 10374 | ★ найдено правило вне схемы |
| 10362 | `zaschitat` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10310, 10352, 10354 | баг ветки починен — в журнал и на экран |
| 10363 | `proveritPochinku` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10310, 10352, 10360, 10362 | верный блок стоит и фраза показала разницу со сломанным — баг починен |
| 10364 | `otpravit` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10292, 10359, 10361, 10363, 10377 | клиент пишет, бот отвечает, приложение смотрит, не починен ли баг |
| 10365 | `tekstShaga` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10312, 10366 | один блок строкой (вопрос — с ветками Да и Нет) |
| 10366 | `tekstShagov` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10365 | блоки варианта строками (▭ действие, ▷ вывод, ◇ вопрос) |
| 10367 | `postavitVariant` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10310, 10352, 10354, 10355, 10366, 10377 | блок встаёт в ветку схемы; неверный — минус очко скрытого счётчика |
| 10368 | `pokazatVarianty` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9169, 9522, 10351, 10352, 10366, 10367 | блоки для ветки (порядок перемешан один раз на ветку) |
| 10369 | `razobratGipotezu` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10310, 10352, 10368 | ветки без бага — минус; верная с первого раза — плюс и блоки на выбор |
| 10370 | `zapisatGipotezu` | 9-klass/iiib-11-emulyator-chat-bota | верхний | 9169, 10310, 10352, 10354, 10369, 10377 | гипотеза до проверки (П-8); верная с первого раза — плюс к скрытому счётчику |
| 10371 | `vybratVetku` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9169 | кнопка ветки в гипотезе |
| 10372 | `tekstPodskazki` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10352 | уровень 1 — чек-лист, 2 — ветка, 3 — фраза |
| 10373 | `podskazka` | 9-klass/iiib-11-emulyator-chat-bota | верхний | 9171, 10310, 10372 | лестница П-2 для первого непочиненного бага; уровни 2–3 — минус очко |
| 10374 | `narisovatZvezdu` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9169, 9170 | ★ правила вне схемы — найдено / ещё нет |
| 10375 | `lomayushchayaFraza` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9169, 9522, 10351, 10359, 10376, 10377 | клиентка пишет живую фразу — починенный бот её не понимает (этап 6) |
| 10376 | `otvetPochemu` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10310, 10377 | верный ответ открывает ELIZA и переход к обучению |
| 10377 | `obnovit` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9169, 9171, 10310, 10358, 10378 | что видно в мастерской по состоянию; сохранить |
| 10378 | `vidimost` | 9-klass/iiib-11-emulyator-chat-bota | средний | 9169 | какие блоки мастерской видны |
| 10379 | `postroit` | 9-klass/iiib-11-emulyator-chat-bota | верхний | 9169, 9522, 10351, 10352, 10357, 10364, 10371 | тексты, кнопки веток и фраз, чат из памяти |
| 10380 | `vosstanovit` | 9-klass/iiib-11-emulyator-chat-bota | верхний | 9169, 9170, 10355, 10359, 10368, 10374, 10375, 10377 | чат, журнал и схема из сохранённого состояния |
| 10381 | `novoe` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | часть состояния урока для мастерской |
| 10382 | `pochinitVse` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | для меню учителя — все баги починены верными блоками |
| 10383 | `dannoe` | 9-klass/iiib-11-emulyator-chat-bota | нижний | — | слово — имя, услуга или день (бот его не считает) |
| 10384 | `osnovy` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10383 | основы слов фразы (первые буквы), без коротких, служебных и слов-данных |
| 10385 | `dobavit` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10348, 10384 | основы фразы в список метки (без повторов) |
| 10386 | `obuchit` | 9-klass/iiib-11-emulyator-chat-bota | верхний | 10308, 10385 | модель — для каждой метки список основ её фраз (без повторов) |
| 10387 | `schet` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10384 | сколько разных основ фразы есть у каждой метки |
| 10388 | `ugadat` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10387 | метка с наибольшим счётом; ничья или ноль — '' (бот не уверен) |
| 10389 | `strokaProverki` | 9-klass/iiib-11-emulyator-chat-bota | средний | 10312, 10388 | одна проверочная фраза — что сказал бот и верно ли |
| 10390 | `proverit` | 9-klass/iiib-11-emulyator-chat-bota | верхний | 10389 | угадывание на проверочных фразах; {popadanij, vsego, stroki} |

Копии общих слов в уроках (атомов не дают): 4 — 9-klass/iiib-11-emulyator-chat-bota/ekran-uchenie.js:podklyuchit, 9-klass/iiib-11-emulyator-chat-bota/igra.js:sohranit, 9-klass/iiib-11-emulyator-chat-bota/igra.js:zanovo, 9-klass/iiib-11-emulyator-chat-bota/remont.js:podklyuchit
