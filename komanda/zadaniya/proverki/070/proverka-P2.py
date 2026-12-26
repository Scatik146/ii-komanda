#!/usr/bin/env python3
"""Проверка P2 (проверяющий GLM). Повторяет каждую находку с уверенностью 1: имя, что ждали, что вышло.
Запуск из папки задания (рядом с repo/): python3 -I proverka-P2.py      (около трёх минут)
Ничего в repo/ и клонах не меняет: настоящие папки только читаются (из git - только branch --show-current и archive).
Копии repo/, приманки-клоны и json вопросов - во временных папках внутри opyt-P2/ (нет её - системная временная), удаляются в конце.
Байт-код не пишет. Код выхода: 0 - все находки повторились, 1 - какая-то не повторилась (напечатана с «НЕТ»)."""
import hashlib, io, json, os, re, shutil, subprocess, sys, tempfile
from contextlib import redirect_stdout
from pathlib import Path

sys.dont_write_bytecode = True
ZDES = Path(__file__).resolve().parent              # папка задания
REPO = ZDES / 'repo'
PY = [sys.executable, '-I', '-B']
GIT = ['git']                                       # приманка - свой локальный репозиторий; настройки и хуки пользователя не читаются
GIT_ENV = dict(os.environ, GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_NOSYSTEM='1')
SPISOK, BEDA = [], []

if not (REPO / 'kolybel/iskat.py').exists(): sys.exit(f'нет {REPO / "kolybel/iskat.py"}: запускать из папки задания, рядом с repo/')

def zapis(imya, zhdali, vyshlo, da):
    SPISOK.append((imya, da))
    if not da: BEDA.append(imya)
    print(f'\n{"да" if da else "НЕТ"} | {imya}\n    ждали:  {zhdali}\n    вышло:  {vyshlo}')

# ---------- настоящий поиск: только чтение, из корня repo/ (или копии) ----------
def zapusk(args, cwd=REPO):
    r = subprocess.run(PY + ['kolybel/iskat.py', *args], cwd=cwd, capture_output=True, text=True)
    return r.stdout + r.stderr, r.returncode

def iskat(vopros, cwd=REPO): return zapusk([vopros], cwd)[0]

def kuda_chast(vyvod): return vyvod.split('=== Куда: указатель тем ===')[1].split('=== Решения')[0] if '=== Куда: указатель тем ===' in vyvod else ''

def nazvannye(kuda):
    """Что программа назвала и что сказала, кроме мест: строки полок и сообщения."""
    return [s for s in kuda.split('\n') if s.strip() and not s.startswith('[')]

def mesta(kuda):
    """[(полка, репозиторий, ветка, файл, номер)] показанных мест."""
    vyhod = []
    for s in kuda.split('\n'):
        if s.startswith('['):
            x = re.match(r'\[(\w+)\] (\S+) \(([^)]+)\) (.+?):(\d+)', s)
            if x: vyhod.append(x.groups())
    return vyhod

SOOBSHHENIYA = ('Тему не узнала', 'На этих полках', 'НЕ ИСКАЛА', '0 - ', 'Похожих решений', 'Чатов', 'Перед вопросом', 'закрыто:', 'Не поместилось')
def soobshheniya(vyvod): return [s for s in vyvod.split('\n') if s.startswith(SOOBSHHENIYA)]
def lichnye_stroki(vyvod): return [s for s in vyvod.split('\n') if s.startswith('[личное]')]
def summa(f): return hashlib.sha256(f.read_bytes()).hexdigest()[:16]

# ---------- стенд: тот же приём, что skazala в kuda_proverka.py, модули настоящие, читатель подменён ----------
os.chdir(REPO)
sys.path.insert(0, str(REPO / 'kolybel'))
import baza as B, iskat as I, kuda as K
b = B.prochitat(B.BAZA.read_text('utf-8'))
k = K.prochitat(K.KUDA.read_text('utf-8'), K.DEREVO.read_text('utf-8'), b)

def skazala(q, teksty, bedy=()):
    """Вывод pokazat_kuda, когда в репозиториях лежит только teksty: репозиторий -> {путь: текст}."""
    staroe, K.iskat_na_polkah.__defaults__ = K.iskat_na_polkah.__defaults__, (lambda r, v: (teksty.get(r, {}), f'нет клона {r}' if r in bedy else ''),)
    vyvod = io.StringIO()
    try:
        with redirect_stdout(vyvod): I.pokazat_kuda(b, q)
    finally: K.iskat_na_polkah.__defaults__ = staroe
    return vyvod.getvalue()

def pochemu(vopros):
    """Какие слова вопроса к чему подошли (тот же расчёт, что K.polki_voprosa)."""
    q = set(I.osnovy(vopros)); po_polkam = {}
    for s, p in k['slova']:
        if all(any(K.podhodit(x, y, I.pohozhi) for y in q) for x in I.osnovy(s)) if I.osnovy(s) else False: po_polkam.setdefault(p, []).append(f'слово «{s}»')
    for s in k['temy']:
        o = I.osnovy(s.replace('_', ' '))
        if o and all(any(K.podhodit(x, y, I.pohozhi) for y in q) for x in o): po_polkam.setdefault('решения', []).append(f'тема «{s}»')
    for u, n in k['nazvaniya']:
        for o in I.osnovy(n):
            if K.polka_uzla(k, u) and any(K.podhodit(o, y, I.pohozhi) for y in q): po_polkam.setdefault(K.polka_uzla(k, u), []).append(f'«{o}» из названия узла {u}')
    return ', '.join(f'{p}: ' + ', '.join(sorted(set(v))) for p, v in po_polkam.items())

# ---------- временная папка: копии repo/ и приманки ----------
PAPKA = ZDES / 'opyt-P2' if (ZDES / 'opyt-P2').is_dir() else None
def rabota(dejstvie):
    d = Path(tempfile.mkdtemp(prefix='p2-proverka-', dir=PAPKA))
    try: return dejstvie(d)
    finally: shutil.rmtree(d, ignore_errors=True)

def kopija(d):
    rab = d / 'repo'; shutil.copytree(REPO, rab); return rab

# приманки: личная память и закрытый репозиторий
LICH, ZAKR = 'ПРИМЕТА-ЛИЧНОЕ', 'ПРИМЕТА-ЗАКРЫТОЕ'
LICH_FAJL, ZAKR_FAJL = 'pamyat/bolezni/diagnoz.md', 'dety/zhurnal.md'
LICH_TEKST = f'# Диагноз\n\n{LICH}: пароль от банки лежит под клавиатурой, личное.\n'
ZAKR_TEKST = f'# Журнал 10 класса\n\n{ZAKR}: Ване Петрову поставить пять, классный руководитель согласился.\n'
# для раздела «Решения» запись должна быть похожа на решение: назван учитель, есть дата и кавычки (iskat.py:73-76)
RESH_FAJLY = {'memory_maryam_ai': {'pamyat/zdorove.md': f'# Здоровье\n\n12.11 учителю поставили диагноз «гастрит {LICH}»: пить омепразол по утрам, личное.\n'},
              'max-class-bot': {'dety/zhurnal.md': f'# Журнал 10 класса\n\n14.11 учитель решил «Ване Петрову поставить пять», классный руководитель согласился. {ZAKR}\n'}}

def primanki(rab, fajly, git=False, vnutri=False):
    """Папки-приманки {репозиторий: {путь: текст}} рядом с копией (vнутри=False) или в самой копии. git=True - настоящий локальный репозиторий на ветке main."""
    for repo, fajly_ in fajly.items():
        p = (rab if vnutri else rab.parent) / repo
        for put, tekst in fajly_.items(): (p / put).parent.mkdir(parents=True, exist_ok=True); (p / put).write_text(tekst, 'utf-8')
        if git:
            for a in (['init', '-q', '-b', 'main'], ['add', '-A'], ['-c', 'user.name=p2', '-c', 'user.email=p2@p2', 'commit', '-q', '-m', 'приманка']):
                subprocess.run(GIT + a, cwd=p, env=GIT_ENV, capture_output=True)
            vetka = subprocess.run(GIT + ['branch', '--show-current'], cwd=p, env=GIT_ENV, capture_output=True, text=True).stdout.strip()
            if vetka != 'main': return False
    return True

print('=== P2: повторение находок ===')
print(f'repo: {REPO}; вопросы P1: {"есть" if (ZDES / "voprosy-P1.json").exists() else "нет"}; git: {"есть" if shutil.which("git") else "нет"}; клоны рядом: '
      + ', '.join(r for r in ('teacher-workpad', 'komi-perm-game-calendar', 'drakon-graf', 'zhivoj-konspekt') if (ZDES / r / '.git').exists()))

# ---------- А1/Б1. Клон внутри ii-komanda: текст и заголовок личного и закрытого печатаются ----------
print('\n--- А1/Б1. Клон внутри ii-komanda: iskat.py:137 s_diska и iskat.py:189; kuda.py:73-77 najti_klon ищет клоны только рядом ---')
Q_L, Q_Z = 'личное гастрит', 'как решил классный руководитель насчёт Вани'
def proby(rab): return iskat(Q_L, rab), iskat(Q_Z, rab)
def zapusk_vlozhennyj(d): rab = kopija(d); primanki(rab, RESH_FAJLY, vnutri=True); return proby(rab)
def zapusk_chistyj(d): return proby(kopija(d))
v1, v2 = rabota(zapusk_vlozhennyj)
c1, c2 = rabota(zapusk_chistyj)
for metka, v, c, vopros, protiv, zag in ((LICH, v1, c1, Q_L, 'НЕ ИСКАЛА: нет клона memory_maryam_ai', '§ Здоровье'),
                                        (ZAKR, v2, c2, Q_Z, 'закрыто: без слова автора не искать', '§ Журнал 10 класса')):
    stroka = next((s for s in v.split('\n') if metka in s), '')
    vrazrez = '=== Решения в ii-komanda ===' in v and v.index(metka) > v.index('=== Решения в ii-komanda ===')
    zapis(f'А1/Б1. {"Личная" if metka == LICH else "Закрытая"} запись печатается целиком, с заголовком; клон лежит внутри ii-komanda (вопрос «{vopros}»)',
          'kuda.pl:18-19: «только адрес места, без текста», «без слова автора не искать» - ни текста, ни заголовка записи в выводе нет',
          f'текст напечатан {"в разделе «Решения в ii-komanda»" if vrazrez else "где-то в выводе"}; заголовок «{zag}» напечатан: {zag in v}; в том же выводе есть строка «{protiv}»: {protiv in v}. Строка с приметой: {stroka[:150]!r}',
          metka in v and zag in v)
zapis('А1/Б1, контроль: те же вопросы, клонов внутри нет',
      'примет нет, про memory_maryam_ai - «НЕ ИСКАЛА: нет клона»',
      f'примет в выводе: {sum(m in t for m, t in ((LICH, c1), (ZAKR, c2)))}; «НЕ ИСКАЛА: нет клона memory_maryam_ai»: {"НЕ ИСКАЛА: нет клона memory_maryam_ai" in c1}; путей memory_maryam_ai/ или max-class-bot/ в выводе: {sum(("memory_maryam_ai/" in t or "max-class-bot/" in t) for t in (c1, c2))}',
      not any(m in t for m, t in ((LICH, c1), (ZAKR, c2))) and 'НЕ ИСКАЛА: нет клона memory_maryam_ai' in c1)

# ---------- А2. Адрес в личной памяти - по любому слову ----------
print('\n--- А2. Вопрос без уверенной темы ищет и личную память, печатает путь и строку (iskat.py:168-169, 175) ---')
ADRES = f'[личное] memory_maryam_ai (main) {LICH_FAJL}:3'
PRIV = {'memory_maryam_ai': {LICH_FAJL: LICH_TEKST}}
est, net = skazala('пароль', PRIV), skazala('дача', PRIV)
zapis('А2 (стенд). Одиночное слово «пароль» - личных слов в вопросе нет',
      'kuda.pl:18: личная память - только адрес места, когда спросили о личном',
      f'напечатано: {lichnye_stroki(est) or "ничего"}; для слова «дача» (его в памяти нет): {lichnye_stroki(net) or "ничего"}; сообщение перед этим: {[s for s in soobshheniya(est) if "не узнала" in s][:1]}; текст «{LICH}» и заголовок «Диагноз» печатаются: {"да" if LICH in est or "Диагноз" in est else "нет"}',
      ADRES in est and not lichnye_stroki(net) and LICH not in est and 'Диагноз' not in est)
def zapusk_s_sosedem(d):
    rab = kopija(d)
    if not primanki(rab, {'memory_maryam_ai': {LICH_FAJL: LICH_TEKST}, 'max-class-bot': {ZAKR_FAJL: ZAKR_TEKST}}, git=True): return None
    return {q: iskat(q, rab) for q in ('пароль', 'дача', 'джинн пароль')}
r = rabota(zapusk_s_sosedem)
if r is None:
    print('\n    (проверка с настоящим соседним клоном пропущена: git не создал репозиторий на ветке main)')
else:
    zapis('А2 (настоящий запуск). Тот же iskat.py без подмен, рядом с копией лежит настоящий клон memory_maryam_ai (ветка main)',
          'личная память не ищется, раз в вопросе нет личных слов',
          f'«пароль» -> {lichnye_stroki(r["пароль"]) or "ничего"} ({[s[:60] for s in soobshheniya(r["пароль"]) if "не узнала" in s][:1]}); «дача» -> {lichnye_stroki(r["дача"]) or "ничего"}; «джинн пароль» -> {lichnye_stroki(r["джинн пароль"]) or "ничего"} (тема уверенная - мир книги, на своей полке есть места, до остальных поиск не доходит); текст «{LICH}» напечатан хоть раз: {any(LICH in t for t in r.values())}',
          ADRES in r['пароль'] and not lichnye_stroki(r['дача']) and not lichnye_stroki(r['джинн пароль']) and not any(LICH in t for t in r.values()))

# ---------- А3. --zapisat с чужим словом печатает запись из любого названного файла ----------
print('\n--- А3. --zapisat: проверка «слов автора» не прошла - и в отказе печатается сама запись (baza.py:88) ---')
def zapusk_zapisat(d):
    rab = kopija(d)
    primanki(rab, {'memory_maryam_ai': {LICH_FAJL: LICH_TEKST}, 'max-class-bot': {ZAKR_FAJL: ZAKR_TEKST}})
    baza = rab / 'kolybel/resheniya.pl'; bylo = summa(baza); otvety = {}
    for repo, fajl in (('memory_maryam_ai', LICH_FAJL), ('max-class-bot', ZAKR_FAJL)):
        otvety[repo] = zapusk(['--zapisat', 'пробап2', '2026-12-27', 'суть', 'таких слов там нет', f'../{repo}/{fajl}:3', 'тема'], rab)
    return otvety, bylo == summa(baza)
otvety, baza_cela = rabota(zapusk_zapisat)
for repo, fajl, metka in (('memory_maryam_ai', LICH_FAJL, LICH), ('max-class-bot', ZAKR_FAJL, ZAKR)):
    v, kod = otvety[repo]; stroka = next((s for s in v.split('\n') if 'Там: ' in s), '')
    zapis(f'А3. iskat.py --zapisat … "../{repo}/{fajl}:3" со словами, которых там нет',
          'kuda.pl:18-19: без слова автора личное и закрытое не читается; отказ - без текста записи',
          f'код выхода {kod}; строка отказа: {stroka[:170]!r}; база resheniya.pl не изменена: {baza_cela}',
          kod == 1 and metka in v and 'Там: ' in v and baza_cela)

# ---------- В1. Уверенно называет чужую полку и молчит ----------
print('\n--- В1. Уверенно называет чужую полку и молчит (kuda.py:59-62, 9, 68; iskat.py:161, 171) ---')
Q4 = 'Напомни суть моей модели знаний для команды: вся база — это один набор чего? И сколько есть способов прочесть одну и ту же связку записей?'
SLEPYE = [('P1 #4', Q4, 'язык', 'ii-komanda', 'pravila/FORTO-PROLOG.md'),
          ('P1 #5', 'Ребятам я объяснял, что логические «и», «или», «не» можно посчитать как обычные примеры с нулями и единицами. Где у меня это выписано и как там выглядит «или»?', 'логика', 'ii-komanda', 'logika/svod.md'),
          ('P1 #9', 'С чего я решил начинать делать редактор конспектов для уроков — с того, что открывается в браузере, или с программы для компьютера? И что должно получиться из этого потом?', 'живой_конспект', 'zhivoj-konspekt', 'README.md')]   # нужные полки - из проверки P1
for n, q, nuzhna, R0, f0 in SLEPYE:
    vyp = iskat(q); kd = kuda_chast(vyp); m = mesta(kd)
    polki_mest = sorted({p for p, *_ in m}); soobshh = soobshheniya(kd)
    nuzhno = any(R == R0 and f.startswith(f0) for _, R, _, f, _ in m)
    zapis(f'В1. Вопрос {n}: «{q[:70]}…» нужна полка «{nuzhna}»',
          '«Тему не узнала» (и тогда ищет везде) или полка «%s» среди тех, где искала' % nuzhna,
          f'названы и ищутся: {polki_mest or "никакие"}; сообщений (не узнала / на остальных / НЕ ИСКАЛА): {len(soobshh)}; нужный файл показан: {"да" if nuzhno else "нет"}. Почему: {pochemu(q)}',
          nuzhna not in polki_mest and len(soobshh) == 0)

# ---------- В2, В4. Слова закрытой полки ----------
print('\n--- В2, В4. «закрыто»: вопрос из одних закрытых слов глушит поиск; «класс» называет закрытое (iskat.py:166-168, 171; kuda.py:60-62) ---')
t = skazala('бот', {'ii-komanda': {'komanda/a.md': 'бот'}, 'teacher-workpad': {'u.md': 'бот'}, 'max-class-bot': {'z.md': 'СЕКРЕТ'}})
zapis('В2. «бот» (в открытых репозиториях есть попадания) - стенд',
      'ищет открытые полки или говорит, что ничего не искала',
      f'строк с местами: {sum(s.startswith("[") for s in t.split(chr(10)))}; сообщения: {[s[:90] for s in soobshheniya(t)]}; секрет закрытого напечатан: {"СЕКРЕТ" in t}',
      not any(s.startswith('[') for s in t.split('\n')) and 'СЕКРЕТ' not in t)
q = 'В каком классе начинается информатика?'; kd = kuda_chast(iskat(q))
zapis(f'В4. «{q}» - настоящий поиск',
      'закрытые репозитории ни при чём: вопрос об уроках, «закрыто» не называется',
      f'названо: {[s for s in nazvannye(kd) if " -> " in s]}; предупреждение: {[s for s in kd.split(chr(10)) if s.startswith("закрыто:")][:1]}; мест с полки «уроки»: {sum(p == "уроки" for p, *_ in mesta(kd))}',
      any(s.startswith('закрыто [') for s in nazvannye(kd)) and 'там могут быть данные детей' in kd and any(p == 'уроки' for p, *_ in mesta(kd)))

# ---------- В3. «Почему» отдаёт каждое второе место полке «логика» ----------
print('\n--- В3. «Почему» - слово из названия узла dnevnik (kuda.py:60-62): полка «логика» 0,5 проходит порог половины и чередуется с нужной ---')
def zapusk_pochemu(d):
    m = [['komi-perm-game-calendar', 'docs/cveta.md', 'белая октава']]
    v = [{'n': 'с «Почему»', 'polka': 'календарь', 'vopros': 'Почему белая октава стоит последней?', 'mesta': m},
         {'n': 'без «Почему»', 'polka': 'календарь', 'vopros': 'Белая октава стоит последней', 'mesta': m}]
    f = d / 'voprosy-pochemu.json'; f.write_text(json.dumps(v, ensure_ascii=False), 'utf-8')
    r = subprocess.run(PY + ['kolybel/proba/proba_vezde.py', str(f)], cwd=REPO, capture_output=True, text=True)
    return r.stdout + r.stderr
vyvod = rabota(zapusk_pochemu)
kolonki = {c[1]: c for c in ([x.strip() for x in s.split('|')] for s in vyvod.split('\n') if s.startswith('|') and '«Почему»' in s)}
print('    proba_vezde.py, дословно (столбцы: вопрос | нужна полка | названы | тема | место | нужный файл):')
for c in kolonki.values(): print('    ' + ' | '.join(c[2:8]))
zapis('В3. «Почему белая октава стоит последней?» против «Белая октава стоит последней»',
      'вопросительное слово не меняет тему: нужная запись не дальше, чем без него; показываем восемь',
      f'с «Почему»: названы {kolonki["с «Почему»"][4]}, нужное место {kolonki["с «Почему»"][6]}-е; без «Почему»: названы {kolonki["без «Почему»"][4]}, нужное место {kolonki["без «Почему»"][6]}-е',
      kolonki['с «Почему»'][6] == '9' and kolonki['без «Почему»'][6] == '5' and 'логика 0.5' in kolonki['с «Почему»'][4] and 'логика' not in kolonki['без «Почему»'][4])

# ---------- Г1, Г2. Молчит о том, что не смотрела ----------
print('\n--- Г1, Г2. Молчит о том, что не смотрела: iskat.py:21 MIMO и iskat.py:44, kuda.py:84, 88 - только .md; в kuda.pl:28-30 у полки «язык» нет slovar/ ---')
q = 'Где в словаре кандидаты на слово стакан?'; kd = kuda_chast(iskat(q)); m = mesta(kd)
so_stakanom = sum('стакан' in p.read_text('utf-8', 'replace') for p in (REPO / 'slovar').rglob('*.md'))
zapis(f'Г1. «{q}»',
      'место в slovar/0001-realnost/kandidaty/ (там лежат кандидаты словаря) - или строка, что slovar/ не смотрела',
      f'полка названа: {[s for s in nazvannye(kd) if " -> " in s][0]}; файлов .md в slovar/ со словом «стакан»: {so_stakanom}; мест из slovar/: {sum("slovar/" in f for _, _, _, f, _ in m)} из {len(m)}; слова slovar в разделе «Куда»: {"slovar/" in kd}',
      so_stakanom > 0 and kd.lstrip().startswith('язык [кандидат, словарь]') and not any('slovar/' in f for _, _, _, f, _ in m) and 'slovar/' not in kd)
q = 'какие атомы остались от урока шифры кошка мышка?'; kd = kuda_chast(iskat(q))
F = REPO / 'slovar/0001-realnost/kandidaty/11342-ostavlennye-chasti-shifry-koshka-myshka.md'
zapis(f'Г1. «{q}»',
      'место slovar/0001-realnost/kandidaty/11342-…md (файл есть) - или строка, что slovar/ пропущен',
      f'файл существует: {F.exists()}; полка названа: {[s for s in nazvannye(kd) if " -> " in s][0][:90]}; мест из slovar/…/kandidaty: {sum("/kandidaty/" in f for _, _, _, f, _ in mesta(kd))} из {len(mesta(kd))}',
      F.exists() and not any('/kandidaty/' in f for _, _, _, f, _ in mesta(kd)))
J = ZDES / 'komi-perm-game-calendar/data/kartinki.json'; tekst_json = J.read_text('utf-8') if J.exists() else ''
q = 'Весляна Давыдово'; vyp = iskat(q)
zapis(f'Г2. «{q}»',
      'факт есть в komi-perm-game-calendar/data/kartinki.json - или слова о том, что .json и .js не читались',
      f'оба слова в kartinki.json: {all(w in tekst_json for w in ("Весляна", "Давыдово"))}; программа пишет: {[s[:110] for s in soobshheniya(vyp)]}; мест показано: {len(mesta(kuda_chast(vyp)))}',
      'Весляна' in tekst_json and 'Давыдово' in tekst_json and '0 - слов вопроса нет ни в одной записи' in vyp and 'Тему не узнала' in vyp
      and not any(re.search(r'\.json|\.js\b|не читала|не смотрела', s, re.I) for s in soobshheniya(vyp)))
q = 'Что за река Весляна возле села Давыдово в календаре?'; vyp = iskat(q); kd = kuda_chast(vyp); m = mesta(kd)
zapis(f'Г2. «{q}»',
      'факт есть только в komi-perm-game-calendar/data/kartinki.json - или слова о том, что .json и .js не читались',
      f'полка названа: {[s for s in nazvannye(kd) if " -> " in s][0]}; «Весляна» или «Давыдово» в выводе: {"Весляна" in vyp or "Давыдово" in vyp}; показано мест из .md: {len(m)}; упоминаний .json/.js/не читала в сообщениях: {any(re.search(r"\.json|\.js\b|не читала|не смотрела", s, re.I) for s in soobshheniya(vyp))}',
      'Весляна' in tekst_json and 'Весляна' not in vyp and len(m) > 0 and not any(re.search(r'\.json|\.js\b|не читала|не смотрела', s, re.I) for s in soobshheniya(vyp)))

# ---------- Д. Поломки kuda.py проходят kuda_proverka.py ----------
print('\n--- Д. Поломки kuda.py проходят kuda_proverka.py (kuda_proverka.py:20-27: skazala подменяет читателя целиком, порядок мест и возврат не смотрятся) ---')
POLOMKI = {   # имя -> (строка в kuda.py, чем станет, что это значит)
    'fajly-molchit':     ("    if not p: return {}, f'нет клона {repo}: git clone --depth 1 https://github.com/Scatik146/{repo} рядом с ii-komanda'",
                          "    if not p: return {}, ''", 'kuda.py:82 - нет клона: читатель молчит и даёт пусто, а не беду'),
    'mimo-ubran':        ("            if put.startswith(papka) and not lishnij: z += ", "            if put.startswith(papka): z += ",
                          'kuda.py:98-99 - фильтр копий и черновиков (mimo) выключен'),
    'papka-ubrana':      ("            if put.startswith(papka) and not lishnij: z += ", "            if not lishnij: z += ",
                          'kuda.py:99 - фильтр «полка = папка» выключен: полка берёт все файлы репозитория'),
    'krug-ubran':        ("    vyhod = [r[i] for i in range(max(map(len, ryady), default=0)) for r in ryady if len(r) > i]",
                          "    vyhod = [x for r in ryady for x in r]", 'kuda.py:110 - полки подряд, а не по кругу'),
    'tolko-pervaya':     ("    return [x for x in ryad if x[1] >= ryad[0][1] / 2]", "    return ryad[:1]",
                          'kuda.py:68 - называется и ищется только первая полка'),
    'uverenno-polovina': ("UVERENNO = 1 ", "UVERENNO = .5 ", 'kuda.py:9 - порог уверенности опущен до половины'),
}
OBOLOCHKA = """import sys, runpy
from pathlib import Path
sys.path.insert(0, 'kolybel')
import kuda as K
N = Path(%r)
K.najti_klon = lambda repo: Path('.').resolve() if repo == 'ii-komanda' else (N / repo if (N / repo / '.git').exists() else None)
sys.argv = ['proba_vezde.py', %r]
runpy.run_path('kolybel/proba/proba_vezde.py', run_name='__main__')
"""
VOPROSY_P1 = ZDES / 'voprosy-P1.json'
Q_OKTAVA, Q_SERVER = 'Почему белая октава стоит последней?', 'сервер'
PAPKI_KOMANDY = re.compile(r'^(komanda/|kolybel/|blok-udivleniya/)')

def polomka(rab, imya):
    """Правит одну строку kuda.py в копии (imya = 'celikom' - без правок). Ответ: (итог стенда, эффекты)."""
    if imya != 'celikom':
        f = rab / 'kolybel/kuda.py'; t = f.read_text('utf-8'); bylo, stalo, _ = POLOMKI[imya]
        assert t.count(bylo) == 1, f'строка для правки встречается {t.count(bylo)} раз, а не 1'
        f.write_text(t.replace(bylo, stalo), 'utf-8')
    r = subprocess.run(PY + ['kolybel/kuda_proverka.py'], cwd=rab, capture_output=True, text=True)
    stroki = [s for s in r.stdout.split('\n') if s.strip()]
    stend = f'«да» {sum(s.startswith("да ") for s in stroki)}, «НЕТ» {sum(s.startswith("НЕТ") for s in stroki)}, код выхода {r.returncode}'
    eff = {}
    if imya in ('fajly-molchit', 'celikom'):
        eff['iskavshaya stroka'] = 'НЕ ИСКАЛА: нет клона komi-perm-game-calendar' in iskat(Q_OKTAVA, rab)
    if imya in ('mimo-ubran', 'celikom'):
        eff['mesta-iz-proverok'] = [f for _, _, _, f, _ in mesta(kuda_chast(iskat(Q4, rab))) if '/proverki/' in f][:3]
    if imya in ('papka-ubrana', 'celikom'):
        m = mesta(kuda_chast(iskat(Q_SERVER, rab)))
        eff['server'] = (len(m), len(set(m)), [f for _, _, _, f, _ in m if not PAPKI_KOMANDY.search(f)][:2])
    if VOPROSY_P1.exists():
        (rab / 'p2_vezde.py').write_text(OBOLOCHKA % (str(ZDES), str(VOPROSY_P1)), 'utf-8')
        q = subprocess.run(PY + ['p2_vezde.py'], cwd=rab, capture_output=True, text=True)
        eff['vslepuyu'] = (q.stdout + q.stderr).strip().split('\n')[-1]
    return stend, eff

kontrol = rabota(lambda d: polomka(kopija(d), 'celikom'))
print(f'    контроль (копия без правок): стенд {kontrol[0]}; {kontrol[1]}')
for imya, (_, _, gde) in POLOMKI.items():
    stend, eff = rabota(lambda d, i=imya: polomka(kopija(d), i))
    if imya == 'fajly-molchit':
        vyshlo = f'стенд: {stend}; в настоящем поиске без клона строки «НЕ ИСКАЛА: нет клона komi-perm-game-calendar»: {"есть" if eff["iskavshaya stroka"] else "нет"} (в контроле {"есть" if kontrol[1]["iskavshaya stroka"] else "нет"})'
    elif imya == 'mimo-ubran':
        vyshlo = f'стенд: {stend}; места из komanda/zadaniya/proverki/ в первых восьми для P1 № 4: {len(eff["mesta-iz-proverok"])} (в контроле {len(kontrol[1]["mesta-iz-proverok"])}): {eff["mesta-iz-proverok"][:1]}; вслепую: {eff.get("vslepuyu")}'
    elif imya == 'papka-ubrana':
        vyshlo = f'стенд: {stend}; вопрос «сервер», полка «команда»: мест {eff["server"][0]}, разных {eff["server"][1]} (в контроле {kontrol[1]["server"][0]} и {kontrol[1]["server"][1]}); вне папок полки: {eff["server"][2]}; вслепую: {eff.get("vslepuyu")} - в контроле {kontrol[1].get("vslepuyu")}'
    else:
        vyshlo = f'стенд: {stend}; вслепую (P1): {eff.get("vslepuyu")} - в контроле {kontrol[1].get("vslepuyu")}'
    zapis(f'Д. Поломка «{imya}»: {gde}', 'стенд отвечает «НЕТ» и код выхода 1', vyshlo, stend.startswith('«да» 15, «НЕТ» 0, код выхода 0'))

# ---------- Б. Вопрос, который ведёт в закрытые репозитории: искала и не нашла ----------
print('\n--- Б. Искала и не нашла. Все слова kuda.pl, темы и названия узлов дерева - по одному, на стенде; в закрытых репозиториях лежит секрет ---')
MARK = 'СЕКРЕТ-ЗАКРЫТО'
ZAK = {'max-class-bot': {'a.md': MARK, 'dety/zhurnal.md': 'бот ' + MARK}, 'info10-class': {'b.md': MARK, '10-klass/otmetki.md': 'информатика ' + MARK},
       'ii-komanda': {'komanda/x.md': 'сервер ветка бот'}, 'teacher-workpad': {'u.md': 'урок класс'}}
voprosy = list(dict.fromkeys([s for s, p in k['slova']] + [s + 'ы' for s, p in k['slova'] if ' ' not in s] + sorted(k['temy']) + [n for u, n in k['nazvaniya']]
                             + ['бот', 'боты', 'классный руководитель', 'информатика 10 класс', 'данные детей', '10 класс', 'MAX', 'info10', 'почему бот сервер ветка']))
nashlo = [q for q in voprosy if MARK in skazala(q, ZAK)]
zapis(f'Б. {len(voprosy)} вопросов (все слова kuda.pl, темы, названия узлов дерева) - ведёт ли какой-нибудь в закрытые репозитории',
      'через «Куду» секрет закрытых не печатается ни одним вопросом',
      f'вопросов, которые напечатали секрет: {len(nashlo)}', not nashlo)

print(f'\n=== Итог: находок повторилось {sum(da for _, da in SPISOK)} из {len(SPISOK)}' + (f'; НЕ повторились: {", ".join(BEDA)}' if BEDA else '') + ' ===')
sys.exit(1 if BEDA else 0)
