"""Ссылки книги «Логика»: файлы, якоря и номера пунктов (В.4, 0.6) должны существовать.
Запуск: python3 -I tools/proverka_ssylok_knigi.py [--html]   (код 1 - есть беды; --html - ещё и страницы)"""
import re
import sys
from pathlib import Path

KNIGA = Path(__file__).resolve().parents[1] / "logika" / "kniga"
NOMER = r"(?<![\w.,−-])((?:[АБВГДЕП]|0)\.\d+)(?![\d%])"


# yakor: заголовок → якорь, как на GitHub, или явный {#...}
def yakor(zagolovok):
    yavnyj = re.search(r"\{#([\w-]+)\}", zagolovok)
    if yavnyj:
        return yavnyj[1]
    chisto = re.sub(r"[^\w\s-]", "", zagolovok.strip().lower())
    return re.sub(r"\s", "-", chisto)


def yakorya(put):
    tekst = put.read_text("utf-8")
    if put.suffix == ".html":
        return set(re.findall(r'id="([^"]+)"', tekst))
    return {yakor(z) for z in re.findall(r"^#+ (.+)$", tekst, re.M)}


# punkty: номера из заголовков «## В.4. …» одной части
def punkty(chast):
    fajly = (KNIGA / chast).glob("*.md")
    return {n for f in fajly for n in re.findall(r"^## ((?:[А-Я]|0)\.\d+)\.", f.read_text("utf-8"), re.M)}


def ssylki(put):
    tekst = put.read_text("utf-8")
    obrazec = r'href="([^"]+)"' if put.suffix == ".html" else r"\]\(([^)\s]+)\)"
    return [(tekst[:m.start()].count("\n") + 1, m[1]) for m in re.finditer(obrazec, tekst)]


def glavnoe():
    bed = vsego = nomerov = 0
    fajly = sorted([*KNIGA.glob("chast-*/*.md"), KNIGA / "zaklyuchenie.md",
                    KNIGA / "dejstvuyushchie-lica.md", *(KNIGA.glob("stranicy/**/*.html") if "--html" in sys.argv else [])])
    for put in fajly:
        for stroka, adres in ssylki(put):
            if re.match(r"https?:|mailto:", adres):
                continue
            vsego += 1
            fajl, _, metka = adres.partition("#")
            cel = (put.parent / fajl).resolve() if fajl else put
            if put.suffix == ".md" and cel.suffix == ".html" and not cel.exists():
                cel = (KNIGA / "stranicy" / fajl).resolve()
            if not cel.exists():
                bed += 1
                print(f"БЕДА нет файла: {put.relative_to(KNIGA)}:{stroka} {adres}")
            elif metka and metka not in yakorya(cel):
                bed += 1
                print(f"БЕДА нет якоря: {put.relative_to(KNIGA)}:{stroka} {adres}")
    p1, p2 = punkty("chast-1-bit"), punkty("chast-2-trit")
    for put in [f for f in fajly if f.suffix == ".md" and f.name != "plan.md"]:
        svoi = p1 if put.parent.name == "chast-1-bit" else p2 if put.parent.name == "chast-2-trit" else p1 | p2
        for stroka, tekst in enumerate(put.read_text("utf-8").split("\n"), 1):
            if tekst.startswith("Источник"):
                continue
            tekst = re.sub(r"`[^`]*`|\d+\.\d{3,}", " ", tekst)
            for n in re.findall(NOMER, tekst):
                nomerov += 1
                if n not in svoi:
                    drugaya = n in (p1 | p2)
                    bed += not drugaya
                    print(f"{'другая часть' if drugaya else 'БЕДА нет пункта'}: {put.relative_to(KNIGA)}:{stroka} {n}: {tekst[max(0, tekst.find(n)-50):tekst.find(n)+30]}")
    print(f"ссылок: {vsego}, номеров пунктов: {nomerov}, бед: {bed}")
    return 1 if bed else 0


if __name__ == "__main__":
    sys.exit(glavnoe())
