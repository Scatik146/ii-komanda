"""Указатель тем: вопрос -> полка -> репозиторий и ветка -> места. Автор 26.12.2026 22:04. Факты - kuda.pl и дерево задач.
Команды - в iskat.py. Правила полки_узла и полка_слова живут в Прологе; что здесь то же, проверяет iskat.py --proverit."""
import io, json, re, subprocess, tarfile
from collections import Counter
from pathlib import Path
import baza as B

KUDA, DEREVO = B.KUDA, Path('komanda/derevo/derevo.pl')
SLABOE = .5          # слово из названия узла: в названиях много общих слов
UVERENNO = 1         # меньше - тема под вопросом, ищем везде
SLUZHEBNYE = ('решения', 'закрыто')   # раздел «Куда» здесь не ищет: решения - своим разделом, закрытое - никогда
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
# названиям узлов дерева - ещё и эти; порядок мест от них не зависит
PUSTYE_NAZVANIJ = PUSTYE | set('''
    этот эта эти этого этой этих этом этому тот той тех том тому также тоже только лишь даже уже еще ещё или либо
    без над под про перед после между через около из-за из-под все всё всех всем всего весь вся всю каждый каждая каждое
    чтобы чтоб чего чему чем кого кому ком чей чья чьи чьё который которая которое которые которых которой которого
    его ему ими ними них себя себе свой своя своё свое свои своих мой моя моё мое мои моих наша наше наши ваш ваша ваше ваши
    был была было были будет будут быть один одна одно одни два две три когда пока тогда там тут здесь туда сюда так такой такая такие
    раз очень более менее лучше ведь вот же бы'''.split())

def bez_pustyh(t):
    """Текст без пустых слов: «Строка «Почему»» - «Строка». Пустые слова - только служебные; «запись», «модель» сюда не вносить."""
    return ' '.join(w for w in re.findall(r'[\w-]+', t.lower()) if w not in PUSTYE_NAZVANIJ)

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

def bally_polok(k, vopros, osnovy, pohozhi):
    """[(полка, балл, сработавшие слова)], лучшая первой. Слово, которое есть на многих полках, весит меньше.
    Закрытое называют только его слова из kuda.pl, а не названия узлов («информатика 10 класс»)."""
    q, q_dlya_nazvanij, ves = set(osnovy(vopros)), set(osnovy(bez_pustyh(vopros))), {}
    def uchest(o, polka, v, imya, q=q):
        if o and all(any(podhodit(x, y, pohozhi) for y in q) for x in o):
            staroe = ves.setdefault(tuple(o), {}).get(polka, (0, ''))
            ves[tuple(o)][polka] = max(staroe, (v * len(o), imya))
    for s, p in k['slova']: uchest(osnovy(s), p, 1, s)
    for s in k['temy']: uchest(osnovy(s.replace('_', ' ')), 'решения', 1 if len(s) > 4 else SLABOE, s)
    for u, n in k['nazvaniya']:
        for o in osnovy(bez_pustyh(n)):
            if polka_uzla(k, u) not in (None, 'закрыто'): uchest([o], polka_uzla(k, u), SLABOE, o, q_dlya_nazvanij)
    itog = {}
    for po_polkam in ves.values():
        for p, (v, imya) in po_polkam.items():
            b, s = itog.get(p, (0, [])); itog[p] = (b + v / len(po_polkam), s + [imya])
    return sorted(((p, b, sorted(set(s))) for p, (b, s) in itog.items()), key=lambda x: (-x[1], x[0]))

def blizkie(ryad):
    """Полки не слабее половины лучшей."""
    return [x for x in ryad if x[1] >= ryad[0][1] / 2]

def polki_voprosa(k, vopros, osnovy, pohozhi):
    """Где искать, лучшая первой; служебные - в конце: они называются, но других полок не вытесняют."""
    ryad = bally_polok(k, vopros, osnovy, pohozhi)
    return blizkie([x for x in ryad if x[0] not in SLUZHEBNYE]) + [x for x in ryad if x[0] in SLUZHEBNYE]

def uznala(k, nashla):
    """Тема узнана, если у лучшей полки есть своё слово из kuda.pl и балл не ниже порога. Одних слов из названий узлов мало."""
    return bool(nashla) and nashla[0][0] not in SLUZHEBNYE and nashla[0][1] >= UVERENNO and any((s, nashla[0][0]) in k['slova'] for s in nashla[0][2])

def slabee(k, vopros, osnovy, pohozhi):
    """Полки, которые вопрос задел, но они слабее половины лучшей: о них надо сказать."""
    blizko = {p for p, _, _ in polki_voprosa(k, vopros, osnovy, pohozhi)}
    return [(p, s) for p, _, s in bally_polok(k, vopros, osnovy, pohozhi) if p not in blizko]

# ---------- средний слой: файлы места ----------
def git(papka, *a): return subprocess.run(['git', '-C', str(papka), *a], capture_output=True)

def najti_klon(repo):
    """Рядом с ii-komanda или в соседней папке scatik146."""
    zdes = Path('.').resolve()
    if repo == 'ii-komanda': return zdes
    return next((p for p in (zdes.parent / repo, zdes.parent / 'scatik146' / repo) if (p / '.git').exists()), None)

def otkryta(p, repo, vetka): return repo == 'ii-komanda' or git(p, 'branch', '--show-current').stdout.decode().strip() == vetka

def fajly(repo, vetka):
    """(путь -> текст, беда). Нужная ветка открыта - с диска, вместе с неотправленным; иначе - из git."""
    p = najti_klon(repo)
    if not p: return {}, f'нет клона {repo}: git clone --depth 1 https://github.com/Scatik146/{repo} рядом с ii-komanda'
    if otkryta(p, repo, vetka):
        svoi, chuzhie = B.obhod(p)
        return {f: (p / f).read_text('utf-8', 'replace') for f in svoi if f.endswith('.md')}, f'в {repo} чужое, ссылки или не открылось: {", ".join(chuzhie)}' if chuzhie else ''
    r = git(p, 'archive', '--format=tar', f'origin/{vetka}')
    if r.returncode: return {}, f'в клоне {repo} нет ветки {vetka}: git -C {p} fetch --depth 1 origin +refs/heads/{vetka}:refs/remotes/origin/{vetka}'
    with tarfile.open(fileobj=io.BytesIO(r.stdout)) as t:
        return {m.name: t.extractfile(m).read().decode('utf-8', 'replace') for m in t if m.isfile() and m.name.endswith('.md')}, ''

def imena(repo, vetka):
    """Имена всех своих файлов ветки, и не .md тоже. Нет клона или ветки - пусто: об этом говорит fajly."""
    p = najti_klon(repo)
    if not p: return []
    if otkryta(p, repo, vetka): return B.obhod(p)[0]
    return [x for x in git(p, 'ls-tree', '-r', '-z', '--name-only', f'origin/{vetka}').stdout.decode('utf-8', 'replace').split('\0') if x and not x.startswith('.')]

def lishnyaya(repo, put, papka, mimo):
    """Копия или черновик, если место само не в них."""
    return repo == 'ii-komanda' and bool(re.search(mimo, put)) and not re.search(mimo, papka)

NE_TEKST = set('.png .jpg .jpeg .gif .webp .svg .ico .ttf .otf .woff .woff2 .zip .wasm .data .pyc .mp3 .mp4'.split())

def vid(put):
    v = Path(put).suffix.lower()
    return 'картинки, шрифты, архивы' if v in NE_TEKST else v or 'без расширения'

def papka_mimo(put, mimo):
    m = re.search(mimo, put)
    return m[0] if m else put.split('/')[0] + '/' if '/' in put else 'корень'

def ne_smotrela(k, polki, mimo):
    """По строке на ветку: папки .md, которых нет ни на одной полке, и виды файлов, которых программа не читает. Числа - сколько файлов."""
    stroki = []
    for repo, vetka in dict.fromkeys((r, v) for p, r, v, _ in k['gde'] if p in polki):
        papki = [d for _, r, v, d in k['gde'] if (r, v) == (repo, vetka)]
        vse = imena(repo, vetka)
        md = Counter(papka_mimo(x, mimo) for x in vse if x.endswith('.md') and not any(x.startswith(d) and not lishnyaya(repo, x, d, mimo) for d in papki))
        vidy = Counter(vid(x) for x in vse if not x.endswith('.md'))
        chasti = [f'{chto}: ' + ', '.join(f'{x} ({n})' for x, n in c.most_common()) for chto, c in (('папки', md), ('виды файлов', vidy)) if c]
        if chasti: stroki.append(f'{repo} ({vetka}) - ' + '; '.join(chasti))
    return stroki

def zapisi_polki(k, polka, razrezat, mimo, chitat=fajly):
    """(записи с репозиторием и веткой, беды). Копии и пакеты (mimo) пропускаем, если место само не в них."""
    z, bedy = [], []
    for p, repo, vetka, papka in k['gde']:
        if p != polka: continue
        teksty, beda = chitat(repo, vetka)
        if beda: bedy.append(beda)
        for put in sorted(teksty):
            lishnij = lishnyaya(repo, put, papka, mimo)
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
