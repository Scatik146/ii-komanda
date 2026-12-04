# Волновой алгоритм: граф-решётка и лабиринт (по-фортovски: маленькие слова)
import random, json, sys
BUKVY = 'АБВГДЕЖЗИКЛМНПРС'

def sosedi_reshyotki(n, k):
    r, c = divmod(k, n)
    return [k2 for k2, ok in ((k-n, r > 0), (k+n, r < n-1), (k-1, c > 0), (k+1, c < n-1)) if ok]

def ostov(n, rnd):
    # случайное дерево проходов (каждая комната достижима)
    byl, stek, rebra = {0}, [0], set()
    while stek:
        k = stek[-1]; nov = [s for s in sosedi_reshyotki(n, k) if s not in byl]
        if not nov: stek.pop(); continue
        s = rnd.choice(nov); byl.add(s); rebra.add(frozenset((k, s))); stek.append(s)
    return rebra

def dobavit_petli(n, rebra, skolko, rnd):
    vse = [frozenset((k, s)) for k in range(n*n) for s in sosedi_reshyotki(n, k) if k < s]
    net = [e for e in vse if e not in rebra]; rnd.shuffle(net)
    return rebra | set(net[:skolko])

def volna(n, rebra, start):
    ch, front, shag = {start: 0}, [start], 0
    volny = [[start]]
    while front:
        shag += 1; nov = []
        for k in front:
            for s in sosedi_reshyotki(n, k):
                if frozenset((k, s)) in rebra and s not in ch:
                    ch[s] = shag; nov.append(s)
        front = nov
        if nov: volny.append(nov)
    return ch, volny

def proverka(n, rebra, start):
    # независимый счёт: уточняем расстояния, пока меняются (Беллман — Форд)
    d = {k: 99 for k in range(n*n)}; d[start] = 0; izm = True
    while izm:
        izm = False
        for e in rebra:
            a, b = sorted(e)
            for x, y in ((a, b), (b, a)):
                if d[x] + 1 < d[y]: d[y] = d[x] + 1; izm = True
    return d

def svg_graf(n, rebra, start, ch=None, bukvy=True, steny=False):
    h = 90; m = 50; w = m*2 + h*(n-1)
    xy = lambda k: (m + (k % n)*h, m + (k // n)*h)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-12 -12 {w+12} {w+12}" font-family="sans-serif">']
    if steny:
        a = m - h/2; b = a + n*h
        o.append(f'<rect x="{a}" y="{a}" width="{n*h}" height="{n*h}" fill="#fbfaf5" stroke="#222" stroke-width="5"/>')
        for k in range(n*n):
            x, y = xy(k)
            if k % n < n-1 and frozenset((k, k+1)) not in rebra:
                o.append(f'<line x1="{x+h/2}" y1="{y-h/2}" x2="{x+h/2}" y2="{y+h/2}" stroke="#222" stroke-width="5" stroke-linecap="square"/>')
            if k // n < n-1 and frozenset((k, k+n)) not in rebra:
                o.append(f'<line x1="{x-h/2}" y1="{y+h/2}" x2="{x+h/2}" y2="{y+h/2}" stroke="#222" stroke-width="5" stroke-linecap="square"/>')
    for e in rebra:
        k, s = sorted(e); (x1, y1), (x2, y2) = xy(k), xy(s)
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#7a8" stroke-width="{2 if steny else 3}" stroke-dasharray="{"5 4" if steny else ""}"/>')
    for k in range(n*n):
        x, y = xy(k); st = k == start
        o.append(f'<circle cx="{x}" cy="{y}" r="{16 if steny else 20}" fill="{"#ffe08a" if st else "#fff"}" stroke="#2e9a6b" stroke-width="2.5"/>')
        t = str(ch[k]) if ch else (BUKVY[k] if bukvy else '')
        if t: o.append(f'<text x="{x}" y="{y+6}" text-anchor="middle" font-size="17">{t}</text>')
    if steny:  # шахматные подписи (учитель 21:43)
        for i in range(n):
            o.append(f'<text x="{m + i*h}" y="{m - h/2 - 8}" text-anchor="middle" font-size="16" fill="#555">{"АБВГДЕЖЗ"[i]}</text>')
            o.append(f'<text x="{m - h/2 - 14}" y="{m + i*h + 6}" text-anchor="middle" font-size="16" fill="#555">{i+1}</text>')
    o.append('</svg>'); return '\n'.join(o)

def imya(k, n=6):
    return 'АБВГДЕЖЗ'[k % n] + str(k // n + 1)

def zadachi_labirint(starty, zanyato):
    vse = []
    for i, st in enumerate(starty, 1):
        for seed in range(1, 3000):
            r = random.Random(5000 + 100*i + seed)
            reb = dobavit_petli(6, ostov(6, r), 5, r); ch, v = volna(6, reb, st)
            m = max(ch.values()); far = [k for k in ch if ch[k] == m]
            if len(far) == 1 and 8 <= m <= 11 and m not in zanyato and imya(far[0]) not in zanyato: break
        assert proverka(6, reb, st) == ch
        zanyato |= {m, imya(far[0])}
        open(f'zadacha2-{i}.svg', 'w').write(svg_graf(6, reb, st, steny=True, bukvy=False))
        open(f'zadacha2-{i}-otvet.svg', 'w').write(svg_graf(6, reb, st, ch, steny=True))
        vse.append(dict(start=imya(st), sunduk=imya(far[0]), shagov=m, rebra=[sorted(e) for e in reb],
                        ch={imya(k): d for k, d in ch.items()}))
        print(f'2-{i}: старт {imya(st)}, сундук {imya(far[0])}, шагов {m}, проходов {len(reb)}, по волнам', [len(x) for x in v])
    json.dump(vse, open('zadachi2.json', 'w'), ensure_ascii=False)

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'zadachi':
    zadachi_labirint([0, 33, 15], {'Д3', 8})
    sys.exit()

if __name__ == '__main__':
    rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
    n4 = 4; r4 = dobavit_petli(n4, ostov(n4, rnd), 4, rnd); s4 = 5
    ch4, v4 = volna(n4, r4, s4)
    n6 = 6; s6 = 14
    for seed6 in range(1, 500):  # учитель 21:41: нужна вершина в 8 шагах
        r6_ = random.Random(1000 + seed6)
        r6 = dobavit_petli(n6, ostov(n6, r6_), 5, r6_); ch6, v6 = volna(n6, r6, s6)
        if max(ch6.values()) == 8: break
    assert proverka(n6, r6, s6) == ch6 and proverka(n4, r4, s4) == ch4
    open('volna4.svg', 'w').write(svg_graf(n4, r4, s4))
    open('volna4-otvet.svg', 'w').write(svg_graf(n4, r4, s4, ch4))
    open('labirint6.svg', 'w').write(svg_graf(n6, r6, s6, steny=True, bukvy=False))
    open('labirint6-otvet.svg', 'w').write(svg_graf(n6, r6, s6, ch6, steny=True))
    print('4x4: рёбер', len(r4), 'старт', BUKVY[s4], 'волны', [''.join(BUKVY[k] for k in v) for v in v4])
    print('сид', seed6); print('6x6: рёбер', len(r6), 'старт ряд', s6//6+1, 'столбец', s6%6+1, 'волн', len(v6)-1,
          'по волнам', [len(v) for v in v6], 'вершин', len(ch6))
    json.dump(dict(g4=dict(rebra=[sorted(e) for e in r4], start=s4, ch=ch4),
                   l6=dict(rebra=[sorted(e) for e in r6], start=s6, ch=ch6)), open('volna.json', 'w'))
