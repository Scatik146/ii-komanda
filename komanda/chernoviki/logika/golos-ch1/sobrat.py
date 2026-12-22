"""Смягчение голоса «Логики» ч. 1: список правок и их проверка.
  python3 -I sobrat.py          проверить правки, собрать spisok.md (logika/ не меняется)
  python3 -I sobrat.py vnesti   то же и внести в logika/kniga/chast-1-bit (только после «согласен»)
Правки, от которых учитель отказался, - номерами: vnesti --krome 3,17"""
import re
import sys
from collections import Counter
from pathlib import Path

ZDES = Path(__file__).resolve().parent
KNIGA = ZDES.parents[3] / "logika" / "kniga" / "chast-1-bit"


# chitat_pravki: pravki.txt → список (номер, файл, было, стало)
def chitat_pravki():
    spisok, fajl = [], ""
    obrazec = r"^@(\S+)$|^<<<\n(.*?)\n===\n(.*?)\n>>>$"
    for n in re.finditer(obrazec, (ZDES / "pravki.txt").read_text("utf-8"), re.M | re.S):
        if n[1]:
            fajl = n[1]
        else:
            spisok.append((len(spisok) + 1, fajl, n[2], n[3]))
    return spisok


# opis: что правка голоса менять не вправе
def opis(tekst):
    stroki = tekst.split("\n")
    return {
        "таблицы": [s for s in stroki if s.startswith("|")],
        "заголовки": [s for s in stroki if s.startswith("#")],
        "источники": [s for s in stroki if s.startswith("Источник")],
        "ссылки": re.findall(r"\]\([^)]*\)", tekst),
        "блоки": re.findall(r"^```.*?^```", tekst, re.M | re.S),
        "жирное": Counter(re.findall(r"\*\*(.+?)\*\*", tekst)),
        "числа": Counter(re.findall(r"\d+", tekst)),
        "знаки": Counter(re.findall(r"[¬∧∨→⊕≡↓|&=<>≤≥≠∈∩⊆+·★]", tekst)),
    }


def glavnoe(slova):
    krome = set()
    if "--krome" in slova:
        krome = {int(x) for x in slova[slova.index("--krome") + 1].split(",")}
    pravki, bed, novye = chitat_pravki(), 0, {}
    for nomer, fajl, bylo, stalo in pravki:
        tekst = novye.setdefault(fajl, (KNIGA / fajl).read_text("utf-8"))
        if tekst.count(bylo) != 1:
            print(f"БЕДА {nomer} {fajl}: найдено {tekst.count(bylo)} раз: {bylo[:60]}")
            bed += 1
        elif nomer not in krome:
            novye[fajl] = tekst.replace(bylo, stalo)
    for fajl, tekst in novye.items():
        do, posle = opis((KNIGA / fajl).read_text("utf-8")), opis(tekst)
        for chto in do:
            if do[chto] != posle[chto]:
                bed += 1
                raznica = ""
                if isinstance(do[chto], Counter):
                    raznica = f"ушло {dict(do[chto] - posle[chto])}, пришло {dict(posle[chto] - do[chto])}"
                print(f"БЕДА {fajl}, {chto}: {raznica}")
        print(fajl, "правок:", sum(p[1] == fajl for p in pravki))
    if "—" in "".join(p[3] for p in pravki):
        print("БЕДА: длинное тире")
        bed += 1
    if not bed and "vnesti" in slova:
        for fajl, tekst in novye.items():
            (KNIGA / fajl).write_text(tekst, "utf-8")
        print("внесено в", KNIGA)
    elif not bed:
        chasti, fajl_byl = [(ZDES / "shapka.md").read_text("utf-8")], ""
        for nomer, fajl, bylo, stalo in pravki:
            if fajl != fajl_byl:
                chasti.append(f"\n## {fajl}\n")
                fajl_byl = fajl
            cit = lambda t: "\n".join("> " + s if s else ">" for s in t.split("\n"))
            chasti.append(f"\n### {nomer}\n\nСейчас:\n\n{cit(bylo)}\n\nПредлагаю:\n\n{cit(stalo)}\n")
        (ZDES / "spisok.md").write_text("".join(chasti), "utf-8")
    print("правок:", len(pravki), "бед:", bed)
    return 1 if bed else 0


if __name__ == "__main__":
    sys.exit(glavnoe(sys.argv[1:]))
