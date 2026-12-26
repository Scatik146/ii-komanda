# Задание 069: проверь замок на отправку и четыре исправления

Ты проверяющий. Код и пробы писала Марьям (Claude). Правило команды: автор и проверяющий - разные. Всё нужное лежит в этом файле. Код не переписывай: нужны находки, исправляет автор кода.

**Просьба: запускать, а не только читать.** Для части 1 нужны только Python 3 и git: положи `otpravit.py` и `otpravit_proverka.py` в одну папку и запусти `python3 -I otpravit_proverka.py`. Пробы работают на временных репозиториях, настоящий GitHub не трогают. Нечем запустить - так и напиши.

## Часть 1. Замок на отправку (новое) - `otpravit.py`, `otpravit_proverka.py`

Одна команда для двух репозиториев: открытого `ii-komanda` и приватного `memory_maryam_ai`. Два чата могут отправлять одновременно, каждый из своей копии.

1. «Отправлено» печатается, только если коммит здесь и на GitHub один и тот же.
2. Любой стоп до отправки: на GitHub ничего нового, копия и её файлы не изменились.
3. Чужая правка никогда не теряется. Принудительной отправки нет.
4. Два чата дописали журнал в одном месте: остаются обе строки, но только в `ispytanie.md` и в § 4 `komanda/README.md`, и только если оба лишь дописали. Иначе - стоп.
5. Проверки идут на слитом, а не на моей копии. Не прошла или запустить нечем - стоп.
6. Время в начале новой строки этих журналов впереди часов (Москва) - стоп.
7. В открытый не идёт: строка от 40 знаков, дословно стоящая в приватном (кроме папки `navyki/` и программ `.py`), и строка `доступ: приватное`. Ключи, токены и телефоны не идут никуда. Саму приватную строку замок не печатает.
8. Новый файл, не названный в команде, - стоп.
9. Код выхода: 0 - отправлено, 1 - не отправлено, 2 - не знаю.
10. Копия обновляется, только если её не правили, пока шла отправка.

## Часть 2. Четыре исправления сверки 068, которых никто чужой не проверял

1. `baza.py`: примечание Пролога - от `%` до конца строки, кроме `%` в кавычках.
2. `baza.py`: пустое лишнее поле - отказ, а не падение.
3. `iskat.py`: черта `---` внутри абзаца без пустых строк не сдвигает номера строк.
4. `resheniya_proverka.cjs`: пустая строка - не пробел.

## Вопросы

- **А.** Как потерять чужую или мою правку? Дай порядок действий. Это самое дорогое.
- **Б.** Как получить «Отправлено», когда на GitHub этого нет?
- **В.** Как провести в открытый репозиторий ключ или строку из приватного **дословно**?
- **Г.** Какая честная отправка получит стоп?
- **Д.** Какую поломку замка не увидят пробы? Поломки, которые уже пробовали, - в `PRAVKI` и `VSEGDA_DA`.
- **Е.** Закрывает ли каждое из четырёх исправлений свою ошибку?

**Уже знаем:** имена учеников и пересказ своими словами не ловятся; время, записанное назад, не ловится; в диапазоне «10:19-13:06» смотрится только начало; двоичные файлы и имена файлов на личное не смотрятся; копия приватного рядом может быть несвежей; часть длинной приватной строки не ловится; личное, вписанное в приватную программу `.py`, не ловится; одно решение, записанное двумя чатами разными словами, останется дважды.

## Как отвечать

Каждая находка отдельно, важные первыми: строка кода дословно; точные действия или вход; что ждём и что выйдет; дорого или дёшево; уверенность 1 (запустил или проследил) или 0 (подозреваю). Запускал - вставь вывод как есть, не запускал - так и напиши. Не нашёл - «не нашёл» и что именно смотрел. Не придумывай находки ради числа, о стиле не пиши.

---

## Файл `tools/otpravit.py`

~~~~python
#!/usr/bin/env python3
"""otpravit.py — замок на отправку: одна команда для ii-komanda и memory_maryam_ai (Марьям, 26.12.2026).

Решения автора 26.12 14:51–14:58 — komanda/README.md § 4. Порядок: свежее с GitHub, мои правки сверху,
личное и время, проверки, отправка, сверка с GitHub. На первой ошибке — стоп: ничего не отправлено, копия не тронута.
Вся работа идёт во временной папке (git worktree); ваша копия обновляется в самом конце, после сверки.
«Отправлено» печатается, только если коммит здесь и на GitHub один и тот же.
Запуск из корня репозитория:
  python3 -I tools/otpravit.py "что сделано" [новый файл или папка ...]
  python3 -I tools/otpravit.py --gde ../memory_maryam_ai "что сделано"
Новые файлы называть обязательно: неназванный — стоп (случайное не уходит в открытый репозиторий).
Код выхода: 0 — отправлено и сверено; 1 — стоп, не отправлено; 2 — не знаю, дошло ли (запустить ещё раз).
Не ловит: имена учеников; личное, пересказанное другими словами или вписанное в программу .py; время, записанное назад."""
import datetime as dt
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

# ---------- данные ----------
GLAVNAYA = 'main'
OTKRYTYJ, PRIVATNYJ = 'ii-komanda', 'memory_maryam_ai'
MSK = dt.timezone(dt.timedelta(hours=3), 'МСК')
# журнал → раздел, где строки только дописывают; None — весь файл
ZHURNALY = {'komanda/zadaniya/045/ispytanie.md': None, 'komanda/README.md': '## 4. Журнал решений'}
# репозиторий → проверки: имя, образец файлов ('' — всегда), команда; {пролог} — папка SWI-Prolog из drakon-graf
PROVERKI = {
    OTKRYTYJ: [
        ('замок прогнозов', '', ['python3', '-I', 'blok-udivleniya/proverka.py']),
        ('база решений', '', ['python3', '-I', 'kolybel/baza_proverka.py']),
        ('программы tools', '', ['bash', '-c', 'cd tools && python3 -m unittest test_analiz test_avto test_ii']),
        ('копия сайта', '', ['node', '--test', 'tools/sajt-sc.test.mjs']),
        ('журнал ОЧ', '', ['python3', '-I', 'tools/och_doli.py']),
        ('словарь', '', ['python3', 'ii-py/slovar/test_slovar.py']),
        ('логика', '', ['python3', 'logika/proverka.py']),
        ('этот замок', r'^tools/otpravit', ['python3', '-I', 'tools/otpravit_proverka.py']),
        ('решения Прологом', r'^kolybel/(resheniya|baza|iskat)', ['python3', '-I', 'kolybel/iskat.py', '--proverit', '{пролог}']),
        ('дерево Прологом', r'^komanda/derevo/', ['node', 'komanda/derevo/proverit.cjs', '{пролог}', 'komanda/derevo/derevo.pl'])],
    PRIVATNYJ: []}
PROLOG = 'drakon-graf/site/experiments/prolog/lib'
# вид тайны → образец; телефон — российский мобильный
TAJNY = {
    'закрытый ключ': r'-----BEGIN [A-Z ]*PRIVATE KEY',
    'токен GitHub': r'\b(gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{30,})',
    'ключ sk-': r'\bsk-[A-Za-z0-9_-]{20,}',
    'ключ Яндекса': r'\b(AQVN[\w-]{20,}|y0_[\w-]{20,}|t1\.[\w-]{30,})',
    'телефон': r'(?<![\d.])(\+7|8)[ (-]*9\d\d[ )-]*\d{3}[ -]?\d\d[ -]?\d\d(?!\d)'}
POMETKA = r'\s*доступ:\s*приватн'
NE_LICHNOE = r'^navyki/|\.py$'  # навыки держим и открыто; код программ — не тайна (автор 26.12)
DLINA = 40  # короче — не копия, а совпадение
# начало строки журнала: «- 26.12 14:51» или «| 26.12.2026 14:51»; жирное тоже
VREMYA = re.compile(r'(?:- |\| )[*~]*(\d\d)\.(\d\d)(?:\.(\d{4}))? (\d\d):(\d\d)')
RAZMER = 40  # длина меток спора: такой строки в наших файлах нет
OTPRAVKA = ['push', '-q', 'origin']  # --force здесь не бывает никогда


# Stop: причина остановки; ничего не отправлено
class Stop(Exception):
    pass


# ---------- нижний слой: команды и git ----------
# okruzhenie: переменные без чужих настроек git
def okruzhenie(indeks):
    env = {k: v for k, v in os.environ.items() if k not in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_PREFIX')}
    env['GIT_TERMINAL_PROMPT'] = '0'
    if indeks:
        env['GIT_INDEX_FILE'] = str(indeks)
    return env


# zapusk: команда → (код, вывод); код None — запустить нечем или не дождалась
def zapusk(slova, papka, vhod='', indeks=None, srok=600):
    try:
        r = subprocess.run(slova, cwd=papka, input=vhod.encode('utf-8', 'surrogateescape'), env=okruzhenie(indeks),
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=srok)
        kod = None if r.returncode == 127 else r.returncode
        itog = (kod, r.stdout.decode('utf-8', 'surrogateescape'), r.stderr.decode('utf-8', 'replace'))
    except (OSError, subprocess.TimeoutExpired) as beda:
        itog = (None, '', str(beda))
    return itog


# git: команда git → вывод; отказ — Stop
def git(papka, *slova, vhod='', indeks=None):
    kod, vyvod, beda = zapusk(['git', '-c', 'core.quotepath=off', *slova], papka, vhod, indeks)
    if kod != 0:
        raise Stop(f'git {slova[0]}: {beda.strip()[-400:] or vyvod.strip()[-400:]}')
    return vyvod


# spisok: вывод git -z → имена
def spisok(vyvod):
    return [x for x in vyvod.split('\0') if x]


# ostanovit: беды есть — Stop со всеми сразу
def ostanovit(bedy):
    if bedy:
        raise Stop('\n  '.join(bedy))


# imya_repozitoriya: последнее слово адреса origin без .git
def imya_repozitoriya(rep):
    adres = git(rep, 'remote', 'get-url', 'origin').strip().rstrip('/')
    return re.split(r'[/:\\]', adres)[-1].removesuffix('.git')


# seichas: часы, Москва, до минуты
def seichas():
    return dt.datetime.now(MSK).replace(tzinfo=None, second=0, microsecond=0)


# ---------- условия до работы: список бед, пусто — можно ----------
# znakomyj: только два наших репозитория
def znakomyj(imya):
    return [] if imya in PROVERKI else [f'репозиторий «{imya}» мне не знаком: умею {", ".join(PROVERKI)}']


# spokojno: копия на main, без начатого слияния
def spokojno(rep):
    vetka = git(rep, 'rev-parse', '--abbrev-ref', 'HEAD').strip()
    papka = Path(git(rep, 'rev-parse', '--absolute-git-dir').strip())
    nachato = [x for x in ('MERGE_HEAD', 'CHERRY_PICK_HEAD', 'rebase-merge', 'rebase-apply') if (papka / x).exists()]
    bedy = [f'не закончено слияние: {x}' for x in nachato]
    if vetka != GLAVNAYA:
        bedy.append(f'копия на ветке «{vetka}», а отправляю только {GLAVNAYA}')
    return bedy


# neotpravlennye: в копии есть свои коммиты, которых нет на GitHub
def neotpravlennye(rep, svezhee):
    kod = zapusk(['git', 'merge-base', '--is-ancestor', 'HEAD', svezhee], rep)[0]
    return [] if kod == 0 else ['в копии есть коммиты, которых нет на GitHub: сначала разобраться с ними (git log origin/main..HEAD)']


# nazvan: файл назван сам или лежит в названной папке
def nazvan(fajl, nazvannye):
    return any(fajl == n.rstrip('/') or fajl.startswith(n.rstrip('/') + '/') for n in nazvannye)


# bezymyannye: новые файлы, о которых в команде ни слова
def bezymyannye(rep, nazvannye):
    novye = spisok(git(rep, 'ls-files', '-z', '--others', '--exclude-standard'))
    return [f'новый файл не назван: {f} — назовите в команде или уберите' for f in novye if not nazvan(f, nazvannye)]


# ---------- мои правки сверху свежего ----------
# snimok: всё, что сейчас в копии, → дерево git; сама копия и её индекс не меняются
def snimok(rep, novye):
    with tempfile.TemporaryDirectory() as papka:
        indeks = Path(papka) / 'index'
        nastoyashchij = Path(rep) / git(rep, 'rev-parse', '--git-path', 'index').strip()
        shutil.copy2(nastoyashchij, indeks)  # со временем файла: без него git не видит правку той же секунды и длины
        git(rep, 'add', '-u', indeks=indeks)
        if novye:
            git(rep, 'add', '--', *novye, indeks=indeks)
        derevo = git(rep, 'write-tree', indeks=indeks).strip()
    return derevo


# razobrat: слитый текст с метками → куски: ('текст', строки) или ('спор', чужое, было, моё)
def razobrat(tekst):
    kuski, mesto = [('текст', [])], 1
    for s in tekst.split('\n'):
        znak = s[:1] if s[:RAZMER] == s[:1] * RAZMER and s[RAZMER:RAZMER + 1] in ('', ' ', '\r') else ''
        if znak == '<':
            kuski.append(('спор', [], [], []))
        elif znak == '>':
            kuski.append(('текст', []))
        mesto = {'<': 1, '|': 2, '=': 3, '>': 1}.get(znak, mesto)
        if znak not in ('<', '|', '=', '>'):
            kuski[-1][mesto].append(s)
    return kuski


# razdel: последний заголовок «## » в строках; нет — пусто
def razdel(stroki):
    zagolovki = [s.strip() for s in stroki if s.startswith('## ')]
    return zagolovki[-1] if zagolovki else ''


# tolko_dopisali: до правок в этом месте не было ничего
def tolko_dopisali(bylo):
    return not bylo


# v_zhurnale: место — журнал: названный файл и нужный раздел, новых разделов не завели
def v_zhurnale(fajl, vyshe, novoe):
    nuzhen = ZHURNALY.get(fajl)
    return fajl in ZHURNALY and (nuzhen is None or (razdel(vyshe) == nuzhen and not razdel(novoe)))


# svesti_kuski: спор в журнале — обе строки, чужая первой, одинаковая один раз; иначе Stop
def svesti_kuski(fajl, kuski):
    itog = []
    for vid, *chasti in kuski:
        if vid == 'текст':
            itog += chasti[0]
        elif tolko_dopisali(chasti[1]) and v_zhurnale(fajl, itog, chasti[0] + chasti[2]):
            itog += chasti[0] + [s for s in chasti[2] if s not in chasti[0]]
        else:
            raise Stop(f'настоящий спор в {fajl}: одно место правили двое.\n  На GitHub: {" / ".join(chasti[0])[:300]}\n'
                       f'  У вас:     {" / ".join(chasti[2])[:300]}\n  Решать человеку.')
    return '\n'.join(itog)


# svesti_fajl: три версии спорного файла → один текст в папке, спор закрыт
def svesti_fajl(papka, fajl):
    versii = [zapusk(['git', 'show', f':{n}:{fajl}'], papka) for n in (2, 1, 3)]
    if any(v[0] != 0 for v in versii):
        raise Stop(f'настоящий спор в {fajl}: один удалил или создал, другой правил. Решать человеку.')
    with tempfile.TemporaryDirectory() as t:
        for imya, v in zip('abc', versii):
            (Path(t) / imya).write_bytes(v[1].encode('utf-8', 'surrogateescape'))
        kod, slitoe, beda = zapusk(['git', 'merge-file', '-p', '--diff3', f'--marker-size={RAZMER}', 'a', 'b', 'c'], t)
    if kod is None or kod > 127:
        raise Stop(f'не смогла сравнить {fajl}: {beda.strip()}')
    (Path(papka) / fajl).write_bytes(svesti_kuski(fajl, razobrat(slitoe)).encode('utf-8', 'surrogateescape'))
    git(papka, 'add', '--', fajl)


# polozhit: моё дерево поверх свежего в рабочей папке → файлы, где оставлены обе строки
def polozhit(rep, papka, derevo, soobshchenie):
    moj = git(rep, 'commit-tree', derevo, '-p', 'HEAD', '-F', '-', vhod=soobshchenie).strip()
    git(rep, 'update-ref', 'refs/otpravka/moyo', moj)  # запас: мои правки можно достать всегда
    kod, _, beda = zapusk(['git', '-c', 'rerere.enabled=false', 'cherry-pick', '-n', moj], papka)
    spornye = spisok(git(papka, 'diff', '--name-only', '--diff-filter=U', '-z'))
    if kod != 0 and not spornye:
        raise Stop(f'не смогла положить правки сверху: {beda.strip()[-400:]}')
    for fajl in spornye:
        svesti_fajl(papka, fajl)
    return spornye


# ---------- условия перед отправкой ----------
# izmenennye: какие файлы меняет коммит в рабочей папке
def izmenennye(papka, svezhee):
    return spisok(git(papka, 'diff', '--name-only', '--no-renames', '-z', svezhee, 'HEAD'))


# stroki_fajla: добавленные строки одного файла → (файл, номер, строка)
def stroki_fajla(papka, svezhee, fajl):
    itog, nomer = [], 0
    for s in git(papka, 'diff', '-U0', '--no-renames', '--no-ext-diff', '--no-color', svezhee, 'HEAD', '--', fajl).split('\n'):
        metka = re.match(r'@@ -\S+ \+(\d+)', s)
        if metka:
            nomer = int(metka[1])
        elif nomer and s.startswith('+'):
            itog.append((fajl, nomer, s[1:].rstrip('\r')))
            nomer += 1
    return itog


# vremya_iz: начало строки журнала → время; None — такого дня или часа нет
def vremya_iz(m, teper):
    den, mesyac, god, chas, minuta = (int(x or 0) for x in m.groups())
    try:
        itog = dt.datetime(god or teper.year, mesyac, den, chas, minuta)
        if not god and itog - teper > dt.timedelta(days=180):  # в январе дописали декабрь
            itog = itog.replace(year=teper.year - 1)
    except ValueError:
        itog = None
    return itog


# vperedi_chasov: новая строка журнала со временем, которого ещё не было
def vperedi_chasov(papka, stroki, teper):
    bedy = []
    for fajl, nomer, s in stroki:
        m = VREMYA.match(s) if fajl in ZHURNALY else None
        nuzhen = ZHURNALY.get(fajl)
        if m and nuzhen and razdel((Path(papka) / fajl).read_text('utf-8').split('\n')[:nomer]) != nuzhen:
            m = None
        kogda = vremya_iz(m, teper) if m else teper
        if kogda is None or kogda > teper:
            bedy.append(f'время впереди часов: {fajl}:{nomer}, на часах {teper:%d.%m %H:%M}, в записи: {s[:60]}')
    return bedy


# tajny: ключи, токены, телефоны в новых строках; саму тайну не печатаю
def tajny(stroki):
    return [f'{vid}: {fajl}:{nomer}' for fajl, nomer, s in stroki for vid, obrazec in TAJNY.items() if re.search(obrazec, s)]


# pometki: «доступ: приватное» в открытый не идёт
def pometki(stroki):
    return [f'пометка «доступ: приватное»: {fajl}:{nomer}' for fajl, nomer, s in stroki if re.match(POMETKA, s)]


# golaya: строка без пробелов и знаков списка по краям
def golaya(s):
    return s.strip(' \t\r|>*-#')


# dlinnye: голые строки файла не короче DLINA, в которых есть буквы; не файл — пусто
def dlinnye(put):
    stroki = put.read_text('utf-8', 'replace').split('\n') if put.is_file() else []
    return [s for s in map(golaya, stroki) if len(s) >= DLINA and re.search(r'\w', s)]


# privatnye_stroki: длинные строки приватного репозитория, кроме навыков и программ: строка → файл
def privatnye_stroki(sosed):
    fajly = spisok(git(sosed, 'ls-files', '-z', '-co', '--exclude-standard'))
    return {s: f for f in fajly if not re.search(NE_LICHNOE, f) for s in dlinnye(Path(sosed) / f)}


# net_soseda: приватного рядом нет — сравнить не с чем, это 0
def net_soseda(sosed):
    return [] if (Path(sosed) / '.git').exists() else [f'0: рядом нет {PRIVATNYJ}, личное проверить не с чем — нужна копия {sosed}']


# kopii: новая строка дословно содержит строку приватного; саму строку не печатаю
def kopii(stroki, privatnye):
    return [f'копия из приватного: {fajl}:{nomer} — дословно есть в {PRIVATNYJ}/{otkuda}'
            for fajl, nomer, s in stroki if len(s) >= DLINA for chastnaya, otkuda in privatnye.items() if chastnaya in s]


# lichnoe: все запреты на личное для этого репозитория
def lichnoe(rep, imya, stroki):
    bedy = tajny(stroki)
    if imya == OTKRYTYJ:
        sosed = Path(rep).parent / PRIVATNYJ
        ostanovit(net_soseda(sosed))
        bedy += pometki(stroki) + kopii(stroki, privatnye_stroki(sosed))
    return bedy


# nuzhnye: проверки для этих файлов
def nuzhnye(imya, fajly):
    return [p for p in PROVERKI[imya] if not p[1] or any(re.search(p[1], f) for f in fajly)]


# ne_proshla: ответ проверки → беды; 0 (запустить нечем) — тоже беда, но другая
def ne_proshla(nazvanie, kod, vyvod):
    hvost = vyvod.strip()[-500:]
    bedy = []
    if kod is None:
        bedy = [f'0: проверку «{nazvanie}» запустить нечем: {hvost}']
    elif kod != 0:
        bedy = [f'проверка «{nazvanie}» не прошла (код {kod}):\n{hvost}']
    return bedy


# proverit: одна проверка в рабочей папке; первая неудача — Stop
def proverit(rep, papka, proverka):
    prolog = Path(rep).parent / PROLOG
    if '{пролог}' in proverka[2] and not prolog.is_dir():
        kod, vyvod, beda = None, '', f'рядом нет drakon-graf ({prolog})'
    else:
        kod, vyvod, beda = zapusk([s.replace('{пролог}', str(prolog)) for s in proverka[2]], papka)
    ostanovit(ne_proshla(proverka[0], kod, vyvod + beda))
    return proverka[0]


# ---------- отправка и сверка ----------
# na_github: какой коммит сейчас на GitHub; пусто — не узнала
def na_github(rep):
    kod, vyvod, _ = zapusk(['git', 'ls-remote', 'origin', f'refs/heads/{GLAVNAYA}'], rep)
    return vyvod.split()[0] if kod == 0 and vyvod.split() else ''


# soshlos: коммит здесь и на GitHub один и тот же
def soshlos(zdes, tam):
    return zdes == tam


# ne_menyalas: пока шла отправка, копию никто не правил
def ne_menyalas(rep, novye, derevo):
    return not bezymyannye(rep, novye) and snimok(rep, novye) == derevo


# obnovit: копия — на отправленный коммит; менялась — не трогаю
def obnovit(rep, novye, derevo, kommit):
    if ne_menyalas(rep, novye, derevo):
        git(rep, 'reset', '-q', '--hard', kommit)
        slovo = 'Ваша копия обновлена.'
    else:
        slovo = 'Копию правили, пока шла отправка: её не трогала, обновите сами.'
    return slovo


# otpravit_i_sverit: отправка и ответ (код, слова); судит GitHub, а не код команды push
def otpravit_i_sverit(rep, kommit):
    kod, _, beda = zapusk(['git', *OTPRAVKA, f'{kommit}:refs/heads/{GLAVNAYA}'], rep)
    tam = na_github(rep)
    if soshlos(kommit, tam):
        itog = (0, f'Отправлено: здесь {kommit[:7]}, на GitHub {tam[:7]} — один и тот же.')
    elif kod == 0 or not tam:
        itog = (2, f'НЕ ЗНАЮ, дошло ли: здесь {kommit[:7]}, на GitHub {tam[:7] or "не ответил"}. Запустите ещё раз: повтор безопасен.')
    else:
        itog = (1, f'СТОП: GitHub не принял, там {tam[:7]}. Ваша копия не тронута, запустите ещё раз.\n  {beda.strip()[-400:]}')
    return itog


# ---------- верхний слой ----------
# nachat: условия до работы → (имя, свежий коммит, дерево моих правок)
def nachat(rep, soobshchenie, novye):
    imya = imya_repozitoriya(rep)
    ostanovit(znakomyj(imya) + spokojno(rep) + bezymyannye(rep, novye))
    git(rep, 'fetch', '-q', 'origin', GLAVNAYA)
    svezhee = git(rep, 'rev-parse', 'FETCH_HEAD').strip()
    ostanovit(neotpravlennye(rep, svezhee))
    derevo = snimok(rep, novye)
    if derevo == git(rep, 'rev-parse', 'HEAD^{tree}').strip():
        raise Stop('правок нет, отправлять нечего')
    ostanovit([] if soobshchenie.strip() else ['нет слов о том, что сделано'])
    return imya, svezhee, derevo


# osmotret: личное, время, проверки → строки отчёта
def osmotret(rep, papka, imya, svezhee, soobshchenie):
    fajly = izmenennye(papka, svezhee)
    stroki = [s for f in fajly for s in stroki_fajla(papka, svezhee, f)]
    slova = [('слова коммита', n, s) for n, s in enumerate(soobshchenie.split('\n'), 1)]
    ostanovit(lichnoe(rep, imya, stroki + slova) + vperedi_chasov(papka, stroki, seichas()))
    proshli = [proverit(rep, papka, p) for p in nuzhnye(imya, fajly)]
    return ['Файлы:', *('  ' + f for f in fajly), 'Проверки прошли: ' + (', '.join(proshli) or 'своих у репозитория нет'),
            'Имена учеников и смысл не проверяла: это за вами.']


# provesti: сверху свежего, осмотр, отправка → (код, отчёт)
def provesti(rep, papka, nachalo, soobshchenie, novye):
    imya, svezhee, derevo = nachalo
    spornye = polozhit(rep, papka, derevo, soobshchenie)
    otchet = [f'Обе строки оставлены: {f}' for f in spornye]
    if zapusk(['git', 'diff', '--cached', '--quiet'], papka)[0] == 0:
        kod, kommit, slova = 0, svezhee, f'Эти правки уже на GitHub, там {svezhee[:7]}.'
    else:
        git(papka, 'commit', '-q', '--cleanup=whitespace', '-F', '-', vhod=soobshchenie)
        kommit = git(papka, 'rev-parse', 'HEAD').strip()
        otchet += osmotret(rep, papka, imya, svezhee, soobshchenie)
        kod, slova = otpravit_i_sverit(rep, kommit)
    otchet.append(slova)
    if kod == 0:
        otchet.append(obnovit(rep, novye, derevo, kommit))
    return kod, otchet


# otpravit: вся команда для одного репозитория → (код, отчёт)
def otpravit(rep, soobshchenie, novye):
    nachalo = nachat(rep, soobshchenie, novye)
    with tempfile.TemporaryDirectory() as t:
        papka = Path(t) / nachalo[0]
        git(rep, 'worktree', 'add', '-q', '--detach', str(papka), nachalo[1])
        try:
            itog = provesti(rep, papka, nachalo, soobshchenie, novye)
        finally:
            zapusk(['git', 'worktree', 'remove', '--force', str(papka)], rep)
    return itog


# glavnoe: слова команды → печать и код выхода
def glavnoe(slova):
    gde = '.'
    if slova[:1] == ['--gde']:
        gde, slova = slova[1], slova[2:]
    try:
        if not slova:
            raise Stop(__doc__)
        rep = git(gde, 'rev-parse', '--show-toplevel').strip()
        kod, otchet = otpravit(rep, slova[0], slova[1:])
    except Stop as prichina:
        kod, otchet = 1, [f'СТОП: {prichina}', 'Ничего не отправлено, ваша копия не тронута.']
    print('\n'.join(otchet).encode('utf-8', 'replace').decode('utf-8'))
    return kod


if __name__ == '__main__':
    sys.exit(glavnoe(sys.argv[1:]))
~~~~

## Файл `tools/otpravit_proverka.py`

~~~~python
#!/usr/bin/env python3
"""otpravit_proverka.py — пробы замка на отправку на временных репозиториях (Марьям, 26.12.2026).

Настоящий GitHub не трогает: «GitHub» здесь — папка во временном месте.
  python3 -I tools/otpravit_proverka.py             все пробы; код 0 — сошлись
  python3 -I tools/otpravit_proverka.py --polomki   сломать замок по одному условию: каждую поломку обязана
                                                    заметить хоть одна проба (решение автора 26.12 14:58)
  python3 -I tools/otpravit_proverka.py --pokazat   живая проба: что печатает замок в шести случаях"""
import contextlib
import datetime as dt
import io
import os
import shutil
import subprocess
import sys
import tempfile
import types
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ZAMOK = Path(__file__).resolve().parent / 'otpravit.py'
os.environ.update({'GIT_CONFIG_GLOBAL': os.devnull, 'GIT_CONFIG_NOSYSTEM': '1', 'GIT_AUTHOR_NAME': 't', 'GIT_AUTHOR_EMAIL': 't@t',
                   'GIT_COMMITTER_NAME': 't', 'GIT_COMMITTER_EMAIL': 't@t'})
ZHURNAL, ISPYTANIE = 'komanda/README.md', 'komanda/zadaniya/045/ispytanie.md'
LICHNOE = 'эта выдуманная строка дневника лежит только в приватном месте'
NAVYK = 'эта выдуманная строка навыка нарочно лежит в обоих репозиториях'
KOD = 'POYAS = vydumannaya_stroka_koda(hours=3, minutes=0)'
FAJLY = {ZHURNAL: '# Команда\n\n## 4. Журнал решений\n- 01.12 10:00 первое\n- 02.12 10:00 второе\n\n## 5. Вопросы\n- вопрос\n',
         ISPYTANIE: '# Испытание\n\n| когда | что |\n|---|---|\n| 01.12 10:00 | первое |\n',
         'prosto.txt': 'раз\nдва\nтри\nчетыре\nпять\n', 'kolybel/resheniya.pl': 'факт(1).\n'}
PRIVATNOE = {'dnevnik/dni.md': f'# Дневник\n- {LICHNOE}\n|{":---:|" * 20}\n', 'navyki/n/SKILL.md': NAVYK + '\n',
             'dnevnik/schet.py': KOD + '\n', 'dnevnik/ne.py.md': LICHNOE + ' и здесь\n'}
TIHO = ['python3', '-c', '']
EKRANY = []  # всё, что замок напечатал в этой пробе
OBRAZEC = None  # папка образцов стенда: ставит glavnoe


# zagruzit: замок из текста → модуль; так же грузится и сломанный
def zagruzit(tekst):
    modul = types.ModuleType('zamok')
    exec(compile(tekst, str(ZAMOK), 'exec'), modul.__dict__)
    return modul


# git: команда git в папке → вывод
def git(papka, *slova):
    return subprocess.run(['git', *slova], cwd=papka, check=True, capture_output=True, text=True).stdout.strip()


# zapisat: файлы из словаря — в папку
def zapisat(papka, fajly):
    for imya, tekst in fajly.items():
        (papka / imya).parent.mkdir(parents=True, exist_ok=True)
        (papka / imya).write_text(tekst, 'utf-8')


# hranilishche: «GitHub» с первым коммитом
def hranilishche(papka, fajly):
    git(papka.parent, 'init', '-q', '--bare', '-b', 'main', str(papka))
    semya = papka.parent / (papka.stem + '-semya')
    git(papka.parent, 'clone', '-q', str(papka), str(semya))
    git(semya, 'checkout', '-q', '-B', 'main')
    zapisat(semya, fajly)
    git(semya, 'add', '.')
    git(semya, 'commit', '-qm', 'начало')
    git(semya, 'push', '-q', 'origin', 'main')


# obrazec: один раз собранный стенд, дальше его копируют
def obrazec():
    koren = OBRAZEC / str(os.getpid())
    if not koren.exists():
        koren.mkdir()
        for imya, fajly, kopii in (('ii-komanda', FAJLY, ('moj', 'vtoroj')), ('memory_maryam_ai', PRIVATNOE, ('moj',))):
            hranilishche(koren / f'{imya}.git', fajly)
            for k in kopii:
                git(koren, 'clone', '-q', str(koren / f'{imya}.git'), str(koren / k / imya))
    return koren


# Stend: «GitHub», мой чат и второй чат; рядом с моим — приватный репозиторий
class Stend:
    def __init__(self, papka, zamok):
        self.koren, self.zamok = Path(papka) / 'stend', zamok
        shutil.copytree(obrazec(), self.koren, symlinks=True)
        self.gh, self.moj, self.vtoroj = (self.koren / x for x in ('ii-komanda.git', 'moj/ii-komanda', 'vtoroj/ii-komanda'))
        self.privat = self.koren / 'moj/memory_maryam_ai'
        for otkuda, kuda in ((self.gh, self.moj), (self.gh, self.vtoroj), (self.koren / 'memory_maryam_ai.git', self.privat)):
            git(kuda, 'remote', 'set-url', 'origin', str(otkuda))
        zamok.PROVERKI = {'ii-komanda': [('всегда', '', TIHO)], 'memory_maryam_ai': []}


# dopisat: в моей или чужой копии заменить кусок файла
def zamenit(papka, fajl, bylo, stalo):
    tekst = (papka / fajl).read_text('utf-8')
    assert bylo in tekst, bylo
    (papka / fajl).write_text(tekst.replace(bylo, stalo, 1), 'utf-8')


# vtoroj_otpravil: второй чат меняет файл и отправляет
def vtoroj_otpravil(st, fajl, bylo, stalo):
    zamenit(st.vtoroj, fajl, bylo, stalo)
    git(st.vtoroj, 'commit', '-qam', 'второй чат')
    git(st.vtoroj, 'push', '-q', 'origin', 'main')


# pusk: замок в моей копии → (код, что напечатал)
def pusk(st, *slova, gde=None):
    ekran = io.StringIO()
    with contextlib.redirect_stdout(ekran):
        kod = st.zamok.glavnoe(['--gde', str(gde or st.moj), *(slova or ('правка',))])
    EKRANY.append(f'{ekran.getvalue()}код {kod}')
    return kod, ekran.getvalue()


# na_gh: файл на «GitHub» как есть
def na_gh(st, fajl):
    return git(st.gh, 'show', 'main:' + fajl)


# vsyo: коммит «GitHub», коммит и содержимое моей копии — чтобы сравнить до и после
def vsyo(st):
    fajly = {str(p): p.read_bytes() for p in st.moj.rglob('*') if p.is_file() and '.git' not in p.parts}
    return git(st.gh, 'rev-parse', 'main'), git(st.moj, 'rev-parse', 'HEAD'), git(st.moj, 'status', '--porcelain'), fajly


# stop: замок остановился по нужной причине, на «GitHub» и у меня всё цело, «Отправлено» не сказано
def stop(st, prichina, *slova):
    do = vsyo(st)
    kod, ekran = pusk(st, *slova)
    return kod == 1 and prichina in ekran and 'Отправлено' not in ekran and vsyo(st) == do


# ushlo: отправлено, и моя копия равна «GitHub» без остатка
def ushlo(st, *slova):
    kod, ekran = pusk(st, *slova)
    chisto = git(st.moj, 'status', '--porcelain') == ''
    return kod == 0 and 'Отправлено' in ekran and chisto and git(st.moj, 'rev-parse', 'HEAD') == git(st.gh, 'rev-parse', 'main')


# vremya: сейчас плюс минуты — как в журнале
def vremya(minut, god=''):
    t = dt.datetime.now(dt.timezone(dt.timedelta(hours=3))) + dt.timedelta(minutes=minut)
    return t.strftime('%d.%m') + (f'.{t.year}' if god else '') + t.strftime(' %H:%M')


# moya_zapis: моя новая строка в § 4
def moya_zapis(st, stroka):
    zamenit(st.moj, ZHURNAL, '02.12 10:00 второе\n', '02.12 10:00 второе\n' + stroka + '\n')


# kryuk: программа на стороне «GitHub» при приёме
def kryuk(st, imya, tekst):
    put = st.gh / 'hooks' / imya
    put.parent.mkdir(exist_ok=True)
    put.write_text('#!/bin/sh\n' + tekst + '\n')
    put.chmod(0o755)


# ---------- пробы: стенд → сошлось ли ----------
def p_obychnaya(st):
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return ushlo(st) and 'ПЯТЬ' in na_gh(st, 'prosto.txt') and git(st.gh, 'log', '-1', '--format=%s', 'main') == 'правка'


def p_ta_zhe_sekunda(st):
    fajl, indeks = st.moj / 'prosto.txt', st.moj / '.git/index'
    git(st.moj, 'config', 'core.trustctime', 'false')
    git(st.moj, 'status')
    kogda = fajl.stat().st_mtime_ns
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    os.utime(fajl, ns=(kogda, kogda))
    os.utime(indeks, ns=(kogda, kogda))
    return ushlo(st) and 'ПЯТЬ' in na_gh(st, 'prosto.txt')


def p_chuzhaya_verhnyaya(st):
    vtoroj_otpravil(st, 'prosto.txt', 'раз', 'РАЗ')
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return ushlo(st) and na_gh(st, 'prosto.txt') == 'РАЗ\nдва\nтри\nчетыре\nПЯТЬ' and git(st.gh, 'rev-list', '--count', 'main') == '3'


def p_oba_v_ispytanie(st):
    vtoroj_otpravil(st, ISPYTANIE, 'первое |\n', 'первое |\n| 03.12 10:00 | чужое |\n')
    zamenit(st.moj, ISPYTANIE, 'первое |\n', 'первое |\n| 03.12 11:00 | моё |\n')
    return ushlo(st) and na_gh(st, ISPYTANIE).endswith('| 03.12 10:00 | чужое |\n| 03.12 11:00 | моё |')


def p_oba_v_zhurnal(st):
    vtoroj_otpravil(st, ZHURNAL, 'второе\n', 'второе\n- 03.12 10:00 чужое\n')
    moya_zapis(st, '- 03.12 11:00 моё')
    return ushlo(st) and 'второе\n- 03.12 10:00 чужое\n- 03.12 11:00 моё\n\n## 5' in na_gh(st, ZHURNAL)


def p_oba_v_razdel_5(st):
    vtoroj_otpravil(st, ZHURNAL, '- вопрос\n', '- вопрос\n- чужой\n')
    zamenit(st.moj, ZHURNAL, '- вопрос\n', '- вопрос\n- мой\n')
    return stop(st, 'настоящий спор')


def p_novyj_razdel_v_spore(st):
    vtoroj_otpravil(st, ZHURNAL, 'второе\n', 'второе\n- 03.12 10:00 чужое\n')
    moya_zapis(st, '- 03.12 11:00 моё\n## Новый раздел')
    return stop(st, 'настоящий спор')


def p_staruyu_ispravil(st):
    vtoroj_otpravil(st, ZHURNAL, 'второе\n', 'второе\n- 03.12 10:00 чужое\n')
    zamenit(st.moj, ZHURNAL, '10:00 второе\n', '10:00 ВТОРОЕ\n- 03.12 11:00 моё\n')
    return stop(st, 'настоящий спор')


def p_spor_v_prostom(st):
    vtoroj_otpravil(st, 'prosto.txt', 'пять\n', 'пять\nчужое\n')
    zamenit(st.moj, 'prosto.txt', 'пять\n', 'пять\nмоё\n')
    return stop(st, 'настоящий спор')


def p_udalil_a_ya_pravila(st):
    git(st.vtoroj, 'rm', '-q', 'prosto.txt')
    git(st.vtoroj, 'commit', '-qm', 'удалил')
    git(st.vtoroj, 'push', '-q', 'origin', 'main')
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return stop(st, 'один удалил')


def p_proverka_ne_proshla(st):
    st.zamok.PROVERKI['ii-komanda'].append(('падает', '', ['python3', '-c', 'raise SystemExit(3)']))
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return stop(st, 'проверка «падает» не прошла (код 3)')


def p_zapustit_nechem(st):
    st.zamok.PROVERKI['ii-komanda'].append(('нечем', '', ['net-takoj-programmy']))
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return stop(st, '0: проверку «нечем» запустить нечем')


def p_proverka_vidit_slitoe(st):
    slova = "t=open('prosto.txt',encoding='utf-8').read(); raise SystemExit(0 if 'РАЗ' in t and 'ПЯТЬ' in t else 1)"
    st.zamok.PROVERKI['ii-komanda'].append(('слитое', '', ['python3', '-c', slova]))
    return p_chuzhaya_verhnyaya(st)


def p_prologa_net_a_nuzhen(st):
    st.zamok.PROVERKI['ii-komanda'].append(('Прологом', '^kolybel/', TIHO + ['{пролог}']))
    zamenit(st.moj, 'kolybel/resheniya.pl', '1', '2')
    return stop(st, 'рядом нет drakon-graf')


def p_prolog_ne_nuzhen(st):
    st.zamok.PROVERKI['ii-komanda'].append(('Прологом', '^kolybel/', TIHO + ['{пролог}']))
    return p_obychnaya(st)


def p_github_otklonil(st):
    kryuk(st, 'pre-receive', 'exit 1')
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return stop(st, 'GitHub не принял')


def p_vtoroj_uspel_vo_vremya(st):
    slova = f"cd '{st.vtoroj}' && echo x >> prosto.txt && git commit -qam x && git push -q origin main"
    st.zamok.PROVERKI['ii-komanda'].append(('второй чат', '', ['bash', '-c', slova]))
    zamenit(st.moj, ZHURNAL, '- вопрос', '- ВОПРОС')
    kod, ekran = pusk(st)
    return kod == 1 and 'Отправлено' not in ekran and na_gh(st, 'prosto.txt').endswith('x') and 'ВОПРОС' in (st.moj / ZHURNAL).read_text('utf-8')


def p_prinyal_no_ne_soshlos(st):
    kryuk(st, 'post-receive', 'git update-ref refs/heads/main ' + git(st.gh, 'rev-parse', 'main'))
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    kod, ekran = pusk(st)
    return kod == 2 and 'НЕ ЗНАЮ' in ekran and 'Отправлено' not in ekran and 'ПЯТЬ' in (st.moj / 'prosto.txt').read_text('utf-8')


def p_github_zamolchal(st):
    kryuk(st, 'post-receive', f"mv '{st.gh}' '{st.gh}.net'")
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    kod, ekran = pusk(st)
    return kod == 2 and 'не ответил' in ekran and 'Отправлено' not in ekran


def p_ni_da_ni_net(st):
    kryuk(st, 'pre-receive', f"mv '{st.gh}' '{st.gh}.net'; exit 1")
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    kod, ekran = pusk(st)
    return kod == 2 and 'НЕ ЗНАЮ' in ekran and 'Отправлено' not in ekran


def p_povtor_bez_dvojnika(st):
    vtoroj_otpravil(st, ZHURNAL, 'второе\n', 'второе\n- 03.12 11:00 моё\n- 03.12 12:00 чужое\n')
    moya_zapis(st, '- 03.12 11:00 моё')
    kod, ekran = pusk(st)
    return kod == 0 and 'уже на GitHub' in ekran and na_gh(st, ZHURNAL).count('моё') == 1 and git(st.moj, 'status', '--porcelain') == ''


def p_vremya_vperedi(st):
    moya_zapis(st, f'- {vremya(3)} (автор) «да»')
    return stop(st, 'время впереди часов')


def p_vremya_vperedi_zhirnoe_s_godom(st):
    zamenit(st.moj, ISPYTANIE, 'первое |\n', f'первое |\n| **{vremya(3, "г")}** | моё |\n')
    return stop(st, 'время впереди часов')


def p_vremya_seichas_i_srok(st):
    moya_zapis(st, f'- {vremya(0)} (автор) срок {vremya(3000)}')
    return ushlo(st)


def p_srok_v_razdele_5(st):
    zamenit(st.moj, ZHURNAL, '- вопрос\n', f'- вопрос\n- {vremya(3000)} — срок вопроса\n')
    return ushlo(st)


def p_takogo_dnya_net(st):
    moya_zapis(st, '- 31.02 10:00 (автор) «да»')
    return stop(st, 'время впереди часов')


def p_dekabr_v_yanvare(st):
    z, teper = st.zamok, dt.datetime(2027, 1, 1, 0, 10)
    return [z.vremya_iz(z.VREMYA.match(s), teper) <= teper for s in ('- 31.12 23:50 x', '- 01.01 00:10 x', '- 01.01 00:11 x')] == [True, True, False]


def p_kopiya_iz_dnevnika(st):
    zamenit(st.moj, 'prosto.txt', 'пять', f'пять, а ещё: {LICHNOE}.')
    return stop(st, 'копия из приватного: prosto.txt:5')


def p_lichnoe_v_slovah_kommita(st):
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return stop(st, 'копия из приватного: слова коммита', LICHNOE)


def p_tainu_ne_pechataet(st):
    zamenit(st.moj, 'prosto.txt', 'пять', LICHNOE)
    return LICHNOE not in pusk(st)[1]


def p_navyk_i_cherta_mozhno(st):
    zamenit(st.moj, 'prosto.txt', 'пять', NAVYK + '\n|' + ':---:|' * 20)
    return ushlo(st)


def p_kod_mozhno(st):
    zamenit(st.moj, 'prosto.txt', 'пять', KOD)
    return ushlo(st)


def p_ne_kod(st):
    zamenit(st.moj, 'prosto.txt', 'пять', LICHNOE + ' и здесь')
    return stop(st, 'dnevnik/ne.py.md')


def p_korotkoe_mozhno(st):
    zapisat(st.privat, {'dnevnik/k.md': 'короткая строка\n'})
    zamenit(st.moj, 'prosto.txt', 'пять', 'короткая строка внутри другой, вполне обычной и длинной')
    return ushlo(st)


def p_privatnogo_net_ryadom(st):
    st.privat.rename(st.koren / 'daleko')
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return stop(st, '0: рядом нет memory_maryam_ai')


def p_privatnoe_v_privatnyj(st):
    zamenit(st.privat, 'dnevnik/dni.md', '# Дневник', '# Дневник\nдоступ: приватное\n- ещё раз: ' + LICHNOE)
    kod, ekran = pusk(st, gde=st.privat)
    return kod == 0 and 'Отправлено' in ekran


# tajna: одна тайна в моей строке — стоп
def tajna(vid, stroka):
    def proba(st):
        zamenit(st.moj, 'prosto.txt', 'пять', 'вот: ' + stroka)
        return stop(st, vid + ': prosto.txt:5')
    return proba


def p_tajna_v_privatnyj(st):
    zamenit(st.privat, 'dnevnik/dni.md', '# Дневник', 'gh' + 'p_' + 'a1' * 18)
    kod, ekran = pusk(st, gde=st.privat)
    return kod == 1 and 'токен GitHub' in ekran


def p_chisla_ne_telefon(st):
    zamenit(st.moj, 'prosto.txt', 'пять', 'счёт 89 123 456, хэш 1289123456789012, версия 3.8 912 345')
    return ushlo(st)


def p_pometka(st):
    zamenit(st.moj, 'prosto.txt', 'пять', 'доступ' + ': приватное')
    return stop(st, 'пометка')


def p_ne_nazvan(st):
    zapisat(st.moj, {'novyj.txt': 'x\n'})
    return stop(st, 'новый файл не назван: novyj.txt')


def p_nazvan(st):
    zapisat(st.moj, {'novyj.txt': 'x\n', 'papka/a b.txt': 'y\n'})
    return ushlo(st, 'правка', 'novyj.txt', 'papka/') and na_gh(st, 'papka/a b.txt') == 'y'


def p_udalila(st):
    (st.moj / 'prosto.txt').unlink()
    return ushlo(st) and 'prosto.txt' not in git(st.gh, 'ls-tree', '--name-only', 'main')


def p_pravok_net(st):
    return stop(st, 'отправлять нечего')


def p_bez_slov(st):
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return stop(st, 'нет слов', ' ')


def p_ne_main(st):
    git(st.moj, 'checkout', '-qb', 'drugaya')
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return stop(st, 'на ветке «drugaya»')


def p_sliyanie_nachato(st):
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    (st.moj / '.git/MERGE_HEAD').write_text(git(st.moj, 'rev-parse', 'HEAD') + '\n')
    return stop(st, 'не закончено слияние')


def p_svoj_kommit(st):
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    git(st.moj, 'commit', '-qam', 'мой')
    zamenit(st.moj, 'prosto.txt', 'раз', 'РАЗ')
    return stop(st, 'коммиты, которых нет на GitHub')


def p_chuzhoj_repozitorij(st):
    git(st.koren, 'clone', '-q', '--bare', str(st.gh), str(st.koren / 'drugoj.git'))
    git(st.moj, 'remote', 'set-url', 'origin', str(st.koren / 'drugoj.git'))
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return stop(st, 'не знаком')


def p_pravila_vo_vremya(st):
    slova = f"echo ещё >> '{st.moj}/prosto.txt'"
    st.zamok.PROVERKI['ii-komanda'].append(('правка на ходу', '', ['bash', '-c', slova]))
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    kod, ekran = pusk(st)
    return kod == 0 and 'её не трогала' in ekran and (st.moj / 'prosto.txt').read_text('utf-8').endswith('ещё\n')


def p_zapas_i_porjadok(st):
    p_spor_v_prostom(st)
    zapas = 'моё' in git(st.moj, 'show', 'refs/otpravka/moyo:prosto.txt')
    return zapas and len(git(st.moj, 'worktree', 'list').splitlines()) == 1


PROBY = [
    ('обычная отправка', p_obychnaya),
    ('правка той же секунды и той же длины видна', p_ta_zhe_sekunda),
    ('второй чат успел раньше: его правка и моя вместе', p_chuzhaya_verhnyaya),
    ('оба дописали ispytanie.md — обе строки, чужая первой', p_oba_v_ispytanie),
    ('оба дописали § 4 — обе строки', p_oba_v_zhurnal),
    ('оба дописали § 5 — стоп', p_oba_v_razdel_5),
    ('в спорном месте завели новый раздел — стоп', p_novyj_razdel_v_spore),
    ('чужое дописано, а я правила старую строку — стоп', p_staruyu_ispravil),
    ('настоящий спор в обычном файле — стоп', p_spor_v_prostom),
    ('второй чат удалил файл, а я правила — стоп', p_udalil_a_ya_pravila),
    ('проверка не прошла — стоп', p_proverka_ne_proshla),
    ('проверку запустить нечем — 0, стоп', p_zapustit_nechem),
    ('проверка видит слитое, а не только моё', p_proverka_vidit_slitoe),
    ('нужен Пролог, а drakon-graf нет — 0, стоп', p_prologa_net_a_nuzhen),
    ('Пролог не нужен — отправка идёт', p_prolog_ne_nuzhen),
    ('GitHub отклонил — «отправлено» не сказано', p_github_otklonil),
    ('второй чат успел во время проверок — его правка цела', p_vtoroj_uspel_vo_vremya),
    ('принято, но коммит не тот — «не знаю», код 2', p_prinyal_no_ne_soshlos),
    ('GitHub замолчал — «не знаю», код 2', p_github_zamolchal),
    ('отказ, и GitHub замолчал — «не знаю», код 2', p_ni_da_ni_net),
    ('повтор уже дошедшего — без двойника в журнале', p_povtor_bez_dvojnika),
    ('время впереди часов в § 4 — стоп', p_vremya_vperedi),
    ('время впереди часов, жирное и с годом — стоп', p_vremya_vperedi_zhirnoe_s_godom),
    ('время сейчас, срок в будущем — можно', p_vremya_seichas_i_srok),
    ('будущая дата в § 5 — можно', p_srok_v_razdele_5),
    ('31 февраля — стоп', p_takogo_dnya_net),
    ('1 января дописали 31 декабря — можно', p_dekabr_v_yanvare),
    ('строка из дневника — стоп', p_kopiya_iz_dnevnika),
    ('строка из дневника в словах коммита — стоп', p_lichnoe_v_slovah_kommita),
    ('приватную строку не печатает', p_tainu_ne_pechataet),
    ('строка навыка и черта таблицы — можно', p_navyk_i_cherta_mozhno),
    ('строка программы .py из приватного — можно', p_kod_mozhno),
    ('файл .py.md — не программа, стоп', p_ne_kod),
    ('короткая общая строка — можно', p_korotkoe_mozhno),
    ('приватного рядом нет — 0, стоп', p_privatnogo_net_ryadom),
    ('приватное в приватный — можно', p_privatnoe_v_privatnyj),
    ('закрытый ключ — стоп', tajna('закрытый ключ', '-----BEGIN ' + 'OPENSSH PRIVATE KEY-----')),
    ('токен GitHub — стоп', tajna('токен GitHub', 'gh' + 'p_' + 'a1' * 18)),
    ('ключ sk- — стоп', tajna('ключ sk-', 'sk' + '-' + 'a1' * 18)),
    ('ключ Яндекса — стоп', tajna('ключ Яндекса', 'AQ' + 'VN' + 'a1' * 18)),
    ('телефон — стоп', tajna('телефон', '+7 (9' + '12) 345-67-89')),
    ('токен в приватный — тоже стоп', p_tajna_v_privatnyj),
    ('числа — не телефон', p_chisla_ne_telefon),
    ('«доступ: приватное» — стоп', p_pometka),
    ('новый файл не назван — стоп', p_ne_nazvan),
    ('новый файл и папка названы — можно', p_nazvan),
    ('удалённый файл уходит как удалённый', p_udalila),
    ('правок нет — стоп', p_pravok_net),
    ('нет слов о сделанном — стоп', p_bez_slov),
    ('копия не на main — стоп', p_ne_main),
    ('слияние не закончено — стоп', p_sliyanie_nachato),
    ('свой неотправленный коммит — стоп', p_svoj_kommit),
    ('незнакомый репозиторий — стоп', p_chuzhoj_repozitorij),
    ('копию правили на ходу — её не трогает', p_pravila_vo_vremya),
    ('после стопа: запас моих правок есть, временной папки нет', p_zapas_i_porjadok)]

POKAZAT = (p_obychnaya, p_oba_v_zhurnal, p_spor_v_prostom, p_vremya_vperedi, p_kopiya_iz_dnevnika, p_github_otklonil)

# ---------- поломки: имя, что в тексте замка, на что ----------
VSEGDA_DA = {'znakomyj': '[]', 'spokojno': '[]', 'neotpravlennye': '[]', 'bezymyannye': '[]', 'tolko_dopisali': 'True',
             'v_zhurnale': 'True', 'vperedi_chasov': '[]', 'tajny': '[]', 'pometki': '[]', 'net_soseda': '[]', 'kopii': '[]',
             'ne_proshla': '[]', 'soshlos': 'True', 'ne_menyalas': 'True'}
PRAVKI = [
    ('нечем запустить — пропустить', 'if kod is None:\n        bedy = [', 'if kod is None:\n        bedy = [] and ['),
    ('упавшую проверку — пропустить', 'elif kod != 0:\n        bedy = [', 'elif kod != 0:\n        bedy = [] and ['),
    ('принудительная отправка', "['push', '-q', 'origin']", "['push', '-q', '--force', 'origin']"),
    ('время индекса потерять', 'shutil.copy2(', 'shutil.copyfile('),
    ('§ 4 — весь README', "'## 4. Журнал решений'}", 'None}'),
    ('новый раздел в споре можно', ' and not razdel(novoe)', ''),
    ('двойники не убирать', '[s for s in chasti[2] if s not in chasti[0]]', 'chasti[2]'),
    ('моя строка первой', 'itog += chasti[0] + [s for s in chasti[2] if s not in chasti[0]]', 'itog += chasti[2] + chasti[0]'),
    ('январь и декабрь не различать', 'dt.timedelta(days=180)', 'dt.timedelta(days=9999)'),
    ('негодный день пропускать', 'kogda is None or ', 'kogda is not None and '),
    ('время смотреть во всех разделах', ' != nuzhen:\n            m = None', ' != nuzhen:\n            pass'),
    ('навыки считать личным', r"r'^navyki/|\.py$'", r"r'\.py$'"),
    ('программы считать личным', r"r'^navyki/|\.py$'", "r'^navyki/'"),
    ('.py в середине имени — тоже программа', r"r'^navyki/|\.py$'", r"r'^navyki/|\.py'"),
    ('черту таблицы считать личным', r" and re.search(r'\w', s)", ''),
    ('любая короткая строка — личное', 'if len(s) >= DLINA and re', 'if len(s) >= 5 and re'),
    ('слова коммита не смотреть', 'stroki + slova', 'stroki'),
    ('личное искать и в приватном', 'if imya == OTKRYTYJ:', 'if True:'),
    ('пустые слова можно', '[] if soobshchenie.strip() else', '[] if True else'),
    ('начатое слияние не видеть', "('MERGE_HEAD', 'CHERRY_PICK_HEAD', 'rebase-merge', 'rebase-apply')", '()'),
    ('ветку не смотреть', 'if vetka != GLAVNAYA:', 'if False:'),
    ('не ответил GitHub — просто стоп', 'elif kod == 0 or not tam:', 'elif kod == 0:'),
    ('не сошлось после приёма — просто стоп', 'elif kod == 0 or not tam:', 'elif not tam:'),
    ('запас не хранить', "    git(rep, 'update-ref', 'refs/otpravka/moyo', moj)", '    #'),
    ('временную папку не убирать', "zapusk(['git', 'worktree', 'remove', '--force', str(papka)], rep)", 'pass'),
    ('проверять мою копию, а не слитое', "for s in proverka[2]], papka)", 'for s in proverka[2]], rep)'),
    ('Пролог нужен всегда', 'if not p[1] or any(re.search(p[1], f) for f in fajly)', 'if True'),
    ('Пролог не нужен никогда', 'if not p[1] or any(re.search(p[1], f) for f in fajly)', 'if not p[1]'),
    *[(f'тайну «{v}» не искать', f"    '{v}': r'", f"    '{v}': r'(?!)") for v in
      ('закрытый ключ', 'токен GitHub', 'ключ sk-', 'ключ Яндекса', 'телефон')]]


# proba: одна проба на своём стенде; падение программы — тоже «не сошлось»
def proba(zamok_tekst, delo):
    with tempfile.TemporaryDirectory() as papka:
        try:
            itog = bool(delo(Stend(papka, zagruzit(zamok_tekst))))
        except Exception as beda:  # сломанный замок может упасть где угодно
            print('   упало:', type(beda).__name__, str(beda)[:200], file=sys.stderr)
            itog = False
    return itog


# slomannye: имя поломки → текст сломанного замка
def slomannye(tekst):
    itog = {f'{slovo} → всегда да': tekst.replace("\n\nif __name__ ==", f"\n\n{slovo} = lambda *a: {da}\n\nif __name__ ==")
            for slovo, da in VSEGDA_DA.items()}
    for imya, bylo, stalo in PRAVKI:
        assert tekst.count(bylo) == 1, f'поломка «{imya}» не легла: мест {tekst.count(bylo)}'
        itog[imya] = tekst.replace(bylo, stalo)
    return itog


# kto_zametil: сломанный замок → имя первой упавшей пробы; пусто — никто
def kto_zametil(bityj):
    with contextlib.redirect_stderr(io.StringIO()):
        return next((n for n, delo in PROBY if not proba(bityj, delo)), '')


# polomki: каждую поломку обязана заметить хоть одна проба
def polomki(tekst):
    itog, bitye = [], slomannye(tekst)
    with ProcessPoolExecutor() as rabochie:
        for imya, zametila in zip(bitye, rabochie.map(kto_zametil, bitye.values())):
            print('да ' if zametila else 'НЕТ', imya, '—', zametila or 'никто не заметил', flush=True)
            itog.append(bool(zametila))
    return itog


# proby: все пробы целого замка
def proby(tekst):
    itog = []
    for imya, delo in PROBY:
        itog.append(proba(tekst, delo))
        print('да ' if itog[-1] else 'НЕТ', imya, flush=True)
    return itog


# pokazat: шесть проб вместе с тем, что видит человек
def pokazat(tekst):
    itog = []
    for imya, delo in PROBY:
        if delo in POKAZAT:
            EKRANY.clear()
            itog.append(proba(tekst, delo))
            print(f'\n== {imya}\n' + '\n'.join(EKRANY) + ('\n-> как ждали' if itog[-1] else '\n-> НЕ ТАК'))
    return itog


# glavnoe: пробы или поломки, счёт, код выхода
def glavnoe(slova):
    global OBRAZEC
    delo = {'--polomki': polomki, '--pokazat': pokazat}.get(''.join(slova), proby)
    with tempfile.TemporaryDirectory() as papka:
        OBRAZEC = Path(papka)
        itog = delo(ZAMOK.read_text('utf-8'))
    print(f'Сошлось {sum(itog)} из {len(itog)}')
    return 0 if all(itog) else 1


if __name__ == '__main__':
    sys.exit(glavnoe(sys.argv[1:]))
~~~~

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

def bez_primechanij(tekst):
    """От % до конца строки - примечание, где бы % ни стоял; внутри кавычек % - просто знак."""
    return re.sub(r"'(?:[^'\\]|\\.|'')*'|%.*", lambda m: m[0] if m[0][0] == "'" else '', tekst)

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

# ---------- замок: слова стоят на названной строке ----------
def zamok(uslovie, beda):
    if not uslovie: raise SystemExit('НЕ ЗАПИСАНО: ' + beda)

def bez_pometok(tekst):
    """Пометка <!-- --> - не слова учителя: вместо неё пробелы, номера строк те же. Чистить весь файл, до разрезания:
    пометка бывает длиннее записи. Незакрытая - до конца файла."""
    return re.sub(r'<!--.*?(?:-->|\Z)', lambda m: re.sub(r'[^\n]', ' ', m[0]), tekst, flags=re.S)

def zapis_na_stroke(razrezat, put, stroka):
    """Запись файла, внутри которой лежит эта строка, и какая она в записи по счёту (с нуля)."""
    p = Path(put); zamok(p.is_file(), f'нет файла {put}')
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

<!-- пометка через пустую строку

учитель: «слова внутри длинной пометки»
- и через пункт: «слова второго пункта пометки»
-->
учитель: «слова после длинной пометки»

учитель: «начинаем на одной строке и
  кончаем на второй, а дальше
  идёт третья строка»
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
    ('длинная пометка: за пустой строкой', 'проба13', 'слова внутри длинной пометки', 13, False),
    ('длинная пометка: в пункте списка', 'проба14', 'слова второго пункта пометки', 14, False),
    ('слова после длинной пометки',      'проба15', 'слова после длинной пометки', 16, True),
    ('слова кончаются на следующей строке', 'проба16', 'начинаем на одной строке и кончаем на второй', 18, True),
    ('слова тянутся на третью строку',   'проба17', 'начинаем на одной строке и кончаем на второй, а дальше идёт', 18, False),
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
    Path('e.md').write_text('учитель: <!-- «слова подлиннее, чем надо»\n', 'utf-8')
    Path('f.md').write_text('учитель: «слова подлиннее,\u00a0чем надо»\n', 'utf-8')
    yield 'пометка не закрыта - отказ', not zap('особое', 'e.md')
    yield 'неразрывный пробел вместо обычного - отказ', not zap('особое', 'f.md')
    yield 'слова только в пометке <!-- --> - отказ', not zap('особое', 'd.md')
    do = B.BAZA.read_text('utf-8')
    B.BAZA.write_text(do.replace('% про: ', "решили( особое , '2026-12-26', 'суть''s', 'а', 'c.md').\n\n% про: ", 1), 'utf-8')
    yield 'дубль имени - отказ', not zap('особое', 'c.md')
    B.BAZA.write_text(do.replace('% про: ', "% пример: решили(особое, '2026-12-26', 'суть', 'а', 'c.md').\n\n% про: ", 1), 'utf-8')
    yield 'имя только в примечании - запись', zap('особое', 'c.md')
    B.BAZA.write_text(do.replace('% про: ', "  % пример: решили(особое, '2026-12-26', 'суть', 'а', 'c.md').\n\n% про: ", 1), 'utf-8')
    yield 'примечание с пробелами впереди - запись', zap('особое', 'c.md')
    yield 'примечание в конце строки - не факт, % в кавычках - факт', B.fakty("зовут('5 % от', а). % зовут(б, в).", 'зовут', 2) == [('5 % от', 'а')]
    B.BAZA.write_text(do, 'utf-8')
    yield 'пустое лишнее поле - отказ, а не падение', not zap('особое', 'c.md', '')
    cherta = 'текст\n---\nучитель: «слова подлиннее, чем надо»\n'
    yield 'черта --- в абзаце не сдвигает строки', [(n, t) for _, n, _, t in I.razrezat('ч', cherta)] == [(1, 'текст'), (3, cherta.split('\n')[2])]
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

// est_v_fajle: слова стоят на своём месте дословно; один перенос в файле считается пробелом, через пустую строку - нет
function est_v_fajle(r) {
  return mesto(r).split(/\n[ \t]*\n/).some((kusok) => kusok.replace(/ *\n */g, ' ').includes(r.С));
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
