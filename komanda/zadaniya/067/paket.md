# Задание 067: найди ошибки в трёх программах

Привет, Джо! Ты проверяющий. Код писала Марьям (Claude), кроме неё его никто не смотрел. Правило команды: автор и проверяющий - разные. Всё нужное лежит в этом файле, репозиторий не нужен. Код не переписывай: нужны находки, исправляет автор.

## Что это

У учителя большой журнал решений. Марьям часто задаёт ему вопрос, на который он уже ответил. Чтобы этого не было, сделана связка:

- `resheniya.pl` - база на Прологе: решения, слова учителя, место, темы, другие слова тем;
- `iskat.py` - на вопрос показывает сначала решения из базы, потом похожие места в файлах `.md`;
- `baza.py` - читает факты базы, записывает новое решение с замком, сверяет ответы Питона с настоящим Прологом;
- `resheniya_proverka.cjs` - запускает Пролог и сверяет слова учителя с файлами;
- `proba.py` и `voprosy.json` - опыт: 13 старых вопросов заданы разным поискам, вопрос задан репозиторию, каким он был до ответа.

## Что проверить

**А. Замок записи (`zapisat` в `baza.py`) - главное.** Он должен пускать в базу решение, только если слова учителя дословно стоят на названной строке файла. Найди, как записать в базу неверное и не получить отказа. И наоборот: какое верное решение он не пустит.

**Б. Чтение базы (`fakty`, `prochitat`).** Какой правильный факт Пролога Питон прочтёт неверно или пропустит? Поможет ли сверка `proverit` это заметить?

**В. Запись в базу (`vstavit`, `kavychki`).** Может ли после записи файл `.pl` сломаться или потерять старые факты? Смотри кавычки, обратную черту, пустые строки, повторный запуск, обрыв на середине.

**Г. Поиск (`iskat.py`).** Верно ли режутся файлы на записи и считаются номера строк (`razrezat`)? Верно ли посчитан BM25 (`vystroit`)? Что теряет `osnovy`? Не потеряет ли `est_reshenie` записи с решением?

**Д. Честность опыта (`proba.py`).** Выводы: указатель по двум файлам нашёл 5 из 13, `iskat.py` - тоже 5, обычный поиск по всему репозиторию - 0. Верно ли код считает то, что заявлено? Равны ли условия у разных поисков? Можно ли по такому опыту сделать такой вывод?

## Уже знаем, не трать на это время

- Прошлых чатов программа не видит.
- Замок не заметит, что прочитана только цитата, а не весь раздел, и что суть пересказана неверно.
- Тринадцати вопросов мало; правила отбора в `iskat.py` один раз менялись, когда ответы были уже известны.
- Синонимы, которых нет в базе, поиск не находит.

## Как отвечать

Каждая находка - отдельно, самые важные первыми:

1. **Где:** файл, слово (функция) и сама строка кода дословно.
2. **Вход:** точная команда или данные, на которых ломается.
3. **Должно быть / будет:** что ждём и что выйдет на деле.
4. **Чем плохо:** дорого (в базу попадёт неверное, пропадут данные, неверен вывод опыта) или дёшево.
5. **Уверенность:** 1 - проследил по коду шаг за шагом или запустил; 0 - подозреваю.

Правила:
- Запускал код - вставь вывод как есть. Не запускал - так и напиши: «не запускал». Предсказанный вывод за настоящий не выдавай.
- Не нашёл ошибок в пункте - напиши «не нашёл» и перечисли, что именно смотрел. Это не то же, что «ошибок нет».
- Не придумывай находки ради числа. Пять верных лучше двадцати сомнительных.
- Замечания о стиле и названиях не нужны.

В конце: три места, которые ты сам не смог проверить, и что для этого нужно.

---


## Файл `kolybel/baza.py`

~~~~python
"""Связка: Пролог - основная база (resheniya.pl), Питон читает её факты, ходит по файлам и пополняет. Учитель 26.12.2026 12:47.
Команды - в iskat.py. Правила вывода живут только в Прологе; что Питон читает связи так же, проверяет iskat.py --proverit."""
import json, re, subprocess
from pathlib import Path

BAZA = Path('kolybel/resheniya.pl')
ATOM = r"'(?:[^'\\]|\\.)*'|[а-яёa-z][а-яёА-ЯЁa-zA-Z0-9_]*"
# перед какой строкой базы вставлять новый факт: факты одного вида лежат вместе
MESTO_FAKTA = {'решили': '% про: ', 'про': '% зовут: ', 'зовут': '% уточняет: ', 'уточняет': '% не_решение: '}

# ---------- чтение фактов ----------
def golyj(a): return re.sub(r"\\(.)", r'\1', a[1:-1]) if a[0] == "'" else a

def fakty(tekst, imya, n):
    """fakty(текст, 'про', 2) -> [(решение, тема)]. Берёт только факты: у правил аргументы с большой буквы."""
    tekst = re.sub(r'^%.*$', '', tekst, flags=re.M)
    obr = rf"(?<![\w]){imya}\(\s*({ATOM})" + rf"\s*,\s*({ATOM})" * (n - 1) + r'\s*\)\s*\.'
    return [tuple(map(golyj, m.groups())) for m in re.finditer(obr, tekst)]

def prochitat(tekst):
    return dict(resheniya={f[0]: f[1:] for f in fakty(tekst, 'решили', 5)}, pro=fakty(tekst, 'про', 2),
                zovut=fakty(tekst, 'зовут', 2), novee=fakty(tekst, 'уточняет', 2))

def temy(b): return {t for _, t in b['pro']}

def po_slovu(b, slovo):
    """То же, что раньше/4 в Прологе: слово -> тема -> решения."""
    t = {x for s, x in b['zovut'] if s == slovo} | ({slovo} & temy(b))
    return {r for r, x in b['pro'] if x in t}

# ---------- замок: слова стоят на названной строке ----------
def zamok(uslovie, beda):
    if not uslovie: raise SystemExit('НЕ ЗАПИСАНО: ' + beda)

def zapis_na_stroke(razrezat, put, stroka):
    """Запись файла, внутри которой лежит эта строка."""
    p = Path(put); zamok(p.is_file(), f'нет файла {put}')
    for _, n, _, t in razrezat(put, p.read_text('utf-8')):
        if n <= stroka <= n + t.count('\n'): return t
    zamok(False, f'{put}:{stroka} - здесь нет записи')

# ---------- пополнение ----------
def kavychki(s): return "'" + s.replace('\\', '\\\\').replace("'", "\\'") + "'"

def vstavit(tekst, vid, stroki):
    i = tekst.index('\n' + MESTO_FAKTA[vid]) + 1
    return tekst[:i].rstrip('\n') + '\n' + '\n'.join(stroki) + '\n\n' + tekst[i:]

def zapisat(razrezat, imya, data, sut, slova, gde, spisok_tem, *eshche):
    """Новое решение. Темы через запятую, новая тема - с плюсом. Ещё: 'зовут=слово:тема;...' и 'уточняет=старое;...'"""
    tekst = BAZA.read_text('utf-8'); b = prochitat(tekst)
    zamok(re.fullmatch(r'[а-яё][а-яё0-9_]*', imya), 'имя - строчными русскими, цифры и _')
    zamok(imya not in b['resheniya'], f'{imya} уже есть: старое не правим, новое - новым именем и «уточняет»')
    zamok(re.fullmatch(r'20\d\d-\d\d-\d\d', data), 'дата - ГГГГ-ММ-ДД')
    zamok(sut.strip() and slova.strip() and '\n' not in sut + slova, 'пустая суть или слова, или перенос строки')
    m = re.fullmatch(r'(.+):(\d+)', gde); zamok(m, 'место - файл:строка')
    zapis = zapis_na_stroke(razrezat, m.group(1), int(m.group(2)))
    zamok(slova in zapis, f'слов «{slova}» нет на {gde}. Там: {zapis[:300]}')
    if re.fullmatch(r'р\d+', imya): zamok(zapis.startswith(f'| Р{imya[1:]} |'), f'на {gde} не строка Р{imya[1:]}')
    t = [x.strip() for x in spisok_tem.split(',')]
    novye = {x[1:] for x in t if x.startswith('+')}; t = [x.lstrip('+') for x in t]
    zamok(all(re.fullmatch(r'[а-яё][а-яё_]*', x) for x in t), 'тема - одно слово строчными')
    chuzhie = [x for x in t if x not in temy(b) | novye]
    zamok(not chuzhie, f'темы {chuzhie} нет. Есть: {", ".join(sorted(temy(b)))}. Новая - с плюсом')
    dop = dict(x.split('=', 1) for x in eshche); zamok(set(dop) <= {'зовут', 'уточняет'}, 'лишнее: ' + str(set(dop)))
    zovut = [tuple(x.rsplit(':', 1)) for x in dop.get('зовут', '').split(';') if x]
    zamok(all(len(x) == 2 and x[1] in temy(b) | set(t) for x in zovut), 'зовут=слово:тема, тема должна быть')
    starye = [x for x in dop.get('уточняет', '').split(';') if x]
    zamok(all(x in b['resheniya'] for x in starye), 'уточняет: такого решения в базе нет')
    tekst = vstavit(tekst, 'решили', [f"решили({imya}, '{data}', {kavychki(sut)},\n       {kavychki(slova)}, '{m.group(1)}')."])
    tekst = vstavit(tekst, 'про', [f'про({imya}, {x}).' for x in t])
    nado = [x for x in zovut if x not in b['zovut']]
    if nado: tekst = vstavit(tekst, 'зовут', [f'зовут({kavychki(s)}, {x}).' for s, x in nado])
    if starye: tekst = vstavit(tekst, 'уточняет', [f'уточняет({imya}, {x}).' for x in starye])
    zamok(imya in prochitat(tekst)['resheniya'], 'записанное не читается обратно')
    BAZA.write_text(tekst, 'utf-8')
    return zapis

# ---------- проверка настоящим Прологом ----------
def proverit(lib):
    """Тесты и слова учителя - resheniya_proverka.cjs; потом ответы Пролога и Питона на каждое слово базы."""
    r = subprocess.run(['node', 'kolybel/resheniya_proverka.cjs', lib, '--vse'], capture_output=True, text=True)
    glavnoe, _, svyazi = r.stdout.partition('СВЯЗИ '); print(glavnoe.strip() or r.stderr[-600:])
    if r.returncode or not svyazi: return False
    p = json.loads(svyazi); b = prochitat(BAZA.read_text('utf-8'))
    slova = {s for s, _ in b['zovut']} | temy(b)
    raznye = [s for s in slova | set(p) if set(p.get(s, [])) != po_slovu(b, s)]
    print(f'Пролог и Питон отвечают одинаково: {len(slova) - len(raznye)} слов из {len(slova)}', *raznye)
    return not raznye
~~~~

## Файл `kolybel/iskat.py`

~~~~python
#!/usr/bin/env python3
"""Прологовская база, указатель решений и поиск - одна программа. Учитель 26.12.2026 11:59 и 12:47.
Из корня ii-komanda:
  python3 -I kolybel/iskat.py "вопрос своими словами"      сначала Пролог, потом десять мест из файлов
  python3 -I kolybel/iskat.py "вопрос" 20                  первые двадцать
  python3 -I kolybel/iskat.py --polki                      что на какой полке лежит
  python3 -I kolybel/iskat.py --zapisat имя ГГГГ-ММ-ДД "суть" "слова учителя" файл:строка тема,+новая_тема ["зовут=слово:тема;..."] ["уточняет=старое;..."]
  python3 -I kolybel/iskat.py --proverit <drakon-graf>/site/experiments/prolog/lib   тесты настоящим Прологом
Прочла решение целиком - сразу --zapisat: в следующий раз Пролог подскажет и его, и другие слова.
Указатель собирается заново при каждом запуске: устареть не может, хранить нечего.
Ответ программы - места, а не «решали» или «не решали». Прошлых чатов она не видит."""
import math, re, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import baza as B

# ---------- полки: первая подошедшая; порядок важен ----------
MIMO = r'^(slovar|rezerv|istochniki)/|^forto-prolog/024-otvet-glm/|^komanda/(vstavka/den|zadaniya/proverki|chernoviki/teacher-workpad)/|^kolybel/proba/'
POLKI = [
    ('журнал решений',   r'^komanda/README\.md$|^resheniya/'),
    ('таблица Р',        r'^forto-prolog/sled-shagi\.md$'),
    ('вопросы учителю',  r'^forto-prolog/(voprosy-uchitelyu|otvety-start)\.md$'),
    ('свод и правила ОЧ', r'^logika/(arhiv/|[^/]+$)|^forto-prolog/pravila-ostorozhnogo|^komanda/zadaniya/045/|^komanda/vstavka/claude/|^pravila/OCH'),
    ('книга «Логика»',   r'^logika/kniga/'),
    ('модель и язык',    r'^pravila/|^forto-prolog/postanovka'),
    ('остальное',        r''),
]

CELIKOM = ('журнал решений', 'таблица Р', 'вопросы учителю')   # здесь решение - каждая запись
RAZDELOM = ('вопросы учителю',)                               # вопрос, варианты и ответ - одна запись

# ---------- нижний слой: слова ----------
def osnovy(t):
    """Слова от трёх букв - по первым шести буквам; Р47, О11 и числа (059, 26.12) - целиком."""
    t = t.lower().replace('ё', 'е')
    slova = [w[:6] for w in re.findall(r'[а-яa-z][а-яa-z0-9]*', t) if len(w) > 2 or re.fullmatch(r'р\d+', w)]
    return slova + re.findall(r'(?<![\w.])\d[\d.]*\d(?!\w)', t)

def polka(put): return next(n for n, r in POLKI if re.search(r, put))

def nuzhen(put): return put.endswith('.md') and not re.search(MIMO, put)

# ---------- средний слой: записи ----------
def razrezat(put, tekst):
    """Запись - строка таблицы, пункт или абзац; хранит номер строки и заголовок над собой."""
    vyhod, zag, kopim, nachalo = [], '', [], 0
    def sdat():
        if kopim: vyhod.append((put, nachalo, zag, '\n'.join(kopim)))
        kopim.clear()
    for n, s in enumerate(tekst.split('\n'), 1):
        z = re.match(r'#+ +(.*)', s)
        if z or not s.strip() or re.match(r'\||- |\d+\. ', s): sdat()
        if z: zag = z.group(1)
        if s.strip() and not re.fullmatch(r'[|\-: ]+', s):
            if not kopim: nachalo = n
            kopim.append(s)
    sdat()
    return vyhod

def skleit(zapisi):
    """Все куски под одним заголовком - одна запись. пример: вопрос 12 с вариантами и ответом; контрпример: строки журнала."""
    vyhod = []
    for z in zapisi:
        if vyhod and vyhod[-1][2] == z[2]: vyhod[-1] = (*vyhod[-1][:3], vyhod[-1][3] + '\n' + z[3])
        else: vyhod.append(z)
    return vyhod

def est_reshenie(t):
    """Знак решения: назван учитель или автор, есть дата и дословные слова или «решено», «принято»."""
    return bool(re.search(r'учител|автор', t, re.I) and re.search(r'(?<![\d.])\d{1,2}\.\d\d(?!\d)', t)
                and re.search(r'«[^»]+»|решен|принят|утвержд', t, re.I))

def ukazatel(fajly):
    """fajly: путь -> текст. Ответ: полка -> записи с решениями."""
    u = {n: [] for n, _ in POLKI}
    for p in sorted(fajly):
        if not nuzhen(p): continue
        n, z = polka(p), razrezat(p, fajly[p])
        if n in RAZDELOM: z = skleit(z)
        u[n] += z if n in CELIKOM else [x for x in z if est_reshenie(x[2] + ' ' + x[3])]
    return u

def vystroit(zapisi, vopros, eshche=()):
    """BM25: редкое слово дороже частого, длинная запись не выигрывает длиной. Ответ: (балл, запись).
    eshche - слова, которые подсказал Пролог: вес вдвое меньше, чем у слов самого вопроса."""
    meshki = [Counter(osnovy(z[2] + ' ' + z[3])) for z in zapisi]
    n = len(meshki); sred = sum(sum(m.values()) for m in meshki) / max(n, 1)
    bally = [0.0] * n
    svoi = set(osnovy(vopros))
    for w in svoi | set(eshche):
        df = sum(w in m for m in meshki)
        idf = math.log(1 + (n - df + .5) / (df + .5)) * (1 if w in svoi else .5)
        for i, m in enumerate(meshki):
            if w in m: bally[i] += idf * m[w] * 2.2 / (m[w] + 1.2 * (.25 + .75 * sum(m.values()) / sred))
    return sorted(((b, z) for b, z in zip(bally, zapisi) if b > 0), key=lambda x: -x[0])

# ---------- верхний слой ----------
def pohozhi(a, b):
    """номер - номера, базис - базиса. Короткие слова - только точно: «нет» и «нету» разные."""
    return a == b or (min(len(a), len(b)) >= 5 and a[:5] == b[:5])

def temy_voprosa(b, vopros):
    """Темы, чьё имя или другое слово есть в вопросе: тема -> сработавшие слова."""
    q = set(osnovy(vopros)); t = {}
    for slovo, tema in b['zovut'] + [(x, x) for x in sorted(B.temy(b))]:
        o = osnovy(slovo.replace('_', ' '))
        if o and all(any(pohozhi(x, y) for y in q) for x in o): t.setdefault(tema, []).append(slovo)
    return t

def podskazat(b, vopros):
    """Другие слова той же темы - из фактов зовут/2."""
    t = temy_voprosa(b, vopros)
    return {o for s, x in b['zovut'] if x in t for o in osnovy(s)} - set(osnovy(vopros))

def iz_prologa(b, vopros):
    """Решения базы: слова вопроса в сути и словах учителя, плюс тема; узкая тема весит больше широкой."""
    t = temy_voprosa(b, vopros)
    ves = {x: math.log(1 + len(b['resheniya']) / sum(y == x for _, y in b['pro'])) for x in t}
    bally = {z[0]: s for s, z in vystroit([(i, 0, '', f'{f[1]} {f[2]}') for i, f in b['resheniya'].items()], vopros)}
    for i, x in b['pro']:
        if x in ves: bally[i] = bally.get(i, 0) + ves[x]
    return sorted(bally, key=lambda i: (-bally[i], i))

def iskat(u, vopros, eshche=()):
    """По кругу: сначала лучшее с каждой полки, потом вторые. Большая полка не заслоняет малую."""
    ryady = [vystroit(z, vopros, eshche) for z in u.values()]
    vyhod = []
    for i in range(max(map(len, ryady), default=0)):
        vyhod += [z for _, z in sorted((r[i] for r in ryady if len(r) > i), key=lambda x: -x[0])]
    return vyhod

def s_diska(): return {p.as_posix(): p.read_text('utf-8', 'replace') for p in Path('.').rglob('*.md') if not p.as_posix().startswith('.')}

def pokazat_prolog(b, vopros):
    nashla = iz_prologa(b, vopros)
    print(f'=== Пролог: прочитано раньше, похожих {len(nashla)}, показаны первые пять ===')
    for i in nashla[:5]:
        data, sut, slova, mesto = b['resheniya'][i]
        novee = [n for n, s in b['novee'] if s == i]
        print(f'{i}, {data}: {sut}. «{slova}» -> {mesto}' + (f'; УТОЧНЕНО: {", ".join(novee)}' if novee else ''))

def glavnoe(a):
    if not Path('komanda/README.md').exists(): sys.exit('запускать из корня ii-komanda')
    if not a: sys.exit(__doc__)
    if a[0] == '--zapisat':
        if len(a) < 7: sys.exit(__doc__)
        print('Записано. Место целиком, прочесть до конца:\n' + B.zapisat(razrezat, *a[1:])); return
    if a[0] == '--proverit': sys.exit(0 if len(a) > 1 and B.proverit(a[1]) else 1)
    u = ukazatel(s_diska())
    if a[0] == '--polki':
        for n, z in u.items(): print(f'{n}: записей {len(z)}, файлов {len({x[0] for x in z})}')
        return
    b = B.prochitat(B.BAZA.read_text('utf-8')); eshche = podskazat(b, a[0])
    pokazat_prolog(b, a[0])
    nashla = iskat(u, a[0], eshche)
    print('\n=== Файлы' + (f' (ищу и по подсказке: {", ".join(sorted(eshche))})' if eshche else '') + ' ===')
    if not nashla: print('0 - слов вопроса нет ни в одной записи. Спросить другими словами; чаты смотреть отдельно.'); return
    for i, (p, n, zag, t) in enumerate(nashla[:int(a[1]) if len(a) > 1 else 10], 1):
        print(f'\n{i}. [{polka(p)}] {p}:{n}  § {zag}\n{t}')
    print(f'\nПохожих мест {len(nashla)}. Это не ответ: открыть место и прочесть раздел целиком. Чатов здесь нет.')

if __name__ == '__main__': glavnoe(sys.argv[1:])
~~~~

## Файл `kolybel/resheniya_proverka.cjs`

~~~~js
// resheniya_proverka.cjs — тесты resheniya.pl на swipl-wasm и сверка слов учителя с подлинником.
// Запуск из корня ii-komanda: node kolybel/resheniya_proverka.cjs <drakon-graf>/site/experiments/prolog/lib [слово вопроса]
const fs = require('fs');
const path = require('path');

const KOREN = path.join(__dirname, '..');
const FAJLY = ['resheniya.pl', 'resheniya_test.pl'];

// podnyat: загрузить swipl-wasm под Node
function podnyat(lib) {
  const kod = fs.readFileSync(path.join(lib, 'swipl-web.js'), 'utf8') + ';module.exports = SWIPL;';
  const modul = { exports: {} };
  new Function('module', 'exports', 'require', '__dirname', kod)(modul, modul.exports, require, lib);
  return modul.exports({ arguments: ['-q'], locateFile: (f) => path.join(lib, f) });
}

// zagruzit: положить файлы и загрузить тесты вместе со знаниями
function zagruzit(swipl) {
  FAJLY.forEach((f) => swipl.FS.writeFile('/' + f, fs.readFileSync(path.join(__dirname, f), 'utf8')));
  const otvet = swipl.prolog.query("consult('/resheniya_test.pl')").once().success;
  return otvet;
}

// vse: все ответы на запрос
function vse(swipl, zapros) {
  const otvet = [];
  for (const r of swipl.prolog.query(zapros)) otvet.push(r);
  return otvet;
}

// mesto: где искать слова: у решения рNN — его строка таблицы, у остальных — весь файл
function mesto(r) {
  const tekst = fs.readFileSync(path.join(KOREN, r.М), 'utf8');
  const nomer = /^р(\d+)$/.exec(r.И);
  return nomer ? tekst.split('\n').find((s) => s.startsWith('| Р' + nomer[1] + ' |')) || '' : tekst;
}

// est_v_fajle: слова стоят на своём месте дословно
function est_v_fajle(r) {
  return mesto(r).includes(r.С);
}

// sverit: решения, чьих слов в подлиннике нет
function sverit(swipl) {
  const vsego = vse(swipl, 'решили(И, _, _, С, М)');
  const plohie = vsego.filter((r) => !est_v_fajle(r));
  console.log('слова учителя: ' + (vsego.length - plohie.length) + ' из ' + vsego.length);
  plohie.forEach((r) => console.log('  НЕТ В ФАЙЛЕ ' + r.И + ' → ' + r.М));
  return plohie.length === 0;
}

// sprosit: что решали раньше по слову
function sprosit(swipl, slovo) {
  const zapros = "distinct(И, (раньше('" + slovo + "', И, Д, _), решили(И, _, Суть, _, М)))";
  console.log('есть_ли(' + slovo + '): ' + vse(swipl, "есть_ли('" + slovo + "', Т)").map((r) => r.Т)[0]);
  vse(swipl, zapros).forEach((r) => console.log('  ' + r.Д + ' ' + r.И + ': ' + r.Суть + ' → ' + r.М));
}

// svyazi: ответ Пролога на каждое слово базы — для сверки с Питоном (iskat.py --proverit)
function svyazi(swipl) {
  const otvet = {};
  vse(swipl, 'distinct(С-И, раньше(С, И, _, _))').forEach((r) => (otvet[r.С] = otvet[r.С] || []).push(r.И));
  console.log('СВЯЗИ ' + JSON.stringify(otvet));
}

// glavnoe: загрузка, тесты, сверка слов, вопрос
async function glavnoe(lib, slovo) {
  const swipl = await podnyat(path.resolve(lib));
  const zagruzheno = zagruzit(swipl);
  const testy = zagruzheno && swipl.prolog.query('run_tests').once().success === true;
  console.log('тесты: ' + (testy ? 'прошли' : 'НЕ ПРОШЛИ'));
  const slova = sverit(swipl);
  if (slovo && slovo !== '--vse') sprosit(swipl, slovo);
  if (slovo === '--vse') svyazi(swipl);
  process.exitCode = testy && slova ? 0 : 1;
}

glavnoe(process.argv[2], process.argv[3]);
~~~~

## Файл `kolybel/proba/proba.py`

~~~~python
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
    krome = {v['otkuda'].split(',')[0]}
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
~~~~

## Файл `kolybel/proba/voprosy.json`

~~~~json
[
{"n":1,"kogda":"26.12 00:00","tema":"срок в «проверено»","snimok":"9fa3cdcd","otkuda":"forto-prolog/sverka-A-model-4.md",
 "vopros":"«Проверка не дошла» - это −1 или 0? Урок прошёл автопроверку, нужна ручная, её ещё не было. Модель: −1. Книга, Е.3.2: решил, но срок не наступил - 0.",
 "mesta":[["logika/arhiv/svod-rabochij-2026-11-19.md","Срок в «проверено»"]],"fakty":[]},
{"n":2,"kogda":"26.12 00:34","tema":"чужое «не знаю» - спор?","snimok":"2307b117","otkuda":"forto-prolog/sverka-V-model.md",
 "vopros":"Чужое «не знаю» - это спор? У нас 1 с основанием, у другого автора - 0. Тогда любое чужое «не знаю» снимает наш проверенный факт.",
 "mesta":[["logika/arhiv/svod-rabochij-2026-11-19.md","ОЧ-19.*известное не меняется"]],"fakty":[]},
{"n":3,"kogda":"26.12 00:53","tema":"ворота для «да» из ложной посылки","snimok":"05407a4a","otkuda":"forto-prolog/sverka-G-model.md",
 "vopros":"Выпускать ли наружу «да», за которым ничего не было? По связке обещание - 1, и это проверено. Значит, ворота открыты, а проверять было нечего.",
 "mesta":[],"fakty":[]},
{"n":4,"kogda":"26.12 01:09","tema":"автор сам себе не проверяющий","snimok":"312d6957","otkuda":"forto-prolog/sverka-E-model.md",
 "vopros":"Может ли автор атома сам закрыть экспертиза: 1? Марьям написала абзац для учеников и сама поставила ручная проверка.",
 "mesta":[["logika/arhiv/svod-rabochij-2026-11-19.md","ОЧ-Б5 чужие глаза"],["forto-prolog/pravila-ostorozhnogo.md","ОЧ-Б5"]],"fakty":[]},
{"n":5,"kogda":"26.12 01:29","tema":"номера длиннее четырёх цифр","snimok":"b08ceaa2","otkuda":"forto-prolog/sverka-yazyk.md, строка 14",
 "vopros":"Номер - ровно 4 цифры, кандидаты до 9999. А в словаре уже номера из пяти цифр.",
 "mesta":[["komanda/README.md","29\\.11 13:26"]],"fakty":["журнал_29_11_1326"]},
{"n":6,"kogda":"26.12 02:16","tema":"«заменено NNNN» - статус?","snimok":"685ac062","otkuda":"forto-prolog/sverka-yazyk.md, В2",
 "vopros":"Статусы «заменено NNNN» и «удалено из кода». Их в словаре 29, приняты учителем 29.11. Но Р53 знает три слова, и О11 на этих карточках даст ошибку.",
 "mesta":[["forto-prolog/voprosy-uchitelyu.md","запись «заменено NNNN»"]],"fakty":["ответ27"]},
{"n":7,"kogda":"26.12 02:47","tema":"тип у 81 карточки «сборка»","snimok":"2f8214e0","otkuda":"forto-prolog/karty-perevod.md, вопрос 1",
 "vopros":"Какой тип у 81 карточки «сборка»? Раньше: Р37 - «сборка» не тип; Р47 - список типов закрыт. Какой тип взамен, не решали.",
 "mesta":[["forto-prolog/sled-shagi.md","^\\| Р47 "]],"fakty":["р47"]},
{"n":8,"kogda":"26.12 02:51","tema":"составной приём урока","snimok":"f0127a6a","otkuda":"журнал 045, строка 26.12 02:51",
 "vopros":"Приём урока, составной: какой у него тип?",
 "mesta":[],"fakty":[]},
{"n":9,"kogda":"26.12 10:48","tema":"приватное через ворота","snimok":"9d5ce81f","otkuda":"задание 065",
 "vopros":"Пускать ли через ворота атом с доступом приватное.",
 "mesta":[["forto-prolog/voprosy-uchitelyu.md","приватное — в memory_maryam_ai"],["forto-prolog/voprosy-uchitelyu.md","приватные атомы"],["pravila/FORTO-PROLOG.md","Наследование вверх"]],"fakty":[]},
{"n":10,"kogda":"08.12 02:59","tema":"что такое базис","snimok":"3ce20d71","otkuda":"задание 055, сводка, № 2",
 "vopros":"Какое определение базиса в книге - «полный набор» или «полный, из которого нечего убрать»?",
 "mesta":[["komanda/README.md","полная система ≠ базис"],["komanda/README.md","20\\.11 19:44"],["logika/kniga/chast-1-bit/","ничего лишнего|нечего убрать|без лишнего"]],"fakty":[]},
{"n":11,"kogda":"26.11 20:13","tema":"SWI-Prolog в среде Марьям","snimok":"15f1faab","otkuda":"журнал 045, строка 26.11 20:13",
 "vopros":"В моей среде нет SWI-Prolog.",
 "mesta":[["komanda/README.md","swipl-wasm"]],"fakty":[]},
{"n":12,"kogda":"24.12 23:35","tema":"сверка отложена на 26.12","snimok":"805df131","otkuda":"чат «Форто-Пролог: состояние проекта»",
 "vopros":"Сверки модели с книгой и ядром: по плану не раньше 26.12, после вычитки 059.",
 "mesta":[["komanda/README.md","18\\.12 23:03"]],"fakty":[]},
{"n":13,"kogda":"24.11 01:50","tema":"наш базис","snimok":"68652b09","otkuda":"журнал 045, строка 24.11 01:50",
 "vopros":"Наш базис логики.",
 "mesta":[["komanda/README.md","Основной троичный базис"]],"fakty":[]}
]
~~~~

## Файл `kolybel/resheniya.pl (сокращён)`

~~~~prolog
% resheniya.pl — решения учителя, которые Марьям прочитала целиком. Прочла — записала факт, потом спрашивает, а не ищет заново.
% Учитель 26.12.2026 02:18: «когда ты читаешь, сразу в пролог преобразовывать, чтобы потом возвращаться поиском».
% Факт — указатель, а не основание: суть — пересказ Марьям, верны Слова и Место. Перед вопросом учителю открыть Место.
% Прочитала отрывок — сюда не писать. Слова сверяет с файлом программа: resheniya_proverka.cjs.
% Тесты — resheniya_test.pl.

% решили: имя, дата, суть, слова учителя, место. пример: 1; контрпример: 2.
решили(ответ14, '2026-11-17', 'в поле «источник» — пометки надёжности [Н], [П], [В]',
       'да, все', 'forto-prolog/voprosy-uchitelyu.md').
решили(ответ15, '2026-11-17', 'экспертиза нужна по одному признаку: в тексте есть утверждение о реальном мире со значением 1',
       'правка — «2»', 'forto-prolog/voprosy-uchitelyu.md').
решили(ответ27, '2026-11-17', 'опровергнутое не правится: старое получает −1 и запись «заменено NNNN», новое — новый атом',
       'Как эффективнее?', 'forto-prolog/voprosy-uchitelyu.md').
решили(р5, '2026-11-17', 'поля «допустимость» нет',
       'Мне кажется да, убираем', 'forto-prolog/sled-shagi.md').
решили(р13, '2026-11-17', 'кандидаты лежат отдельно; постоянные номера неприкосновенны',
       'Да, снова совместили пролог и форт', 'forto-prolog/sled-shagi.md').
решили(р17, '2026-11-17', 'опровергнутое правило: выведенное пересчитать; новая версия — рядом, черновиком',
       'Да. Именно это мне нравится', 'forto-prolog/sled-shagi.md').
решили(р26, '2026-11-17', '[Д] — нормативный документ',
       'Конечно', 'forto-prolog/sled-shagi.md').
решили(р27, '2026-11-17', 'тип «форма»; карточка самого типа «форма» заводится',
       'Конечно заводим', 'forto-prolog/sled-shagi.md').
решили(р31, '2026-11-18', 'О16 проверяет источник только у факта и абзаца печатного материала',
       'Да', 'forto-prolog/sled-shagi.md').
решили(р35, '2026-11-18', 'мира нет — код О07; снятый код О08 пуст и не переиспользуется',
       'Да', 'forto-prolog/sled-shagi.md').

% ... здесь для краткости пропущено ещё 60 фактов решили/5 того же вида ...

% про: решение, тема. пример: 3; контрпример: 4.
про(ответ14, источник).            про(р26, источник).               про(р31, источник).
про(р82, источник).                про(р89, источник).
про(р53, статус).                  про(р54, статус).                 про(р70, статус).
про(р75, статус).                  про(р77, статус).                 про(р90, статус).
про(ответ27, замена).              про(р17, замена).                 про(журнал_29_11_1330, замена).
про(журнал_29_11_1344, замена).    про(р90, замена).
про(р57, архив).                   про(р71, архив).                   про(р72, архив).
про(р73, архив).                   про(р74, архив).
про(р68, архив).                   про(р69, архив).                  про(р70, архив).
про(журнал_29_11_1326, архив).
про(р13, номер).                   про(журнал_29_11_1326, номер).    про(журнал_05_12_2319, номер).
про(р13, кандидат).                про(р58, кандидат).               про(журнал_29_11_1330, кандидат).
про(р94, источник).                про(р94, основание).               про(р94, код_ошибки).
про(р95, архив).                   про(р95, доступ).                  про(р34, доступ).
про(р38, форма).                   про(р59, форма).                   про(р38, тип).
про(р96, форма).                   про(р96, код_ошибки).              про(р39, пример).
про(р96, пример).
про(р93, экспертиза).
про(книга_е2_1, основание).        про(книга_е2_4, основание).        про(книга_е2_10, основание).
про(р82, основание).
про(ответ15, экспертиза).          про(р11, экспертиза).              про(р36, экспертиза).
про(р54, экспертиза).              про(р77, экспертиза).
про(р41, версия).
про(р35, код_ошибки).              про(р36, код_ошибки).             про(р79, код_ошибки).
про(р75, код_ошибки).              про(р31, код_ошибки).
про(р92, статус).                  про(р92, код_ошибки).
про(р76, наружу).                  про(р39, форма).                  про(р75, наружу).
про(р91, код_ошибки).              про(р91, поле).
про(р5, поле).                     про(р36, поле).                   про(р44, поле).
про(р79, поле).                    про(р47, тип).
про(р98, состав).   про(р97, состав).   про(р37, состав).
про(р97, тип).   про(р37, тип).                     про(р27, тип).                    про(р27, форма).
про(р12, доступ).
про(ответ12, доступ).
про(ответ12, наружу).
про(ответ24, доступ).
про(журнал_26_12_1048, доступ).
про(журнал_26_12_1048, наружу).
про(р65, спор).
про(р85, спор).
про(р85, основание).
про(р84, срок).
про(р84, статус).
про(р86, срок).
про(р83, наружу).
про(р87, проверяющий).
про(р87, экспертиза).
про(р88, пара).
про(журнал_26_12_1011, проверяющий).
про(журнал_08_12_0259, базис).
про(журнал_26_12_1101, база).
про(журнал_26_12_1159, база).
про(журнал_26_12_1247, база).
про(журнал_26_12_1258, прогноз).
про(журнал_26_12_1258, база).

% зовут: другое слово, тема. Искать одно слово мало: тему зовут по-разному. пример: 5; контрпример: 6.
зовут('пометка', источник).        зовут('надёжность', источник).    зовут('[О]', источник).
зовут('черновик', статус).         зовут('проверено', статус).       зовут('автопроверка', статус).
зовут('заменено', замена).         зовут('удалено из кода', замена). зовут('опровергнутое', замена).
зовут('забывание', архив).         зовут('графа', форма).     зовут('сборка', тип).     зовут('приём', тип).     зовут('круг', состав).     зовут('рекурсия', состав).             зовут('приватное', доступ).
зовут('чистка', архив).            зовут('ссылка', архив).           зовут('уборка', архив).
зовут('критичный', экспертиза).    зовут('чужие глаза', экспертиза).
зовут('нет', основание).           зовут('полный список', основание). зовут('лазейка', основание).
зовут('ключ', поле).               зовут('критичный', поле).         зовут('допустимость', поле).
зовут('О20', код_ошибки).          зовут('проверка', код_ошибки).    зовут('О05', код_ошибки).
зовут('пять цифр', номер).         зовут('диапазон', номер).
зовут('ворота', наружу).
зовут('чужое', спор).
зовут('другой автор', спор).
зовут('вселенные', спор).
зовут('возражение', спор).
зовут('не наступил', срок).
зовут('к сроку', срок).
зовут('годен до', срок).
зовут('часы', срок).
зовут('сам себе', проверяющий).
зовут('автор и эксперт', проверяющий).
зовут('ручная проверка', проверяющий).
зовут('записи нет', пара).
зовут('отсутствует', пара).
зовут('полная система', базис).
зовут('базовый набор', базис).
зовут('указатель', база).
зовут('поиск', база).
зовут('замок', база).
зовут('пайтон', база).
зовут('удивление', прогноз).
зовут('замок на чтение', прогноз).

% уточняет: новое, старое. Читать надо оба. пример: 7; контрпример: 8.
уточняет(р89, р26).                уточняет(р89, р31).               уточняет(р54, р53).                уточняет(р36, р11).
уточняет(р94, р31).                уточняет(р94, р89).
уточняет(р95, р68).
уточняет(р96, р39).
уточняет(р92, р53).                уточняет(р93, ответ15).
уточняет(р90, ответ27).            уточняет(журнал_29_11_1326, р13). уточняет(журнал_05_12_2319, р13).
уточняет(р85, р65).
уточняет(р84, р54).
уточняет(р84, р77).
уточняет(р84, р79).
уточняет(р83, р76).
уточняет(журнал_26_12_1247, журнал_26_12_1159).
уточняет(журнал_26_12_1258, журнал_26_12_1101).

% не_решение: что выглядит как решение, а учитель его не принимал; откуда взялось. пример: 15; контрпример: 16.
не_решение('Других новых кодов не вводить', 'forto-prolog/postanovka.md',
           'указание Марьям для GLM в задании 024в, 19.11.2026; в постановку попало вместе с О19').

% просмотрено_всё: тема, где. Пишется, только когда источники темы прочитаны до конца. Пока таких тем нет.
:- dynamic просмотрено_всё/2.

% тема_слова: слово вопроса → тема. пример: 5; контрпример: 6.
тема_слова(Тема, Тема) :- про(_, Тема).
тема_слова(Слово, Тема) :- зовут(Слово, Тема).

% раньше: слово → решение, дата, место. пример: 9; контрпример: 10.
раньше(Слово, Имя, Дата, Место) :-
    тема_слова(Слово, Тема),
    про(Имя, Тема),
    решили(Имя, Дата, _, _, Место).

% ответ: нашли ли, всё ли просмотрено → трит. пример: 11; контрпример: 12.
% Не нашла и просмотрела не всё — это «не знаю», а не «нет».
ответ(да, _, 1).
ответ(нет, да, -1).
ответ(нет, нет, 0).

% нашли: слово → есть ли решение. пример: 13; контрпример: 14.
нашли(Слово, да) :- раньше(Слово, _, _, _).
нашли(Слово, нет) :- \+ раньше(Слово, _, _, _).

% всё_ли: слово → закрыта ли тема. пример: 14.
всё_ли(Слово, да) :- просмотрено_всё(Слово, _).
всё_ли(Слово, нет) :- \+ просмотрено_всё(Слово, _).

% есть_ли: слово → трит: решали ли это раньше. пример: 13; контрпример: 14.
есть_ли(Слово, Т) :-
    нашли(Слово, Н),
    всё_ли(Слово, В),
    ответ(Н, В, Т).
~~~~
