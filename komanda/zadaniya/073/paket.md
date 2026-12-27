# Задание 073: проверь последние правки указателя тем

Ты проверяющий. Код, правки и пробы писала Марьям (Claude). Правило команды: автор и проверяющий - разные. Всё нужное лежит в этом файле: сначала правки (diff), потом файлы целиком, уже с правками. Код не переписывай: нужны находки, исправляет автор кода.

## Что это

`kolybel/iskat.py` - поиск по записям команды. На вопрос он называет полку (тему), репозиторий и ветку, потом показывает места. `kuda.py` - указатель тем, `baza.py` - чтение фактов и обход файлов, `kuda.pl` - факты: полки, репозитории, слова. `kuda_proverka.py` - стенд, 63 пробы.

Репозиторий `ii-komanda` открытый. Личный (`memory_maryam_ai`) и закрытые (`max-class-bot`, `info10-class`) печатать нельзя. Дорогие ошибки: напечатать личное или закрытое; прочитать не ту ветку; промолчать о том, чего не смотрела.

## Что исправлено (слова Марьям, проверь)

1. **Стенд, ветка.** Раньше не замечал, что вместо нужной ветки читается открытая. Теперь у клона на `main` и в `origin/mir-knigi` разный текст, место должно прийти из нужной ветки.
2. **Стенд, папки-копии.** Раньше не замечал, что строка «НЕ СМОТРЕЛА» теряет папки-копии. Теперь она обязана назвать `komanda/zadaniya/proverki/`.
3. **Закрытое по имени.** Раньше имя закрытого репозитория сравнивалось только с начала имени папки, и папка `.max-class-bot` печаталась. Теперь имя ищется в любом месте и в любом регистре. `baza.py`: `chuzhaya`.
4. **Папка без права чтения.** Раньше поиск падал. Теперь он её называет, а `--zapisat` отказывает. `baza.py`: `chuzhaya`, `obhod`, `v_chuzhoj`, `zapis_na_stroke`.
5. **Стенд, места.** Восемь мест, из одного файла в начале не больше двух.
6. **Вопрос без кавычек.** Подсказка вместо `ValueError`. `iskat.py`: `glavnoe`.

## Вопросы

- **А.** Закрывает ли каждая правка свою ошибку? Ответь по каждому номеру: да, нет или не знаю.
- **Б.** Что правка сломала: где раньше было верно, а теперь ложный отказ, пропуск или падение?
- **В.** Как всё-таки напечатать закрытое из папки внутри `ii-komanda`, в имени которой есть имя закрытого репозитория? Пройди и поиск, и `--zapisat`.
- **Г.** Есть ли проба, которая говорит «да» не по той причине? Папка без права чтения изображена подменой `os.scandir`, `os.stat`, `os.lstat`: чем это отличается от настоящего запрета?
- **Д.** Какую поломку именно этих правок не увидит ни одна проба? Дай замену: было - стало.

**Уже знаем, не пиши:** папку, переименованную так, что имени репозитория в ней нет, и без `.git`; скрытую папку в самом корне программа пропускает молча; один файл `.md` без права чтения роняет поиск; закрытая папка внутри ветки соседнего клона, которую читают через git, печатается; свою папку с похожим именем или с `.git` внутри считает чужой; «НЕ СМОТРЕЛА» называет родителя просмотренной папки; о личном репозитории печатает адреса и виды файлов; бывает уверена в чужой полке от одного слова.

## Как отвечать

Начни с одной строки: «Принять», «Принять после исправлений» или «Не принимать». Потом каждая находка отдельно, важные первыми: строка кода дословно; точный вход; что ждём и что выйдет; дорого или дёшево; уверенность 1 (проследил по коду до конца или запустил) или 0 (подозреваю). Запускал - вставь вывод как есть, не запускал - так и напиши. Не нашёл - «не нашёл» и что именно смотрел. Не придумывай находки ради числа, о стиле не пиши.

---

## Правки: было и стало

~~~~diff
diff --git a/kolybel/baza.py b/kolybel/baza.py
index 0bdb8f0..da8abd9 100644
--- a/kolybel/baza.py
+++ b/kolybel/baza.py
@@ -43,14 +43,15 @@ def zakrytye_repo():
     return tuple(r.lower() for polka, r, _, _ in fakty(KUDA.read_text('utf-8'), 'где', 4) if polka in ('личное', 'закрыто'))
 
 def chuzhaya(put, zakrytye):
-    """Чужая папка: свой .git, имя личного или закрытого репозитория (скачан архивом, без .git), ссылка.
-    пример: memory_maryam_ai-main; контрпример: komanda."""
-    return put.is_symlink() or (put / '.git').exists() or put.name.lower().startswith(zakrytye)
+    """Чужая папка: ссылка, свой .git или имя личного или закрытого репозитория (скачан архивом, без .git) в любом месте имени.
+    os.path, а не Path: на папке без права чтения Path падает. пример: memory_maryam_ai-main, .max-class-bot; контрпример: komanda."""
+    return os.path.islink(put) or os.path.exists(put / '.git') or any(x in put.name.lower() for x in zakrytye)
 
 def obhod(koren):
-    """(свои файлы, чужие папки и ссылки) - пути от корня. Скрытое в корне (.git) пропускаем молча."""
+    """(свои файлы, чужие папки, ссылки и папки, которые не открылись) - пути от корня. Скрытое в корне (.git) пропускаем молча."""
     zakrytye, svoi, chuzhie = zakrytye_repo(), [], []
-    for gde, papki, fajly in os.walk(koren):
+    ne_otkrylas = lambda e: chuzhie.append(f'{Path(e.filename).relative_to(koren).as_posix()}/ (не открылась: {e.strerror})')
+    for gde, papki, fajly in os.walk(koren, onerror=ne_otkrylas):
         gde = Path(gde)
         if gde == Path(koren): papki[:] = [x for x in papki if not x.startswith('.')]
         ne_nashi = [x for x in papki if chuzhaya(gde / x, zakrytye)]
@@ -62,7 +63,7 @@ def obhod(koren):
 def v_chuzhoj(put):
     """Лежит ли файл внутри чужой папки. пример: memory_maryam_ai/a.md; контрпример: komanda/README.md."""
     zakrytye = zakrytye_repo()
-    return Path(put).is_symlink() or any(chuzhaya(p, zakrytye) for p in Path(put).parents if p != Path('.'))
+    return os.path.islink(put) or any(chuzhaya(p, zakrytye) for p in Path(put).parents if p != Path('.'))
 
 # ---------- замок: слова стоят на названной строке ----------
 def zamok(uslovie, beda):
@@ -75,7 +76,7 @@ def bez_pometok(tekst):
 
 def zapis_na_stroke(razrezat, put, stroka):
     """Запись файла, внутри которой лежит эта строка, и какая она в записи по счёту (с нуля)."""
-    p = Path(put); zamok(p.is_file(), f'нет файла {put}')
+    p = Path(put); zamok(os.path.isfile(p), f'нет файла {put} или нет права его читать')
     for _, n, _, t in razrezat(put, bez_pometok(p.read_text('utf-8'))):
         if n <= stroka <= n + t.count('\n'): return t, stroka - n
     zamok(False, f'{put}:{stroka} - здесь нет записи')
diff --git a/kolybel/iskat.py b/kolybel/iskat.py
index 26e61f0..41a9b26 100644
--- a/kolybel/iskat.py
+++ b/kolybel/iskat.py
@@ -192,8 +192,9 @@ def glavnoe(a):
         b = B.prochitat(B.BAZA.read_text('utf-8'))
         K.zapisat_slovo(K.prochitat(K.KUDA.read_text('utf-8'), K.DEREVO.read_text('utf-8'), b), a[1], a[2], osnovy); print('Записано в kuda.pl'); return
     if a[0] == '--proverit': sys.exit(0 if len(a) > 1 and B.proverit(a[1]) & K.proverit(a[1], B.prochitat(B.BAZA.read_text('utf-8'))) else 1)
+    if len(a) > 1 and not (len(a) == 2 and a[1].isdecimal()): sys.exit(f'Вопрос - одной строкой в кавычках: python3 -I kolybel/iskat.py "{" ".join(a)}"')
     teksty, chuzhie = s_diska(); u = ukazatel(teksty)
-    if chuzhie: print('НЕ ЧИТАЛА чужое внутри ii-komanda: ' + ', '.join(chuzhie) + ' - клоны держать рядом, а не внутри')
+    if chuzhie: print('НЕ ЧИТАЛА внутри ii-komanda: ' + ', '.join(chuzhie) + ' - чужие клоны держать рядом, а не внутри')
     if a[0] == '--polki':
         for n, z in u.items(): print(f'{n}: записей {len(z)}, файлов {len({x[0] for x in z})}')
         return
diff --git a/kolybel/kuda.py b/kolybel/kuda.py
index f923933..18e24ab 100644
--- a/kolybel/kuda.py
+++ b/kolybel/kuda.py
@@ -116,7 +116,7 @@ def fajly(repo, vetka):
     if not p: return {}, f'нет клона {repo}: git clone --depth 1 https://github.com/Scatik146/{repo} рядом с ii-komanda'
     if otkryta(p, repo, vetka):
         svoi, chuzhie = B.obhod(p)
-        return {f: (p / f).read_text('utf-8', 'replace') for f in svoi if f.endswith('.md')}, f'в {repo} чужие папки или ссылки: {", ".join(chuzhie)}' if chuzhie else ''
+        return {f: (p / f).read_text('utf-8', 'replace') for f in svoi if f.endswith('.md')}, f'в {repo} чужое, ссылки или не открылось: {", ".join(chuzhie)}' if chuzhie else ''
     r = git(p, 'archive', '--format=tar', f'origin/{vetka}')
     if r.returncode: return {}, f'в клоне {repo} нет ветки {vetka}: git -C {p} fetch --depth 1 origin +refs/heads/{vetka}:refs/remotes/origin/{vetka}'
     with tarfile.open(fileobj=io.BytesIO(r.stdout)) as t:
diff --git a/kolybel/kuda_proverka.py b/kolybel/kuda_proverka.py
index e8aca7d..c60f157 100644
--- a/kolybel/kuda_proverka.py
+++ b/kolybel/kuda_proverka.py
@@ -62,6 +62,7 @@ def na_diske(repo, delo):
         try:
             with redirect_stdout(vyvod): delo()
         except SystemExit as e: vyvod.write(str(e))
+        except Exception as e: vyvod.write(f'УПАЛА: {e!r}')   # проба ответит «НЕТ», а не оборвёт стенд
         finally: os.chdir(doma)
     return vyvod.getvalue()
 
@@ -75,6 +76,12 @@ for chto, papka in (('клон', 'ii-komanda/memory_maryam_ai'), ('клон по
     proba(f'{chto} внутри ii-komanda: поиск не печатает и говорит', TAJNA not in t and 'НЕ ЧИТАЛА' in t and mesto.split('/pamyat/a.md')[0] in t)
     t = na_diske(vlozhen, lambda: I.glavnoe(['--zapisat', 'проба', '2026-12-27', 'суть', 'таких слов нет', mesto + ':3', 'статус']))
     proba(f'{chto} внутри ii-komanda: --zapisat отказывает без текста', 'НЕ ЗАПИСАНО' in t and 'чужая папка' in t and TAJNA not in t)
+for imya in ('.max-class-bot', '_info10-class', 'staryj-max-class-bot', 'kopiya-memory_maryam_ai', 'Staryj-MAX-Class-Bot', 'MEMORY_Maryam_AI'):   # задание 072, находка 4
+    vlozhen, mesto = {f'ii-komanda/komanda/{imya}-bez-git': {'a.md': RESH}}, f'komanda/{imya}-bez-git/'
+    t = sprosit('бульдозер', vlozhen)
+    proba(f'закрытое по имени папки, {imya}: поиск не печатает и говорит', TAJNA not in t and 'НЕ ЧИТАЛА' in t and mesto in t)
+    t = na_diske(vlozhen, lambda: I.glavnoe(['--zapisat', 'проба', '2026-12-27', 'суть', 'таких слов нет', mesto + 'a.md:3', 'статус']))
+    proba(f'закрытое по имени папки, {imya}: --zapisat отказывает без текста', 'чужая папка' in t and TAJNA not in t)
 t = sprosit('бульдозер', {'teacher-workpad': {'u.md': 'бульдозер'}, 'teacher-workpad/memory_maryam_ai': {'a.md': RESH}})
 proba('клон внутри соседнего клона не читается', TAJNA not in t and 'u.md' in t and 'НЕ ИСКАЛА: в teacher-workpad' in t)
 
@@ -86,13 +93,41 @@ t = so_ssylkami(lambda: I.glavnoe(['бульдозер']))
 proba('ссылки на личное не читает и называет обе', TAJNA not in t and 'komanda/s.md' in t.split('===')[0] and 'komanda/papka/' in t.split('===')[0])
 proba('чужое по ссылке: файл и файл в папке', so_ssylkami(lambda: print([B.v_chuzhoj(x) for x in ('komanda/s.md', 'komanda/papka/a.md', 'komanda/README.md')])).strip() == '[True, True, False]')
 
+def bez_prava(delo):
+    """Папка komanda/zapert не открывается. Отказ изображён: у root и на Windows chmod не запрещает."""
+    nastoyashchie = {n: getattr(os, n) for n in ('scandir', 'stat', 'lstat')}
+    def zaperto(n):
+        def f(put='.', *a, **k):
+            chasti = Path(put).parts if isinstance(put, (str, Path)) else ()
+            if 'zapert' in (chasti if n == 'scandir' else chasti[:-1]): raise PermissionError(13, 'нет права', str(put))
+            return nastoyashchie[n](put, *a, **k)
+        return f
+    def vse():
+        for n in nastoyashchie: setattr(os, n, zaperto(n))
+        try: delo()
+        finally:
+            for n, f in nastoyashchie.items(): setattr(os, n, f)
+    return na_diske({'ii-komanda': {'komanda/README.md': 'пусто', 'komanda/a.md': 'сервер', 'komanda/zapert/b.md': 'сервер'}}, vse)
+t = bez_prava(lambda: I.glavnoe(['сервер']))
+proba('папка без права чтения: говорит, а не падает и не молчит', 'УПАЛА' not in t and 'komanda/a.md:1' in t and 'komanda/zapert/ (не открылась' in t)
+t = bez_prava(lambda: I.glavnoe(['--zapisat', 'проба', '2026-12-27', 'суть', 'сервер', 'komanda/zapert/b.md:1', 'статус']))
+proba('папка без права чтения: --zapisat отказывает, а не падает', 'УПАЛА' not in t and 'НЕ ЗАПИСАНО' in t)
+t = na_diske({}, lambda: I.glavnoe(['где', 'лежит', 'сервер']))
+proba('вопрос без кавычек - подсказка, а не падение', 'УПАЛА' not in t and 'в кавычках' in t)
+proba('вопрос и число - ищет', 'в кавычках' not in (t := na_diske({}, lambda: I.glavnoe(['сервер', '20']))) and '=== Решения' in t)
+
 t = sprosit('джинн', {})
 proba('настоящий читатель без клона говорит', 'НЕ ИСКАЛА: нет клона komi-perm-game-calendar' in t)
 t = sprosit('сервер', {'ii-komanda': {'komanda/README.md': 'пусто', 'komanda/a.md': 'сервер', 'komanda/zadaniya/proverki/k.md': 'сервер', 'komnata/b.md': 'сервер'}})
 proba('копии и черновики не показывает', 'komanda/a.md:' in t and 'proverki/k.md' not in t)
+proba('папку-копию под полкой называет пропущенной', any(s.startswith('НЕ СМОТРЕЛА: ii-komanda') and 'komanda/zadaniya/proverki/ (1)' in s for s in t.split('\n')))
 proba('полка берёт только свои папки, место - один раз', mesta(t) == ['[команда] ii-komanda (main) komanda/a.md:1'])
 t = sprosit('урок октава', {'teacher-workpad': {f'u{i}.md': 'урок' for i in range(9)}, 'komi-perm-game-calendar': {f'docs/k{i}.md': 'октава' for i in range(9)}})
 proba('полки по кругу: первые два места - с разных', len({m.split(']')[0] for m in mesta(t)[:2]}) == 2)
+mnogo = '\n\n'.join(['урок'] * 12)
+t = sprosit('урок', {'teacher-workpad': {'a.md': mnogo, **{f'u{i}.md': 'урок и ещё несколько других слов' for i in range(9)}}})
+proba('восемь мест, из одного файла в начале не больше двух', len(mesta(t)) == 8 and sum(' a.md:' in m for m in mesta(t)) == 2)
+proba('файл один - все восемь мест из него', len(mesta(sprosit('урок', {'teacher-workpad': {'a.md': mnogo}}))) == 8)
 proba('названы обе полки, а не одна', {'уроки', 'календарь'} <= set(polki('урок и октава')))
 nichej = dict(k, slova=[('бульдозер', 'уроки'), ('бульдозер', 'календарь')])
 proba('слово двух полок поровну - тема не узнана', not K.uznala(nichej, K.polki_voprosa(nichej, 'бульдозер', I.osnovy, I.pohozhi)) if hasattr(K, 'uznala') else False)
@@ -126,11 +161,15 @@ proba('папку, которую смотрела, пропущенной не
 t = sprosit('джинн', {'teacher-workpad': {'u.md': 'джинн', 'u.js': 'джинн'}})
 proba('пошла на остальные полки - говорит и о них', 'ищу на всех остальных' in t and any(s.startswith('НЕ СМОТРЕЛА: teacher-workpad') for s in t.split('\n')))
 def vetka_knigi():
-    """Клон календаря открыт на main, мир книги - только в origin/mir-knigi."""
+    """Клон календаря открыт на main; в origin/mir-knigi у того же файла другой текст и есть k.json, которого на main нет."""
     g = ['git', '-C', '../komi-perm-game-calendar', '-c', 'user.name=p', '-c', 'user.email=p@p']
-    for a in (['add', '-A'], ['commit', '-q', '-m', 'проба'], ['update-ref', 'refs/remotes/origin/mir-knigi', 'HEAD']): subprocess.run(g + a, check=True, capture_output=True)
+    def v_git(*komandy):
+        for a in komandy: subprocess.run(g + a, check=True, capture_output=True)
+    v_git(['add', '-A'], ['commit', '-q', '-m', 'ветка'], ['update-ref', 'refs/remotes/origin/mir-knigi', 'HEAD'], ['rm', '-q', 'data/k.json'])
+    Path('../komi-perm-game-calendar/docs/mir/a.md').write_text('джинн с главной', 'utf-8'); v_git(['add', '-A'], ['commit', '-q', '-m', 'главная'])
     I.glavnoe(['джинн'])
-t = na_diske({'komi-perm-game-calendar': {'docs/mir/a.md': 'джинн', 'data/k.json': 'джинн'}}, vetka_knigi)
+t = na_diske({'komi-perm-game-calendar': {'docs/mir/a.md': 'джинн из ветки', 'data/k.json': 'джинн'}}, vetka_knigi)
+proba('место - из нужной ветки, а не из открытой', 'джинн из ветки' in t and 'джинн с главной' not in t)
 proba('ветку без переключения читает и о её файлах говорит', 'docs/mir/a.md:1' in t and 'НЕ СМОТРЕЛА: komi-perm-game-calendar (mir-knigi)' in t and '.json (1)' in t)
 t = sprosit('бульдозер', {'ii-komanda': {'komanda/README.md': 'пусто', 'x.json': 'бульдозер'}})
 proba('не пишет «ни в одной записи»', 'ни в одной записи' not in t and 'НЕ СМОТРЕЛА' in t.split('=== Решения')[1])
~~~~

## Файл `kolybel/baza.py`

~~~~python
"""Связка: Пролог - основная база (resheniya.pl), Питон читает её факты, ходит по файлам и пополняет. Учитель 26.12.2026 12:47.
Команды - в iskat.py. Правила вывода живут только в Прологе; что Питон читает связи так же, проверяет iskat.py --proverit."""
import json, os, re, subprocess
from pathlib import Path

BAZA, KUDA = Path('kolybel/resheniya.pl'), Path('kolybel/kuda.pl')
ATOM = r"'(?:[^'\\]|\\.|'')*'|[а-яёa-z][а-яёА-ЯЁa-zA-Z0-9_]*"
# перед какой строкой базы вставлять новый факт: факты одного вида лежат вместе
MESTO_FAKTA = {'решили': '% про: ', 'про': '% зовут: ', 'зовут': '% уточняет: ', 'уточняет': '% не_решение: '}

# ---------- чтение фактов ----------
ZNAKI = {'n': '\n', 't': '\t'}

def golyj(a):
    """Атом без кавычек, как его понимает Пролог: \' и '' - кавычка, \\ - черта, \n - перенос."""
    if a[0] != "'": return a
    return re.sub(r"\\(.)|''", lambda m: ZNAKI.get(m[1], m[1]) if m[1] else "'", a[1:-1], flags=re.S)

def bez_primechanij(tekst):
    """Примечания Пролога: от % до конца строки и /* ... */ (незакрытое - до конца файла). Внутри кавычек, '...' и "...", это просто знаки."""
    return re.sub(r"""'(?:[^'\\]|\\.|'')*'|"(?:[^"\\]|\\.|"")*"|/\*(?s:.*?)(?:\*/|\Z)|%.*""", lambda m: m[0] if m[0][0] in "'\"" else ' ', tekst)

def fakty(tekst, imya, n):
    """fakty(текст, 'про', 2) -> [(решение, тема)]. Берёт только факты: у правил аргументы с большой буквы."""
    tekst = bez_primechanij(tekst)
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

# ---------- свои файлы: чужой клон внутри репозитория не читаем (задание 070, находка 1) ----------
def zakrytye_repo():
    """Личные и закрытые репозитории - по фактам kuda.pl, второго списка нет."""
    return tuple(r.lower() for polka, r, _, _ in fakty(KUDA.read_text('utf-8'), 'где', 4) if polka in ('личное', 'закрыто'))

def chuzhaya(put, zakrytye):
    """Чужая папка: ссылка, свой .git или имя личного или закрытого репозитория (скачан архивом, без .git) в любом месте имени.
    os.path, а не Path: на папке без права чтения Path падает. пример: memory_maryam_ai-main, .max-class-bot; контрпример: komanda."""
    return os.path.islink(put) or os.path.exists(put / '.git') or any(x in put.name.lower() for x in zakrytye)

def obhod(koren):
    """(свои файлы, чужие папки, ссылки и папки, которые не открылись) - пути от корня. Скрытое в корне (.git) пропускаем молча."""
    zakrytye, svoi, chuzhie = zakrytye_repo(), [], []
    ne_otkrylas = lambda e: chuzhie.append(f'{Path(e.filename).relative_to(koren).as_posix()}/ (не открылась: {e.strerror})')
    for gde, papki, fajly in os.walk(koren, onerror=ne_otkrylas):
        gde = Path(gde)
        if gde == Path(koren): papki[:] = [x for x in papki if not x.startswith('.')]
        ne_nashi = [x for x in papki if chuzhaya(gde / x, zakrytye)]
        papki[:] = [x for x in papki if x not in ne_nashi]
        for x in fajly: (chuzhie if (gde / x).is_symlink() else svoi).append((gde / x).relative_to(koren).as_posix())
        chuzhie += [(gde / x).relative_to(koren).as_posix() + '/' for x in ne_nashi]
    return sorted(x for x in svoi if not x.startswith('.')), sorted(chuzhie)

def v_chuzhoj(put):
    """Лежит ли файл внутри чужой папки. пример: memory_maryam_ai/a.md; контрпример: komanda/README.md."""
    zakrytye = zakrytye_repo()
    return os.path.islink(put) or any(chuzhaya(p, zakrytye) for p in Path(put).parents if p != Path('.'))

# ---------- замок: слова стоят на названной строке ----------
def zamok(uslovie, beda):
    if not uslovie: raise SystemExit('НЕ ЗАПИСАНО: ' + beda)

def bez_pometok(tekst):
    """Пометка <!-- --> - не слова учителя: вместо неё пробелы, номера строк те же. Чистить весь файл, до разрезания:
    пометка бывает длиннее записи. Незакрытая - до конца файла."""
    return re.sub(r'<!--.*?(?:-->|\Z)', lambda m: re.sub(r'[^\n]', ' ', m[0]), tekst, flags=re.S)

def zapis_na_stroke(razrezat, put, stroka):
    """Запись файла, внутри которой лежит эта строка, и какая она в записи по счёту (с нуля)."""
    p = Path(put); zamok(os.path.isfile(p), f'нет файла {put} или нет права его читать')
    for _, n, _, t in razrezat(put, bez_pometok(p.read_text('utf-8'))):
        if n <= stroka <= n + t.count('\n'): return t, stroka - n
    zamok(False, f'{put}:{stroka} - здесь нет записи')

KOROTKIE = 12   # короче - «да», «а», «Да, пиши»: такие буквы есть почти везде

def slova_na_stroke(slova, zapis, nomer):
    """Слова начинаются на названной строке, кончиться могут на следующей: один перенос вместо пробела. Короткие - только целой цитатой в кавычках.
    пример: «Да» при строке с «Да.»; контрпример: «а» - буква в любом слове."""
    ot_stroki = '\n'.join(zapis.split('\n')[nomer:]); pervaya = len(ot_stroki.split('\n')[0])
    obr = r'(?: | *\n *)'.join(map(re.escape, slova.split(' ')))
    if len(slova) < KOROTKIE: obr = r'(?<=«)' + obr + r'(?=[.,;!?…]*»)'
    return any(m.start() < pervaya and m[0].count('\n') < 2 for m in re.finditer(obr, ot_stroki))

# ---------- пополнение ----------
def svoj_fajl(put):
    """Место решения - только .md внутри репозитория и записан так же, как в указателе (автор 26.12 22:25): иначе поиск его не найдёт.
    пример: komanda/README.md; контрпример: ../a.md, /home/a.md, ./a.md, kod.py, ссылка наружу."""
    p = Path(put)
    return put.endswith('.md') and p.as_posix() == put and not p.is_absolute() and '..' not in p.parts and p.resolve().is_relative_to(Path.cwd().resolve())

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
    zamok(not re.search(rf'(?<!\w)решили\(\s*{imya}\s*,', bez_primechanij(tekst)), f'{imya} уже есть: старое не правим, новое - новым именем и «уточняет»')
    zamok(re.fullmatch(r'20\d\d-\d\d-\d\d', data), 'дата - ГГГГ-ММ-ДД')
    zamok(sut.strip() and slova.strip(), 'пустая суть или слова')
    zamok(all(x.isprintable() for x in (sut, slova, gde, spisok_tem, *eshche)), 'перенос строки или невидимый знак')
    m = re.fullmatch(r'(.+):(\d+)', gde); zamok(m, 'место - файл:строка')
    zamok(svoj_fajl(m.group(1)), f'место {m.group(1)} - не .md внутри репозитория (путь от корня, без ./ и ..)')
    zamok(not v_chuzhoj(m.group(1)), f'место {m.group(1)} - чужая папка внутри ii-komanda: клон держать рядом')
    zapis, nomer = zapis_na_stroke(razrezat, m.group(1), int(m.group(2)))
    zamok(slova_na_stroke(slova, zapis, nomer), f'слов «{slova}» нет на {gde} (короткие нужны целой цитатой в «»). Там: {zapis[:300]}')
    if re.fullmatch(r'р\d+', imya): zamok(zapis.startswith(f'| Р{imya[1:]} |'), f'на {gde} не строка Р{imya[1:]}')
    t = [x.strip() for x in spisok_tem.split(',')]
    novye = {x[1:] for x in t if x.startswith('+')}; t = [x.lstrip('+') for x in t]
    zamok(all(re.fullmatch(r'[а-яё][а-яё_]*', x) for x in t), 'тема - одно слово строчными')
    chuzhie = [x for x in t if x not in temy(b) | novye]
    zamok(not chuzhie, f'темы {chuzhie} нет. Есть: {", ".join(sorted(temy(b)))}. Новая - с плюсом')
    zamok(all('=' in x for x in eshche), 'лишнее поле: нужно зовут=... или уточняет=...')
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

## Файл `kolybel/kuda.py`

~~~~python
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

def s_diska():
    """(путь -> текст своих .md, чужие папки). Клон внутри ii-komanda не читаем: в нём может быть личное."""
    svoi, chuzhie = B.obhod('.')
    return {p: Path(p).read_text('utf-8', 'replace') for p in svoi if p.endswith('.md')}, chuzhie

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
    nashla = K.polki_voprosa(k, vopros, osnovy, pohozhi); uvereno = K.uznala(k, nashla)
    print('\n=== Куда: указатель тем ===')
    for p, ball, slova in nashla:
        mesta = '; '.join(dict.fromkeys(f'{r}, ветка {v}' + (f', {d}' if d else '') for q, r, v, d in k['gde'] if q == p))
        print(f'{p} [{", ".join(slova)}] -> {mesta}')
    if any(p == 'закрыто' for p, _, _ in nashla): print('закрыто: ' + k['polki']['закрыто'])
    polki = [p for p, _, _ in nashla if p not in K.SLUZHEBNYE]
    vezde = [p for p in k['polki'] if p not in K.SLUZHEBNYE]
    if not uvereno: print('Тему не узнала - ищу на всех полках. Нашла место - записать слово: --tema "слово" полка'); polki = polki + [p for p in vezde if p not in polki]
    mesta, bedy = K.iskat_na_polkah(k, polki, vopros, vystroit, razrezat, MIMO)
    if not mesta and uvereno:
        print('На этих полках слов вопроса нет - ищу на всех остальных.')
        mesta, eshche = K.iskat_na_polkah(k, [p for p in vezde if p not in polki], vopros, vystroit, razrezat, MIMO); bedy += eshche; polki = vezde
    slabye = [f'{p} [{", ".join(s)}]' for p, s in K.slabee(k, vopros, osnovy, pohozhi) if p not in polki]
    if slabye: bedy.append('слабее похожи ' + '; '.join(slabye) + ' - если вопрос о них, спросить их словами')
    for x in bedy: print('НЕ ИСКАЛА: ' + x)
    for x in K.ne_smotrela(k, polki, MIMO): print('НЕ СМОТРЕЛА: ' + x)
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
    if len(a) > 1 and not (len(a) == 2 and a[1].isdecimal()): sys.exit(f'Вопрос - одной строкой в кавычках: python3 -I kolybel/iskat.py "{" ".join(a)}"')
    teksty, chuzhie = s_diska(); u = ukazatel(teksty)
    if chuzhie: print('НЕ ЧИТАЛА внутри ii-komanda: ' + ', '.join(chuzhie) + ' - чужие клоны держать рядом, а не внутри')
    if a[0] == '--polki':
        for n, z in u.items(): print(f'{n}: записей {len(z)}, файлов {len({x[0] for x in z})}')
        return
    b = B.prochitat(B.BAZA.read_text('utf-8')); eshche = podskazat(b, a[0])
    pokazat_prolog(b, a[0])
    ostalos, bylo = pokazat_kuda(b, a[0])
    nashla = [z for z in iskat(u, a[0], eshche) if z[:2] not in bylo]
    print('\n=== Решения в ii-komanda' + (f' (ищу и по подсказке: {", ".join(sorted(eshche))})' if eshche else '') + ' ===')
    if not nashla: print('0 - среди записей с решениями, которые читала, этих слов нет. Это не «нигде нет»: чего не читала - строки «НЕ СМОТРЕЛА» выше, чаты - отдельно.'); return
    vivesti([(f'{i}. [{polka(p)}] {p}:{n}  § {zag}', t) for i, (p, n, zag, t) in enumerate(nashla[:int(a[1]) if len(a) > 1 else 10], 1)], ostalos)
    print(f'\nПохожих решений {len(nashla)}. Это не ответ: открыть место и прочесть раздел целиком. Чатов здесь нет, и того, что выше названо «НЕ СМОТРЕЛА», тоже.')
    print('Перед вопросом автору - строка «Прочла: файл, раздел». Нашла и не прочла - это 0.')

if __name__ == '__main__': glavnoe(sys.argv[1:])
~~~~

## Файл `kolybel/kuda_proverka.py`

~~~~python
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
        except Exception as e: vyvod.write(f'УПАЛА: {e!r}')   # проба ответит «НЕТ», а не оборвёт стенд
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
for imya in ('.max-class-bot', '_info10-class', 'staryj-max-class-bot', 'kopiya-memory_maryam_ai', 'Staryj-MAX-Class-Bot', 'MEMORY_Maryam_AI'):   # задание 072, находка 4
    vlozhen, mesto = {f'ii-komanda/komanda/{imya}-bez-git': {'a.md': RESH}}, f'komanda/{imya}-bez-git/'
    t = sprosit('бульдозер', vlozhen)
    proba(f'закрытое по имени папки, {imya}: поиск не печатает и говорит', TAJNA not in t and 'НЕ ЧИТАЛА' in t and mesto in t)
    t = na_diske(vlozhen, lambda: I.glavnoe(['--zapisat', 'проба', '2026-12-27', 'суть', 'таких слов нет', mesto + 'a.md:3', 'статус']))
    proba(f'закрытое по имени папки, {imya}: --zapisat отказывает без текста', 'чужая папка' in t and TAJNA not in t)
t = sprosit('бульдозер', {'teacher-workpad': {'u.md': 'бульдозер'}, 'teacher-workpad/memory_maryam_ai': {'a.md': RESH}})
proba('клон внутри соседнего клона не читается', TAJNA not in t and 'u.md' in t and 'НЕ ИСКАЛА: в teacher-workpad' in t)

def so_ssylkami(delo):
    """В ii-komanda две ссылки наружу: на файл и на папку личного."""
    def vse(): Path('komanda/s.md').symlink_to(Path('../memory_maryam_ai/a.md').resolve()); Path('komanda/papka').symlink_to(Path('../memory_maryam_ai/pamyat').resolve()); delo()
    return na_diske({'memory_maryam_ai': {'a.md': RESH, 'pamyat/a.md': RESH}}, vse)
t = so_ssylkami(lambda: I.glavnoe(['бульдозер']))
proba('ссылки на личное не читает и называет обе', TAJNA not in t and 'komanda/s.md' in t.split('===')[0] and 'komanda/papka/' in t.split('===')[0])
proba('чужое по ссылке: файл и файл в папке', so_ssylkami(lambda: print([B.v_chuzhoj(x) for x in ('komanda/s.md', 'komanda/papka/a.md', 'komanda/README.md')])).strip() == '[True, True, False]')

def bez_prava(delo):
    """Папка komanda/zapert не открывается. Отказ изображён: у root и на Windows chmod не запрещает."""
    nastoyashchie = {n: getattr(os, n) for n in ('scandir', 'stat', 'lstat')}
    def zaperto(n):
        def f(put='.', *a, **k):
            chasti = Path(put).parts if isinstance(put, (str, Path)) else ()
            if 'zapert' in (chasti if n == 'scandir' else chasti[:-1]): raise PermissionError(13, 'нет права', str(put))
            return nastoyashchie[n](put, *a, **k)
        return f
    def vse():
        for n in nastoyashchie: setattr(os, n, zaperto(n))
        try: delo()
        finally:
            for n, f in nastoyashchie.items(): setattr(os, n, f)
    return na_diske({'ii-komanda': {'komanda/README.md': 'пусто', 'komanda/a.md': 'сервер', 'komanda/zapert/b.md': 'сервер'}}, vse)
t = bez_prava(lambda: I.glavnoe(['сервер']))
proba('папка без права чтения: говорит, а не падает и не молчит', 'УПАЛА' not in t and 'komanda/a.md:1' in t and 'komanda/zapert/ (не открылась' in t)
t = bez_prava(lambda: I.glavnoe(['--zapisat', 'проба', '2026-12-27', 'суть', 'сервер', 'komanda/zapert/b.md:1', 'статус']))
proba('папка без права чтения: --zapisat отказывает, а не падает', 'УПАЛА' not in t and 'НЕ ЗАПИСАНО' in t)
t = na_diske({}, lambda: I.glavnoe(['где', 'лежит', 'сервер']))
proba('вопрос без кавычек - подсказка, а не падение', 'УПАЛА' not in t and 'в кавычках' in t)
proba('вопрос и число - ищет', 'в кавычках' not in (t := na_diske({}, lambda: I.glavnoe(['сервер', '20']))) and '=== Решения' in t)

t = sprosit('джинн', {})
proba('настоящий читатель без клона говорит', 'НЕ ИСКАЛА: нет клона komi-perm-game-calendar' in t)
t = sprosit('сервер', {'ii-komanda': {'komanda/README.md': 'пусто', 'komanda/a.md': 'сервер', 'komanda/zadaniya/proverki/k.md': 'сервер', 'komnata/b.md': 'сервер'}})
proba('копии и черновики не показывает', 'komanda/a.md:' in t and 'proverki/k.md' not in t)
proba('папку-копию под полкой называет пропущенной', any(s.startswith('НЕ СМОТРЕЛА: ii-komanda') and 'komanda/zadaniya/proverki/ (1)' in s for s in t.split('\n')))
proba('полка берёт только свои папки, место - один раз', mesta(t) == ['[команда] ii-komanda (main) komanda/a.md:1'])
t = sprosit('урок октава', {'teacher-workpad': {f'u{i}.md': 'урок' for i in range(9)}, 'komi-perm-game-calendar': {f'docs/k{i}.md': 'октава' for i in range(9)}})
proba('полки по кругу: первые два места - с разных', len({m.split(']')[0] for m in mesta(t)[:2]}) == 2)
mnogo = '\n\n'.join(['урок'] * 12)
t = sprosit('урок', {'teacher-workpad': {'a.md': mnogo, **{f'u{i}.md': 'урок и ещё несколько других слов' for i in range(9)}}})
proba('восемь мест, из одного файла в начале не больше двух', len(mesta(t)) == 8 and sum(' a.md:' in m for m in mesta(t)) == 2)
proba('файл один - все восемь мест из него', len(mesta(sprosit('урок', {'teacher-workpad': {'a.md': mnogo}}))) == 8)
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
    """Клон календаря открыт на main; в origin/mir-knigi у того же файла другой текст и есть k.json, которого на main нет."""
    g = ['git', '-C', '../komi-perm-game-calendar', '-c', 'user.name=p', '-c', 'user.email=p@p']
    def v_git(*komandy):
        for a in komandy: subprocess.run(g + a, check=True, capture_output=True)
    v_git(['add', '-A'], ['commit', '-q', '-m', 'ветка'], ['update-ref', 'refs/remotes/origin/mir-knigi', 'HEAD'], ['rm', '-q', 'data/k.json'])
    Path('../komi-perm-game-calendar/docs/mir/a.md').write_text('джинн с главной', 'utf-8'); v_git(['add', '-A'], ['commit', '-q', '-m', 'главная'])
    I.glavnoe(['джинн'])
t = na_diske({'komi-perm-game-calendar': {'docs/mir/a.md': 'джинн из ветки', 'data/k.json': 'джинн'}}, vetka_knigi)
proba('место - из нужной ветки, а не из открытой', 'джинн из ветки' in t and 'джинн с главной' not in t)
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
