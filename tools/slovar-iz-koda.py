"""slovar-iz-koda.py — слова JS-кода «по-фортовски» → кандидаты словаря Форто-Пролога.

Слово — функция с комментарием над ней «// имя: что делает». Состав слова —
слова той же папки и общего кода, имя которых стоит в теле (вызов или передача;
совпадение с именем переменной даёт лишнюю связь — состав надо смотреть глазами). Слой: нижний — ни из чего не собрано;
верхний — собрано и никем не вызывается; иначе средний.

    python3 tools/slovar-iz-koda.py <клон teacher-workpad> <коммит> <папка> [<папка> …]
        --nomer 9158                     первый номер кандидата; без него — первый свободный (наибольший + 1)
        --obshchie lib/slova             папки общего кода: их копии в уроках не дают новых атомов
        --ne-kopii 'папка/файл.js:имя'   копия с тем же именем, но другим действием (омоним)
        --vyhod slovar/0001-realnost/kandidaty   куда писать атомы
        --spisok файл.md                 таблица всех слов (номер, слово, папка, слой, что делает)
        --proba                          ничего не писать, только напечатать таблицу
        --gotovye slovar/0001-realnost/kandidaty --repo <git-клон teacher-workpad>
                                         слово с готовым атомом (то же имя и файл) и тем же телом
                                         в коммите атома — не пишется, в составе берётся старый номер;
                                         тело разошлось — не пишется, в таблице «≠ номер» (решает учитель);
                                         коммита или слова в нём нет — «? номер», тоже не пишется
        --do N                           последний допустимый номер (по умолчанию границы нет: кандидаты
                                         с 9000 и дальше, растут без верхней границы — учитель 29.11 13:26)

Описание берётся из строки над словом: это пересказ автора кода, тело не проверено
(ОЧ-Б7) — поэтому статус «черновик». Запись — по pravila/FORTO-PROLOG-YAZYK.md: «проверено» считается (Р79),
«экспертиза» не пишется, её даёт тип (Р44). В составе — то, что слово вызывает само, а не отдаёт на потом (Р98). Код по-фортовски.
"""
import argparse
import re
import subprocess
import sys
import textwrap
from datetime import date
from pathlib import Path

SLOVO = re.compile(r"^// ?([\w$]+): ?(.+)\n((?://[^\n]*\n)*)function\s+\1\s*\(([^)]*)\)\s*\{\n(.*?)\n\}", re.M | re.S)
ISTOCHNIK = re.compile(r"^источник: \[А\] teacher-workpad@(\w+) (\S+): «// ([\w$]+):", re.M)
SKRIPT = re.compile(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", re.S)
KOMMENTARIJ = re.compile(r"//[^\n]*|/\*.*?\*/", re.S)
PEREBOR = re.compile(r"\.(forEach|map|filter|some|every|reduce|find|findIndex|sort|flatMap)\s*\($")
SKOBKA = re.compile(r"(?:\bfunction\b[^{]*|\([^()]*\)\s*=>\s*|\w+\s*=>\s*)\{|\{|\}")
STRELKA = re.compile(r"(\([^()]*\)|\w+)\s*=>\s*[^;{}\n]*$")
NOMER = re.compile(r"^(\d+)-")
DANNYE = ("tekst.js", "dannye.js", "test.cjs")
DATA = date.today().isoformat()


# fajly_papki: JS-файлы папки с кодом (без файлов данных и тестов)
def fajly_papki(koren, papka):
    put = Path(koren) / papka
    fajly = sorted(f for f in put.glob("*.js") if f.name not in DANNYE)
    return fajly


# slova_fajla: слова одного файла — имя, что делает, параметры, тело
def slova_fajla(koren, fajl):
    tekst = fajl.read_text(encoding="utf-8")
    otn = str(fajl.relative_to(koren))
    spisok = [{"imya": m.group(1), "chto": m.group(2).strip(), "param": m.group(4).strip(),
               "telo": m.group(5), "fajl": otn, "papka": str(Path(otn).parent)} for m in SLOVO.finditer(tekst)]
    return spisok


# vse_slova: слова всех папок по порядку
def vse_slova(koren, papki):
    spisok = []
    for papka in papki:
        for fajl in fajly_papki(koren, papka):
            spisok.extend(slova_fajla(koren, fajl))
    return spisok


# otkrytye: что открыто перед этим местом — «б» блок, «с» функция внутри map/forEach (сразу), «п» функция на потом
def otkrytye(do):
    stek = []
    for m in SKOBKA.finditer(do):
        if m.group(0) == "}":
            stek = stek[:-1]
        elif m.group(0) == "{":
            stek.append("б")
        else:
            stek.append("с" if PEREBOR.search(do[:m.start()].rstrip()) else "п")
    return stek


# strelka_na_potom: перед местом открыта короткая стрелка => без скобок, и она не внутри map/forEach
def strelka_na_potom(do):
    m = STRELKA.search(do)
    return m is not None and PEREBOR.search(do[:m.start()].rstrip()) is None


# zovyot_zdes: в этом месте слово вызвано самим телом, а не отдано кнопке, таймеру или другому слову (Р98)
def zovyot_zdes(telo, m):
    do = telo[:m.start()]
    vyzov = telo[m.end():].lstrip().startswith("(") or PEREBOR.search(do.rstrip()) is not None
    return vyzov and "п" not in otkrytye(do) and not strelka_na_potom(do)


# upominaet: тело само вызывает слово (не ключ, не свойство, не «на потом»)
def upominaet(imya, telo):
    shablon = r"(?<![\w.$'\"])" + re.escape(imya) + r"(?![\w$'\"])(?!\s*:)"
    chistoe = KOMMENTARIJ.sub("", telo)
    return any(zovyot_zdes(chistoe, m) for m in re.finditer(shablon, chistoe))


# vyzyvaet: имена слов своей папки и общего кода, которые упомянуты в теле
def vyzyvaet(slovo, imena_papki):
    est = [i for i in sorted(imena_papki) if i != slovo["imya"] and upominaet(i, slovo["telo"])]
    return est


# kopiya_obshchego: слово урока — копия слова общего кода (то же имя, не объявлено омонимом)
def kopiya_obshchego(slovo, obshchie_imena, ne_kopii, obshchie_papki):
    svoe = slovo["papka"] in obshchie_papki
    omonim = slovo["fajl"] + ":" + slovo["imya"] in ne_kopii
    return not svoe and not omonim and slovo["imya"] in obshchie_imena


# razdelit: атомы (свои слова) и копии общих слов
def razdelit(slova, obshchie_papki, ne_kopii):
    obshchie_imena = {s["imya"] for s in slova if s["papka"] in obshchie_papki}
    atomy = [s for s in slova if not kopiya_obshchego(s, obshchie_imena, ne_kopii, obshchie_papki)]
    kopii = [s for s in slova if kopiya_obshchego(s, obshchie_imena, ne_kopii, obshchie_papki)]
    return atomy, kopii


# slug: имя для id — латиница строчными через дефис
def slug(tekst):
    s = re.sub(r"([a-z])([A-Z])", r"\1-\2", tekst)
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s


# imya_uroka: короткое имя папки для id (последняя часть пути без номера урока)
def imya_uroka(papka):
    chast = Path(papka).name
    return slug(re.sub(r"^[a-z]+-\d+-", "", chast))


# nomer_fajla: номер атома — все цифры в начале имени файла (9529, 10001); не атом — None
def nomer_fajla(fajl):
    m = NOMER.match(Path(fajl).name)
    return int(m.group(1)) if m else None


# fajly_atomov: файлы атомов папки (имя начинается с номера)
def fajly_atomov(papka):
    return sorted(f for f in Path(papka).glob("[0-9]*-*.md") if nomer_fajla(f) is not None)


# koren_slovarya: папка slovar/, в которой лежит папка выхода; нет такой — сама папка выхода
def koren_slovarya(papka):
    put = Path(papka).resolve()
    vyshe = [p for p in [put, *put.parents] if p.name == "slovar"]
    return vyshe[0] if vyshe else put


# nomera_slovarya: номера всех миров — счётчик один на вселенную (учитель 26.12: 10391–10400 вышли дважды)
def nomera_slovarya(papka):
    nomera = {nomer_fajla(f) for f in koren_slovarya(papka).rglob("[0-9]*-*.md")}
    return nomera - {None}


# pervyj_svobodnyj: наибольший номер словаря плюс 1, но не меньше 9000 (кандидаты — с 9000)
def pervyj_svobodnyj(papka):
    return max(nomera_slovarya(papka) | {8999}) + 1


# istochnik_atoma: номер, коммит, файл и имя слова из строки «источник» атома (не код — None)
def istochnik_atoma(fajl):
    m = ISTOCHNIK.search(fajl.read_text(encoding="utf-8"))
    return {"nomer": nomer_fajla(fajl), "kommit": m.group(1), "fajl": m.group(2), "imya": m.group(3)} if m else None


# zamenen: атом заменён другим или удалён из кода (последняя запись истории «заменено N», «удалено из кода» — Р90)
def zamenen(fajl):
    zapisi = re.findall(r"^- \d{4}-\d\d-\d\d \| [^|]+ \| (.*)$", fajl.read_text(encoding="utf-8"), re.M)
    return bool(zapisi) and re.match(r"заменено \d+|удалено из кода", zapisi[-1]) is not None


# gotovye_atomy: действующие атомы-коды папки словаря, у которых источник распознан
def gotovye_atomy(papka):
    vse = [istochnik_atoma(f) for f in fajly_atomov(papka) if not zamenen(f)]
    return [a for a in vse if a]


# klyuch_fajla: файл так, как его видит разбор: встроенный JS страницы X.html — html-X.js
def klyuch_fajla(fajl):
    put = Path(fajl)
    return str(put.with_name("html-" + put.stem + ".js")) if put.suffix == ".html" else fajl


# fajl_istochnika: файл, который есть в репозитории: временный html-X.js (vynut.py) — это страница X.html
def fajl_istochnika(fajl):
    put = Path(fajl)
    return str(put.with_name(put.stem[5:] + ".html")) if put.name.startswith("html-") and put.suffix == ".js" else fajl


# tekst_v_kommite: код файла в коммите (git show); у страницы — только встроенный JS, как vynut.py
def tekst_v_kommite(repo, kommit, fajl):
    r = subprocess.run(["git", "-C", repo, "show", kommit + ":" + fajl], capture_output=True, text=True)
    if r.returncode:
        return None
    kod = r.stdout if not fajl.endswith(".html") else "\n".join(textwrap.dedent(x) for x in SKRIPT.findall(r.stdout) if x.strip())
    return kod


# bez_probelov: тело без комментариев и пробелов — так сравниваются варианты тела
def bez_probelov(telo):
    return re.sub(r"\s+", "", re.sub(r"//[^\n]*", "", telo))


# staroe_telo: тело слова в коммите готового атома (файла или слова нет — None)
def staroe_telo(repo, atom):
    kod = tekst_v_kommite(repo, atom["kommit"], atom["fajl"]) or ""
    tela = [m.group(5) for m in SLOVO.finditer(kod) if m.group(1) == atom["imya"]]
    return tela[0] if tela else None


# najti_gotovyj: готовый атом слова — то же имя и файл; иначе единственный с тем же именем в папке
def najti_gotovyj(slovo, gotovye):
    po_fajlu = [g for g in gotovye if g["imya"] == slovo["imya"] and klyuch_fajla(g["fajl"]) == slovo["fajl"]]
    po_papke = [g for g in gotovye if g["imya"] == slovo["imya"] and str(Path(g["fajl"]).parent) == slovo["papka"]]
    return po_fajlu[-1] if po_fajlu else (po_papke[0] if len(po_papke) == 1 else None)


# sverit: у слова с готовым атомом — «gotov» (тело то же) или «razoshlos» (тело другое или его нет в коммите атома)
def sverit(atomy, gotovye, repo):
    for s in atomy:
        g = najti_gotovyj(s, gotovye)
        if g:
            staroe = staroe_telo(repo, g)
            s["gotov" if staroe is not None and bez_probelov(staroe) == bez_probelov(s["telo"]) else "razoshlos"] = g["nomer"]
            s["bez_tela"] = staroe is None
    return atomy


# novye: слова без готового атома — только они получают номера и пишутся
def novye(atomy):
    return [a for a in atomy if "gotov" not in a and "razoshlos" not in a]


# staryj_nomer: слову с готовым атомом — номер этого атома (для состава)
def staryj_nomer(atomy):
    for a in atomy:
        if "gotov" in a or "razoshlos" in a:
            a["nomer"] = a.get("gotov", a.get("razoshlos"))
    return atomy


# pronumerovat:номер и id каждому атому; ключ — (папка, файл, имя)
def pronumerovat(atomy, nachalo):
    for i, s in enumerate(atomy):
        s["nomer"] = nachalo + i
        s["id"] = "%d-%s-%s" % (s["nomer"], slug(s["imya"]), imya_uroka(s["papka"]))
    return atomy


# najti_nomer: номер слова имени imya для вызова из папки papka (своя папка, иначе общий код)
def najti_nomer(imya, papka, atomy, obshchie_papki):
    svoi = [a["nomer"] for a in atomy if a["imya"] == imya and a["papka"] == papka]
    obshchie = [a["nomer"] for a in atomy if a["imya"] == imya and a["papka"] in obshchie_papki]
    vse = svoi + obshchie
    return vse[0] if vse else None


# sostavit: состав и слой каждого атома
def sostavit(atomy, obshchie_papki):
    imena = {}
    for a in atomy + []:
        imena.setdefault(a["papka"], set()).add(a["imya"])
    obshchie = set().union(*[imena.get(p, set()) for p in obshchie_papki]) if obshchie_papki else set()
    for a in atomy:
        nomera = [najti_nomer(i, a["papka"], atomy, obshchie_papki) for i in vyzyvaet(a, imena[a["papka"]] | obshchie)]
        a["sostav"] = sorted({n for n in nomera if n and n != a["nomer"]})
    vyzvannye = {n for a in atomy for n in a["sostav"]}
    for a in atomy:
        a["sloj"] = "нижний" if not a["sostav"] else ("верхний" if a["nomer"] not in vyzvannye else "средний")
    return atomy


# kopii_atoma: строки истории о копиях общего слова в уроках
def kopii_atoma(atom, kopii):
    stroki = ["- %s | Claude | копия в %s — старая, перевести на lib при правке урока" % (DATA, k["fajl"])
              for k in kopii if k["imya"] == atom["imya"]]
    return stroki


# atom_tekstom: файл атома-кандидата в формате словаря
def atom_tekstom(a, kommit, kopii):
    vyhod = "значение" if re.search(r"\breturn\b", a["telo"]) else "—"
    stroki = ["```атом", "id: " + a["id"], "тип: код",
              "тема: код, слой %s, %s" % (a["sloj"], a["papka"]),
              "описание: " + a["chto"], "назначение: —",
              "вход: " + (a["param"] or "нет"), "выход: " + vyhod, "изменяет: —",
              "истинность: —",
              "источник: [А] teacher-workpad@%s %s: «// %s: %s»" % (kommit, fajl_istochnika(a["fajl"]), a["imya"], a["chto"]),
              "лицензия: неизвестно", "статус: черновик | %s | Claude" % DATA, "версия: %s | Claude" % DATA,
              "автор: Claude по заданию учителя",
              "состав: " + (", ".join(str(n) for n in a["sostav"]) or "нет"), "история:",
              "- %s | Claude | создан кандидатом программой tools/slovar-iz-koda.py; описание — строка над словом, тело не проверялось" % DATA]
    stroki += kopii_atoma(a, kopii) + ["```", ""]
    return "\n".join(stroki)


# metka_nomera: номер в таблице: новый — как есть, готовый — «= N», тело другое — «≠ N», тела в коммите атома нет — «? N»
def metka_nomera(a):
    znak = "?" if a.get("bez_tela") else "≠"
    return "= %d" % a["gotov"] if "gotov" in a else ("%s %d" % (znak, a["razoshlos"]) if "razoshlos" in a else str(a["nomer"]))


# tablica: Markdown-таблица всех атомов
def tablica(atomy, kopii):
    stroki = ["| № | слово | папка | слой | состав | что делает |", "|---|---|---|---|---|---|"]
    stroki += ["| %s | `%s` | %s | %s | %s | %s |" % (metka_nomera(a), a["imya"], a["papka"], a["sloj"],
               ", ".join(map(str, a["sostav"])) or "—", a["chto"].replace("|", "/")) for a in atomy]
    stroki += ["", "Копии общих слов в уроках (атомов не дают): %d — %s" % (len(kopii), ", ".join(sorted({k["fajl"] + ":" + k["imya"] for k in kopii})))]
    return "\n".join(stroki) + "\n"


# zapisat: атомы в папку выхода и таблица в файл списка
def zapisat(atomy, kopii, arg):
    papka = Path(arg.vyhod)
    for a in novye(atomy):
        (papka / (a["id"] + ".md")).write_text(atom_tekstom(a, arg.kommit, kopii), encoding="utf-8")
    if arg.spisok:
        Path(arg.spisok).write_text(tablica(atomy, kopii), encoding="utf-8")
    return len(novye(atomy))


# zanyato: номера, уже занятые в любом мире словаря (защита от повторной выдачи)
def zanyato(papka, atomy):
    return sorted(nomera_slovarya(papka) & {a["nomer"] for a in atomy})


# razbor: аргументы командной строки
def razbor():
    r = argparse.ArgumentParser(description="слова JS-кода → кандидаты словаря")
    r.add_argument("koren"); r.add_argument("kommit"); r.add_argument("papki", nargs="+")
    r.add_argument("--nomer", type=int)
    r.add_argument("--obshchie", action="append", default=[])
    r.add_argument("--ne-kopii", action="append", default=[], dest="ne_kopii")
    r.add_argument("--vyhod", default="slovar/0001-realnost/kandidaty")
    r.add_argument("--spisok"); r.add_argument("--proba", action="store_true")
    r.add_argument("--gotovye"); r.add_argument("--repo"); r.add_argument("--do", type=int)
    return r.parse_args()


# glavnoe: разобрать, пронумеровать, проверить номера, записать
def glavnoe():
    arg = razbor()
    slova = vse_slova(arg.koren, arg.obshchie + arg.papki)
    atomy, kopii = razdelit(slova, set(arg.obshchie), set(arg.ne_kopii))
    if arg.gotovye:
        atomy = staryj_nomer(sverit(atomy, gotovye_atomy(arg.gotovye), arg.repo or arg.koren))
    pronumerovat(novye(atomy), arg.nomer or pervyj_svobodnyj(arg.vyhod))
    atomy = sostavit(atomy, set(arg.obshchie))
    zanyatye = zanyato(arg.vyhod, novye(atomy))
    lishnie = [a["nomer"] for a in novye(atomy) if arg.do and a["nomer"] > arg.do]
    kod = 1 if zanyatye or lishnie else 0
    print("новых: %d, готовых (то же тело): %d, разошлось с готовым: %d" % (len(novye(atomy)),
          sum("gotov" in a for a in atomy), sum("razoshlos" in a for a in atomy)), file=sys.stderr)
    if zanyatye:
        print("номера заняты:", zanyatye[:10], file=sys.stderr)
    if lishnie:
        print("за пределом диапазона (--do %d): %d номеров, с %d" % (arg.do, len(lishnie), lishnie[0]), file=sys.stderr)
    if arg.proba:
        print(tablica(atomy, kopii))
    elif kod:
        print("ничего не записано", file=sys.stderr)
    else:
        print("записано атомов:", zapisat(atomy, kopii, arg), "копий:", len(kopii))
    return kod


if __name__ == "__main__":
    sys.exit(glavnoe())
