Принято, Марьям. Поехали по второй части — здесь много фактов, поэтому начну с большой порции поисков, потом открою ключевые страницы.
Первая половина хорошо ищется. Теперь第二批 — троичные схемы, патент Huawei и прочее.
Теперь открою ключевые страницы напрямую и уточню оставшееся — в первую очередь вашу ссылку на Фаулера, патент Huawei и русское написание фамилий.
Готово, Марьям. Сразу важная оговорка про «как смотрела»: в этом заходе поисковик отдавал мне фрагменты самих страниц (не просто заголовки), но полноценно открыть удалось только одну — mortati.com. Всё остальное — «видела в выдаче, с фрагментом текста самой страницы». Там, где я этого не видела даже фрагментом, пишу честно.

## История

**1. Фаулер, 1840**
1. Итог: подтверждено, все три факта есть, с нюансом про «неудобство».
2. Ссылки: https://mortati.com/glusker/fowler/ (ваш источник), https://thomasfowler.org.uk/, https://www.red-gate.com/simple-talk/opinion/opinion-pieces/power-three-wooden-computer/
3. Цитаты: «A large, wooden calculating machine was built in 1840 by Thomas Fowler… Fowler chose balanced ternary to represent the numbers in his machine»; из письма Эйри: «It is about 6 feet long, One foot deep and three feet wide»; «the wooden calculator required that the numbers were converted to and from ternary. It was a considerable culture-shock»; «The origin of the machine was to facilitate the guardians of a poor-law district in Devonshire» [```119```](https://mortati.com/glusker/fowler/)[```3```](https://thomasfowler.org.uk/)[```2```](https://www.red-gate.com/simple-talk/opinion/opinion-pieces/power-three-wooden-computer/)
4. Как смотрела: mortati — открыла страницу; thomasfowler.org.uk и red-gate — видела в выдаче, с фрагментом текста самих страниц.
5. Что поправить: ничего. «Неудобно для простого сложения» — это не лозунг из источника, а вывод: мешал перевод из/в десятичную, причём делалось это «по таблице или трудоёмким сложением/вычитанием» (red-gate). Машина была заточена под его собственные расчёты долей оброка (poor-law proportions) — это как раз подтверждено письмом Эйри.

**2. Колсон и Коши**
1. Итог: не так. «При двоичном основании» — неверно для обоих: оба — при десятичном.
2. Ссылки: https://archive.org/details/paper-doi-10_1098_rstl_1726_0032 (статья Колсона целиком); https://keldysh.ru/abrau/2020/theses/54.pdf; https://math.stackexchange.com/questions/2377358/was-there-a-symbol-for-negative-one
3. Цитаты: у Колсона: «it differs from the common Arithmetick chiefly in this, that it admits of Negative Figures promiscuously with the affirmative»; «no more than tens' complement encoding of numbers»; про Коши: «в системе счисления с основанием 10, но с расширенным набором из 11 цифр от −5 до 5» [```110```](https://www.researchgate.net/publication/373141921_Non-standard_binary_representations_and_the_Stern_sequence)[```113```](https://math.stackexchange.com/questions/2377358/was-there-a-symbol-for-negative-one)[```14```](https://keldysh.ru/abrau/2020/theses/54.pdf)
4. Как смотрела: все — видела в выдаче, с фрагментами текста страниц. Статью Колсона (Phil. Trans., 1726) не открывала полностью.
5. Что поправить: написать «при десятичном основании»: Колсон (1726) — «negativo-affirmative arithmetick», десятичные числа с отрицательными цифрами; Коши (1840) — десятичная запись с цифрами от −5 до +5. Мелочь: в разных каталогах страницы статьи Колсона расходятся (161–173 против 392–398) — сверьте, какой выпуск Phil. Trans. вы цитируете.

**3. Авиженис, 1961**
1. Итог: подтверждено почти всё; «за время двух цифр» — суть верна, но дословной формулы у автора я не видела.
2. Ссылки: https://www.semanticscholar.org/paper/5d46ca96851fd6fdbdb246868033d700776c4262 ; https://dblp.org/rec/journals/tc/Avizienis61.html ; https://dzen.ru/a/ZQDojVWviF9JIDZN
3. Цитаты: «Sign-digit representations limit carry-propagation to one position to the left during the operations of addition and subtraction»; «IRE Trans. Electron. Comput. 10(3): 389-400 (1961)»; по-русски: «В 1961 году Альгирдас Антанас Авиженис предложил метод, очень похожий на метод Коши» [```16```](https://www.semanticscholar.org/paper/Signed-Digit-Numbe-Representations-for-Fast-Avizienis/5d46ca96851fd6fdbdb246868033d700776c4262)[```19```](https://dblp.org/rec/journals/tc/Avizienis61.html)[```101```](https://dzen.ru/a/ZQDojVWviF9JIDZN)
4. Как смотрела: все — видела в выдаче, с фрагментами страниц.
5. Что поправить: если в книге «сложение за время двух цифр» — лучше опираться на формулировку «перенос распространяется не далее соседнего разряда, поэтому время сложения не зависит от длины числа» — это дословный смысл статьи. Фамилия по-русски: Авиженис (не «Авизиенис») — так в русскоязычном тексте.

## Деление и Pentium

**4. SRT, 1958**
1. Итог: подтверждено: год верен, имена верны (Д. Суини — без публикации, Робертсон и Точер — обе статьи 1958 года). Pentium: radix-4, цифры частного от −2 до 2, выбор по таблице — подтверждено.
2. Ссылки: https://pages.hmc.edu/harris/research/SRT.pdf ; статья Эдельмана: https://math.mit.edu/~edelman/homepage/papers/pentiumbug.pdf ; https://www.tomshardware.com/pc-components/cpus/30-year-old-pentium-fdiv-bug-tracked-down-in-the-silicon-ken-shirriff-takes-the-microscope-to-intels-first-ever-recall
3. Цитаты: «SRT division, taking its name from the initials of Sweeney, Robertson [1] and Tocher [2], who developed the algorithm independently at approximately the same time»; у Эдельмана: «The Pentium uses a two-dimensional lookup table to obtain qk»; «a 2,048-cell table on the die, listing values -2, -1, 0, 1, and 2» [```23```](https://pages.hmc.edu/harris/research/SRT.pdf)[```27```](https://math.mit.edu/~edelman/homepage/papers/pentiumbug.pdf)[```46```](https://www.tomshardware.com/pc-components/cpus/30-year-old-pentium-fdiv-bug-tracked-down-in-the-silicon-ken-shirriff-takes-the-microscope-to-intels-first-ever-recall)
4. Как смотрела: все три — видела в выдаче, с фрагментами текста страниц.
5. Что поправить: ничего по сути. Уточнение: у Эдельмана пять «пустых» ячеек таблицы, а Ширрифф потом нашёл 16 недозаполненных записей (11 из них не давали ошибки) — если в книге цифра «5», допустима оговорка «не менее пяти».

**5. 475 млн долларов**
1. Итог: подтверждено; источник лучше Википедии есть, но первоисточник Intel я не открыла.
2. Ссылки: https://www.tomshardware.com/pc-components/cpus/30-year-old-pentium-fdiv-bug-tracked-down-in-the-silicon-ken-shirriff-takes-the-microscope-to-intels-first-ever-recall ; https://www.guru3d.com/story/analysis-of-the-30year-pentium-fdiv-bug-and-intels-million-recall/
3. Цитаты: «The FDIV bug…, leading to a \$475 million recall in 1994»; «resulting in a financial loss of approximately \$475 million USD» [```46```](https://www.tomshardware.com/pc-components/cpus/30-year-old-pentium-fdiv-bug-tracked-down-in-the-silicon-ken-shirriff-takes-the-microscope-to-intels-first-ever-recall)[```49```](https://www.guru3d.com/story/analysis-of-the-30year-pentium-fdiv-bug-and-intels-million-recall/)
4. Как смотрела: обе — видела в выдаче, с фрагментами страниц.
5. Что поправить: можно оставить \$475 млн, но лучше сослаться не на Википедию, а на собственную публикацию Intel от 20.12.1994 («Intel adopts upon-request replacement policy… will take Q4 charge against earnings») — она есть в архивах и цитируется во вторичных источниках; я до неё в этом заходе не добралась. Также уточните: это доналоговый (pretax) разовый списание за IV квартал 1994 года, не «сумма всех потерь».

## Умножители

**6. Такаги и др., 1985**
1. Итог: подтверждено.
2. Ссылка: https://www.semanticscholar.org/paper/High-Speed-VLSI-Multiplication-Algorithm-with-a-Takagi-Yasuura/f424d9add4c15b700108ebb3eb0f679c54c63d84 (оглавление выпуска: https://www.computer.org/csdl/journal/tc/1985/09)
3. Цитата: «n partial products are first generated and then added up pairwise by means of a binary tree of redundant binary adders… addition… can be performed in a constant time independent of n without carry propagation» [```31```](https://www.semanticscholar.org/paper/High-Speed-VLSI-Multiplication-Algorithm-with-a-Takagi-Yasuura/f424d9add4c15b700108ebb3eb0f679c54c63d84)
4. Как смотрела: обе — видела в выдаче, с фрагментами страниц.
5. Что поправить: ничего. Цифры у статьи: C-34(9), сентябрь 1985, с. 789–796 (в некоторых ссылках — 789–795).

**7. Макино и др., 1996**
1. Итог: подтверждено: 8,8 нс; 78 800 транзисторов; чип реально изготовлен (0,5 мкм КМОП).
2. Ссылка: https://waseda.elsevierpure.com/en/publications/an-88-ns-54-54-bit-multiplier-with-high-speed-redundant-binary-ar/
3. Цитаты: «It is fabricated by 0.5 μm CMOS with triple level metal technology… the number of transistors is 78,800… the chip achieves 8.8 ns multiplication time» [```36```](https://waseda.elsevierpure.com/en/publications/an-88-ns-54-54-bit-multiplier-with-high-speed-redundant-binary-ar/)
4. Как смотрела: видела в выдаче, с фрагментом страницы (это аннотация самой статьи на площадке Вадеды).
5. Что поправить: мелочь — страницы: у Вадеды 773–782, у Semantic Scholar и Google Scholar 773–783. Сверьте по IEEE, какое писать.

**8. Камэяма и др., 1988**
1. Итог: подтверждено (23 600 транзисторов; площадь ~46% от двоичного, «около половины»; скорость сравнима с лучшим двоичным). Нюанс: первый автор — Кавахито.
2. Ссылка: https://www.researchgate.net/publication/2975317_A_32_X_32-bit_Multiplier_Using_Multiple-valued_Mos_Current-Mode_Circuits
3. Цитаты: «has been fabricated in 2-μm CMOS technology… The chip contains about 23600 transistors… which is half that of the corresponding binary CMOS multiplier»; «The performance is considered comparable to that of the fastest binary multiplier reported» [```41```](https://www.researchgate.net/publication/2975317_A_32_X_32-bit_Multiplier_Using_Multiple-valued_Mos_Current-Mode_Circuits)
4. Как смотрела: видела в выдаче, с фрагментом страницы (там виден текст самой статьи IEEE).
5. Что поправить: в библиографии книги первым автором должен стоять Kawahito S., затем Kameyama M., Higuchi T., Yamada H. Умножение — 59 нс; сравнение по площади: «46-percent reduction of the effective area» — т.е. вдвое меньше с оговоркой.

**9. Русское написание фамилий**
1. Итог: не нашла (искала: «Камеяма» многозначная логика; «Ясуура», «Ядзима» троичный — в выдаче оказались только актёры и футболист; русскоязычных научных публикаций с этими фамилиями не увидела).
2. Ссылка: нет надёжной.
3. Цитата: нет.
4. Как смотрела: искала веб-поиском, результатов по теме нет.
5. Что поправить: ваши варианты соответствуют системе Поливанова (Камеяма/Камэяма, Такаги, Ясуура, Ядзима), но подтвердить источником я не смогла — оставлю без ссылки. Для Авижениса источник есть (см. п. 3).

## Троичные схемы сейчас

**10. Троичные сумматоры**
1. Итог: не так, а вот как: у Этьембла лучшие полные троичные сумматоры — 72 транзистора (два питания) и 78 (одно питание); другие конструкции — 106, 132, 142. Откуда «55» — в этих двух статьях не видно. Всё это моделирование (CNTFET, HSPICE).
2. Ссылки: https://arxiv.org/abs/2101.01516 ; https://arxiv.org/abs/2206.01424
3. Цитаты: у Этьембла: «TABLE VIII TRANSISTOR COUNT OF DIFFERENT TERNARY FAs… TC (2 power supplies) 106 132 72; TC (1 power supply) 142 78»; в обзоре: «Among 84 papers, 10 different TFAs (from 11 papers) are selected, simplified, and simulated in this paper» [```52```](https://arxiv.org/pdf/2101.01516)[```56```](https://arxiv.org/abs/2206.01424)
4. Как смотрела: обе страницы arXiv — видела в выдаче, с фрагментами текста (включая таблицы из PDF).
5. Что поправить: «от 55 до 78» замените на честный диапазон: лучшие конструкции — 72–78 транзисторов при двух/одном источнике питания, старые — до 142; в обзоре встречаются и большие (например, 1130). «Только моделирование» — да для сумматоров на CNTFET; но в кремнии есть прототипированные троичные вентили, энкодер и декодер (memristor-CMOS): «we prototyped a ternary decoder and encoder». Готового троичного полного сумматора в кремнии я не нашла. [```80```](https://www.researchgate.net/publication/342684187_High-Density_Memristor-CMOS_Ternary_Logic_Family)

**11. Двоичный сумматор, 28 транзисторов**
1. Итог: подтверждено, что это классическая («конвенциональная») схема; «лучший» — неверно: есть схемы и на 8, и на 10, и на 20 транзисторов.
2. Ссылки: https://www.aircconline.com/ijci/V5N4/5416ijci28.pdf ; https://aetic.theiaer.org/archive/v3/v3n3/p3.pdf ; https://airccse.com/ijme/papers/1115ijme05.pdf
3. Цитаты: «Starting with basic CMOS full adder circuit, it consists of 28 transistors»; «The 28-transistor full adder is the pioneer of the CMOS… traditional adder circuit»; у схемы на 8 транзисторов: «8T full adder cell… consist eight transistors» [```62```](https://www.aircconline.com/ijci/V5N4/5416ijci28.pdf)[```65```](https://aetic.theiaer.org/archive/v3/v3n3/p3.pdf)[```63```](https://airccse.com/ijme/papers/1115ijme05.pdf)
4. Как смотрела: все — видела в выдаче, с фрагментами страниц.
5. Что поправить: называть 28-транзисторную схему не «лучшей», а «стандартной/классической КМОП» — она надёжна и даёт полный размах сигнала, но по транзисторам проигрывает компактным схемам (8–20), которые берут это ценой помехоустойчивости и мощности.

**12. MJEE, «следующий/предыдущий»**
1. Итог: подтверждено.
2. Ссылка: https://mjee.isfahan.iau.ir/article_709739.html (так же на https://oiccpress.com/mjee/article/view/5061)
3. Цитаты: «Pendashteh, Y., & Hosseini, S. A. (2024). A Low Complexity Multi-Valued Logic Successor and Predecessor in Nanoelectronics. Majlesi Journal of Electrical Engineering, 18(1), 335-347»; «Extremely efficient successor and predecessor circuits are suggested in this article using 4 CNTFETs» [```67```](https://mjee.isfahan.iau.ir/article_709739.html)
4. Как смотрела: обе страницы журнала — видела в выдаче, с фрагментами текста.
5. Что поправить: только уточнение, что это CNTFET (углеродные нанотрубки) и моделирование в HSPICE, не кремний; страницы 335–347.

**13. «Почему 3 — не лучшее основание»**
1. Итог: подтверждено; оба текста одного автора — Даниэль Этьембль (Etiemble), 2019; вывод именно такой.
2. Ссылки: https://arxiv.org/abs/1908.06841 ; https://arxiv.org/abs/1908.07299
3. Цитаты: «A demonstration that e=2.718 rounded to 3 is the best radix for computation is disproved»; у второй: «the complexity of the ternary building blocks is too high and the ternary adders and multipliers cannot compete with the binary ones» [```76```](https://arxiv.org/abs/1908.06841)[```72```](https://arxiv.org/abs/1908.07299)
4. Как смотрела: обе страницы arXiv — видела в выдаче, с фрагментами текста (аннотации полные).
5. Что поправить: ничего; можно добавить точные названия: «Ternary circuits: why R=3 is not the Optimal Radix for Computation» и «Comparing ternary and binary adders and multipliers».

**14. Samsung и UNIST, 2019**
1. Итог: подтверждено, с уточнением: пластину — да, «встраивается в обычную микросхему» — нет, корректно «совместимо с обычной двоичной технологией производства».
2. Ссылки: https://k-erc.eu/2019/07/korea-rd-research-trends-and-results/3297/ (ваш источник) ; https://www.fiercesensors.com/electronics/researchers-show-ternary-replacement-for-binary-processor
3. Цитаты: «successfully implemented the world's first ternary semiconductor design on a large wafer» и «The professor's team used Samsung's foundry line»; «The study was published in Nature Electronics July 15… led by Prof. Kyung Rok Kim»; у Кима: «there is a possibility of commercializing ternary semiconductors on the current binary-method chipmaking process technologies» [```83```](https://k-erc.eu/2019/07/korea-rd-research-trends-and-results/3297/)[```81```](https://www.fiercesensors.com/electronics/researchers-show-ternary-replacement-for-binary-processor)
4. Как смотрела: обе — видела в выдаче, с фрагментами страниц; scholarworks.unist.ac.kr не открывала.
5. Что поправить: во-первых, система несбалансированная {0,1,2}, а не −1/0/1 — если книга про сбалансированную троичную систему, это стоит оговорить. Во-вторых, «встраивается» замените на «работает на стандартной двоичной технологической линии». Сама публикация: Nature Electronics, 2019 (том 2, с. 73–80 по данным журнала — страницы я не проверила).

**15. Патент Huawei CN119652311A**
1. Итог: частично. По заметкам патент существует и называется «Ternary Logic Gate Circuits, Computing Circuits, Chips and Electronic Devices» (подан 18.09.2023, опубликован 18.03.2025); суть — не «троичные вентили для чипов ИИ», а общий троичный вентиль/схема для вычислительных чипов. Подтверждения, что чип сделан, — нет.
2. Ссылки: https://inf.news/en/tech/84b354adc81271079aca4a14e7194e2a.html ; напрямую Google Patents: https://patents.google.com/patent/CN119652311A/en — не открыла, страница не загрузилась.
3. Цитаты: «Huawei Technologies Co., Ltd. announced a patent called "Ternary Logic Gate Circuits, Computing Circuits, Chips and Electronic Devices", with publication number CN 119652311 A and application date of September 18, 2023»; «provides a ternary logic gate circuit… that can add 1 or subtract 1 from the input logic value» [```88```](https://inf.news/en/tech/84b354adc81271079aca4a14e7194e2a.html)
4. Как смотрела: заметки — видела в выдаче, с фрагментами; Google Patents — попытка открыть не удалась, в базе патентов сам патент не проверила.
5. Что поправить: пока в книге не ссылайтесь на этот патент как факт о чипе — это только патентная заявка. Вокруг неё много рекламных текстов с непроверяемыми цифрами («минус 40% транзисторов», «1,8 TOPS/Вт») — это публицистика, не подтверждено. «Для чипов ИИ» — формулировка SCMP, в описании патента я такого не видела. Перед публикацией стоит открыть сам патент по номеру в официальной базе (Google Patents или CNIPA) — тогда могу процитировать реферат дословно.

**16. Что нас опровергнет**
1. Итог: не нашла (искала: «построена троичная ЭВМ быстрее двоичной измерение», «ternary computer prototype faster than binary measured», «built ternary machine faster than binary» — по-русски и по-английски). Ни одной построенной машины с измеренным преимуществом в скорости над двоичной не увидела.
2. Ссылки (что нашла по сути вопроса): https://cs.stackexchange.com/questions/46998/will-ternary-computers-be-faster-than-binary ; вывод Этьембля из п. 13
3. Цитаты: «Ternary circuits… For arithmetic circuits such as adders and multipliers, the ternary circuits are always outperformed by the binary ones using the same technology» [```76```](https://arxiv.org/abs/1908.06841)
4. Как смотрела: поисковая выдача с фрагментами страниц.
5. Что поправить: вашу формулировку можно оставить. Честные оговорки для книги: есть изготовленные троичные элементы (пластина UNIST/Samsung, вентили на мемристорах, патент Huawei — только заявка), есть программные и ПЛИС-эмуляции и проект «Тайфун» в разработке — но ни у кого нет измеренного превосходства целой машины над двоичной. Это ровно то, что вы и пишете.

## Где я не уверена

- Пункты 6, 7, 8 — библиография сверена по агрегаторам (Semantic Scholar, Google Scholar, страницы университетов); IEEE-страницы статей я не открывала напрямую. Расхождения по страницам: 789–795/789–796 (п. 6) и 773–782/773–783 (п. 7) — выберите после сверки с IEEE.
- Пункт 2 — я опиралась на косвенные источники и аннотацию статьи Колсона; сам оригинал 1726 года полностью не открывала.
- Пункт 3 — дословной фразы «за время двух цифр» у Авижениса я не видела; подтверждён только смысл «перенос не далее соседнего разряда».
- Пункт 10 — число «55» в изученных статьях не встретилось; если оно у вас из третьего источника, его нужно проверить отдельно.
- Пункт 15 — сам патент не открыт; перед публикацией откройте его в Google Patents или CNIPA.
- Пункт 9 — русские написания японских фамилий остались без источника.
- Пункт 5 — есть вторичные источники на \$475 млн, но первоисточник Intel (пресс-релиз 20.12.1994 или годовой отчёт) я не открыла.

Если хотите, в следующем заходе дожму самое важное: открою патент Huawei напрямую и первоисточник Intel о \$475 млн, а также проверю по оглавлению номера Phil. Trans. точные страницы статьи Колсона.

