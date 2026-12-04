# Дерево выражения (по-фортовски: маленькие слова). Вес операции — число скобок вокруг неё.
import re, sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
PRI = {'+': 1, '-': 1, '*': 2, '/': 2}

def tokeny(s):
    return re.findall(r'\d+|[-+*/()]', s)

def operacii(t):
    # (номер токена, знак, вес скобок)
    g, out = 0, []
    for i, x in enumerate(t):
        if x == '(': g += 1
        elif x == ')': g -= 1
        elif x in PRI: out.append((i, x, g))
    return out

def poslednyaya(t, lo, hi):
    # последняя операция на отрезке: наименьший вес, затем + − раньше * /, затем самая правая
    while t[lo] == '(' and para(t, lo) == hi: lo, hi = lo + 1, hi - 1
    g, best = 0, None
    for i in range(lo, hi + 1):
        x = t[i]
        if x == '(': g += 1
        elif x == ')': g -= 1
        elif x in PRI and g == 0:
            if best is None or PRI[x] <= PRI[t[best]]: best = i
    return best, lo, hi

def para(t, i):
    g = 0
    for j in range(i, len(t)):
        g += t[j] == '('; g -= t[j] == ')'
        if g == 0: return j

def derevo(t, lo=0, hi=None):
    hi = len(t) - 1 if hi is None else hi
    k, lo, hi = poslednyaya(t, lo, hi)
    if k is None: return t[lo]
    return (t[k], derevo(t, lo, k - 1), derevo(t, k + 1, hi))

def algebr(d):
    # от нижнего левого листа вверх: левая ветка, знак, правая; скобки — только где нужны (учитель 22:23)
    if isinstance(d, str): return d
    c, l, r = d
    L, R = algebr(l), algebr(r)
    if not isinstance(l, str) and PRI[l[0]] < PRI[c]: L = f'({L})'
    if not isinstance(r, str) and PRI[r[0]] <= PRI[c]: R = f'({R})'
    return f'{L}{c}{R}'

def lcr(d):
    # учитель 22:25: восстанавливаем LCR — со скобками обязательно (каждое действие в скобках)
    return d if isinstance(d, str) else f'({lcr(d[1])} {d[0]} {lcr(d[2])})'

def polskaya(d):
    return d if isinstance(d, str) else f'{polskaya(d[1])} {polskaya(d[2])} {d[0]}'

IMENA = {'+': 'add', '-': 'sub', '*': 'mul', '/': 'div'}  # учитель 22:20: как в экселе, деление — div
RAZD = '; '  # учитель 22:21: как в русском Excel

def funkc(d):
    return d if isinstance(d, str) else f'{IMENA[d[0]]}({funkc(d[1])}{RAZD}{funkc(d[2])})'

def znach(d):
    if isinstance(d, str): return int(d)
    a, b = znach(d[1]), znach(d[2])
    return {'+': a + b, '-': a - b, '*': a * b, '/': a / b}[d[0]]

def po_polskoj(p):
    st = []
    for x in p.split():
        if x in PRI: b, a = st.pop(), st.pop(); st.append({'+': a + b, '-': a - b, '*': a * b, '/': a / b}[x])
        else: st.append(int(x))
    return st[0]

def poryadok(d, out):
    # порядок выполнения: сначала дети, потом сам узел (как в польской записи)
    if isinstance(d, str): return
    poryadok(d[1], out); poryadok(d[2], out); out.append(d)

def shkolnyj_poryadok(t):
    # учитель 20:55: веса скобок → порядок: больший вес раньше; при равном — * / раньше + −; затем слева направо
    return sorted(operacii(t), key=lambda o: (-o[2], -PRI[o[1]], o[0]))

def uzly_po_tokenam(t, lo=0, hi=None, out=None):
    # для рисунка: номер токена операции → её узел
    hi = len(t) - 1 if hi is None else hi; out = {} if out is None else out
    k, lo, hi = poslednyaya(t, lo, hi)
    if k is None: return out
    out[k] = derevo(t, lo, hi); uzly_po_tokenam(t, lo, k - 1, out); uzly_po_tokenam(t, k + 1, hi, out)
    return out

def svg_derevo(t, imya, nomera=True):
    d = derevo(t); nom = {i: n for n, (i, _, _) in enumerate(shkolnyj_poryadok(t), 1)}
    pos, x = {}, [0]
    def obhod(lo, hi, gl):
        k, lo, hi = poslednyaya(t, lo, hi)
        if k is None: pos[lo] = (x[0], gl); x[0] += 1; return lo
        a = obhod(lo, k - 1, gl + 1); pos[k] = (x[0], gl); x[0] += 1; b = obhod(k + 1, hi, gl + 1)
        reb.append((k, a)); reb.append((k, b)); return k
    reb = []; obhod(0, len(t) - 1, 0)
    W = 60 * x[0] + 40; H = 80 * (max(g for _, g in pos.values()) + 1) + 30
    xy = lambda i: (40 + pos[i][0] * 60, 40 + pos[i][1] * 80)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif">']
    from mesto import svobodno, kruzhok_kak_pryamoug
    seg = [xy(a) + xy(b) for a, b in reb]; zan = [kruzhok_kak_pryamoug(*xy(i), 20) for i in pos]
    for q in seg: o.append(f'<line x1="{q[0]}" y1="{q[1]}" x2="{q[2]}" y2="{q[3]}" stroke="#335" stroke-width="1.8"/>')
    for i in pos:
        xx, yy = xy(i); op = t[i] in PRI; zn = {'*': '×', '/': ':', '-': '−'}.get(t[i], t[i])
        rr = max(19, 7 * len(zn) + 4)  # число не шире кружка (учитель 22:19)
        o.append(f'<circle cx="{xx}" cy="{yy}" r="{rr}" fill="{"#e8f3ff" if op else "#fff"}" stroke="{"#06c" if op else "#2e9a6b"}" stroke-width="2.5"/>'
                 f'<text x="{xx}" y="{yy + 6}" text-anchor="middle" font-size="17">{zn}</text>')
        if op and nomera:
            for ddx, ddy in ((24,-16),(-32,-16),(24,24),(-32,24),(-6,-26),(28,4),(-36,4)):
                r = (xx+ddx-2, yy+ddy-12, xx+ddx+10, yy+ddy+2)
                if svobodno(r, seg, zan): break
            else: raise SystemExit(f'нет места для номера {nom[i]}')
            zan.append(r); o.append(f'<text x="{xx + ddx}" y="{yy + ddy}" font-size="13" fill="#a40">{nom[i]}</text>')
    o.append('</svg>'); open(imya, 'w').write('\n'.join(o))

def poryadok_polnoj(t):
    # номер действия: больший уровень скобок раньше, при равном — слева направо (учитель 22:31)
    nom, _ = nomera_skobok(t); ur = {}
    for i, x in enumerate(t):
        if x in PRI: ur[i] = nom[max(k for k in range(i) if t[k] == '(' and para(t, k) > i)]
    return {i: n for n, i in enumerate(sorted(ur, key=lambda i: (-ur[i], i)), 1)}

def svg_skobki(s, imya):
    # учитель 22:31–22:33: чем меньше номер — тем больше скобка; номер — в нижнем индексе скобки
    # (+N у открывающей, −N у закрывающей); над действием — номер в кружке
    t = tokeny(s); nom, _ = nomera_skobok(t); por = poryadok_polnoj(t)
    cv = ['#555', '#06c', '#2e9a6b', '#c60', '#a0a', '#b00', '#088']
    C = 72; x, o = 12, []
    for i, (tok, n) in enumerate(zip(t, nom)):
        zn = {'*': '×', '/': ':', '-': '−'}.get(tok, tok)
        if tok in '()':
            fs = max(22, 52 - 6 * n); base = C + 0.30 * fs; w = 0.36 * fs
            o.append(f'<text x="{x}" y="{base:.0f}" font-size="{fs}" fill="{cv[n % 7]}">{zn}</text>')
            ind = ('+' if tok == '(' else '−') + str(n)
            o.append(f'<text x="{x + w:.0f}" y="{base + 0.22 * fs + 6:.0f}" font-size="13" font-weight="bold" fill="{cv[n % 7]}">{ind}</text>')
            x += w + 20
        elif tok in PRI:
            cx = x + 12
            o.append(f'<circle cx="{cx}" cy="22" r="12" fill="#fff" stroke="#a40" stroke-width="2"/><text x="{cx}" y="27" text-anchor="middle" font-size="14" fill="#a40">{por[i]}</text>')
            o.append(f'<text x="{cx}" y="{C + 8}" text-anchor="middle" font-size="24">{zn}</text>'); x += 26
        else:
            o.append(f'<text x="{x + 2}" y="{C + 8}" font-size="24">{zn}</text>'); x += 14 * len(zn) + 6
    open(imya, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {x + 12:.0f} 130" font-family="sans-serif">' + ''.join(o) + '</svg>')

def nomera_skobok(t):
    # учитель 22:27: внешние скобки — уровень 0; «(» — +1, «)» — −1; из нуля приходим в ноль
    c, out = -1, []
    for x in t:
        if x == '(': c += 1; out.append(c)
        elif x == ')': out.append(c); c -= 1
        else: out.append(None)
    return out, c

def polnaya_zapis_ok(t):
    # каждое действие — в своих скобках: внутри каждой пары ровно одно действие на её уровне
    for i, x in enumerate(t):
        if x == '(':
            j = para(t, i); g, n = 0, 0
            for k in range(i + 1, j):
                g += t[k] == '('; g -= t[k] == ')'
                n += g == 0 and t[k] in PRI
            if n != 1: return False
    return t[0] == '(' and para(t, 0) == len(t) - 1

def s_nomerami(t):
    nom, _ = nomera_skobok(t)
    return ' '.join(f'{x}{n}' if n is not None else x for x, n in zip(t, nom))

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'polnaya':
    s = sys.argv[2]; t = tokeny(s); nom, kon = nomera_skobok(t)
    assert polnaya_zapis_ok(t), 'не каждое действие в своих скобках'
    assert nom[0] == 0 and nom[-1] == 0 and kon == -1, 'из нуля не пришли в ноль'
    d = derevo(t); p = polskaya(d); uz = uzly_po_tokenam(t)
    ur = {i: nom[i0] for i in uz for i0 in [max(k for k in range(i) if t[k] == '(' and para(t, k) > i)]}
    por = sorted(uz, key=lambda i: (-ur[i], i))
    print('выражение:', s); print('номера скобок:', s_nomerami(t))
    print('порядок:', ' ; '.join(f'{n}) {t[i]} (ур. {ur[i]}) = {str(znach(uz[i])).rstrip("0").rstrip(".")}' for n, i in enumerate(por, 1)))
    print('LCR по дереву:', lcr(d), '| совпадает' if lcr(d).replace(' ', '') == s.replace(' ', '') else '| НЕ СОВПАДАЕТ')
    print('польская:', p); print('функциональная:', funkc(d))
    v = (eval(s), po_polskoj(p), znach(d)); print('значение:', v); assert len(set(v)) == 1
    if len(sys.argv) > 3: svg_derevo(t, sys.argv[3], nomera=False)
    if len(sys.argv) > 4: svg_skobki(s, sys.argv[4])
    sys.exit()

if __name__ == '__main__':
    s = sys.argv[1]; t = tokeny(s); d = derevo(t); p = polskaya(d)
    print('выражение', s)
    print('веса:', ' '.join(f'{x}{g}' for _, x, g in operacii(t)))
    uz = uzly_po_tokenam(t)
    print('порядок действий:', ' ; '.join(f'{n}) {polskaya(uz[i][1]) if isinstance(uz[i][1], str) else "["+str(znach(uz[i][1])).rstrip("0").rstrip(".")+"]"} {x} {polskaya(uz[i][2]) if isinstance(uz[i][2], str) else "["+str(znach(uz[i][2])).rstrip("0").rstrip(".")+"]"} = {str(znach(uz[i])).rstrip("0").rstrip(".")} (вес {g})' for n, (i, x, g) in enumerate(shkolnyj_poryadok(t), 1)))
    assert shkolnyj_poryadok(t)[-1][0] == poslednyaya(t, 0, len(t) - 1)[0], 'последнее по порядку ≠ корень дерева'
    if len(sys.argv) > 2: svg_derevo(t, sys.argv[2])
    a = algebr(d); print('алгебраическая по дереву:', a, '| совпадает с исходной' if a == s.replace(' ', '') else '| ОТЛИЧАЕТСЯ — в исходной лишние скобки')
    print('LCR по дереву (для ученика):', lcr(d))
    print('последняя:', d[0], '| польская:', p); print('функциональная:', funkc(d))
    v = (eval(s.replace('−', '-')), po_polskoj(p), znach(d)); print('значение eval/польская/дерево:', v); assert len(set(v)) == 1

