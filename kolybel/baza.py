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
        for x in fajly: (chuzhie if os.path.islink(gde / x) else svoi).append((gde / x).relative_to(koren).as_posix())
        chuzhie += [(gde / x).relative_to(koren).as_posix() + '/' for x in ne_nashi]
    return sorted(x for x in svoi if not x.startswith('.')), sorted(chuzhie)

def prochest(put):
    """(текст, беда): файл без права чтения - беда словами, а не падение."""
    try: return Path(put).read_text('utf-8', 'replace'), ''
    except OSError as e: return '', e.strerror or repr(e)

def teksty(koren):
    """(путь -> текст своих .md, чего не прочла: чужое, ссылки, неоткрытые папки и файлы)."""
    svoi, ne_prochla = obhod(koren); t = {}
    for x in svoi:
        if not x.endswith('.md'): continue
        t[x], beda = prochest(Path(koren) / x)
        if beda: del t[x]; ne_prochla.append(f'{x} (не открылся: {beda})')
    return t, sorted(ne_prochla)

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
    tekst, beda = prochest(put); zamok(not beda, f'нет файла {put} или нет права его читать ({beda})')
    for _, n, _, t in razrezat(put, bez_pometok(tekst)):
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
