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
