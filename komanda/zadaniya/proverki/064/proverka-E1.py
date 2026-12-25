#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Проверка исправлений, часть E1 («Логика», ч. 2: шаг Е и Д.1).

Только читает E1.md, spravka/E-pravila.md и spravka/D-vremya.md из своей папки.
Ничего не записывает, из папки не выходит, в сеть не ходит.

  1. Листок Е.8: 46 строк, номера подряд, порядок и размер групп - как у правил Е.2-Е.7,
     каждая строка листка совпадает с эпиграфом своего правила, строки не повторяются.
  2. Синхронность E1.md с главой: 46 эпиграфов и заголовки «стало» совпадают
     с spravka/E-pravila.md. Выписывает, у каких правил заголовок изменился.
  3. Таблицы изменённых правил: вектор, посчитанный по формуле правила из текста,
     сверен с вектором или таблицей, напечатанными в том же правиле.
  4. Д.1: «Будильник» и «Два обещания» - по частям и по вариантам.
  5. Д.1: фраза «счёт по частям не врёт, он недоговаривает» - на всех фразах из p, НЕ, И, ИЛИ.

Запуск:  python3 proverka-E1.py
"""

import random
import re
import sys
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULTS = []


def ok(msg):
    RESULTS.append(True)
    print('  ок    ' + msg)


def bad(msg):
    RESULTS.append(False)
    print('  СБОЙ  ' + msg)


NOTES = []


def note(msg):
    """Расхождение не в книге, а в самом E1.md (собран программой сравнения)."""
    NOTES.append(msg)
    print('  заметка ' + msg)


def check(cond, msg):
    (ok if cond else bad)(msg)
    return cond


def read_lines(name):
    return (ROOT / name).read_text(encoding='utf-8').split('\n')


def num(s):
    """Минус в книге - U+2212; для счёта нужен обычный."""
    return s.replace('−', '-')


# ---------------------------------------------------------------- триты

TRITS = (-1, 0, 1)
PAIR = (-1, 1)


def NE(x):
    return -x


def I(x, y):
    return min(x, y)


def ILI(x, y):
    return max(x, y)


def vorota(x):
    return 1 if x == 1 else -1


def vozmozhno(x):
    return NE(vorota(NE(x)))


def ne_znayu(x):
    return I(NE(vorota(x)), NE(vorota(NE(x))))


def osnovanie(x, b):
    return ILI(I(x, b), I(NE(b), 0))


def est_li(n, p):
    return ILI(n, I(NE(p), 0))


def oba_tochno(a, b):
    return I(vorota(a), vorota(b))


def khot_odno_tochno(a, b):
    return ILI(vorota(a), vorota(b))


def vector(fn, dom1, dom2=None):
    """Строка за строкой - как в книге."""
    if dom2 is None:
        return tuple(fn(x) for x in dom1)
    return tuple(fn(x, y) for x in dom1 for y in dom2)


TOK = {'-1': -1, '0': 0, '1': 1, 'отсутствует': None}


def fmt(v):
    return '(' + ', '.join('отсутствует' if t is None else str(t).replace('-', '−') for t in v) + ')'


def parse_vectors(text):
    """Все скобки вида (0, 0, −1, ...): не меньше трёх тритов или «отсутствует».
    Скобки из двух аргументов - вроде согласие(1, −1) - не трогаем."""
    out = []
    for m in re.finditer(r'\(([^()]+)\)', num(text)):
        parts = [p.strip() for p in m.group(1).split(',')]
        if len(parts) >= 3 and all(p in TOK for p in parts):
            out.append(tuple(TOK[p] for p in parts))
    return out


def parse_numeric_tables(lines, a, b):
    """Таблицы Markdown в строках a..b, у которых в шапке и строках стоят триты:
    [(столбцы, [клетки строки, ...])]."""
    tables, cur = [], None
    for i in range(a, b):
        ln = lines[i].strip()
        if not ln.startswith('|'):
            cur = None
            continue
        if set(ln) <= set('|-: '):
            continue
        if cur is None:
            cur = []
            tables.append(cur)
        cur.append([c.strip() for c in ln.strip('|').split('|')])
    out = []
    for t in tables:
        if len(t[0]) < 2 or not all(re.search(r'\((−1|0|1)\)$', c) for c in t[0][1:]):
            continue
        rows = [[int(num(c)) for c in r[1:]] for r in t[1:] if all(c in ('−1', '0', '1') for c in r[1:])]
        out.append(([int(num(re.search(r'\((−1|0|1)\)$', c).group(1))) for c in t[0][1:]], rows))
    return out


# ---------------------------------------------------------------- глава Е

SEC_RE = re.compile(r'^## (Е\.(\d+))\. (.*)$')
RULE_RE = re.compile(r'^\*\*Правило (\d+)\. (.+)\*\*$')


def parse_pravila(lines):
    secs = []
    for i, ln in enumerate(lines):
        m = SEC_RE.match(ln)
        if m:
            secs.append({'name': m.group(1), 'num': int(m.group(2)), 'title': m.group(3), 'start': i, 'bq': []})
    for k, sec in enumerate(secs):
        sec['end'] = secs[k + 1]['start'] if k + 1 < len(secs) else len(lines)

    rules = []
    for sec in secs:
        if not 2 <= sec['num'] <= 7:
            continue
        mine = []
        for i in range(sec['start'], sec['end']):
            m = RULE_RE.match(lines[i])
            if m:
                mine.append({'sec': sec['name'], 'num': int(m.group(1)), 'title': m.group(2), 'line': i + 1})
            elif lines[i].startswith('>'):
                sec['bq'].append(i + 1)
        for r in mine:
            j = r['line'] - 2                      # строка над заголовком
            while not lines[j].strip():
                j -= 1
            r['epi_line'] = j + 1 if lines[j].startswith('>') else None
            r['epi'] = lines[j][1:].strip() if lines[j].startswith('>') else None
        for k, r in enumerate(mine):
            stop = mine[k + 1]['epi_line'] - 1 if k + 1 < len(mine) else sec['end']
            e = r['line']
            while e < stop and lines[e] != '---' and not lines[e].startswith('## '):
                e += 1
            r['span'] = (r['line'], e)             # текст правила, без строки заголовка
            r['text'] = '\n'.join(lines[r['line']:e])
        rules.extend(mine)
    return secs, rules


def parse_sheet(lines, sec):
    rows, group = [], None
    for i in range(sec['start'], sec['end']):
        ln = lines[i]
        if ln.startswith('*Источники'):
            break
        mb = re.match(r'^\*\*(.+)\*\*$', ln)
        if mb:
            group = mb.group(1)
            continue
        m = re.match(r'^(\d+)\. (.+)$', ln)
        if m:
            rows.append({'n': int(m.group(1)), 'text': m.group(2), 'group': group, 'line': i + 1})
    return rows


# ---------------------------------------------------------------- E1.md

def parse_e1(lines):
    places, cur, state, sec = [], None, None, None
    for raw in lines:
        ln = raw.strip()
        ms = re.match(r'^### ([ДЕ]\.\d+)\.', ln)
        if ms:
            sec = ms.group(1)
        m = re.match(r'^\*\*Место (\d+)\*\*\s*\((.+?), строка (\d+)\)', ln)
        if m:
            cur = {'n': int(m.group(1)), 'sec': sec, 'file': m.group(2), 'line': int(m.group(3)),
                   'bylo': [], 'stalo': [], 'same': []}
            places.append(cur)
            state = None
            continue
        if cur is None:
            continue
        if ln == 'Было:':
            state = 'bylo'
            continue
        if ln == 'Стало:':
            state = 'stalo'
            continue
        mi = re.match(r'^- (было|стало): (.*)$', ln)
        if mi:
            cur['bylo' if mi.group(1) == 'было' else 'stalo'].append(mi.group(2))
            continue
        if ln.startswith('Правило под эпиграфом (не менялось):'):
            cur['same'].append(ln)
            continue
        if state and ln:
            cur[state].append(ln)
    return places


def rule_in(text):
    m = re.search(r'\*\*Правило (\d+)\. (.+?)\*\*', text)
    return (int(m.group(1)), m.group(2)) if m else None


def epi_in(text):
    m = re.match(r'^> (.+)$', text)
    return m.group(1).strip() if m else None


def collect_records(places):
    """По местам E1.md: одна запись на правило. Эпиграф у правила один - он и открывает запись
    (у Е.5.7 эпиграф и новый заголовок разнесены по местам 34 и 35)."""
    recs, cur = [], None
    for p in places:
        if not p['file'].startswith('E-pravila') or not (p['sec'] or '').startswith('Е.'):
            continue
        entries = [(k, t) for k in ('same', 'stalo', 'bylo') for t in p[k]]
        if not any(rule_in(t) or epi_in(t) for _, t in entries):
            continue
        if cur is None or any(epi_in(t) for _, t in entries):
            cur = {'sec': p['sec'], 'num': None, 'places': [], 'lines': []}
            recs.append(cur)
        cur['places'].append(p['n'])
        rec_lines = cur['lines']
        rec_lines.append(p['line'])
        for k, t in entries:
            ri, ep = rule_in(t), epi_in(t)
            if ep:
                cur['epi'], cur['epi_place'] = ep, p['n']
            if ri:
                cur['num'] = ri[0]
                if k == 'same':
                    cur['same'], cur['labeled_same'] = ri[1], p['n']
                else:
                    cur[k] = ri[1]
    return recs


# ---------------------------------------------------------------- счёт по частям и по вариантам

def ev(f, v):
    """Фраза - вложенные кортежи: ('v', имя), ('not', a), ('and', a, b), ('or', a, b), ('c', трит)."""
    k = f[0]
    if k == 'v':
        return v[f[1]]
    if k == 'c':
        return f[1]
    if k == 'not':
        return NE(ev(f[1], v))
    if k == 'and':
        return I(ev(f[1], v), ev(f[2], v))
    if k == 'or':
        return ILI(ev(f[1], v), ev(f[2], v))
    raise ValueError(k)


def po_chastyam(f, unknown):
    """Счёт по частям: про каждую неизвестную часть не знаем ничего - 0; считаем снизу вверх."""
    return ev(f, {u: 0 for u in unknown})


def po_variantam(f, unknown, allowed=None):
    """Перебор вариантов целиком: в каждом варианте всё решено (1 или −1), потом сверка:
    во всех 1 - значит 1; во всех −1 - значит −1; варианты расходятся - 0."""
    table = []
    for signs in product((1, -1), repeat=len(unknown)):
        v = dict(zip(unknown, signs))
        if allowed is None or allowed(v):
            table.append((v, ev(f, v)))
    outs = [o for _, o in table]
    if outs and all(o == 1 for o in outs):
        return 1, table
    if outs and all(o == -1 for o in outs):
        return -1, table
    return 0, table


def variables(f):
    if f[0] == 'v':
        yield f[1]
    elif f[0] == 'not':
        yield from variables(f[1])
    else:
        yield from variables(f[1])
        yield from variables(f[2])


def both_ways(f):
    unknown = sorted(set(variables(f)))
    return po_chastyam(f, unknown), po_variantam(f, unknown)[0]


def with_and_without_not(f):
    """Есть ли неизвестное, которое входит и с НЕ, и без."""
    par, stack = {}, [(f, False)]
    while stack:
        x, n = stack.pop()
        if x[0] == 'v':
            par.setdefault(x[1], set()).add(n)
        elif x[0] == 'not':
            stack.append((x[1], not n))
        else:
            stack.extend(((x[1], n), (x[2], n)))
    return any(len(v) > 1 for v in par.values())


def gen_phrases(names, maxdepth):
    """Все фразы из переменных, НЕ, И, ИЛИ глубиной не больше maxdepth, каждая по одному разу."""
    by_depth = [[(('v', nm), 0) for nm in names]]
    for d in range(1, maxdepth + 1):
        new = [(('not', f), d) for f, _ in by_depth[d - 1]]
        operands = [x for lvl in by_depth[:-1] for x in lvl] + by_depth[d - 1]
        for a, ad in operands:
            for b, bd in operands:
                if ad == d - 1 or bd == d - 1:
                    new.append((('and', a, b), d))
                    new.append((('or', a, b), d))
        by_depth.append(new)
    return [f for lvl in by_depth for f, _ in lvl], [len(lvl) for lvl in by_depth]


def to_str(f):
    k = f[0]
    if k == 'v':
        return f[1]
    def part(x):
        g = to_str(x)
        return g if len(g) == 1 else '(' + g + ')'
    if k == 'not':
        return '¬' + part(f[1])
    return f'{part(f[1])} {"∧" if k == "and" else "∨"} {part(f[2])}'


# ---------------------------------------------------------------- разделы отчёта

def report_sheet(pr, secs, rules):
    print('1. Листок Е.8 против правил Е.2-Е.7')
    want = {'Е.2': 10, 'Е.3': 13, 'Е.4': 3, 'Е.5': 7, 'Е.6': 11, 'Е.7': 2}
    got = {}
    for r in rules:
        got[r['sec']] = got.get(r['sec'], 0) + 1
    check(got == want, 'правил по подразделам: ' + ', '.join(f'{k} - {v}' for k, v in got.items()))
    check(len(rules) == 46, f'всего правил Е.2-Е.7: {len(rules)}')
    check(all(r['epi'] is not None for r in rules), 'у каждого правила над заголовком стоит эпиграф (строка «>»)')
    bq = sum(len(s['bq']) for s in secs if s['name'] in want)
    check(bq == 46 and sorted(sum((s['bq'] for s in secs if s['name'] in want), [])) == sorted(r['epi_line'] for r in rules),
          f'строк «>» в Е.2-Е.7: {bq} - по одной на правило, лишних нет')
    check(all([r['num'] for r in rules if r['sec'] == s] == list(range(1, want[s] + 1)) for s in want),
          'номера правил внутри каждого подраздела идут подряд')

    sheet = parse_sheet(pr, {s['name']: s for s in secs}['Е.8'])
    check(len(sheet) == 46, f'строк листка: {len(sheet)}')
    check([r['n'] for r in sheet] == list(range(1, 47)), 'номера листка: 1..46 подряд')
    groups = []
    for r in sheet:
        if not groups or groups[-1][0] != r['group']:
            groups.append([r['group'], 0])
        groups[-1][1] += 1
    check([n for _, n in groups] == list(want.values()),
          'размер групп листка: ' + ', '.join(f'«{g}» - {n}' for g, n in groups))
    check([g for g, _ in groups] == [{s['name']: s for s in secs}[k]['title'] for k in want],
          'группы листка идут в том же порядке и с теми же названиями, что подразделы')
    check(len({r['text'] for r in sheet}) == 46, 'строки листка не повторяются')

    mism = []
    for r, sh in zip(rules, sheet):
        if r['epi'] != sh['text']:
            mism.append((r, sh))
    for r, sh in mism:
        print(f'    РАСХОЖДЕНИЕ № {sh["n"]}: {r["sec"]}.{r["num"]}, эпиграф в строке {r["epi_line"]}, листок в строке {sh["line"]}')
        print('      эпиграф: ' + str(r['epi']))
        print('      листок:  ' + sh['text'])
    check(not mism, f'строка листка совпадает с эпиграфом своего правила: {46 - len(mism)} из 46')

    lens = [len(r['text']) for r in sheet]
    print(f'  длина строк листка без номера: от {min(lens)} до {max(lens)} знаков, всего {sum(lens)}; '
          f'длиннее 70 знаков - {sum(l > 70 for l in lens)} из {len(lens)}')
    print(f'  строк листка, начинающихся с «Если»: {sum(r["text"].startswith("Если ") for r in sheet)} из {len(sheet)}')
    sec8 = {s['name']: s for s in secs}['Е.8']
    tail = '\n'.join(pr[sec8['start']:sec8['end']])
    check('70 знаков' not in tail, 'в Е.8 больше нет обещания «каждая строка не длиннее 70 знаков»')
    check('строки не повторяются' in tail, 'в Е.8 написано «строки не повторяются»')
    table_part = tail.split('на каких правилах стоит')[1].split('Слов - десять')[0]
    nums = sorted({int(x) for x in re.findall(r'\d+', table_part.split('\n', 1)[1])})
    check(nums == list(range(1, 47)), 'в таблице «на каких правилах стоит» упомянуты все 46 номеров, лишних нет')
    intro = [ln for ln in pr[sec8['start']:sec8['end']] if 'Каждая строка - правило' in ln]
    print(f'  вводная строка листка: {intro[0] if intro else "не найдена"}')
    return sheet


def report_e1(rules, sheet, places):
    print('\n2. E1.md против главы (новая редакция там и там)')
    recs = collect_records(places)
    check(len(recs) == 46, f'правил, затронутых в E1.md (эпиграф или новая формулировка): {len(recs)}')
    sync, changed, off = True, [], []
    for r, rec in zip(rules, recs):
        old, new = rec.get('bylo', rec.get('same')), rec.get('stalo', rec.get('same'))
        tag = f'{r["sec"]}.{r["num"]}'
        # номер строки в E1.md у части мест на единицу меньше - пустая строка над эпиграфом
        near = rec['lines'] + [x + 1 for x in rec['lines']]
        good = ((r['sec'], r['num']) == (rec['sec'], rec['num']) and new == r['title']
                and rec.get('epi') == r['epi'] and r['epi_line'] in near)
        if not good:
            sync = False
            print(f'    РАСХОЖДЕНИЕ {tag}, места {rec["places"]}')
            print(f'      заголовок в главе: {r["title"]}')
            print(f'      заголовок в E1.md: {new}')
            print(f'      эпиграф в главе, строка {r["epi_line"]}: {r["epi"]}')
            print(f'      эпиграф в E1.md: {rec.get("epi")}; названы строки {rec["lines"]}')
        if old != new:
            changed.append((tag, old, new, rec))
        elif 'bylo' in rec or 'stalo' in rec:
            print(f'    СТРАННО {tag}: заголовок показан как «было/стало», а текст тот же')
        # номер строки в E1.md: у 13 мест он на единицу меньше - пустая строка над эпиграфом
        if r['epi_line'] not in rec['lines'] and r['epi_line'] - 1 in rec['lines']:
            off.append(f'{rec["epi_place"]}→{r["epi_line"] - 1}')
    check(sync, 'E1.md и глава согласованы: 46 заголовков «стало» и 46 эпиграфов совпадают, номера строк указывают на эпиграф')
    if off:
        note(f'у {len(off)} мест в E1.md номер строки на единицу меньше, чем эпиграф в главе '
             f'(указана пустая строка над ним): место→строка в E1.md: ' + ', '.join(off))
    print(f'  заголовок изменился у {len(changed)} правил из 46:')
    for tag, old, new, rec in changed:
        print(f'    {tag} (место {", ".join(map(str, rec["places"]))})')
        print(f'      было:  {old}')
        print(f'      стало: {new}')
    for tag, old, new, rec in changed:
        if 'labeled_same' in rec:
            note(f'{tag}: E1.md место {rec["labeled_same"]} называет правило «под эпиграфом (не менялось)», '
                 f'а заголовок изменился - старый и новый заголовок разнесены по местам {", ".join(map(str, rec["places"]))}')
    others = []
    for p in places:
        if p['file'].startswith('E-pravila') and (p['sec'] or '').startswith('Е.') and p['same'] and p['n'] != 34:
            others.append(rule_in(p['same'][0]))
    check(len(others) + len(changed) == 46,
          f'«не менялось» написано у {len(others)} мест - вместе с {len(changed)} изменёнными это 46')

    old_sheet = [re.match(r'^(\d+)\. (.*)$', t) for p in places for t in p['bylo'] if re.match(r'^\d+\. ', t)]
    new_sheet = [re.match(r'^(\d+)\. (.*)$', t) for p in places for t in p['stalo'] if re.match(r'^\d+\. ', t)]
    check(len(old_sheet) == 46 and [int(m.group(1)) for m in old_sheet] == list(range(1, 47)),
          f'старый листок в E1.md: {len(old_sheet)} строк, номера подряд')
    check(len(new_sheet) == 46 and [m.group(2) for m in new_sheet] == [r['text'] for r in sheet],
          'новый листок в E1.md совпадает с листком в главе, 46 строк')
    check(len(old_sheet) == len(new_sheet) == 46 and all(a.group(2) != b.group(2) for a, b in zip(old_sheet, new_sheet)),
          'на листке заменены все 46 строк')
    if len(old_sheet) == len(new_sheet) == 46:
        lo, ln_ = [len(m.group(2)) for m in old_sheet], [len(m.group(2)) for m in new_sheet]
        print(f'  длина строк без номера: было от {min(lo)} до {max(lo)}, всего {sum(lo)}; '
              f'стало от {min(ln_)} до {max(ln_)}, всего {sum(ln_)}')
    return changed


def report_tables(pr, rules):
    print('\n3. Таблицы изменённых правил: формула из текста против таблицы в тексте')
    T = TRITS
    spec = {
        ('Е.2', 3): [('срабатывает', lambda x: -1 if x is None else 1, (-1, 0, 1, None), None)],
        ('Е.2', 4): [('есть ли', est_li, PAIR, PAIR)],
        ('Е.3', 2): [('проверено', lambda p_, c_: I(p_, osnovanie(p_, c_)), T, T)],
        ('Е.3', 3): [('нести', lambda n, g: I(vorota(n), vozmozhno(g)), T, T)],
        ('Е.3', 7): [('наружу', oba_tochno, T, T)],
        ('Е.3', 9): [('включить', vorota, T, None)],
        ('Е.4', 2): [('значение', lambda own, sup: sup if own is None else own, (-1, 0, 1, None), (-1, 0, 1, None))],
        ('Е.5', 1): [('хранить', oba_tochno, T, T)],
        ('Е.5', 3): [('найду', lambda p_, z_: ILI(NE(p_), z_), T, T)],
        ('Е.5', 4): [('менять на месте', lambda r: vorota(NE(r)), T, None), ('заменить', oba_tochno, T, T)],
        ('Е.5', 5): [('внести', osnovanie, T, T)],
        ('Е.5', 6): [('собирать', vorota, T, None), ('с нуля', lambda e: vorota(NE(e)), T, None),
                     ('искать', ne_znayu, T, None)],
        ('Е.6', 6): [('параллельно', oba_tochno, T, T)],
        ('Е.6', 9): [('хватит', khot_odno_tochno, T, T)],
        ('Е.6', 10): [('обещать', khot_odno_tochno, T, T)],
    }
    by = {(r['sec'], r['num']): r for r in rules}
    for key in sorted(spec, key=lambda k: by[k]['line']):
        r = by[key]
        items = spec[key]
        comp = [vector(fn, d1, d2) for _, fn, d1, d2 in items]
        if key == ('Е.5', 6):
            # у этого правила нет строки «Вектором» - берём таблицу
            book = [tuple(cells) for _, rows in parse_numeric_tables(pr, *r['span']) for cells in rows]
        else:
            book = parse_vectors(r['text'])
        text = '; '.join(f'{name} {fmt(v)}' for (name, _, _, _), v in zip(items, comp))
        check(len(book) == len(comp) and all(x == y for x, y in zip(book, comp)),
              f'{key[0]}.{key[1]} {text}')
    r = by[('Е.5', 7)]
    v = vector(lambda e: vorota(NE(e)), T, None)
    check(parse_vectors(r['text']) == [] and v == (1, -1, -1),
          f'Е.5.7 таблицы нет; придумывать = ворота(¬ есть ли где-то) при «есть ли» = (−1, 0, 1) даёт {fmt(v)}: '
          'не искал (0) - не придумываю, не нашёл (0) - не придумываю, хватит (−1) - придумываю')
    print('  Е.4.1 и Е.6.8 - таблицы своего действия нет в тексте (выбор мира; порядок счёта), сверять не с чем')


def report_d1_examples():
    print('\n4. Д.1: «Будильник» и «Два обещания» - двумя способами')
    V, C = lambda n: ('v', n), lambda x: ('c', x)
    AND, OR, NOT = lambda a, b: ('and', a, b), lambda a, b: ('or', a, b), lambda a: ('not', a)

    k = V('к')
    bud = OR(AND(k, C(1)), AND(NOT(k), C(1)))
    res, table = po_variantam(bud, ['к'])
    print('  Будильник. к = «завтра математика» = 0. Фраза (к ∧ 1) ∨ (¬к ∧ 1):')
    print(f'    по частям:    (0 ∧ 1) ∨ (0 ∧ 1) = 0 ∨ 0 = {po_chastyam(bud, ["к"])}')
    for v, o in table:
        kk = v['к']
        print(f'    вариант к = {kk:+d}: ({kk:+d} ∧ 1) ∨ ({-kk:+d} ∧ 1) = {o:+d}')
    print(f'    по вариантам: сверка = {res:+d}')
    check(po_chastyam(bud, ['к']) == 0 and res == 1, 'Будильник: по частям 0, по вариантам 1')

    # То же двумя неизвестными, как в тексте: «математика - не знаю, замена - не знаю».
    # Первый урок точно будет и ровно один, поэтому вариантов два: замена = НЕ математика.
    m, z = V('м'), V('з')
    bud2 = OR(AND(m, C(1)), AND(z, C(1)))
    res2, tab2 = po_variantam(bud2, ['м', 'з'], allowed=lambda v: v['м'] == -v['з'])
    print('  То же двумя неизвестными, (м ∧ 1) ∨ (з ∧ 1), вариантов ровно два (з = НЕ м):')
    print(f'    по частям:    (0 ∧ 1) ∨ (0 ∧ 1) = {po_chastyam(bud2, ["м", "з"])}')
    for v, o in tab2:
        print(f'    вариант м = {v["м"]:+d}, з = {v["з"]:+d}: {o:+d}')
    print(f'    по вариантам: сверка = {res2:+d}')
    check(po_chastyam(bud2, ['м', 'з']) == 0 and res2 == 1, 'Будильник двумя неизвестными: по частям 0, по вариантам 1')

    d = V('д')
    obe = AND(d, NOT(d))
    res3, tab3 = po_variantam(obe, ['д'])
    print('  Два обещания. д = «завтра в три буду дома» = 0. Фраза д ∧ ¬д:')
    print(f'    по частям:    0 ∧ 0 = {po_chastyam(obe, ["д"])}')
    for v, o in tab3:
        print(f'    вариант д = {v["д"]:+d}: {v["д"]:+d} ∧ {-v["д"]:+d} = {o:+d}')
    print(f'    по вариантам: сверка = {res3:+d}')
    check(po_chastyam(obe, ['д']) == 0 and res3 == -1, 'Два обещания: по частям 0, по вариантам −1')

    print('  «А вот враньё»: «не ставь» и «всё успею»')
    lie1 = (po_chastyam(NOT(bud), ['к']), po_variantam(NOT(bud), ['к'])[0])
    lie2 = (po_chastyam(NOT(obe), ['д']), po_variantam(NOT(obe), ['д'])[0])
    print(f'    «не ставь» (НЕ «вставать рано»): по частям {lie1[0]:+d}, по вариантам {lie1[1]:+d} - враньё')
    print(f'    «всё успею» (НЕ «сдержу оба»): по частям {lie2[0]:+d}, по вариантам {lie2[1]:+d} - враньё')
    check(lie1 == (0, -1) and lie2 == (0, 1), 'обе фразы по вариантам ложны, а по частям - 0: счёт по частям так не скажет')
    check(po_chastyam(bud, ['к']) != -1 and po_chastyam(obe, ['д']) != 1, 'узнать было можно: 1 и −1 по вариантам')


def report_d1_phrase():
    print('\n5. Д.1: «счёт по частям не врёт, он недоговаривает»')
    for names, depth in ((['p'], 2), (['p'], 3), (['p', 'd'], 2)):
        phrases, sizes = gen_phrases(names, depth)
        lies, tacit, diff, odd = [], [], [], []
        for f in phrases:
            a, b = both_ways(f)
            if a != 0 and a != b:
                lies.append(f)
            if a != b:
                diff.append(f)
                if a == 0:
                    tacit.append(f)
                if not with_and_without_not(f):
                    odd.append(f)
        print(f'  {", ".join(names)}, глубина <= {depth}: фраз {len(phrases)} (по глубинам {sizes}); '
              f'расхождений {len(diff)}, из них молчит по частям - {len(tacit)}; врёт - {len(lies)}; '
              f'расхождений без «одна неизвестная и с НЕ, и без» - {len(odd)}')
        check(not lies, f'{names}, глубина <= {depth}: по частям не врёт ни разу')
        check(len(tacit) > 0, f'{names}, глубина <= {depth}: недоговаривает - расхождения есть')
        check(not odd, f'{names}, глубина <= {depth}: расходятся только там, где неизвестная и с НЕ, и без')
        if names == ['p'] and depth == 2:
            check(len(phrases) == 37 and len(diff) == 12 and len(tacit) == 12,
                  'как в книге: 37 фраз, 12 расхождений, во всех по частям 0')
            forms = {}
            for f in diff:
                top = f'{to_str(f[1])} {"∧" if f[0] == "and" else "∨"} {to_str(f[2])}'
                forms.setdefault(top, []).append(to_str(f))
            for top, lst in sorted(forms.items()):
                print(f'    {top}: x{len(lst)} - ' + '; '.join(lst))

    # Глубже и шире - наугад (зерно фиксировано, чтобы повторялось): 3 неизвестные, глубина <= 5.
    rng = random.Random(2026)
    names = ['p', 'd', 'k']
    lies = tacit = 0
    for _ in range(3000):
        f = random_phrase(rng, names, 5)
        a, b = both_ways(f)
        lies += a != 0 and a != b
        tacit += a == 0 and b != 0
    check(lies == 0 and tacit > 0,
          f'3000 случайных фраз из трёх неизвестных, глубина <= 5: врёт - {lies}, недоговаривает - {tacit}')
    print(f'  10 неизвестных: {2 ** 10} варианта')


def random_phrase(rng, names, depth):
    if depth == 0 or rng.random() < 0.25:
        return ('v', rng.choice(names))
    if rng.random() < 0.3:
        return ('not', random_phrase(rng, names, depth - 1))
    op = rng.choice(('and', 'or'))
    return (op, random_phrase(rng, names, depth - 1), random_phrase(rng, names, depth - 1))


def report_d1_text(d1):
    print('\n6. Д.1 в главе')
    txt = '\n'.join(d1)
    i_bud = next(i for i, ln in enumerate(d1) if ln.startswith('**Будильник.**'))
    i_obe = next(i for i, ln in enumerate(d1) if ln.startswith('**Два обещания.**'))
    i_lie = next(i for i, ln in enumerate(d1) if ln.startswith('**А вот враньё.**'))
    i_rule = next(i for i, ln in enumerate(d1) if 'Обратного не бывает ни разу. Счёт по частям не врёт. Он недоговаривает.' in ln)
    check(i_rule < i_bud < i_obe < i_lie, '«Будильник», «Два обещания» и «А вот враньё» стоят сразу за фразой о счёте по частям')
    block = '\n'.join(d1[i_bud:i_lie + 1])
    check('Выходит 0.' in block and 'Снова 0.' in block and 'Звонок-то один. 1.' in block
          and 'подвёл маму. −1.' in block, 'в тексте названы ответы: по частям 0 и 0, по вариантам 1 и −1')
    pv = next(ln for ln in d1 if ln.startswith('*Проверено программой'))
    check('будильник - 1 по вариантам и 0 по частям' in pv and 'два обещания - −1 по вариантам и 0 по частям' in pv,
          'строка «Проверено программой» называет те же ответы')
    print('  «Проверено программой»: ' + pv)


def main():
    pr, e1, d1 = read_lines('spravka/E-pravila.md'), read_lines('E1.md'), read_lines('spravka/D-vremya.md')
    secs, rules = parse_pravila(pr)
    sheet = report_sheet(pr, secs, rules)
    report_e1(rules, sheet, parse_e1(e1))
    report_tables(pr, rules)
    report_d1_examples()
    report_d1_phrase()
    report_d1_text(d1)
    n_ok = sum(RESULTS)
    print(f'\nИтог: проверок {len(RESULTS)}, прошло {n_ok}, сбоев {len(RESULTS) - n_ok}; '
          f'заметок про сам E1.md - {len(NOTES)}.')
    return 0 if n_ok == len(RESULTS) else 1


if __name__ == '__main__':
    sys.exit(main())
