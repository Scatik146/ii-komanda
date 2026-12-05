# Данные урока 4 «Дерево выражения» для teacher-workpad (задание 049): выражения, ответы и шаги — из генераторов черновика.
# Выражения и ответы — razbory.md («Экран 4», задачи 4-1…4-4, одобрены 04.12 22:35); номера скобок, дерево, записи — derevo.py;
# стек — stek.py; формула ЕСЛИ+СРЗНАЧ — tablica_esli.py. Каждый ответ пересчитан трижды (дерево, польская, eval) и сверен с razbory.md.
# Запуск: python3 urok4_dannye.py <папка урока>   (по-фортовски: маленькие слова)
import sys, json, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from derevo import tokeny, derevo, polskaya, funkc, lcr, znach, po_polskoj, nomera_skobok, poryadok_polnoj, polnaya_zapis_ok, para, PRI
from stek import shagi as shagi_steka, ZN
import tablica_esli as TE

# razbory.md, «Экран 4»: выражение (ASCII), значение, польская и функциональная — как записаны там (знаки × : −)
VYRAZHENIYA = [
    ('((((7+5)*(12-4))/2)-(3*(6-(1+2))))', 39, '7 5 + 12 4 − × 2 : 3 6 1 2 + − × −',
     'sub(div(mul(add(7; 5); sub(12; 4)); 2); mul(3; sub(6; add(1; 2))))'),
    ('(((48/(2+6))*3)-(9-4))', 13, '48 2 6 + : 3 × 9 4 − −', 'sub(mul(div(48; add(2; 6)); 3); sub(9; 4))'),
    ('((20-(3+(2*(8-5))))-4)', 7, '20 3 2 8 5 − × + − 4 −', 'sub(sub(20; add(3; mul(2; sub(8; 5)))); 4)'),
    ('(((6+(18/(5-2)))*(7-(4-1)))/8)', 6, '6 18 5 2 − : + 7 4 1 − − × 8 :', 'div(mul(add(6; div(18; sub(5; 2))); sub(7; sub(4; 1))); 8)'),
    ('((90-((4*(25-(3+(15-7))))/7))+(6*2))', 94, '90 4 25 3 15 7 − + − × 7 : − 6 2 × +',
     'add(sub(90; div(mul(4; sub(25; add(3; sub(15; 7)))); 7)); mul(6; 2))')]

def zn(x):
    # знак как на доске: × : −
    return ZN.get(x, x)

def chislo(v):
    # 39.0 → 39 (деление в задачах нацело — проверено ниже)
    assert v == int(v), v
    return int(v)

def uzel(t, lo, hi):
    # узел дерева {z: номер токена, t: подпись, d: [левая, правая]}; лист — без d (как derevo() в derevo.py)
    from derevo import poslednyaya
    k, lo, hi = poslednyaya(t, lo, hi)
    if k is None: return {'z': lo, 't': t[lo]}
    return {'z': k, 't': zn(t[k]), 'd': [uzel(t, lo, k - 1), uzel(t, k + 1, hi)], 'v': chislo(znach(derevo(t, lo, hi)))}

def stek(p):
    # раскадровка стека (stek.py): [{tok, stek, podp}]
    return [{'tok': zn(x), 'stek': st, 'podp': pd} for x, st, pd, _ in shagi_steka(p)]

def vyrazhenie(s, nado, polsk_r, funkc_r):
    # всё для урока по одному выражению; ответы сверены с razbory.md и пересчитаны трижды
    t = tokeny(s); d = derevo(t); nom, kon = nomera_skobok(t); p = polskaya(d)
    assert polnaya_zapis_ok(t) and nom[0] == 0 and nom[-1] == 0 and kon == -1, s
    v = (eval(s), po_polskoj(p), znach(d)); assert len(set(v)) == 1 and chislo(v[0]) == nado, (s, v)
    pz = ' '.join(zn(x) for x in p.split())
    assert pz == polsk_r and funkc(d) == funkc_r and lcr(d).replace(' ', '') == s, s
    st = stek(p); assert st[-1]['stek'] == [nado], s
    return {'zapis': ''.join(zn(x) for x in t), 'tokeny': [zn(x) for x in t], 'nomera': nom,
            'poryadok': {str(i): n for i, n in poryadok_polnoj(t).items()}, 'derevo': uzel(t, 0, len(t) - 1),
            'polsk': pz, 'funkc': funkc_r, 'lcr': ''.join(zn(x) for x in lcr(d)), 'otvet': nado, 'stek': st}

def esli(u):
    # узел формулы ЕСЛИ+СРЗНАЧ (tablica_esli.py): {t, d}
    p, d = u
    return {'t': p.replace('>=', '≥')} if not d else {'t': p.replace('>=', '≥'), 'd': [esli(x) for x in d]}

def tablica():
    # пример таблицы (учитель 22:42): ячейки, формула, дерево, шаги вычисления — вывод tablica_esli.py
    log = []; r = TE.vychislit(TE.F, log)
    assert r == 'хорошо' and len(log) == 6
    return {'yachejki': TE.YACH, 'formula': '=' + TE.zapis(TE.F), 'derevo': esli(TE.F), 'shagi': log, 'otvet': r}

def slovo(imya_, chto, dannye):
    # слово JS: строка «имя: что делает», данные одной строкой, один return (учитель 04.12: «Сделать из них слова»);
    # дерево вложено глубоко — данные строкой JSON (stil-fort считает вложенность по скобкам «{»)
    return ('// %s: %s\nfunction %s() {\n  return JSON.parse(%s);\n}\n' % (imya_, chto, imya_, json.dumps(json.dumps(dannye, ensure_ascii=False), ensure_ascii=False)))

def slova(vv, tb):
    o = ['// Собрано программой ii-komanda komanda/chernoviki/teacher-workpad/9-grafy-derevya/urok4_dannye.py',
         '// из razbory.md («Экран 4»), derevo.py, stek.py, tablica_esli.py — руками не править.',
         '// tokeny — запись по знакам; nomera — номер скобки (null у числа и знака); poryadok — номер действия по номеру токена;',
         '// derevo — {z: номер токена, t, d: [левая, правая], v: значение}; stek — шаги стакана по польской записи.',
         slovo('primer', 'пример (razbory.md, Экран 4): ((((7+5)×(12−4)):2)−(3×(6−(1+2)))) = 39', vv[0])]
    o += [slovo('zadacha%d' % i, 'задача 4-%d (одобрены учителем 04.12 22:35)' % i, z) for i, z in enumerate(vv[1:], 1)]
    o.append(slovo('tablica', 'пример таблицы: ЕСЛИ + СРЗНАЧ (tablica_esli.py; учитель 22:42–22:44)', tb))
    o.append('window.DANNYE_URKA = { primer: primer(), zadachi: [%s], tablica: tablica() };\n' % ', '.join('zadacha%d()' % i for i in range(1, len(vv))))
    return '\n'.join(o)

if __name__ == '__main__':
    vv = [vyrazhenie(*x) for x in VYRAZHENIYA]; tb = tablica()
    assert [len(v['stek']) for v in vv][0] == 17   # razbory.md: 17 шагов стека примера, итог [39]
    open(os.path.join(sys.argv[1], 'dannye.js'), 'w').write(slova(vv, tb))
    print('ответы', [v['otvet'] for v in vv], '| шагов стека', [len(v['stek']) for v in vv], '| в стакане не больше', max(len(s['stek']) for v in vv for s in v['stek']), '| таблица:', tb['otvet'])
