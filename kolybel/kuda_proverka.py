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
