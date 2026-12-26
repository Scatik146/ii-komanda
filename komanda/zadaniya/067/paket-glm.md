# Задание 067б: проверь исправления замка

Ты проверяющий. Код писала и исправляла Марьям (Claude). DeepSeek нашёл в прежнем коде ошибки, она их исправила и сама же написала пробы. Правило команды: автор и проверяющий - разные. Всё нужное лежит в этом файле. Код не переписывай: нужны находки, исправляет автор.

**Что это.** `resheniya.pl` - база решений учителя на Прологе. `baza.py` читает её и записывает новое решение, если слова учителя стоят на названной строке файла. `iskat.py` ищет по базе и по файлам `.md`. `resheniya_proverka.cjs` запускает Пролог. `baza_proverka.py` - пробы замка.

## Что исправлено - проверь каждое

1. Слова учителя должны начинаться на названной строке, а не где-то в абзаце.
2. Слова короче 12 знаков принимаются только целой цитатой в «».
3. Слова внутри `<!-- -->` не считаются.
4. Запись базы идёт через соседний файл и `os.replace`: обрыв оставляет старую базу.
5. Кавычки `''`, `\'`, `\\`, `\n` читаются так же, как в Прологе.
6. Имя файла с обратной чертой или кавычкой записывается верно.
7. Перенос строки и невидимые знаки в любом поле - отказ.
8. Дубль имени - отказ, даже если старый факт записан непривычно.
9. После записи: новое решение читается тем же, старые факты не задеты.
10. `proverit` сверяет все факты Пролога и Питона по полям, а не только ответы на слова.
11. Пункты списка `* ` режутся отдельно.

## Вопросы

- **А.** Какое исправление не закрывает свою ошибку? Дай вход.
- **Б.** Что новое сломалось: какое верное решение теперь получит отказ?
- **В.** Чего не видят пробы `baza_proverka.py`? Какая проба проходит, хотя ошибка осталась?

**Уже знаем:** прочитана только цитата; суть пересказана неверно; у решений не из таблицы Р `resheniya_proverka.cjs` ищет слова во всём файле, поэтому для коротких слов это слабая проверка; номер строки в базе не хранится.

## Как отвечать

Каждая находка отдельно, важные первыми: строка кода дословно; точный вход; что ждём и что выйдет; дорого или дёшево; уверенность 1 (проследил или запустил) или 0 (подозреваю). Запускал - вставь вывод как есть, не запускал - так и напиши. Не нашёл - «не нашёл» и что именно смотрел. Не придумывай находки ради числа, о стиле не пиши. В конце - что проверить не смог.

---


## Файл `kolybel/baza.py`

~~~~python
"""Связка: Пролог - основная база (resheniya.pl), Питон читает её факты, ходит по файлам и пополняет. Учитель 26.12.2026 12:47.
Команды - в iskat.py. Правила вывода живут только в Прологе; что Питон читает связи так же, проверяет iskat.py --proverit."""
import json, os, re, subprocess
from pathlib import Path

BAZA = Path('kolybel/resheniya.pl')
ATOM = r"'(?:[^'\\]|\\.|'')*'|[а-яёa-z][а-яёА-ЯЁa-zA-Z0-9_]*"
# перед какой строкой базы вставлять новый факт: факты одного вида лежат вместе
MESTO_FAKTA = {'решили': '% про: ', 'про': '% зовут: ', 'зовут': '% уточняет: ', 'уточняет': '% не_решение: '}

# ---------- чтение фактов ----------
ZNAKI = {'n': '\n', 't': '\t'}

def golyj(a):
    """Атом без кавычек, как его понимает Пролог: \' и '' - кавычка, \\ - черта, \n - перенос."""
    if a[0] != "'": return a
    return re.sub(r"\\(.)|''", lambda m: ZNAKI.get(m[1], m[1]) if m[1] else "'", a[1:-1], flags=re.S)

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
    """Запись файла, внутри которой лежит эта строка, и какая она в записи по счёту (с нуля)."""
    p = Path(put); zamok(p.is_file(), f'нет файла {put}')
    for _, n, _, t in razrezat(put, p.read_text('utf-8')):
        if n <= stroka <= n + t.count('\n'): return t, stroka - n
    zamok(False, f'{put}:{stroka} - здесь нет записи')

KOROTKIE = 12   # короче - «да», «а», «Да, пиши»: такие буквы есть почти везде

def slova_na_stroke(slova, zapis, nomer):
    """Слова начинаются на названной строке (кончиться могут на следующей). Короткие - только целой цитатой в кавычках.
    пример: «Да» при строке с «Да.»; контрпример: «а» - буква в любом слове."""
    zapis = re.sub(r'<!--.*?-->', lambda m: re.sub(r'[^\n]', ' ', m[0]), zapis, flags=re.S)   # пометка в файле - не слова учителя
    ot_stroki = '\n'.join(zapis.split('\n')[nomer:]); pervaya = len(ot_stroki.split('\n')[0])
    obr = re.escape(slova)
    if len(slova) < KOROTKIE: obr = r'(?<=«)' + obr + r'(?=[.,;!?…]*»)'
    return any(m.start() < pervaya for m in re.finditer(obr, ot_stroki))

# ---------- пополнение ----------
def zamenit_fajl(put, tekst):
    """Сначала рядом целиком, потом одним движением на место: обрыв оставит старую базу целой."""
    ryadom = put.with_name(put.name + '.novaya')
    ryadom.write_text(tekst, 'utf-8'); os.replace(ryadom, put)

def kavychki(s): return "'" + s.replace('\\', '\\\\').replace("'", "\\'") + "'"

def vstavit(tekst, vid, stroki):
    i = tekst.index('\n' + MESTO_FAKTA[vid]) + 1
    return tekst[:i].rstrip('\n') + '\n' + '\n'.join(stroki) + '\n\n' + tekst[i:]

def zapisat(razrezat, imya, data, sut, slova, gde, spisok_tem, *eshche):
    """Новое решение. Темы через запятую, новая тема - с плюсом. Ещё: 'зовут=слово:тема;...' и 'уточняет=старое;...'"""
    tekst = BAZA.read_text('utf-8'); b = prochitat(tekst)
    zamok(re.fullmatch(r'[а-яё][а-яё0-9_]*', imya), 'имя - строчными русскими, цифры и _')
    zamok(not re.search(rf'(?<!\w)решили\(\s*{imya}\s*,', tekst), f'{imya} уже есть: старое не правим, новое - новым именем и «уточняет»')
    zamok(re.fullmatch(r'20\d\d-\d\d-\d\d', data), 'дата - ГГГГ-ММ-ДД')
    zamok(sut.strip() and slova.strip(), 'пустая суть или слова')
    zamok(all(x.isprintable() for x in (sut, slova, gde, spisok_tem, *eshche)), 'перенос строки или невидимый знак')
    m = re.fullmatch(r'(.+):(\d+)', gde); zamok(m, 'место - файл:строка')
    zapis, nomer = zapis_na_stroke(razrezat, m.group(1), int(m.group(2)))
    zamok(slova_na_stroke(slova, zapis, nomer), f'слов «{slova}» нет на {gde} (короткие нужны целой цитатой в «»). Там: {zapis[:300]}')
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
    tekst = vstavit(tekst, 'решили', [f"решили({imya}, '{data}', {kavychki(sut)},\n       {kavychki(slova)}, {kavychki(m.group(1))})."])
    tekst = vstavit(tekst, 'про', [f'про({imya}, {x}).' for x in t])
    nado = [x for x in zovut if x not in b['zovut']]
    if nado: tekst = vstavit(tekst, 'зовут', [f'зовут({kavychki(s)}, {x}).' for s, x in nado])
    if starye: tekst = vstavit(tekst, 'уточняет', [f'уточняет({imya}, {x}).' for x in starye])
    stalo = prochitat(tekst)
    zamok(stalo['resheniya'].pop(imya, None) == (data, sut, slova, m.group(1)), 'записанное читается обратно иначе')
    zamok(stalo['resheniya'] == b['resheniya'] and all(set(b[k]) <= set(stalo[k]) for k in ('pro', 'zovut', 'novee')), 'задеты старые факты')
    zamenit_fajl(BAZA, tekst)
    return zapis

# ---------- проверка настоящим Прологом ----------
def proverit(lib):
    """Тесты и слова учителя - resheniya_proverka.cjs; потом все факты по полям и ответы на каждое слово базы."""
    r = subprocess.run(['node', 'kolybel/resheniya_proverka.cjs', lib, '--vse'], capture_output=True, text=True)
    glavnoe, _, svyazi = r.stdout.partition('СВЯЗИ '); print(glavnoe.strip() or r.stderr[-600:])
    if r.returncode or not svyazi: return False
    p = json.loads(svyazi); tekst = BAZA.read_text('utf-8'); b = prochitat(tekst)
    beda = False
    for imya, n in (('решили', 5), ('про', 2), ('зовут', 2), ('уточняет', 2)):
        v_pitone, v_prologe = sorted(fakty(tekst, imya, n)), sorted(map(tuple, p['ФАКТЫ'][imya]))
        print(f'{imya}: в Прологе {len(v_prologe)}, в Питоне {len(v_pitone)}', '- одинаково' if v_pitone == v_prologe else '- РАЗНОЕ: ' + str(set(v_pitone) ^ set(v_prologe))[:300])
        beda |= v_pitone != v_prologe
    p = p['СЛОВА']
    slova = {s for s, _ in b['zovut']} | temy(b)
    raznye = [s for s in slova | set(p) if set(p.get(s, [])) != po_slovu(b, s)]
    print(f'Пролог и Питон отвечают одинаково: {len(slova) - len(raznye)} слов из {len(slova)}', *raznye)
    return not raznye and not beda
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
        if z or not s.strip() or re.match(r'\||[-*] |\d+\. ', s): sdat()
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

// svyazi: все факты Пролога и его ответ на каждое слово базы — для сверки с Питоном (iskat.py --proverit)
function svyazi(swipl) {
  const otvet = {};
  vse(swipl, 'distinct(С-И, раньше(С, И, _, _))').forEach((r) => (otvet[r.С] = otvet[r.С] || []).push(r.И));
  const fakty = {
    решили: vse(swipl, 'решили(А, Б, В, Г, Д)').map((r) => [r.А, r.Б, r.В, r.Г, r.Д]),
    про: vse(swipl, 'про(А, Б)').map((r) => [r.А, r.Б]),
    зовут: vse(swipl, 'зовут(А, Б)').map((r) => [r.А, r.Б]),
    уточняет: vse(swipl, 'уточняет(А, Б)').map((r) => [r.А, r.Б]),
  };
  console.log('СВЯЗИ ' + JSON.stringify({ СЛОВА: otvet, ФАКТЫ: fakty }));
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

## Файл `kolybel/baza_proverka.py`

~~~~python
"""Проверка замка записи: python3 -I kolybel/baza_proverka.py из корня. Всё - во временной папке, настоящая база не меняется. Код 0 - сошлось."""
import os, shutil, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import baza as B, iskat as I

FAJL = 'zhurnal.md'
TEKST = """# Журнал

первая строка абзаца
учитель 26.12: «делаем именно так, друзья»
длинные слова учителя, которые
кончаются на следующей строке
- 26.12 (учитель): «Да.» - вносим
* пункт со звёздочкой, «пробуем вот это, пожалуй»
* второй пункт
"""
# что, имя, слова, строка, должна ли запись пройти
SLUCHAI = [
    ('слова на своей строке',            'проба1', 'делаем именно так, друзья', 4, True),
    ('слова строкой ниже названной',     'проба2', 'делаем именно так, друзья', 3, False),
    ('слова строкой выше названной',     'проба3', 'делаем именно так, друзья', 5, False),
    ('слова с переносом строки в файле', 'проба4', 'длинные слова учителя, которые', 5, True),
    ('короткое целой цитатой',           'проба5', 'Да', 7, True),
    ('короткое - буква внутри слова',    'проба6', 'а', 7, False),
    ('короткое вне кавычек',             'проба7', 'вносим', 7, False),
    ('слов нет',                         'проба8', 'никогда не делаем', 4, False),
    ('пункт со звёздочкой',              'проба9', 'пробуем вот это, пожалуй', 8, True),
    ('слова соседнего пункта',           'проба10', 'пробуем вот это, пожалуй', 9, False),
    ('имя уже есть',                     'проба1', 'делаем именно так, друзья', 4, False),
    ('кавычка и обратная черта в сути',  'проба11', 'делаем именно так, друзья', 4, True),
]

def zapisal(imya, slova, stroka):
    sut = r"суть с 'кавычкой' и \ чертой" if imya == 'проба11' else 'суть'
    do = B.BAZA.read_text('utf-8')
    try: B.zapisat(I.razrezat, imya, '2026-12-26', sut, slova, f'{FAJL}:{stroka}', 'статус')
    except SystemExit:
        assert B.BAZA.read_text('utf-8') == do, 'отказ, а база изменилась'
        return False
    return B.prochitat(B.BAZA.read_text('utf-8'))['resheniya'][imya][1:3] == (sut, slova)

def obryv():
    """Запись оборвалась на середине: старая база цела."""
    do, pisat = B.BAZA.read_text('utf-8'), Path.write_text
    def napolovinu(self, t, *a, **k): pisat(self, t[:len(t) // 2], *a, **k); raise OSError('обрыв')
    Path.write_text = napolovinu
    try: B.zapisat(I.razrezat, 'проба12', '2026-12-26', 'суть', 'делаем именно так, друзья', f'{FAJL}:4', 'статус')
    except OSError: pass
    finally: Path.write_text = pisat
    return B.BAZA.read_text('utf-8') == do

def chitaet():
    """Верные записи Пролога, которых Питон раньше не понимал (067, Б1, Б2)."""
    t = "зовут('учитель''s', статус).\nзовут('две\\nстроки', статус).\nзовут('черта \\\\ и \\' тут', статус)."
    return [s for s, _ in B.fakty(t, 'зовут', 2)] == ["учитель's", 'две\nстроки', "черта \\ и ' тут"]

def osobye():
    """Имя файла с чертой и кавычкой; перенос строки в другом слове; дубль имени с непростым фактом; слова в пометке."""
    def zap(imya, put, *eshche):
        do = B.BAZA.read_text('utf-8')
        try: B.zapisat(I.razrezat, imya, '2026-12-26', 'суть', 'слова подлиннее, чем надо', put + ':1', 'статус', *eshche)
        except SystemExit: ok = False
        else: ok = B.prochitat(B.BAZA.read_text('utf-8'))['resheniya'][imya][3] == put
        B.BAZA.write_text(do, 'utf-8'); return ok
    for f in ('a\\b.md', "a'b.md", 'c.md'): Path(f).write_text('учитель: «слова подлиннее, чем надо»\n', 'utf-8')
    Path('d.md').write_text('учитель: <!-- «слова подлиннее, чем надо» -->\n', 'utf-8')
    yield 'файл с обратной чертой в имени', zap('особое', 'a\\b.md')
    yield 'файл с кавычкой в имени', zap('особое', "a'b.md")
    yield 'перенос строки в «зовут» - отказ', not zap('особое', 'c.md', 'зовут=х\n% про: у:статус')
    yield 'слова только в пометке <!-- --> - отказ', not zap('особое', 'd.md')
    do = B.BAZA.read_text('utf-8')
    B.BAZA.write_text(do.replace('% про: ', "решили( особое , '2026-12-26', 'суть''s', 'а', 'c.md').\n\n% про: ", 1), 'utf-8')
    yield 'дубль имени - отказ', not zap('особое', 'c.md')
    B.BAZA.write_text(do, 'utf-8')

def glavnoe():
    baza = B.BAZA.resolve(); bylo = len(B.prochitat(baza.read_text('utf-8'))['resheniya'])
    with tempfile.TemporaryDirectory() as t:
        os.chdir(t); Path('kolybel').mkdir(); shutil.copy(baza, B.BAZA); Path(FAJL).write_text(TEKST, 'utf-8')
        itog = [(chto, zapisal(i, s, n) == nado) for chto, i, s, n, nado in SLUCHAI]
        itog += [('читает кавычки и переносы как Пролог', chitaet()), *osobye()]
        itog += [('обрыв записи: база цела', obryv()),
                 ('старые решения целы', len(B.prochitat(B.BAZA.read_text('utf-8'))['resheniya']) == bylo + sum(x[4] for x in SLUCHAI))]
        os.chdir(baza.parent)
    for chto, da in itog: print('да ' if da else 'НЕТ', chto)
    return 0 if all(da for _, da in itog) else 1

if __name__ == '__main__': sys.exit(glavnoe())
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
