import re, html, json
from zadachi import CODE,H,run
e=html.escape
def code(t): return '<pre class="code">'+e(t)+'</pre>'
def marks(p,s,g=0):
    o='';k=0
    ms=[m.span(g) for m in re.finditer(p,s) if m.end(g)>m.start(g)]
    pos=0
    for a,b in ms:
        o+=e(s[pos:a])+f'<mark class="m{k%2}">{e(s[a:b])}</mark>';pos=b;k+=1
    return o+e(s[pos:])
def ex(p,s,kind='',note='',mark=True,g=0):
    out=repr(re.findall(p,s))
    lab={'bad':'Не то','ok':'Верно','':'Пример'}[kind]
    return f'''<div class="ex {kind}"><b class="lab">{lab}</b><div><code class="pat">{e("re.findall(r'"+p+"', s)")}</code>
<div class="str">{marks(p,s,g) if mark else e(s)}</div><div class="out">{e(out)}</div>{f'<div class="note">{note}</div>' if note else ''}</div></div>'''
def st(x): return f'<div class="step">{x}</div>'
S=[]
def slide(t,*b,cls=''): S.append(f'<section class="slide {cls}"><h2>{t}</h2>{"".join(b)}</section>')
def rule(t): return f'<p class="rule">{t}</p>'
T={ # полный текст, коротко для слайда, пример, шаги, ловушка
1:("Текстовый файл содержит только заглавные буквы латинского алфавита (ABC…Z). Определите символ, который чаще всего встречается в файле сразу после буквы X. В ответе запишите сначала этот символ, а потом сразу (без разделителя) сколько раз он встретился после буквы X. Например, в тексте XBCXXBXDDD после буквы X два раза стоит B, по одному разу – X и D. Для этого текста ответом будет B2.",
 "Какой символ чаще всего стоит сразу после X? Ответ: символ и сколько раз.","XBCXXBXDDD",
 "Собираем все символы, перед которыми стоит X. Потом берём самый частый: <code>key=r.count</code> сравнивает буквы по числу появлений.","<code>X(.)</code> теряет пары в «XX»: второй X уже съеден. Нужно подглядывание назад."),
2:("В текстовом файле 24.txt находится цепочка из символов латинского алфавита A, B, C, D, E, F. Найдите длину самой длинной подцепочки, не содержащей символов C и F.",
 "Буквы A–F. Самая длинная цепочка без C и F.","ABCDDEFABEDAC","Без C и F остаются A, B, D, E. Их и пишем в набор.","<code>[^CF]+</code> тоже подойдёт, но захватит и перевод строки в конце файла: ответ может стать на 1 больше."),
3:("Текстовый файл состоит не более чем из 10⁶ символов - заглавных латинских букв и цифр. Определите минимальное нечётное число, записанное в этом файле. Под числом подразумевается последовательность цифр, ограниченная другими символами (не цифрами).",
 "Буквы и цифры. Самое маленькое нечётное число.","A12B37C15D9870","Нечётное число: любые цифры, последняя — нечётная, а дальше цифры нет.","Без <code>(?!\\d)</code> от числа 12 откусится «1», и ответ будет неверным. И обязательно <code>int</code>: строки сравниваются не как числа."),
4:("Текстовый файл состоит не более чем из 10^6 символов X, Y, Z. Определите максимальное количество идущих подряд символов, расположенных в алфавитном порядке (возможно с повторением символов).",
 "Буквы X, Y, Z. Самый длинный кусок в алфавитном порядке (повторы можно).","ZXXYZZYXZ","Сначала все X, потом все Y, потом все Z. Любой буквы может не быть, поэтому звёздочка.","С плюсами <code>X+Y+Z+</code> потеряются куски вроде XXZ или YYY."),
5:("Текстовый файл 24-1.txt состоит не более чем из 10^6 символов и содержит только заглавные буквы A, B, C. Определите самую длинную подпоследовательность, которая не содержит букв A. В ответе укажите её длину.",
 "Буквы A, B, C. Самый длинный кусок без буквы A.","ABCBACCA","Без A — значит только B и C, один или больше раз подряд.","Файл здесь называется 24-1.txt: имя в <code>open</code> надо поменять."),
6:("Текстовый файл состоит не более чем из 10^6 символов английского алфавита. Определите количество палиндромов (последовательностей, которые читаются в обе стороны одинаково) длиной 5 символов",
 "Сколько в файле палиндромов длиной 5?","ABCBABCC","Первый символ запомнили, второй запомнили, третий любой, потом второй и первый ещё раз.","Палиндромы перекрываются. Без <code>(?=…)</code> часть потеряется."),
7:("Текстовый файл состоит из символов A, B, C. Определите максимальную длину подпоследовательности подряд идущих символов, состоящую из троек вида согласная + согласная + гласная. Например, для строки ABBACCABC искомая последовательность - это BBACCA, и ответом является 6.",
 "Буквы A, B, C. Самая длинная цепочка из троек «согласная + согласная + гласная».","ABBACCABC","Согласные — B и C, гласная — A. Тройку берём в группу и повторяем.","Обычные скобки <code>( )</code> вернут только последнюю тройку. Нужны <code>(?: )</code>."),
8:("Текстовый файл содержит строку из заглавных латинских букв X, Y и Z, всего не более чем из 10^6 символов. Определите максимальное количество идущих подряд пар символов ZX или ZY.",
 "Буквы X, Y, Z. Сколько самое большее пар ZX или ZY идёт подряд?","XZXZYZZXY","Пара — это Z, а за ней X или Y. Пару в группу и повторить.","Спрашивают число пар, а не символов: длину делим на 2."),
9:("Текстовый файл содержит только заглавные буквы латинского алфавита (ABC…Z). Определите символ, который чаще всего встречается в файле сразу после буквы A. В ответе запишите сначала этот символ, а потом сразу (без разделителя) сколько раз он встретился после буквы А. Если таких символов несколько, нужно вывести тот, который стоит раньше в алфавите. Например, в тексте ABCAABADDD после буквы A два раза стоит B, по одному разу – A и D. Для этого текста ответом будет B2.",
 "То же, но после A. Если таких символов несколько — тот, что раньше в алфавите.","ABCAABADDD","Как задача 1. Буквы идут по алфавиту (<code>sorted</code>), а <code>max</code> при равенстве берёт первую.","Без <code>sorted</code> при равенстве может выйти любая из букв."),
10:("Текстовый файл состоит не более чем из 10^6 символов. Определите самое большое число, состоящее только из нечётных цифр. Под числом подразумевается последовательность цифр, ограниченная другими символами (не цифрами).",
 "Самое большое число, в котором все цифры нечётные.","A137B9952C79","Нечётные цифры подряд, а слева и справа цифры нет.","Без проверки краёв из 9952 вырежется 995, хотя само число не подходит."),
11:("Текстовый файл состоит не более чем из 10^6 символов. Определите максимальное количество идущих подряд символов, среди которых каждые два соседних различны.",
 "Самый длинный кусок, где соседние символы всегда разные.","ABBACDDA","Разрезаем между одинаковыми соседями. Внутри каждого куска все соседи разные.","Режем переводом строки, а не пробелом: в условии не сказано, что пробелов в файле нет."),
12:("Текстовый файл содержит строку из символов A, B, C, D, E, F. Найдите максимальную длину подстроки, которая состоит из подряд идущих троек одинаковых символов. Например, в строке BBCDDDEEEFGGGEEEDDDDK такая подстрока GGGEEEDDD. Следовательно, ответ будет 9.",
 "Самая длинная цепочка из троек одинаковых символов.","AAAABBB","Тройка: символ запомнили и повторили его ещё два раза. Ищем с каждого места строки.","Без <code>(?=…)</code> в AAAABBB найдётся AAA (3), а верный ответ — AAABBB (6)."),
13:("Текстовый файл содержит только буквы A, C, D, F, O. Определите длину самой длинной цепочки символов, которая начинается и заканчивается буквой D, а между двумя последовательными буквами D содержит не более двух букв O и произвольное количество других букв.",
 "Буквы A, C, D, F, O. Цепочка от D до D, между соседними D не больше двух O.","DAODOOODCD","Первая D. Дальше повторяем: другие буквы, до двух раз «O и другие буквы», снова D.","Считаем O между соседними D, а не во всей цепочке."),
14:("Текстовый файл состоит не более чем из 10^6 символов I, V и X. Определите максимальное количество идущих подряд символов в прилагаемом файле, среди которых нет последовательности цифр, формирующая римскую цифру девятнадцать (XIX)?",
 "Буквы I, V, X. Самый длинный кусок без XIX.","VXIXIXXV","В каждом XIX режем по букве I и оставляем её обеим частям: XI и IX.","Просто разрезать по XIX нельзя: потеряются крайние XI и IX.")}
NEED={5:'набор и повтор',2:'набор и повтор',4:'звёздочка',8:'группа',7:'группа',3:'край числа',10:'край числа',1:'подглядывание',9:'подглядывание',6:'память \\1',12:'память \\1',13:'группа и {0,2}',11:'разрезание',14:'разрезание'}
LATER={2,9,10,12,13}
def rlist(n,s):
    d={'open':None}
    exec('import re\n'+CODE[n].rsplit('\nprint',1)[0].split('\nc = ')[0],(d:={'s':s})); return repr(d['r'])
def demo(n,s): return f'<div class="demo"><span>s =</span><code>{e(s)}</code><span>r =</span><code>{e(rlist(n,s))}</code><span>ответ</span><code class="ans">{e(run(n,s))}</code></div>'
def task(n):
    f,sh,s,how,trap=T[n]
    slide(f'<small>Задача {n}{" · если успеем" if n in LATER else ""}</small>{sh}',f'<p class="ask">Проверьте себя на строке <code>{e(s)}</code></p>',st(code(CODE[n])),st(demo(n,s)),st(f'<p class="trap"><b>Ловушка.</b> {trap}</p>'),cls='task')
s0='ABCBACCA'
slide('Регулярные выражения в Python',rule('Опишем образец — Python сам найдёт в строке всё, что на него похоже.'),ex('B',s0),ex('CC',s0),cls='title')
slide('Почти любая задача — три строки',code(H+CODE[5]),st('<p class="rule">Меняются образец в кавычках и последняя строка. Главное — придумать образец.</p>'),st('<p class="note big">Буква <code>r</code> перед кавычками нужна, чтобы Python не трогал обратную косую черту.</p>'))
slide('Набор: один символ из списка',rule('<code>[BC]</code> — одна буква: B или C'),ex('[BC]',s0),st(ex('[^A]',s0,note='<code>[^A]</code> — любой символ, кроме A')),st('<p class="ask">Почему буквы вышли по одной, хотя стоят рядом?</p>'))
slide('Плюс: один или больше раз',rule('<code>[BC]+</code> — B и C подряд, сколько есть'),ex('[BC]',s0,'bad'),st(ex('[BC]+',s0,'ok')))
task(5);task(2)
slide('Звёздочка: ноль или больше раз',rule('<code>+</code> требует хотя бы один символ, <code>*</code> разрешает ни одного'),ex('X+Y+','XXYXZY','',),st(ex('X*Y+','XXYXZY','',note='Последняя Y нашлась без единого X')))
task(4)
slide('Группа: повторяем несколько символов вместе',rule('Плюс действует только на то, что стоит прямо перед ним'),ex('Z[XY]+','ZXZYYX','bad','повторяется только [XY]'),st(ex('(?:Z[XY])+','ZXZYYX','ok','повторяется вся пара')))
task(8)
slide('Почему (?: ), а не просто ( )',rule('<code>findall</code> с обычными скобками отдаёт только то, что в скобках'),ex('([BC][BC]A)+','ABBACCABC','bad','нашлось BBACCA, но вернулась последняя тройка'),st(ex('(?:[BC][BC]A)+','ABBACCABC','ok')))
task(7)
slide('Числа: где у числа край',rule('<code>\\d</code> — цифра; <code>(?!\\d)</code> — дальше нет цифры; <code>(?&lt;!\\d)</code> — перед этим нет цифры'),ex(r'\d*[13579]','A12B37','bad','от числа 12 откусили 1'),st(ex(r'\d*[13579](?!\d)','A12B37','ok')))
task(3);task(10)
slide('Подглядывание: посмотреть, но не съесть',rule('<code>(?&lt;=X).</code> — символ, перед которым стоит X'),ex('X(.)','XBCXXBXDDD','bad','пара XX съедена целиком, и B после второго X потеряна'),st(ex('(?<=X).','XBCXXBXDDD','ok')))
task(1);task(9)
slide('Память: такой же символ ещё раз',rule('<code>(.)</code> запомнить символ, <code>\\1</code> повторить его'),ex(r'(.)\1','ABBCDDA','',note='нашлись BB и DD, а вернулось то, что в скобках'),st(ex(r'(.)\1\1','ABBCDDDA','',note='трижды: символ и ещё два таких же')))
slide('Образцы перекрываются',rule('Образцы могут перекрываться? Берём всё в <code>(?=…)</code>: Python проверит каждое место строки.'),ex('ABA','ABABA','bad','вторая ABA начинается внутри первой'),st(ex('(?=(ABA))','ABABA','ok',mark=False)))
task(6);task(12);task(13)
def rs(p,q,s): return code(f"re.sub(r'{p}', '{q}', '{s}')")+f'<div class="out">{e(repr(re.sub(p,q,s)))}</div>'
slide('Разрезать, если искать неудобно',rule('Запрещено то, что стоит на стыке? Разрежем строку в этих местах и возьмём самый длинный кусок.'),rs('(?<=X)I(?=X)','I I','VXIXIXXV'),st('<p class="note big">Перед I стоит X и после I стоит X — значит, это середина XIX.</p>'))
task(14);task(11)
SH=[('[BC]','один символ: B или C'),('[^A]','один символ, кроме A'),('.','любой символ, кроме перевода строки'),(r'\d','цифра'),('+','один или больше раз'),('*','ноль или больше раз'),('{0,2}','от нуля до двух раз'),('(?:ZX)+','повторить ZX целиком'),('(.)','запомнить символ'),(r'\1','тот же символ ещё раз'),('(?=…)','дальше стоит …'),('(?!…)','дальше нет …'),('(?<=…)','перед этим стоит …'),('(?<!…)','перед этим нет …')]
def tab(r): return '<table>'+''.join(f'<tr><td><code>{e(a)}</code><td>{b}' for a,b in r)+'</table>'
slide('Как выбрать приём',tab([('[…]+','кусок только из разрешённых букв'),('(?:…)+','повторяются пары или тройки'),(r'(?!\d)','числа: проверить край'),('(?<=X).','что стоит после буквы'),(r'(.)\1','одинаковые символы'),('(?=(…))','образцы перекрываются'),('re.sub','проще разрезать, чем искать')]))
def full(n):
    f,sh,s,how,trap=T[n]
    c=(H+CODE[n]).replace("'24.txt'","'24-1.txt'") if n==5 else H+CODE[n]
    return f'<article><h3>Задача {n} <small>{e(NEED[n])}</small></h3><p>{f}</p>{code(c)}<p>{how}</p>{demo(n,s)}<p class="trap"><b>Ловушка.</b> {trap}</p></article>'
ORD=[5,2,4,8,7,3,10,1,9,6,12,13,14,11]
extra="ABBACCABC"
idx={i:x for i,x in enumerate(S,1)}
def num(t): return next(i for i,x in idx.items() if t in x)
teach=f'''<h2>Учителю: разобраться за один проход</h2>
<p>Регулярное выражение — образец. <code>re.findall(образец, s)</code> идёт по строке слева направо и собирает в список всё, что подошло. Дальше обычный Python: самая длинная строка, самое маленькое число, количество.</p>
<h3>Три вещи, на которых всё держится</h3><ol>
<li><b>Python жадный.</b> Плюс и звёздочка берут столько, сколько могут. Поэтому <code>[BC]+</code> сразу даёт самый длинный кусок, и перебирать начала не надо.</li>
<li><b>Найденное съедено.</b> Следующий поиск начинается после найденного куска. Если образцы могут перекрываться (задачи 1, 6, 9, 12), нужно подглядывание: оно смотрит, но не съедает.</li>
<li><b>Обычные скобки меняют ответ findall.</b> Есть <code>( )</code> — вернётся только содержимое скобок. Нужно просто сгруппировать — пишем <code>(?: )</code>.</li></ol>
<h3>Порядок урока</h3><p>На слайдах задачи идут по сложности: {", ".join(map(str,ORD))}. Номера ваши. Каждый приём показан на короткой строке, сразу за ним задача на него.</p>
<p><b>Если времени мало:</b> задачи 5, 4, 8, 7, 3, 1 — это все основные приёмы. Задачи 6, 14 и 11 — следующий слой. Задачи с пометкой «если успеем» (2, 9, 10, 12, 13) можно отдать на дом: приёмы для них уже показаны.</p>
<h3>Что могут спросить</h3>
<p><b>Зачем (?=…) в задаче 6, если и так находится?</b> Строка ABCBABCC: палиндромы ABCBA и CBABC перекрываются. С подглядыванием {len(re.findall(r'(?=(.)(.).\2\1)','ABCBABCC'))}, без него {len(re.findall(r'(.)(.).\2\1','ABCBABCC'))}.</p>
<p><b>Почему в задаче 12 <code>\\2</code>, а не <code>\\1</code>?</b> Скобки нумеруются по открывающей. Первая пара держит всю цепочку, вторая — символ тройки.</p>
<p><b>Почему в задаче 12 <code>x[0]</code>?</b> Когда запоминающих скобок две, findall отдаёт пары. Нулевой элемент — вся цепочка.</p>
<p><b>Можно ли без регулярок?</b> Да, циклом. Регулярка короче, но цикл надёжнее, если образец не придумывается.</p>
<h3>Перед уроком</h3><p>Программы читают файл <code>24.txt</code> из той же папки, где лежит программа. Если файл называется иначе, поменяйте имя в <code>open</code>. Если ничего не нашлось, <code>max</code> и <code>min</code> выдадут ошибку: проверьте образец и имя файла.</p>
<h3>Как проверено</h3><p>Каждое из 14 решений сверено с полным перебором на 4000 случайных коротких строк, все ответы совпали. На строке из миллиона случайных символов каждое работает меньше секунды. На настоящих файлах к задачам не проверялось: файлов не было.</p>'''
sh=f'''<h2>Шпаргалка: регулярные выражения</h2><div class="two">{tab(SH[:7])}{tab(SH[7:])}</div>
<h3>Скелет программы</h3>{code(H+CODE[5])}
<h3>Что сделать с найденным</h3>{tab([('max(len(x) for x in r)','длина самого длинного куска'),('len(r)','сколько нашлось'),('min(int(x) for x in r)','самое маленькое число'),('max(int(x) for x in r)','самое большое число')])}
<h3>Три ловушки</h3><ol><li>Повторяю группу — пишу <code>(?: )</code>, а не <code>( )</code>.</li><li>Ищу числа — проверяю край: <code>(?!\\d)</code>.</li><li>Образцы перекрываются — беру в <code>(?=(…))</code>.</li></ol>'''
css='''*{box-sizing:border-box}:root{--u:min(1vw,1.7vh);--ink:#17232e;--bg:#fbfcfd;--line:#c9d3db;--acc:#0b5cad;--m0:#ffd84d;--m1:#8fd8ff}
body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.5 "Segoe UI",Arial,sans-serif}code,pre,.str,.out{font-family:Consolas,"DejaVu Sans Mono",monospace}
nav{display:flex;gap:4px;padding:6px 12px;height:48px;border-bottom:1px solid var(--line);align-items:center;background:#fff}
button{font:inherit;font-size:16px;border:1px solid transparent;background:none;color:var(--ink);padding:4px 12px;border-radius:6px;cursor:pointer}button:hover{background:#e9f0f6}button[aria-selected=true]{background:var(--acc);color:#fff}button:focus-visible{outline:3px solid #f08a00}
#cnt{margin-left:auto}.view{display:none}.view.on{display:block}
.slide{display:none;height:calc(100vh - 48px);padding:calc(2*var(--u)) calc(5*var(--u));font-size:calc(2.35*var(--u));line-height:1.35;overflow:auto}.slide.on{display:block}
.slide h2{font-size:calc(3.7*var(--u));line-height:1.15;margin:0 0 calc(1.6*var(--u))}.slide.task h2{font-size:calc(3*var(--u))}.slide h2 small{display:block;font-size:calc(2.2*var(--u));color:var(--acc);margin-bottom:calc(.5*var(--u))}
.slide.task{padding-top:calc(1.4*var(--u))}.slide.task .code,.slide.task .demo{margin-bottom:calc(1.2*var(--u))}.slide p{margin:0 0 calc(1.3*var(--u))}.rule{font-size:1.1em}.step{visibility:hidden}.step.on{visibility:visible}
.ex{display:grid;grid-template-columns:calc(11*var(--u)) 1fr;margin:0 0 calc(1.4*var(--u));padding-top:calc(.9*var(--u));border-top:2px solid var(--line)}.lab{color:var(--acc)}.bad .lab{color:#b3261e}.ok .lab{color:#1b7337}
.pat{font-weight:700}.str{font-size:1.35em;letter-spacing:.08em}.out{color:#1b4f7d}.out:before{content:"→ "}mark{color:inherit;border-radius:3px}.m0{background:var(--m0)}.m1{background:var(--m1)}
.code{background:#17232e;color:#f2f6f9;padding:.7em 1em;border-radius:8px;margin:0 0 1em;white-space:pre-wrap;overflow-wrap:anywhere;font-size:.95em;line-height:1.45}
.demo{display:grid;grid-template-columns:auto 1fr;gap:.2em .8em;margin:0 0 1em}.demo code{overflow-wrap:anywhere}.ans{font-weight:700;color:#1b7337;font-size:1.2em}
.trap b{color:#b3261e}table{border-collapse:collapse;width:100%}td{padding:.28em .8em .28em 0;border-bottom:1px solid var(--line);vertical-align:top}td:first-child{white-space:nowrap;font-weight:700}
.doc{max-width:820px;margin:0 auto;padding:24px 20px 60px}.doc h2{font-size:30px;line-height:1.2}.doc h3{margin:28px 0 8px;font-size:21px}.doc h3 small{color:var(--acc);font-weight:400}.doc article{border-top:1px solid var(--line)}.two{display:grid;grid-template-columns:1fr 1fr;gap:24px}
@media(max-width:700px){.two{grid-template-columns:1fr}nav{overflow:auto}nav button{white-space:nowrap}}
@page{size:A4 portrait;margin:14mm}@media print{nav,#slides,.view{display:none!important}.view.on.doc{display:block!important;padding:0;max-width:none;font-size:11pt}.doc h2{font-size:18pt;margin:0 0 8pt}.doc h3{font-size:13pt;margin:12pt 0 4pt}.code{background:#fff;color:#000;border:1px solid #888}article{break-inside:avoid}}'''
js='''const V=[...document.querySelectorAll('.view')],B=[...document.querySelectorAll('nav [data-v]')],S=[...document.querySelectorAll('.slide')],C=document.getElementById('cnt');let i=0;
const on=()=>document.getElementById('slides').classList.contains('on');
function draw(){S.forEach((s,k)=>s.classList.toggle('on',k===i));C.textContent=(i+1)+' из '+S.length}
function view(v){V.forEach(x=>x.classList.toggle('on',x.id===v));B.forEach(b=>b.setAttribute('aria-selected',b.dataset.v===v));document.querySelectorAll('.sl').forEach(x=>x.hidden=v!=='slides');scrollTo(0,0)}
function next(){const h=S[i].querySelector('.step:not(.on)');if(h)h.classList.add('on');else if(i<S.length-1){i++;draw()}}
function prev(){const o=[...S[i].querySelectorAll('.step.on')];if(o.length)o.pop().classList.remove('on');else if(i>0){i--;draw()}}
B.forEach(b=>b.onclick=()=>{view(b.dataset.v);b.blur()});document.getElementById('n').onclick=e=>{next();e.target.blur()};document.getElementById('p').onclick=e=>{prev();e.target.blur()};
addEventListener('keydown',e=>{if(!on()||e.ctrlKey||e.altKey||e.metaKey)return;if(['ArrowRight','PageDown',' '].includes(e.key)){e.preventDefault();next()}else if(['ArrowLeft','PageUp'].includes(e.key)){e.preventDefault();prev()}});
draw();view('slides');'''
TOP='<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ZAGOLOVOK</title><style>'+css+'</style></head><body>'
import sys
out=sys.argv[1]
page=TOP.replace('ZAGOLOVOK','Регулярные выражения, 11 класс')+f'''
<nav><button data-v="slides">Слайды</button><button data-v="sh">Шпаргалка</button><button data-v="zad">Разбор задач</button><span id="cnt" class="sl"></span><button id="p" class="sl">Назад</button><button id="n" class="sl">Дальше</button></nav>
<main><div class="view" id="slides">{"".join(S)}</div><div class="view doc" id="sh">{sh}</div><div class="view doc" id="zad"><h2>Разбор задач</h2>{"".join(full(n) for n in sorted(CODE))}</div></main><script>{js}</script></body></html>'''
open(out+'/index.html','w').write(page)
open(out+'/list-uchitelya.html','w').write(TOP.replace('ZAGOLOVOK','Регулярные выражения, 11 класс: учителю')+f'<main class="view on doc">{teach}</main></body></html>')
print(len(S),len(page))
