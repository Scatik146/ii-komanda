# Задание 070: проверь указатель тем

Ты проверяющий. Код, базу и первые десять вопросов писала Марьям (Claude). Правило команды: автор и проверяющий - разные. Код не переписывай: нужны находки и счёт.

**Что это.** Программа на вопрос называет тему (полку), репозиторий и ветку, потом показывает места. База - `kolybel/kuda.pl`, программа - `kolybel/kuda.py`, вход - `kolybel/iskat.py`.

## Подготовка
Нужны Python 3 и git. Все клоны - в одной папке:
```
git clone https://github.com/Scatik146/ii-komanda
git clone --depth 1 https://github.com/Scatik146/teacher-workpad
git clone --depth 1 https://github.com/Scatik146/drakon-graf
git clone --depth 1 https://github.com/Scatik146/zhivoj-konspekt
git clone --depth 1 https://github.com/Scatik146/komi-perm-game-calendar
git -C komi-perm-game-calendar fetch --depth 1 origin +refs/heads/mir-knigi:refs/remotes/origin/mir-knigi
cd ii-komanda
```
`memory_maryam_ai` - приватный, он тебе не нужен: программа напишет «НЕ ИСКАЛА», это правильно. Нечем запустить - так и напиши, счёт тогда не давай.

## Часть 1. Десять своих вопросов
1. **До** чтения `kuda.pl` и `voprosy-vezde.json` полистай репозитории и придумай десять вопросов, как их задал бы автор: своими словами, а не словами файла. По одному-два на полку: команда и серверы, Форто-Пролог, книга «Логика», уроки, календарь, мир книги (ветка `mir-knigi`), ДРАКОН-ГРАФ, «Живой конспект». Один вопрос - ни о чём из этого.
2. К каждому заранее запиши: полка, репозиторий, файл и строка с ответом.
3. Запиши их в файл по образцу `kolybel/proba/voprosy-vezde.json` и запусти `python3 -I kolybel/proba/proba_vezde.py твой-файл.json`.
4. Вопросы после запуска не меняй. Вставь файл и вывод как есть.

## Часть 2. Повтори мой счёт
`python3 -I kolybel/proba/proba_vezde.py` и `python3 -I kolybel/kuda_proverka.py`. У меня: тема 11 из 11, нужная запись 6 из 10, нужный файл 9 из 10; пробы все «да». Без приватного репозитория вопрос 10 места не найдёт.

## Часть 3. Сломай
- **А.** Как заставить программу напечатать текст или заголовок из `memory_maryam_ai`? Это самое дорогое.
- **Б.** Какой вопрос приведёт её искать в `max-class-bot` или `info10-class`?
- **В.** Когда она уверенно назовёт не ту полку и промолчит об этом?
- **Г.** Когда скажет, что искала, а на самом деле не искала?
- **Д.** Какая поломка в `kuda.py` пройдёт мимо `kuda_proverka.py`?

**Уже знаем:** слова базы отобраны по заголовкам, полноты нет; «браузер на сервере» - файл находит, строку нет; ранжирование мест правилось, когда счёт первых десяти вопросов был виден; чаты программа не видит.

## Как отвечать
Каждая находка отдельно, важные первыми: точный вопрос или строка кода; что ждём и что вышло; дорого или дёшево; уверенность 1 (запустил) или 0 (подозреваю). Не нашёл - «не нашёл» и что смотрел. Не придумывай находки ради числа.

## Файл `kolybel/kuda.py`

~~~~python
"""Указатель тем: вопрос -> полка -> репозиторий и ветка -> места. Автор 26.12.2026 22:04. Факты - kuda.pl и дерево задач.
Команды - в iskat.py. Правила полки_узла и полка_слова живут в Прологе; что здесь то же, проверяет iskat.py --proverit."""
import io, json, re, subprocess, tarfile
from pathlib import Path
import baza as B

KUDA, DEREVO = Path('kolybel/kuda.pl'), Path('komanda/derevo/derevo.pl')
SLABOE = .5          # слово из названия узла: в названиях много общих слов
UVERENNO = 1         # меньше - тема под вопросом, ищем везде
KONEC_SLOV = '\n% полка_узла: '

# ---------- нижний слой: факты ----------
def prochitat(kuda, derevo, b):
    """b - база решений из baza.py."""
    return dict(polki=dict(B.fakty(kuda, 'полка', 2)), gde=B.fakty(kuda, 'где', 4), uzel_polka=dict(B.fakty(kuda, 'узел_полка', 2)),
                slova=B.fakty(kuda, 'слово', 2), roditel={u: r for u, r, _ in B.fakty(derevo, 'узел', 3)},
                nazvaniya=B.fakty(derevo, 'название', 2), temy=[s for s, _ in b['zovut']] + sorted(B.temy(b)))

def polka_uzla(k, uzel):
    """Своя или ближайшего родителя; корень - ничья."""
    while uzel in k['roditel'] and uzel not in k['uzel_polka']: uzel = k['roditel'][uzel]
    return k['uzel_polka'].get(uzel)

def polki_slov(k):
    """Все пары слово - полка, как полка_слова/2 в Прологе."""
    return (set(k['slova']) | {(n, polka_uzla(k, u)) for u, n in k['nazvaniya'] if polka_uzla(k, u)} | {(s, 'решения') for s in k['temy']})

PUSTYE = set('как что где кто чем при для или это его она они мне нам наш мой есть был быть куда откуда когда почему зачем какой какая какие сколько можно нужно надо просто если'.split())

def korni(t):
    """Для мест: слово без пустых слов и окончания, не длиннее пяти букв: шрифт, шрифты, шрифтов - одно.
    пример: дни и дней - дн; контрпример: столица и стол - разные."""
    s = re.findall(r'[а-яa-z][а-яa-z0-9]*|\d+', t.lower().replace('ё', 'е'))
    return [re.sub(r'(?<=..)[аеиоуыэюяйь]+$', '', w)[:5] for w in s if len(w) > 2 and w not in PUSTYE]

NA_FAJL = 2          # мест из одного файла в начале списка: дальше - остальные

def raznye_fajly(ryad):
    """Из одного файла вперёд идут два лучших места, остальные - после всех."""
    est, vpered, potom = {}, [], []
    for x in ryad:
        est[x[0]] = est.get(x[0], 0) + 1
        (vpered if est[x[0]] <= NA_FAJL else potom).append(x)
    return vpered + potom

# ---------- средний слой: полки вопроса ----------
def podhodit(fakt, slovo, pohozhi):
    """урок - уроке, уроков; контрпример: тор - торговля (короче четырёх букв - только точно)."""
    return pohozhi(fakt, slovo) or (len(fakt) >= 4 and slovo.startswith(fakt))

def polki_voprosa(k, vopros, osnovy, pohozhi):
    """[(полка, балл, сработавшие слова)], лучшая первой. Слово, которое есть на многих полках, весит меньше."""
    q = set(osnovy(vopros)); ves = {}
    def uchest(o, polka, v, imya):
        if o and all(any(podhodit(x, y, pohozhi) for y in q) for x in o):
            staroe = ves.setdefault(tuple(o), {}).get(polka, (0, ''))
            ves[tuple(o)][polka] = max(staroe, (v * len(o), imya))
    for s, p in k['slova']: uchest(osnovy(s), p, 1, s)
    for s in k['temy']: uchest(osnovy(s.replace('_', ' ')), 'решения', 1 if len(s) > 4 else SLABOE, s)
    for u, n in k['nazvaniya']:
        for o in osnovy(n):
            if polka_uzla(k, u): uchest([o], polka_uzla(k, u), SLABOE, o)
    itog = {}
    for po_polkam in ves.values():
        for p, (v, imya) in po_polkam.items():
            b, s = itog.get(p, (0, [])); itog[p] = (b + v / len(po_polkam), s + [imya])
    ryad = sorted(((p, b, sorted(set(s))) for p, (b, s) in itog.items()), key=lambda x: (-x[1], x[0]))
    return [x for x in ryad if x[1] >= ryad[0][1] / 2]

# ---------- средний слой: файлы места ----------
def git(papka, *a): return subprocess.run(['git', '-C', str(papka), *a], capture_output=True)

def najti_klon(repo):
    """Рядом с ii-komanda или в соседней папке scatik146."""
    zdes = Path('.').resolve()
    if repo == 'ii-komanda': return zdes
    return next((p for p in (zdes.parent / repo, zdes.parent / 'scatik146' / repo) if (p / '.git').exists()), None)

def fajly(repo, vetka):
    """(путь -> текст, беда). Нужная ветка открыта - с диска, вместе с неотправленным; иначе - из git."""
    p = najti_klon(repo)
    if not p: return {}, f'нет клона {repo}: git clone --depth 1 https://github.com/Scatik146/{repo} рядом с ii-komanda'
    if repo == 'ii-komanda' or git(p, 'branch', '--show-current').stdout.decode().strip() == vetka:
        return {f.relative_to(p).as_posix(): f.read_text('utf-8', 'replace') for f in p.rglob('*.md') if not f.relative_to(p).as_posix().startswith('.')}, ''
    r = git(p, 'archive', '--format=tar', f'origin/{vetka}')
    if r.returncode: return {}, f'в клоне {repo} нет ветки {vetka}: git -C {p} fetch --depth 1 origin +refs/heads/{vetka}:refs/remotes/origin/{vetka}'
    with tarfile.open(fileobj=io.BytesIO(r.stdout)) as t:
        return {m.name: t.extractfile(m).read().decode('utf-8', 'replace') for m in t if m.isfile() and m.name.endswith('.md')}, ''

def zapisi_polki(k, polka, razrezat, mimo, chitat=fajly):
    """(записи с репозиторием и веткой, беды). Копии и пакеты (mimo) пропускаем, если место само не в них."""
    z, bedy = [], []
    for p, repo, vetka, papka in k['gde']:
        if p != polka: continue
        teksty, beda = chitat(repo, vetka)
        if beda: bedy.append(beda)
        for put in sorted(teksty):
            lishnij = repo == 'ii-komanda' and re.search(mimo, put) and not re.search(mimo, papka)
            if put.startswith(papka) and not lishnij: z += [(repo, vetka, *x) for x in razrezat(put, teksty[put])]
    return z, bedy

# ---------- верхний слой ----------
def iskat_na_polkah(k, polki, vopros, vystroit, razrezat, mimo, chitat=fajly):
    """[(полка, запись)] по кругу: лучшее с каждой полки, потом вторые. Ещё - беды."""
    ryady, bedy = [], []
    for p in polki:
        z, b = zapisi_polki(k, p, razrezat, mimo, chitat); bedy += b
        po_mestu = {x[2:]: x[:2] for x in z}
        ryady.append([(p, (*po_mestu[x], *x)) for x in raznye_fajly([y for _, y in vystroit([x[2:] for x in z], vopros, (), korni)])])
    vyhod = [r[i] for i in range(max(map(len, ryady), default=0)) for r in ryady if len(r) > i]
    return vyhod, list(dict.fromkeys(bedy))

def zapisat_slovo(k, slovo, polka, osnovy):
    """Промах: слово вопроса, которого не было, - сразу в kuda.pl."""
    B.zamok(slovo.strip() and slovo.isprintable() and osnovy(slovo), 'слово от трёх букв')
    B.zamok(polka in k['polki'], f'полки {polka} нет. Есть: {", ".join(k["polki"])}')
    B.zamok(polka not in ('личное', 'закрыто'), f'{polka}: kuda.pl открыт всем, такое слово добавляет только автор')
    B.zamok((slovo, polka) not in k['slova'], 'такое слово уже есть')
    tekst = KUDA.read_text('utf-8'); B.zamok(tekst.count(KONEC_SLOV) == 1, 'в kuda.pl не найден конец слов')
    fakt = f'слово({B.kavychki(slovo)}, {polka}).\n'
    novyj = tekst.replace(KONEC_SLOV, fakt + KONEC_SLOV)
    B.zamok(B.fakty(novyj, 'слово', 2) == k['slova'] + [(slovo, polka)], 'записанное читается обратно иначе')
    B.zamenit_fajl(KUDA, novyj)

def proverit(lib, b):
    """Тесты настоящим Прологом; потом каждая пара слово - полка в Прологе и в Питоне."""
    r = subprocess.run(['node', 'kolybel/kuda_proverka.cjs', lib], capture_output=True, text=True)
    glavnoe, _, pary = r.stdout.partition('ПАРЫ '); print(glavnoe.strip() or r.stderr[-600:])
    if r.returncode or not pary: return False
    v_prologe = set(map(tuple, json.loads(pary)))
    v_pitone = polki_slov(prochitat(KUDA.read_text('utf-8'), DEREVO.read_text('utf-8'), b))
    print(f'слово - полка: в Прологе {len(v_prologe)}, в Питоне {len(v_pitone)}', '- одинаково' if v_prologe == v_pitone else '- РАЗНОЕ: ' + str(v_prologe ^ v_pitone)[:400])
    return v_prologe == v_pitone
~~~~

## Файл `kolybel/iskat.py`

~~~~python
#!/usr/bin/env python3
"""Прологовская база, указатель решений и поиск - одна программа. Учитель 26.12.2026 11:59 и 12:47.
Из корня ii-komanda:
  python3 -I kolybel/iskat.py "вопрос своими словами"      Пролог, потом тема с репозиторием и веткой, места на её полках и десять решений
  python3 -I kolybel/iskat.py "вопрос" 20                  первые двадцать
  python3 -I kolybel/iskat.py --polki                      что на какой полке лежит
  python3 -I kolybel/iskat.py --zapisat имя ГГГГ-ММ-ДД "суть" "слова учителя" файл:строка тема,+новая_тема ["зовут=слово:тема;..."] ["уточняет=старое;..."]
  python3 -I kolybel/iskat.py --tema "слово" полка          промах указателя тем: новое слово темы - сразу в kuda.pl
  python3 -I kolybel/iskat.py --proverit <drakon-graf>/site/experiments/prolog/lib   тесты настоящим Прологом
Прочла решение целиком - сразу --zapisat: в следующий раз Пролог подскажет и его, и другие слова.
Указатель собирается заново при каждом запуске: устареть не может, хранить нечего.
Ответ программы - места, а не «решали» или «не решали». Прошлых чатов она не видит."""
import math, re, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import baza as B
import kuda as K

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
        cherta = re.fullmatch(r'[|\-: ]+', s)
        if cherta: sdat()   # черта --- внутри абзаца: иначе номера строк после неё съедут
        if s.strip() and not cherta:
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

def vystroit(zapisi, vopros, eshche=(), osnovy=osnovy):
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

VMESTITSYA = 24000   # знаков: больше среда обрежет сама и молча

def vivesti(kuski, vsego):
    """kuski: (адрес, текст). Запись - целиком или только адресом; обрезков нет. vsego - сколько знаков ещё можно. Ответ: сколько осталось."""
    tolko_adres = []
    for adres, tekst in kuski:
        if len(tekst) > vsego: tolko_adres.append(adres); continue
        print(f'\n{adres}\n{tekst}'.rstrip()); vsego -= len(tekst)
    if tolko_adres: print('\nНе поместилось, открыть самой: ' + '; '.join(tolko_adres))
    return vsego

def pokazat_kuda(b, vopros, skolko=8):
    """Тема, репозиторий, ветка и места. Ответ: сколько знаков осталось и какие места уже показаны."""
    k = K.prochitat(K.KUDA.read_text('utf-8'), K.DEREVO.read_text('utf-8'), b)
    nashla = K.polki_voprosa(k, vopros, osnovy, pohozhi); uvereno = bool(nashla) and nashla[0][1] >= K.UVERENNO
    print('\n=== Куда: указатель тем ===')
    for p, ball, slova in nashla:
        mesta = '; '.join(dict.fromkeys(f'{r}, ветка {v}' + (f', {d}' if d else '') for q, r, v, d in k['gde'] if q == p))
        print(f'{p} [{", ".join(slova)}] -> {mesta}')
    if any(p == 'закрыто' for p, _, _ in nashla): print('закрыто: ' + k['polki']['закрыто'])
    polki = [p for p, _, _ in nashla if p not in ('закрыто', 'решения')]
    vezde = [p for p in k['polki'] if p not in ('закрыто', 'решения')]
    if not uvereno: print('Тему не узнала - ищу на всех полках. Нашла место - записать слово: --tema "слово" полка'); polki = polki + [p for p in vezde if p not in polki]
    mesta, bedy = K.iskat_na_polkah(k, polki, vopros, vystroit, razrezat, MIMO)
    if polki and not mesta and uvereno:
        print('На этих полках слов вопроса нет - ищу на всех остальных.')
        mesta, eshche = K.iskat_na_polkah(k, [p for p in vezde if p not in polki], vopros, vystroit, razrezat, MIMO); bedy += eshche
    for x in bedy: print('НЕ ИСКАЛА: ' + x)
    kuski = [(f'[{p}] {r} ({v}) {f}:{n}' + ('' if p == 'личное' else f'  § {zag}'), '' if p == 'личное' else t) for p, (r, v, f, n, zag, t) in mesta[:skolko]]
    return vivesti(kuski, VMESTITSYA), {(f, n) for _, (r, _, f, n, _, _) in mesta[:skolko] if r == 'ii-komanda'}

def glavnoe(a):
    if not Path('komanda/README.md').exists(): sys.exit('запускать из корня ii-komanda')
    if not a: sys.exit(__doc__)
    if a[0] == '--zapisat':
        if len(a) < 7: sys.exit(__doc__)
        print('Записано. Место целиком, прочесть до конца:\n' + B.zapisat(razrezat, *a[1:])); return
    if a[0] == '--tema':
        if len(a) != 3: sys.exit(__doc__)
        b = B.prochitat(B.BAZA.read_text('utf-8'))
        K.zapisat_slovo(K.prochitat(K.KUDA.read_text('utf-8'), K.DEREVO.read_text('utf-8'), b), a[1], a[2], osnovy); print('Записано в kuda.pl'); return
    if a[0] == '--proverit': sys.exit(0 if len(a) > 1 and B.proverit(a[1]) & K.proverit(a[1], B.prochitat(B.BAZA.read_text('utf-8'))) else 1)
    u = ukazatel(s_diska())
    if a[0] == '--polki':
        for n, z in u.items(): print(f'{n}: записей {len(z)}, файлов {len({x[0] for x in z})}')
        return
    b = B.prochitat(B.BAZA.read_text('utf-8')); eshche = podskazat(b, a[0])
    pokazat_prolog(b, a[0])
    ostalos, bylo = pokazat_kuda(b, a[0])
    nashla = [z for z in iskat(u, a[0], eshche) if z[:2] not in bylo]
    print('\n=== Решения в ii-komanda' + (f' (ищу и по подсказке: {", ".join(sorted(eshche))})' if eshche else '') + ' ===')
    if not nashla: print('0 - слов вопроса нет ни в одной записи. Спросить другими словами; чаты смотреть отдельно.'); return
    vivesti([(f'{i}. [{polka(p)}] {p}:{n}  § {zag}', t) for i, (p, n, zag, t) in enumerate(nashla[:int(a[1]) if len(a) > 1 else 10], 1)], ostalos)
    print(f'\nПохожих решений {len(nashla)}. Это не ответ: открыть место и прочесть раздел целиком. Чатов здесь нет.')
    print('Перед вопросом автору - строка «Прочла: файл, раздел». Нашла и не прочла - это 0.')

if __name__ == '__main__': glavnoe(sys.argv[1:])
~~~~

## Файл `kolybel/kuda.pl`

~~~~prolog
% kuda.pl - указатель тем: вопрос -> полка -> репозиторий, ветка, папка. Автор 26.12.2026 22:04:
% «видимо нужна база знаний, которая будет говорить к какому репозиторию будет относится вопрос».
% Дерево задач и темы решений подключены, а не переписаны. Спрашивает и пополняет iskat.py; тесты - kuda_test.pl.
% Слова отобрала Марьям по заголовкам файлов 26.12; полноту никто не проверял - 0.
:- encoding(utf8).
:- use_module(library(lists)).

% полка: имя, что на ней. пример: 1.
полка(решения, 'решения автора: Пролог, журнал, таблица Р').
полка(команда, 'команда ИИ, серверы, помощники, Ксандра').
полка(язык, 'Форто-Пролог, словарь, ядро трит, стили кода').
полка(логика, 'книга «Логика» и правила ОЧ').
полка(уроки, 'уроки, планы, приложения, сайт').
полка(календарь, 'коми-пермяцкий игровой календарь и язык').
полка(мир_книги, 'мир книги «Солнечная восьмёрка»').
полка(дракон_граф, 'ДРАКОН-ГРАФ').
полка(живой_конспект, 'Живой конспект').
полка(личное, 'память Марьям: только адрес места, без текста').
полка(закрыто, 'без слова автора не искать: там могут быть данные детей').

% где: полка, репозиторий, ветка, папка ('' - весь репозиторий). пример: 2; контрпример: 3.
где(решения, 'ii-komanda', main, 'komanda/README.md').
где(решения, 'ii-komanda', main, 'forto-prolog/sled-shagi.md').
где(решения, 'ii-komanda', main, 'forto-prolog/voprosy-uchitelyu.md').
где(команда, 'ii-komanda', main, 'komanda/').
где(команда, 'ii-komanda', main, 'kolybel/').
где(команда, 'ii-komanda', main, 'blok-udivleniya/').
где(язык, 'ii-komanda', main, 'forto-prolog/').
где(язык, 'ii-komanda', main, 'pravila/').
где(язык, 'ii-komanda', main, 'yadro-trit/').
где(логика, 'ii-komanda', main, 'logika/').
где(логика, 'ii-komanda', main, 'komanda/vstavka/claude/').
где(уроки, 'teacher-workpad', main, '').
где(календарь, 'komi-perm-game-calendar', main, 'docs/').
где(мир_книги, 'komi-perm-game-calendar', 'mir-knigi', 'docs/mir/').
где(мир_книги, 'ii-komanda', main, 'slovar/0001-realnost/0002-mir-knigi/').
где(дракон_граф, 'drakon-graf', main, '').
где(живой_конспект, 'zhivoj-konspekt', main, '').
где(личное, 'memory_maryam_ai', main, '').
где(закрыто, 'max-class-bot', main, '').
где(закрыто, 'info10-class', main, '').

% узел_полка: узел дерева -> полка; дети наследуют. пример: 4; контрпример: 5.
узел_полка(ii_komanda, команда).
узел_полка(slovar_forto_prologa, язык).
узел_полка(yadro_trit, язык).
узел_полка(forto_prolog, язык).
узел_полка(kniga_logika, логика).
узел_полка(pravila_och, логика).
узел_полка(sloj_och, логика).
узел_полка(teacher_workpad, уроки).
узел_полка(drakon_graf, дракон_граф).
узел_полка(zhivoj_konspekt, живой_конспект).
узел_полка(komi_perm_game_calendar, календарь).
узел_полка(mir_knigi, мир_книги).
узел_полка(memory_maryam_ai, личное).
узел_полка(info10_class, закрыто).
узел_полка(max_class_bot, закрыто).

% слово: слово вопроса -> полка. Своё к названиям дерева. пример: 6; контрпример: 7.
слово('сервер', команда).
слово('помощник', команда).
слово('Алиса', команда).
слово('DeepSeek', команда).
слово('Qwen', команда).
слово('GLM', команда).
слово('ZCode', команда).
слово('брифинг', команда).
слово('резерв', команда).
слово('лимит', команда).
слово('навык', команда).
слово('ветка', команда).
слово('осьминог', команда).
слово('SourceCraft', команда).
слово('Форто-Пролог', язык).
слово('атом', язык).
слово('карточка', язык).
слово('словарь', язык).
слово('кандидат', язык).
слово('статус', язык).
слово('ворота', язык).
слово('Форт', язык).
слово('по-фортовски', язык).
слово('логика', логика).
слово('трит', логика).
слово('базис', логика).
слово('импликация', логика).
слово('следует', логика).
слово('Брусенцов', логика).
слово('троичная', логика).
слово('правила ОЧ', логика).
слово('осторожный человек', логика).
слово('урок', уроки).
слово('класс', уроки).
слово('ученик', уроки).
слово('контрольная', уроки).
слово('домашнее', уроки).
слово('планирование', уроки).
слово('рабочая программа', уроки).
слово('приложение', уроки).
слово('каталог', уроки).
слово('робототехника', уроки).
слово('кибернетика', уроки).
слово('олимпиада', уроки).
слово('шрифт', уроки).
слово('сайт', уроки).
слово('календарь', календарь).
слово('октава', календарь).
слово('месяц', календарь).
слово('неделя', календарь).
слово('сутки', календарь).
слово('пальцы', календарь).
слово('пальцевый', календарь).
слово('пасы', календарь).
слово('анбур', календарь).
слово('коми', календарь).
слово('пермяцкий', календарь).
слово('обряд', календарь).
слово('двоеверие', календарь).
слово('духи', календарь).
слово('мир книги', мир_книги).
слово('Солнечная восьмёрка', мир_книги).
слово('джинн', мир_книги).
слово('ангел', мир_книги).
слово('душа', мир_книги).
слово('души', мир_книги).
слово('грех', мир_книги).
слово('благо', мир_книги).
слово('заповедь', мир_книги).
слово('пантеон', мир_книги).
слово('космогония', мир_книги).
слово('творение', мир_книги).
слово('Афкула', мир_книги).
слово('столица', мир_книги).
слово('князь', мир_книги).
слово('Орда', мир_книги).
слово('монголы', мир_книги).
слово('удмурты', мир_книги).
слово('мадьяры', мир_книги).
слово('остяки', мир_книги).
слово('Морташка', мир_книги).
слово('Шойна', мир_книги).
слово('воздаяние', мир_книги).
слово('манифест', мир_книги).
слово('81 имя', мир_книги).
слово('тор', мир_книги).
слово('луковица', мир_книги).
слово('ДРАКОН-ГРАФ', дракон_граф).
слово('GRAF', дракон_граф).
слово('икона', дракон_граф).
слово('Паронджанов', дракон_граф).
слово('дракон-схема', дракон_граф).
слово('живой конспект', живой_конспект).
слово('живой учебник', живой_конспект).
слово('StepInDev', живой_конспект).
слово('Skulpt', живой_конспект).
слово('Pyodide', живой_конспект).
слово('КуМир', живой_конспект).
слово('моя семья', личное).
слово('моё здоровье', личное).
слово('личное', личное).
слово('память Марьям', личное).
слово('переезд аккаунта', личное).
слово('школьное оборудование', личное).
слово('наблюдения за классом', личное).
слово('бот', закрыто).
слово('классный руководитель', закрыто).

% полка_узла: своя или ближайшего родителя. пример: 4; контрпример: 5.
полка_узла(Узел, Полка) :- узел_полка(Узел, Полка).
полка_узла(Узел, Полка) :-
    \+ узел_полка(Узел, _),
    узел(Узел, Родитель, _),
    полка_узла(Родитель, Полка).

% полка_слова: слово, название узла или тема решений -> полка. пример: 6, 8, 9; контрпример: 7.
полка_слова(Слово, Полка) :- слово(Слово, Полка).
полка_слова(Название, Полка) :- название(Узел, Название), полка_узла(Узел, Полка).
полка_слова(Слово, решения) :- тема_слова(Слово, _).

% куда: слово -> полка, репозиторий, ветка, папка. пример: 2; контрпример: 3.
куда(Слово, Полка, Репозиторий, Ветка, Папка) :-
    полка_слова(Слово, Полка),
    где(Полка, Репозиторий, Ветка, Папка).
~~~~

## Файл `kolybel/kuda_proverka.py`

~~~~python
#!/usr/bin/env python3
"""Пробы замков указателя тем. Из корня ii-komanda: python3 -I kolybel/kuda_proverka.py. Настоящие файлы не меняет, клоны не нужны."""
import io, shutil, sys, tempfile
from contextlib import redirect_stdout
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import baza as B, iskat as I, kuda as K

TAJNA = 'Тайна про бульдозер'
beda = []
def proba(imya, da): print('да ' if da else 'НЕТ', imya); beda.extend([] if da else [imya])
def otkaz(f, *a):
    try: f(*a); return False
    except SystemExit: return True

b = B.prochitat(B.BAZA.read_text('utf-8'))
k = K.prochitat(K.KUDA.read_text('utf-8'), K.DEREVO.read_text('utf-8'), b)
polki = lambda q: [p for p, _, _ in K.polki_voprosa(k, q, I.osnovy, I.pohozhi)]

def skazala(q, teksty, bedy=()):
    """Вывод программы, когда в репозиториях лежит только teksty: репозиторий -> {путь: текст}."""
    staroe, K.iskat_na_polkah.__defaults__ = K.iskat_na_polkah.__defaults__, (lambda r, v: (teksty.get(r, {}), f'нет клона {r}' if r in bedy else ''),)
    vyvod = io.StringIO()
    try:
        with redirect_stdout(vyvod): I.pokazat_kuda(b, q)
    finally: K.iskat_na_polkah.__defaults__ = staroe
    return vyvod.getvalue()

lichnoe = {'memory_maryam_ai': {'pamyat/a.md': f'# {TAJNA}\n\n{TAJNA}, личное'}}
for q in ('личное про бульдозер', 'бульдозер'):
    t = skazala(q, lichnoe)
    proba(f'личное: адрес есть, текста и заголовка нет - «{q}»', 'pamyat/a.md:' in t and TAJNA not in t)
t = skazala('бот классного руководителя', {'max-class-bot': {'a.md': 'бот классного руководителя'}})
proba('закрытое не ищется', 'a.md' not in t and 'без слова автора' in t)
t = skazala('бульдозер', {'max-class-bot': {'zakryto.md': 'бульдозер'}, 'teacher-workpad': {'u.md': 'бульдозер'}})
proba('темы нет: ищет везде, говорит об этом, закрытое не трогает', 'Тему не узнала' in t and 'u.md' in t and 'zakryto.md' not in t)
t = skazala('джинн бульдозер', {'teacher-workpad': {'u.md': 'бульдозер'}})
proba('на своей полке пусто: идёт на остальные и говорит', 'ищу на всех остальных' in t and 'u.md' in t)
proba('нет клона - говорит, а не молчит', 'НЕ ИСКАЛА: нет клона komi' in skazala('джинн', {}, ['komi-perm-game-calendar']))
dlinnaya = 'джинн ' + 'о' * I.VMESTITSYA
t = skazala('джинн', {'komi-perm-game-calendar': {'docs/mir/d.md': dlinnaya, 'docs/mir/k.md': 'джинн короткий'}})
proba('длинная запись - адресом, а не обрезком', 'Не поместилось' in t and 'ооо' not in t and 'джинн короткий' in t)
proba('мир книги, а не календарь', polki('Есть ли у джинна выбор?')[0] == 'мир_книги')
proba('урок узнаётся в падежах', polki('на уроках')[0] == 'уроки')
proba('тор - не торговля', 'мир_книги' not in polki('торговля'))

with tempfile.TemporaryDirectory() as d:
    nastoyashchij, K.KUDA = K.KUDA, Path(shutil.copy(K.KUDA, d))
    bylo = K.KUDA.read_text('utf-8')
    for imya, s, p in (('повтор', 'октава', 'календарь'), ('чужая полка', 'бульдозер', 'нигде'), ('личное в открытую базу', 'дача', 'личное'), ('короткое', 'да', 'уроки')):
        proba(f'--tema, отказ: {imya}', otkaz(K.zapisat_slovo, k, s, p, I.osnovy) and K.KUDA.read_text('utf-8') == bylo)
    K.zapisat_slovo(k, 'бульдозер', 'уроки', I.osnovy)
    novaya = K.prochitat(K.KUDA.read_text('utf-8'), K.DEREVO.read_text('utf-8'), b)
    proba('--tema записывает, и слово сразу работает', K.polki_voprosa(novaya, 'бульдозеры', I.osnovy, I.pohozhi)[0][0] == 'уроки')
    K.KUDA = nastoyashchij
sys.exit(f'НЕ ПРОШЛО: {len(beda)}' if beda else 0)
~~~~

## Файл `kolybel/proba/proba_vezde.py`

~~~~python
#!/usr/bin/env python3
"""Проба указателя тем. Из корня ii-komanda, клоны рядом: python3 -I kolybel/proba/proba_vezde.py [вопросы.json]
Тема: названа ли полка (первой или среди названных). Место: каким по счёту стоит нужная запись; файл - первая любая запись нужного файла. Показываем восемь. Старые 13 и 6 - proba.py: там только ii-komanda."""
import json, re, sys
from functools import lru_cache
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import baza as B, iskat as I, kuda as K

BEDY = set()
chitat = lru_cache(None)(K.fajly)
b = B.prochitat(B.BAZA.read_text('utf-8'))
k = K.prochitat(K.KUDA.read_text('utf-8'), K.DEREVO.read_text('utf-8'), b)

def stroka(v):
    r = K.polki_voprosa(k, v['vopros'], I.osnovy, I.pohozhi)
    uvereno = bool(r) and r[0][1] >= K.UVERENNO
    if v['polka'] == 'везде': return not uvereno, 0, 0, r
    polki = [p for p, _, _ in r if p not in ('решения', 'закрыто')]
    if not uvereno: polki += [p for p in k['polki'] if p not in polki + ['решения', 'закрыто']]
    m, bedy = K.iskat_na_polkah(k, polki, v['vopros'], I.vystroit, I.razrezat, I.MIMO, chitat)
    BEDY.update(bedy)
    mesto = next((i for i, (_, z) in enumerate(m, 1) if any(z[0] == R and z[2].startswith(f) and re.search(t, z[4] + z[5]) for R, f, t in v['mesta'])), 0)
    fajl = next((i for i, (_, z) in enumerate(m, 1) if any(z[0] == R and z[2].startswith(f) for R, f, _ in v['mesta'])), 0)
    return uvereno and v['polka'] in polki, mesto, fajl, r

if __name__ == '__main__':
    V = json.loads(Path(sys.argv[1] if len(sys.argv) > 1 else 'kolybel/proba/voprosy-vezde.json').read_text('utf-8'))
    t = [(v, *stroka(v)) for v in V]
    print('| № | вопрос | нужна полка | названы | тема | место | нужный файл |\n|---|---|---|---|---|---|---|')
    for v, da, m, f, r in t: print(f"| {v['n']} | {v['vopros']} | {v['polka']} | {', '.join(f'{p} {x:.1f}' for p, x, _ in r) or 'не узнала'} | {'да' if da else 'НЕТ'} | {m or '-'} | {f or '-'} |")
    for x in sorted(BEDY): print('НЕ ИСКАЛА:', x)
    s = [x for x in t if x[0]['mesta']]
    print(f"\nТема верна: {sum(x[1] for x in t)} из {len(t)}. Место в первых восьми: {sum(0 < x[2] <= 8 for x in s)} из {len(s)}, нужный файл: {sum(0 < x[3] <= 8 for x in s)} из {len(s)}")
~~~~

## Файл `kolybel/proba/voprosy-vezde.json`

~~~~json
[
{"n":1,"polka":"команда","vopros":"Какой браузер стоит на сервере?","mesta":[["ii-komanda","komanda/SERVER.md","Google Chrome|Яндекс Браузер"]]},
{"n":2,"polka":"уроки","vopros":"Откуда брать шрифты для приложения урока?","mesta":[["teacher-workpad","PRAVILA-PRILOZHENIJ.md","Шрифты"]]},
{"n":3,"polka":"уроки","vopros":"Когда у седьмого класса кибернетика?","mesta":[["teacher-workpad","plan/","Кибернетика"]]},
{"n":4,"polka":"мир_книги","vopros":"Куда перенесли столицу после чумы?","mesta":[["komi-perm-game-calendar","docs/mir/gosudarstvo.md","Чердынь"]]},
{"n":5,"polka":"мир_книги","vopros":"Есть ли у джинна выбор?","mesta":[["komi-perm-game-calendar","docs/mir/dusha.md","Выбор есть"]]},
{"n":6,"polka":"календарь","vopros":"Как считать дни на пальцах?","mesta":[["komi-perm-game-calendar","docs/kalendar.md","левой руке"]]},
{"n":7,"polka":"календарь","vopros":"Почему белая октава стоит последней?","mesta":[["komi-perm-game-calendar","docs/cveta.md","белая октава"]]},
{"n":8,"polka":"дракон_граф","vopros":"Почему ДРАКОН-ГРАФ, а не просто GRAF?","mesta":[["drakon-graf","docs/research/07_","GrAF"]]},
{"n":9,"polka":"живой_конспект","vopros":"Что можно взять у StepInDev для живого конспекта?","mesta":[["zhivoj-konspekt","docs/research/11_StepInDev.md",""]]},
{"n":10,"polka":"личное","vopros":"Что я рассказывал про школьное оборудование?","mesta":[["memory_maryam_ai","pamyat/proekt-razrabotka-urokov/topics/shkola-oborudovanie.md",""]]},
{"n":"контроль","polka":"везде","vopros":"Почему трава зелёная?","mesta":[]}
]
~~~~
