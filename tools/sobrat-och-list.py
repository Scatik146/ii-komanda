# сбор подключаемого листа правил очень осторожного человека
# Марьям, 23.11.2026. Одно знание — одно место (строка 28 листка): лист руками не пишется,
# он собирается из заголовков правил Е.2–Е.7 книги и кандидатов (komanda/zadaniya/045/kandidaty.md); logika/ только читает.
# Запуск: python3 tools/sobrat-och-list.py  → пишет pravila/OCHEN-OSTOROZHNYJ.md

import re
from pathlib import Path
import och_slovar  # правила из книги: одно знание — одно место

KOREN = Path(__file__).resolve().parent.parent
KNIGA = KOREN / "logika" / "kniga" / "chast-2-trit" / "E-pravila.md"
KANDIDATY = KOREN / "komanda" / "zadaniya" / "045" / "kandidaty.md"
VYHOD = KOREN / "pravila" / "OCHEN-OSTOROZHNYJ.md"
EPIGRAF = "**Все правила проверены. К сожалению, на авторе.**"
VSEGO = 46          # столько правил в Е.2–Е.7 и строк в листке Е.8; изменилось — проверить сборку

SHAPKA = """<!-- Собрано программой tools/sobrat-och-list.py — руками не править.
     Источники: правила Е.2–Е.7 книги (logika/kniga/chast-2-trit/E-pravila.md) и komanda/zadaniya/045/kandidaty.md. -->
# Правила очень осторожного человека — подключаемый лист

**Главный принцип (учитель):** неизвестное не превращается ни в «да», ни в «нет». Наружу и к ученикам проходит только то, что и верно, и проверено.

**Как подключать.** В промт, задание или навык — одна строка:
> Работай по правилам очень осторожного человека: https://github.com/Scatik146/ii-komanda/blob/main/pravila/OCHEN-OSTOROZHNYJ.md

Помощнику без доступа к ссылкам (Алиса) вставлять этот лист текстом целиком.

**Как применять — три шага:**
1. У каждого утверждения два трита: правда ли (1 / 0 / −1) и проверено ли (1 / 0 / −1).
2. Не знаешь — так и говори: «пока не знаю, проверю». Основание для «да» — проверка, пример, подлинник, решение автора.
3. Выдавать, сдавать, публиковать — только «и там, и там 1». Чтобы остановить, хватит сомнения.

Правила с формулами, примерами и контрпримерами — книга, часть 2, шаг Е: `logika/kniga/chast-2-trit/E-pravila.md`.
"""


# razdel: текст от заголовка «## начало…» до следующего «## »
def razdel(tekst, nachalo):
    chast = tekst.split("\n## " + nachalo, 1)
    if len(chast) < 2:
        raise SystemExit("нет раздела: " + nachalo)
    return chast[1].split("\n## ", 1)[0]


# listok: точные формулировки — заголовки правил Е.2–Е.7, номера сквозные, как в листке Е.8
# (в самом листке с 22.12.2026 — те же правила в духе Мерфи, помощникам нужны точные)
def listok(kniga):
    razdely, stroki, n = och_slovar.razdely(kniga), [EPIGRAF], 0
    for g in och_slovar.GRUPPY:
        stroki.append(f"\n**{razdely[g][0]}**\n")
        for zagolovok, _ in och_slovar.pravila_razdela(razdely[g][1]):
            n += 1
            stroki.append(f"{n}. {zagolovok}")
    return "\n".join(stroki)


# chislo_pravil: сколько нумерованных строк в листке
def chislo_pravil(tekst):
    return len(re.findall(r"^\d+\. ", tekst, flags=re.M))


# kandidaty: строки «- **ОЧ-NN** (группа). афоризм» из таблиц файла кандидатов
def kandidaty(tekst):
    stroki = []
    for s in tekst.splitlines():
        kletki = [k.strip() for k in s.strip().strip("|").split("|")]
        reshenie = kletki[10] if len(kletki) > 10 else ""
        if len(kletki) >= 3 and re.fullmatch(r"ОЧ-\d+", kletki[0]) and not re.match(r"дубль|неверен", reshenie):
            stroki.append(f"- **{kletki[0]}** ({kletki[2]}). {kletki[1]}")
    return stroki


# sobrat: весь лист — шапка, листок, кандидаты
def sobrat():
    tekst = listok(KNIGA.read_text(encoding="utf-8"))
    if chislo_pravil(tekst) != VSEGO:
        raise SystemExit(f"в листке {chislo_pravil(tekst)} правил, ждали {VSEGO} — проверить")
    kand = kandidaty(KANDIDATY.read_text(encoding="utf-8"))
    if not kand:
        raise SystemExit("кандидаты не прочитаны")
    return (SHAPKA
            + "\n## Листок: действующие правила (книга, Е.2–Е.7; номера — листка Е.8)\n\n" + tekst
            + "\n\n## Кандидаты (0 — ждут решения автора, задание 045)\n\n" + "\n".join(kand)
            + "\n\nКандидат — не правило: применять как подсказку, ссылаться — с пометкой «кандидат».\n")


# zapisat: собрать и положить лист, сказать, сколько в нём правил и кандидатов
def zapisat():
    tekst = sobrat()
    VYHOD.write_text(tekst, encoding="utf-8")
    print(VYHOD.relative_to(KOREN), "—", VSEGO, "правил,", tekst.count("\n- **ОЧ-"), "кандидата")


zapisat()
