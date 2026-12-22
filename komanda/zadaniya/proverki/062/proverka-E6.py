# -*- coding: utf-8 -*-
"""proverka-E6.py - пересчёт формул, таблиц и чисел из E6.md (шаг Е, раздел Е.6 «Время»).

Запуск из папки шага:  python3 -I proverka-E6.py
Читает E6.md из своей папки, разбирает таблицы и векторы из текста и сверяет их с формулами.
Триты: 1 - да, 0 - не знаю, -1 - нет.  И - меньшее, ИЛИ - большее, НЕ меняет знак.
"""
import itertools
import os
import re
from functools import reduce

T = (-1, 0, 1)
NOT = lambda x: -x
AND, OR = min, max


def VOROTA(x):                # пропускают только 1
    return 1 if x == 1 else -1


def NE_ZNAYU(x):              # пропускает только 0
    return AND(NOT(VOROTA(x)), NOT(VOROTA(NOT(x))))


def SOGLASIE(x, y):           # говорят одно - берём его, разное - 0
    return x if x == y else 0


def OSNOVANIE(x, b):          # есть основание - выходит x, нет или не знаю - 0
    return OR(AND(x, b), AND(NOT(b), 0))


def EST_LI(n, p):             # нашёл - 1; не нашёл, а список полный - -1; иначе 0
    return OR(n, AND(NOT(p), 0))


def OBA_TOCHNO(a, b):         # пропускают, только если оба 1
    return AND(VOROTA(a), VOROTA(b))


def HOT_ODNO_TOCHNO(a, b):    # пропускает, если хоть один 1
    return OR(VOROTA(a), VOROTA(b))


def NEOTVRATIMO(varianty, polnyy):   # основание(согласие всех вариантов, полный ли список)
    return OSNOVANIE(reduce(SOGLASIE, varianty), polnyy)


# Слова раздела Е.6 - формулы ровно как в тексте: (функция, число входов)
SLOVA = {
    'было':          (lambda n, p: EST_LI(n, p), 2),
    'всегда было':   (lambda n, p: NOT(EST_LI(n, p)), 2),
    'к сроку':       (lambda s, p: EST_LI(s, p), 2),
    'пока цело':     (lambda n: NOT(EST_LI(n, -1)), 1),
    'годно':         (lambda x, g: OSNOVANIE(x, g), 2),
    'делать второе': (lambda a: VOROTA(a), 1),
    'параллельно':   (lambda nz, b: OBA_TOCHNO(nz, b), 2),
    'в Реальности':  (lambda pr: OSNOVANIE(pr, -1), 1),
    'хватит':        (lambda n, v: HOT_ODNO_TOCHNO(n, v), 2),
    'обещать':       (lambda n, r: HOT_ODNO_TOCHNO(n, r), 2),
}
GOTOVITSYA = VOROTA                      # правило 11
ESHCHE_NE_POZDNO = NE_ZNAYU
DELAT_NECHEGO = lambda n: VOROTA(NOT(n))


def vektor(f, vxodov):
    """Вектор функции строка за строкой: входы в порядке -1, 0, 1."""
    return tuple(f(*a) for a in itertools.product(T, repeat=vxodov))


ZDESY = os.path.dirname(os.path.abspath(__file__))
TEXT = open(os.path.join(ZDESY, 'E6.md'), encoding='utf-8').read().replace('−', '-')


def rule(n):
    """Кусок текста правила n: от заголовка до следующего заголовка."""
    return re.search(r'\*\*Правило %d\..*?(?=\*\*Правило |\Z)' % n, TEXT, re.S).group(0)


def tables(fragment):
    """Таблицы markdown из куска: каждая - список строк, строка - список клеток; разделитель выброшен."""
    out, cur = [], []
    for line in fragment.splitlines() + ['']:
        if line.startswith('|'):
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            if not all(set(c) <= set('-: ') for c in cells):
                cur.append(cells)
        elif cur:
            out.append(cur)
            cur = []
    return out


def num(cell):
    """'**-1**' -> -1; не число -> None."""
    m = re.fullmatch(r'\**\s*(-1|0|1)\s*\**', cell)
    return int(m.group(1)) if m else None


def cells_of(table):
    """Числовые клетки таблицы подряд, строка за строккой, без строки-заголовка."""
    return tuple(v for row in table[1:] for v in (num(c) for c in row[1:]) if v is not None)


def vectors_of(fragment):
    """Векторы из строк «Вектором: (...)» и «Таблица и вектор - те же...: (...)»."""
    return [tuple(int(x) for x in v.split(','))
            for v in re.findall(r'^(?:Вектором|Таблица и вектор).*?\(([-10, ]+)\)', fragment, re.M)]


TOTAL = [0, 0]


def check(name, computed, in_text):
    good = computed == in_text
    TOTAL[0 if good else 1] += 1
    print(('  ок            ' if good else '  РАСХОЖДЕНИЕ   ') + name)
    if not good:
        print(f'      в тексте    {in_text}\n      по формуле   {computed}')


# ---------------------------------------------------------------- 1. Таблицы и векторы
print('1. Таблицы и векторы из текста - против формул')
PLAN = {1: ['было', 'всегда было'], 2: ['к сроку'], 3: ['пока цело'], 4: ['годно'], 5: ['делать второе'],
        6: ['параллельно'], 7: ['в Реальности'], 9: ['хватит'], 10: ['обещать']}
VEC = {}
for n, names in PLAN.items():
    frag = rule(n)
    VEC[n] = [vektor(*SLOVA[name]) for name in names]
    check(f'правило {n:>2}: вектор(ы) {", ".join(names)}', VEC[n], vectors_of(frag))
    tabs = tables(frag)
    if tabs:                                   # в правиле 1 таблица только у слова «было»
        check(f'правило {n:>2}: таблица, клетки подряд', [VEC[n][0]], [cells_of(tabs[0])])

# ---------------------------------------------------------------- 2. Равенства, о которых говорит текст
print('\n2. «Таблица та же», «если раскрыть», вступление')
check('правило 2: «к сроку» = «было» (та же таблица)', VEC[2][0], VEC[1][0])
check('правило 4: «годно» = основание', VEC[4][0], vektor(OSNOVANIE, 2))
check('правило 3: «пока цело» = ¬н ∧ 0', VEC[3][0], tuple(AND(NOT(n), 0) for n in T))
check('правило 3: «пока цело» = «всегда было» при неполном журнале (п = -1)',
      VEC[3][0], tuple(SLOVA['всегда было'][0](n, -1) for n in T))
check('правило 3: в «пока цело» единицы нет', 1 in VEC[3][0], False)
check('правило 4: просроченная запись всегда 0', [OSNOVANIE(x, -1) for x in T], [0, 0, 0])
check('правило 6: единица одна, в клетке (1, 1)', [i for i, v in enumerate(VEC[6][0]) if v == 1], [8])
check('правило 7: прогноз в Реальности всегда 0', set(VEC[7][0]), {0})
check('правило 9 и 10: одна таблица', VEC[9][0], VEC[10][0])


def words_in_intro(variants, full):    # определение «неотвратимо» из вступления, словами
    if full != 1:
        return 0
    return variants[0] if len(set(variants)) == 1 else 0


cases = [(v, p) for n in range(1, 5) for v in itertools.product(T, repeat=n) for p in T]
check(f'вступление: «неотвратимо» = формула на всех списках до 4 вариантов ({len(cases)} случаев)',
      all(NEOTVRATIMO(v, p) == words_in_intro(v, p) for v, p in cases), True)

# ---------------------------------------------------------------- 3. Правило 8
print('\n3. Правило 8: по частям и по вариантам')
k = 0
check('по частям при к = 0: (к ∧ 1) ∨ (¬к ∧ 1) = 0', OR(AND(k, 1), AND(NOT(k), 1)), 0)
check('по частям при к = 0: к ∧ ¬к = 0', AND(k, NOT(k)), 0)
rows = [(v, NOT(v), OR(AND(v, 1), AND(NOT(v), 1))) for v in (1, -1)]
agreed = tuple(reduce(SOGLASIE, col) for col in zip(*rows))          # строка «сверяем»
check('таблица: две строки вариантов и строка «сверяем»',
      [c for row in rows + [agreed] for c in row], list(cells_of(tables(rule(8))[0])))
check('(к ∧ 1) ∨ (¬к ∧ 1) по вариантам = 1', NEOTVRATIMO([r[2] for r in rows], 1), 1)
check('к ∧ ¬к по вариантам = -1', NEOTVRATIMO([AND(v, NOT(v)) for v in (1, -1)], 1), -1)


# ---------------------------------------------------------------- 4. Правило 9
def vote(rocket, comet, left):
    """Перебор всех вариантов оставшихся «left» голосов: 1 - за «Ракету», -1 - за «Комету», 0 - не голосует.
    Возвращает число вариантов, множество итогов (1 «Ракета», -1 «Комета», 0 ничья) и «неотвратимо» победы «Ракеты»."""
    outcomes = set()
    for g in itertools.product((1, -1, 0), repeat=left):
        r, c = rocket + g.count(1), comet + g.count(-1)
        outcomes.add((r > c) - (r < c))
    return 3 ** left, sorted(outcomes), NEOTVRATIMO(sorted(outcomes), 1)


print('\n4. Правило 9: голосование, 25 человек, осталось пятеро')
count, outs, res = vote(14, 6, 5)
check('14 + 6 + 5 = 25', 14 + 6 + 5, 25)
check('вариантов 3 · 3 · 3 · 3 · 3 = 243', count, 243)
check('все пятеро за «Комету»: 11 против 14', (6 + 5, 14), (11, 14))
check('14 : 6: «Ракета» побеждает во всех вариантах, неотвратимо 1', (outs, res), ([1], 1))
check('14 : 6, но пришёл новенький (список неполный): 0', NEOTVRATIMO([1], -1), 0)
_, outs9, res9 = vote(11, 9, 5)
check('11 : 9: все пятеро за «Комету» - 11 против 14, «Комета» впереди', (11 > 14) - (11 < 14), -1)
check('11 : 9: варианты расходятся, неотвратимо 0', (outs9, res9), ([-1, 0, 1], 0))

# ---------------------------------------------------------------- 5. Правило 11
print('\n5. Правило 11: три строки таблицы')
ROWS11 = {'готовиться': [GOTOVITSYA(n) for n in T],
          'ещё не поздно': [ESHCHE_NE_POZDNO(n) for n in T],
          'делать нечего': [DELAT_NECHEGO(n) for n in T]}
text_rows = {r[0].strip('*').split(' =')[0]: [num(c) for c in r[1:]] for r in tables(rule(11))[0][1:]}
check('три вектора', [text_rows[name] for name in ROWS11], list(ROWS11.values()))
check('при любом н ровно одна единица', [sum(v[n] == 1 for v in ROWS11.values()) for n in range(3)], [1, 1, 1])
check('один вариант, список полный: неотвратимо 1', NEOTVRATIMO([1], 1), 1)
check('один вариант, но «знал не все»: 0', NEOTVRATIMO([1], -1), 0)
check('«возможно, отключат»: варианты расходятся - 0', NEOTVRATIMO([1, -1], 1), 0)

# ---------------------------------------------------------------- 6. Числа примеров
print('\n6. Числа в примерах')
check('правило 6: по очереди 10 + 30 = 40 минут', 10 + 30, 40)
check('правило 6: вместе - дольше из двух дел = 30 минут, быстрее - 1', (max(10, 30), max(10, 30) < 40), (30, 1))
check('правило 7, 10: доли 7 из 10 и 9 из 10 - корректные доли', (0 <= 7 <= 10, 0 <= 9 <= 10), (True, True))

# ---------------------------------------------------------------- 7. Строки «Действие»
print('\n7. Числа, стоящие в строках «Действие»')
for n in (5, 7):
    quoted = re.search(r'вектор \(([-10, ]+)\)', rule(n)).group(1)
    check(f'правило {n}, «Действие»: вектор', VEC[n][0], tuple(int(x) for x in quoted.split(',')))
check('правило 9, «Действие»: «во всех 243 вариантах»', int(re.search(r'во всех (\d+) вариантах', rule(9)).group(1)), count)

# ---------------------------------------------------------------- 8. Список слов
print('\n8. Слова формул против списка «Слова, которыми будем пользоваться»')
intro = TEXT.split('**Правило 1.')[0]
for w in ('оба точно', 'хоть одно точно'):
    check(f'«{w}»: в списке нет, в правилах есть', (intro.count(w) > 0, (TEXT.count(w) - intro.count(w)) > 0), (False, True))
    print(f'      в правилах {TEXT.count(w) - intro.count(w)} раза(ов)')

# ---------------------------------------------------------------- 9. Клетки спорных мест
print('\n9. Клетки спорных мест (разбор слов - в otvet-E6.md)')
print('  правило 1: журнал за день пуст (н = -1, п = -1): было =', EST_LI(-1, -1),
      '| журнал полный, записи нет (н = -1, п = 1): было =', EST_LI(-1, 1))
print('  правило 2 против правила 10: сделано до срока (с = 1, п = -1): к сроку =', SLOVA['к сроку'][0](1, -1))
print('  правило 5: ворота(-1) =', VOROTA(-1), '| ворота(0) =', VOROTA(0), '- выход один и тот же')
print('  правило 9: проверка сказала «отвергнуть» (в = -1): хватит(-1, -1) =', HOT_ODNO_TOCHNO(-1, -1),
      '| хватит(0, -1) =', HOT_ODNO_TOCHNO(0, -1))
alt = tuple(1 if (n == 1 or v != 0) else -1 for n in T for v in T)   # если «отвергнуть» - тоже «хватит»
print('           а если «отвергнуть» тоже значит хватит:', alt,
      '- расходится с таблицей в', sum(a != b for a, b in zip(alt, VEC[9][0])), 'клетках из 9')
print('  правило 10: неотвратимо, но не моё действие: обещать(1, -1) =', HOT_ODNO_TOCHNO(1, -1),
      '| обещать(1, 0) =', HOT_ODNO_TOCHNO(1, 0))

# ---------------------------------------------------------------- 10. Листок Е.8
print('\n10. Заголовки против листка Е.8, строки 34-44 (это работа E7 - здесь только сводка для глаз)')
leaf = open(os.path.join(ZDESY, 'spravka', 'E-pravila.md'), encoding='utf-8').read()
block = re.search(r'\*\*Время\*\*\n(.*?)\n\n', leaf, re.S).group(1)
heads = re.findall(r'^\*\*Правило (\d+)\. (.*?)\*\*$', TEXT, re.M)
for (num, line), (num2, head) in zip(re.findall(r'^(\d+)\. (.*)$', block, re.M), heads):
    print(f'  {num:>2} | листок: {line}\n     | заголовок: {head}')

print(f'\nВсего проверок {sum(TOTAL)}: ок {TOTAL[0]}, расхождений {TOTAL[1]}')
