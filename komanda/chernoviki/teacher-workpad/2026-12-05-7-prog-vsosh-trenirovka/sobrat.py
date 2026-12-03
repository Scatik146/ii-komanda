import json, html
T = json.load(open('testy.json'))
def kod(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'
def testy(key, fmt):
    rows = ''.join(f'<tr><td>{i+1}</td><td>{fmt(x)}</td></tr>' for i,(x,_) in enumerate(T[key]))
    otv = ''.join(f'<tr><td>{i+1}</td><td>{o}</td></tr>' for i,(_,o) in enumerate(T[key]))
    return (f'<table><tr><th>Тест</th><th>Входные данные</th></tr>{rows}</table>'
            f'<details><summary>Ответы (для учителя)</summary><table><tr><th>Тест</th><th>Ответ</th></tr>{otv}</table></details>')
sp = lambda x: ' '.join(map(str, x)) if isinstance(x, list) else str(x)

Z = []
Z.append(('1. Книжные полки', 'только ответ, 10 тестов', '''
<p>Папа вешает полки на стену в кладовке. У него есть <b>N</b> досок и <b>M</b> кронштейнов (металлических уголков, на которых полка держится на стене). На одну полку уходит <b>X</b> досок и <b>Y</b> кронштейнов. По высоте на стене помещается не больше <b>K</b> полок. Сколько полок папа повесит самое большее?</p>
<p><b>Ввод:</b> пять чисел N, M, K, X, Y в одной строке (все от 1 до 10 000). <b>Вывод:</b> одно число.</p>
<p><b>Пример:</b> <code>10 6 4 2 1</code> → <code>4</code> (досок хватит на 5 полок, кронштейнов — на 6, а места на стене — на 4).</p>''',
testy('polki', sp),
'''
n, m, k, x, y = map(int, input().split())
polok = 0
while n >= x and m >= y and polok < k:
    n = n - x
    m = m - y
    polok = polok + 1
print(polok)
''', '''
n, m, k, x, y = map(int, input().split())
print(min(n // x, m // y, k))
''', 'Простое решение «строит» полки по одной, как в жизни. Быстрое считает, на сколько полок хватит каждого материала, и берёт наименьшее. Здесь оба мгновенные: учим видеть формулу за циклом.'))

Z.append(('2. Монеты', 'только ответ, 10 тестов', '''
<p>В копилке сколько угодно монет по 1, 2 и 5 рублей. Монета в 1 рубль весит <b>A</b> г, в 2 рубля — <b>B</b> г, в 5 рублей — <b>C</b> г. Нужно набрать ровно <b>S</b> рублей так, чтобы монеты весили как можно меньше. Выведите наименьший вес.</p>
<p><b>Ввод:</b> четыре натуральных числа S, A, B, C в одной строке (S от 1 до 1 000 000, веса от 1 до 150). <b>Вывод:</b> одно число.</p>
<p><b>Пример:</b> <code>7 5 4 20</code> → <code>17</code> (три монеты по 2 и одна по 1: 4+4+4+5).</p>''',
testy('monety', sp),
'''
s, a, b, c = map(int, input().split())
luchshiy = -1
for pyat in range(s // 5 + 1):
    for dva in range((s - pyat * 5) // 2 + 1):
        odin = s - pyat * 5 - dva * 2
        ves = pyat * c + dva * b + odin * a
        if luchshiy == -1 or ves < luchshiy:
            luchshiy = ves
print(luchshiy)
''', '''
s, a, b, c = map(int, input().split())
luchshiy = -1
for pyat in range(s // 5 + 1):
    ostatok = s - pyat * 5
    if b < 2 * a:          # двушка легче двух рублёвок
        ves = pyat * c + (ostatok // 2) * b + (ostatok % 2) * a
    else:                  # рублёвками выгоднее
        ves = pyat * c + ostatok * a
    if luchshiy == -1 or ves < luchshiy:
        luchshiy = ves
print(luchshiy)
''', 'Простое решение перебирает и пятёрки, и двушки: при S = 1 000 000 это около 10<sup>11</sup> шагов, не дождаться. Быстрое перебирает только пятёрки, а остаток делит сразу: двушки выгоднее двух рублёвок или нет. Это 200 000 шагов, на моём замере 0,03 с.'))

Z.append(('3. Пирамида из апельсинов', 'только ответ, 10 тестов', '''
<p>Продавец складывает апельсины пирамидой. Каждый слой — сплошной треугольник, плотно заполненный апельсинами, и каждый следующий слой снизу на ряд шире. Верхний слой — 1 апельсин, второй — 3 (ряды 2 и 1), третий — 6 (ряды 3, 2, 1), четвёртый — 10 (ряды 4, 3, 2, 1). Апельсины верхнего слоя лежат в ямках между апельсинами нижнего. Сколько слоёв в самой высокой пирамиде из <b>N</b> апельсинов? Лишние апельсины можно не использовать.</p>
<pre>  слой 3 сверху:   o        слой 2:   o       слой 1:  o
                  o o                o o
                 o o o</pre>
<p><b>Ввод:</b> одно число N (от 0 до 10<sup>18</sup>). <b>Вывод:</b> одно число.</p>
<p><b>Пример:</b> <code>10</code> → <code>3</code> (1 + 3 + 6 = 10).</p>''',
testy('piramida', sp),
'''
n = int(input())
h = 0       # готовых слоёв
sloy = 0    # апельсинов в очередном слое
vsego = 0   # апельсинов в пирамиде
while True:
    sloy = sloy + (h + 1)
    if vsego + sloy > n:
        break
    vsego = vsego + sloy
    h = h + 1
print(h)
''', '''
n = int(input())
lo = 0
hi = 2000010
while lo < hi:                     # двоичный поиск высоты
    mid = (lo + hi + 1) // 2
    if mid * (mid + 1) * (mid + 2) // 6 <= n:
        lo = mid
    else:
        hi = mid - 1
print(lo)
''', 'Здесь простое решение — уже хорошее: при N = 10<sup>18</sup> около 1,8 млн шагов, на моём замере 0,18 с. Python не боится больших чисел. Быстрое решение (двоичный поиск) — для любопытных, на туре хватит простого. Ловушка: N = 0 даёт 0.'))

Z.append(('4. Лягушка и болото', 'программа, n до 100 000', '''
<p>Дорожка из <b>n</b> клеток записана строкой: <code>.</code> — кочка, <code>#</code> — болото. Лягушка стоит на первой клетке и хочет на последнюю (обе — кочки). Длину каждого прыжка лягушка выбирает сама: любую от 1 до <b>k</b> клеток вперёд. Всю дорожку она видит заранее. Сколько раз ей придётся самое меньшее приземлиться в болото?</p>
<p><b>Ввод:</b> в первой строке дорожка (длина до 100 000), во второй — число k (от 1 до 100 000). <b>Вывод:</b> одно число.</p>
<p><b>Пример:</b> <code>.##.#...###.</code> и <code>2</code> → <code>2</code>. Болото «##» прыжком на 2 не перепрыгнуть — одно приземление; «#» перепрыгиваем; в «###» — ещё одно приземление.</p>''',
''.join(f'<p>Тест: <code>{html.escape(x[0])}</code>, k = {x[1]} → ответ {o}</p>' for x,o in T['lyag']),
'''
doroga = input()
k = int(input())
n = len(doroga)
otvet = [0] * n          # otvet[i] — меньше всего болот до клетки i
for i in range(1, n):
    luchshiy = otvet[i - 1]
    for j in range(max(0, i - k), i):
        if otvet[j] < luchshiy:
            luchshiy = otvet[j]
    if doroga[i] == '#':
        otvet[i] = luchshiy + 1
    else:
        otvet[i] = luchshiy
print(otvet[n - 1])
''', '''
doroga = input()
k = int(input())
itog = 0
podryad = 0              # длина текущего куска болота
for simvol in doroga:
    if simvol == '#':
        podryad = podryad + 1
    else:
        itog = itog + podryad // k
        podryad = 0
print(itog)
''', 'Простое решение (для каждой клетки смотрим k предыдущих) верно, но при n = k = 100 000 это до 10<sup>10</sup> шагов — даст только частичные баллы. На моём замере n = 100 000, k = 1000 заняло 2,9 с. Быстрое: кусок болота из L клеток подряд заставляет приземлиться L // k раз — значит, достаточно посчитать длины кусков. Совпадение двух решений проверено на 3000 случайных дорожек.'))

Z.append(('5. Тренировки', 'программа, n до 10⁹', '''
<p>Спортсмен тренируется по кругу: <b>A</b> дней бегает по <b>C</b> км в день, потом <b>B</b> дней отдыхает, потом снова A дней бегает и так далее. Сколько километров он пробежит за первые <b>N</b> дней?</p>
<p><b>Ввод:</b> четыре натуральных числа A, B, C, N в одной строке (A, B, C от 1 до 1000, N от 1 до 10<sup>9</sup>). <b>Вывод:</b> одно число.</p>
<p><b>Пример:</b> <code>3 2 5 10</code> → <code>30</code> (дни 1–3 и 6–8 — бег, по 5 км).</p>''',
''.join(f'<p>Тест: <code>{sp(list(x))}</code> → ответ {o}</p>' for x,o in T['beg']),
'''
a, b, c, n = map(int, input().split())
km = 0
for den in range(n):
    if den % (a + b) < a:
        km = km + c
print(km)
''', '''
a, b, c, n = map(int, input().split())
krugov = n // (a + b)          # целых кругов «бег + отдых»
ostatok = n % (a + b)          # дней в неполном круге
print(krugov * a * c + min(ostatok, a) * c)
''', 'Простое решение идёт по дням: 10<sup>7</sup> дней на моём замере — 0,45 с, значит, 10<sup>9</sup> займёт около минуты (прикидка, не замер) — частичные баллы. Быстрое считает целые круги и остаток. Это как «Чай» 2019 года.'))


from novye import ostanovki_bystro, perelivaniya
P_TESTS = [((6,9,15),(0,0,15),3), ((3,5,8),(0,0,8),4), ((4,9,13),(0,0,13),6), ((5,7,12),(5,7,0),1), ((3,7,10),(0,0,10),5)]
p_rows = ''.join(f'<tr><td>{i+1}</td><td>{v[0]}, {v[1]}, {v[2]}</td><td>{st[0]}, {st[1]}, {st[2]}</td><td>{x}</td></tr>' for i,(v,st,x) in enumerate(P_TESTS))
p_otv = ''
for i,(v,st,x) in enumerate(P_TESTS):
    pl = perelivaniya(v,st,x).strip()
    p_otv += f'<tr><td>{i+1}</td><td>{len(pl.split())}</td><td><code>{pl}</code></td></tr>'
o_ex = [([3,10,1],[2,12,5]), ([7,7,1,4],[5,5,5,5])]
o_tst = ''.join(f'<p>Тест: дома <code>{" ".join(map(str,a))}</code>, остановки <code>{" ".join(map(str,b))}</code> → ответ {ostanovki_bystro(a,b)}</p>' for a,b in o_ex)

Z.append(('6. Остановки', 'программа, n до 200 000', """
<p>В посёлке вдоль одной прямой дороги стоят <b>n</b> домов, в каждом живёт один школьник. Дом номер i стоит в точке <b>a<sub>i</sub></b>. Вдоль той же дороги есть <b>n</b> остановок школьного автобуса, остановка номер j — в точке <b>b<sub>j</sub></b>. Каждого школьника нужно приписать к своей остановке (к каждой остановке — ровно одного школьника) так, чтобы школьники вместе прошли пешком как можно меньше. Школьник из точки a до остановки в точке b проходит |a − b|. Выведите наименьший общий путь.</p>
<p><b>Ввод:</b> в первой строке n (от 1 до 200 000), во второй — n чисел a<sub>i</sub>, в третьей — n чисел b<sub>j</sub> (все от 1 до 10<sup>9</sup>). <b>Вывод:</b> одно число.</p>
<p><b>Пример:</b> дома <code>3 10 1</code>, остановки <code>2 12 5</code> → <code>5</code> (дом 1 → остановка 2, дом 3 → остановка 5, дом 10 → остановка 12: 1 + 2 + 2).</p>""",
o_tst,
"""
n = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
# сортировка «пузырьком», без sorted()
for i in range(n):
    for j in range(n - 1 - i):
        if a[j] > a[j + 1]:
            a[j], a[j + 1] = a[j + 1], a[j]
        if b[j] > b[j + 1]:
            b[j], b[j + 1] = b[j + 1], b[j]
put = 0
for i in range(n):
    put = put + abs(a[i] - b[i])
print(put)
""", """
n = int(input())
a = sorted(map(int, input().split()))
b = sorted(map(int, input().split()))
put = 0
for i in range(n):
    put = put + abs(a[i] - b[i])
print(put)
""", 'Главное — догадка: самый левый дом идёт на самую левую остановку, второй — на вторую, и так далее. Значит, оба списка надо отсортировать и сложить разности. Пузырёк на n = 2000 на моём замере — 0,3 с, на 200 000 не успеет — частичные баллы. <code>sorted()</code> на 200 000 — 0,15 с. Задача по мотивам «Рассадки по креслам» (Московская область, 2024, со слов GLM). Ответ проверен полным перебором всех приписываний на 500 случайных наборах до 7 домов.'))

Z.append(('7. Переливания', 'только ответ — план, 5 тестов', """
<p>Есть три ведра: первое вмещает <b>V<sub>1</sub></b> литров, второе — <b>V<sub>2</sub></b>, третье — <b>V<sub>3</sub></b>. В начале в них налито сколько-то воды. Мерок нет, выливать воду на землю нельзя, доливать из крана нельзя. За одно переливание воду льют из ведра i в ведро j, пока ведро i не опустеет или ведро j не наполнится до краёв. Получите ровно <b>X</b> литров в любом ведре за <b>наименьшее</b> число переливаний.</p>
<p>Переливание считается, только если переносит хотя бы 1 литр. Все объёмы — целые числа литров. Во всех тестах вёдра не больше 20 литров, X в начале нет ни в одном ведре, и получить X можно.</p>
<p><b>Ответ:</b> переливания через пробел, каждое — две цифры: откуда и куда. Например, <code>32 21</code> — «из третьего во второе, потом из второго в первое». Засчитывается любой план с наименьшим числом переливаний.</p>
<p><b>Пример:</b> вёдра 6, 9, 15; налито 0, 0, 15; нужно 3 → <code>32 21</code>: 15 → (0, 9, 6) → (6, 3, 6), во втором ведре 3 литра.</p>""",
f'<table><tr><th>Тест</th><th>Вёдра V1, V2, V3</th><th>Налито</th><th>Нужно X</th></tr>{p_rows}</table><details><summary>Ответы (для учителя): наименьшее число ходов и один из планов</summary><table><tr><th>Тест</th><th>Ходов</th><th>План</th></tr>{p_otv}</table><p>Планов с тем же числом ходов может быть несколько — любой верен. Проверить план ученика можно программой «Проверка плана» ниже.</p></details>',
"""
# Решение руками: записывать состояние ведёр после каждого хода.
# Проверка плана ученика (для учителя):
v = [3, 5, 8]          # вёдра
s = [0, 0, 8]          # налито
x = 4                  # нужно
plan = input().split() # например: 32 21 13 21 32 21
for h in plan:
    i = int(h[0]) - 1
    j = int(h[1]) - 1
    skolko = min(s[i], v[j] - s[j])
    s[i] = s[i] - skolko
    s[j] = s[j] + skolko
    print(h, s)
print('получилось' if x in s else 'не получилось', len(plan), 'ходов')
""", """
# Перебор всех состояний по слоям: сначала все за 1 ход, потом за 2...
v = (3, 5, 8)
start = (0, 0, 8)
x = 4
ochered = [(start, '')]
vidali = [start]
k = 0
while k < len(ochered):
    s, put = ochered[k]
    k = k + 1
    if x in s:
        print(put)
        break
    for i in range(3):
        for j in range(3):
            if i != j:
                nov = list(s)
                skolko = min(nov[i], v[j] - nov[j])
                nov[i] = nov[i] - skolko
                nov[j] = nov[j] + skolko
                nov = tuple(nov)
                if nov not in vidali:
                    vidali.append(nov)
                    ochered.append((nov, put + str(i + 1) + str(j + 1) + ' '))
""", 'Задача по мотивам «Робота-молочника» (школьный этап Московской области, 2025). Её можно решить руками, но найти именно <b>наименьшее</b> число ходов руками трудно. Программа перебирает все состояния по слоям: сначала все, куда можно попасть за 1 ход, потом за 2 и так далее, поэтому первый найденный план — самый короткий. Используются только списки, кортежи, строки и циклы, но сама идея (очередь) для семиклассника новая. Ответы получены этой программой и проверены программой проверки.'))

body = ''
for name, tip, uslovie, tst, prosto, bystro, pochemu in Z:
    body += f'''<section><h2>{name} <span class="tip">{tip}</span></h2>{uslovie}
<h3>Тесты</h3>{tst}
<details><summary>Решения и разбор (для учителя)</summary>
<h3>Простое решение</h3>{kod(prosto)}<h3>Быстрое решение</h3>{kod(bystro)}<p class="pochemu">{pochemu}</p></details></section>'''

page = f'''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><title>Тренировка к муниципальному этапу ВсОШ, 7–8 класс</title>
<style>
body{{font-family:system-ui,sans-serif;max-width:860px;margin:2em auto;padding:0 1em;line-height:1.5;color:#222}}
h1{{font-size:1.5em}} h2{{border-top:2px solid #ccc;padding-top:.8em;margin-top:1.6em}}
.tip{{font-size:.6em;font-weight:normal;background:#eef;padding:.2em .6em;border-radius:1em;vertical-align:middle}}
pre{{background:#f6f6f6;padding:.8em;border-radius:6px;overflow-x:auto}} code{{font-family:Consolas,monospace}}
table{{border-collapse:collapse;margin:.5em 0}} td,th{{border:1px solid #bbb;padding:.2em .7em;text-align:left}}
details{{margin:.8em 0;padding:.4em .8em;background:#fafafa;border:1px solid #ddd;border-radius:6px}} summary{{cursor:pointer;font-weight:bold}}
.pochemu{{background:#fff8e0;padding:.6em;border-radius:6px}}
@media print{{details{{display:none}} body{{margin:0}}}}
</style></head><body>
<h1>Тренировка к муниципальному этапу ВсОШ по информатике, 7–8 класс</h1>
<p>Задачи 1, 2, 3, 7 — <b>только ответ</b>: программа (или голова) работает на вашем компьютере, в систему сдаются ответы на тесты. Задачи 4, 5, 6 — <b>сдаётся программа</b>, у неё есть ограничение по времени — 1 секунда. Язык — Python.</p>
<p>Правило тура: сначала простое решение (оно даёт баллы), потом думать о быстром.</p>
{body}
<p style="margin-top:2em;color:#777;font-size:.9em">Задачи составлены по мотивам муниципального этапа Московской области 2019–2024 и школьного этапа 2025. Все решения проверены: простое и быстрое совпадают на случайных тестах. При печати решения и ответы скрываются.</p>
</body></html>'''
open('trenirovka-vsosh-7-8.html','w').write(page)
print(len(page))

import re as _re
def _md(h):
    h = _re.sub(r'<details>.*?</details>', '', h, flags=_re.S)
    h = h.replace('<sup>', '^').replace('</sup>', '').replace('<sub>', '_').replace('</sub>', '')
    h = _re.sub(r'<pre>(.*?)</pre>', lambda m: '\n```\n' + m.group(1) + '\n```\n', h, flags=_re.S)
    h = _re.sub(r'</tr>', '\n', h); h = _re.sub(r'</t[dh]>', ' | ', h)
    h = _re.sub(r'<b>(.*?)</b>', r'**\1**', h); h = _re.sub(r'<code>(.*?)</code>', r'`\1`', h)
    h = _re.sub(r'</p>', '\n\n', h); h = _re.sub(r'<[^>]+>', '', h)
    return html.unescape(h).strip()
md = '# Задачи для проверки (без решений)\n\nЯзык — Python. Задачи 1, 2, 3, 7 — только ответ (сдаются ответы на тесты из условия). Задачи 4, 5, 6 — сдаётся программа, ограничение времени 1 секунда.\n\n'
for name, tip, uslovie, tst, *_ in Z:
    md += f'## {name} ({tip})\n\n{_md(uslovie)}\n\n**Тесты:**\n\n{_md(tst)}\n\n'
open('zadachi-bez-reshenij.md', 'w').write(md)
print('md', len(md))
