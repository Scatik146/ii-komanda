# Задание 071: проверь исправления замка на отправку и базы решений

Ты проверяющий. Код, исправления и пробы писала Марьям (Claude). Правило команды: автор и проверяющий - разные. Всё нужное лежит в этом файле: сначала правки (diff), потом файлы целиком. Код не переписывай: нужны находки, исправляет автор кода.

## Что это

`tools/otpravit.py` - одна команда вместо `git commit` и `git push`. Она берёт свежее с GitHub, кладёт сверху мои правки, ищет личное и ключи, запускает проверки, отправляет и сверяет коммит с GitHub. Репозиторий `ii-komanda` открытый, `memory_maryam_ai` - приватный. Дорогие ошибки: потерять чужую правку, отправить личное или ключ, напечатать их, соврать «отправлено» или «не отправлено».

`kolybel/baza.py` - Питон читает факты Пролога из `resheniya.pl` и дописывает новые решения.

Первый проверяющий (GLM) нашёл в них ошибки. Ниже - исправления, их ещё никто чужой не смотрел.

## Часть 1. Исправления `otpravit.py`

1. Стоп «настоящий спор» не печатает спорных строк, только имя файла и команду `git diff`.
2. Стоп «время впереди часов» печатает только дату и время, а не всю запись.
3. Сбой при обновлении копии после удавшейся отправки - код 0 и «Отправлено», а не «Ничего не отправлено».
4. Новый файл - всякий, которого нет в последнем коммите, даже после `git add`. Не назван в команде - стоп.
5. Время в начале строки журнала видно и через запятую, «≈», неразрывный пробел, жирным.
6. Имя в команде можно дать как `./a.txt` или полным путём.
7. Пометка `доступ: приватное` ловится и в пункте списка, и в цитате, и жирная.
8. Новые виды ключей: Google, AWS, Telegram.
9. У пункта `1. ` в приватном файле номер не мешает узнать копию.
10. Оба дописали журнал, у которого нет перевода строки в конце, - остаются обе строки.

## Часть 2. Исправления `baza.py`

1. Примечания Пролога: `%` до конца строки и `/* */`; незакрытое `/*` - до конца файла. Внутри `'...'` и `"..."` это просто знаки.
2. Место решения - только `.md` внутри репозитория: путь от корня, без `./` и `..`, не ссылка наружу.

## Вопросы

- **А.** Закрывает ли каждое исправление свою ошибку? Ответь по каждому номеру: да, нет или не знаю.
- **Б.** Что исправление сломало: где раньше было верно, а теперь ложный стоп, пропуск или падение?
- **В.** Остался ли путь, где `otpravit.py` печатает личную строку или ключ? Пройди все места, где собирается текст для человека, и слова ошибок git тоже.
- **Г.** Может ли он сказать «Ничего не отправлено», когда на GitHub уже ушло, или «Отправлено», когда не ушло?
- **Д.** Какую поломку исправленных мест не увидит ни одна проба? Дай замену: было - стало.

**Уже знаем, не пиши:** имена учеников не ловятся; личное, пересказанное другими словами, разорванное переводом строки или вписанное в `.py`; виды ключей, которых нет в списке; время, записанное назад; на настоящем GitHub замок ещё не отправлял.

## Как отвечать

Начни с одной строки: «Принять», «Принять после исправлений» или «Не принимать». Потом каждая находка отдельно, важные первыми: строка кода дословно; точный вход; что ждём и что выйдет; дорого или дёшево; уверенность 1 (проследил по коду до конца или запустил) или 0 (подозреваю). Запускал - вставь вывод как есть, не запускал - так и напиши. Не нашёл - «не нашёл» и что именно смотрел. Не придумывай находки ради числа, о стиле не пиши. Выдуманные ключи и телефоны целиком не пиши: первые 4 знака и многоточие.

---

## Правки: было и стало

~~~~diff
diff --git a/kolybel/baza.py b/kolybel/baza.py
index 19f8a20..1db149c 100644
--- a/kolybel/baza.py
+++ b/kolybel/baza.py
@@ -17,8 +17,8 @@ def golyj(a):
     return re.sub(r"\\(.)|''", lambda m: ZNAKI.get(m[1], m[1]) if m[1] else "'", a[1:-1], flags=re.S)
 
 def bez_primechanij(tekst):
-    """От % до конца строки - примечание, где бы % ни стоял; внутри кавычек % - просто знак."""
-    return re.sub(r"'(?:[^'\\]|\\.|'')*'|%.*", lambda m: m[0] if m[0][0] == "'" else '', tekst)
+    """Примечания Пролога: от % до конца строки и /* ... */ (незакрытое - до конца файла). Внутри кавычек, '...' и "...", это просто знаки."""
+    return re.sub(r"""'(?:[^'\\]|\\.|'')*'|"(?:[^"\\]|\\.|"")*"|/\*(?s:.*?)(?:\*/|\Z)|%.*""", lambda m: m[0] if m[0][0] in "'\"" else ' ', tekst)
 
 def fakty(tekst, imya, n):
     """fakty(текст, 'про', 2) -> [(решение, тема)]. Берёт только факты: у правил аргументы с большой буквы."""
@@ -64,6 +64,12 @@ def slova_na_stroke(slova, zapis, nomer):
     return any(m.start() < pervaya and m[0].count('\n') < 2 for m in re.finditer(obr, ot_stroki))
 
 # ---------- пополнение ----------
+def svoj_fajl(put):
+    """Место решения - только .md внутри репозитория и записан так же, как в указателе (автор 26.12 22:25): иначе поиск его не найдёт.
+    пример: komanda/README.md; контрпример: ../a.md, /home/a.md, ./a.md, kod.py, ссылка наружу."""
+    p = Path(put)
+    return put.endswith('.md') and p.as_posix() == put and not p.is_absolute() and '..' not in p.parts and p.resolve().is_relative_to(Path.cwd().resolve())
+
 def zamenit_fajl(put, tekst):
     """Сначала рядом целиком, потом одним движением на место: обрыв оставит старую базу целой."""
     ryadom = put.with_name(put.name + '.novaya')
@@ -84,6 +90,7 @@ def zapisat(razrezat, imya, data, sut, slova, gde, spisok_tem, *eshche):
     zamok(sut.strip() and slova.strip(), 'пустая суть или слова')
     zamok(all(x.isprintable() for x in (sut, slova, gde, spisok_tem, *eshche)), 'перенос строки или невидимый знак')
     m = re.fullmatch(r'(.+):(\d+)', gde); zamok(m, 'место - файл:строка')
+    zamok(svoj_fajl(m.group(1)), f'место {m.group(1)} - не .md внутри репозитория (путь от корня, без ./ и ..)')
     zapis, nomer = zapis_na_stroke(razrezat, m.group(1), int(m.group(2)))
     zamok(slova_na_stroke(slova, zapis, nomer), f'слов «{slova}» нет на {gde} (короткие нужны целой цитатой в «»). Там: {zapis[:300]}')
     if re.fullmatch(r'р\d+', imya): zamok(zapis.startswith(f'| Р{imya[1:]} |'), f'на {gde} не строка Р{imya[1:]}')
diff --git a/tools/otpravit.py b/tools/otpravit.py
index 88da02f..1a5c311 100644
--- a/tools/otpravit.py
+++ b/tools/otpravit.py
@@ -10,7 +10,8 @@
   python3 -I tools/otpravit.py --gde ../memory_maryam_ai "что сделано"
 Новые файлы называть обязательно: неназванный — стоп (случайное не уходит в открытый репозиторий).
 Код выхода: 0 — отправлено и сверено; 1 — стоп, не отправлено; 2 — не знаю, дошло ли (запустить ещё раз).
-Не ловит: имена учеников; личное, пересказанное другими словами или вписанное в программу .py; время, записанное назад."""
+Не ловит: имена учеников; личное, пересказанное другими словами, разорванное переводом строки или вписанное в программу .py;
+ключи тех видов, которых нет в списке TAJNY; время, записанное назад."""
 import datetime as dt
 import os
 import re
@@ -47,12 +48,15 @@ TAJNY = {
     'токен GitHub': r'\b(gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{30,})',
     'ключ sk-': r'\bsk-[A-Za-z0-9_-]{20,}',
     'ключ Яндекса': r'\b(AQVN[\w-]{20,}|y0_[\w-]{20,}|t1\.[\w-]{30,})',
+    'ключ Google': r'\bAIza[\w-]{35}',
+    'ключ AWS': r'\bAKIA[A-Z0-9]{16}\b',
+    'токен Telegram': r'\b\d{8,10}:[\w-]{35,}',
     'телефон': r'(?<![\d.])(\+7|8)[ (-]*9\d\d[ )-]*\d{3}[ -]?\d\d[ -]?\d\d(?!\d)'}
-POMETKA = r'\s*доступ:\s*приватн'
+POMETKA = r'доступ:[*\s]*приватн'
 NE_LICHNOE = r'^navyki/|\.py$'  # навыки держим и открыто; код программ — не тайна (автор 26.12)
 DLINA = 40  # короче — не копия, а совпадение
-# начало строки журнала: «- 26.12 14:51» или «| 26.12.2026 14:51»; жирное тоже
-VREMYA = re.compile(r'(?:- |\| )[*~]*(\d\d)\.(\d\d)(?:\.(\d{4}))? (\d\d):(\d\d)')
+# начало строки журнала: «- 26.12 14:51» или «| 26.12.2026 14:51»; жирное, через запятую, «≈» и неразрывный пробел тоже
+VREMYA = re.compile(r'[-|]\s+[*~]*(\d\d)\.(\d\d)(?:\.(\d{4}))?[*~]*[,\s]\s*[≈~*]*\s*(\d\d):(\d\d)')
 RAZMER = 40  # длина меток спора: такой строки в наших файлах нет
 OTPRAVKA = ['push', '-q', 'origin']  # --force здесь не бывает никогда
 
@@ -137,14 +141,24 @@ def neotpravlennye(rep, svezhee):
     return [] if kod == 0 else ['в копии есть коммиты, которых нет на GitHub: сначала разобраться с ними (git log origin/main..HEAD)']
 
 
+# ot_kornya: имя из команды → путь от корня репозитория: «./a», «papka/» и полный путь — то же, что «a», «papka»
+def ot_kornya(rep, imya):
+    put = os.path.normpath(imya)
+    if os.path.isabs(put):
+        put = os.path.relpath(os.path.join(os.path.realpath(os.path.dirname(put)), os.path.basename(put)), os.path.realpath(rep))
+    return put
+
+
 # nazvan: файл назван сам или лежит в названной папке
 def nazvan(fajl, nazvannye):
     return any(fajl == n.rstrip('/') or fajl.startswith(n.rstrip('/') + '/') for n in nazvannye)
 
 
-# bezymyannye: новые файлы, о которых в команде ни слова
+# bezymyannye: файлы, которых нет в последнем коммите (и после git add тоже), а в команде о них ни слова
 def bezymyannye(rep, nazvannye):
-    novye = spisok(git(rep, 'ls-files', '-z', '--others', '--exclude-standard'))
+    v_kommite = set(spisok(git(rep, 'ls-tree', '-r', '-z', '--full-tree', '--name-only', 'HEAD')))
+    vse = spisok(git(rep, 'ls-files', '-z', '--cached', '--others', '--exclude-standard'))
+    novye = sorted(f for f in set(vse) - v_kommite if os.path.lexists(Path(rep) / f))
     return [f'новый файл не назван: {f} — назовите в команде или уберите' for f in novye if not nazvan(f, nazvannye)]
 
 
@@ -194,7 +208,7 @@ def v_zhurnale(fajl, vyshe, novoe):
     return fajl in ZHURNALY and (nuzhen is None or (razdel(vyshe) == nuzhen and not razdel(novoe)))
 
 
-# svesti_kuski: спор в журнале — обе строки, чужая первой, одинаковая один раз; иначе Stop
+# svesti_kuski: спор в журнале — обе строки, чужая первой, одинаковая один раз; иначе Stop; сами строки не печатаю: в них может быть личное
 def svesti_kuski(fajl, kuski):
     itog = []
     for vid, *chasti in kuski:
@@ -203,11 +217,16 @@ def svesti_kuski(fajl, kuski):
         elif tolko_dopisali(chasti[1]) and v_zhurnale(fajl, itog, chasti[0] + chasti[2]):
             itog += chasti[0] + [s for s in chasti[2] if s not in chasti[0]]
         else:
-            raise Stop(f'настоящий спор в {fajl}: одно место правили двое.\n  На GitHub: {" / ".join(chasti[0])[:300]}\n'
-                       f'  У вас:     {" / ".join(chasti[2])[:300]}\n  Решать человеку.')
+            raise Stop(f'настоящий спор в {fajl}: одно место правили двое. Решать человеку.\n'
+                       f'  Посмотреть у себя: git diff origin/{GLAVNAYA} -- {fajl}')
     return '\n'.join(itog)
 
 
+# s_perevodom: журнал без перевода строки в конце — добавить: иначе дописанное ниже выглядит правкой последней строки
+def s_perevodom(fajl, tekst):
+    return tekst + '\n' if fajl in ZHURNALY and tekst and not tekst.endswith('\n') else tekst
+
+
 # svesti_fajl: три версии спорного файла → один текст в папке, спор закрыт
 def svesti_fajl(papka, fajl):
     versii = [zapusk(['git', 'show', f':{n}:{fajl}'], papka) for n in (2, 1, 3)]
@@ -215,7 +234,7 @@ def svesti_fajl(papka, fajl):
         raise Stop(f'настоящий спор в {fajl}: один удалил или создал, другой правил. Решать человеку.')
     with tempfile.TemporaryDirectory() as t:
         for imya, v in zip('abc', versii):
-            (Path(t) / imya).write_bytes(v[1].encode('utf-8', 'surrogateescape'))
+            (Path(t) / imya).write_bytes(s_perevodom(fajl, v[1]).encode('utf-8', 'surrogateescape'))
         kod, slitoe, beda = zapusk(['git', 'merge-file', '-p', '--diff3', f'--marker-size={RAZMER}', 'a', 'b', 'c'], t)
     if kod is None or kod > 127:
         raise Stop(f'не смогла сравнить {fajl}: {beda.strip()}')
@@ -267,7 +286,7 @@ def vremya_iz(m, teper):
     return itog
 
 
-# vperedi_chasov: новая строка журнала со временем, которого ещё не было
+# vperedi_chasov: новая строка журнала со временем, которого ещё не было; печатаю только время: дальше может быть личное
 def vperedi_chasov(papka, stroki, teper):
     bedy = []
     for fajl, nomer, s in stroki:
@@ -277,7 +296,7 @@ def vperedi_chasov(papka, stroki, teper):
             m = None
         kogda = vremya_iz(m, teper) if m else teper
         if kogda is None or kogda > teper:
-            bedy.append(f'время впереди часов: {fajl}:{nomer}, на часах {teper:%d.%m %H:%M}, в записи: {s[:60]}')
+            bedy.append(f'время впереди часов: {fajl}:{nomer}, на часах {teper:%d.%m %H:%M}, в записи: {m[0]}')
     return bedy
 
 
@@ -286,14 +305,14 @@ def tajny(stroki):
     return [f'{vid}: {fajl}:{nomer}' for fajl, nomer, s in stroki for vid, obrazec in TAJNY.items() if re.search(obrazec, s)]
 
 
-# pometki: «доступ: приватное» в открытый не идёт
+# pometki: «доступ: приватное» в открытый не идёт, и пунктом списка или цитатой тоже
 def pometki(stroki):
-    return [f'пометка «доступ: приватное»: {fajl}:{nomer}' for fajl, nomer, s in stroki if re.match(POMETKA, s)]
+    return [f'пометка «доступ: приватное»: {fajl}:{nomer}' for fajl, nomer, s in stroki if re.match(POMETKA, golaya(s))]
 
 
-# golaya: строка без пробелов и знаков списка по краям
+# golaya: строка без пробелов и знаков списка по краям и без номера пункта «1. »
 def golaya(s):
-    return s.strip(' \t\r|>*-#')
+    return re.sub(r'^\d+[.)]\s+', '', s.strip(' \t\r|>*-#'))
 
 
 # dlinnye: голые строки файла не короче DLINA, в которых есть буквы; не файл — пусто
@@ -373,13 +392,16 @@ def ne_menyalas(rep, novye, derevo):
     return not bezymyannye(rep, novye) and snimok(rep, novye) == derevo
 
 
-# obnovit: копия — на отправленный коммит; менялась — не трогаю
+# obnovit: копия — на отправленный коммит; менялась — не трогаю; беда здесь — уже после отправки, поэтому слова, а не Stop
 def obnovit(rep, novye, derevo, kommit):
-    if ne_menyalas(rep, novye, derevo):
-        git(rep, 'reset', '-q', '--hard', kommit)
-        slovo = 'Ваша копия обновлена.'
-    else:
-        slovo = 'Копию правили, пока шла отправка: её не трогала, обновите сами.'
+    try:
+        if ne_menyalas(rep, novye, derevo):
+            git(rep, 'reset', '-q', '--hard', kommit)
+            slovo = 'Ваша копия обновлена.'
+        else:
+            slovo = 'Копию правили, пока шла отправка: её не трогала, обновите сами.'
+    except (Stop, OSError) as beda:
+        slovo = f'На GitHub всё есть, а копию обновить не смогла, обновите сами: {beda}'
     return slovo
 
 
@@ -462,7 +484,7 @@ def glavnoe(slova):
         if not slova:
             raise Stop(__doc__)
         rep = git(gde, 'rev-parse', '--show-toplevel').strip()
-        kod, otchet = otpravit(rep, slova[0], slova[1:])
+        kod, otchet = otpravit(rep, slova[0], [ot_kornya(rep, n) for n in slova[1:]])
     except Stop as prichina:
         kod, otchet = 1, [f'СТОП: {prichina}', 'Ничего не отправлено, ваша копия не тронута.']
     print('\n'.join(otchet).encode('utf-8', 'replace').decode('utf-8'))
~~~~

## Файл `tools/otpravit.py`

~~~~python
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
ключи тех видов, которых нет в списке TAJNY; время, записанное назад."""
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


# git: команда git → вывод; отказ — Stop
def git(papka, *slova, vhod='', indeks=None):
    kod, vyvod, beda = zapusk(['git', '-c', 'core.quotepath=off', *slova], papka, vhod, indeks)
    if kod != 0:
        raise Stop(f'git {slova[0]}: {beda.strip()[-400:] or vyvod.strip()[-400:]}')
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
        raise Stop(f'не смогла сравнить {fajl}: {beda.strip()}')
    (Path(papka) / fajl).write_bytes(svesti_kuski(fajl, razobrat(slitoe)).encode('utf-8', 'surrogateescape'))
    git(papka, 'add', '--', fajl)


# polozhit: моё дерево поверх свежего в рабочей папке → файлы, где оставлены обе строки
def polozhit(rep, papka, derevo, soobshchenie):
    moj = git(rep, 'commit-tree', derevo, '-p', 'HEAD', '-F', '-', vhod=soobshchenie).strip()
    git(rep, 'update-ref', 'refs/otpravka/moyo', moj)  # запас: мои правки можно достать всегда
    kod, _, beda = zapusk(['git', '-c', 'rerere.enabled=false', 'cherry-pick', '-n', moj], papka)
    spornye = spisok(git(papka, 'diff', '--name-only', '--diff-filter=U', '-z'))
    if kod != 0 and not spornye:
        raise Stop(f'не смогла положить правки сверху: {beda.strip()[-400:]}')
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


# golaya: строка без пробелов и знаков списка по краям и без номера пункта «1. »
def golaya(s):
    return re.sub(r'^\d+[.)]\s+', '', s.strip(' \t\r|>*-#'))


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
    hvost = vyvod.strip()[-500:]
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
        itog = (1, f'СТОП: GitHub не принял, там {tam[:7]}. Ваша копия не тронута, запустите ещё раз.\n  {beda.strip()[-400:]}')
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
    with tempfile.TemporaryDirectory() as t:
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
~~~~

## Файл `tools/otpravit_proverka.py`

~~~~python
#!/usr/bin/env python3
"""otpravit_proverka.py — пробы замка на отправку на временных репозиториях (Марьям, 26.12.2026).

Настоящий GitHub не трогает: «GitHub» здесь — папка во временном месте.
  python3 -I tools/otpravit_proverka.py             все пробы; код 0 — сошлись
  python3 -I tools/otpravit_proverka.py --polomki   сломать замок по одному условию: каждую поломку обязана
                                                    заметить хоть одна проба (решение автора 26.12 14:58)
  python3 -I tools/otpravit_proverka.py --pokazat   живая проба: что печатает замок в шести случаях"""
import contextlib
import datetime as dt
import io
import os
import shutil
import subprocess
import sys
import tempfile
import types
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ZAMOK = Path(__file__).resolve().parent / 'otpravit.py'
os.environ.update({'GIT_CONFIG_GLOBAL': os.devnull, 'GIT_CONFIG_NOSYSTEM': '1', 'GIT_AUTHOR_NAME': 't', 'GIT_AUTHOR_EMAIL': 't@t',
                   'GIT_COMMITTER_NAME': 't', 'GIT_COMMITTER_EMAIL': 't@t'})
ZHURNAL, ISPYTANIE = 'komanda/README.md', 'komanda/zadaniya/045/ispytanie.md'
LICHNOE = 'эта выдуманная строка дневника лежит только в приватном месте'
NAVYK = 'эта выдуманная строка навыка нарочно лежит в обоих репозиториях'
KOD = 'POYAS = vydumannaya_stroka_koda(hours=3, minutes=0)'
FAJLY = {ZHURNAL: '# Команда\n\n## 4. Журнал решений\n- 01.12 10:00 первое\n- 02.12 10:00 второе\n\n## 5. Вопросы\n- вопрос\n',
         ISPYTANIE: '# Испытание\n\n| когда | что |\n|---|---|\n| 01.12 10:00 | первое |\n',
         'prosto.txt': 'раз\nдва\nтри\nчетыре\nпять\n', 'kolybel/resheniya.pl': 'факт(1).\n'}
PRIVATNOE = {'dnevnik/dni.md': f'# Дневник\n- {LICHNOE}\n|{":---:|" * 20}\n', 'navyki/n/SKILL.md': NAVYK + '\n',
             'dnevnik/schet.py': KOD + '\n', 'dnevnik/ne.py.md': LICHNOE + ' и здесь\n'}
TIHO = ['python3', '-c', '']
EKRANY = []  # всё, что замок напечатал в этой пробе
OBRAZEC = None  # папка образцов стенда: ставит glavnoe


# zagruzit: замок из текста → модуль; так же грузится и сломанный
def zagruzit(tekst):
    modul = types.ModuleType('zamok')
    exec(compile(tekst, str(ZAMOK), 'exec'), modul.__dict__)
    return modul


# git: команда git в папке → вывод
def git(papka, *slova):
    return subprocess.run(['git', *slova], cwd=papka, check=True, capture_output=True, text=True).stdout.strip()


# zapisat: файлы из словаря — в папку
def zapisat(papka, fajly):
    for imya, tekst in fajly.items():
        (papka / imya).parent.mkdir(parents=True, exist_ok=True)
        (papka / imya).write_text(tekst, 'utf-8')


# hranilishche: «GitHub» с первым коммитом
def hranilishche(papka, fajly):
    git(papka.parent, 'init', '-q', '--bare', '-b', 'main', str(papka))
    semya = papka.parent / (papka.stem + '-semya')
    git(papka.parent, 'clone', '-q', str(papka), str(semya))
    git(semya, 'checkout', '-q', '-B', 'main')
    zapisat(semya, fajly)
    git(semya, 'add', '.')
    git(semya, 'commit', '-qm', 'начало')
    git(semya, 'push', '-q', 'origin', 'main')


# obrazec: один раз собранный стенд, дальше его копируют
def obrazec():
    koren = OBRAZEC / str(os.getpid())
    if not koren.exists():
        koren.mkdir()
        for imya, fajly, kopii in (('ii-komanda', FAJLY, ('moj', 'vtoroj')), ('memory_maryam_ai', PRIVATNOE, ('moj',))):
            hranilishche(koren / f'{imya}.git', fajly)
            for k in kopii:
                git(koren, 'clone', '-q', str(koren / f'{imya}.git'), str(koren / k / imya))
    return koren


# Stend: «GitHub», мой чат и второй чат; рядом с моим — приватный репозиторий
class Stend:
    def __init__(self, papka, zamok):
        self.koren, self.zamok = Path(papka) / 'stend', zamok
        shutil.copytree(obrazec(), self.koren, symlinks=True)
        self.gh, self.moj, self.vtoroj = (self.koren / x for x in ('ii-komanda.git', 'moj/ii-komanda', 'vtoroj/ii-komanda'))
        self.privat = self.koren / 'moj/memory_maryam_ai'
        for otkuda, kuda in ((self.gh, self.moj), (self.gh, self.vtoroj), (self.koren / 'memory_maryam_ai.git', self.privat)):
            git(kuda, 'remote', 'set-url', 'origin', str(otkuda))
        zamok.PROVERKI = {'ii-komanda': [('всегда', '', TIHO)], 'memory_maryam_ai': []}


# dopisat: в моей или чужой копии заменить кусок файла
def zamenit(papka, fajl, bylo, stalo):
    tekst = (papka / fajl).read_text('utf-8')
    assert bylo in tekst, bylo
    (papka / fajl).write_text(tekst.replace(bylo, stalo, 1), 'utf-8')


# vtoroj_otpravil: второй чат меняет файл и отправляет
def vtoroj_otpravil(st, fajl, bylo, stalo):
    zamenit(st.vtoroj, fajl, bylo, stalo)
    git(st.vtoroj, 'commit', '-qam', 'второй чат')
    git(st.vtoroj, 'push', '-q', 'origin', 'main')


# pusk: замок в моей копии → (код, что напечатал)
def pusk(st, *slova, gde=None):
    ekran = io.StringIO()
    with contextlib.redirect_stdout(ekran):
        kod = st.zamok.glavnoe(['--gde', str(gde or st.moj), *(slova or ('правка',))])
    EKRANY.append(f'{ekran.getvalue()}код {kod}')
    return kod, ekran.getvalue()


# na_gh: файл на «GitHub» как есть
def na_gh(st, fajl):
    return git(st.gh, 'show', 'main:' + fajl)


# vsyo: коммит «GitHub», коммит и содержимое моей копии — чтобы сравнить до и после
def vsyo(st):
    fajly = {str(p): p.read_bytes() for p in st.moj.rglob('*') if p.is_file() and '.git' not in p.parts}
    return git(st.gh, 'rev-parse', 'main'), git(st.moj, 'rev-parse', 'HEAD'), git(st.moj, 'status', '--porcelain'), fajly


# stop: замок остановился по нужной причине, на «GitHub» и у меня всё цело, «Отправлено» не сказано
def stop(st, prichina, *slova):
    do = vsyo(st)
    kod, ekran = pusk(st, *slova)
    return kod == 1 and prichina in ekran and 'Отправлено' not in ekran and vsyo(st) == do


# ushlo: отправлено, и моя копия равна «GitHub» без остатка
def ushlo(st, *slova):
    kod, ekran = pusk(st, *slova)
    chisto = git(st.moj, 'status', '--porcelain') == ''
    return kod == 0 and 'Отправлено' in ekran and chisto and git(st.moj, 'rev-parse', 'HEAD') == git(st.gh, 'rev-parse', 'main')


# vremya: сейчас плюс минуты — как в журнале
def vremya(minut, god=''):
    t = dt.datetime.now(dt.timezone(dt.timedelta(hours=3))) + dt.timedelta(minutes=minut)
    return t.strftime('%d.%m') + (f'.{t.year}' if god else '') + t.strftime(' %H:%M')


# moya_zapis: моя новая строка в § 4
def moya_zapis(st, stroka):
    zamenit(st.moj, ZHURNAL, '02.12 10:00 второе\n', '02.12 10:00 второе\n' + stroka + '\n')


# kryuk: программа на стороне «GitHub» при приёме
def kryuk(st, imya, tekst):
    put = st.gh / 'hooks' / imya
    put.parent.mkdir(exist_ok=True)
    put.write_text('#!/bin/sh\n' + tekst + '\n')
    put.chmod(0o755)


# ---------- пробы: стенд → сошлось ли ----------
def p_obychnaya(st):
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return ushlo(st) and 'ПЯТЬ' in na_gh(st, 'prosto.txt') and git(st.gh, 'log', '-1', '--format=%s', 'main') == 'правка'


def p_ta_zhe_sekunda(st):
    fajl, indeks = st.moj / 'prosto.txt', st.moj / '.git/index'
    git(st.moj, 'config', 'core.trustctime', 'false')
    git(st.moj, 'status')
    kogda = fajl.stat().st_mtime_ns
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    os.utime(fajl, ns=(kogda, kogda))
    os.utime(indeks, ns=(kogda, kogda))
    return ushlo(st) and 'ПЯТЬ' in na_gh(st, 'prosto.txt')


def p_chuzhaya_verhnyaya(st):
    vtoroj_otpravil(st, 'prosto.txt', 'раз', 'РАЗ')
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return ushlo(st) and na_gh(st, 'prosto.txt') == 'РАЗ\nдва\nтри\nчетыре\nПЯТЬ' and git(st.gh, 'rev-list', '--count', 'main') == '3'


def p_oba_v_ispytanie(st):
    vtoroj_otpravil(st, ISPYTANIE, 'первое |\n', 'первое |\n| 03.12 10:00 | чужое |\n')
    zamenit(st.moj, ISPYTANIE, 'первое |\n', 'первое |\n| 03.12 11:00 | моё |\n')
    return ushlo(st) and na_gh(st, ISPYTANIE).endswith('| 03.12 10:00 | чужое |\n| 03.12 11:00 | моё |')


def p_oba_v_zhurnal(st):
    vtoroj_otpravil(st, ZHURNAL, 'второе\n', 'второе\n- 03.12 10:00 чужое\n')
    moya_zapis(st, '- 03.12 11:00 моё')
    return ushlo(st) and 'второе\n- 03.12 10:00 чужое\n- 03.12 11:00 моё\n\n## 5' in na_gh(st, ZHURNAL)


def p_oba_v_razdel_5(st):
    vtoroj_otpravil(st, ZHURNAL, '- вопрос\n', '- вопрос\n- чужой\n')
    zamenit(st.moj, ZHURNAL, '- вопрос\n', '- вопрос\n- мой\n')
    return stop(st, 'настоящий спор')


def p_novyj_razdel_v_spore(st):
    vtoroj_otpravil(st, ZHURNAL, 'второе\n', 'второе\n- 03.12 10:00 чужое\n')
    moya_zapis(st, '- 03.12 11:00 моё\n## Новый раздел')
    return stop(st, 'настоящий спор')


def p_staruyu_ispravil(st):
    vtoroj_otpravil(st, ZHURNAL, 'второе\n', 'второе\n- 03.12 10:00 чужое\n')
    zamenit(st.moj, ZHURNAL, '10:00 второе\n', '10:00 ВТОРОЕ\n- 03.12 11:00 моё\n')
    return stop(st, 'настоящий спор')


def p_spor_v_prostom(st):
    vtoroj_otpravil(st, 'prosto.txt', 'пять\n', 'пять\nчужое\n')
    zamenit(st.moj, 'prosto.txt', 'пять\n', 'пять\nмоё\n')
    return stop(st, 'настоящий спор')


def p_udalil_a_ya_pravila(st):
    git(st.vtoroj, 'rm', '-q', 'prosto.txt')
    git(st.vtoroj, 'commit', '-qm', 'удалил')
    git(st.vtoroj, 'push', '-q', 'origin', 'main')
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return stop(st, 'один удалил')


def p_proverka_ne_proshla(st):
    st.zamok.PROVERKI['ii-komanda'].append(('падает', '', ['python3', '-c', 'raise SystemExit(3)']))
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return stop(st, 'проверка «падает» не прошла (код 3)')


def p_zapustit_nechem(st):
    st.zamok.PROVERKI['ii-komanda'].append(('нечем', '', ['net-takoj-programmy']))
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return stop(st, '0: проверку «нечем» запустить нечем')


def p_proverka_vidit_slitoe(st):
    slova = "t=open('prosto.txt',encoding='utf-8').read(); raise SystemExit(0 if 'РАЗ' in t and 'ПЯТЬ' in t else 1)"
    st.zamok.PROVERKI['ii-komanda'].append(('слитое', '', ['python3', '-c', slova]))
    return p_chuzhaya_verhnyaya(st)


def p_prologa_net_a_nuzhen(st):
    st.zamok.PROVERKI['ii-komanda'].append(('Прологом', '^kolybel/', TIHO + ['{пролог}']))
    zamenit(st.moj, 'kolybel/resheniya.pl', '1', '2')
    return stop(st, 'рядом нет drakon-graf')


def p_prolog_ne_nuzhen(st):
    st.zamok.PROVERKI['ii-komanda'].append(('Прологом', '^kolybel/', TIHO + ['{пролог}']))
    return p_obychnaya(st)


def p_github_otklonil(st):
    kryuk(st, 'pre-receive', 'exit 1')
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return stop(st, 'GitHub не принял')


def p_vtoroj_uspel_vo_vremya(st):
    slova = f"cd '{st.vtoroj}' && echo x >> prosto.txt && git commit -qam x && git push -q origin main"
    st.zamok.PROVERKI['ii-komanda'].append(('второй чат', '', ['bash', '-c', slova]))
    zamenit(st.moj, ZHURNAL, '- вопрос', '- ВОПРОС')
    kod, ekran = pusk(st)
    return kod == 1 and 'Отправлено' not in ekran and na_gh(st, 'prosto.txt').endswith('x') and 'ВОПРОС' in (st.moj / ZHURNAL).read_text('utf-8')


def p_prinyal_no_ne_soshlos(st):
    kryuk(st, 'post-receive', 'git update-ref refs/heads/main ' + git(st.gh, 'rev-parse', 'main'))
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    kod, ekran = pusk(st)
    return kod == 2 and 'НЕ ЗНАЮ' in ekran and 'Отправлено' not in ekran and 'ПЯТЬ' in (st.moj / 'prosto.txt').read_text('utf-8')


def p_github_zamolchal(st):
    kryuk(st, 'post-receive', f"mv '{st.gh}' '{st.gh}.net'")
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    kod, ekran = pusk(st)
    return kod == 2 and 'не ответил' in ekran and 'Отправлено' not in ekran


def p_ni_da_ni_net(st):
    kryuk(st, 'pre-receive', f"mv '{st.gh}' '{st.gh}.net'; exit 1")
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    kod, ekran = pusk(st)
    return kod == 2 and 'НЕ ЗНАЮ' in ekran and 'Отправлено' not in ekran


def p_povtor_bez_dvojnika(st):
    vtoroj_otpravil(st, ZHURNAL, 'второе\n', 'второе\n- 03.12 11:00 моё\n- 03.12 12:00 чужое\n')
    moya_zapis(st, '- 03.12 11:00 моё')
    kod, ekran = pusk(st)
    return kod == 0 and 'уже на GitHub' in ekran and na_gh(st, ZHURNAL).count('моё') == 1 and git(st.moj, 'status', '--porcelain') == ''


def p_vremya_vperedi(st):
    moya_zapis(st, f'- {vremya(3)} (автор) «да»')
    return stop(st, 'время впереди часов')


def p_vremya_vperedi_zhirnoe_s_godom(st):
    zamenit(st.moj, ISPYTANIE, 'первое |\n', f'первое |\n| **{vremya(3, "г")}** | моё |\n')
    return stop(st, 'время впереди часов')


def p_vremya_seichas_i_srok(st):
    moya_zapis(st, f'- {vremya(0)} (автор) срок {vremya(3000)}')
    return ushlo(st)


def p_srok_v_razdele_5(st):
    zamenit(st.moj, ZHURNAL, '- вопрос\n', f'- вопрос\n- {vremya(3000)} — срок вопроса\n')
    return ushlo(st)


def p_takogo_dnya_net(st):
    moya_zapis(st, '- 31.02 10:00 (автор) «да»')
    return stop(st, 'время впереди часов')


def p_dekabr_v_yanvare(st):
    z, teper = st.zamok, dt.datetime(2027, 1, 1, 0, 10)
    return [z.vremya_iz(z.VREMYA.match(s), teper) <= teper for s in ('- 31.12 23:50 x', '- 01.01 00:10 x', '- 01.01 00:11 x')] == [True, True, False]


def p_kopiya_iz_dnevnika(st):
    zamenit(st.moj, 'prosto.txt', 'пять', f'пять, а ещё: {LICHNOE}.')
    return stop(st, 'копия из приватного: prosto.txt:5')


def p_lichnoe_v_slovah_kommita(st):
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return stop(st, 'копия из приватного: слова коммита', LICHNOE)


def p_tainu_ne_pechataet(st):
    zamenit(st.moj, 'prosto.txt', 'пять', LICHNOE)
    return LICHNOE not in pusk(st)[1]


def p_navyk_i_cherta_mozhno(st):
    zamenit(st.moj, 'prosto.txt', 'пять', NAVYK + '\n|' + ':---:|' * 20)
    return ushlo(st)


def p_kod_mozhno(st):
    zamenit(st.moj, 'prosto.txt', 'пять', KOD)
    return ushlo(st)


def p_ne_kod(st):
    zamenit(st.moj, 'prosto.txt', 'пять', LICHNOE + ' и здесь')
    return stop(st, 'dnevnik/ne.py.md')


def p_korotkoe_mozhno(st):
    zapisat(st.privat, {'dnevnik/k.md': 'короткая строка\n'})
    zamenit(st.moj, 'prosto.txt', 'пять', 'короткая строка внутри другой, вполне обычной и длинной')
    return ushlo(st)


def p_privatnogo_net_ryadom(st):
    st.privat.rename(st.koren / 'daleko')
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return stop(st, '0: рядом нет memory_maryam_ai')


def p_privatnoe_v_privatnyj(st):
    zamenit(st.privat, 'dnevnik/dni.md', '# Дневник', '# Дневник\nдоступ: приватное\n- ещё раз: ' + LICHNOE)
    kod, ekran = pusk(st, gde=st.privat)
    return kod == 0 and 'Отправлено' in ekran


# tajna: одна тайна в моей строке — стоп
def tajna(vid, stroka):
    def proba(st):
        zamenit(st.moj, 'prosto.txt', 'пять', 'вот: ' + stroka)
        return stop(st, vid + ': prosto.txt:5')
    return proba


def p_tajna_v_privatnyj(st):
    zamenit(st.privat, 'dnevnik/dni.md', '# Дневник', 'gh' + 'p_' + 'a1' * 18)
    kod, ekran = pusk(st, gde=st.privat)
    return kod == 1 and 'токен GitHub' in ekran


def p_chisla_ne_telefon(st):
    zamenit(st.moj, 'prosto.txt', 'пять', 'счёт 89 123 456, хэш 1289123456789012, версия 3.8 912 345')
    return ushlo(st)


def p_pometka(st):
    zamenit(st.moj, 'prosto.txt', 'пять', 'доступ' + ': приватное')
    return stop(st, 'пометка')


# pometka: пометка в моей строке, хоть пунктом или цитатой, — стоп
def pometka(stroka):
    def proba(st):
        zamenit(st.moj, 'prosto.txt', 'пять', stroka)
        return stop(st, 'пометка')
    return proba


# vremya_vperedi_cherez: между датой и временем не обычный пробел — всё равно стоп
def vremya_vperedi_cherez(mezhdu):
    def proba(st):
        moya_zapis(st, '- ' + vremya(3).replace(' ', mezhdu) + ' (автор) «да»')
        return stop(st, 'время впереди часов')
    return proba


# личное в моей строке: замок стоит, а самой строки в выводе нет
def p_spor_ne_pechataet(st):
    vtoroj_otpravil(st, 'prosto.txt', 'пять\n', 'пять ЧУЖОЕ\n')
    zamenit(st.moj, 'prosto.txt', 'пять', LICHNOE)
    kod, ekran = pusk(st)
    return kod == 1 and 'настоящий спор' in ekran and LICHNOE not in ekran and 'ЧУЖОЕ' not in ekran


def p_vremya_ne_pechataet(st):
    tajna_zdes = 'gh' + 'p_' + 'a1' * 18
    moya_zapis(st, f'- {vremya(3)} {tajna_zdes}')
    kod, ekran = pusk(st)
    return kod == 1 and 'время впереди часов' in ekran and tajna_zdes[:12] not in ekran


# posle_otpravki: беда в моей копии во время проверок; отправка дошла — так и сказать, код 0
def posle_otpravki(komanda, *slova):
    def proba(st):
        zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
        zapisat(st.moj, {'novyj.txt': 'x\n'} if slova else {})
        st.zamok.PROVERKI['ii-komanda'].append(('беда', '', ['bash', '-c', komanda.format(st.moj)]))
        kod, ekran = pusk(st, *slova)
        return kod == 0 and 'Отправлено' in ekran and 'обновить не смогла' in ekran and 'Ничего не' not in ekran and 'ПЯТЬ' in na_gh(st, 'prosto.txt')
    return proba


def p_v_indekse_ne_nazvan(st):
    zapisat(st.moj, {'novyj.txt': 'x\n'})
    git(st.moj, 'add', 'novyj.txt')
    return stop(st, 'новый файл не назван: novyj.txt')


def p_v_indekse_nazvan(st):
    zapisat(st.moj, {'novyj.txt': 'x\n'})
    git(st.moj, 'add', 'novyj.txt')
    return ushlo(st, 'правка', 'novyj.txt')


def p_imya_podstroka(st):
    zapisat(st.moj, {'a.txt': 'x\n', 'arhiv/a.txt': 'y\n'})
    return stop(st, 'новый файл не назван: arhiv/a.txt', 'правка', 'a.txt')


def p_imya_po_raznomu(st):
    zapisat(st.moj, {'a.txt': 'x\n', 'papka/b.txt': 'y\n'})
    return ushlo(st, 'правка', './a.txt', str(st.moj / 'papka')) and na_gh(st, 'papka/b.txt') == 'y'


def p_lichnoe_v_novom_fajle(st):
    zapisat(st.moj, {'novyj.md': LICHNOE + '\n'})
    return stop(st, 'копия из приватного: novyj.md:1', 'правка', 'novyj.md')


def p_privatnoe_ne_otpravleno(st):
    novoe = LICHNOE.replace('дневника', 'новой записи')
    zapisat(st.privat, {'dnevnik/novoe.md': novoe + '\n'})
    zamenit(st.moj, 'prosto.txt', 'пять', novoe)
    return stop(st, 'копия из приватного')


def p_punkt_s_nomerom(st):
    punkt = LICHNOE.replace('дневника', 'пункта')
    zapisat(st.privat, {'dnevnik/spisok.md': f'1. {punkt}\n'})
    zamenit(st.moj, 'prosto.txt', 'пять', punkt)
    return stop(st, 'копия из приватного')


def p_ne_znayu_kopiya_cela(st):
    kryuk(st, 'post-receive', 'git update-ref refs/heads/main ' + git(st.gh, 'rev-parse', 'main'))
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    do = vsyo(st)
    return pusk(st)[0] == 2 and vsyo(st) == do


def p_medlennaya_proverka(st):
    st.zamok.PROVERKI['ii-komanda'].append(('медленная', '', ['bash', '-c', 'sleep 2']))
    return p_obychnaya(st)


def p_chuzhie_nastrojki_git(st):
    chuzhie = {'GIT_INDEX_FILE': str(st.koren / 'chuzhoj'), 'GIT_DIR': str(st.gh)}
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    os.environ.update(chuzhie)
    try:
        kod, ekran = pusk(st)
    finally:
        for k in chuzhie:
            del os.environ[k]
    return kod == 0 and 'ПЯТЬ' in na_gh(st, 'prosto.txt')


def p_zhurnal_bez_perevoda(st):
    for papka in (st.vtoroj, st.moj):
        zapisat(papka, {ISPYTANIE: '| 01.12 10:00 | первое |'})
    git(st.vtoroj, 'commit', '-qam', 'без перевода')
    git(st.vtoroj, 'push', '-q', 'origin', 'main')
    git(st.moj, 'checkout', '-q', '.')
    git(st.moj, 'pull', '-q', 'origin', 'main')
    vtoroj_otpravil(st, ISPYTANIE, 'первое |', 'первое |\n| 03.12 10:00 | чужое |')
    zamenit(st.moj, ISPYTANIE, 'первое |', 'первое |\n| 03.12 11:00 | моё |')
    return ushlo(st) and na_gh(st, ISPYTANIE).endswith('первое |\n| 03.12 10:00 | чужое |\n| 03.12 11:00 | моё |')


def p_ne_nazvan(st):
    zapisat(st.moj, {'novyj.txt': 'x\n'})
    return stop(st, 'новый файл не назван: novyj.txt')


def p_nazvan(st):
    zapisat(st.moj, {'novyj.txt': 'x\n', 'papka/a b.txt': 'y\n'})
    return ushlo(st, 'правка', 'novyj.txt', 'papka/') and na_gh(st, 'papka/a b.txt') == 'y'


def p_udalila(st):
    (st.moj / 'prosto.txt').unlink()
    return ushlo(st) and 'prosto.txt' not in git(st.gh, 'ls-tree', '--name-only', 'main')


def p_pravok_net(st):
    return stop(st, 'отправлять нечего')


def p_bez_slov(st):
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return stop(st, 'нет слов', ' ')


def p_ne_main(st):
    git(st.moj, 'checkout', '-qb', 'drugaya')
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return stop(st, 'на ветке «drugaya»')


def p_sliyanie_nachato(st):
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    (st.moj / '.git/MERGE_HEAD').write_text(git(st.moj, 'rev-parse', 'HEAD') + '\n')
    return stop(st, 'не закончено слияние')


def p_svoj_kommit(st):
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    git(st.moj, 'commit', '-qam', 'мой')
    zamenit(st.moj, 'prosto.txt', 'раз', 'РАЗ')
    return stop(st, 'коммиты, которых нет на GitHub')


def p_chuzhoj_repozitorij(st):
    git(st.koren, 'clone', '-q', '--bare', str(st.gh), str(st.koren / 'drugoj.git'))
    git(st.moj, 'remote', 'set-url', 'origin', str(st.koren / 'drugoj.git'))
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    return stop(st, 'не знаком')


def p_pravila_vo_vremya(st):
    slova = f"echo ещё >> '{st.moj}/prosto.txt'"
    st.zamok.PROVERKI['ii-komanda'].append(('правка на ходу', '', ['bash', '-c', slova]))
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    kod, ekran = pusk(st)
    return kod == 0 and 'её не трогала' in ekran and (st.moj / 'prosto.txt').read_text('utf-8').endswith('ещё\n')


def p_zapas_i_porjadok(st):
    p_spor_v_prostom(st)
    zapas = 'моё' in git(st.moj, 'show', 'refs/otpravka/moyo:prosto.txt')
    return zapas and len(git(st.moj, 'worktree', 'list').splitlines()) == 1


PROBY = [
    ('обычная отправка', p_obychnaya),
    ('правка той же секунды и той же длины видна', p_ta_zhe_sekunda),
    ('второй чат успел раньше: его правка и моя вместе', p_chuzhaya_verhnyaya),
    ('оба дописали ispytanie.md — обе строки, чужая первой', p_oba_v_ispytanie),
    ('оба дописали § 4 — обе строки', p_oba_v_zhurnal),
    ('оба дописали § 5 — стоп', p_oba_v_razdel_5),
    ('в спорном месте завели новый раздел — стоп', p_novyj_razdel_v_spore),
    ('чужое дописано, а я правила старую строку — стоп', p_staruyu_ispravil),
    ('настоящий спор в обычном файле — стоп', p_spor_v_prostom),
    ('второй чат удалил файл, а я правила — стоп', p_udalil_a_ya_pravila),
    ('проверка не прошла — стоп', p_proverka_ne_proshla),
    ('проверку запустить нечем — 0, стоп', p_zapustit_nechem),
    ('проверка видит слитое, а не только моё', p_proverka_vidit_slitoe),
    ('нужен Пролог, а drakon-graf нет — 0, стоп', p_prologa_net_a_nuzhen),
    ('Пролог не нужен — отправка идёт', p_prolog_ne_nuzhen),
    ('GitHub отклонил — «отправлено» не сказано', p_github_otklonil),
    ('второй чат успел во время проверок — его правка цела', p_vtoroj_uspel_vo_vremya),
    ('принято, но коммит не тот — «не знаю», код 2', p_prinyal_no_ne_soshlos),
    ('GitHub замолчал — «не знаю», код 2', p_github_zamolchal),
    ('отказ, и GitHub замолчал — «не знаю», код 2', p_ni_da_ni_net),
    ('повтор уже дошедшего — без двойника в журнале', p_povtor_bez_dvojnika),
    ('время впереди часов в § 4 — стоп', p_vremya_vperedi),
    ('время впереди часов, жирное и с годом — стоп', p_vremya_vperedi_zhirnoe_s_godom),
    ('время сейчас, срок в будущем — можно', p_vremya_seichas_i_srok),
    ('будущая дата в § 5 — можно', p_srok_v_razdele_5),
    ('31 февраля — стоп', p_takogo_dnya_net),
    ('1 января дописали 31 декабря — можно', p_dekabr_v_yanvare),
    ('строка из дневника — стоп', p_kopiya_iz_dnevnika),
    ('строка из дневника в словах коммита — стоп', p_lichnoe_v_slovah_kommita),
    ('приватную строку не печатает', p_tainu_ne_pechataet),
    ('строка навыка и черта таблицы — можно', p_navyk_i_cherta_mozhno),
    ('строка программы .py из приватного — можно', p_kod_mozhno),
    ('файл .py.md — не программа, стоп', p_ne_kod),
    ('короткая общая строка — можно', p_korotkoe_mozhno),
    ('приватного рядом нет — 0, стоп', p_privatnogo_net_ryadom),
    ('приватное в приватный — можно', p_privatnoe_v_privatnyj),
    ('закрытый ключ — стоп', tajna('закрытый ключ', '-----BEGIN ' + 'OPENSSH PRIVATE KEY-----')),
    ('токен GitHub — стоп', tajna('токен GitHub', 'gh' + 'p_' + 'a1' * 18)),
    ('ключ sk- — стоп', tajna('ключ sk-', 'sk' + '-' + 'a1' * 18)),
    ('ключ Яндекса — стоп', tajna('ключ Яндекса', 'AQ' + 'VN' + 'a1' * 18)),
    ('телефон — стоп', tajna('телефон', '+7 (9' + '12) 345-67-89')),
    ('токен в приватный — тоже стоп', p_tajna_v_privatnyj),
    ('числа — не телефон', p_chisla_ne_telefon),
    ('«доступ: приватное» — стоп', p_pometka),
    ('новый файл не назван — стоп', p_ne_nazvan),
    ('новый файл и папка названы — можно', p_nazvan),
    ('удалённый файл уходит как удалённый', p_udalila),
    ('правок нет — стоп', p_pravok_net),
    ('нет слов о сделанном — стоп', p_bez_slov),
    ('копия не на main — стоп', p_ne_main),
    ('слияние не закончено — стоп', p_sliyanie_nachato),
    ('свой неотправленный коммит — стоп', p_svoj_kommit),
    ('незнакомый репозиторий — стоп', p_chuzhoj_repozitorij),
    ('копию правили на ходу — её не трогает', p_pravila_vo_vremya),
    ('после стопа: запас моих правок есть, временной папки нет', p_zapas_i_porjadok),
    # дописано по чужой проверке 069 (GLM, 26.12)
    ('спор: самих строк не печатает', p_spor_ne_pechataet),
    ('время впереди часов: остальную запись не печатает', p_vremya_ne_pechataet),
    ('время впереди часов через запятую — стоп', vremya_vperedi_cherez(', ')),
    ('время впереди часов через «≈» — стоп', vremya_vperedi_cherez(' ≈')),
    ('время впереди часов, неразрывный пробел — стоп', vremya_vperedi_cherez('\u00a0')),
    ('отправлено, а названный файл стёрли на ходу — код 0', posle_otpravki("rm -f '{}/novyj.txt'", 'правка', 'novyj.txt')),
    ('отправлено, а копия заперта — код 0', posle_otpravki("touch '{}/.git/index.lock'")),
    ('новый файл после git add не назван — стоп', p_v_indekse_ne_nazvan),
    ('новый файл после git add назван — можно', p_v_indekse_nazvan),
    ('назван a.txt, а arhiv/a.txt нет — стоп', p_imya_podstroka),
    ('имя «./a.txt» и полный путь — можно', p_imya_po_raznomu),
    ('личное в новом названном файле — стоп', p_lichnoe_v_novom_fajle),
    ('личное из неотправленного файла приватного — стоп', p_privatnoe_ne_otpravleno),
    ('личное пунктом «1. » в приватном — стоп', p_punkt_s_nomerom),
    ('пометка с двумя пробелами — стоп', pometka('доступ' + ':  приватное')),
    ('пометка пунктом списка — стоп', pometka('- доступ' + ': приватное')),
    ('пометка цитатой, жирная — стоп', pometka('> **доступ' + ':** приватное')),
    ('телефон с восьмёркой — стоп', tajna('телефон', '8 (9' + '12) 345-67-89')),
    ('токен GitHub другого рода — стоп', tajna('токен GitHub', 'gh' + 'o_' + 'a1' * 18)),
    ('ключ Яндекса другого рода — стоп', tajna('ключ Яндекса', 'y0' + '_' + 'a1' * 12)),
    ('ключ Google — стоп', tajna('ключ Google', 'AI' + 'za' + 'a1' * 17 + 'b')),
    ('ключ AWS — стоп', tajna('ключ AWS', 'AK' + 'IA' + 'A1B2C3D4E5F6G7H8')),
    ('токен Telegram — стоп', tajna('токен Telegram', '1234567890' + ':' + 'A1' * 18)),
    ('после «не знаю» копия цела', p_ne_znayu_kopiya_cela),
    ('проверка идёт две секунды — можно', p_medlennaya_proverka),
    ('чужие настройки git в окружении не мешают', p_chuzhie_nastrojki_git),
    ('оба дописали журнал без перевода строки в конце — обе строки', p_zhurnal_bez_perevoda)]

POKAZAT = (p_obychnaya, p_oba_v_zhurnal, p_spor_v_prostom, p_vremya_vperedi, p_kopiya_iz_dnevnika, p_github_otklonil)

# ---------- поломки: имя, что в тексте замка, на что ----------
VSEGDA_DA = {'znakomyj': '[]', 'spokojno': '[]', 'neotpravlennye': '[]', 'bezymyannye': '[]', 'tolko_dopisali': 'True',
             'v_zhurnale': 'True', 'vperedi_chasov': '[]', 'tajny': '[]', 'pometki': '[]', 'net_soseda': '[]', 'kopii': '[]',
             'ne_proshla': '[]', 'soshlos': 'True', 'ne_menyalas': 'True'}
PRAVKI = [
    ('нечем запустить — пропустить', 'if kod is None:\n        bedy = [', 'if kod is None:\n        bedy = [] and ['),
    ('упавшую проверку — пропустить', 'elif kod != 0:\n        bedy = [', 'elif kod != 0:\n        bedy = [] and ['),
    ('принудительная отправка', "['push', '-q', 'origin']", "['push', '-q', '--force', 'origin']"),
    ('время индекса потерять', 'shutil.copy2(', 'shutil.copyfile('),
    ('§ 4 — весь README', "'## 4. Журнал решений'}", 'None}'),
    ('новый раздел в споре можно', ' and not razdel(novoe)', ''),
    ('двойники не убирать', '[s for s in chasti[2] if s not in chasti[0]]', 'chasti[2]'),
    ('моя строка первой', 'itog += chasti[0] + [s for s in chasti[2] if s not in chasti[0]]', 'itog += chasti[2] + chasti[0]'),
    ('январь и декабрь не различать', 'dt.timedelta(days=180)', 'dt.timedelta(days=9999)'),
    ('негодный день пропускать', 'kogda is None or ', 'kogda is not None and '),
    ('время смотреть во всех разделах', ' != nuzhen:\n            m = None', ' != nuzhen:\n            pass'),
    ('навыки считать личным', r"r'^navyki/|\.py$'", r"r'\.py$'"),
    ('программы считать личным', r"r'^navyki/|\.py$'", "r'^navyki/'"),
    ('.py в середине имени — тоже программа', r"r'^navyki/|\.py$'", r"r'^navyki/|\.py'"),
    ('черту таблицы считать личным', r" and re.search(r'\w', s)", ''),
    ('любая короткая строка — личное', 'if len(s) >= DLINA and re', 'if len(s) >= 5 and re'),
    ('слова коммита не смотреть', 'stroki + slova', 'stroki'),
    ('личное искать и в приватном', 'if imya == OTKRYTYJ:', 'if True:'),
    ('пустые слова можно', '[] if soobshchenie.strip() else', '[] if True else'),
    ('начатое слияние не видеть', "('MERGE_HEAD', 'CHERRY_PICK_HEAD', 'rebase-merge', 'rebase-apply')", '()'),
    ('ветку не смотреть', 'if vetka != GLAVNAYA:', 'if False:'),
    ('не ответил GitHub — просто стоп', 'elif kod == 0 or not tam:', 'elif kod == 0:'),
    ('не сошлось после приёма — просто стоп', 'elif kod == 0 or not tam:', 'elif not tam:'),
    ('запас не хранить', "    git(rep, 'update-ref', 'refs/otpravka/moyo', moj)", '    #'),
    ('временную папку не убирать', "zapusk(['git', 'worktree', 'remove', '--force', str(papka)], rep)", 'pass'),
    ('проверять мою копию, а не слитое', "for s in proverka[2]], papka)", 'for s in proverka[2]], rep)'),
    ('Пролог нужен всегда', 'if not p[1] or any(re.search(p[1], f) for f in fajly)', 'if True'),
    ('Пролог не нужен никогда', 'if not p[1] or any(re.search(p[1], f) for f in fajly)', 'if not p[1]'),
    # дописано по чужой проверке 069 (GLM, 26.12): десять его поломок и поломки новых условий
    ('новые файлы не осматривать', "'diff', '--name-only', '--no-renames'", "'diff', '--name-only', '--diff-filter=M', '--no-renames'"),
    ('неотправленное в приватном не читать', "'ls-files', '-z', '-co'", "'ls-files', '-z', '-c'"),
    ('телефон только с +7', r'(\+7|8)[ (-]*9', r'(\+7)[ (-]*9'),
    ('токен GitHub только ghp_', 'gh[pousr]_', 'gh[p]_'),
    ('ключ Яндекса только AQVN', r'|y0_[\w-]{20,}', ''),
    ('пометка только с одним пробелом', r"r'доступ:[*\s]*приватн'", "r'доступ:[*]* ?приватн'"),
    ('пометку в списке не видеть', 're.match(POMETKA, golaya(s))', 're.match(POMETKA, s)'),
    ('имя — подстрока', "fajl == n.rstrip('/') or fajl.startswith(n.rstrip('/') + '/')", 'n in fajl'),
    ('после «не знаю» копию обновлять', '    if kod == 0:\n        otchet.append(obnovit(', '    if kod != 1:\n        otchet.append(obnovit('),
    ('срок проверки — секунда', 'srok=600', 'srok=1'),
    ('чужие настройки git оставить', "('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_PREFIX')", '()'),
    ('спор печатает строки', 'правили двое. Решать человеку.', 'правили двое. {chasti}'),
    ('время печатает всю запись', 'в записи: {m[0]}', 'в записи: {s}'),
    ('время только через пробел', r'[*~]*[,\s]\s*[≈~*]*\s*(\d\d):', r' (\d\d):'),
    ('«≈» перед временем не понимать', r'\s*[≈~*]*\s*(\d\d):', r'\s*(\d\d):'),
    ('беда после отправки — стоп', 'except (Stop, OSError) as beda:', 'except ZeroDivisionError as beda:'),
    ('файл после git add не замечать', "'--cached', '--others'", "'--others'"),
    ('имя из команды не приводить', '[ot_kornya(rep, n) for n in slova[1:]]', 'slova[1:]'),
    ('номер пункта не срезать', r"re.sub(r'^\d+[.)]\s+', '', s.strip(' \t\r|>*-#'))", r"s.strip(' \t\r|>*-#')"),
    ('перевод строки в журнал не добавлять', 's_perevodom(fajl, v[1])', 'v[1]'),
    *[(f'тайну «{v}» не искать', f"    '{v}': r'", f"    '{v}': r'(?!)") for v in
      ('закрытый ключ', 'токен GitHub', 'ключ sk-', 'ключ Яндекса', 'ключ Google', 'ключ AWS', 'токен Telegram', 'телефон')]]


# proba: одна проба на своём стенде; падение программы — тоже «не сошлось»
def proba(zamok_tekst, delo):
    with tempfile.TemporaryDirectory() as papka:
        try:
            itog = bool(delo(Stend(papka, zagruzit(zamok_tekst))))
        except Exception as beda:  # сломанный замок может упасть где угодно
            print('   упало:', type(beda).__name__, str(beda)[:200], file=sys.stderr)
            itog = False
    return itog


# slomannye: имя поломки → текст сломанного замка
def slomannye(tekst):
    itog = {f'{slovo} → всегда да': tekst.replace("\n\nif __name__ ==", f"\n\n{slovo} = lambda *a: {da}\n\nif __name__ ==")
            for slovo, da in VSEGDA_DA.items()}
    for imya, bylo, stalo in PRAVKI:
        assert tekst.count(bylo) == 1, f'поломка «{imya}» не легла: мест {tekst.count(bylo)}'
        itog[imya] = tekst.replace(bylo, stalo)
    return itog


# kto_zametil: сломанный замок → имя первой упавшей пробы; пусто — никто
def kto_zametil(bityj):
    with contextlib.redirect_stderr(io.StringIO()):
        return next((n for n, delo in PROBY if not proba(bityj, delo)), '')


# polomki: каждую поломку обязана заметить хоть одна проба
def polomki(tekst):
    itog, bitye = [], slomannye(tekst)
    with ProcessPoolExecutor() as rabochie:
        for imya, zametila in zip(bitye, rabochie.map(kto_zametil, bitye.values())):
            print('да ' if zametila else 'НЕТ', imya, '—', zametila or 'никто не заметил', flush=True)
            itog.append(bool(zametila))
    return itog


# proby: все пробы целого замка
def proby(tekst):
    itog = []
    for imya, delo in PROBY:
        itog.append(proba(tekst, delo))
        print('да ' if itog[-1] else 'НЕТ', imya, flush=True)
    return itog


# pokazat: шесть проб вместе с тем, что видит человек
def pokazat(tekst):
    itog = []
    for imya, delo in PROBY:
        if delo in POKAZAT:
            EKRANY.clear()
            itog.append(proba(tekst, delo))
            print(f'\n== {imya}\n' + '\n'.join(EKRANY) + ('\n-> как ждали' if itog[-1] else '\n-> НЕ ТАК'))
    return itog


# glavnoe: пробы или поломки, счёт, код выхода
def glavnoe(slova):
    global OBRAZEC
    delo = {'--polomki': polomki, '--pokazat': pokazat}.get(''.join(slova), proby)
    with tempfile.TemporaryDirectory() as papka:
        OBRAZEC = Path(papka)
        itog = delo(ZAMOK.read_text('utf-8'))
    print(f'Сошлось {sum(itog)} из {len(itog)}')
    return 0 if all(itog) else 1


if __name__ == '__main__':
    sys.exit(glavnoe(sys.argv[1:]))
~~~~

## Файл `kolybel/baza.py`

~~~~python
"""Связка: Пролог - основная база (resheniya.pl), Питон читает её факты, ходит по файлам и пополняет. Учитель 26.12.2026 12:47.
Команды - в iskat.py. Правила вывода живут только в Прологе; что Питон читает связи так же, проверяет iskat.py --proverit."""
import json, os, re, subprocess
from pathlib import Path

BAZA = Path('kolybel/resheniya.pl')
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

# ---------- замок: слова стоят на названной строке ----------
def zamok(uslovie, beda):
    if not uslovie: raise SystemExit('НЕ ЗАПИСАНО: ' + beda)

def bez_pometok(tekst):
    """Пометка <!-- --> - не слова учителя: вместо неё пробелы, номера строк те же. Чистить весь файл, до разрезания:
    пометка бывает длиннее записи. Незакрытая - до конца файла."""
    return re.sub(r'<!--.*?(?:-->|\Z)', lambda m: re.sub(r'[^\n]', ' ', m[0]), tekst, flags=re.S)

def zapis_na_stroke(razrezat, put, stroka):
    """Запись файла, внутри которой лежит эта строка, и какая она в записи по счёту (с нуля)."""
    p = Path(put); zamok(p.is_file(), f'нет файла {put}')
    for _, n, _, t in razrezat(put, bez_pometok(p.read_text('utf-8'))):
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
~~~~

## Файл `kolybel/baza_proverka.py`

~~~~python
"""Проверка замка записи: python3 -I kolybel/baza_proverka.py из корня. Всё - во временной папке, настоящая база не меняется. Код 0 - сошлось."""
import os, shutil, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import baza as B, iskat as I

FAJL = 'zhurnal.md'
TEKST = """# Журнал

первая строка абзаца
учитель 26.12: «делаем именно так, друзья»
длинные слова учителя, которые
кончаются на следующей строке
- 26.12 (учитель): «Да.» - вносим
* пункт со звёздочкой, «пробуем вот это, пожалуй»
* второй пункт

<!-- пометка через пустую строку

учитель: «слова внутри длинной пометки»
- и через пункт: «слова второго пункта пометки»
-->
учитель: «слова после длинной пометки»

учитель: «начинаем на одной строке и
  кончаем на второй, а дальше
  идёт третья строка»
"""
# что, имя, слова, строка, должна ли запись пройти
SLUCHAI = [
    ('слова на своей строке',            'проба1', 'делаем именно так, друзья', 4, True),
    ('слова строкой ниже названной',     'проба2', 'делаем именно так, друзья', 3, False),
    ('слова строкой выше названной',     'проба3', 'делаем именно так, друзья', 5, False),
    ('слова с переносом строки в файле', 'проба4', 'длинные слова учителя, которые', 5, True),
    ('короткое целой цитатой',           'проба5', 'Да', 7, True),
    ('короткое - буква внутри слова',    'проба6', 'а', 7, False),
    ('короткое вне кавычек',             'проба7', 'вносим', 7, False),
    ('слов нет',                         'проба8', 'никогда не делаем', 4, False),
    ('пункт со звёздочкой',              'проба9', 'пробуем вот это, пожалуй', 8, True),
    ('слова соседнего пункта',           'проба10', 'пробуем вот это, пожалуй', 9, False),
    ('имя уже есть',                     'проба1', 'делаем именно так, друзья', 4, False),
    ('длинная пометка: за пустой строкой', 'проба13', 'слова внутри длинной пометки', 13, False),
    ('длинная пометка: в пункте списка', 'проба14', 'слова второго пункта пометки', 14, False),
    ('слова после длинной пометки',      'проба15', 'слова после длинной пометки', 16, True),
    ('слова кончаются на следующей строке', 'проба16', 'начинаем на одной строке и кончаем на второй', 18, True),
    ('слова тянутся на третью строку',   'проба17', 'начинаем на одной строке и кончаем на второй, а дальше идёт', 18, False),
    ('кавычка и обратная черта в сути',  'проба11', 'делаем именно так, друзья', 4, True),
]

def zapisal(imya, slova, stroka):
    sut = r"суть с 'кавычкой' и \ чертой" if imya == 'проба11' else 'суть'
    do = B.BAZA.read_text('utf-8')
    try: B.zapisat(I.razrezat, imya, '2026-12-26', sut, slova, f'{FAJL}:{stroka}', 'статус')
    except SystemExit:
        assert B.BAZA.read_text('utf-8') == do, 'отказ, а база изменилась'
        return False
    return B.prochitat(B.BAZA.read_text('utf-8'))['resheniya'][imya][1:3] == (sut, slova)

def obryv():
    """Запись оборвалась на середине: старая база цела."""
    do, pisat = B.BAZA.read_text('utf-8'), Path.write_text
    def napolovinu(self, t, *a, **k): pisat(self, t[:len(t) // 2], *a, **k); raise OSError('обрыв')
    Path.write_text = napolovinu
    try: B.zapisat(I.razrezat, 'проба12', '2026-12-26', 'суть', 'делаем именно так, друзья', f'{FAJL}:4', 'статус')
    except OSError: pass
    finally: Path.write_text = pisat
    return B.BAZA.read_text('utf-8') == do

def chitaet():
    """Верные записи Пролога, которых Питон раньше не понимал (067, Б1, Б2)."""
    t = "зовут('учитель''s', статус).\nзовут('две\\nстроки', статус).\nзовут('черта \\\\ и \\' тут', статус)."
    return [s for s, _ in B.fakty(t, 'зовут', 2)] == ["учитель's", 'две\nстроки', "черта \\ и ' тут"]

def osobye():
    """Имя файла с чертой и кавычкой; перенос строки в другом слове; дубль имени с непростым фактом; слова в пометке."""
    def zap(imya, put, *eshche):
        do = B.BAZA.read_text('utf-8')
        try: B.zapisat(I.razrezat, imya, '2026-12-26', 'суть', 'слова подлиннее, чем надо', put + ':1', 'статус', *eshche)
        except SystemExit: ok = False
        else: ok = B.prochitat(B.BAZA.read_text('utf-8'))['resheniya'][imya][3] == put
        B.BAZA.write_text(do, 'utf-8'); return ok
    for f in ('a\\b.md', "a'b.md", 'c.md'): Path(f).write_text('учитель: «слова подлиннее, чем надо»\n', 'utf-8')
    Path('d.md').write_text('учитель: <!-- «слова подлиннее, чем надо» -->\n', 'utf-8')
    yield 'файл с обратной чертой в имени', zap('особое', 'a\\b.md')
    yield 'файл с кавычкой в имени', zap('особое', "a'b.md")
    yield 'перенос строки в «зовут» - отказ', not zap('особое', 'c.md', 'зовут=х\n% про: у:статус')
    Path('e.md').write_text('учитель: <!-- «слова подлиннее, чем надо»\n', 'utf-8')
    Path('f.md').write_text('учитель: «слова подлиннее,\u00a0чем надо»\n', 'utf-8')
    yield 'пометка не закрыта - отказ', not zap('особое', 'e.md')
    yield 'неразрывный пробел вместо обычного - отказ', not zap('особое', 'f.md')
    yield 'слова только в пометке <!-- --> - отказ', not zap('особое', 'd.md')
    do = B.BAZA.read_text('utf-8')
    B.BAZA.write_text(do.replace('% про: ', "решили( особое , '2026-12-26', 'суть''s', 'а', 'c.md').\n\n% про: ", 1), 'utf-8')
    yield 'дубль имени - отказ', not zap('особое', 'c.md')
    B.BAZA.write_text(do.replace('% про: ', "% пример: решили(особое, '2026-12-26', 'суть', 'а', 'c.md').\n\n% про: ", 1), 'utf-8')
    yield 'имя только в примечании - запись', zap('особое', 'c.md')
    B.BAZA.write_text(do.replace('% про: ', "  % пример: решили(особое, '2026-12-26', 'суть', 'а', 'c.md').\n\n% про: ", 1), 'utf-8')
    yield 'примечание с пробелами впереди - запись', zap('особое', 'c.md')
    yield 'примечание в конце строки - не факт, % в кавычках - факт', B.fakty("зовут('5 % от', а). % зовут(б, в).", 'зовут', 2) == [('5 % от', 'а')]
    # чужая проверка 069 (GLM, 26.12): примечание /* */ и одинокая кавычка вне атома
    lozh = "% решили(особое, '2026-12-26', 'суть', 'а', 'c.md').\n\n"
    for chto, vstavka in (("/* don't */ не прячет %", "/* don't\n*/\n" + lozh), ('строка "it\'s" не прячет %', '"it\'s".\n' + lozh),
                          ('факт в /* */ - не факт', "/* решили(особое, '2026-12-26', 'суть', 'а', 'c.md'). */\n\n")):
        B.BAZA.write_text(do.replace('% про: ', vstavka + '% про: ', 1), 'utf-8')
        yield chto + ' - ссылка на него отказ', not zap('новое', 'c.md', 'уточняет=особое')
        yield chto + ' - запись', zap('особое', 'c.md')
    yield 'незакрытое /* - до конца файла; /* в кавычках - знаки', B.fakty("зовут('/* а', б).\n/* зовут(в, г).", 'зовут', 2) == [('/* а', 'б')]
    B.BAZA.write_text(do, 'utf-8')
    with tempfile.TemporaryDirectory() as t:   # место вне репозитория (069, находка 3.3; автор 26.12 22:25)
        slova = Path('c.md').read_text('utf-8'); snaruzhi = Path(t) / 'g.md'; snaruzhi.write_text(slova, 'utf-8')
        Path('kod.py').write_text(slova, 'utf-8'); Path('ssylka.md').symlink_to(snaruzhi)
        Path('papka').mkdir(); Path('papka/h.md').write_text(slova, 'utf-8')
        for chto, put in (('выше корня', os.path.relpath(snaruzhi)), ('полный путь', str(Path('c.md').resolve())), ('с ./ впереди', './c.md'),
                          ('не .md', 'kod.py'), ('ссылка наружу', 'ssylka.md')):
            yield f'место: {chto} - отказ', not zap('особое', put)
        yield 'место: папка внутри репозитория - запись', zap('особое', 'papka/h.md')
    yield 'пустое лишнее поле - отказ, а не падение', not zap('особое', 'c.md', '')
    cherta = 'текст\n---\nучитель: «слова подлиннее, чем надо»\n'
    yield 'черта --- в абзаце не сдвигает строки', [(n, t) for _, n, _, t in I.razrezat('ч', cherta)] == [(1, 'текст'), (3, cherta.split('\n')[2])]
    B.BAZA.write_text(do, 'utf-8')

def glavnoe():
    baza = B.BAZA.resolve(); bylo = len(B.prochitat(baza.read_text('utf-8'))['resheniya'])
    with tempfile.TemporaryDirectory() as t:
        os.chdir(t); Path('kolybel').mkdir(); shutil.copy(baza, B.BAZA); Path(FAJL).write_text(TEKST, 'utf-8')
        itog = [(chto, zapisal(i, s, n) == nado) for chto, i, s, n, nado in SLUCHAI]
        itog += [('читает кавычки и переносы как Пролог', chitaet()), *osobye()]
        itog += [('обрыв записи: база цела', obryv()),
                 ('старые решения целы', len(B.prochitat(B.BAZA.read_text('utf-8'))['resheniya']) == bylo + sum(x[4] for x in SLUCHAI))]
        os.chdir(baza.parent)
    for chto, da in itog: print('да ' if da else 'НЕТ', chto)
    return 0 if all(da for _, da in itog) else 1

if __name__ == '__main__': sys.exit(glavnoe())
~~~~
