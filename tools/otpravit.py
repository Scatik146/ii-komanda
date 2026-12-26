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
Не ловит: имена учеников; личное, пересказанное другими словами, разорванное переводом строки или вписанное в программу .py;
ключи тех видов, которых нет в списке TAJNY; время, записанное назад; личную строку в выводе упавшей проверки (ключи там закрывает)."""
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
    'ключ Google': r'\bAIza[\w-]{35}',
    'ключ AWS': r'\bAKIA[A-Z0-9]{16}\b',
    'токен Telegram': r'\b\d{8,10}:[\w-]{35,}',
    'телефон': r'(?<![\d.])(\+7|8)[ (-]*9\d\d[ )-]*\d{3}[ -]?\d\d[ -]?\d\d(?!\d)'}
POMETKA = r'доступ:[*\s]*приватн'
NE_LICHNOE = r'^navyki/|\.py$'  # навыки держим и открыто; код программ — не тайна (автор 26.12)
DLINA = 40  # короче — не копия, а совпадение
# начало строки журнала: «- 26.12 14:51» или «| 26.12.2026 14:51»; жирное, через запятую, «≈» и неразрывный пробел тоже
VREMYA = re.compile(r'[-|]\s+[*~]*(\d\d)\.(\d\d)(?:\.(\d{4}))?[*~]*[,\s]\s*[≈~*]*\s*(\d\d):(\d\d)')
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


# konec: последние n знаков чужого вывода для человека; ключи, токены и телефоны закрыты до обрезки, закрытый ключ — весь
def konec(tekst, n):
    for vid, obrazec in TAJNY.items():
        do_kontsa = r'(?s:.*?)(?:-----END[^\n]*|\Z)' if vid == 'закрытый ключ' else r'[\w-]*'
        tekst = re.sub(f'(?:{obrazec}){do_kontsa}', f'<{vid}>', tekst)
    return tekst.strip()[-n:]


# git: команда git → вывод; отказ — Stop
def git(papka, *slova, vhod='', indeks=None):
    kod, vyvod, beda = zapusk(['git', '-c', 'core.quotepath=off', *slova], papka, vhod, indeks)
    if kod != 0:
        raise Stop(f'git {slova[0]}: {konec(beda, 400) or konec(vyvod, 400)}')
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


# ot_kornya: имя из команды → путь от корня репозитория: «./a», «papka/» и полный путь — то же, что «a», «papka»
def ot_kornya(rep, imya):
    put = os.path.normpath(imya)
    if os.path.isabs(put):
        put = os.path.relpath(os.path.join(os.path.realpath(os.path.dirname(put)), os.path.basename(put)), os.path.realpath(rep))
    return put


# nazvan: файл назван сам или лежит в названной папке
def nazvan(fajl, nazvannye):
    return any(fajl == n.rstrip('/') or fajl.startswith(n.rstrip('/') + '/') for n in nazvannye)


# bezymyannye: файлы, которых нет в последнем коммите (и после git add тоже), а в команде о них ни слова
def bezymyannye(rep, nazvannye):
    v_kommite = set(spisok(git(rep, 'ls-tree', '-r', '-z', '--full-tree', '--name-only', 'HEAD')))
    vse = spisok(git(rep, 'ls-files', '-z', '--cached', '--others', '--exclude-standard'))
    novye = sorted(f for f in set(vse) - v_kommite if os.path.lexists(Path(rep) / f))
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


# svesti_kuski: спор в журнале — обе строки, чужая первой, одинаковая один раз; иначе Stop; сами строки не печатаю: в них может быть личное
def svesti_kuski(fajl, kuski):
    itog = []
    for vid, *chasti in kuski:
        if vid == 'текст':
            itog += chasti[0]
        elif tolko_dopisali(chasti[1]) and v_zhurnale(fajl, itog, chasti[0] + chasti[2]):
            itog += chasti[0] + [s for s in chasti[2] if s not in chasti[0]]
        else:
            raise Stop(f'настоящий спор в {fajl}: одно место правили двое. Решать человеку.\n'
                       f'  Посмотреть у себя: git diff origin/{GLAVNAYA} -- {fajl}')
    return '\n'.join(itog)


# s_perevodom: журнал без перевода строки в конце — добавить: иначе дописанное ниже выглядит правкой последней строки
def s_perevodom(fajl, tekst):
    return tekst + '\n' if fajl in ZHURNALY and tekst and not tekst.endswith('\n') else tekst


# svesti_fajl: три версии спорного файла → один текст в папке, спор закрыт
def svesti_fajl(papka, fajl):
    versii = [zapusk(['git', 'show', f':{n}:{fajl}'], papka) for n in (2, 1, 3)]
    if any(v[0] != 0 for v in versii):
        raise Stop(f'настоящий спор в {fajl}: один удалил или создал, другой правил. Решать человеку.')
    with tempfile.TemporaryDirectory() as t:
        for imya, v in zip('abc', versii):
            (Path(t) / imya).write_bytes(s_perevodom(fajl, v[1]).encode('utf-8', 'surrogateescape'))
        kod, slitoe, beda = zapusk(['git', 'merge-file', '-p', '--diff3', f'--marker-size={RAZMER}', 'a', 'b', 'c'], t)
    if kod is None or kod > 127:
        raise Stop(f'не смогла сравнить {fajl}: {konec(beda, 400)}')
    (Path(papka) / fajl).write_bytes(svesti_kuski(fajl, razobrat(slitoe)).encode('utf-8', 'surrogateescape'))
    git(papka, 'add', '--', fajl)


# polozhit: моё дерево поверх свежего в рабочей папке → файлы, где оставлены обе строки
def polozhit(rep, papka, derevo, soobshchenie):
    moj = git(rep, 'commit-tree', derevo, '-p', 'HEAD', '-F', '-', vhod=soobshchenie).strip()
    git(rep, 'update-ref', 'refs/otpravka/moyo', moj)  # запас: мои правки можно достать всегда
    kod, _, beda = zapusk(['git', '-c', 'rerere.enabled=false', 'cherry-pick', '-n', moj], papka)
    spornye = spisok(git(papka, 'diff', '--name-only', '--diff-filter=U', '-z'))
    if kod != 0 and not spornye:
        raise Stop(f'не смогла положить правки сверху: {konec(beda, 400)}')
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


# vperedi_chasov: новая строка журнала со временем, которого ещё не было; печатаю только время: дальше может быть личное
def vperedi_chasov(papka, stroki, teper):
    bedy = []
    for fajl, nomer, s in stroki:
        m = VREMYA.match(s) if fajl in ZHURNALY else None
        nuzhen = ZHURNALY.get(fajl)
        if m and nuzhen and razdel((Path(papka) / fajl).read_text('utf-8').split('\n')[:nomer]) != nuzhen:
            m = None
        kogda = vremya_iz(m, teper) if m else teper
        if kogda is None or kogda > teper:
            bedy.append(f'время впереди часов: {fajl}:{nomer}, на часах {teper:%d.%m %H:%M}, в записи: {m[0]}')
    return bedy


# tajny: ключи, токены, телефоны в новых строках; саму тайну не печатаю
def tajny(stroki):
    return [f'{vid}: {fajl}:{nomer}' for fajl, nomer, s in stroki for vid, obrazec in TAJNY.items() if re.search(obrazec, s)]


# pometki: «доступ: приватное» в открытый не идёт, и пунктом списка или цитатой тоже
def pometki(stroki):
    return [f'пометка «доступ: приватное»: {fajl}:{nomer}' for fajl, nomer, s in stroki if re.match(POMETKA, golaya(s))]


# golaya: строка без пробелов и знаков списка по краям и без номера пункта «1. »; знаки бывают и после номера
def golaya(s):
    return re.sub(r'^\d+[.)]\s+', '', s.strip(' \t\r|>*-#')).strip(' \t\r|>*-#')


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
    hvost = konec(vyvod, 500)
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


# obnovit: копия — на отправленный коммит; менялась — не трогаю; беда здесь — уже после отправки, поэтому слова, а не Stop
def obnovit(rep, novye, derevo, kommit):
    try:
        if ne_menyalas(rep, novye, derevo):
            git(rep, 'reset', '-q', '--hard', kommit)
            slovo = 'Ваша копия обновлена.'
        else:
            slovo = 'Копию правили, пока шла отправка: её не трогала, обновите сами.'
    except (Stop, OSError) as beda:
        slovo = f'На GitHub всё есть, а копию обновить не смогла, обновите сами: {beda}'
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
        itog = (1, f'СТОП: GitHub не принял, там {tam[:7]}. Ваша копия не тронута, запустите ещё раз.\n  {konec(beda, 400)}')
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
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:  # уборка идёт после отправки: её сбой не меняет ответ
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
        kod, otchet = otpravit(rep, slova[0], [ot_kornya(rep, n) for n in slova[1:]])
    except Stop as prichina:
        kod, otchet = 1, [f'СТОП: {prichina}', 'Ничего не отправлено, ваша копия не тронута.']
    print('\n'.join(otchet).encode('utf-8', 'replace').decode('utf-8'))
    return kod


if __name__ == '__main__':
    sys.exit(glavnoe(sys.argv[1:]))
