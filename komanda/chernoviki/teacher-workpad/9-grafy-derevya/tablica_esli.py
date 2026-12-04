# Функциональная запись в электронной таблице: дерево формулы и вычисление (учитель 22:42)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mesto import svobodno

YACH = {'B2': 5, 'C2': 4, 'D2': 3}
# узел: (подпись, [дети]); лист — (подпись, [])
SR = ('СРЗНАЧ(B2:D2)', [])
F = ('ЕСЛИ', [('>=', [SR, ('4,5', [])]), ('"отлично"', []),
              ('ЕСЛИ', [('>=', [SR, ('3,5', [])]), ('"хорошо"', []), ('"надо подтянуть"', [])])])

def zapis(u):
    p, d = u
    if not d: return p
    if p == '>=': return f'{zapis(d[0])}>={zapis(d[1])}'
    return f'{p}(' + '; '.join(zapis(x) for x in d) + ')'

def vychislit(u, log):
    p, d = u
    if p.startswith('СРЗНАЧ'):
        v = sum(YACH.values()) / len(YACH); log.append(f'СРЗНАЧ(B2:D2) = ({" + ".join(map(str, YACH.values()))}) / {len(YACH)} = {v:g}'); return v
    if p == '>=':
        a, b = vychislit(d[0], log), float(d[1][0].replace(',', '.')); r = a >= b
        log.append(f'{a:g} >= {d[1][0]} → {"ИСТИНА" if r else "ЛОЖЬ"}'); return r
    if p == 'ЕСЛИ':
        u_ = vychislit(d[0], log)
        if u_: log.append(f'ЕСЛИ: условие ИСТИНА → берём 2-ю ветку'); return vychislit(d[1], log)
        log.append(f'ЕСЛИ: условие ЛОЖЬ → берём 3-ю ветку'); return vychislit(d[2], log)
    return p.strip('"')

def svg(u, imya):
    pos, x = {}, [0]
    def obhod(u, gl, put):
        p, d = u
        if not d: pos[put] = (x[0], gl, p); x[0] += 1; return
        for k, c in enumerate(d): obhod(c, gl + 1, put + (k,))
        xs = [pos[put + (k,)][0] for k in range(len(d))]; pos[put] = ((xs[0] + xs[-1]) / 2, gl, p)
    obhod(u, 0, ())
    W = 200 * x[0] + 40; H = 90 * (max(g for _, g, _ in pos.values()) + 1) + 30
    xy = lambda k: (110 + pos[k][0] * 200, 40 + pos[k][1] * 90)
    seg = [xy(k[:-1]) + xy(k) for k in pos if k]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif">']
    o += [f'<line x1="{a:.0f}" y1="{b:.0f}" x2="{c:.0f}" y2="{d:.0f}" stroke="#335" stroke-width="1.8"/>' for a, b, c, d in seg]
    for k, (_, _, p) in pos.items():
        xx, yy = xy(k); w = 10 * len(p) + 22; fn = p in ('ЕСЛИ', '>=')
        o.append(f'<rect x="{xx - w / 2:.0f}" y="{yy - 15}" width="{w}" height="30" rx="8" fill="{"#e8f3ff" if fn else "#fff"}" stroke="{"#06c" if fn else "#2e9a6b"}" stroke-width="2"/>'
                 f'<text x="{xx:.0f}" y="{yy + 5}" text-anchor="middle" font-size="15">{p.replace(">=", "≥")}</text>')
    o.append('</svg>'); open(imya, 'w').write('\n'.join(o))

if __name__ == '__main__':
    print('формула: =' + zapis(F)); print('ячейки:', YACH)
    log = []; r = vychislit(F, log)
    for n, s in enumerate(log, 1): print(f'{n}) {s}')
    print('ответ в ячейке:', r); svg(F, 'esli-derevo.svg')

def derevo_reshenij(imya, sred):
    # учитель 22:43: дерево решений для формулы — чтобы идти по нему; путь для примера выделен
    U = {'s': (330, 40, 'Среднее B2:D2 = ?'), 'q1': (330, 130, 'Среднее ≥ 4,5?'), 'l1': (130, 240, '"отлично"'),
         'q2': (500, 240, 'Среднее ≥ 3,5?'), 'l2': (360, 350, '"хорошо"'), 'l3': (640, 350, '"надо подтянуть"')}
    R = [('s', 'q1', ''), ('q1', 'l1', 'да'), ('q1', 'q2', 'нет'), ('q2', 'l2', 'да'), ('q2', 'l3', 'нет')]
    put = {'s', 'q1'}; cur = 'q1'
    for a, b in (('q1', ('l1' if sred >= 4.5 else 'q2')),):
        put.add(b); cur = b
    if cur == 'q2': put.add('l2' if sred >= 3.5 else 'l3')
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 390" font-family="sans-serif">']
    for a, b, t in R:
        (x1, y1, _), (x2, y2, _) = U[a], U[b]; na = a in put and b in put
        o.append(f'<line x1="{x1}" y1="{y1 + 16}" x2="{x2}" y2="{y2 - 16}" stroke="{"#d60" if na else "#335"}" stroke-width="{4 if na else 1.8}"/>')
    for a, b, t in R:
        if not t: continue
        (x1, y1, _), (x2, y2, _) = U[a], U[b]; mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx = -34 if x2 < x1 else 14
        o.append(f'<text x="{mx + dx:.0f}" y="{my:.0f}" font-size="15" font-weight="bold" fill="{"#2e9a6b" if t == "да" else "#b00"}">{t}</text>')
    for k, (x, y, p) in U.items():
        w = 10 * len(p) + 24; vopr = k.startswith('q'); na = k in put
        if k == 's': p = f'Среднее B2:D2 = {sred:g}'; w = 10 * len(p) + 24
        o.append(f'<rect x="{x - w / 2:.0f}" y="{y - 16}" width="{w}" height="32" rx="{4 if vopr else 14}" fill="{"#fff3d6" if na else "#fff"}" stroke="{"#d60" if na else ("#06c" if vopr else "#2e9a6b")}" stroke-width="{3 if na else 2}"/>'
                 f'<text x="{x}" y="{y + 5}" text-anchor="middle" font-size="15">{p}</text>')
    o.append('</svg>'); open(imya, 'w').write('\n'.join(o))
    return sorted(put)

if __name__ == '__main__':
    print('путь по дереву решений:', derevo_reshenij('esli-reshenie.svg', sum(YACH.values()) / len(YACH)))
