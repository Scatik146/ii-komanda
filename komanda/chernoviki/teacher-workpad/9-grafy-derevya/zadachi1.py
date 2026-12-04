# Генератор сетей для экрана 1 (по-фортовски: маленькие слова)
import sys, math, random, json; sys.path.insert(0, '.')
from puti import *
BUKVY = 'АБВГДЕЖЗИКЛМНП'

def raskladka(n, rnd):
    ost = n - 2; st = []
    while ost > 0:
        k = min(ost, rnd.choice([2, 3, 3])); st.append(k); ost -= k
    xy, i = {BUKVY[0]: (0, 1)}, 1
    for c, k in enumerate(st, 1):
        for r in range(k):
            xy[BUKVY[i]] = (c, r + (0.5 if k == 2 else 0)); i += 1
    xy[BUKVY[n-1]] = (len(st) + 1, 1)
    return xy

def ekran(xy):
    return {u: (50 + c*130, 50 + r*120) for u, (c, r) in xy.items()}

def mimo_uzlov(xy, a, b):
    p = ekran(xy); (x1, y1), (x2, y2) = p[a], p[b]
    for u, (x, y) in p.items():
        if u in (a, b): continue
        t = max(0, min(1, ((x-x1)*(x2-x1) + (y-y1)*(y2-y1)) / ((x2-x1)**2 + (y2-y1)**2)))
        if math.hypot(x1 + t*(x2-x1) - x, y1 + t*(y2-y1) - y) < 32: return False
    return True

def kandidaty(xy):
    out = []
    for a, (ca, ra) in xy.items():
        for b, (cb, rb) in xy.items():
            if a == b: continue
            if (cb == ca + 1 or (cb == ca + 2 and abs(rb - ra) >= 1) or
               (cb == ca and abs(rb - ra) == 1)) and mimo_uzlov(xy, a, b):
                out.append((a, b))
    return out

def bez_ciklov(dugi, uzly):
    try: chisla(dugi, uzly[0], uzly); return True
    except StopIteration: return False

def set_(n, rnd):
    xy = raskladka(n, rnd); uz = list(xy); kand = kandidaty(xy); rnd.shuffle(kand)
    D = []
    for a, b in kand:
        if (b, a) in D or sum(1 for x, _ in D if x == a) >= 4 or vhod(D, b) >= 4: continue
        if xy[a][0] == xy[b][0] and rnd.random() < 0.5: continue
        if bez_ciklov(D + [(a, b)], uz) and rnd.random() < 0.55: D.append((a, b))
    return xy, uz, D

def vhod(D, u):
    return sum(1 for _, b in D if b == u)

def vhody_kak_nado(D, uz):
    # учитель 04.12 21:29: три узла с 4 входящими, три с 3, остальные 1–2
    v = [vhod(D, u) for u in uz[1:]]
    return v.count(4) == 3 and v.count(3) == 3 and max(v) <= 4

def peresecheniya(xy, D):
    p = ekran(xy)
    def kr(a, b, c, d):
        (x1,y1),(x2,y2),(x3,y3),(x4,y4) = p[a],p[b],p[c],p[d]
        def o(ax,ay,bx,by,cx,cy): return (bx-ax)*(cy-ay)-(by-ay)*(cx-ax)
        return o(x1,y1,x2,y2,x3,y3)*o(x1,y1,x2,y2,x4,y4) < 0 and o(x3,y3,x4,y4,x1,y1)*o(x3,y3,x4,y4,x2,y2) < 0
    return sum(1 for i,(a,b) in enumerate(D) for c,d in D[i+1:] if len({a,b,c,d}) == 4 and kr(a,b,c,d))

def svyazna(D, uz):
    return predki(D, uz[-1]) >= set(uz) and potomki(D, uz[0]) >= set(uz)

def lovushki(D, xy):
    return [a+b for a, b in D if xy[a][0] == xy[b][0] and xy[a][1] > xy[b][1]]

def podobrat(n, seed, zanyato=set(), maks_per=99, maks_dug=99):
    rnd = random.Random(seed)
    for _ in range(40000):
        xy, uz, D = set_(n, rnd)
        if not svyazna(D, uz) or not bez_ciklov(D, uz) or not vhody_kak_nado(D, uz): continue
        if peresecheniya(xy, D) > maks_per or len(D) > maks_dug: continue
        P = ''.join(uz); vse = chisla(D, uz[0], P)[uz[-1]]
        if not (60 <= vse <= 260) or len(lovushki(D, xy)) < 3 or vse in zanyato: continue
        posl = max(c for c, _ in xy.values())
        var = []
        for x in [u for u in uz[1:-1] if 2 <= xy[u][0] <= posl - 1]:
            bez = perebor(bez_uzla(D, x), uz[0], uz[-1]); cer = vse - bez
            ost = [(a, b) for a, b in zacherknut_mimo(D, x)]
            var.append((x, bez, cer, len(D) - len(ost)))
        bezx = [v for v in var if 0.15*vse <= v[1] <= 0.6*vse]
        cerx = [v for v in var if v[3] >= 6 and v[2] >= 10]
        for vb in bezx:
            for vc in cerx:
                if vb[0] != vc[0] and len({vse, vb[1], vc[2]}) == 3 and not ({vb[1], vc[2]} & zanyato):
                    return dict(xy=xy, uzly=P, dugi=[a+b for a, b in D], vse=vse,
                                perebor=perebor(D, uz[0], uz[-1]), bez=vb[:2], cherez=vc,
                                cherez_perebor=perebor(D, uz[0], vc[0])*perebor(D, vc[0], uz[-1]),
                                lovushki=lovushki(D, xy), per=peresecheniya(xy, D), poryadok=''.join(chisla(D, uz[0], P)))
    return None

def risunok(z, imya):
    p = ekran(z['xy']); w = max(x for x, _ in p.values()) + 50
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 340" font-family="sans-serif">',
         '<defs><marker id="s" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" fill="#335"/></marker></defs>']
    for d in z['dugi']:
        (x1, y1), (x2, y2) = p[d[0]], p[d[1]]; dx, dy = x2-x1, y2-y1; r = math.hypot(dx, dy)
        o.append(f'<line x1="{x1+dx/r*20:.0f}" y1="{y1+dy/r*20:.0f}" x2="{x2-dx/r*21:.0f}" y2="{y2-dy/r*21:.0f}" stroke="#335" stroke-width="1.6" marker-end="url(#s)"/>')
    for u, (x, y) in p.items():
        o.append(f'<circle cx="{x}" cy="{y}" r="19" fill="#fff" stroke="#2e9a6b" stroke-width="2.5"/><text x="{x}" y="{y+6}" text-anchor="middle" font-size="18">{u}</text>')
    o.append('</svg>'); open(imya, 'w').write('\n'.join(o))

if __name__ == '__main__':
    vse = []
    # учитель 21:31: 1-2 и 1-4 нормально (1-4 — образец), 1-1 и 1-3 упростить
    plan = [(12, 1, 99, 99), (13, 2, 99, 99), (14, 3, 99, 99), (14, 4, 99, 99)]
    if len(sys.argv) > 1: plan = [tuple(map(int, x.split(','))) for x in sys.argv[1:]]
    for i, (n, seed, mp, md) in enumerate(plan, 1):
        z = podobrat(n, seed, {v for q in vse for v in (q['vse'], q['bez'][1], q['cherez'][2])}, mp, md); assert z, ('не нашлось', n, seed)
        assert z['vse'] == z['perebor'] and z['cherez'][2] == z['cherez_perebor']
        risunok(z, f'zadacha1-{i}.svg'); vse.append(z)
        print(i, n, 'узлов', len(z['dugi']), 'дуг | все', z['vse'], '| без', z['bez'][0], z['bez'][1],
              '| через', z['cherez'][0], z['cherez'][2], 'зачёркн.', z['cherez'][3],
              '| пересечений', z['per'], '| входы', ''.join(str(sum(1 for d in z['dugi'] if d[1]==u)) for u in z['uzly'][1:]), '| ловушки', ' '.join(z['lovushki']), '| порядок', z['poryadok'])
    json.dump(vse, open('zadachi1.json', 'w'), ensure_ascii=False, indent=1)
