# -*- coding: utf-8 -*-
"""Проверка главы V-dejstviya.md (Часть 2. Трит. Шаг В. Новые действия) программой.

Запуск:  python -I proverka-V-dejstviya.py [V-dejstviya.md] [--selftest]
Файл главы и соседние главы (A, B, G, D) берутся из папки, где лежит скрипт.

Что делает:
  1. читает главу и вынимает из неё таблицы, векторы, цепочки формул («a = b = c») и числа;
  2. считает то же самое на тритах: НЕ = смена знака, И = меньшее, ИЛИ = большее, а новые
     действия - по словесным правилам самой главы (они выписаны у каждой функции ниже);
     таблицы и формулы главы сверяются с этими правилами, а не наоборот;
  3. перебирает действия с одной и двумя буквами: 27, 19 683, 11 действий, полнота, замки;
  4. сверяет с соседними главами папки и печатает отчёт:
       OK          - утверждение главы подтвердилось,
       РАСХОЖДЕНИЕ - опроверглось,
       ЗАМЕЧАНИЕ   - не ошибка в счёте, а повод посмотреть автору.

Код возврата: 0 - расхождений нет, 1 - есть хотя бы одно.
"""
import re
import sys
from contextlib import redirect_stdout
from io import StringIO
from itertools import permutations, product
from pathlib import Path
from time import monotonic

TRITS = (-1, 0, 1)
BITS = (0, 1)                       # биты части 1: 1 - «да», 0 - «нет»
MINUS = "\u2212"                    # знак минус, которым написана глава
CHAPTER = "V-dejstviya.md"
OTHERS = ("A-osnova.md", "B-zakony.md", "G-sledovanie.md", "D-vremya.md")


# ------------------------------------------------------------------ действия на тритах
def neg(x):
    return -x


def AND(x, y):
    return min(x, y)


def OR(x, y):
    return max(x, y)


def soglasie(x, y):
    """В.1: одинаково - это значение; разное - 0."""
    return x if x == y else 0


def osnovanie(x, b):
    """В.2: основание есть (b = 1) - берём x; его нет или мы не знаем - 0."""
    return x if b == 1 else 0


def podtverdit(A, y):
    """В.2: «да» и «не знаю» не трогает; «нет» остаётся «нет», только если лазейки точно нет."""
    if A != -1:
        return A
    return -1 if y == -1 else 0


def vorota(x):
    """В.3: пропускают только 1, всё остальное - нет."""
    return 1 if x == 1 else -1


def vozmozhno(x):
    """В.3: пропускает всё, кроме −1."""
    return -1 if x == -1 else 1


def ne_znayu(x):
    """В.3: пропускает только 0."""
    return 1 if x == 0 else -1


def sdvig(x):
    """В.4: сдвиг по кругу «−1 → 0, 0 → 1, 1 → −1»."""
    return {-1: 0, 0: 1, 1: -1}[x]


FUNCS = {"согласие": soglasie, "основание": osnovanie, "подтвердить": podtverdit,
         "ворота": vorota, "возможно": vozmozhno, "не знаю?": ne_znayu, "сдвиг": sdvig}


# ------------------------------------------------------------------ выражения
def ev(node, env, world="trit"):
    """Значение выражения. world: 'trit' (−1, 0, 1) или 'bit' (0 и 1 - часть 1)."""
    NOT = (lambda v: 1 - v) if world == "bit" else neg
    k = node[0]
    if k == "var":
        return env[node[1]]
    if k == "const":
        return node[1]
    if k == "¬":
        return NOT(ev(node[1], env, world))
    if k == "call":
        if world != "trit":
            raise ValueError("новые действия есть только на тритах")
        return FUNCS[node[1]](*[ev(a, env, world) for a in node[2]])
    a, b = ev(node[1], env, world), ev(node[2], env, world)
    if k == "∧":
        return min(a, b)
    if k == "∨":
        return max(a, b)
    if k == "|":                    # штрих Шеффера: ¬(a ∧ b)
        return NOT(min(a, b))
    if k == "→":                    # стрелка шагов Б и Г: ¬a ∨ b
        return max(NOT(a), b)
    raise ValueError("неизвестное действие " + k)


def vars_of(node):
    k = node[0]
    if k == "var":
        return {node[1]}
    if k == "const":
        return set()
    if k == "¬":
        return vars_of(node[1])
    if k == "call":
        return set().union(*[vars_of(a) for a in node[2]])
    return vars_of(node[1]) | vars_of(node[2])


WORD = r"[A-Za-zА-Яа-яЁё_]+"
# имя действия | слово | число «−1», «0», «1» | минус перед буквой («−x») | скобки, запятая, «=», действия
FTOK = re.compile(r"не знаю\?|" + WORD + r"|" + MINUS + r"?\d|" + MINUS + r"(?!" + MINUS + r"?\d)|[¬∧∨→|(),=]")
OPS = ("¬", "∧", "∨", "→", "|")


def formula_runs(line):
    """Куски строки из формульных лексем, между которыми только пробелы.
    Слово - часть формулы, только если это имя действия перед скобкой или одна латинская буква
    (в главе буквы латинские: x, y, a, b, A, а «а», «в», «и», «А», «В», «И» - слова).
    Запятая и закрывающая скобка вне скобок формулу обрывают: так «a = 1, b = 2» - две записи.
    Возвращает список кусков, каждый - список лексем."""
    toks, depth, end = [], 0, 0
    for m in FTOK.finditer(line):
        tok = m.group(0)
        spaced = not line[end:m.start()].strip()      # от прошлой лексемы до этой - только пробелы
        end = m.end()
        if tok in FUNCS:
            keep = line[m.end():].lstrip().startswith("(")
        elif re.fullmatch(WORD, tok):
            keep = re.fullmatch(r"[A-Za-z]", tok) is not None
        elif tok == ",":
            keep = depth > 0
        else:
            keep = tok != ")" or depth > 0
        if not keep or not spaced:
            toks.append(None)                         # разрыв
            depth = 0
        if keep:
            toks.append(tok)
            depth = max(0, depth + (1 if tok == "(" else -1 if tok == ")" else 0))
    out, cur = [], []
    for t in toks:
        if t is None:
            if cur:
                out.append(cur)
            cur = []
        else:
            cur.append(t)
    if cur:
        out.append(cur)
    return out


def render(toks):
    """Кусок лексем - снова строка формулы: «согласие(1, ¬x) = 0»."""
    out = ""
    for i, t in enumerate(toks):
        if i:
            prev = toks[i - 1]
            out += "" if (t in (",", ")") or prev in ("(", "¬", MINUS) or (prev in FUNCS and t == "(")) else " "
        out += t
    return out


class Parser:
    """цепочка = выраж ('=' выраж)*;   выраж = или (('→' | '|') или)*;
    или = и ('∨' и)*;   и = не ('∧' не)*;
    не = '¬' не | число | буква | имя '(' аргументы ')' | '(' выраж ')'."""

    def __init__(self, toks):
        self.toks, self.i = toks, 0

    def peek(self):
        return self.toks[self.i] if self.i < len(self.toks) else None

    def take(self):
        tok = self.peek()
        self.i += 1
        return tok

    def chain(self):
        parts = [self.expr()]
        while self.peek() == "=":
            self.take()
            parts.append(self.expr())
        if self.peek() is not None:
            raise ValueError("лишнее в формуле: %s" % self.toks[self.i:])
        return parts

    def expr(self):
        node = self.or_()
        while self.peek() in ("→", "|"):
            op = self.take()
            node = (op, node, self.or_())
        return node

    def or_(self):
        node = self.and_()
        while self.peek() == "∨":
            self.take()
            node = ("∨", node, self.and_())
        return node

    def and_(self):
        node = self.unary()
        while self.peek() == "∧":
            self.take()
            node = ("∧", node, self.unary())
        return node

    def unary(self):
        if self.peek() in ("¬", MINUS):               # «¬x» и арифметическое «−x» - одно и то же
            self.take()
            return ("¬", self.unary())
        return self.atom()

    def atom(self):
        tok = self.take()
        if tok is None:
            raise ValueError("оборванная формула")
        if tok == "(":
            node = self.expr()
            if self.take() != ")":
                raise ValueError("нет закрывающей скобки")
            return node
        if re.fullmatch("[" + MINUS + r"]?[01]", tok):
            return ("const", int(tok.replace(MINUS, "-")))
        if tok in FUNCS:
            if self.take() != "(":
                raise ValueError("после имени действия ждём скобку: " + tok)
            args = [self.expr()]
            while self.peek() == ",":
                self.take()
                args.append(self.expr())
            if self.take() != ")":
                raise ValueError("нет закрывающей скобки")
            return ("call", tok, args)
        if len(tok) == 1 and tok.isalpha():
            return ("var", tok)
        raise ValueError("не формула: %r" % (tok,))


def parse_chain(s):
    return Parser(FTOK.findall(s)).chain()


def parse_expr(s):
    parts = parse_chain(s)
    if len(parts) != 1:
        raise ValueError("не ожидалось «=» в %r" % s)
    return parts[0]


def values(node, vs, domain=TRITS, world="trit"):
    """Значения выражения на всех наборах букв vs (в порядке product)."""
    return [ev(node, dict(zip(vs, vals)), world) for vals in product(domain, repeat=len(vs))]


# ------------------------------------------------------------------ чтение главы
def read_text(name):
    return Path(__file__).with_name(name).read_text(encoding="utf-8")


def to_int(cell):
    """'−1', '**0**', 'x = −1', 'b = 0' -> число; иначе None."""
    s = re.sub(r"^[A-Za-zА-Яа-яЁё]+\s*=\s*", "", cell.replace("**", "").strip())
    s = s.replace(MINUS, "-")
    return int(s) if re.fullmatch(r"[+-]?\d+", s) else None


def cells_of(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse_tables(text):
    """Все таблицы markdown по порядку: {'line', 'header', 'rows'}."""
    tables, cur = [], None
    for lineno, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("|"):
            cells = cells_of(line)
            if all(re.fullmatch(r":?-+:?", c) for c in cells):
                continue                      # разделитель |---|---|
            if cur is None:
                cur = {"line": lineno, "header": cells, "rows": []}
                tables.append(cur)
            else:
                cur["rows"].append(cells)
        else:
            cur = None
    return tables


def table_by(tables, first_cell, occurrence=1):
    n = 0
    for t in tables:
        if t["header"] and t["header"][0] == first_cell:
            n += 1
            if n == occurrence:
                return t
    raise LookupError("таблица не найдена: " + first_cell)


def flat(t):
    """Таблица значений строка за строкой."""
    return tuple(to_int(c) for r in t["rows"] for c in r[1:])


# ------------------------------------------------------------------ отчёт
RESULTS = {"OK": 0, "РАСХОЖДЕНИЕ": 0, "ЗАМЕЧАНИЕ": 0}
FAILS = []


def reset():
    for k in RESULTS:
        RESULTS[k] = 0
    del FAILS[:]


def report(verdict, what, detail=""):
    RESULTS[verdict] += 1
    print("[%s] %s" % (verdict, what))
    if detail:
        print("       " + detail)
    if verdict == "РАСХОЖДЕНИЕ":
        FAILS.append(what)


def note(s):
    print("       " + s)


def section(title):
    print()
    print("=" * 74)
    print(title)
    print("=" * 74)


def fmt(v):
    if isinstance(v, (tuple, list)):
        return "(" + ", ".join(fmt(x) for x in v) + ")"
    return str(v).replace("-", MINUS)


def num(n):
    """19 683 - с пробелом, как в главе."""
    return "{:,}".format(n).replace(",", " ")


def said(text, *phrases):
    """Все ли фразы есть в тексте дословно (лишние пробелы не в счёт)."""
    flat_text = re.sub(r"\s+", " ", text)
    return all(re.sub(r"\s+", " ", p) in flat_text for p in phrases)


# ------------------------------------------------------------------ таблицы значений и замыкания
class Masks:
    """Действия k букв как таблицы значений. Для скорости таблица запакована в одно число:
    в старших n битах - клетки, где выходит 1, в младших - где выходит не −1 (n = 3 в степени k)."""

    def __init__(self, k):
        self.k = k
        self.envs = list(product(TRITS, repeat=k))
        self.n = len(self.envs)
        self.full = (1 << self.n) - 1

    def key(self, table):
        hi = lo = 0
        for i, v in enumerate(table):
            if v == 1:
                hi |= 1 << i
            if v >= 0:
                lo |= 1 << i
        return hi << self.n | lo

    def vec(self, a):
        hi, lo = a >> self.n, a & self.full
        return tuple(1 if hi >> i & 1 else 0 if lo >> i & 1 else -1 for i in range(self.n))

    def const(self, c):
        return self.key([c] * self.n)

    def letter(self, j):
        return self.key([e[j] for e in self.envs])

    def unary(self, f):
        return lambda a: self.key([f(v) for v in self.vec(a)])

    def binary(self, f):
        return lambda a, b: self.key([f(x, y) for x, y in zip(self.vec(a), self.vec(b))])

    def NEG(self, a):
        return (self.full ^ a & self.full) << self.n | self.full ^ (a >> self.n)

    def GATE(self, a):
        return (a >> self.n) << self.n | a >> self.n

    def AND(self, a, b):
        return (a >> self.n & b >> self.n) << self.n | a & b & self.full

    def OR(self, a, b):
        return (a >> self.n | b >> self.n) << self.n | (a | b) & self.full


def saturate(gens, unaries, binaries):
    """Замыкание: всё, что собирается из gens унарными и бинарными действиями.
    binaries: [(функция, коммутативно)]. Работает на любых хэшируемых таблицах значений."""
    seen, fresh = set(gens), list(gens)
    while fresh:
        new, pool = [], list(seen)
        for a in fresh:
            for u in unaries:
                c = u(a)
                if c not in seen:
                    seen.add(c)
                    new.append(c)
            for b in pool:
                for f, commutative in binaries:
                    for c in (f(a, b),) if commutative else (f(a, b), f(b, a)):
                        if c not in seen:
                            seen.add(c)
                            new.append(c)
        fresh = new
    return seen


def close_masks(M, gens, unaries, with_and, with_or):
    """Замыкание на масках класса Masks: унарные действия и, если велено, И и ИЛИ.
    И и ИЛИ над масками - это «и» и «или» побитово, поэтому они встроены прямо в цикл."""
    n, full = M.n, M.full
    seen, fresh = set(gens), list(gens)
    while fresh:
        new, pool = [], list(seen)
        for a in fresh:
            for u in unaries:
                c = u(a)
                if c not in seen:
                    seen.add(c)
                    new.append(c)
            if not (with_and or with_or):
                continue
            a1, a0 = a >> n, a & full
            for b in pool:
                if with_and:
                    c = (a1 & b >> n) << n | a0 & b & full
                    if c not in seen:
                        seen.add(c)
                        new.append(c)
                if with_or:
                    c = (a1 | b >> n) << n | (a0 | b & full) & full
                    if c not in seen:
                        seen.add(c)
                        new.append(c)
        fresh = new
    return seen


def letters_used(M, a):
    """На каких буквах действие действительно зависит."""
    v, used = M.vec(a), set()
    for j in range(M.k):
        stride = 3 ** (M.k - 1 - j)
        if any(v[i] != v[i + stride] for i in range(M.n) if (i // stride) % 3 != 2):
            used.add(j)
    return used


def monotone(M, a):
    v = M.vec(a)
    return all(v[i] <= v[j]
               for i, e in enumerate(M.envs) for j, f in enumerate(M.envs)
               if all(p <= q for p, q in zip(e, f)))


def dnf_all(M, windows):
    """Рецепт В.4, применённый к каждому действию M.k букв:
    для клеток, где ответ не −1: (окошко x ∧ окошко y ∧ … ∧ ответ), всё - через ИЛИ.
    windows[j][v] - маска окошка буквы j для значения v."""
    const = {v: M.const(v) for v in TRITS}
    total = mismatches = 0
    for digits in product(TRITS, repeat=M.n):
        total += 1
        g = const[-1]
        for i, v in enumerate(digits):
            if v == -1:
                continue
            w = const[1]
            for j in range(M.k):
                w = M.AND(w, windows[j][M.envs[i][j]])
            g = M.OR(g, M.AND(w, const[v]))
        mismatches += g != M.key(digits)
    return total, mismatches


# ------------------------------------------------------------------ таблицы и векторы главы
def check_tables(tables):
    """Все таблицы главы: заголовки, порядок строк и столбцов, каждая клетка."""
    section("Таблицы главы")
    info = {}

    def verdict(title, t, rows_v, expect, extra=True):
        cols = [to_int(c) for c in t["header"][1:]]
        bad = []
        for row, rv in zip(t["rows"], rows_v):
            for c, cell in zip(cols, row[1:]):
                want = expect(rv, c)
                if want is not None and to_int(cell) != want:
                    bad.append("строка «%s», столбец %s: стоит %s, должно быть %s"
                               % (row[0].replace("**", ""), fmt(c), cell, fmt(want)))
        shape = cols == list(TRITS) and len(t["rows"]) == 3 and all(len(r) == 4 for r in t["rows"])
        ok = extra and shape and not bad
        report("OK" if ok else "РАСХОЖДЕНИЕ", title,
               "" if ok else "; ".join(bad) or "столбцы идут не −1, 0, 1 или в таблице не 3 строки по 3 клетки")
        return cols

    # В.1 - согласие
    t = table_by(tables, "согласие")
    xs = [to_int(r[0]) for r in t["rows"]]
    verdict("В.1: таблица согласия - столбцы и строки идут −1, 0, 1; все 9 клеток по правилу «одинаково - это значение, разное - 0»",
            t, xs, lambda x, c: soglasie(x, c), xs == list(TRITS))
    info["согласие"] = t

    # В.2 - основание: строки - x, столбцы - b (действие несимметричное, подписи проверяем)
    t = table_by(tables, "основание")
    xs = [to_int(r[0]) for r in t["rows"]]
    named = all(h.startswith("b = ") for h in t["header"][1:]) and all(r[0].replace("**", "").startswith("x = ") for r in t["rows"])
    verdict("В.2: таблица основания - строки подписаны x, столбцы подписаны b (у основания порядок важен), обе оси идут −1, 0, 1; все 9 клеток по правилу «b = 1 - берём x, иначе 0»",
            t, xs, lambda x, c: osnovanie(x, c), named and xs == list(TRITS))
    info["основание"] = t

    # В.2 - подтвердить: строки - A, столбцы - y
    t = table_by(tables, "подтвердить")
    As = [to_int(r[0]) for r in t["rows"]]
    named = all(h.startswith("y = ") for h in t["header"][1:]) and all(r[0].replace("**", "").startswith("A = ") for r in t["rows"])
    verdict("В.2: таблица подтвердить - строки подписаны A, столбцы подписаны y, обе оси идут −1, 0, 1; все 9 клеток по правилу «да и не знаю не трогает; нет - только если лазейки точно нет»",
            t, As, lambda A, c: podtverdit(A, c), named and As == list(TRITS))
    info["подтвердить"] = t

    # В.3 и В.4 - таблицы «x | −1 | 0 | 1», в строках - действия от x
    for occurrence, title in ((1, "В.3: таблица ворот - ворота(x), возможно(x), не знаю?(x) на −1, 0, 1"),
                              (2, "В.4: таблица окошек - ворота(x), ворота(¬x), ¬ворота(x) ∧ ¬ворота(¬x) на −1, 0, 1")):
        t = table_by(tables, "x", occurrence)
        nodes = []
        for r in t["rows"]:
            try:
                nodes.append(parse_expr(r[0]))
            except ValueError as exc:
                nodes.append(None)
                report("РАСХОЖДЕНИЕ", title + " - строка «%s» не разбирается" % r[0], str(exc))
        cols = verdict(title, t, nodes, lambda nd, c: None if nd is None else ev(nd, {"x": c}))
        info["x%d" % occurrence] = (t, cols, nodes)

    t = table_by(tables, "x", 3)
    info["сдвиг"] = (t, [to_int(c) for c in t["header"][1:]])

    t = table_by(tables, "без чего")
    first = [r[0] for r in t["rows"]]
    report("OK" if first == ["без И", "без НЕ", "без ворот", "без 0"] else "РАСХОЖДЕНИЕ",
           "В.4: в таблице замков четыре строки и идут они в порядке: без И, без НЕ, без ворот, без 0",
           "" if first == ["без И", "без НЕ", "без ворот", "без 0"] else str(first))
    info["замки"] = t
    return info


def window_nodes(t, cols, nodes):
    """Окошки из таблицы: {значение x: выражение строки, которая горит (даёт 1) на этом значении}."""
    out = {}
    for nd in nodes:
        if nd is None:
            continue
        vals = values(nd, ("x",))
        if vals.count(1) == 1 and all(v == -1 for v in vals if v != 1):
            out[cols[vals.index(1)]] = nd
    return out


LABEL_RE = re.compile(r"^окошко для ([" + MINUS + r"]?1|0), ∧ ([01])$")


def label_node(label, windows):
    """Подпись «окошко для −1, ∧ 0» -> выражение «окошко ∧ 0»."""
    m = LABEL_RE.match(label)
    if not m:
        return None
    v = int(m.group(1).replace(MINUS, "-"))
    return ("∧", windows[v], ("const", int(m.group(2)))) if v in windows else None


def check_vectors(text, tables, expect):
    """Все векторы главы против таблиц и формул. expect(подпись) -> выражение с буквой x или None."""
    section("Векторы главы")
    for lineno, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("|"):
            continue
        for m in re.finditer(r"(?<=[\s:])\(([" + MINUS + r"-]?[01])(?:, (?:[" + MINUS + r"-]?[01]))+\)", line):
            # вектор начинается после пробела или двоеточия; «(1, 0)» после имени действия - аргументы
            vals = tuple(int(v.replace(MINUS, "-")) for v in re.findall(r"[" + MINUS + r"-]?[01]", m.group(0)))
            if len(vals) == 9:
                above = [t for t in tables if t["line"] < lineno]
                want = flat(above[-1]) if above else None
                ok = "строка за строкой" in line and bool(above) and vals == want
                report("OK" if ok else "РАСХОЖДЕНИЕ",
                       "строка %d: вектор %s = таблица «%s» строка за строкой"
                       % (lineno, fmt(vals), above[-1]["header"][0] if above else "?"),
                       "" if ok else "в таблице %s" % fmt(want))
                continue
            cut = max(line.rfind(";", 0, m.start()), line.rfind(":", 0, m.start())) + 1
            label = line[cut:m.start()].strip()
            nd = expect(label)
            if nd is None:
                report("РАСХОЖДЕНИЕ", "строка %d: вектор %s - подпись не разбирается: «%s»" % (lineno, fmt(vals), label))
                continue
            want = tuple(values(nd, ("x",)))
            ok = vals == want
            report("OK" if ok else "РАСХОЖДЕНИЕ", "строка %d: %s: вектор %s" % (lineno, label, fmt(vals)),
                   "" if ok else "по формуле выходит %s" % fmt(want))


# ------------------------------------------------------------------ цепочки формул из текста
def extract_chains(text):
    """Все цепочки «выражение = выражение = …» вне таблиц: (номер строки, запись, части или None)."""
    out = []
    for lineno, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("|"):
            continue
        for run in formula_runs(line.replace("**", "")):
            # «x = 1» и «(b = 0)» - не формулы, а условия примера: ждём действия или имени действия
            if ("=" not in run or run[0] == "=" or run[-1] == "="
                    or not any(t in FUNCS or t in OPS for t in run)):
                continue
            s = render(run)
            try:
                out.append((lineno, s, parse_chain(s)))
            except ValueError as exc:
                out.append((lineno, s, None))
                report("РАСХОЖДЕНИЕ", "строка %d: цепочка не разбирается: %s" % (lineno, s), str(exc))
    return out


def check_chains(chains):
    """Каждая цепочка: все части равны - на всех наборах своих букв, а без букв - просто равны."""
    section("Цепочки формул из текста")
    n_ok = 0
    for lineno, s, parts in chains:
        if parts is None:
            continue
        vs = tuple(sorted(set().union(*[vars_of(p) for p in parts])))
        bad = [e for e in product(TRITS, repeat=len(vs))
               if len({ev(p, dict(zip(vs, e))) for p in parts}) != 1]
        tag = " (на всех %d наборах)" % 3 ** len(vs) if vs else ""
        good = not bad
        n_ok += good
        report("OK" if good else "РАСХОЖДЕНИЕ", "строка %d: %s%s" % (lineno, s, tag),
               "" if good else "; ".join(", ".join("%s = %s" % (v, fmt(x)) for v, x in zip(vs, e)) + ": " +
                                          " = ".join(fmt(ev(p, dict(zip(vs, e)))) for p in parts) for e in bad))
    report("OK" if chains else "РАСХОЖДЕНИЕ",
           "вне таблиц найдено цепочек формул: %d, из них сошлось: %d" % (len(chains), n_ok))


def find_chain(chains, start):
    """Первая цепочка, запись которой начинается со start."""
    for lineno, s, parts in chains:
        if s.startswith(start):
            return lineno, s, parts
    raise LookupError("нет формулы: " + start)


# ------------------------------------------------------------------ текст главы
def check_text(text):
    """Всё, что вынимается из текста: таблицы, векторы, формулы, примеры, числа.
    Возвращает словарь для тяжёлого перебора (check_math)."""
    tables = parse_tables(text)
    info = check_tables(tables)
    chains = extract_chains(text)
    check_chains(chains)
    facts = {}

    # ------------------------------------------------------------ векторы
    t4, cols4, nodes4 = info["x2"]
    windows = window_nodes(t4, cols4, nodes4)
    _, _, parts_sdvig = find_chain(chains, "сдвиг(x) = ")
    formula_sdvig = parts_sdvig[1]
    disjuncts = formula_sdvig[1:] if formula_sdvig[0] == "∨" else []

    def expect(label):
        try:
            return parse_expr(label)
        except ValueError:
            pass
        if label == "ИЛИ - сдвиг":
            return ("call", "сдвиг", [("var", "x")])
        return label_node(label, windows)

    check_vectors(text, tables, expect)

    # ------------------------------------------------------------ В.1
    section("В.1. Согласие")
    ok = (all(soglasie(v, v) == v for v in TRITS)
          and all(soglasie(x, y) == 0 for x in TRITS for y in TRITS if x != y)
          and said(text, "По диагонали стоят −1, 0, 1: двое сказали одно и то же - его и берём. Вне диагонали - одни нули."))
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.1: «по диагонали −1, 0, 1 … вне диагонали - одни нули»; строка 1 таблицы: согласие(1, 0) = 0, согласие(1, 1) = 1")
    bad, n3 = [], 0
    for triple in product(TRITS, repeat=3):
        n3 += 1
        want = triple[0] if len(set(triple)) == 1 else 0
        for p in set(permutations(triple)):
            if soglasie(soglasie(p[0], p[1]), p[2]) != want or soglasie(p[0], soglasie(p[1], p[2])) != want:
                bad.append(p)
    ok = (not bad and n3 == 27 and said(
        text, "Программа перебрала все 27 наборов: выходит общее значение, если все трое сказали одно, и 0, если хоть один сказал другое. В каком порядке сводить - тоже не важно."))
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.1: «троих тоже можно» - на всех 27 наборах выходит общее значение, если все трое сказали одно, иначе 0; порядок и скобки не важны (6 порядков, 2 расстановки скобок)",
           "" if ok else "расхождений: %d, например %s" % (len(bad), fmt(bad[0]) if bad else ""))
    ok = all(soglasie(x, neg(x)) == 0 for x in TRITS)
    report("OK" if ok else "РАСХОЖДЕНИЕ", "В.1: «сам с собой в споре» - согласие(x, ¬x) = 0 при всех трёх x")

    # ------------------------------------------------------------ В.2
    section("В.2. Основание и подтвердить")
    rows = [[to_int(c) for c in r[1:]] for r in info["основание"]["rows"]]
    ok = all(r[0] == 0 and r[1] == 0 for r in rows) and [r[2] for r in rows] == list(TRITS)
    report("OK" if ok else "РАСХОЖДЕНИЕ", "В.2: «два левых столбца - одни нули, правый столбец просто повторяет x»")
    ok = all(osnovanie(x, b) in (x, 0) for x in TRITS for b in TRITS) and all(osnovanie(0, b) == 0 for b in TRITS)
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.2: «основание выдаёт либо x, либо 0; не может сделать из 0 единицу и перевернуть «да» в «нет»» - на всех 9 наборах")
    ok = all(osnovanie(osnovanie(x, a), b) == osnovanie(x, AND(a, b)) == osnovanie(osnovanie(x, b), a)
             for x, a, b in product(TRITS, repeat=3))
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.2: «два основания подряд - это одно основание, но нужны оба; в каком порядке проверять - не важно» - на всех 27 наборах")
    rows = [[to_int(c) for c in r[1:]] for r in info["подтвердить"]["rows"]]
    ok = rows == [[-1, 0, 0], [0, 0, 0], [1, 1, 1]] and said(
        text, "«Да» и «не знаю» подтвердить не трогает. А «нет» остаётся «нет», только если лазейки точно нет. Во всех остальных случаях - «не знаю».")
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.2: таблица подтвердить - «да» и «не знаю» не трогает; «нет» остаётся «нет» только если лазейки точно нет, иначе «не знаю»")
    ok = (OR(-1, 0), -1, podtverdit(-1, -1), podtverdit(-1, 0), podtverdit(-1, 1)) == (0, -1, -1, 0, 0) and said(
        text, "Подтвердить - ровно посередине: подтверждённое «нет» оставляет, неподтверждённое делает «не знаю».")
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.2: «ровно посередине»: A ∨ 0 превращает в 0 и подтверждённое «нет» (−1 ∨ 0 = 0), A пропускает и неподтверждённое, подтвердить даёт −1 и 0")
    ok = (all(osnovanie(x, b) == podtverdit(AND(x, b), neg(b)) for x, b in product(TRITS, repeat=2))
          and all(soglasie(x, y) == podtverdit(AND(x, y), OR(x, y)) for x, y in product(TRITS, repeat=2))
          and said(text, "основание(x, b) = подтвердить(x ∧ b, ¬b).", "согласие(x, y) = подтвердить(x ∧ y, x ∨ y)."))
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.2: основание и согласие через подтвердить - совпадают с таблицами на всех девяти наборах")

    # лазейка в согласии: подпись вопроса против того, что считает x ∨ y
    if said(text, "Лазейка - «кто-то сказал не \"нет\"?»."):
        literal = lambda x, y: 1 if (x != -1 or y != -1) else -1     # буквальный ответ на вопрос подписи
        off = [(x, y) for x, y in product(TRITS, repeat=2) if literal(x, y) != OR(x, y)]
        report("ЗАМЕЧАНИЕ" if off else "OK",
               "В.2: лазейка согласия подписана «кто-то сказал не \"нет\"?», а считается как x ∨ y - подпись расходится со значением в %d клетках из 9"
               % len(off),
               "формула согласия верна. Но в клетках %s один сказал «не знаю» - это не «нет», и по подписи ответ был бы «да» (1), "
               "а x ∨ y даёт 0, «не знаем». Итог от этого не меняется: подтвердить(−1, 1) = подтвердить(−1, 0) = 0"
               % ", ".join("(x, y) = %s" % fmt(p) for p in off))
    else:
        report("РАСХОЖДЕНИЕ", "В.2: не найдена подпись лазейки «кто-то сказал не \"нет\"?»")

    # ------------------------------------------------------------ В.3
    section("В.3. Ворота")
    t3, cols3, nodes3 = info["x1"]
    cells = [[to_int(c) for c in r[1:]] for r in t3["rows"]]
    ok = all(c in (-1, 1) for r in cells for c in r) and said(text, "В каждой строке только 1 и −1. Нулей нет")
    report("OK" if ok else "РАСХОЖДЕНИЕ", "В.3: «в каждой строке только 1 и −1, нулей нет»")
    triple = (vorota, lambda x: vorota(neg(x)), ne_znayu)
    ok = all(sum(f(x) == 1 for f in triple) == 1 for x in TRITS) and said(text, "При любом x ровно одно из трёх даёт 1")
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.3: из ворота(x), ворота(¬x) и не знаю?(x) при любом x ровно одно даёт 1")
    printed = [sum(r[i] == 1 for r in cells) for i in range(3)]
    if said(text, "Посмотрите на столбцы таблицы."):
        ok = printed == [1, 1, 1]
        report("OK" if ok else "РАСХОЖДЕНИЕ",
               "В.3: «посмотрите на столбцы таблицы» - единиц в столбцах напечатанной таблицы (ворота, возможно, не знаю?): %s" % fmt(tuple(printed)),
               "" if ok else "в столбце x = −1 единиц нет вовсе, в столбцах x = 0 и x = 1 - по две: "
                             "строки «ворота от ¬x» в таблице нет, там «возможно(x)»; столбцы: %s"
                             % "; ".join("x = %s: %s" % (fmt(c), fmt(tuple(r[i] for r in cells))) for i, c in enumerate(cols3)))
    else:
        report("РАСХОЖДЕНИЕ", "В.3: не найдена фраза «Посмотрите на столбцы таблицы»")
    ok = all(vozmozhno(x) == neg(vorota(neg(x))) for x in TRITS) and said(text, "возможно(x) = ¬ворота(¬x).")
    report("OK" if ok else "РАСХОЖДЕНИЕ", "В.3: «возможно - это ворота, вывернутые наизнанку»: возможно(x) = ¬ворота(¬x) на всех трёх x")
    ok = (vorota(0) == vorota(-1) == -1 and neg(vorota(0)) == 1 and vorota(neg(0)) == -1
          and said(text, "Ворота съедают 0: ворота(0) = ворота(−1)."))
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.3: «НЕ после ворот»: ворота(0) = −1, ¬(−1) = 1; «сначала НЕ, потом ворота»: ворота(¬0) = −1; ворота съедают 0")

    # ------------------------------------------------------------ В.4: окошки и сдвиг
    section("В.4. Окошки и сдвиг")
    ok = (sorted(windows) == list(TRITS) and [windows.get(v) for v in (1, -1, 0)] == list(nodes4)
          and said(text, "Первая строка - окошко для 1. Вторая - для −1. Третья - для 0: оно горит, когда погасли оба первых."))
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.4: каждое окошко горит (даёт 1) только на своём значении x; первая строка - для 1, вторая - для −1, третья - для 0")
    ok = (sorted(windows) == list(TRITS) and all(
        ev(windows[0], {"x": x}) == (1 if ev(windows[1], {"x": x}) == -1 and ev(windows[-1], {"x": x}) == -1 else -1)
        for x in TRITS))
    report("OK" if ok else "РАСХОЖДЕНИЕ", "В.4: «оно горит, когда погасли оба первых» - окошко для 0")
    ok = said(text, "Пример - сдвиг по кругу: −1 → 0, 0 → 1, 1 → −1.") and [sdvig(x) for x in TRITS] == [0, 1, -1]
    report("OK" if ok else "РАСХОЖДЕНИЕ", "В.4: «сдвиг по кругу: −1 → 0, 0 → 1, 1 → −1» - это вектор (0, 1, −1)")
    ok = values(formula_sdvig, ("x",)) == [sdvig(x) for x in TRITS]
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.4: формула сдвиг(x) = (ворота(¬x) ∧ 0) ∨ (¬ворота(x) ∧ ¬ворота(¬x) ∧ 1) даёт (0, 1, −1)")
    rows6 = [[to_int(c) for c in r[1:]] for r in info["сдвиг"][0]["rows"]]
    ok = rows6[2] == [sdvig(x) for x in TRITS]
    report("OK" if ok else "РАСХОЖДЕНИЕ", "В.4: таблица сдвига, строка «ИЛИ - сдвиг» = (0, 1, −1) - «Сошлось»")
    ok = (len(disjuncts) == 2 and values(disjuncts[0], ("x",)) == [0, -1, -1]
          and values(disjuncts[1], ("x",)) == [-1, 1, -1]
          and said(text, "Ответ не −1 в двух клетках: при x = −1 (ответ 0) и при x = 0 (ответ 1)."))
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.4: в формуле сдвига два слагаемых, (0, −1, −1) и (−1, 1, −1), - ровно две клетки, где ответ не −1")
    ok = (len(disjuncts) == 2 and rows6[0] == values(disjuncts[0], ("x",)) and rows6[1] == values(disjuncts[1], ("x",))
          and rows6[2] == [OR(a, b) for a, b in zip(rows6[0], rows6[1])])
    report("OK" if ok else "РАСХОЖДЕНИЕ", "В.4: таблица сдвига - две строки-слагаемые и их ИЛИ")
    labels6 = [label_node(r[0], windows) for r in info["сдвиг"][0]["rows"][:2]]
    ok = (all(nd is not None for nd in labels6) and sorted(windows) == list(TRITS)
          and [values(nd, ("x",)) for nd in labels6] == rows6[:2]
          and disjuncts[0] == labels6[0] and disjuncts[1] == labels6[1])
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.4: строки сдвига - это «окошко для −1 ∧ 0» и «окошко для 0 ∧ 1», и в формуле стоят они же (рецепт: окошко клетки ∧ ответ)")

    # ------------------------------------------------------------ В.4: что сказано про биты
    section("В.4. Биты")
    envs_bit = list(product(BITS, repeat=2))
    Xb, Yb = tuple(e[0] for e in envs_bit), tuple(e[1] for e in envs_bit)
    bAND = lambda a, b: tuple(min(p, q) for p, q in zip(a, b))
    bOR = lambda a, b: tuple(max(p, q) for p, q in zip(a, b))
    bNOT = lambda a: tuple(1 - v for v in a)
    bSH = lambda a, b: bNOT(bAND(a, b))
    all_bits = {tuple(int((code >> i) & 1) for i in range(4)) for code in range(16)}
    closures = {
        "{И, ИЛИ, НЕ}": saturate([Xb, Yb], [bNOT], [(bAND, True), (bOR, True)]),
        "{И, НЕ}": saturate([Xb, Yb], [bNOT], [(bAND, True)]),
        "{ИЛИ, НЕ}": saturate([Xb, Yb], [bNOT], [(bOR, True)]),
        "{штрих Шеффера}": saturate([Xb, Yb], [], [(bSH, True)]),
        "{И, ИЛИ} - без НЕ": saturate([Xb, Yb], [], [(bAND, True), (bOR, True)]),
    }
    ok = all(closures[n] == all_bits for n in ("{И, ИЛИ, НЕ}", "{И, НЕ}", "{ИЛИ, НЕ}", "{штрих Шеффера}")) \
        and closures["{И, ИЛИ} - без НЕ"] != all_bits and said(
            text, "Для битов {И, ИЛИ, НЕ} - полная система.", "Значит, {И, НЕ} - базис. Так же и {ИЛИ, НЕ}.",
            "А можно обойтись вообще одним действием - штрихом Шеффера x | y = ¬(x ∧ y).",
            "Без НЕ не обойтись.")
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.4: для битов из И, ИЛИ, НЕ; из И и НЕ; из ИЛИ и НЕ; из одного штриха Шеффера - собираются все 16 действий двух букв; без НЕ - только %d из 16"
           % len(closures["{И, ИЛИ} - без НЕ"]))
    ok = all(ev(("∨", ("var", "x"), ("¬", ("var", "x"))), {"x": b}, "bit") == 1
             and ev(("∧", ("var", "x"), ("¬", ("var", "x"))), {"x": b}, "bit") == 0 for b in BITS)
    report("OK" if ok else "РАСХОЖДЕНИЕ", "В.4: для битов «да» собирается как x ∨ ¬x, «нет» - как x ∧ ¬x (числа отдельно не нужны)")
    ok = bAND((0,), (0,)) == (0,) and bOR((0,), (0,)) == (0,) and bNOT((0,)) == (1,)
    report("OK" if ok else "РАСХОЖДЕНИЕ", "В.4: «без НЕ: если на вход И и ИЛИ подать одни «нет», выйдет тоже «нет». А НЕ из «нет» делает «да»»")
    ok = AND(0, neg(0)) == 0 and OR(0, neg(0)) == 0 and OR(0, 0) == 0 and neg(0) == 0
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.4: «0 ∧ 0 = 0, 0 ∨ 0 = 0, ¬0 = 0; даже x ∨ ¬x теперь не «да»: при x = 0 оно даёт 0»")
    _, _, p_dm = find_chain(chains, "x ∨ y = ¬(¬x ∧ ¬y)")
    _, _, p_sh = find_chain(chains, "x | y = ¬(x ∧ y)")
    ok = all(len({ev(p, dict(zip("xy", e)), "bit") for p in chain}) == 1
             for chain in (p_dm, p_sh) for e in envs_bit)
    report("OK" if ok else "РАСХОЖДЕНИЕ", "В.4: для битов x ∨ y = ¬(¬x ∧ ¬y) и x | y = ¬(x ∧ y)")

    # ------------------------------------------------------------ числа главы
    section("Числа главы и 11 действий")
    M1 = Masks(1)
    X1 = M1.letter(0)
    consts = [M1.const(c) for c in TRITS]
    eleven = close_masks(M1, [X1] + consts, [M1.NEG], True, True)
    bare = close_masks(M1, [X1], [M1.NEG], True, True)
    pm = close_masks(M1, [X1, consts[2], consts[0]], [M1.NEG], True, True)      # с числами −1 и 1, но без 0
    with_new = saturate([X1] + consts, [M1.NEG],
                        [(M1.AND, True), (M1.OR, True), (M1.binary(soglasie), True),
                         (M1.binary(osnovanie), False), (M1.binary(podtverdit), False)])
    facts.update(M1=M1, M2=Masks(2), eleven=eleven, bare=bare, with_new=with_new, consts=consts,
                 windows=windows, X1=X1)
    flat_text = re.sub(r"\s+", " ", text)
    numbers = [
        ("В.4: «Всего 3 · 3 · 3 = 27»", "Всего 3 · 3 · 3 = %d" % 3 ** 3),
        ("В.4: «3⁹ = 19 683»", "3⁹ = %s" % num(3 ** 9)),
        ("В.4: «С двумя буквами клеток девять»", "С двумя буквами клеток девять"),
        ("В.1: «Программа перебрала все 27 наборов»", "Программа перебрала все %d наборов" % 3 ** 3),
        ("В.2: «Программа проверила это на всех 27 наборах»", "Программа проверила это на всех %d наборах" % 3 ** 3),
        ("В.1 и В.2: «на всех девяти наборах» - трижды", "на всех девяти наборах"),
        ("В.3: «Программа проверила на всех трёх x»", "Программа проверила на всех трёх x"),
        ("В.3: «Из 27 возможных действий с одной буквой получилось 11»",
         "Из %d возможных действий с одной буквой получилось %d" % (3 ** 3, len(eleven))),
        ("В.4: «Программа собрала всё, что можно, - вышло 11 действий из 27»",
         "Программа собрала всё, что можно, - вышло %d действий из 27" % len(eleven)),
        ("В.4: «С ними выходят те же 11 действий из 27»", "С ними выходят те же %d действий из 27" % len(with_new)),
        ("В.4: «Программа собрала так все 19 683 действия и каждое сверила с его таблицей»",
         "Программа собрала так все %s действия и каждое сверила с его таблицей" % num(3 ** 9)),
        ("В.4: «четыре замка» в строке «Проверено программой»", "четыре замка"),
    ]
    counts = {"на всех девяти наборах": 3}
    for what, phrase in numbers:
        n = counts.get(phrase, 1)            # сколько раз фраза должна стоять в главе
        found = flat_text.count(phrase)
        ok = found == n
        report("OK" if ok else "РАСХОЖДЕНИЕ", what, "" if ok else "фраза «%s» найдена %d раз, а нужно %d" % (phrase, found, n))
    ok = len(info["замки"]["rows"]) == 4
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.4: «четыре замка» - в таблице замков действительно %d строки" % len(info["замки"]["rows"]))

    non_const = [a for a in eleven if a not in consts]
    ok = len(eleven) == 11 and len(non_const) == 8 and all(M1.vec(a)[1] == 0 for a in non_const)
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.3: «из буквы x, чисел и И, ИЛИ, НЕ получилось 11 действий, и у всех при x = 0 выходит 0 - если только это не просто число»: "
           "%d действий, из них 3 числа и %d остальных, у всех остальных на x = 0 выходит 0" % (len(eleven), len(non_const)))
    via_zero = sorted(a for a in eleven if a not in consts and a not in pm)
    ok = pm == bare | {consts[2], consts[0]} and not via_zero
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.4: «число либо так и остаётся числом, либо проглатывается» - для чисел −1 и 1 так и есть: с ними выходит всего %d, новых нет"
           % len(pm),
           "а вот число 0 не проглатывается: без чисел выходит всего %d, со всеми числами %d - число 0 даёт ещё %d действия: %s; "
           "например, x ∧ 0 = %s - это не x и не 0"
           % (len(bare), len(eleven), len(via_zero), ", ".join(fmt(M1.vec(a)) for a in via_zero),
              fmt(M1.vec(M1.AND(X1, consts[1])))))
    gates = {"ворота": M1.unary(vorota)(X1), "возможно": M1.unary(vozmozhno)(X1), "не знаю?": M1.unary(ne_znayu)(X1)}
    ok = (all(g not in eleven for g in gates.values()) and vorota(0) == -1 and vozmozhno(0) == 1 and ne_znayu(0) == 1
          and said(text, "ворота(0) = −1, возможно(0) = 1, не знаю?(0) = 1. Значит, это действительно новые действия."))
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.3: ворота, возможно и «не знаю?» не собираются из буквы, чисел и И, ИЛИ, НЕ: их нет среди 11 действий, а из 0 все три делают не 0")
    ok = all(v in (-1, 1) for a in bare for i, v in enumerate(M1.vec(a)) if M1.envs[i][0] != 0)
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.1 и В.2: «из одних И, ИЛИ, НЕ нельзя: если на входе только 1 и −1, эти три действия выдают только 1 и −1, им неоткуда взять 0» - "
           "без чисел выходит всего %d, и все они на входах −1 и 1 выдают только −1 и 1" % len(bare))
    ok = with_new == eleven and all(M1.vec(a)[1] == 0 for a in with_new if a not in consts) \
        and soglasie(0, 0) == 0 and osnovanie(0, 0) == 0
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.4: «согласие и основание замок не открывают: с ними выходят те же 11 действий из 27» - с согласием, основанием и подтвердить выходит то же самое")
    names = sorted(set(re.findall(r"`(logika/[^`]+)`", text)))
    note("файлы автора, на которые ссылается глава (лежат вне папки): %s" % ", ".join(names))
    marked = [ln.strip()[:60] for ln in text.splitlines() if ln.startswith("Проверено программой")]
    report("OK" if len(marked) == 4 else "ЗАМЕЧАНИЕ", "строк «Проверено программой»: %d (по одной на раздел)" % len(marked))
    return facts


# ------------------------------------------------------------------ перебор: полнота, базис, замки
def check_math(facts, text):
    """Тяжёлый перебор двумя буквами: 19 683 действий по рецепту, четыре замка, другие ворота."""
    section("Перебор: 27 и 19 683 действий, базис, замки (две буквы)")
    M1, M2 = facts["M1"], facts["M2"]
    windows = facts["windows"]
    w1 = {v: M1.key(values(nd, ("x",))) for v, nd in windows.items()}
    w2 = [{v: M2.key([ev(nd, {"x": e[j]}) for e in M2.envs]) for v, nd in windows.items()} for j in range(2)]
    t0 = monotonic()
    total1, bad1 = dnf_all(M1, [w1])
    total2, bad2 = dnf_all(M2, w2)
    ok = (total1, bad1, total2, bad2) == (27, 0, 19683, 0)
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.4: по рецепту «окошко ∧ ответ, всё через ИЛИ» собраны все %d действия одной буквы и все %s действий двух букв, каждое сверено с таблицей; расхождений %d и %d (%.1f с)"
           % (total1, num(total2), bad1, bad2, monotonic() - t0))

    X, Y, Z = M2.letter(0), M2.letter(1), M2.const(0)
    NEG, GATE = M2.NEG, M2.GATE
    zero = M2.envs.index((0, 0))
    corner = [i for i, e in enumerate(M2.envs) if set(e) <= {-1, 1}]
    XY = M2.AND(X, Y)

    def corners_only(s):
        return all(v in (-1, 1) for a in s for i, v in enumerate(M2.vec(a)) if i in corner)

    locks = [
        ("без И", [X, Y, Z], [NEG, GATE], False, False,
         lambda s: XY not in s and all(len(letters_used(M2, a)) <= 1 for a in s),
         "каждое собранное действие зависит не более чем от одной буквы - соединить x и y нельзя"),
        ("без НЕ", [X, Y, Z], [GATE], True, False,
         lambda s: NEG(X) not in s and all(monotone(M2, a) for a in s),
         "все собранные действия монотонны: с ростом входа выход не уменьшается, а НЕ из 1 делает −1"),
        ("без ворот", [X, Y, Z], [NEG], True, True,
         lambda s: GATE(X) not in s and all(M2.vec(a)[zero] == 0 for a in s),
         "во всех собранных действиях из (0, 0) выходит 0 - получить из 0 что-то кроме 0 нельзя"),
        ("без 0", [X, Y], [NEG, GATE], True, True,
         lambda s: Z not in s and corners_only(s),
         "на −1 и 1 выходят только 1 и −1 - постоянное «не знаю» собрать нельзя"),
    ]
    sets = {}
    t0 = monotonic()
    for name, gens, un, with_and, with_or, holds, what in locks:
        sets[name] = close_masks(M2, gens, un, with_and, with_or)
        ok = holds(sets[name])
        report("OK" if ok else "РАСХОЖДЕНИЕ",
               "В.4: замок «%s»: из оставшихся деталей собирается %d действий двух букв из 19 683, и %s"
               % (name, len(sets[name]), what))
    note("четыре замка перебраны за %.1f с" % (monotonic() - t0))
    ok = (M2.AND(GATE(X), GATE(NEG(X))) == M2.const(-1) and NEG(M2.const(-1)) == M2.const(1)
          and M2.const(-1) in sets["без 0"]
          and said(text, "Числа −1 и 1 добавлять не нужно, они собираются сами: ворота(x) ∧ ворота(¬x) = −1 при любом x, а ¬(−1) = 1."))
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.4: «числа −1 и 1 добавлять не нужно, они собираются сами: ворота(x) ∧ ворота(¬x) = −1 при любом x, а ¬(−1) = 1» "
           "- число −1 собирается и без числа 0")
    ok = M2.const(0) not in sets["без 0"] and said(text, "А 0 нужен - иначе ответ 0 поставить нечем.")
    report("OK" if ok else "РАСХОЖДЕНИЕ",
           "В.4: «а 0 нужен - иначе ответ 0 поставить нечем»: без числа 0 постоянный 0 не собирается ни из чего (замок «без 0»)")
    with_zero = [a for a in sets["без 0"] if 0 in M2.vec(a)]
    ok = M2.const(0) in sets["без ворот"] and said(text, "без 0 | получить «не знаю»: из 1 и −1 выходят только 1 и −1")
    report("ЗАМЕЧАНИЕ" if ok and with_zero else ("OK" if ok else "РАСХОЖДЕНИЕ"),
           "В.4: замок «без 0» назван «получить «не знаю» нельзя» - но и без числа 0 из И, НЕ и ворот собирается %d действий из %d, "
           "в которых «не знаю» есть" % (len(with_zero), len(sets["без 0"])),
           "например, сама буква x: при x = 0 она даёт 0; нельзя другое: получить «не знаю» из входов −1 и 1 - и собрать постоянное «не знаю» "
           "(число 0 есть в замке «без ворот» и нет в замке «без 0»: %s)" % (M2.const(0) in sets["без ворот"] and M2.const(0) not in sets["без 0"]))

    # вместо ворот годятся «возможно» и «не знаю?»
    ALT = {"возможно": (vozmozhno, lambda v: neg(vozmozhno(neg(v))), "ворота(x) = ¬возможно(¬x)"),
           "не знаю?": (ne_znayu, lambda v: AND(v, neg(ne_znayu(v))), "ворота(x) = x ∧ ¬не знаю?(x)")}
    t0 = monotonic()
    for name, (own_fn, gate_v, how) in ALT.items():
        own = M2.unary(own_fn)

        def win(a, v):                      # окошко для значения v, собранное из новых ворот
            if v == 1:
                return gate_v(a)
            if v == -1:
                return gate_v(neg(a))
            return AND(neg(gate_v(a)), neg(gate_v(neg(a))))

        w = [{v: M2.key([win(e[j], v) for e in M2.envs]) for v in TRITS} for j in range(2)]
        total, bad = dnf_all(M2, w)
        parts = {
            "без И": close_masks(M2, [X, Y, Z], [NEG, own], False, False),
            "без НЕ": close_masks(M2, [X, Y, Z], [own], True, False),
            "без " + name: sets["без ворот"],
            "без 0": close_masks(M2, [X, Y], [NEG, own], True, True),
        }
        indep = (all(len(letters_used(M2, a)) <= 1 for a in parts["без И"])
                 and NEG(X) not in parts["без НЕ"]
                 and own(X) not in parts["без " + name]      # из 0 выходит не 0 - тот же замок, что у ворот
                 and Z not in parts["без 0"])
        same = all(vorota(v) == gate_v(v) for v in TRITS)
        ok = same and total == 19683 and bad == 0 and indep
        report("OK" if ok else "РАСХОЖДЕНИЕ",
               "В.4: вместо ворот годится «%s»: %s; по рецепту с новыми воротами собираются все %s действий двух букв, "
               "и ни одну деталь выбросить нельзя - тоже базис (без И - %d действий, без НЕ - %d, без «%s» - %d, без 0 - %d)"
               % (name, how, num(total), len(parts["без И"]), len(parts["без НЕ"]), name,
                  len(parts["без " + name]), len(parts["без 0"])),
               "" if ok else "ворота совпадают: %s; собрано %d, расхождений %d; базис: %s" % (same, total, bad, indep))
    note("два других базиса перебраны за %.1f с" % (monotonic() - t0))


# ------------------------------------------------------------------ сверка с другими главами
def check_others(text, others):
    section("Сверка с другими главами папки")
    A, B, G, D = (others.get(n, "") for n in OTHERS)

    # порядок строк и столбцов во всех числовых таблицах глав А и В
    for name, txt in (("A-osnova.md", A), ("V-dejstviya.md", text)):
        if not txt:
            continue
        heads = [(t["header"][0], [to_int(c) for c in t["header"][1:]])
                 for t in parse_tables(txt) if all(to_int(c) is not None for c in t["header"][1:])]
        bad = ["«%s»: %s" % (h, fmt(tuple(c))) for h, c in heads if c != list(TRITS)]
        report("OK" if heads and not bad else "РАСХОЖДЕНИЕ",
               "%s: столбцы всех числовых таблиц (%d штук) идут −1, 0, 1" % (name, len(heads)),
               "" if not bad else "не по порядку: " + "; ".join(bad))

    if A:
        ta = parse_tables(A)
        for first, fn, title in (("∧", AND, "И"), ("∨", OR, "ИЛИ")):
            t = table_by(ta, first)
            cols = [to_int(c) for c in t["header"][1:]]
            bad = [(r[0], c) for r in t["rows"] for c, cell in zip(cols, r[1:]) if fn(to_int(r[0]), c) != to_int(cell)]
            ok = cols == list(TRITS) and len(t["rows"]) == 3 and not bad
            report("OK" if ok else "РАСХОЖДЕНИЕ",
                   "А.1: таблица %s - «%s» из главы А, им считает и эта программа"
                   % (title, "берёт меньшее" if fn is AND else "берёт большее"))
        t = table_by(ta, "x")
        cols = [to_int(c) for c in t["header"][1:]]
        ok = cols == list(TRITS) and [to_int(c) for c in t["rows"][0][1:]] == [neg(c) for c in TRITS]
        report("OK" if ok else "РАСХОЖДЕНИЕ", "А.1: таблица НЕ - смена знака, ей считает и эта программа")
        t = table_by(ta, "x", 2)
        cols = [to_int(c) for c in t["header"][1:]]
        a_gate = [to_int(c) for c in t["rows"][0][1:]]
        ok = cols == list(TRITS) and a_gate == [vorota(c) for c in TRITS] and t["rows"][0][0] == "ворота"
        report("OK" if ok else "РАСХОЖДЕНИЕ",
               "А.2: таблица ворот совпадает с строкой «ворота(x)» из В.3: %s" % fmt(tuple(a_gate)))
        t = table_by(ta, "сказано")
        rows = [(to_int(r[0]), to_int(r[1]), to_int(r[3]), to_int(r[4])) for r in t["rows"]]
        ok = all(together == AND(s, v) and out == vorota(AND(s, v)) for s, v, together, out in rows)
        diff = [(s, v) for s, v, together, out in rows if together != osnovanie(s, v)]
        same_out = all(vorota(AND(s, v)) == vorota(osnovanie(s, v)) for s, v, together, out in rows)
        report("OK" if ok else "РАСХОЖДЕНИЕ",
               "А.2: «вместе = сказано ∧ верить» и «наружу = ворота(вместе)» - так и посчитано во всех 9 строках таблицы девяти вариантов")
        report("ЗАМЕЧАНИЕ" if diff else "OK",
               "В.2 «контрпример - И» против А.2 «вместе = сказано ∧ верить»: И и основание расходятся в %d строках из 9, для ворот разницы %s"
               % (len(diff), "нет" if same_out else "есть"),
               "у А.2 «вместе» = И: %s; основание из В.2 дало бы там 0; в главе А сказано: %s"
               % (", ".join("сказано %s, верить %s → вместе %s" % (fmt(s), fmt(v), fmt(AND(s, v))) for s, v in diff),
                  "«Это черновик»" if said(A, "Это черновик.") else "нет слов «это черновик»"))
    if B:
        m = re.search(r"x ∨ ¬x при x = 0 даёт ([^,]*)", B)
        ok = bool(m) and OR(0, neg(0)) == 0 and "0" in m.group(1)
        report("OK" if ok else "ЗАМЕЧАНИЕ", "Б.2: «x ∨ ¬x при x = 0 даёт 0» - как в В.4: «при x = 0 оно даёт 0»",
               "" if ok else "в главе Б такой фразы не найдено")
        dm = [ln.split("|")[1].strip() for ln in B.splitlines() if ln.startswith("|") and "де Моргана" in ln]
        ok = bool(dm) and all(len({ev(p, dict(zip("xy", e))) for p in parse_chain(law)}) == 1
                              for law in dm for e in product(TRITS, repeat=2))
        report("OK" if ok else "РАСХОЖДЕНИЕ",
               "Б.1: законы де Моргана из таблицы Б (%s) верны на тритах - на них опирается «ИЛИ лишнее» из В.4" % " и ".join(dm))
    arrows = {n: len(re.findall("→", t_)) for n, t_ in (("Б", B), ("Г", G), ("В", text))}
    ok = said(G, "очень осторожного человека") or not G
    report("ЗАМЕЧАНИЕ" if ok and G else "OK",
           "знак «→» в главах: Б - %d, Г - %d (везде «если, то»), В - %d (все три - в записи сдвига «−1 → 0, 0 → 1, 1 → −1»)"
           % (arrows["Б"], arrows["Г"], arrows["В"]))
    if said(text, "главное правило осторожного человека"):
        report("ЗАМЕЧАНИЕ" if not re.search(r"осторожн\w+ человек", text.replace("правило осторожного человека", "")) else "OK",
               "В.4: «главное правило осторожного человека» - кто такой осторожный человек, в главе В не сказано%s"
               % ("; в главе Г о нём тоже только обещание: «когда дойдём до очень осторожного человека»" if said(G, "очень осторожного человека") else ""))
    if D:
        ok = (said(D, "согласие - одинаково говорят, значит, это и берём; разное - 0;",
                   "основание - есть основание, значит, берём сказанное; нет - 0;")
              and all(osnovanie(x, -1) == 0 and osnovanie(x, 0) == 0 for x in TRITS))
        report("OK" if ok else "РАСХОЖДЕНИЕ", "Д.2: словесные определения согласия и основания - те же, что в В.1 и В.2")
        has = [n for n in OTHERS if n != "D-vremya.md" and "есть ли(" in others.get(n, "")]
        has += ["V-dejstviya.md"] if "есть ли(" in text else []
        if said(D, "«есть ли» - нашёл - 1"):
            report("ЗАМЕЧАНИЕ" if not has else "OK",
                   "Д.2: «может быть = есть ли(…)» - действие «есть ли» названо одним из «трёх готовых действий», а в главах А, Б, В и Г его нет",
                   "" if not has else "нашлось в: %s" % ", ".join(has))

    # отсылки, знак минус, служебные пометки
    refs = {}
    for lineno, line in enumerate(text.splitlines(), 1):
        for m in re.finditer(r"в конце шага [А-Я]|в [А-Я]\.\d|как в [А-Я]\.\d|см\.\s|в шаге [А-Я]|в разделе", line):
            refs[lineno] = line.strip()[max(0, m.start() - 35): m.end() + 12]
    for lineno, r in refs.items():
        note("строка %d: «…%s…»" % (lineno, r))
    report("ЗАМЕЧАНИЕ" if refs else "OK", "отсылок к другим разделам в тексте: %d" % len(refs))
    hyphens = [lineno for lineno, line in enumerate(text.splitlines(), 1)
               if re.search(r"(?<![\w\u0400-\u04ff])-\d", line)]
    report("OK" if not hyphens else "РАСХОЖДЕНИЕ", "все отрицательные числа записаны знаком − (U+2212), дефисов перед цифрами нет",
           "" if not hyphens else "строки: %s" % ", ".join(map(str, hyphens)))
    consts_vs_numbers = (
        len(re.findall(r"констант", text, re.I)), len(re.findall(r"\bчисл", text, re.I)),
        len(re.findall(r"числ", text, re.I)))
    note("слова для готовых чисел −1, 0, 1: «констант…» - %d раз, «числ…» - %d раз" % (consts_vs_numbers[0], consts_vs_numbers[2]))


# ------------------------------------------------------------------ самопроверка
def selftest(text, baseline):
    """Вносим в главу ошибку за ошибкой и смотрим, замечает ли их проверки текста.
    baseline - сколько расхождений в главе и без того (их самопроверка не в счёт)."""
    section("Самопроверка: внесённые ошибки должны быть замечены (кроме %d уже найденных в главе)" % baseline)
    saved = (dict(RESULTS), list(FAILS))
    mutations = [
        ("клетка таблицы согласия", "| **0** | 0 | 0 | 0 |", "| **0** | 0 | 0 | 1 |"),
        ("порядок столбцов", "| согласие | −1 | 0 | 1 |", "| согласие | 1 | 0 | −1 |"),
        ("подпись столбцов основания (b -> x)", "| основание | b = −1 | b = 0 | b = 1 |", "| основание | y = −1 | y = 0 | y = 1 |"),
        ("вектор согласия", "Вектором, строка за строкой: (−1, 0, 0, 0, 0, 0, 0, 0, 1).",
         "Вектором, строка за строкой: (−1, 0, 0, 0, 0, 0, 0, 0, 0)."),
        ("пример: 1 ∧ −1 = −1", "Попробуем И: 1 ∧ −1 = −1.", "Попробуем И: 1 ∧ −1 = 0."),
        ("тождество: НЕ насквозь", "¬основание(x, b) = основание(¬x, b)", "¬основание(x, b) = основание(¬x, ¬b)"),
        ("клетка таблицы ворот", "| возможно(x) | −1 | 1 | 1 |", "| возможно(x) | −1 | 0 | 1 |"),
        ("вектор «не знаю?»", "не знаю?(x) (−1, 1, −1).", "не знаю?(x) (−1, 1, 1)."),
        ("подпись строки сдвига", "| окошко для −1, ∧ 0 | 0 | −1 | −1 |", "| окошко для 1, ∧ 0 | 0 | −1 | −1 |"),
        ("число 11", "вышло 11 действий из 27", "вышло 12 действий из 27"),
        ("число 19 683", "3⁹ = 19 683", "3⁹ = 19 684"),
        ("сдвиг по кругу", "Пример - сдвиг по кругу: −1 → 0, 0 → 1, 1 → −1.", "Пример - сдвиг по кругу: −1 → 0, 0 → 1, 1 → 0."),
        ("согласие через подтвердить", "согласие(x, y) = подтвердить(x ∧ y, x ∨ y)", "согласие(x, y) = подтвердить(x ∧ y, x ∧ y)"),
        ("«ровно одно из трёх»", "При любом x ровно одно из трёх даёт 1", "При любых x ровно одно из трёх даёт 1"),
    ]
    n_caught, own = 0, {"OK": 0, "РАСХОЖДЕНИЕ": 0, "ЗАМЕЧАНИЕ": 0}
    for name, old, new in mutations:
        if old not in text:
            print("[ЗАМЕЧАНИЕ] %s - в главе нет строки для изменения" % name)
            own["ЗАМЕЧАНИЕ"] += 1
            continue
        reset()
        buf = StringIO()
        with redirect_stdout(buf):
            check_text(text.replace(old, new, 1))
        caught = len(FAILS) - baseline
        n_caught += bool(caught)
        if caught:
            print("[OK] %s - внесено, замечено (новых расхождений: %d)" % (name, caught))
            own["OK"] += 1
        else:
            print("[РАСХОЖДЕНИЕ] %s - внесено, но не замечено" % name)
            own["РАСХОЖДЕНИЕ"] += 1
            saved[1].append("самопроверка не заметила: " + name)
    RESULTS.update(saved[0])
    for k in own:
        RESULTS[k] += own[k]
    FAILS[:] = saved[1]
    print("замечено %d внесённых ошибок" % n_caught)


# ------------------------------------------------------------------ основная проверка
def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    chapter = args[0] if args else CHAPTER
    t0 = monotonic()
    reset()
    text = read_text(chapter)
    print("Глава: %s" % chapter)
    facts = check_text(text)
    check_math(facts, text)
    others = {}
    for name in OTHERS:
        try:
            others[name] = read_text(name)
        except OSError:
            others[name] = ""
    check_others(text, others)
    if "--selftest" in sys.argv:
        selftest(text, len(FAILS))
    section("Итог")
    print("Всего проверок: %d   OK: %d   РАСХОЖДЕНИЕ: %d   ЗАМЕЧАНИЕ: %d   (%.1f с)" % (
        sum(RESULTS.values()), RESULTS["OK"], RESULTS["РАСХОЖДЕНИЕ"], RESULTS["ЗАМЕЧАНИЕ"], monotonic() - t0))
    for f in FAILS:
        print("  РАСХОЖДЕНИЕ: " + f)
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
