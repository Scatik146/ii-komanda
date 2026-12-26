#!/usr/bin/env python3
"""Проверка находок P2 (069): четыре исправления сверки 068 - baza.py:20-21 (примечание %), baza.py:95 (пустое лишнее
поле), iskat.py:55-57 (черта ---), resheniya_proverka.cjs:40 (пустая строка).
Запуск из папки задания: python3 -I -B proverka-P2.py

Часть 1 повторяет каждую находку с уверенностью 1 на временных папках: имя, что ждали, что вышло.
Часть 2 - пробы, где всё держится: на каждое исправление сама ошибка и сосед.
Код берётся из repo/ (только чтение: копия в временную папку), прежний код - дословно из repo/komanda/zadaniya/068/paket.md.
Нужен python3. Настоящий Пролог (swipl) и node - если есть; без них сверка с Прологом и условие на Node пропускаются,
и это печатается. Пролог вызывается напрямую: пакет ждёт swipl-wasm, его здесь нет.
Код выхода 0 - всё вышло так, как написано в otvet-P2.md."""
import importlib.util, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

ZDES = Path(__file__).resolve().parent
REPO = ZDES / 'repo'
PAKET = REPO / 'komanda' / 'zadaniya' / '068' / 'paket.md'
sys.dont_write_bytecode = True
SLOVA = 'слова подлиннее, чем надо'
SLOVA_V_FAJLE = f'учитель: «{SLOVA}»\n'
KLJUCHI = {'resheniya': 'решили', 'pro': 'про', 'zovut': 'зовут', 'utochnyaet': 'уточняет'}
SWIPL, NODE = shutil.which('swipl'), shutil.which('node')

# Пролог: все факты файла - в JSON (виды фактов объявлены dynamic: файл без фактов даёт пустой ответ, а не ошибку)
PROLOG_FAKTY = r""":- use_module(library(http/json)).
zapusk(Vhod, Vyhod) :- ( catch(pechatat(Vhod, Vyhod), Oshibka, oshibka(Oshibka, Vyhod)) -> true ; true ).
pechatat(Vhod, Vyhod) :-
    maplist(dynamic, [решили/5, про/2, зовут/2, уточняет/2]),
    load_files(Vhod, [silent(true)]),
    findall([A, B, V, G, D], решили(A, B, V, G, D), R),
    findall([A, B], про(A, B), P), findall([A, B], зовут(A, B), Z), findall([A, B], уточняет(A, B), U),
    setup_call_cleanup(open(Vyhod, write, S, [encoding(utf8)]),
        json_write_dict(S, json{resheniya: R, pro: P, zovut: Z, utochnyaet: U}, [as(atom)]), close(S)).
oshibka(Oshibka, Vyhod) :-
    with_output_to(string(Tekst), write_term(Oshibka, [quoted(true), max_depth(8)])),
    setup_call_cleanup(open(Vyhod, write, S, [encoding(utf8)]), json_write_dict(S, json{oshibka: Tekst}, []), close(S)).
"""

# Node: условие resheniya_proverka.cjs:40 дословно из файла, прежнее условие - дословно из пакета 068 (строка 1166)
USLOVIE_JS = r"""const fs = require('fs'), path = require('path');
const [papka, paket, fajlFaktov, korenFajlov, vremya] = process.argv.slice(2);
const ist = fs.readFileSync(path.join(papka, 'resheniya_proverka.cjs'), 'utf8');
const kod = ist.slice(ist.indexOf('// mesto:'), ist.indexOf('// sverit:'));
const sobrat = (koren) => new Function('fs', 'path', 'KOREN', kod + '\nreturn { mesto, est_v_fajle };')(fs, path, koren);
const stroka1166 = paket && fs.existsSync(paket) ? fs.readFileSync(paket, 'utf8').split('\n')[1165].trim() : null;
const zhdemaya = "return mesto(r).replace(/ *\\n */g, ' ').includes(r.С);";
const prezhnee = stroka1166 === zhdemaya ? new Function('mesto', 'return (r) => ' + zhdemaya.replace(/^return\s+/, '').replace(/;\s*$/, '')) : null;
console.log('строка 40 теперь: ' + kod.split('\n').find((s) => s.includes('return mesto(r)')).trim());
console.log('прежняя строка из пакета 068:1166: ' + (stroka1166 === zhdemaya ? stroka1166 : 'НЕ НАШЁЛ или расходится: ' + stroka1166));
const r = (И, С) => ({ И, С, М: 'ф.md' });
fs.mkdirSync(vremya, { recursive: true });
const itogi = [];
const proba = (nazvanie, tekst, zap, zhdali) => {
  fs.writeFileSync(path.join(vremya, 'ф.md'), tekst);
  const nov = sobrat(vremya); const star = prezhnee ? prezhnee(nov.mesto) : null;
  const a = nov.est_v_fajle(zap), b = star ? star(zap) : 'не смотрел';
  console.log((a === zhdali ? 'да  ' : 'НЕТ ') + nazvanie + '\n       ждали (теперь): ' + zhdali + ' | вышло: теперь ' + a + ', прежде ' + b);
  itogi.push(a === zhdali);
};
proba('4а. пустая строка между словами, в словах один пробел - слов нет', 'учитель: «слово\n\nслово»\n', r('а', 'слово слово'), false);
proba('4б. то же, в словах два пробела - единственный вид, который прежний код пропускал', 'учитель: «слово\n\nслово»\n', r('а', 'слово  слово'), false);
proba('4в. пустая строка из пробелов и табов - слов нет', 'учитель: «слово\n \t\nслово»\n', r('а', 'слово  слово'), false);
proba('4г. сосед: один перенос - как пробел', 'учитель: «слово\nслово»\n', r('а', 'слово слово'), true);
if (fajlFaktov && fs.existsSync(fajlFaktov)) {
  const fakty = JSON.parse(fs.readFileSync(fajlFaktov, 'utf8')).resheniya.map(([И, , , С, М]) => ({ И, С, М }));
  const nov = sobrat(korenFajlov);
  const netu = fakty.filter((f) => !nov.est_v_fajle(f)).map((f) => f.И + ' → ' + f.М);
  const raznye = prezhnee ? fakty.filter((f) => prezhnee(nov.mesto)(f) !== nov.est_v_fajle(f)).map((f) => f.И) : null;
  const ok = fakty.length > 0 && netu.length === 0 && raznye && raznye.length === 0;
  console.log((ok ? 'да  ' : 'НЕТ ') + '4д. настоящая база, ' + fakty.length + ' фактов решили из настоящего Пролога: слова учителя на месте у всех, прежнее и новое условия не расходяются'
    + '\n       ждали: ' + fakty.length + ' из ' + fakty.length + ', расхождений 0 | вышло: ' + (fakty.length - netu.length) + ' из ' + fakty.length
    + (netu.length ? ', нет в файле: ' + netu.join('; ') : '') + ', расхождений ' + (raznye ? raznye.length + (raznye.length ? ' ' + raznye.join('; ') : '') : 'не смотрел'));
  itogi.push(ok);
}
console.log('сошлось ' + itogi.filter(Boolean).length + ' из ' + itogi.length);
process.exitCode = itogi.every(Boolean) ? 0 : 1;
"""


# Переходник swipl-wasm -> настоящий swipl (по процессу на запрос). Нужен только для находки 3, шаг 3г.
SHIM_WEB_JS = r"""// Переходник для сверки 069/P2: где resheniya_proverka.cjs ждёт swipl-wasm (его здесь нет), отвечает настоящий swipl.
// Сам resheniya_proverka.cjs не меняется: он читает этот файл, находит в нём SWIPL и вызывает её.
// На каждый запрос - свой процесс swipl (zapros.pl): сначала в его папку кладутся файлы, записанные через FS.writeFile,
// потом выполняется запрос. Папка - временная, рядом с этим файлом; repo/ не трогается.
// Отличие от swipl-wasm, о котором надо знать: файлы и состояния между запросами не живут - каждый запрос грузит базу заново.
const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

function SWIPL() {
  const papka = fs.mkdtempSync(path.join(__dirname, 'vremya-'));
  process.on('exit', () => fs.rmSync(papka, { recursive: true, force: true }));
  const fajly = {};

  function vypolnit(text) {
    const vyh = path.join(papka, 'vyhod.json');
    Object.entries(fajly).forEach(([p, c]) => fs.writeFileSync(path.join(papka, path.basename(p)), c));
    if (fs.existsSync(vyh)) fs.unlinkSync(vyh);
    spawnSync('swipl', ['-q', '-g', `zapusk(${JSON.stringify(text)}, ${JSON.stringify(vyh)})`, '-t', 'halt', path.join(__dirname, 'zapros.pl')],
              { cwd: papka, env: { ...process.env, HOME: papka }, encoding: 'utf8' });
    if (!fs.existsSync(vyh)) throw new Error('Переходник: swipl не дал ответа на запрос ' + text);
    const otvet = JSON.parse(fs.readFileSync(vyh, 'utf8'));
    if (otvet.length === 1 && 'oshibka' in otvet[0]) throw new Error('Переходник, ошибка Пролога: ' + otvet[0].oshibka);
    return otvet;
  }

  return {
    FS: { writeFile: (p, c) => { fajly[p] = c; } },
    prolog: {
      query(text) {
        // consult('/resheniya_test.pl'): ведущей черты у файла в папке переходника нет
        const vse = () => vypolnit(text.replace(/^consult\('\/([^']+)'\)/, "consult('$1')"));
        return {
          [Symbol.iterator]() { const o = vse(); let i = 0; return { next: () => (i < o.length ? { value: o[i++], done: false } : { value: undefined, done: true }) }; },
          once() { const o = vse(); return o.length ? Object.assign({ success: true }, o[0]) : { success: false }; },
        };
      },
    },
  };
}"""
SHIM_ZAPROS_PL = r"""% zapros.pl — один запрос к настоящему swipl для переходника swipl-web.js (сверка 069/P2: swipl-wasm здесь нет).
% Кладёт рядом файлы, которые записала программа (resheniya.pl, resheniya_test.pl), грузит тесты вместе с базой,
% выполняет цель и выносит все решения в JSON: список {имя переменной: значение}.
% Запуск: swipl -q -g "zapusk(\"<цель>\", '<выход.json>')" -t halt zapros.pl

zapusk(Text, Vyhod) :-
    (   catch(odvetit(Text, Vyhod), Oshibka, v_oshibku(Vyhod, Oshibka)) -> true ; true ).

odvetit(Text, Vyhod) :-
    (   exists_file('resheniya_test.pl') -> load_files('resheniya_test.pl', [silent(true)]) ; true ),
    (   sub_atom(Text, 0, _, _, 'consult(') -> !, s_failom(Vyhod, '"success": true') ; true ),
    term_string(Cel, Text, [variable_names(Imena)]),
    findall(Imena, Cel, Reshenija),
    v_json(Vyhod, Reshenija).

v_oshibku(Vyhod, Oshibka) :-
    with_output_to(string(Tekst), write_term(Oshibka, [quoted(true), max_depth(8)])),
    setup_call_cleanup(open(Vyhod, write, S, [encoding(utf8)]),
                       ( write(S, '[{"oshibka": '), json_stroka(S, Tekst), write(S, '}]'), nl(S) ),
                       close(S)).

% в файл - одна строка JSON
s_failom(Vyhod, Tekst) :-
    setup_call_cleanup(open(Vyhod, write, S, [encoding(utf8)]),
                       ( write(S, '[{'), write(S, Tekst), write(S, '}]'), nl(S) ),
                       close(S)).

v_json(Vyhod, Reshenija) :-
    setup_call_cleanup(open(Vyhod, write, S, [encoding(utf8)]),
                       ( write(S, '['), reshenija(S, Reshenija), write(S, ']'), nl(S) ),
                       close(S)).

reshenija(_, []).
reshenija(S, [R|Rs]) :-
    odno(S, R), ( Rs == [] -> true ; write(S, ', ') ), reshenija(S, Rs).

odno(S, Imena) :-
    exclude(podcherk, Imena, Pary),
    write(S, '{'), pary(S, Pary), write(S, '}').

podcherk(Imya = _) :- Imya == '_'.

pary(_, []).
pary(S, [P]) :- !, par(S, P).
pary(S, [P|Rest]) :- par(S, P), write(S, ', '), pary(S, Rest).

par(S, Imya = Znach) :-
    json_stroka(S, Imya), write(S, ': '), znachenie(S, Znach).

znachenie(S, Z) :- var(Z), !, write(S, 'null').
znachenie(S, Z) :- atom(Z), !, json_stroka(S, Z).
znachenie(S, Z) :- number(Z), !, write(S, Z).
znachenie(S, Z) :- is_list(Z), !, atom_codes(A, Z), json_stroka(S, A).
znachenie(S, Z) :- term_string(Z, T), json_stroka(S, T).

% строка JSON: в кавычках; кавычка, обратная черта, перенос строки и таб - escape-последовательностями
json_stroka(S, Atom) :-
    write(S, '"'), atom_codes(Atom, Codes), kody(S, Codes), write(S, '"').

kody(_, []).
kody(S, [C|Cs]) :- znak(S, C), kody(S, Cs).

znak(S, 0'") :- !, write(S, '\\"').
znak(S, 0'\\) :- !, write(S, '\\\\').
znak(S, 0'\n) :- !, write(S, '\\n').
znak(S, 0'\r) :- !, write(S, '\\r').
znak(S, 0'\t) :- !, write(S, '\\t').
znak(S, C) :- C < 0x20, !, format(S, '\\u~`0t~16r~4|', [C]).
znak(S, C) :- put_code(S, C)."""


def modul(imya, put):
    s = importlib.util.spec_from_file_location(imya, put); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


def staryj_kod(papka):
    """Прежние kolybel/baza.py и kolybel/iskat.py - дословно из пакета 068 (изгородья ~~~~ сняты). False, если пакета нет."""
    if not PAKET.is_file(): return False
    tekst = PAKET.read_text('utf-8'); chasti = re.split(r'^## Файл `([^`]+)`.*$', tekst, flags=re.M)
    for i in range(1, len(chasti), 2):
        if chasti[i] not in ('kolybel/baza.py', 'kolybel/iskat.py'): continue
        telo = re.sub(r'^\s*\n', '', chasti[i + 1]); telo = re.sub(r'^~{3,}[a-z]*\n', '', telo); telo = re.sub(r'\n?~{3,}[ \t]*\s*\Z', '\n', telo)
        p = papka / chasti[i]; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(telo, 'utf-8')
    return (papka / 'kolybel/baza.py').is_file() and (papka / 'kolybel/iskat.py').is_file()


def zap(baza, rez, imya, slova, gde, *eshche):
    """Одна команда --zapisat: ('записано' | 'отказ: …' | 'ПАДЕНИЕ: …', новые решения, прочие новые факты)."""
    do = baza.BAZA.read_text('utf-8'); b = baza.prochitat(do)
    try: baza.zapisat(rez, imya, '2026-12-26', 'суть', slova, gde, 'статус', *eshche); itog = 'записано'
    except SystemExit as e: itog = 'отказ: ' + str(e).replace('НЕ ЗАПИСАНО: ', '').split(' (короткие')[0][:110]
    except Exception as e: itog = 'ПАДЕНИЕ: ' + type(e).__name__ + ': ' + str(e)[:110]
    stalo = baza.prochitat(baza.BAZA.read_text('utf-8'))
    prochie = sorted({f'{k}:{x!r}' for k in ('zovut', 'novee') for x in set(stalo[k]) - set(b[k])})
    return itog, sorted(set(stalo['resheniya']) - set(b['resheniya'])), prochie


def kratko(r):
    return 'не смотрел' if r is None else r[0] + (f'; новые решения {r[1]}' if r[1] else '') + (f'; новые факты {r[2]}' if r[2] else '')


def komanda(koren, *argi):
    """--zapisat через командную строку: (последняя строка ответа, код выхода)."""
    r = subprocess.run([sys.executable, '-I', '-B', 'kolybel/iskat.py', '--zapisat', *argi], cwd=koren, capture_output=True, text=True)
    stroki = [s for s in (r.stdout + r.stderr).strip().split('\n') if s.strip()]
    return stroki[-1][:120], r.returncode


def piton(baza, tekst):
    return {'resheniya': sorted((i, *f) for i, f in baza.prochitat(tekst)['resheniya'].items()), 'pro': sorted(baza.fakty(tekst, 'про', 2)),
            'zovut': sorted(baza.fakty(tekst, 'зовут', 2)), 'utochnyaet': sorted(baza.fakty(tekst, 'уточняет', 2))}


def cherta_strok(rez, chistyj):
    """Сколько строк с текстом замок не найдёт на настоящем номере и сколько записей со строками не подряд."""
    zapisi = rez('ф', chistyj); stroki = chistyj.split('\n'); netu, ne_podryad = 0, 0
    for _, n, _, t in zapisi:
        kuski = t.split('\n')
        if n - 1 + len(kuski) > len(stroki) or any(kuski[k] != stroki[n - 1 + k] for k in range(len(kuski))): ne_podryad += 1
    for i, s in enumerate(stroki, 1):
        if s.strip() and not re.fullmatch(r'[|\-: ]+', s) and not any(n <= i <= n + t.count('\n') and t.split('\n')[i - n] == s for _, n, _, t in zapisi): netu += 1
    return netu, ne_podryad


def main():
    ok_vse = []
    istinnik = (REPO / 'kolybel/resheniya.pl').read_text('utf-8')
    with tempfile.TemporaryDirectory() as t:
        vremya = Path(t, 'vremya'); vremya.mkdir()
        koren, koren_s = Path(t, 'koren'), Path(t, 'koren_staryj')
        koren.mkdir(); shutil.copytree(REPO / 'kolybel', koren / 'kolybel')
        est_staryj = staryj_kod(Path(t, 'paket068'))
        if est_staryj:
            koren_s.mkdir(); shutil.copytree(Path(t, 'paket068/kolybel'), koren_s / 'kolybel'); shutil.copy(REPO / 'kolybel/resheniya.pl', koren_s / 'kolybel/resheniya.pl')
        for k in (koren, koren_s):
            if not k.is_dir(): continue
            (k / 'komanda').mkdir(); (k / 'komanda/README.md').write_text('# журнал\n', 'utf-8'); (k / 'ф.md').write_text(SLOVA_V_FAJLE, 'utf-8')
        print(f'код: {REPO} (только чтение)\nпрежний код из пакета 068: {"есть" if est_staryj else "НЕТ - столбец «прежде» пропущен"}')
        print(f'настоящий Пролог (swipl): {"есть" if SWIPL else "НЕТ - сверка с Прологом пропущена"}; node: {"есть" if NODE else "НЕТ - условие resheniya_proverka.cjs не проверялось"}')

        sys.path.insert(0, str(koren / 'kolybel')); import baza as B, iskat as I
        SB = SI = None
        if est_staryj:
            SB = modul('baza_staryj', koren_s / 'kolybel/baza.py'); sohr = sys.modules.get('baza'); sys.modules['baza'] = SB   # прежний iskat делает «import baza»
            try: SI = modul('iskat_staryj', koren_s / 'kolybel/iskat.py')
            finally: sys.modules['baza'] = sohr
        os.chdir(koren)
        nov = lambda *a, **k: zap(B, I.razrezat, *a, **k)
        star = lambda *a, **k: zap(SB, SI.razrezat, *a, **k) if SB else None

        rezhim = ['находка воспроизвелась']      # в части 2 меняется на «держится»

        def itog(nazvanie, zhdali, vyshlo, ok):
            ok_vse.append(ok)
            print(f'{nazvanie}\n    ждали: {zhdali}\n    вышло: {vyshlo}\n    {rezhim[0]}: {"да" if ok else "НЕТ"}')

        def zap_dva(tekst_do, *a, **k):
            """Команда новым кодом и прежним; между ними база возвращается к tekst_do. Потом база - настоящая."""
            B.BAZA.write_text(tekst_do, 'utf-8'); n = nov(*a, **k)
            B.BAZA.write_text(tekst_do, 'utf-8'); s = star(*a, **k); B.BAZA.write_text(istinnik, 'utf-8'); return n, s

        def prolog(tekst):
            """Что видит настоящий Пролог в этом тексте базы: сырой JSON-словарь (resheniya, pro, zovut, utochnyaet)."""
            if not SWIPL: return None
            p, vyh, dr = vremya / 'sluchaj.pl', vremya / 'sluchaj.json', vremya / 'prolog_fakty.pl'
            dr.write_text(PROLOG_FAKTY, 'utf-8'); p.write_text(tekst, 'utf-8'); vyh.exists() and vyh.unlink()
            subprocess.run([SWIPL, '-q', '-g', f"['{dr}'], zapusk('{p}','{vyh}')", '-t', 'halt'], capture_output=True, text=True, env={**os.environ, 'HOME': str(vremya)}, cwd=vremya)
            if not vyh.exists(): return {'oshibka': 'swipl не дал ответа'}
            return json.loads(vyh.read_text('utf-8'))

        def chto_vidit(tekst, imya='ложное'):
            """Решение imya: видит ли его новый Питон, прежний и Пролог."""
            pl = prolog(tekst)
            est = lambda sp: 'видит' if sp else 'не видит'
            return (est([x for x in piton(B, tekst)['resheniya'] if x[0] == imya]),
                    est([x for x in piton(SB, tekst)['resheniya'] if x[0] == imya]) if SB else 'не смотрел',
                    (est([x for x in pl.get('resheniya', []) if x[0] == imya]) if 'oshibka' not in pl else 'ошибка: ' + pl['oshibka'][:80]) if pl else 'не смотрел')

        print('\n=================== ЧАСТЬ 1. НАХОДКИ (важные первыми) ===================')
        FAKT = "% пример: решили(ложное, '2026-01-01', 'суть', 'а', 'б.md').\n"
        lozhnoe = "отказ: уточняет: такого решения в базе нет"

        print('\n=== НАХОДКА 1. От исправления 1 (baza.py:21): одинокий апостроф вне кавычек прячет примечание % от Питона ===')
        print('    строка: return re.sub(r"\'(?:[^\'\\\\]|\\\\.|\'\')*\'|%.*", lambda m: m[0] if m[0][0] == "\'" else \'\', tekst)')
        for otmetka, vstavka in (("1а-1", "/* черновик, don't touch\n*/\n"), ("1а-2", "\"it's a string\".\n")):
            tekst = istinnik.replace('% про: ', vstavka + FAKT + '% про: ', 1); tri = chto_vidit(tekst)
            itog(f'{otmetka}. в настоящую базу перед «% про: » вставлено {vstavka.strip()!r} и строка {FAKT.strip()!r}; кто видит решение «ложное»',
                 'новый Питон, прежний Питон и Пролог - одинаково: не видят', f'новый {tri[0]}; прежний {tri[1]}; Пролог {tri[2]}',
                 tri[0] == 'видит' and tri[1] in ('не видит', 'не смотрел') and tri[2] in ('не видит', 'не смотрел'))
        (koren / 'ф.md').write_text(SLOVA_V_FAJLE, 'utf-8')
        tekst_do = istinnik.replace('% про: ', "/* черновик, don't touch\n*/\n% пример: решили(хлоп, '2026-01-01', 'суть', 'а', 'б.md').\n% про: ", 1)
        n, s = zap_dva(tekst_do, 'хлоп', SLOVA, 'ф.md:1')
        itog('1б. --zapisat хлоп 2026-12-26 «суть» «слова подлиннее, чем надо» ф.md:1 статус   (имя «хлоп» есть только в том примечании)',
             'записано: по Прологу решения «хлоп» нет (прежде: так и было)', f'новый: {kratko(n)}; прежний: {kratko(s)}',
             'уже есть' in n[0] and (s is None or s[0] == 'записано'))
        tekst_do = istinnik.replace('% про: ', "/* черновик, don't touch\n*/\n" + FAKT + '% про: ', 1)
        n, s = zap_dva(tekst_do, 'ссылаюсь', SLOVA, 'ф.md:1', 'уточняет=ложное')
        itog('1в. --zapisat ссылаюсь … ф.md:1 статус уточняет=ложное   («ложное» есть только в том примечании)',
             f'{lozhnoe} (прежде: так и было)', f'новый: {kratko(n)}; прежний: {kratko(s)}',
             n[0] == 'записано' and n[2] == ["novee:('ссылаюсь', 'ложное')"] and (s is None or s[0] == lozhnoe))
        tekst = istinnik.replace('% про: ', "/* черновик\n*/\n" + FAKT + '% про: ', 1); tri = chto_vidit(tekst)
        itog('1г. сосед, то же без апострофа (/* черновик */ + то же примечание)', 'все не видят', f'новый {tri[0]}; прежний {tri[1]}; Пролог {tri[2]}',
             all(x in ('не видит', 'не смотрел') for x in tri))

        print('\n=== НАХОДКА 2. Не от исправлений, та же функция (baza.py:20-21): блочное примечание Пролога /* */ Питон не знает ===')
        print('    строка: """От % до конца строки - примечание, где бы % ни стоял; внутри кавычек % - просто знак."""')
        tekst_do = istinnik.replace('% про: ', "/* решили(старое, '2026-01-01', 'суть', 'а', 'б.md'). */\n% про: ", 1); tri = chto_vidit(tekst_do, 'старое')
        itog('2а. в базу вставлено /* решили(старое, …). */; кто видит решение «старое»', 'все не видят (Пролог читает /* */ как примечание)',
             f'новый {tri[0]}; прежний {tri[1]}; Пролог {tri[2]}', tri[0] == tri[1] == 'видит' and tri[2] in ('не видит', 'не смотрел'))
        n, s = zap_dva(tekst_do, 'старое', SLOVA, 'ф.md:1')
        itog('2б. --zapisat старое …   (имя закомментировано /* */)', 'записано: по Прологу решения «старое» нет',
             f'новый: {kratko(n)}; прежний: {kratko(s)}', 'уже есть' in n[0] and (s is None or 'уже есть' in s[0]))
        n, s = zap_dva(tekst_do, 'новое', SLOVA, 'ф.md:1', 'уточняет=старое')
        itog('2в. --zapisat новое … уточняет=старое   (ссылка на закомментированное)', f'{lozhnoe}',
             f'новый: {kratko(n)}; прежний: {kratko(s)}', n[0] == 'записано' and n[2] == ["novee:('новое', 'старое')"] and (s is None or s[0] == 'записано'))
        tekst = istinnik.replace('% про: ', "/* черновик\n% про: ", 1); pl = prolog(tekst); py = piton(B, tekst); ishod = {k: len(v) for k, v in piton(B, istinnik).items()}
        if pl and 'oshibka' not in pl:
            poteryal = {k: (len(pl[k]), len(py[k])) for k in KLJUCHI}
            itog('2г. в базу вставлено «/* черновик» без закрывающей */ перед «% про: »; сколько фактов видит Пролог и Питон',
                 'одинаково: ' + str(ishod), '; '.join(f'{KLJUCHI[k]}: Пролог {a}, Питон {b}' for k, (a, b) in poteryal.items()),
                 poteryal['pro'][0] == 0 and poteryal['zovut'][0] == 0 and poteryal['utochnyaet'][0] == 0 and all(poteryal[k][1] == ishod[k] for k in KLJUCHI))

        print('\n=== НАХОДКА 3. Не от исправлений (baza.py:86-87): местом решения годится файл вне корня и не .md ===')
        print('    строки: m = re.fullmatch(r\'(.+):(\\d+)\', gde); zamok(m, \'место - файл:строка\')   /   zapis, nomer = zapis_na_stroke(razrezat, m.group(1), int(m.group(2)))')
        snaru = koren.parent / 'snaru.md'; snaru.write_text(SLOVA_V_FAJLE, 'utf-8')
        B.BAZA.write_text(istinnik, 'utf-8'); n = nov('снаружи', SLOVA, '../snaru.md:1'); mesto = B.prochitat(B.BAZA.read_text('utf-8'))['resheniya'].get('снаружи')
        B.BAZA.write_text(istinnik, 'utf-8'); s = star('снаружи', SLOVA, '../snaru.md:1'); B.BAZA.write_text(istinnik, 'utf-8'); snaru.unlink()
        itog('3а. --zapisat снаружи … ../snaru.md:1   (файл лежит выше корня, откуда ищет iskat.py)', 'отказ: место вне корня', f'новый: {n[0]}; в базе место = {mesto[3] if mesto else mesto}',
             n[0] == 'записано' and mesto and mesto[3] == '../snaru.md')
        (koren / 'kod.py').write_text(SLOVA_V_FAJLE, 'utf-8')
        n, s = zap_dva(istinnik, 'в_коде', SLOVA, 'kod.py:1'); (koren / 'kod.py').unlink()
        itog('3б. --zapisat в_коде … kod.py:1   (не .md: в указатель iskat.py попадают только .md)', 'отказ: место - не .md', f'новый: {kratko(n)}', n[0] == 'записано' and n[1] == ['в_коде'])
        (koren / 'podpapka').mkdir(); (koren / 'podpapka/x.md').write_text(SLOVA_V_FAJLE, 'utf-8')
        n, s = zap_dva(istinnik, 'в_подпапке', SLOVA, 'podpapka/x.md:1'); shutil.rmtree(koren / 'podpapka')
        itog('3в. сосед: --zapisat в_подпапке … podpapka/x.md:1   (обычное место внутри корня)', 'записано', f'новый: {kratko(n)}', n[0] == 'записано' and n[1] == ['в_подпапке'])

        if SWIPL and NODE:
            # сам resheniya_proverka.cjs и iskat.py --proverit - через переходник; файлы мест базы - копии из repo/
            for m in sorted(set(re.findall(r"'([^'\n]+\.(?:md|py|pl))'\)", istinnik))):
                if (REPO / m).is_file(): (koren / m).parent.mkdir(parents=True, exist_ok=True); shutil.copy(REPO / m, koren / m)
            shim = Path(t, 'shim'); shim.mkdir(); (shim / 'swipl-web.js').write_text(SHIM_WEB_JS, 'utf-8'); (shim / 'zapros.pl').write_text(SHIM_ZAPROS_PL, 'utf-8')
            snaru = koren.parent / 'snaru.md'; snaru.write_text(SLOVA_V_FAJLE, 'utf-8')
            B.BAZA.write_text(istinnik.replace('% про: ', "решили(снаружи, '2026-12-26', 'суть',\n       'слова подлиннее, чем надо', '../snaru.md').\n\n% про: ", 1), 'utf-8')
            r1 = subprocess.run([sys.executable, '-I', '-B', 'kolybel/iskat.py', '--proverit', str(shim)], cwd=koren, capture_output=True, text=True)
            snaru.unlink()
            r2 = subprocess.run([sys.executable, '-I', '-B', 'kolybel/iskat.py', '--proverit', str(shim)], cwd=koren, capture_output=True, text=True)
            B.BAZA.write_text(istinnik, 'utf-8')
            poslednyaya = lambda r: (r.stdout + r.stderr).strip().split('\n')[-1][:90]
            itog('3г. то же решение в базе (место ../snaru.md), iskat.py --proverit через настоящий Пролог: файл на месте, потом файла нет (чужая машина)',
                 '--proverit замечает место вне корня', f'файл на месте: код {r1.returncode}, «{poslednyaya(r1)}»; файла нет (чужая машина): код {r2.returncode}, «{poslednyaya(r2)}»',
                 r1.returncode == 0 and r2.returncode != 0)

        print('\n=================== ЧАСТЬ 2. Где всё держится: на каждое исправление сама ошибка и сосед ===================')
        print('(«ждали» здесь - как должно быть по правилу, «держится: да» - так и вышло)')
        rezhim[0] = 'держится'
        print('\n--- исправление 1 (baza.py:20-21): примечание % ---')
        n, s = zap_dva(istinnik.replace('% про: ', "\t%% черновик: решили(х, '2026-01-01', 'суть', 'а', 'б.md').\n% про: ", 1), 'х', SLOVA, 'ф.md:1')
        itog('П1а. сама ошибка (находка 2 сверки 068): имя только в примечании с табом и %% --zapisat х …', 'записано (прежде: отказ «уже есть»)', f'новый: {kratko(n)}; прежний: {kratko(s)}',
             n[0] == 'записано' and (s is None or 'уже есть' in s[0]))
        tekst = istinnik.replace('% про: ', "про(зонд1, зона1). % про(зонд2, зона2).\n% про: ", 1); pl = prolog(tekst)
        zondy = lambda d: sorted(tuple(x) for x in d['pro'] if str(x[0]).startswith('зонд'))
        itog('П1б. сама ошибка: про(зонд2, зона2) стоит в примечании в конце строки - фактом быть не должно', "новый: [('зонд1', 'зона1')]; Пролог так же",
             f'новый: {zondy(piton(B, tekst))}; прежний: {zondy(piton(SB, tekst)) if SB else "не смотрел"}; Пролог: {zondy(pl) if pl and "oshibka" not in pl else "не смотрел"}',
             zondy(piton(B, tekst)) == [('зонд1', 'зона1')] and (not pl or 'oshibka' in pl or zondy(pl) == [('зонд1', 'зона1')]))
        tekst = "зовут('100% готов', статус). % зовут(б, в)."
        itog('П1в. сосед: % в кавычках - просто знак, % после факта - примечание', "зовут: [('100% готов', 'статус')]", f'новый: {B.fakty(tekst, "зовут", 2)}; прежний: {SB.fakty(tekst, "зовут", 2) if SB else "не смотрел"}',
             B.fakty(tekst, 'зовут', 2) == [('100% готов', 'статус')])
        pl = prolog(istinnik); py = piton(B, istinnik)
        itog('П1г. сосед: настоящая база читается как Пролог (все четыре вида фактов)', 'одинаково',
             ('Пролог ' + str({k: len(pl[k]) for k in KLJUCHI}) + '; Питон ' + str({k: len(py[k]) for k in KLJUCHI})) if pl and 'oshibka' not in pl else ('ошибка Пролога: ' + pl['oshibka'][:100] if pl else 'не смотрел: нет swipl'),
             bool(pl) and 'oshibka' not in pl and all(sorted(tuple(x) for x in pl[k]) == py[k] for k in KLJUCHI))

        print('\n--- исправление 2 (baza.py:95): пустое лишнее поле ---')
        do = B.BAZA.read_text('utf-8')
        it, kod = komanda(koren, 'пустое', '2026-12-26', 'суть', SLOVA, 'ф.md:1', 'статус', ''); izmenena = B.BAZA.read_text('utf-8') != do
        it_s, kod_s = komanda(koren_s, 'пустое', '2026-12-26', 'суть', SLOVA, 'ф.md:1', 'статус', '') if SB else ('не смотрел', None)
        itog('П2а. сама ошибка: команда --zapisat … статус ""   (пустое лишнее поле)', 'отказ «НЕ ЗАПИСАНО: лишнее поле…», код 1, база не изменилась; прежде: падение ValueError',
             f'теперь: {it} (код {kod}), база изменена: {izmenena}; прежде: {it_s} (код {kod_s})',
             it.startswith('НЕ ЗАПИСАНО: лишнее поле') and kod == 1 and not izmenena and (not SB or it_s.startswith('ValueError')))
        n, s = zap_dva(istinnik, 'без_поля', SLOVA, 'ф.md:1')
        itog('П2б. сосед: лишних полей нет', 'записано', f'новый: {kratko(n)}', n[0] == 'записано' and n[1] == ['без_поля'] and not n[2])
        n, s = zap_dva(istinnik, 'оба', SLOVA, 'ф.md:1', 'уточняет=р26', 'зовут=первое:статус')
        itog('П2в. сосед: оба поля сразу', "записано + novee:('оба', 'р26') + zovut:('первое', 'статус')", f'новый: {kratko(n)}',
             n[0] == 'записано' and n[2] == ["novee:('оба', 'р26')", "zovut:('первое', 'статус')"])
        n, s = zap_dva(istinnik, 'равно', SLOVA, 'ф.md:1', '=')
        itog('П2г. сосед: одно поле «=» без имени', 'отказ «лишнее»', f'новый: {kratko(n)}', n[0].startswith('отказ: лишнее'))

        print('\n--- исправление 3 (iskat.py:55-57): черта ---')
        def cherta(tekst, imya, stroka):
            (koren / 'ф.md').write_text(tekst, 'utf-8'); return zap_dva(istinnik, imya, SLOVA, f'ф.md:{stroka}')
        (koren / 'ф.md').write_text(SLOVA_V_FAJLE, 'utf-8')
        t1 = 'текст\n---\nучитель: «слова подлиннее, чем надо»\n'
        n, s = cherta(t1, 'а', 3)
        itog('П3а. сама ошибка: файл «текст / --- / слова учителя», названа строка слов (3)', 'записано (прежде: отказ)', f'новый: {kratko(n)}; прежний: {kratko(s)}', n[0] == 'записано' and (s is None or s[0].startswith('отказ')))
        n, s = cherta(t1, 'б', 2)
        itog('П3б. сама ошибка, вторая половина: названа сама черта (2)', 'отказ (прежде: записано)', f'новый: {kratko(n)}; прежний: {kratko(s)}', n[0].startswith('отказ') and (s is None or s[0] == 'записано'))
        n, s = cherta('| Р | что |\n|---|---|\n| Р1 | учитель: «слова подлиннее, чем надо» |\n', 'р1', 3)
        itog('П3в. сосед: таблица без отступа, строка Р1 (3)', 'записано', f'новый: {kratko(n)}; прежний: {kratko(s)}', n[0] == 'записано' and n[1] == ['р1'] and (s is None or s[0] == 'записано'))
        n, s = cherta('<!--\n---\nучитель: «слова подлиннее, чем надо»\n-->\n', 'к', 3)
        itog('П3г. сосед: слова вместе с чертой внутри пометки <!-- --> - отказ', 'отказ (прежде: отказ)', f'новый: {kratko(n)}; прежний: {kratko(s)}', n[0].startswith('отказ') and (s is None or s[0].startswith('отказ')))
        n, s = cherta('Заголовок строкой\n---\nучитель: «слова подлиннее, чем надо»\n', 'н', 3)
        itog('П3д. сосед: --- под заголовком-строкой (setext), названы слова (3)', 'записано (прежде: отказ)', f'новый: {kratko(n)}; прежний: {kratko(s)}', n[0] == 'записано' and (s is None or s[0].startswith('отказ')))
        fajly = {p.relative_to(REPO).as_posix(): p.read_text('utf-8', 'replace') for p in sorted(REPO.rglob('*.md')) if not p.relative_to(REPO).as_posix().startswith('.')}
        fajly = {p: x for p, x in fajly.items() if I.nuzhen(p)}
        nov_sp = (0, 0); star_sp = (0, 0); faily = {}
        for put, tekst in sorted(fajly.items()):
            chistyj = B.bez_pometok(tekst); a, b = cherta_strok(I.razrezat, chistyj), cherta_strok(SI.razrezat, chistyj) if SI else (0, 0)
            if a[0] or a[1]: faily[put] = a
            nov_sp = (nov_sp[0] + a[0], nov_sp[1] + a[1]); star_sp = (star_sp[0] + b[0], star_sp[1] + b[1])
        itog(f'П3е. сосед: все {len(fajly)} файлов указателя - каждую строку с текстом замок находит на настоящем номере', 'новый разрез: 0 таких строк, 0 записей со строками не подряд',
             f'новый: не находится {nov_sp[0]}, не подряд {nov_sp[1]}' + (f'; прежний: не находится {star_sp[0]}, не подряд {star_sp[1]}' if SI else '') + (f'; файлы: {faily}' if faily else ''),
             nov_sp == (0, 0))

        print('\n--- исправление 4 (resheniya_proverka.cjs:40): пустая строка - не пробел (само условие, Node) ---')
        if not NODE:
            itog('П4. условие est_v_fajle', 'проверено на Node', 'не смотрел: нет node', True)
        else:
            fakty = vremya / 'fakty.json'
            if SWIPL:
                p, vyh, dr = vremya / 'nastoyashhaya.pl', fakty, vremya / 'prolog_fakty.pl'
                dr.write_text(PROLOG_FAKTY, 'utf-8'); p.write_text(istinnik, 'utf-8'); fakty.exists() and fakty.unlink()
                subprocess.run([SWIPL, '-q', '-g', f"['{dr}'], zapusk('{p}','{vyh}')", '-t', 'halt'], capture_output=True, text=True, env={**os.environ, 'HOME': str(vremya)}, cwd=vremya)
            js = vremya / 'uslovie.js'; js.write_text(USLOVIE_JS, 'utf-8')
            r = subprocess.run([NODE, str(js), str(koren / 'kolybel'), str(PAKET) if PAKET.is_file() else '', str(fakty) if SWIPL else '', str(REPO), str(vremya / 'node')],
                               capture_output=True, text=True)
            print('    ' + (r.stdout + r.stderr).strip().replace('\n', '\n    '))
            sovshalos = re.search(r'сошлось (\d+) из (\d+)', r.stdout)
            itog('П4. условие est_v_fajle на Node: пустая строка, пустая строка из пробелов и табов, один перенос, настоящая база', 'сошлись все',
                 (sovshalos[0] if sovshalos else 'нет итоговой строки') + f', код {r.returncode}', bool(sovshalos) and sovshalos[1] == sovshalos[2] and r.returncode == 0)
        os.chdir(ZDES)
    print(f'\nИТОГ: сошлось {sum(ok_vse)} из {len(ok_vse)}')
    return 0 if all(ok_vse) else 1


if __name__ == '__main__': sys.exit(main())
