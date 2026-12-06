# Данные контрольной «Графы и деревья» (урок 5, задание 049): 4 варианта × 4 задачи теми же генераторами, что уроки 1–4.
# Решения учителя 07.12: экран и печать; 4 задачи — по одной на урок; 4 варианта; 3 попытки, место первой ошибки.
# Задача 1 — пути «без X» (zadachi1.podobrat), 2 — волна в лабиринте 6×6 (volna), 3 — Дейкстра «через X», ненаправленный
# граф таблицей цен, как в ОГЭ (dejkstra), 4 — дерево выражения (derevo). Ответы не повторяют уроки; у Дейкстры нет равных
# минимумов (иначе таблица ученика может законно отличаться). Запуск: python3 kontrol_dannye.py <папка урока>
import sys, json, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zadachi1 as Z1, volna as V, dejkstra as D, derevo as T, urok4_dannye as U4
from puti import perebor

PAPKA = os.path.dirname(os.path.abspath(__file__))

# chitat: json из папки черновика
def chitat(f):
    return json.load(open(os.path.join(PAPKA, f)))

# ---------- задача 1: пути без X ----------
# zanyato1: ответы урока 1 (пример и задачи) — в контрольной их не повторяем
def zanyato1():
    z = {165, 15, 33}
    for q in chitat('zadachi1.json'): z |= {q['vse'], q['bez'][1], q['cherez'][2]}
    return z

# VIDY: по варианту — вопрос задачи 1 (пути) и задачи 3 (Дейкстра); учитель 07.12 01:31: «Вариант 1 и Вариант 3 - все обычное
# (он для слабых), вариант 2 - задача 2 [уточнено: 1] без Х задача три - обычная, вариант 4 - задача 1 с обязательным х задача 3 с обязательным х»
VIDY = [('vse', 'vse'), ('bez', 'vse'), ('vse', 'vse'), ('cherez', 'cherez')]

# vopros_putej: [x, ответ] сети z по виду вопроса (cherez — счёт сверен с перебором в zadachi1)
def vopros_putej(z, vid):
    vse = {'vse': [None, z['vse']], 'bez': z['bez'], 'cherez': [z['cherez'][0], z['cherez'][2]]}
    return vse[vid]

# DIAPAZON: ответ задачи 1 по виду вопроса (урок 1: обычный 62–165, без и через — 12–69)
DIAPAZON = {'vse': (40, 130), 'bez': (15, 70), 'cherez': (15, 70)}

# puti: сеть варианта i с вопросом vid; ответ в DIAPAZON и не из zan
def puti(i, zan, vid):
    for seed in range(300 + 40 * i, 300 + 40 * i + 400):
        z = Z1.podobrat(13, seed, zan, 20, 99)
        est = bool(z) and z['cherez'][2] == z['cherez_perebor'] and DIAPAZON[vid][0] <= vopros_putej(z, vid)[1] <= DIAPAZON[vid][1] and vopros_putej(z, vid)[1] not in zan
        if est: break
    assert est, ('нет сети', i)
    x, otv = vopros_putej(z, vid); zan |= {otv}
    return dict(uzly=z['uzly'], dugi=z['dugi'], xy={u: list(v) for u, v in z['xy'].items()},
                vopros=dict(vid=vid, x=x) if x else dict(vid=vid), otvet=otv)

# ---------- задача 2: волна в лабиринте ----------
# labirint: лабиринт 6×6 варианта i: один сундук в 9–10 шагах, комната сундука не из zan
def labirint(i, start, zan):
    est = False
    for seed in range(1, 6000):
        r = random.Random(9000 + 100 * i + seed)
        reb = V.dobavit_petli(6, V.ostov(6, r), 5, r); ch, v = V.volna(6, reb, start)
        m = max(ch.values()); far = [k for k in ch if ch[k] == m]
        est = len(far) == 1 and 9 <= m <= 10 and V.imya(far[0]) not in zan
        if est: break
    assert est, ('нет лабиринта', i)
    assert V.proverka(6, reb, start) == ch
    zan |= {V.imya(far[0])}
    return dict(vid='labirint', n=6, rebra=[sorted(e) for e in reb], start=V.imya(start),
                ch={V.imya(k): d for k, d in ch.items()}, sunduk=V.imya(far[0]), shagov=m)

# ---------- задача 3: Дейкстра через X ----------
# obnovit: строка от вершины u — накопленная + цена ребра, если меньше (способ учителя)
def obnovit(ves, zn, f, u):
    for v in D.B:
        w = ves.get((u, v))
        if v not in f and w is not None and (v not in zn or zn[u] + w < zn[v]): zn[v] = zn[u] + w

# minimum: [вершина, одна ли] — минимум строки до цели c (через x: в З раньше x не идём)
def minimum(zn, f, c, x):
    kand = [v for v in D.B if v not in f and v in zn and not (c == x and v == 'З')]
    m = min(zn[v] for v in kand)
    return [min(kand, key=lambda v: (zn[v], v)), sum(1 for v in kand if zn[v] == m) == 1]

# odni_minimumy: в каждой строке таблицы учителя «через x» минимум один (повтор цикла tablica_uchitelya)
def odni_minimumy(ves, x):
    zn, f, odin = {'А': 0}, ['А'], True
    for c in ([x, 'З'] if x else ['З']):
        zn = {v: zn[v] for v in f} if c == 'З' and x else zn
        while f[-1] != c and odin:
            obnovit(ves, zn, f, f[-1]); v, odin = minimum(zn, f, c, x); f.append(v)
    return odin

# bez_nichej: равных минимумов нет и ответ есть
def bez_nichej(ves, x):
    return D.tablica_uchitelya(ves, 'А', 'З', x)[1] is not None and odni_minimumy(ves, x)

# vopros_dejkstry: [[x, ответ], …] графа: обычный — один (x = None), через X — подходящие X из dejkstra.varianty
def vopros_dejkstry(ves, z, vid):
    return [[None, z['dlina']]] if vid == 'vse' else [list(c) for c in D.varianty(ves, z['dlina'])[1]]

# dejkstra: ненаправленный граф варианта i с вопросом vid; ответ не из zan; через X — без равных минимумов
# (обычный: ничьи почти всегда — 0 из 33 000 графов; проверка берёт вершину, которую обвёл ученик — proverka.js kakObvel)
def dejkstra(i, zan, vid):
    for seed in range(7000 + 300 * i, 7000 + 300 * i + 300):
        z = D.podobrat(seed, False, zan)
        if not z: continue
        ves = {(k[0], k[1]): w for k, w in z['ves'].items()}
        cz = [c for c in vopros_dejkstry(ves, z, vid) if c[1] not in zan and (vid == 'vse' or bez_nichej(ves, c[0]))]
        if cz: break
    assert cz, ('нет графа', i)
    x, otv = cz[0]; zan |= {z['dlina'], otv}
    stroki = D.tablica_uchitelya(ves, 'А', 'З', x)[0]
    return dict(uzly=D.B, xy={u: list(D.XY[u]) for u in D.B}, ves={k: w for k, w in z['ves'].items() if D.B.index(k[0]) < D.B.index(k[1])},
                napravlen=False, start='А', cel='З', vid='tablica', vopros=dict(vid=vid, x=x) if x else dict(vid=vid), otvet=otv, strok=len(stroki))

# zanyato3: ответы урока 3 — в контрольной их не повторяем
def zanyato3():
    z = {13, 16, 19}
    for q in chitat('zadachi3.json'): z |= {q['dlina'], q['bez'][1], q['cherez'][1]}
    return z

# ---------- задача 4: дерево выражения ----------
VYRAZHENIYA = ['(((9-3)*(4+2))-(20/(7-2)))', '((5+(36/(11-2)))*(8-(2+3)))',
               '(((14-6)/2)+((3*5)-(10-4)))', '((72/((5-1)*3))+(4*(9-7)))']

# derevo: выражение в формате урока 4 (urok4_dannye.vyrazhenie: номера скобок, порядок действий, дерево, записи, стек);
# значение проверено трижды (eval, польская, дерево) там же
def derevo(s):
    t = T.tokeny(s); d = T.derevo(t)
    pz = ' '.join(U4.zn(x) for x in T.polskaya(d).split())
    return U4.vyrazhenie(s, int(eval(s)), pz, T.funkc(d))

# ---------- сборка ----------
# varianty: 4 варианта по 4 задачи
def varianty():
    z1, z2, z3 = zanyato1(), {'Д3', 8} | {q['shagov'] for q in chitat('zadachi2.json')} | {q['sunduk'] for q in chitat('zadachi2.json')}, set()   # Дейкстра: ответы не повторяют только другие варианты (07.12: с уроком 3 за 300 попыток не нашлось)
    starty = [14, 21, 15, 20]   # как в уроке: старт не в углу, сундук в 9–10 шагах
    return [dict(puti=puti(i, z1, VIDY[i][0]), volna=labirint(i, starty[i], z2), dejkstra=dejkstra(i, z3, VIDY[i][1]), derevo=derevo(VYRAZHENIYA[i]))
            for i in range(4)]

# slovo_varianta: слово JS варианта i
def slovo_varianta(i, v):
    return '// variant%d: вариант %d\nfunction variant%d() {\n  return JSON.parse(%s);\n}\n' % (i, i, i, json.dumps(json.dumps(v, ensure_ascii=False), ensure_ascii=False))

# slova: текст dannye.js
def slova(vv):
    o = ['// Собрано программой ii-komanda komanda/chernoviki/teacher-workpad/9-grafy-derevya/kontrol_dannye.py — руками не править.',
         '// Варианты контрольной: puti — сеть и вопрос «без X»; volna — лабиринт 6×6; dejkstra — граф «через X»; derevo — выражение.']
    o += [slovo_varianta(i, v) for i, v in enumerate(vv, 1)]
    o.append('window.DANNYE_URKA = { varianty: [%s] };\n' % ', '.join('variant%d()' % i for i in range(1, 5)))
    return '\n'.join(o)

if __name__ == '__main__':
    vv = varianty()
    open(os.path.join(sys.argv[1], 'dannye.js'), 'w').write(slova(vv))
    for i, v in enumerate(vv, 1):
        print('вариант', i, '| пути', v['puti']['vopros'], v['puti']['otvet'], '| волна', v['volna']['start'], '→', v['volna']['sunduk'],
              v['volna']['shagov'], '| Дейкстра', v['dejkstra']['vopros'], v['dejkstra']['otvet'], 'строк', v['dejkstra']['strok'],
              '| дерево', v['derevo']['otvet'], v['derevo']['polsk'])
