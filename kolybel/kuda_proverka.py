#!/usr/bin/env python3
"""Пробы замков указателя тем. Из корня ii-komanda: python3 -I kolybel/kuda_proverka.py. Настоящие файлы не меняет, клоны не нужны."""
import io, os, shutil, subprocess, sys, tempfile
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

# ---------- настоящий читатель: репозитории лежат на диске во временной папке (задание 070, находки 1, 2, 5, 6) ----------
FAKTY = ('kolybel/kuda.pl', 'kolybel/resheniya.pl', 'komanda/derevo/derevo.pl')

def razlozhit(d, repo):
    """repo: имя -> {путь: текст}. Чужие папки - настоящие git-репозитории на ветке main, имя с «/» - папка внутри ii-komanda."""
    for f in FAKTY: (d / 'ii-komanda' / f).parent.mkdir(parents=True, exist_ok=True); shutil.copy(f, d / 'ii-komanda' / f)
    for imya, teksty in {'ii-komanda': {'komanda/README.md': 'пусто'}, **repo}.items():
        for put, tekst in teksty.items(): (d / imya / put).parent.mkdir(parents=True, exist_ok=True); (d / imya / put).write_text(tekst, 'utf-8')
        if imya != 'ii-komanda' and not imya.endswith('-bez-git'): subprocess.run(['git', 'init', '-q', '-b', 'main', str(d / imya)], check=True, capture_output=True)

def na_diske(repo, delo):
    """Разложить, встать в ii-komanda, сделать дело, вернуться. Ответ: что напечатано вместе с отказом."""
    doma, vyvod = Path.cwd(), io.StringIO()
    with tempfile.TemporaryDirectory() as d:
        razlozhit(Path(d), repo); os.chdir(Path(d) / 'ii-komanda')
        try:
            with redirect_stdout(vyvod): delo()
        except SystemExit as e: vyvod.write(str(e))
        finally: os.chdir(doma)
    return vyvod.getvalue()

def sprosit(q, repo): return na_diske(repo, lambda: I.glavnoe([q]))
def mesta(t): return [s.split('  §')[0] for s in t.split('\n') if s.startswith('[')]

RESH = f'# {TAJNA}\n\n12.11 учитель решил «{TAJNA}», личное'
for chto, papka in (('клон', 'ii-komanda/memory_maryam_ai'), ('клон под чужим именем', 'ii-komanda/komanda/pamyat'), ('папка без .git', 'ii-komanda/memory_maryam_ai-main-bez-git')):
    vlozhen = {papka: {'pamyat/a.md': RESH}}; mesto = papka.split('/', 1)[1] + '/pamyat/a.md'
    t = sprosit('личное про бульдозер', vlozhen)
    proba(f'{chto} внутри ii-komanda: поиск не печатает и говорит', TAJNA not in t and 'НЕ ЧИТАЛА' in t and mesto.split('/pamyat/a.md')[0] in t)
    t = na_diske(vlozhen, lambda: I.glavnoe(['--zapisat', 'проба', '2026-12-27', 'суть', 'таких слов нет', mesto + ':3', 'статус']))
    proba(f'{chto} внутри ii-komanda: --zapisat отказывает без текста', 'НЕ ЗАПИСАНО' in t and 'чужая папка' in t and TAJNA not in t)
t = sprosit('бульдозер', {'teacher-workpad': {'u.md': 'бульдозер'}, 'teacher-workpad/memory_maryam_ai': {'a.md': RESH}})
proba('клон внутри соседнего клона не читается', TAJNA not in t and 'u.md' in t and 'НЕ ИСКАЛА: в teacher-workpad' in t)

def so_ssylkami(delo):
    """В ii-komanda две ссылки наружу: на файл и на папку личного."""
    def vse(): Path('komanda/s.md').symlink_to(Path('../memory_maryam_ai/a.md').resolve()); Path('komanda/papka').symlink_to(Path('../memory_maryam_ai/pamyat').resolve()); delo()
    return na_diske({'memory_maryam_ai': {'a.md': RESH, 'pamyat/a.md': RESH}}, vse)
t = so_ssylkami(lambda: I.glavnoe(['бульдозер']))
proba('ссылки на личное не читает и называет обе', TAJNA not in t and 'komanda/s.md' in t.split('===')[0] and 'komanda/papka/' in t.split('===')[0])
proba('чужое по ссылке: файл и файл в папке', so_ssylkami(lambda: print([B.v_chuzhoj(x) for x in ('komanda/s.md', 'komanda/papka/a.md', 'komanda/README.md')])).strip() == '[True, True, False]')

t = sprosit('джинн', {})
proba('настоящий читатель без клона говорит', 'НЕ ИСКАЛА: нет клона komi-perm-game-calendar' in t)
t = sprosit('сервер', {'ii-komanda': {'komanda/README.md': 'пусто', 'komanda/a.md': 'сервер', 'komanda/zadaniya/proverki/k.md': 'сервер', 'komnata/b.md': 'сервер'}})
proba('копии и черновики не показывает', 'komanda/a.md:' in t and 'proverki/k.md' not in t)
proba('полка берёт только свои папки, место - один раз', mesta(t) == ['[команда] ii-komanda (main) komanda/a.md:1'])
t = sprosit('урок октава', {'teacher-workpad': {f'u{i}.md': 'урок' for i in range(9)}, 'komi-perm-game-calendar': {f'docs/k{i}.md': 'октава' for i in range(9)}})
proba('полки по кругу: первые два места - с разных', len({m.split(']')[0] for m in mesta(t)[:2]}) == 2)
proba('названы обе полки, а не одна', {'уроки', 'календарь'} <= set(polki('урок и октава')))
nichej = dict(k, slova=[('бульдозер', 'уроки'), ('бульдозер', 'календарь')])
proba('слово двух полок поровну - тема не узнана', not K.uznala(nichej, K.polki_voprosa(nichej, 'бульдозер', I.osnovy, I.pohozhi)) if hasattr(K, 'uznala') else False)

# ---------- тема: узнана только по своему слову ----------
derevo = lambda *n: dict(k, slova=[('урок', 'уроки')], temy=['замок', 'ключи'], roditel={}, uzel_polka={f'у{i}': p for i, (p, _) in enumerate(n)}, nazvaniya=[(f'у{i}', s) for i, (_, s) in enumerate(n)])
def tema(q, *n): m = derevo(*n); r = K.polki_voprosa(m, q, I.osnovy, I.pohozhi); return r, hasattr(K, 'uznala') and K.uznala(m, r)
r, da = tema('Почему это только после урока?', ('логика', 'Почему это так'), ('команда', 'Только последнее'))
proba('пустые слова названий не считаются', [p for p, _, _ in r] == ['уроки'] and da)
r, _ = tema('последний', ('логика', 'После праздника'))
proba('пустое слово названия не ловит длинное слово вопроса', not r)
r, da = tema('красный бульдозер', ('команда', 'Красный бульдозер'))
proba('одни слова названий тему не узнают, но полку называют', [p for p, _, _ in r] == ['команда'] and not da)
r, da = tema('замок', ('команда', 'Сервер'))
proba('балл «решения» тему не узнаёт', [p for p, _, _ in r] == ['решения'] and not da)
r, _ = tema('замок ключи красный', ('команда', 'Красный бульдозер'))
proba('«решения» не вытесняют полку', 'команда' in [p for p, _, _ in r])
r, _ = tema('бульдозер', ('закрыто', 'Бульдозер'))
proba('закрытое называется только своим словом', not r)
t = skazala('бот', {'teacher-workpad': {'u.md': 'бот'}, 'max-class-bot': {'z.md': TAJNA}})
proba('одно закрытое слово не глушит открытые полки', 'Тему не узнала' in t and 'u.md' in t and TAJNA not in t and 'z.md' not in t)

q = 'урок, приложение и конспект'
proba('слабую полку, которую не искала, называет', 'слабее похожи' in skazala(q, {'teacher-workpad': {'u.md': 'урок'}}) and any(p == 'живой_конспект' for p, _ in K.slabee(k, q, I.osnovy, I.pohozhi)))

# ---------- чего не смотрела ----------
t = sprosit('бульдозер', {'ii-komanda': {'komanda/README.md': 'пусто', 'slovar/s.md': 'бульдозер', 'komnata/b.md': 'бульдозер', 'x.json': 'бульдозер'}, 'teacher-workpad': {'u.js': 'бульдозер'}})
ne = [s for s in t.split('\n') if s.startswith('НЕ СМОТРЕЛА')]
proba('называет пропущенные папки и виды файлов', any('slovar/' in s and 'komnata/' in s and '.json' in s for s in ne) and any('teacher-workpad' in s and '.js ' in s for s in ne))
proba('папку, которую смотрела, пропущенной не называет', not any('komanda/' in s for s in ne) and not any('teacher-workpad' in s and 'папки' in s for s in ne))
t = sprosit('джинн', {'teacher-workpad': {'u.md': 'джинн', 'u.js': 'джинн'}})
proba('пошла на остальные полки - говорит и о них', 'ищу на всех остальных' in t and any(s.startswith('НЕ СМОТРЕЛА: teacher-workpad') for s in t.split('\n')))
def vetka_knigi():
    """Клон календаря открыт на main, мир книги - только в origin/mir-knigi."""
    g = ['git', '-C', '../komi-perm-game-calendar', '-c', 'user.name=p', '-c', 'user.email=p@p']
    for a in (['add', '-A'], ['commit', '-q', '-m', 'проба'], ['update-ref', 'refs/remotes/origin/mir-knigi', 'HEAD']): subprocess.run(g + a, check=True, capture_output=True)
    I.glavnoe(['джинн'])
t = na_diske({'komi-perm-game-calendar': {'docs/mir/a.md': 'джинн', 'data/k.json': 'джинн'}}, vetka_knigi)
proba('ветку без переключения читает и о её файлах говорит', 'docs/mir/a.md:1' in t and 'НЕ СМОТРЕЛА: komi-perm-game-calendar (mir-knigi)' in t and '.json (1)' in t)
t = sprosit('бульдозер', {'ii-komanda': {'komanda/README.md': 'пусто', 'x.json': 'бульдозер'}})
proba('не пишет «ни в одной записи»', 'ни в одной записи' not in t and 'НЕ СМОТРЕЛА' in t.split('=== Решения')[1])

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
