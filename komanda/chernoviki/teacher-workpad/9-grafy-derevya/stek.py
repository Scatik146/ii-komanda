# Стек — стакан с пружинкой и платформой (учитель 22:38); раскадровка вычисления по польской записи
import sys
ZN = {'*': '×', '/': ':', '-': '−'}

def shagi(p):
    st, out = [], []
    for x in p.split():
        if x in '+-*/':
            b = st.pop(); a = st.pop(); r = {'+': a + b, '-': a - b, '*': a * b, '/': a // b}[x]
            st.append(r); out.append((x, list(st), f'{a} {ZN.get(x, x)} {b} = {r}', (a, b)))
        else:
            st.append(int(x)); out.append((x, list(st), 'кладём', None))
    return out

def stakan(x0, y0, stek, tok, podp, sn):
    W, H = 70, 150; o = []
    niz = y0 + H; n = len(stek)
    pruzh = max(14, 70 - 11 * n); plat = niz - pruzh
    # пружина
    pts = []
    for k in range(9):
        pts.append(f'{x0 + (14 if k % 2 else W - 14)},{niz - k * pruzh / 8:.1f}')
    o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#888" stroke-width="2"/>')
    o.append(f'<rect x="{x0 + 4}" y="{plat - 6:.0f}" width="{W - 8}" height="6" fill="#777"/>')
    for k, v in enumerate(stek):
        yy = plat - 6 - (k + 1) * 22; verh = k == n - 1
        o.append(f'<rect x="{x0 + 7}" y="{yy:.0f}" width="{W - 14}" height="20" rx="9" fill="{"#ffe08a" if verh else "#e8f3ff"}" stroke="#06c" stroke-width="1.5"/>'
                 f'<text x="{x0 + W / 2}" y="{yy + 15:.0f}" text-anchor="middle" font-size="14">{v}</text>')
    # стакан (открыт сверху)
    o.append(f'<path d="M{x0},{y0} L{x0},{niz} L{x0 + W},{niz} L{x0 + W},{y0}" fill="none" stroke="#335" stroke-width="2.5"/>')
    o.append(f'<text x="{x0 + W / 2}" y="{niz + 26}" text-anchor="middle" font-size="20" font-weight="bold" fill="{"#a40" if tok in "+-*/" else "#222"}">{ZN.get(tok, tok)}</text>')
    o.append(f'<text x="{x0 + W / 2}" y="{niz + 44}" text-anchor="middle" font-size="12" fill="#555">{podp}</text>')
    o.append(f'<text x="{x0 - 6}" y="{y0 - 6}" font-size="11" fill="#999">{sn}</text>')
    return o

def raskadrovka(p, imya, v_ryad=6):
    sh = shagi(p); o = []
    for i, (tok, st, podp, _) in enumerate(sh):
        r, c = divmod(i, v_ryad)
        o += stakan(20 + c * 115, 30 + r * 235, st, tok, podp, i + 1)
    ryadov = (len(sh) + v_ryad - 1) // v_ryad
    open(imya, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {20 + v_ryad * 115} {30 + ryadov * 235}" font-family="sans-serif">' + ''.join(o) + '</svg>')
    return sh

if __name__ == '__main__':
    sh = raskadrovka(sys.argv[1], sys.argv[2])
    print('шагов', len(sh), '| итог', sh[-1][1])
