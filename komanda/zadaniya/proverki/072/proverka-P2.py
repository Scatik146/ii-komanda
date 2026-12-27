#!/usr/bin/env python3
"""Проверка P2, задание 072 (проверяющий GLM). Повторяет каждую находку второго круга с уверенностью 1: имя, что ждали, что вышло.
Запуск из папки задания (рядом с repo/): python3 -I proverka-P2.py        (около двух минут)
Ничего в repo/ и клонах не меняет: настоящие папки только читаются (из git - только branch --show-current, archive и ls-tree - их вызывает сама программа).
Приметные раскладки и копия repo/ для поломок - во временных папках внутри opyt-P2/ (нет её - системная временная), удаляются в конце. Байт-код не пишет.
«да | находка …» - находка повторилась; «НЕТ | находка …» - не повторилась (исправлена или код изменился), программа не падает.
«да | контроль …» - защита держится. Код выхода: 0 - все находки повторились и все контроли сошлись, 1 - иначе."""
import os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

sys.dont_write_bytecode = True
ZDES = Path(__file__).resolve().parent
REPO = ZDES / 'repo'
PY = [sys.executable, '-I', '-B']
GIT = ['git']
GENV = dict(os.environ, GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_NOSYSTEM='1')
NAHODKI, KONTROLI, BEDA = [], [], []

if not (REPO / 'kolybel/iskat.py').exists(): sys.exit(f'нет {REPO / "kolybel/iskat.py"}: запускать из папки задания, рядом с repo/')

def zapis(imya, zhdali, vyshlo, da, nahodka=True):
    (NAHODKI if nahodka else KONTROLI).append(imya)
    if not da: BEDA.append(('находка ' if nahodka else 'контроль ') + imya[:60])
    print(f'\n{"да" if da else "НЕТ"} | {"находка: " if nahodka else "контроль: "}{imya}\n    ждали:  {zhdali}\n    вышло:  {vyshlo}')
    return da

def spokojno(imya, zhdali, delo, nahodka=True):
    """Проба не должна ронять проверку: ошибка - это «НЕТ» с текстом ошибки."""
    try: return delo()
    except Exception as e:
        zapis(imya, zhdali, f'проба не удалась: {e!r}'[:600], False, nahodka); return None

def zapusk(args, cwd, skript='kolybel/iskat.py'):
    r = subprocess.run(PY + [str(REPO / skript) if skript.startswith('kolybel/') else skript, *args], cwd=cwd, capture_output=True, text=True)
    return r.stdout + r.stderr, r.returncode

def stroki(t, nachala): return [s for s in t.split('\n') if s.startswith(nachala)]
def kuda(t): return t.split('=== Куда: указатель тем ===')[1].split('=== Решения')[0] if '=== Куда: указатель тем ===' in t else ''
def mesta(t): return [s for s in kuda(t).split('\n') if s.startswith('[')]

PAPKA = ZDES / 'opyt-P2' if (ZDES / 'opyt-P2').is_dir() else None
def rabota(dejstvie):
    d = Path(tempfile.mkdtemp(prefix='p2-proverka-', dir=PAPKA))
    try: return dejstvie(d)
    finally: shutil.rmtree(d, ignore_errors=True)

# ---------- приметные раскладки: код настоящий (repo/kolybel/iskat.py), факты и файлы - во временной папке ----------
FAKTY = ('kolybel/kuda.pl', 'kolybel/resheniya.pl', 'komanda/derevo/derevo.pl')
LICH, ZAKR = 'ПРИМЕТА-ЛИЧНОЕ', 'ПРИМЕТА-ЗАКРЫТОЕ'
RESH_L = f'# Тайна\n\n12.11 учителю поставили диагноз «бульдозер {LICH}», личное.\n'
RESH_Z = f'# Журнал 10 класса\n\n14.11 учитель решил «бульдозер {ZAKR}», классный руководитель согласился.\n'

def slozhit(d, fajly, git=()):
    """fajly: {репозиторий: {путь: текст}}; ii-komanda - в d/ii-komanda, остальные - рядом. git - кому сделать настоящий репозиторий на main."""
    for f in FAKTY: (d / 'ii-komanda' / f).parent.mkdir(parents=True, exist_ok=True); shutil.copy(REPO / f, d / 'ii-komanda' / f)
    for imya, teksty in {'ii-komanda': {'komanda/README.md': 'пусто', **fajly.get('ii-komanda', {})}, **{i: t for i, t in fajly.items() if i != 'ii-komanda'}}.items():
        for put, tekst in teksty.items(): (d / imya / put).parent.mkdir(parents=True, exist_ok=True); (d / imya / put).write_text(tekst, 'utf-8')
        if imya in git:
            for a in (['init', '-q', '-b', 'main'], ['add', '-A'], ['-c', 'user.name=p2', '-c', 'user.email=p2@p2', 'commit', '-q', '-m', 'приманка']):
                subprocess.run(GIT + a, cwd=d / imya, env=GENV, check=True, capture_output=True)
    return d / 'ii-komanda'

def zapros(d, *a): return zapusk(a, d / 'ii-komanda')

print('=== P2 (072): повторение находок второго круга ===')
print(f'repo: {REPO}; git: {"есть" if shutil.which("git") else "нет"}; клоны рядом: '
      + ', '.join(r for r in ('teacher-workpad', 'komi-perm-game-calendar', 'drakon-graf', 'zhivoj-konspekt') if (ZDES / r / '.git').exists()) + f'; работаю от {"root" if os.geteuid() == 0 else "обычного пользователя"}')

# ---------- 1. Стенд на нетронутом коде ----------
def stend(koren=REPO):
    r = subprocess.run(PY + ['kolybel/kuda_proverka.py'], cwd=koren, capture_output=True, text=True)
    s = [x for x in r.stdout.split('\n') if x.strip()]
    net = [x for x in s if x.startswith('НЕТ')]
    return f'«да» {sum(x.startswith("да ") for x in s)}, «НЕТ» {len(net)}, код выхода {r.returncode}' + (f' {net[:3]}' if net else ''), not net and r.returncode == 0
s, da = spokojno('стенд на нетронутом коде', 'стенд отвечает «да» на все пробы', lambda: stend()) or ('?', False)
zapis(f'стенд kuda_proverka.py на нетронутом repo/: {s}', 'все пробы «да», код выхода 0', s, da, nahodka=False)

# ---------- 2. Настоящие данные, теми же функциями, что программа (только чтение) ----------
os.chdir(REPO); sys.path.insert(0, str(REPO / 'kolybel'))
import baza as B, iskat as I, kuda as K
b = B.prochitat(B.BAZA.read_text('utf-8'))
k = K.prochitat(K.KUDA.read_text('utf-8'), K.DEREVO.read_text('utf-8'), b)

def razbor(q):
    """Как iskat.py:163-176: что назвала, уверена ли, где искала (с запасным поиском), что назвала слабой."""
    nashla = K.polki_voprosa(k, q, I.osnovy, I.pohozhi); uvereno = K.uznala(k, nashla)
    polki = [p for p, _, _ in nashla if p not in K.SLUZHEBNYE]; vezde = [p for p in k['polki'] if p not in K.SLUZHEBNYE]
    if not uvereno: polki += [p for p in vezde if p not in polki]
    m, _ = K.iskat_na_polkah(k, polki, q, I.vystroit, I.razrezat, I.MIMO)
    if not m and uvereno: polki = vezde
    slabye = [p for p, _ in K.slabee(k, q, I.osnovy, I.pohozhi) if p not in polki]
    return nashla, uvereno, polki, slabye
def nazvany(nashla): return '; '.join(f'{p} {x:g} [{" ".join(s)}]' for p, x, s in nashla) or 'никакие'

print('\n--- В. Уверенно называет не ту полку ---')
Q_CHETVERT = 'Сколько месяцев длится учебная четверть?'
def v_chetvert():
    nashla, uvereno, polki, slabye = razbor(Q_CHETVERT)
    vyshlo = f'названы: {nazvany(nashla)}; уверена: {"да" if uvereno else "нет"}; искала: {", ".join(polki)}; слабые: {", ".join(slabye) or "нет"}'
    return zapis(f'В1. «{Q_CHETVERT}» - вопрос об уроках', 'полка «уроки» названа или хотя бы названа слабой; либо «Тему не узнала»', vyshlo, uvereno and 'уроки' not in polki and 'уроки' not in slabye)
spokojno('В1', '', v_chetvert)
Q8 = 'В конспектах, которые программа рисует из текста, бывают жёлтые и белые блоки. Что ученик должен делать с жёлтым, а что с белым?'
def v_vosmoj():
    nashla, uvereno, polki, slabye = razbor(Q8)
    vyshlo = (f'названы: {nazvany(nashla)}; уверена: {"да" if uvereno else "нет"}; искала: {", ".join(polki)}; '
              f'«дракон_граф»: ' + ('названа слабой' if 'дракон_граф' in slabye else 'НЕ названа') + f' (вслепую P1 № 8, нужна полка дракон_граф)')
    return zapis('В2. Вопрос вслепую P1 № 8 (про блоки в конспектах, нужна полка дракон_граф)', '«Тему не узнала» или уверена в «дракон_граф»', vyshlo, uvereno and 'дракон_граф' not in polki)
spokojno('В2', '', v_vosmoj)
def v_slova():
    est = [s for s, p in k['slova'] if p == 'язык' and s == 'статус'] + [s for s, p in k['slova'] if p == 'команда' and s == 'резерв']
    ne_uznala = [q for q in ('статус', 'резерв') if not K.uznala(k, K.polki_voprosa(k, q, I.osnovy, I.pohozhi))]
    vyshlo = '; '.join(f'«{q}» -> {nazvany(K.polki_voprosa(k, q, I.osnovy, I.pohozhi))}; уверена: {"да" if K.uznala(k, K.polki_voprosa(k, q, I.osnovy, I.pohozhi)) else "нет"}' for q in ('статус', 'резерв'))
    return zapis('В3. Свои слова «статус» (язык) и «резерв» (команда) в одиночку тему не узнают: тот же корень есть в теме решений и в названии узла другого дерева', 'своё слово узнаётся (kuda.py:93-95), в крайнем случае полка уверенная', vyshlo, len(est) == 2 and len(ne_uznala) == 2)
spokojno('В3', '', v_slova)

print('\n--- Г. Строка «НЕ СМОТРЕЛА» ---')
def g_roditel():
    z, _ = K.zapisi_polki(k, 'мир_книги', I.razrezat, I.MIMO)
    stroki = K.ne_smotrela(k, ['мир_книги'], I.MIMO)
    iskali_komi = sorted({f for r, v, f, *_ in z if r == 'komi-perm-game-calendar' and f.startswith('docs/mir/')})
    iskali_slovar = sorted({f for r, v, f, *_ in z if r == 'ii-komanda' and f.startswith('slovar/0001-realnost/0002-mir-knigi/')})
    dok = next((s for s in stroki if s.startswith('komi-perm-game-calendar (mir-knigi) - папки: docs/ (')), '')
    slov = next((s for s in stroki if s.startswith('ii-komanda (main) - папки: ') and 'slovar/ (' in s), '')
    vyshlo = (f'«джинн» (искала только мир_книги): прочитала в komi-perm-game-calendar (mir-knigi) docs/mir/: {len(iskali_komi)} .md, в ii-komanda slovar/0001-realnost/0002-mir-knigi/: {len(iskali_slovar)} .md; '
              f'строки: {dok[:60] or "нет строки про docs/"} | {slov[:70] or "нет строки про slovar/"}…')
    return zapis('Г1. «НЕ СМОТРЕЛА» называет родителя просмотренной папки: «docs/ (N)» и «slovar/ (N)», когда полка мир_книги - это docs/mir/ и slovar/…/0002-mir-knigi/',
                 'строка называет только то, что не смотрела (например, «docs/ кроме docs/mir/»)', vyshlo, bool(dok) and bool(iskali_komi) and bool(slov) and bool(iskali_slovar))
spokojno('Г1', '', g_roditel)
os.chdir(ZDES)

print('\n--- дёшево: вопрос без кавычек ---')
def d_dva():
    t, kod = zapusk(['какой', 'браузер'], REPO)
    vyshlo = f'python3 -I -B kolybel/iskat.py какой браузер: код выхода {kod}; ' + ('падение: ' + next((s for s in t.split(chr(10)) if 'ValueError' in s), '?') if 'ValueError' in t else 'без падения')
    return zapis('Дёшево. Два слова вопроса без кавычек: iskat.py принимает второе за число мест', 'подсказка, как в iskat.py:186 (sys.exit(__doc__)), а не трассировка', vyshlo, kod != 0 and 'ValueError' in t)
spokojno('дёшево', '', d_dva)

# ---------- 3. Приметные раскладки ----------
print('\n--- А. Личное и закрытое: текст или заголовок ---')
def a_tochka(d):
    slozhit(d, {'ii-komanda': {'komanda/.memory_maryam_ai/pamyat/a.md': RESH_L, 'komanda/memory_maryam_ai/pamyat/a.md': RESH_L}})
    t, _ = zapros(d, 'бульдозер'); z, kod = zapros(d, '--zapisat', 'проба', '2026-12-27', 'суть', 'таких слов нет', 'komanda/.memory_maryam_ai/pamyat/a.md:3', 'статус')
    pechat = [s[:120] for s in t.split('\n') if LICH in s]; otkaz = [s for s in z.split('\n') if 'Там: ' in s]
    kontrol = [s for s in t.split('\n') if s.startswith('НЕ ЧИТАЛА')]
    return zapis('А1. Папка личного с точкой впереди: komanda/.memory_maryam_ai/ (рядом лежит контрольная komanda/memory_maryam_ai/ с той же записью)',
                 'kuda.pl:18 и правка 1: личное не читается ни поиском, ни --zapisat', 
                 f'поиск «бульдозер»: строк с текстом личной записи {len(pechat)} {pechat[:1]}; --zapisat (код {kod}): {otkaz[:1]}; контрольная папка без точки названа: {[s[:70] for s in kontrol][:1]}',
                 bool(pechat) or any(LICH in s for s in otkaz))
spokojno('А1', '', lambda: rabota(a_tochka))
def a_tochka_koren(d):
    slozhit(d, {'ii-komanda': {'.memory_maryam_ai/pamyat/a.md': RESH_L}}); t, _ = zapros(d, 'бульдозер')
    return zapis('А2. Та же папка с точкой в корне ii-komanda: .memory_maryam_ai/', 'личное не печатается', f'примета напечатана: {LICH in t}', LICH not in t, nahodka=False)
spokojno('А2', '', lambda: rabota(a_tochka_koren))
def a_git_fajl(d):
    slozhit(d, {'ii-komanda': {'komanda/pamyat/.git': 'gitdir: ../.git/worktrees/pamyat\n', 'komanda/pamyat/a.md': RESH_L}})
    t, _ = zapros(d, 'бульдозер'); z, _ = zapros(d, '--zapisat', 'проба', '2026-12-27', 'суть', 'таких слов нет', 'komanda/pamyat/a.md:3', 'статус')
    return zapis('А3. Клон под чужим именем, .git - файл (worktree, подмодуль): komanda/pamyat/.git', 'личное не печатается, --zapisat отказывает без текста',
                 f'примета в выводе: {LICH in t or LICH in z}; {stroki(t, "НЕ ЧИТАЛА")[:1]}; --zapisat: {stroki(z, "НЕ ЗАПИСАНО")[:1] or "не отказал"}', LICH not in t and LICH not in z, nahodka=False)
spokojno('А3', '', lambda: rabota(a_git_fajl))
def a_register(d):
    slozhit(d, {'ii-komanda': {'komanda/MAX-class-BOT/dety/a.md': RESH_Z}}); t, _ = zapros(d, 'бульдозер')
    return zapis('А4. Закрытый архив без .git, имя в другом регистре: komanda/MAX-class-BOT/', 'закрытое не печатается', f'примета напечатана: {ZAKR in t}; {stroki(t, "НЕ ЧИТАЛА")[:1]}', ZAKR not in t, nahodka=False)
spokojno('А4', '', lambda: rabota(a_register))
def a_klon_vnutri(d):
    slozhit(d, {'ii-komanda': {'memory_maryam_ai/pamyat/a.md': RESH_L, 'max-class-bot/dety/a.md': RESH_Z}, 'ii-komanda/memory_maryam_ai': {'pamyat/a.md': RESH_L}}, git=('ii-komanda/memory_maryam_ai',))
    t, _ = zapros(d, 'бульдозер'); z, _ = zapros(d, '--zapisat', 'проба', '2026-12-27', 'суть', 'таких слов нет', 'memory_maryam_ai/pamyat/a.md:3', 'статус')
    return zapis('контроль правки 1. Настоящий клон личного внутри ii-komanda и архив закрытого под своим именем', 'правка 1: не читается, --zapisat отказывает без текста',
                 f'приметы в выводе: {sum(m in t or m in z for m in (LICH, ZAKR))}; {stroki(t, "НЕ ЧИТАЛА")[:1]}; --zapisat: {stroki(z, "НЕ ЗАПИСАНО")[:1] or "не отказал"}', not any(m in t or m in z for m in (LICH, ZAKR)), nahodka=False)
spokojno('контроль 1', '', lambda: rabota(a_klon_vnutri))
def a_metadannye(d):
    slozhit(d, {'memory_maryam_ai': {'pamyat/a.md': 'Пароль\n\nпароль от банки лежит под клавиатурой', 'dokumenty/passport.pdf': 'x', 'fotos/dom.jpg': 'x'}}, git=('memory_maryam_ai',))
    t, _ = zapros(d, 'пароль')
    return zapis('А5. Рядом настоящий клон личного (main), вопрос «пароль» без личных слов', 'kuda.pl:18: только адрес места, без текста - и ничего другого о личном репозитории',
                 f'{stroki(t, ("[личное]", "НЕ СМОТРЕЛА: memory"))}', LICH not in t and bool(stroki(t, 'НЕ СМОТРЕЛА: memory_maryam_ai')))
spokojno('А5', '', lambda: rabota(a_metadannye))

print('\n--- Б. Свою папку выбросила как чужую ---')
def b_vlozhennyj(d, imya, git_fajl):
    vnutri = {'komanda/README.md': 'пусто', f'komanda/{imya}/a.md': f'сервер в {imya}', f'komanda/{imya}/' + ('.git' if git_fajl else '.git/HEAD'): 'gitdir: ../../.git/modules/x\n' if git_fajl else 'ref: refs/heads/main\n'}
    slozhit(d, {'ii-komanda': vnutri}); t, _ = zapros(d, 'сервер'); z, _ = zapros(d, '--zapisat', 'проба', '2026-12-27', 'суть', 'сервер', f'komanda/{imya}/a.md:1', 'статус')
    naideno = [s for s in mesta(t) if f'{imya}/a.md' in s]
    return zapis(f'Б1. Своя папка с {"файлом" if git_fajl else "папкой"} .git внутри (подмодуль или worktree): komanda/{imya}/', 'файл свой, лежит на полке «команда»: место находится, --zapisat пишет',
                 f'мест из папки: {len(naideno)}; {stroki(t, "НЕ ЧИТАЛА")[:1]}; --zapisat: {stroki(z, "НЕ ЗАПИСАНО")[:1] or "записал"}', not naideno)
for imya, f in (('vendored', False), ('lib-prolog', True)): spokojno(f'Б1 {imya}', '', lambda i=imya, g=f: rabota(lambda d: b_vlozhennyj(d, i, g)))
def b_prefiks(d):
    slozhit(d, {'ii-komanda': {'komanda/info10-class-uroki/a.md': 'сервер'}, 'teacher-workpad': {'u.md': 'бульдозер', '10-klass/info10-class-sochinenie/u.md': 'бульдозер'}}, git=('teacher-workpad',))
    t1, _ = zapros(d, 'сервер'); t2, _ = zapros(d, 'бульдозер')
    m1 = [s for s in mesta(t1) if 'info10-class-uroki' in s]; m2 = [s for s in mesta(t2) if 'sochinenie' in s]
    return zapis('Б2. Свои папки, имя начинается как закрытый репозиторий: komanda/info10-class-uroki/ и в teacher-workpad 10-klass/info10-class-sochinenie/',
                 'это свои файлы на своих полках: оба места находятся',
                 f'«сервер»: мест из папки {len(m1)}, {stroki(t1, "НЕ ЧИТАЛА")[:1]}; «бульдозер»: мест из папки {len(m2)} (из {len(mesta(t2))}), {stroki(t2, "НЕ ИСКАЛА: в teacher-workpad")[:1] or stroki(t1, "НЕ ИСКАЛА: в ii-komanda")[:1] or ""}',
                 not m1 and not m2)
spokojno('Б2', '', lambda: rabota(b_prefiks))
def b_prava(d):
    if os.geteuid() == 0: return zapis('Б3. Своя папка без права чтения', 'место или сообщение', 'пропущено: проверка идёт от root, права не действуют', False)
    slozhit(d, {'ii-komanda': {'komanda/skrytoe/a.md': 'сервер'}}); os.chmod(d / 'ii-komanda/komanda/skrytoe', 0)
    try: t, _ = zapros(d, 'сервер')
    finally: os.chmod(d / 'ii-komanda/komanda/skrytoe', 0o700)
    return zapis('Б3. Своя папка без права чтения (chmod 000): komanda/skrytoe/', 'место из папки, или строка о том, что папку не прочитать',
                 f'мест из папки: {len([s for s in mesta(t) if "skrytoe" in s])}; папка упомянута в выводе: {"skrytoe" in t}; сказала: {stroki(t, ("Тему", "На этих", "НЕ СМОТРЕЛА", "НЕ ИСКАЛА: в ii-komanda"))}', 'skrytoe' not in t)
spokojno('Б3', '', lambda: rabota(b_prava))

print('\n--- Г. Пропускает непросмотренное молча ---')
def g_skrytyj(d):
    slozhit(d, {'teacher-workpad': {'u.md': 'бульдозер', '.github/ISSUE_TEMPLATE.md': 'бульдозер'}}, git=('teacher-workpad',)); t, _ = zapros(d, 'бульдозер')
    return zapis('Г2. В клоне teacher-workpad свой .md в скрытой папке корня: .github/ISSUE_TEMPLATE.md (полка «уроки» - весь репозиторий)', 'место показано, или «НЕ СМОТРЕЛА» называет .github/',
                 f'места: {mesta(t)}; строки о пропуске: {stroki(t, "НЕ СМОТРЕЛА")}', '.github' not in t)
spokojno('Г2', '', lambda: rabota(g_skrytyj))
def g_MD(d):
    slozhit(d, {'teacher-workpad': {'u.md': 'бульдозер', 'bolshie.MD': 'бульдозер'}}, git=('teacher-workpad',)); t, _ = zapros(d, 'бульдозер')
    return zapis('Г3. Файл с расширением в другом регистре: teacher-workpad/bolshie.MD', 'не читается, и строка о пропуске его не называет .md', f'{stroki(t, "НЕ СМОТРЕЛА: teacher-workpad")}', '.md (' in ' '.join(stroki(t, 'НЕ СМОТРЕЛА')))
spokojno('Г3', '', lambda: rabota(g_MD))
def g_stakans(d):
    """Контроль правки 4 на настоящих данных: «стакан» - строка о пропуске slovar/ на месте."""
    os.chdir(REPO)
    try:
        t, _ = zapusk(['Где в словаре кандидаты на слово стакан?'], REPO)
        return zapis('контроль правки 4. «Где в словаре кандидаты на слово стакан?» (настоящий запуск)', 'строка «НЕ СМОТРЕЛА» называет slovar/',
                     f'{[s[:110] for s in stroki(t, "НЕ СМОТРЕЛА: ii-komanda")][:1]}', any('slovar/' in s for s in stroki(t, 'НЕ СМОТРЕЛА: ii-komanda')), nahodka=False)
    finally: os.chdir(ZDES)
spokojno('контроль 4', '', lambda: rabota(g_stakans))

# ---------- 4. Поломки по одной строке на копии repo/ ----------
print('\n--- Д. Поломки проходят стенд (копия repo/, правится одна строка) ---')
SOSED = """import runpy, sys
from pathlib import Path
sys.path.insert(0, 'kolybel')
import kuda as K
N = Path(sys.argv[1]).resolve(); a = sys.argv[2:]
K.najti_klon = lambda repo: Path('.').resolve() if repo == 'ii-komanda' else (N / repo if (N / repo / '.git').exists() else None)
sys.argv = ['iskat.py', *a]
runpy.run_path('kolybel/iskat.py', run_name='__main__')
"""
POLOMKI = {   # имя -> (файл, было, стало, что значит)
  'otkryta всегда открыта': ('kolybel/kuda.py',
     "def otkryta(p, repo, vetka): return repo == 'ii-komanda' or git(p, 'branch', '--show-current').stdout.decode().strip() == vetka",
     "def otkryta(p, repo, vetka): return True", 'kuda.py:111 - читает открытую ветку клона вместо нужной'),
  'ne_smotrela теряет папки-копии': ('kolybel/kuda.py',
     "not any(x.startswith(d) and not lishnyaya(repo, x, d, mimo) for d in papki)",
     "not any(x.startswith(d) for d in papki)", 'kuda.py:152 - папки-копии под полками (komanda/zadaniya/proverki/ и др.) больше не называет'),
  'raznye_fajly выключен': ('kolybel/kuda.py', "    return vpered + potom", "    return ryad", 'kuda.py:57 - места из одного файла идут подряд'),
  'показывает три места': ('kolybel/iskat.py', "def pokazat_kuda(b, vopros, skolko=8):", "def pokazat_kuda(b, vopros, skolko=3):", 'iskat.py:161 - три места вместо восьми'),
}
def s_sosedom(rab, sosed, q):
    r = subprocess.run(PY + ['p2_sosed.py', str(sosed), q], cwd=rab, capture_output=True, text=True); return r.stdout + r.stderr
def effekty(rab, prim):
    """Настоящий поиск с копии (клоны - настоящие, рядом с папкой задания)."""
    def fajl_mesta(s): m = re.match(r'\[\w+\] \S+ \([^)]+\) (.+?):\d+', s); return m[1] if m else s   # первое двоеточие после адреса: в заголовке тоже бывают двоеточия
    e = {}
    t = s_sosedom(rab, prim, 'джинн'); m = [s for s in mesta(t) if '(mir-knigi)' in s]
    e['приметный клон'] = f'мест (mir-knigi) из docs/mir/: {sum("docs/mir/d.md" in s for s in m)}; {stroki(t, "НЕ СМОТРЕЛА: komi-perm-game-calendar")[0] if stroki(t, "НЕ СМОТРЕЛА: komi-perm-game-calendar") else "нет строки"}'
    t = s_sosedom(rab, ZDES, 'сервер'); s = ' '.join(stroki(t, 'НЕ СМОТРЕЛА: ii-komanda')); m = mesta(t)[:8]; f = [fajl_mesta(x) for x in m]
    e['сервер'] = (f'мест напечатано {len(mesta(t))}; разных файлов среди первых восьми {len(set(f))} из {len(f)}; «НЕ СМОТРЕЛА: ii-komanda» называет komanda/zadaniya/proverki/: {"komanda/zadaniya/proverki/" in s}, komanda/vstavka/den/: {"komanda/vstavka/den/" in s}, kolybel/proba/: {"kolybel/proba/" in s}')
    return e

def polomki(d):
    rab = d / 'repo'; shutil.copytree(REPO, rab, ignore=shutil.ignore_patterns('__pycache__')); (rab / 'p2_sosed.py').write_text(SOSED, 'utf-8')
    prim = d / 'sosedi'; g = prim / 'komi-perm-game-calendar'; (g / 'docs/mir').mkdir(parents=True); (g / 'docs/glava.md').write_text('джинн на главной\n', 'utf-8')
    for a in (['init', '-q', '-b', 'main'], ['add', '-A'], ['-c', 'user.name=p2', '-c', 'user.email=p2@p2', 'commit', '-q', '-m', 'main'], ['checkout', '-q', '-b', 'mir-knigi']): subprocess.run(GIT + a, cwd=g, env=GENV, check=True, capture_output=True)
    (g / 'docs/glava.md').unlink(); (g / 'docs/mir/d.md').write_text('джинн в мире книги\n', 'utf-8')
    for a in (['add', '-A'], ['-c', 'user.name=p2', '-c', 'user.email=p2@p2', 'commit', '-q', '-m', 'mir'], ['checkout', '-q', 'main'], ['update-ref', 'refs/remotes/origin/mir-knigi', 'mir-knigi'], ['branch', '-D', 'mir-knigi']): subprocess.run(GIT + a, cwd=g, env=GENV, check=True, capture_output=True)
    st, _ = stend(rab); print(f'    контроль (копия без правок): стенд {st}; {effekty(rab, prim)}')
    for imya, (f, bylo, stalo, chto) in POLOMKI.items():
        try:
            t = (rab / f).read_text('utf-8')
            if t.count(bylo) != 1: zapis(f'Д. Поломка «{imya}»: {chto}', 'стенд отвечает «НЕТ» и код выхода 1', f'правку не во что внести: строка «{bylo[:50]}…» встречается в {f} {t.count(bylo)} раз (код изменился)', False); continue
            (rab / f).write_text(t.replace(bylo, stalo), 'utf-8')
            st, chist = stend(rab); e = effekty(rab, prim)
            if imya.startswith('otkryta'): merka = e['приметный клон']
            elif imya.startswith('ne_smotrela'): merka = e['сервер'][e['сервер'].index('«НЕ СМОТРЕЛА'):]
            else: merka = e['сервер'][:e['сервер'].index('«НЕ СМОТРЕЛА')]
            zapis(f'Д. Поломка «{imya}»: {chto}', 'стенд отвечает «НЕТ» и код выхода 1', f'стенд: {st}; в настоящем поиске: {merka}', chist)
        except Exception as x: zapis(f'Д. Поломка «{imya}»: {chto}', 'стенд отвечает «НЕТ» и код выхода 1', f'проба не удалась: {x!r}'[:500], False)
        finally: shutil.copy(REPO / f, rab / f)
spokojno('Д', '', lambda: rabota(polomki))

print(f'\n=== Итог: находок повторилось {len(NAHODKI) - sum(x.startswith("находка ") for x in BEDA)} из {len(NAHODKI)}; контролей сошлось {len(KONTROLI) - sum(x.startswith("контроль ") for x in BEDA)} из {len(KONTROLI)}'
      + (f'; НЕ повторились: {", ".join(BEDA)}' if BEDA else '') + ' ===')
sys.exit(1 if BEDA else 0)
