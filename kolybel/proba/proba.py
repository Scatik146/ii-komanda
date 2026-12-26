#!/usr/bin/env python3
"""Проба базы знаний, шаг 1 (учитель 26.12.2026 11:01). Запуск из корня ii-komanda: python3 -I kolybel/proba/proba.py
Каждый вопрос задаётся снимку репозитория ДО ответа: иначе в журнале уже лежит разгадка.
Нужна полная история (git fetch --unshallow). Сеть не нужна, ничего не пишет."""
import io, json, math, re, subprocess, sys, tarfile
from collections import Counter
from functools import lru_cache
from pathlib import Path

PERVYE = 10                       # нашла = нужное место в первых десяти (назначено до запуска)
ZHURNAL, TABLICA = 'komanda/README.md', 'forto-prolog/sled-shagi.md'
RESHENIYA = 'kolybel/resheniya.pl'
SEJCHAS = 'b9754458'              # main 26.12 11:01, до пробы

# ---------- нижний слой: git и слова ----------
@lru_cache(1)
def derevo(snimok):
    """Все .md и .pl снимка одним архивом: быстрее, чем по файлу."""
    r = subprocess.run(['git', 'archive', '--format=tar', snimok], capture_output=True)
    if r.returncode: return {}
    with tarfile.open(fileobj=io.BytesIO(r.stdout)) as t:
        return {m.name: t.extractfile(m).read().decode('utf-8', 'replace') for m in t if m.isfile() and m.name.endswith(('.md', '.pl'))}

def fajl(snimok, put): return derevo(snimok).get(put, '')

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import iskat as I
osnovy = I.osnovy                 # слова те же, что в самой программе; с 26.12 12:00 - вместе с числами

# ---------- средний слой: записи дословно ----------
def razdel(t, nachalo):
    m = re.search(rf'^{re.escape(nachalo)}.*?(?=^## |\Z)', t, re.S | re.M)
    return m.group(0) if m else ''

def zapisi_zhurnala(snimok):
    """§ 4 журнала: запись - строка таблицы или пункт списка с датой, вместе с продолжением."""
    vyhod = []
    for s in razdel(fajl(snimok, ZHURNAL), '## 4.').split('\n'):
        if re.match(r'(\| *|- \**)\d\d\.\d\d', s): vyhod.append(s)
        elif s.strip() and vyhod and not re.match(r'[|#>]', s): vyhod[-1] += '\n' + s
    return [(ZHURNAL, z) for z in vyhod]

def zapisi_tablicy(snimok):
    return [(TABLICA, s) for s in fajl(snimok, TABLICA).split('\n') if re.match(r'\| Р\d+ ', s)]

def ukazatel(snimok): return zapisi_zhurnala(snimok) + zapisi_tablicy(snimok)

def vse_kuski(snimok, krome):
    """Обычный поиск: весь репозиторий, .md и .pl; кусок - строка таблицы, пункт или абзац."""
    puti = [p for p in sorted(derevo(snimok)) if not p.startswith('slovar/') and p not in krome]
    vyhod = []
    for p in puti:
        for a in re.split(r'\n\s*\n|\n(?=\||- |\d+\. )', fajl(snimok, p)):
            if a.strip(): vyhod.append((p, a))
    return vyhod

# ---------- поиск: одна и та же мера (BM25) для всех, разница только в том, где искать ----------
def vystroit(zapisi, vopros):
    meshki = [Counter(osnovy(z)) for _, z in zapisi]
    n = len(meshki); sred = sum(sum(m.values()) for m in meshki) / max(n, 1)
    bally = [0.0] * n
    for w in set(osnovy(vopros)):
        df = sum(1 for m in meshki if w in m)
        if not df: continue
        idf = math.log(1 + (n - df + .5) / (df + .5))
        for i, m in enumerate(meshki):
            if w in m: bally[i] += idf * m[w] * 2.2 / (m[w] + 1.2 * (.25 + .75 * sum(m.values()) / sred))
    return [zapisi[i] for i in sorted(range(n), key=lambda i: -bally[i]) if bally[i] > 0]

def so_svyazyami(poryadok, zapisi):
    """Связи берутся из самих слов записи («Уточняет Р76»), догадок нет: сосед встаёт сразу за найденным."""
    po_nomeru = {re.match(r'\| (Р\d+) ', z).group(1): (p, z) for p, z in zapisi if re.match(r'\| Р\d+ ', z)}
    vyhod, est = [], set()
    def polozhit(z):
        if z not in est: est.add(z); vyhod.append(z)
    for z in poryadok:
        polozhit(z)
        if len(vyhod) <= PERVYE:
            for r in re.findall(r'(?<![А-Яа-я])Р\d+', z[1]):
                if r in po_nomeru: polozhit(po_nomeru[r])
    return vyhod

def novaya(snimok, krome):
    """kolybel/iskat.py на том же снимке."""
    return I.ukazatel({p: t for p, t in derevo(snimok).items() if p not in krome})

def mesto(poryadok, mesta):
    for i, (p, z) in enumerate(poryadok, 1):
        if any(p.startswith(m) and re.search(r, z, re.S | re.M) for m, r in mesta): return i
    return 0

def grep_dva(snimok, vopros):
    """Контроль: те же два файла, строки, где есть хотя бы два слова вопроса, по порядку файла - так ищу руками."""
    q = set(osnovy(vopros))
    return [(p, s) for p in (ZHURNAL, TABLICA) for s in fajl(snimok, p).split('\n') if len(q & set(osnovy(s))) >= 2]

# ---------- resheniya.pl как есть: по теме и другому слову ----------
def sprosit_resheniya(tekst, vopros):
    if not tekst: return None
    slova = set(osnovy(vopros)); temy = set(re.findall(r'про\([^,]+, (\w+)\)', tekst))
    podhodit = lambda f: bool(set(osnovy(f.replace('_', ' ')))) and set(osnovy(f.replace('_', ' '))) <= slova
    nashli = {t for t in temy if podhodit(t)} | {t for s, t in re.findall(r"зовут\('([^']+)', (\w+)\)", tekst) if podhodit(s)}
    return {i for i, t in re.findall(r'про\(([^,]+), (\w+)\)', tekst) if t in nashli}

# ---------- верхний слой ----------
def itog_resheniya(otvet, fakty):
    if otvet is None: return 'базы не было'
    if not otvet: return '0'
    return f'{"да" if set(fakty) & otvet else "ЛОЖНОЕ 1"} ({len(otvet)})'

def pokaz(m, vsego): return f'**{m}**' if 0 < m <= PERVYE else (f'{m} из {vsego}' if m else 'нет')

def stroka(v):
    s, q = v['snimok'], v['vopros']
    krome = set()                 # условия у всех равные: ничего не исключаем (067, находка 5)
    kuski, uk = vse_kuski(s, krome), ukazatel(s)
    a, b = vystroit(kuski, q), vystroit(uk, q)
    c, d = so_svyazyami(b, uk), grep_dva(s, q)
    u = novaya(s, krome); e = [(x[0], x[2] + '\n' + x[3]) for x in I.iskat(u, q)]
    est = mesto(kuski, v['mesta']) > 0, mesto(uk, v['mesta']) > 0
    r = [mesto(x, v['mesta']) for x in (a, d, b, c, e)]
    return dict(v=v, est=est, r=r, n=[len(a), len(d), len(b), len(c), len(e)],
                togda=itog_resheniya(sprosit_resheniya(fajl(s, RESHENIYA), q), v['fakty']),
                teper=itog_resheniya(sprosit_resheniya(TEPER, q), v['fakty']),
                a3=[(p, z[:90]) for p, z in a[:3]], b3=[(p, z[:90]) for p, z in b[:3]])

def glavnoe():
    v = json.loads(Path(next((a for a in sys.argv[1:] if a.endswith('.json')), 'kolybel/proba/voprosy.json')).read_text('utf-8'))
    for x in v:
        if not fajl(x['snimok'], ZHURNAL): sys.exit(f'нет снимка {x["snimok"]}: git fetch --unshallow')
    global TEPER
    TEPER = fajl(SEJCHAS, RESHENIYA)
    t = [stroka(x) for x in v]
    print('| № | вопрос | есть в репозитории | есть в указателе | поиск по всему | поиск по двум файлам | указатель | со связями | iskat.py | resheniya.pl тогда | resheniya.pl сейчас |\n|' + '---|' * 11)
    for x in t:
        print(f"| {x['v']['n']} | {x['v']['tema']} | {'да' if x['est'][0] else 'нет'} | {'да' if x['est'][1] else 'нет'} | "
              + ' | '.join(pokaz(m, n) for m, n in zip(x['r'], x['n'])) + f" | {x['togda']} | {x['teper']} |")
    print('\nНашла в первых десяти:', dict(zip(['по всему', 'по двум файлам', 'указатель', 'со связями', 'iskat.py'], [sum(0 < x['r'][i] <= PERVYE for x in t) for i in range(5)])), 'из', len(t))
    print('Место есть: в репозитории', sum(x['est'][0] for x in t), ', в указателе', sum(x['est'][1] for x in t))
    print('Записей в указателе сейчас:', len(zapisi_zhurnala(SEJCHAS)), '+', len(zapisi_tablicy(SEJCHAS)))
    if '--podrobno' in sys.argv:
        for x in t: print(x['v']['n'], x['a3'], x['b3'], sep='\n  ')

if __name__ == '__main__': glavnoe()
