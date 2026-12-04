# Алгоритм Дейкстры: пример и задачи экрана 3 (по-фортовски: маленькие слова)
import random, math, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
B = 'АБВГДЕЖЗ'
trebuetsya_snosov = 2  # учитель 22:05: сносов в примере — не меньше двух
XY = {'А':(0,1),'Б':(1,0),'В':(1,2),'Г':(2,1),'Д':(3,0),'Е':(3,2),'Ж':(4,1),'З':(5,1)}

def ekran(u): c, r = XY[u]; return 50 + c*130, 50 + r*110

def mimo(a, b):
    (x1,y1),(x2,y2) = ekran(a), ekran(b)
    for u in B:
        if u in (a,b): continue
        x,y = ekran(u); t = max(0,min(1,((x-x1)*(x2-x1)+(y-y1)*(y2-y1))/((x2-x1)**2+(y2-y1)**2)))
        if math.hypot(x1+t*(x2-x1)-x, y1+t*(y2-y1)-y) < 30: return False
    return True

def kandidaty():
    return [(a,b) for a in B for b in B if a < b and abs(XY[a][0]-XY[b][0]) <= 2 and mimo(a,b)]

def dejkstra(ves, start):
    # ves: {(a,b): w} — дуги; возвращает метки, предков и журнал шагов
    m, pr, gotovo, zhurnal = {start: 0}, {start: None}, [], []
    while len(gotovo) < len(m):
        u = min((v for v in m if v not in gotovo), key=lambda v: (m[v], v)); gotovo.append(u)
        obn = []
        for (a,b), w in sorted(ves.items()):
            if a == u and b not in gotovo and m[u] + w < m.get(b, 10**9):
                m[b] = m[u] + w; pr[b] = u; obn.append(f'{b}={m[b]}')
        zhurnal.append((u, m[u], obn))
    return m, pr, zhurnal

def put(pr, v):
    p = []
    while v: p.append(v); v = pr[v]
    return ''.join(reversed(p))

def vse_puti(ves, a, z, byl=''):
    if a == z: yield (0, a); return
    for (x,y), w in ves.items():
        if x == a and y not in byl:
            for d, p in vse_puti(ves, y, z, byl + a): yield (d + w, a + p)

def zhadnyj(ves, a, z):
    p, d = a, 0
    while a != z:
        var = [(w, y) for (x,y), w in ves.items() if x == a and y not in p]
        if not var: return None
        w, a = min(var); p += a; d += w
    return d, p

def dohodit(ves, a, z):
    byl, st = {a}, [a]
    while st:
        x = st.pop()
        for (p, q) in ves:
            if p == x and q not in byl: byl.add(q); st.append(q)
    return z in byl

def sobytiya(ves, start, cel):
    # сносы (сумма больше записанного), равенства, улучшения — по таблице до фиксации цели
    zn, fiks, sn, rv, ul, nich = {start: 0}, [start], 0, 0, 0, [0]
    while fiks[-1] != cel:
        u = fiks[-1]
        for (a, b), w in ves.items():
            if a != u or b in fiks: continue
            if b in zn:
                if zn[u] + w > zn[b]: sn += 1
                elif zn[u] + w == zn[b]: rv += 1
                else: ul += 1
            if b not in zn or zn[u] + w < zn[b]: zn[b] = zn[u] + w
        kand = [v for v in zn if v not in fiks]
        if not kand: return None
        mn = min(zn[v] for v in kand)
        if sum(1 for v in kand if zn[v] == mn) > 1: nich[0] += 1
        fiks.append(min(kand, key=lambda v: (zn[v], v)))
    return sn, rv, ul, nich[0]

def podobrat(seed, napravlen, zanyato):
    rnd = random.Random(seed); kand = kandidaty()
    for _ in range(20000):
        reb = [e for e in kand if rnd.random() < 0.62]
        ves = {}
        for a, b in reb:
            w = rnd.randint(1, 9)
            if napravlen:
                if rnd.random() < 0.25: a, b = b, a
                ves[(a,b)] = w
            else: ves[(a,b)] = w; ves[(b,a)] = w
        if not (12 <= len(reb) <= 15): continue
        m, pr, zh = dejkstra(ves, 'А')
        if len(m) < 8 or m['З'] in zanyato: continue
        puti = sorted(vse_puti(ves, 'А', 'З'))
        if puti[0][0] != m['З'] or (len(puti) > 1 and puti[1][0] == puti[0][0]): continue
        zh_ = zhadnyj(ves, 'А', 'З')
        if len(put(pr, 'З')) < 5 or not zh_ or zh_[0] == m['З']: continue
        if sum(1 for a, _ in ves if a == 'А') < 2: continue
        if napravlen and any(a == 'З' for a, _ in ves): continue
        sb = sobytiya(ves, 'А', 'З')
        # учитель 22:06: нужно и равенство — два равных минимума в строке, берём любой
        if not sb or sb[0] < trebuetsya_snosov or sb[2] < 1 or sb[3] < 1: continue
        iz_a = [w for (a, _), w in ves.items() if a == 'А']
        if len(set(iz_a)) < len(iz_a): continue
        if not all(dohodit(ves, u, 'З') for u in B): continue
        if napravlen and not any(XY[a][0] > XY[b][0] for a, b in ves): continue
        return dict(ves={a+b: w for (a,b), w in ves.items()}, napravlen=napravlen, metki=m,
                    put=put(pr, 'З'), dlina=m['З'], perebor=puti[0], zhadnyj=zh_, zhurnal=zh, rebra=len(reb))

def svg(z, imya, metki=False):
    from mesto import svobodno, kruzhok_kak_pryamoug
    ves = {(k[0],k[1]): w for k, w in z['ves'].items()}
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="-10 -20 770 330" font-family="sans-serif">',
         '<defs><marker id="s" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" fill="#335"/></marker></defs>']
    dugi, seg = [], []
    for (a,b), w in ves.items():
        if not z['napravlen'] and (b,a) in [d[:2] for d in dugi]: continue
        (x1,y1),(x2,y2) = ekran(a), ekran(b); dx,dy = x2-x1,y2-y1; r = math.hypot(dx,dy)
        q = (x1+dx/r*21, y1+dy/r*21, x2-dx/r*22, y2-dy/r*22); dugi.append((a, b, w, q)); seg.append(q)
        mk = ' marker-end="url(#s)"' if z['napravlen'] else ''
        o.append(f'<line x1="{q[0]:.0f}" y1="{q[1]:.0f}" x2="{q[2]:.0f}" y2="{q[3]:.0f}" stroke="#335" stroke-width="1.8"{mk}/>')
    zan = [kruzhok_kak_pryamoug(*ekran(u), 21) for u in B]
    for a, b, w, q in dugi:
        for t in (0.5, 0.4, 0.6, 0.33, 0.67, 0.27, 0.73, 0.45, 0.55):
            mx, my = q[0] + (q[2]-q[0])*t, q[1] + (q[3]-q[1])*t; r = (mx-10, my-11, mx+10, my+9)
            if svobodno(r, seg, zan, svoj=q): break
        else: raise SystemExit(f'нет места для веса {a}{b}')
        zan.append(r)
        o.append(f'<rect x="{mx-10:.0f}" y="{my-11:.0f}" width="20" height="20" rx="4" fill="#fff" stroke="#c96"/><text x="{mx:.0f}" y="{my+5:.0f}" text-anchor="middle" font-size="14" fill="#a40">{w}</text>')
    for u in B:
        x,y = ekran(u); st = u == 'А'
        o.append(f'<circle cx="{x}" cy="{y}" r="20" fill="{"#ffe08a" if st else "#fff"}" stroke="#2e9a6b" stroke-width="2.5"/><text x="{x}" y="{y+6}" text-anchor="middle" font-size="18">{u}</text>')
        if metki:
            for ddx, ddy in ((0,-30),(0,34),(-34,0),(34,0),(-26,-26),(26,-26),(-26,26),(26,26)):
                r = (x+ddx-11, y+ddy-13, x+ddx+11, y+ddy+3)
                if svobodno(r, seg, zan): break
            else: raise SystemExit(f'нет места для метки {u}')
            zan.append(r); o.append(f'<text x="{x+ddx}" y="{y+ddy+1}" text-anchor="middle" font-size="15" font-weight="bold" fill="#06c">{z["metki"][u]}</text>')
    o.append('</svg>'); open(imya, 'w').write('\n'.join(o))

def tablica(z):
    s = ['|   | ' + ' | '.join(B) + ' |', '|' + '---|' * 9]
    for a in B: s.append(f'| **{a}** | ' + ' | '.join(str(z['ves'].get(a+b, '')) for b in B) + ' |')
    return '\n'.join(s)

if __name__ == '__main__':
    z = podobrat(1, True, set()); z['sobytiya'] = sobytiya({(k[0], k[1]): w for k, w in z['ves'].items()}, 'А', 'З')
    assert z['perebor'][0] == z['dlina'] and z['perebor'][1] == z['put']
    svg(z, 'dejkstra-primer.svg'); svg(z, 'dejkstra-primer-otvet.svg', True)
    json.dump(z, open('dejkstra-primer.json', 'w'), ensure_ascii=False)
    print('рёбер', z['rebra'], '| кратчайший', z['put'], z['dlina'], '| перебор', z['perebor'], '| жадный', z['zhadnyj'])
    print('сносов, равных сумм, улучшений, равных минимумов:', z['sobytiya'])
    for u, d, obn in z['zhurnal']: print(' берём', u, d, '→', ', '.join(obn) or '—')
    print(tablica(z))

def tablica_shagov(ves, start, cel, uzly=B):
    # способ учителя (04.12 21:51): строки — шаги, столбцы — вершины; «(n)» — обведено
    INF = '∞'; zn = {u: None for u in uzly}; zn[start] = 0; fiks = [start]
    stroki = [{u: (f'({zn[u]})' if u == start else INF) for u in uzly}]
    nich = []
    while fiks[-1] != cel:
        u = fiks[-1]; s = {}
        for v in uzly:
            if v in fiks: s[v] = ''; continue
            w = ves.get((u, v))
            if w is not None and (zn[v] is None or zn[u] + w < zn[v]): zn[v] = zn[u] + w
            s[v] = INF if zn[v] is None else str(zn[v])
        kand = [v for v in uzly if v not in fiks and zn[v] is not None]
        if not kand: return stroki, None
        mn = min(zn[v] for v in kand); kto = [v for v in kand if zn[v] == mn]
        if len(kto) > 1: nich.append(''.join(kto))
        fiks.append(kto[0]); s[kto[0]] = f'({mn})'; stroki.append(s)
    return stroki, zn[cel], nich

def bez(ves, x):
    return {k: w for k, w in ves.items() if x not in k}

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'tablica':
    z = json.load(open('dejkstra-primer.json')); ves = {(k[0], k[1]): w for k, w in z['ves'].items()}
    st, otv, nich = tablica_shagov(ves, 'А', 'З')
    print('|' + '|'.join(B) + '|'); print('|' + '---|' * 8)
    for s in st: print('|' + '|'.join(s[u] for u in B) + '|')
    print('ответ', otv, 'ничьи', nich)
    for x in 'БВГДЕЖ':
        b = tablica_shagov(bez(ves, x), 'А', 'З')[1]
        b_p = min((d for d, _ in vse_puti(bez(ves, x), 'А', 'З')), default=None)
        c1 = tablica_shagov(ves, 'А', x)[1]; c2 = tablica_shagov(ves, x, 'З')[1]
        c_p = min((d for d, p in vse_puti(ves, 'А', 'З') if x in p), default=None)
        print(x, 'без', b, '(перебор', b_p, ') | через', (c1 + c2) if c1 is not None and c2 is not None else None, '(перебор простых путей', c_p, ')')

def tablica_cherez(ves, start, cel, x=None, uzly=B):
    # одна таблица (учитель 21:53); в клетке — цена и вершина, откуда пришли; «(…)» — зафиксировано.
    # через x: дошли до x → восстановили путь до x → его вершины остаются зафиксированными,
    # остальные снова ∞ → продолжаем от x в той же таблице.
    INF = '∞'; zn, ot = {start: 0}, {start: '—'}; fiks = [start]
    kl = lambda v: f'{zn[v]} {ot[v]}'
    stroki = [{u: (f'({kl(u)})' if u == start else INF) for u in uzly}]
    celi = [x, cel] if x else [cel]
    for c in celi:
        if c != celi[0]:  # переход через x
            put_ = [c_ := x]
            while ot[c_] != '—': c_ = ot[c_]; put_.append(c_)
            fiks = [v for v in fiks if v in put_]
            zn = {v: zn[v] for v in fiks}; ot = {v: ot[v] for v in fiks}
            fiks.remove(x); fiks.append(x)
            stroki.append({u: ('' if u in fiks and u != x else f'({kl(x)})' if u == x else INF) for u in uzly})
        while fiks[-1] != c:
            u = fiks[-1]; s = {}
            for v in uzly:
                if v in fiks: s[v] = ''; continue
                w = ves.get((u, v))
                if w is not None and (v not in zn or zn[u] + w < zn[v]): zn[v] = zn[u] + w; ot[v] = u
                s[v] = kl(v) if v in zn else INF
            kand = [v for v in uzly if v not in fiks and v in zn]
            if not kand: return stroki, None
            mn = min(zn[v] for v in kand); v0 = [v for v in kand if zn[v] == mn][0]
            fiks.append(v0); s[v0] = f'({kl(v0)})'; stroki.append(s)
    p = [cel]
    while ot[p[-1]] != '—': p.append(ot[p[-1]])
    return stroki, (zn[cel], ''.join(reversed(p)))

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'cherez':
    z = json.load(open('dejkstra-primer.json')); ves = {(k[0], k[1]): w for k, w in z['ves'].items()}
    for x in 'БВГДЕЖ':
        otv = tablica_cherez(ves, 'А', 'З', x)[1]
        c_p = min(((d, p) for d, p in vse_puti(ves, 'А', 'З') if x in p), default=None)
        print(x, 'одна таблица', otv, '| перебор', c_p)
    st, otv = tablica_cherez(ves, 'А', 'З', 'Б')
    print('|' + '|'.join(B) + '|')
    for s in st: print('|' + '|'.join(s[u] for u in B) + '|')
    print(otv)

def tablica_uchitelya(ves, start, cel, x=None, uzly=B):
    # учитель 21:55: минимум в строке фиксируем и вершину — в заголовке;
    # через x: дошли до x, продолжаем от x; пройденные (зафиксированные) вершины закрыты
    zn = {start: 0}; fiks = [start]; stroki = [{u: ('(0)' if u == start else '∞') for u in uzly}]
    for c in ([x, cel] if x else [cel]):
        if c == cel and x:
            zn = {v: zn[v] for v in fiks}
            stroki.append({u: (f'({zn[x]})' if u == x else '' if u in fiks else '∞') for u in uzly})
        while fiks[-1] != c:
            u = fiks[-1]; s = {}
            for v in uzly:
                if v in fiks: s[v] = ''; continue
                w = ves.get((u, v))
                if w is not None and (v not in zn or zn[u] + w < zn[v]): zn[v] = zn[u] + w
                s[v] = str(zn[v]) if v in zn else '∞'
            # учитель 21:57: в цель нельзя попасть раньше, чем в x
            kand = [v for v in uzly if v not in fiks and v in zn and not (x and c == x and v == cel)]
            if not kand: stroki.append(s); return stroki, None, fiks
            v0 = min(kand, key=lambda v: (zn[v], v)); fiks.append(v0); s[v0] = f'({zn[v0]})'; stroki.append(s)
    return stroki, zn[cel], fiks

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'uchitel':
    z = json.load(open('dejkstra-primer.json')); ves = {(k[0], k[1]): w for k, w in z['ves'].items()}
    for x in 'БВГДЕЖ':
        st, otv, fk = tablica_uchitelya(ves, 'А', 'З', x)
        c_p = min(((d, p) for d, p in vse_puti(ves, 'А', 'З') if x in p), default=None)
        print(x, 'правило учителя:', otv, '| перебор', c_p, '| закрыто до X', ''.join(fk[:fk.index(x)]))

def dve_chasti(ves, start, cel, x):
    # учитель 21:59: каждая вершина — один раз; сначала в x (цель закрыта), потом из x в цель
    v1 = {k: w for k, w in ves.items() if cel not in k}
    m1, pr1, _ = dejkstra(v1, start)
    if x not in m1: return None
    put1 = put(pr1, x)
    v2 = {k: w for k, w in ves.items() if not (set(k) & set(put1[:-1]))}
    m2, pr2, _ = dejkstra(v2, x)
    if cel not in m2: return (None, put1, 'тупик')
    return m1[x] + m2[cel], put1 + put(pr2, cel)[1:]

def proverit_dve_chasti(ves):
    out = {}
    for x in 'БВГДЕЖ':
        r = dve_chasti(ves, 'А', 'З', x)
        p = min(((d, q) for d, q in vse_puti(ves, 'А', 'З') if x in q), default=None)
        out[x] = (r, p, bool(r and p and r[0] == p[0]))
    return out

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'dve':
    z = json.load(open('dejkstra-primer.json')); ves = {(k[0], k[1]): w for k, w in z['ves'].items()}
    for x, (r, p, ok) in proverit_dve_chasti(ves).items(): print(x, 'две части', r, '| перебор', p, '| совпало' if ok else '| НЕ совпало')

def varianty(ves, obych):
    # X для «без» и «через»: ответ отличается от обычного; «через» — правило учителя = перебор
    bez_, cer_ = [], []
    for x in 'БВГДЕЖ':
        b = min((dd for dd, _ in vse_puti(bez(ves, x), 'А', 'З')), default=None)
        if b is not None and b != obych and tablica_shagov(bez(ves, x), 'А', 'З')[1] == b: bez_.append((x, b))
        p = min((dd for dd, q in vse_puti(ves, 'А', 'З') if x in q), default=None)
        if p is not None and p != obych and tablica_uchitelya(ves, 'А', 'З', x)[1] == p: cer_.append((x, p))
    return bez_, cer_

def zadachi3():
    vse, zan = [], {13, 16, 19}
    for i, napr in enumerate([False, False, True, True], 1):
        for seed in range(100*i, 100*i + 400):
            z = podobrat(seed, napr, zan)
            if not z: continue
            ves = {(k[0], k[1]): w for k, w in z['ves'].items()}
            bz, cz = varianty(ves, z['dlina'])
            par = [(b, c) for b in bz for c in cz if b[0] != c[0] and len({z['dlina'], b[1], c[1]}) == 3 and not ({b[1], c[1]} & zan)]
            if par: break
        assert par, ('нет задачи', i)
        b, c = par[0]; z['bez'], z['cherez'] = b, c; z['sobytiya'] = sobytiya(ves, 'А', 'З')
        zan |= {z['dlina'], b[1], c[1]}; vse.append(z)
        svg(z, f'zadacha3-{i}.svg')
        print(f'3-{i}', 'направл.' if napr else 'ненаправл.', '| рёбер', z['rebra'], '| ответ', z['dlina'], z['put'], '| без', b, '| через', c,
              '| жадный', z['zhadnyj'][0], '| сносы/равн.сумм/улучш./равн.мин', z['sobytiya'])
        if not napr: print(tablica(z))
    json.dump(vse, open('zadachi3.json', 'w'), ensure_ascii=False)

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'risovat':
    z = json.load(open('dejkstra-primer.json')); svg(z, 'dejkstra-primer.svg'); svg(z, 'dejkstra-primer-otvet.svg', True)
    for i, q in enumerate(json.load(open('zadachi3.json')), 1): svg(q, f'zadacha3-{i}.svg')
    sys.exit()

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'zadachi':
    zadachi3()
