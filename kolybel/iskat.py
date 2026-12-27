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
