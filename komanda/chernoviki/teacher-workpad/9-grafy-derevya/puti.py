# Пути в сети: подсчёт переносом чисел (по-фортовски: маленькие слова)
from functools import lru_cache

def vhodyashchie(dugi, uzel):
    return [a for a, b in dugi if b == uzel]

def bez_uzla(dugi, x):
    return [(a, b) for a, b in dugi if x not in (a, b)]

def gotov(dugi, ch, u):
    return all(v in ch for v in vhodyashchie(dugi, u))

def chisla(dugi, istok, poryadok):
    # узел считаем, только когда известны все входящие (кроме недостижимых из истока)
    dost = {istok}
    for _ in poryadok:
        dost |= {b for a, b in dugi if a in dost}
    d = [(a, b) for a, b in dugi if a in dost]
    ch, shagi = {istok: 1}, [istok]
    while len(ch) < len(dost):
        u = next(u for u in poryadok if u in dost and u not in ch and gotov(d, ch, u))
        ch[u] = sum(ch[v] for v in vhodyashchie(d, u)); shagi.append(u)
    return ch

def cherez(dugi, istok, stok, x, poryadok):
    do_x = chisla(dugi, istok, poryadok)[x]
    ot_x = chisla(dugi, x, poryadok)[stok]
    return do_x, ot_x, do_x * ot_x

def perebor(dugi, istok, stok):
    if istok == stok: return 1
    return sum(perebor(dugi, b, stok) for a, b in dugi if a == istok)

if __name__ == '__main__':
    P = 'АБВГДЕЖ'
    D = [('А','Б'),('А','В'),('А','Г'),('Б','В'),('Б','Д'),('В','Д'),('В','Е'),
         ('Г','В'),('Г','Е'),('Д','Е'),('Д','Ж'),('Е','Ж')]
    print('обычный', chisla(D,'А',P), 'перебор', perebor(D,'А','Ж'))
    D2 = bez_uzla(D,'В'); P2 = P.replace('В','')
    print('без В', chisla(D2,'А',P2), 'перебор', perebor(D2,'А','Ж'))
    print('через Д', cherez(D,'А','Ж','Д',P), 'перебор',
          perebor(D,'А','Д')*perebor(D,'Д','Ж'))

def predki(dugi, x):
    s, novye = {x}, True
    while novye:
        n = {a for a, b in dugi if b in s} - s; novye = bool(n); s |= n
    return s

def potomki(dugi, x):
    return predki([(b, a) for a, b in dugi], x)

def zacherknut_mimo(dugi, x):
    # оставляем только дуги путей через x: обе вершины до x или обе после x
    do, po = predki(dugi, x), potomki(dugi, x)
    return [(a, b) for a, b in dugi if (a in do and b in do) or (a in po and b in po)]

def sloi(dugi, istok, poryadok):
    s = {istok: 0}
    for u in chisla_poryadok(dugi, istok, poryadok):
        for a, b in dugi:
            if a == u: s[b] = max(s.get(b, 0), s[u] + 1)
    return s

def chisla_poryadok(dugi, istok, poryadok):
    return list(chisla(dugi, istok, poryadok).keys())

def cherez_kruzhki(dugi, istok, stok, x, poryadok):
    # 1) обычный счёт до x; 2) кружки — x и всё, куда дойти из x;
    # 3) в кружочный узел (кроме x) берём только стрелки из кружочных — остальные зачёркнуты
    kr = potomki(dugi, x)
    zach = [(a, b) for a, b in dugi if b in kr and b != x and a not in kr]
    ost = [d for d in dugi if d not in zach]
    return kr, zach, chisla(ost, istok, poryadok)[stok]
