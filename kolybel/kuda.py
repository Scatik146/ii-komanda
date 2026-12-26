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
