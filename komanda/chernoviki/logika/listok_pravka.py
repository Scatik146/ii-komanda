"""Правка строки листка Е.8: книга, таблица для вычитки и словарь ОЧ разом.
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


kniga = o.KNIGA.read_text("utf-8")
for nomer, stroka in zip(sys.argv[1::2], sys.argv[2::2]):
    kniga = vnesti(kniga, int(nomer), stroka)
o.KNIGA.write_text(kniga, "utf-8")
TABLICA.write_text(tablica(kniga), "utf-8")
for komanda in ("tools/och_slovar.py", "logika/kniga/proverka_E8.py"):
    subprocess.run([sys.executable, komanda], check=True)
