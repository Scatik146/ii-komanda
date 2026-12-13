# Проверка чисел, формул и векторов п. 6-8 плана (0.7-0.9). Код выхода 0 - всё сходится.
# Запуск из корня ii-komanda: python3 -I komanda/chernoviki/logika/proverka-p6-8.py
import re, sys
CH = 'komanda/chernoviki/logika/A-p6-8-vektory.md'
txt = open(CH, encoding='utf-8').read()
R = [(0,0),(0,1),(1,0),(1,1)]                       # строки по номерам: номер = 2x + y
OP = {'∧':lambda a,b:a&b, '∨':lambda a,b:a|b, '⊕':lambda a,b:a^b, '→':lambda a,b:(1-a)|b,
      '≡':lambda a,b:int(a==b), '↓':lambda a,b:1-(a|b), '|':lambda a,b:1-(a&b)}
ok = True
def chk(c, msg):
    global ok
    if not c: ok = False; print('НЕТ:', msg)

# разбор формулы в полных скобках: F = буква | 0 | 1 | (¬F) | (F зн F)
def parse(s):
    s = s.replace(' ', ''); i = 0
    def F():
        nonlocal i
        c = s[i]
        if c in 'xyz01': i += 1; return ('v', c)
        if c != '(': raise ValueError('ждали ( в ' + s[i:])
        i += 1
        if s[i] == '¬': i += 1; a = F(); kind = ('¬', a)
        else:
            a = F(); o = s[i]
            if o not in OP: raise ValueError('ждали знак в ' + s[i:])
            i += 1; b = F(); kind = (o, a, b)
        if s[i] != ')': raise ValueError('ждали ) в ' + s[i:])
        i += 1; return kind
    t = F()
    if i != len(s): raise ValueError('лишнее: ' + s[i:])
    return t
def ev(t, x, y, z=0):
    if t[0] == 'v': return {'x':x, 'y':y, 'z':z, '0':0, '1':1}[t[1]]
    if t[0] == '¬': return 1 - ev(t[1], x, y, z)
    return OP[t[0]](ev(t[1], x, y, z), ev(t[2], x, y, z))
def vec(f): t = parse(f); return ''.join(str(ev(t, x, y)) for x, y in R)
R3 = [(n>>2, (n>>1)&1, n&1) for n in range(8)]        # три буквы: номер = 4x + 2y + z
def vec3(f): t = parse(f); return ''.join(str(ev(t, *r)) for r in R3)
def table(head):                                      # строки таблицы под заголовком, где есть head
    L = txt.split('\n'); i = next(k for k, l in enumerate(L) if l.startswith('| № строки') and head in l)
    out = []
    for l in L[i+2:]:
        if not l.startswith('|'): break
        out.append([p.strip().strip('*') for p in l.strip('|').split('|')])
    return out
def ops(f): return sum(f.count(c) for c in '¬∧∨⊕→≡↓|')

# --- 0.7 ---
# словарик связок: номер функции = вектор связки, прочитанный как двоичное число
for o, n in [('∧',1), ('∨',7), ('⊕',6), ('→',13), ('≡',9), ('↓',8)]:
    v = vec(f'(x {o} y)'); chk(int(v, 2) == n, f'связка {o}: {v} не № {n}')
    chk(f'| {o} |' in txt and f'№ {n} |' in txt, f'словарик: {o}, № {n} нет в тексте')
# формулы из текста: каждая есть в черновике, скобки полные, пар скобок = знаков действий, вектор как в тексте
F7 = {'(¬y)':'1010', '(x ∧ (¬y))':'0010', '(¬(x ∧ (¬y)))':'1101',
      '((¬x) ∧ y)':'0100', '(¬(x ∧ y))':'1110'}
for f, v in F7.items():
    chk(f in txt, f'формулы {f} нет в черновике')
    try: chk(vec(f) == v, f'{f}: {vec(f)}, а в тексте ({v})')
    except Exception as e: ok = False; print('НЕТ: не полные скобки', f, e)
    chk(f.count('(') == ops(f) == f.count(')'), f'{f}: пар скобок не столько, сколько знаков')
    if v in ('1101','0100','1110'): chk(f'({v})' in txt, f'вектора ({v}) нет в тексте')
chk(int('1101',2) == 13 and vec('(x → y)') == '1101', 'дождь-зонт = № 13, импликация')
chk(vec('(¬(x ∧ (¬y)))') == vec('(x → y)'), 'не (дождь и не зонт) = если дождь, то зонт')
chk(vec('((¬x) ∧ y)') != vec('(¬(x ∧ y))'), 'скобки меняют смысл')
chk(ops('(¬(x ∧ (¬y)))') == 3, 'знаков действий три')
# таблица 0.7 в тексте: столбцы совпадают со счётом
cols = ['(¬y)', '(x ∧ (¬y))', '(¬(x ∧ (¬y)))']
rows = table('| (¬(x ∧ (¬y))) |')
chk(len(rows) == 4, f'строк таблицы 0.7: {len(rows)}, ждали 4')
for c in rows:
    n, x, y = int(c[0]), int(c[1]), int(c[2])
    chk((x, y) == R[n], f'строка {n}: x, y не по номеру')
    for f, val in zip(cols, c[3:]): chk(str(ev(parse(f), x, y)) == val, f'строка {n}, столбец {f}')
chk(vec('(¬(x ∧ (¬y)))').count('0') == 1 and vec('(¬(x ∧ (¬y)))')[2] == '0', 'ложь ровно в строке 2')

# 0.7, теорема Пифагора
FP = {'(x → y)':'1101', '(y → x)':'1011', '((x → y) ∧ (y → x))':'1001'}
for f, v in FP.items():
    chk(f in txt and f'({v})' in txt, f'{f} или ({v}) нет в тексте'); chk(vec(f) == v, f'{f}: {vec(f)}')
    chk(f.count('(') == ops(f), f'{f}: скобки не полные')
chk(int('1001', 2) == 9 and vec('(x ≡ y)') == '1001', 'прямая и обратная = № 9')
chk([i for i, c in enumerate('1001') if c == '0'] == [1, 2], 'нули (1001) - строки 1 и 2')
CH3 = '(((x → z) ∧ (z → y)) → (x → y))'
chk(CH3 in txt and CH3.count('(') == ops(CH3) == 5, 'цепочка: в тексте, скобки полные')
chk(vec3(CH3) == '11111111' and '(11111111)' in txt, 'цепочка - всегда 1')
cols3 = ['(x → z)', '(z → y)', '((x → z) ∧ (z → y))', '(x → y)', CH3]
rows3 = table('| (z → y) |'); chk(len(rows3) == 8, f'строк таблицы Пифагора: {len(rows3)}')
for c in rows3:
    n, r = int(c[0]), tuple(map(int, c[1:4])); chk(r == R3[n], f'строка {n}: x, y, z не по номеру')
    for f, val in zip(cols3, c[4:]): chk(str(ev(parse(f), *r)) == val, f'Пифагор, строка {n}, {f}')
# таблица «теорема и обратная»
rp = table('| (y → x), обратная |'); chk(len(rp) == 4, f'строк таблицы теоремы: {len(rp)}')
for c in rp:
    n, x, y = int(c[0]), int(c[1]), int(c[2]); chk((x, y) == R[n], f'теорема, строка {n}: x, y не по номеру')
    chk(c[3] == str(ev(parse('(x → y)'), x, y)) and c[4] == str(ev(parse('(y → x)'), x, y)), f'теорема, строка {n}')
# алгебра доказательства: тождество для многочлена 2-й степени - хватает сетки 0..5 x 0..5
chk(all((a+b)**2 == 4*(a*b/2) + (a*a+b*b) and (a+b)**2 == a*a+2*a*b+b*b for a in range(6) for b in range(6)), '(a+b)² = 4·ab/2 + a² + b²')
chk(3*3 + 4*4 == 5*5, '3, 4, 5')

# --- 0.8 ---
chk(2**4 == 16 and len({format(n, '04b') for n in range(16)}) == 16, '4 цифры - 16 векторов')
chk(2**8 == 256, '8 цифр - 256 векторов')
F8 = {'(x → y)':'1101', '(¬(x ∧ (¬y)))':'1101', '((¬x) ∨ y)':'1101',
      '((x → y) ∧ (y → x))':'1001', '(x ≡ y)':'1001',
      '((x ∧ y) ∨ (x ∧ (¬y)))':'0011', '(x ∨ (¬x))':'1111', '(x ∧ (¬x))':'0000'}
s8 = txt[txt.find('## 0.8.'):txt.find('## 0.9.') if '## 0.9.' in txt else txt.find('## Правки')]
for f, v in F8.items():
    chk(f in s8, f'0.8: формулы {f} нет'); chk(vec(f) == v and f'({v})' in s8, f'0.8: {f} = {vec(f)}, ({v})')
    chk(f.count('(') == ops(f) == f.count(')'), f'0.8: {f}: скобки не полные')
chk(ops('((x ∧ y) ∨ (x ∧ (¬y)))') == 4, '0.8: четыре знака')
for v, n in [('1101',13), ('0011',3), ('1111',15), ('0000',0)]: chk(int(v, 2) == n and f'№ {n}' in s8, f'0.8: ({v}) - № {n}')

# --- 0.9 ---
# блок кода 0.9 - столбик: [знак] вектор [подпись]; строка из «-»; итог. Итог = операция по разрядам; подпись - формула, её вектор - счётом
s9 = txt[txt.find('## 0.9.'):txt.find('## Правки')]
chk('## 0.9.' in txt, '0.9: раздела нет')
OP = {'∧': lambda a, b: a & b, '∨': lambda a, b: a | b, '→': lambda a, b: (1 - a) | b, '≡': lambda a, b: int(a == b), '⊕': lambda a, b: a ^ b}
blk = re.findall(r'```\n(.*?)```', s9, re.S); chk(len(blk) == 8, f'0.9: блоков {len(blk)}, ждали 8')
for bl in blk:
    L = [l for l in bl.split('\n') if l.strip() and set(l.strip()) != {'-'}]
    op = [l[0] for l in L if l[0] != ' ']; chk(len(op) == 1, f'0.9: знак в блоке {L}'); op = op[0]
    rows = []
    for l in L:
        p = l[1:].split(None, 1); rows.append((p[0], p[1] if len(p) > 1 else ''))
        if p[1:]: f = p[1]; chk((vec(f) if len(p[0]) == 4 else vec3(f)) == p[0], f'0.9: {f} = {p[0]}?')
        if p[1:] and len(f) > 1: chk(f.count('(') == ops(f) == f.count(')'), f'0.9: {f}: скобки не полные')
    a = [int(c) for c in rows[0][0]]
    r = [1 - u for u in a] if op == '¬' else [OP[op](u, int(v)) for u, v in zip(a, rows[1][0])]
    chk(''.join(map(str, r)) == rows[-1][0], f'0.9: столбик {rows} {op}')
print(f'0.9: столбиков {len(blk)}')
for v, n in [('0011',3), ('0101',5), ('1101',13), ('1001',9)]: chk(int(v, 2) == n and f'№ {n}' in s9, f'0.9: ({v}) - № {n}')
chk(int('10', 2) == 2 and '1101'[2] == '0' and '00000011'[6] + '01010101'[6] == '10', '0.9: седьмой разряд, приём номера')
for f, v in [('x','00001111'), ('y','00110011'), ('z','01010101')]: chk(vec3(f) == v and f'{f} = ({v})' in s9, f'0.9: {f} = {vec3(f)}')
chk(2**8 == 256 and '256' in s9, '0.9: 256')
# приём номера для всей → : цифра ответа = вектор операции[номер столбца]
chk(all('1101'[int(a+b, 2)] == c for a, b, c in zip('00000011', '01010101', '11111101')), '0.9: приём номера на (x ∧ y) → z')

# объём: потолок ≈ 6 стр. на 0.7-0.9 (учитель 13.12), страница - 1800 знаков
for m in re.finditer(r'^## (0\.\d)\..*?(?=^## |\Z)', txt, re.S | re.M):
    print(f'п. {m.group(1)}: {len(m.group(0))} знаков ≈ {len(m.group(0))/1800:.1f} стр.')
print('ВСЁ СХОДИТСЯ' if ok else 'ЕСТЬ РАСХОЖДЕНИЯ'); sys.exit(0 if ok else 1)
