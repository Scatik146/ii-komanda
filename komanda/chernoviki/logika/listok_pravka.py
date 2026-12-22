"""Правка строки листка Е.8: книга (листок и эпиграф над правилом в Е.2-Е.7), таблица для вычитки и словарь ОЧ разом.
Запуск из корня ii-komanda: python3 komanda/chernoviki/logika/listok_pravka.py 4 "новая строка" [5 "…"]"""
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, "tools")
import och_slovar as o  # noqa: E402

TABLICA = Path("komanda/chernoviki/logika/listok-merfi.md")


def vnesti(kniga, nomer, stroka):
    nachalo, listok = kniga.split("\n## Е.8. ", 1)
    listok, skolko = re.subn(rf"^{nomer}\. .+$", lambda m: f"{nomer}. {stroka}", listok, flags=re.M)
    if skolko != 1:
        raise SystemExit(f"строка {nomer}: найдено {skolko}")
    return nachalo + "\n## Е.8. " + listok


def tablica(kniga):
    r = o.razdely(kniga)
    stroki, n = o.listok(r["Е.8"][1]), 0
    t = ["# Листок Е.8: таблица для вычитки", "",
         "Справа - то, что сейчас стоит в книге, в листке Е.8. Слева - точное правило из Е.2-Е.7. Правки - по номерам."]
    for g in o.GRUPPY:
        t += ["", f"## {r[g][0]}", "", "| № | Точное правило (Е.2-Е.7) | Строка листка сейчас |", "|---|---|---|"]
        for pravilo, _ in o.pravila_razdela(r[g][1]):
            n += 1
            t.append(f"| {n} | {pravilo} | {stroki[n]} |")
    return "\n".join(t) + "\n"


# snyat_epigrafy: убрать прежние эпиграфы - только слово в слово строки листка
def snyat_epigrafy(kniga):
    for stroka in o.listok(o.razdely(kniga)["Е.8"][1]).values():
        kniga = kniga.replace(f"\n> {stroka}\n\n**Правило ", "\n**Правило ")
    return kniga


# epigrafy: над каждым «**Правило N. …**» в Е.2-Е.7 - строка листка цитатой
def epigrafy(kniga):
    stroki, n = o.listok(o.razdely(kniga)["Е.8"][1]), 0

    def odin(m):
        nonlocal n
        n += 1
        return f"> {stroki[n]}\n\n{m[0]}"

    nachalo, konec = kniga.split("\n## Е.8. ", 1)
    nachalo = re.sub(r"^\*\*Правило \d+\. .+\*\*$", odin, nachalo, flags=re.M)
    if n != 46:
        raise SystemExit(f"правил {n}, ждали 46")
    return nachalo + "\n## Е.8. " + konec


kniga = snyat_epigrafy(o.KNIGA.read_text("utf-8"))
for nomer, stroka in zip(sys.argv[1::2], sys.argv[2::2]):
    kniga = vnesti(kniga, int(nomer), stroka)
kniga = epigrafy(kniga)
o.KNIGA.write_text(kniga, "utf-8")
TABLICA.write_text(tablica(kniga), "utf-8")
for komanda in ("tools/och_slovar.py", "logika/kniga/proverka_E8.py"):
    subprocess.run([sys.executable, komanda], check=True)
