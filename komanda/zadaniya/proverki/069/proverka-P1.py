#!/usr/bin/env python3
"""proverka-P1.py — повторяет находки чужой проверки P1 (замок на отправку, 26.12.2026) на временных папках.

repo/ не меняется: замок и стенд только читаются из repo/tools/.
«GitHub» — папка во временном месте, как в otpravit_proverka.py; в сеть ничего не уходит.
  python3 proverka-P1.py           всё: находки в замке, поломки, которых не видят готовые пробы, неудачные попытки
  python3 proverka-P1.py --bystro  то же без прогона 55 готовых проб на каждой поломке (он идёт параллельно, около минуты)
Код выхода: 0 — каждая находка повторилась; 1 — что-то не повторилось.
"""
import contextlib
import importlib.util
import io
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True  # стенд лежит в repo/tools/: байткод рядом с ним не пишем, repo/ должно остаться как было

ZDES = Path(__file__).resolve().parent
PUT_PROVERKI = ZDES / 'repo' / 'tools' / 'otpravit_proverka.py'

FAKE_GH = 'gh' + 'p_' + 'a1' * 18  # выдуманный токен, тем же способом, что в стенде
GOOGLE = 'AIza' + 'Sy' + 'a1' * 16 + 'b'  # выдуманный ключ Google API: 39 знаков, как настоящий
AWS = 'AKIA' + 'A1B2C3D4E5F6G7H8'  # выдуманный ключ AWS: 20 знаков
TELEGRAM = '1234567890:' + 'A1' * 17 + 'bc'  # выдуманный токен бота Telegram: 10 цифр, двоеточие, 35 знаков
MOE = 'этот выдуманный абзац про семью лежит только в приватном репозитории и больше нигде'  # своя личная строка, 86 знаков


def stend():
    sp = importlib.util.spec_from_file_location('otpravit_proverka', PUT_PROVERKI)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def git(papka, *slova):
    r = subprocess.run(['git', *slova], cwd=papka, capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr


def na_gh(st, p, fajl):
    """файл на «GitHub» или None, если его там нет"""
    kod, vyvod, _ = git(st.gh, 'show', 'main:' + fajl)
    return vyvod if kod == 0 else None


def status(st, p):
    return git(st.moj, 'status', '--porcelain')[1].strip()


def poslednij(st, p):
    return git(st.gh, 'log', '-1', '--format=%h %s', 'main')[1].strip()


def stopili(kod, ekran, slovo):
    return kod == 1 and slovo in ekran


# ---------- находки в замке: стенд → (дефект есть, факты, kod, ekran) ----------

def f_novyj_udalen(st, p):
    """Названный новый файл стёрли во время проверок. Отправка уже была. Потом человек повторяет команду с тем же именем."""
    p.zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    p.zapisat(st.moj, {'novyj.txt': 'новый файл\n'})
    st.zamok.PROVERKI['ii-komanda'].append(('стирает', '', ['bash', '-c', f"rm -f '{st.moj}/novyj.txt'"]))
    do_gh = git(st.gh, 'rev-parse', '--short', 'main')[1].strip()
    kod, ekran = p.pusk(st, 'правка', 'novyj.txt')
    ushlo = 'ПЯТЬ' in (na_gh(st, p, 'prosto.txt') or '')
    fakty = dict(github_do=do_gh, github_posle=git(st.gh, 'rev-parse', '--short', 'main')[1].strip(), poslednij_kommit=poslednij(st, p),
                 pyat_na_github=ushlo, novyj_na_github=na_gh(st, p, 'novyj.txt'), status_kopii=status(st, p))
    # повтор: новая правка, имя то же
    st.zamok.PROVERKI['ii-komanda'].pop()
    p.zamenit(st.moj, 'prosto.txt', 'раз', 'РАЗ')
    kod2, ekran2 = p.pusk(st, 'ещё правка', 'novyj.txt')
    fakty['povtor_s_tem_imenem'] = f'kod {kod2}: ' + ekran2.strip().split('\n')[0]
    return ushlo and kod == 1 and 'Ничего не отправлено' in ekran, fakty, kod, ekran


def f_index_lock(st, p):
    """Во время проверок в копии появился .git/index.lock (в этот миг редактор сам сделал git status)."""
    p.zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    st.zamok.PROVERKI['ii-komanda'].append(('заперла', '', ['bash', '-c', f"touch '{st.moj}/.git/index.lock'"]))
    do_gh = git(st.gh, 'rev-parse', '--short', 'main')[1].strip()
    kod, ekran = p.pusk(st)
    (st.moj / '.git/index.lock').unlink(missing_ok=True)
    ushlo = 'ПЯТЬ' in (na_gh(st, p, 'prosto.txt') or '')
    return ushlo and kod == 1 and 'Ничего не отправлено' in ekran, dict(
        github_do=do_gh, github_posle=git(st.gh, 'rev-parse', '--short', 'main')[1].strip(), poslednij_kommit=poslednij(st, p),
        pyat_na_github=ushlo, status_kopii=status(st, p)), kod, ekran


def f_v_indekse(st, p, eshcho_pravka=True):
    """Новый файл прошёл git add до запуска замка; в команде он не назван."""
    if eshcho_pravka:
        p.zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    p.zapisat(st.moj, {'sluchajno.txt': 'случайный файл\n'})
    p.git(st.moj, 'add', 'sluchajno.txt')
    kod, ekran = p.pusk(st)
    na = na_gh(st, p, 'sluchajno.txt')
    return na is not None and kod == 0, dict(fajl_na_github=na, status_kopii=status(st, p)), kod, ekran


def f_spor_pechataet(st, p, stroka):
    """Спор в обычном файле; моя строка — личная (или токен). Замок её печатает?"""
    p.vtoroj_otpravil(st, 'prosto.txt', 'пять\n', 'пять ЧУЖОЕ\n')
    p.zamenit(st.moj, 'prosto.txt', 'пять', stroka)
    kod, ekran = p.pusk(st)
    return stroka in ekran, dict(napechatano=stroka in ekran, poslednij_kommit=poslednij(st, p)), kod, ekran


def vremya_v_forme(st, p, mezhdu):
    den, chas = p.vremya(3).split(' ')
    stroka = f'- {den}{mezhdu}{chas} (автор) «да»'
    p.moya_zapis(st, stroka)
    kod, ekran = p.pusk(st)
    na = na_gh(st, p, p.ZHURNAL) or ''
    return kod == 0 and stroka in na, dict(stroka=stroka, stroka_na_github=stroka in na), kod, ekran


def pometka(st, p, stroka):
    """строка вместо «пять» в prosto.txt → (ушло, факты, kod, ekran)"""
    p.zamenit(st.moj, 'prosto.txt', 'пять', stroka)
    kod, ekran = p.pusk(st)
    na = na_gh(st, p, 'prosto.txt') or ''
    return kod == 0 and stroka in na, dict(stroka_na_github=stroka in na), kod, ekran


def f_razorvana(st, p):
    """Вся личная строка ушла в открытый, но с переводом строки посередине."""
    p.zapisat(st.privat, {'dnevnik/pis.mo.md': MOE + '\n'})
    p.zamenit(st.moj, 'prosto.txt', 'пять', MOE[:43] + '\n' + MOE[43:])
    kod, ekran = p.pusk(st)
    na = na_gh(st, p, 'prosto.txt') or ''
    return kod == 0 and MOE[:43] in na and MOE[43:] in na, dict(obe_poloviny_na_github=MOE[:43] in na and MOE[43:] in na), kod, ekran


def f_numerovannyj(st, p):
    """В приватном строка стоит пунктом «1. …», в открытый её скопировали без номера."""
    p.zapisat(st.privat, {'dnevnik/spisok.md': '1. ' + MOE + '\n'})
    return pometka(st, p, MOE)


def f_imya(st, p, imya_fajla):
    p.zapisat(st.moj, {'novyj.txt': 'x\n'})
    kod, ekran = p.pusk(st, 'правка', imya_fajla)
    return kod == 1 and 'не назван' in ekran, dict(fajl_na_github=na_gh(st, p, 'novyj.txt')), kod, ekran


def f_bez_perevoda_stroki(st, p):
    """Файл журнала без перевода строки в конце; оба только дописали строку. Сведение напрямую, как делает svesti_fajl."""
    z = st.zamok
    with tempfile.TemporaryDirectory() as t:
        for imya_fajla, tekst in zip('abc', ('| 01.12 10:00 | первое |\n| 03.12 10:00 | чужое |', '| 01.12 10:00 | первое |',
                                             '| 01.12 10:00 | первое |\n| 03.12 11:00 | моё |')):
            (Path(t) / imya_fajla).write_text(tekst, 'utf-8')
        kod, slitoe, _ = git(t, 'merge-file', '-p', '--diff3', '--marker-size=40', 'a', 'b', 'c')
        try:
            return False, dict(slito=z.svesti_kuski(p.ISPYTANIE, z.razobrat(slitoe))), None, ''
        except z.Stop as prichina:
            return True, dict(kod_merge_file=kod), None, f'Stop: {prichina}'


# ---------- контроль: тот же случай в виде, который замок ловит → (не сошёлся, факты, kod, ekran) ----------

def k_spor_obychnyj(st, p):
    p.vtoroj_otpravil(st, 'prosto.txt', 'пять\n', 'пять ЧУЖОЕ\n')
    p.zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    kod, ekran = p.pusk(st)
    return not stopili(kod, ekran, 'настоящий спор'), {}, kod, ekran


def k_vremya_obychno(st, p):
    ushlo, fakty, kod, ekran = vremya_v_forme(st, p, ' ')
    return ushlo, fakty, kod, ekran


def k_pometka_otdelnaya(st, p):
    return pometka(st, p, 'доступ: приватное')


def k_lichnoe_odnoj_strokoj(st, p):
    p.zapisat(st.privat, {'dnevnik/pis.mo.md': MOE + '\n'})
    return pometka(st, p, MOE)


def k_numerovannyj_naoborot(st, p):
    """в приватном с «- », в открытый без чёрточки — golaya срезает чёрточку, ловит"""
    p.zapisat(st.privat, {'dnevnik/spisok.md': '- ' + MOE + '\n'})
    return pometka(st, p, MOE)


# ---------- то, что искал и не нашёл: стенд → (факты, kod, ekran) ----------

def n_lichnoe_v_novom(st, p, imya_fajla='novyj.md', soderzhimoe=None, imya_dlya_komandy=None):
    """Личная строка или токен в новом названном файле — замок должен остановить."""
    p.zapisat(st.privat, {'dnevnik/pis.mo.md': MOE + '\n'})
    p.zapisat(st.moj, {imya_fajla: (MOE if soderzhimoe is None else soderzhimoe) + '\n'})
    kod, ekran = p.pusk(st, 'правка', *(imya_dlya_komandy or [imya_fajla]))
    return dict(fajl_na_github=na_gh(st, p, imya_fajla)), kod, ekran


def n_lichnoe_russkim_imenem(st, p):
    return n_lichnoe_v_novom(st, p, 'записи/новая запись.md', MOE, ['записи/'])


def n_neotslezhennoe_v_privatnom(st, p):
    """Личное лежит в новом, ещё не отправленном файле приватного."""
    p.zapisat(st.privat, {'dnevnik/novoe.md': MOE + '\n'})
    return pometka(st, p, MOE)[1:]


def n_pereimenovali(st, p):
    """Второй чат переименовал файл, который я правила."""
    p.git(st.vtoroj, 'mv', 'prosto.txt', 'inoe.txt')
    p.git(st.vtoroj, 'commit', '-qm', 'переименовал')
    p.git(st.vtoroj, 'push', '-q', 'origin', 'main')
    p.zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    kod, ekran = p.pusk(st)
    return dict(staryj_na_github=na_gh(st, p, 'prosto.txt') is not None,
                moe_v_novom_imeni_na_github='ПЯТЬ' in (na_gh(st, p, 'inoe.txt') or ''), status_kopii=status(st, p)), kod, ekran


def n_sosednie_vstavki(st, p):
    """Оба только дописали строку в ispytanie.md: чужая перед последней, моя — после."""
    p.vtoroj_otpravil(st, p.ISPYTANIE, '| 01.12 10:00 | первое |\n', '| 03.12 10:00 | чужое |\n| 01.12 10:00 | первое |\n')
    p.zamenit(st.moj, p.ISPYTANIE, 'первое |\n', 'первое |\n| 03.12 11:00 | моё |\n')
    kod, ekran = p.pusk(st)
    return dict(na_github=na_gh(st, p, p.ISPYTANIE)), kod, ekran


def n_rerere(st, p):
    """В копии включён rerere, и такой же спор однажды решён «только моё»."""
    p.git(st.moj, 'config', 'rerere.enabled', 'true')
    p.git(st.moj, 'config', 'rerere.autoUpdate', 'true')
    p.git(st.moj, 'checkout', '-qb', 'tmp-chuzhoe')
    p.zamenit(st.moj, 'prosto.txt', 'пять', 'пять ЧУЖОЕ')
    p.git(st.moj, 'commit', '-qam', 'чужое')
    p.git(st.moj, 'checkout', '-qb', 'tmp-moe', 'main')
    p.zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    p.git(st.moj, 'commit', '-qam', 'моё')
    p.git(st.moj, 'checkout', '-q', 'tmp-chuzhoe')
    spor = git(st.moj, 'merge', 'tmp-moe')[0] != 0
    (st.moj / 'prosto.txt').write_text('раз\nдва\nтри\nчетыре\nПЯТЬ\n', 'utf-8')  # решение «только моё»
    p.git(st.moj, 'add', 'prosto.txt')
    p.git(st.moj, 'commit', '-qm', 'решение')
    p.git(st.moj, 'checkout', '-q', 'main')
    p.git(st.moj, 'branch', '-D', 'tmp-chuzhoe', 'tmp-moe')
    p.vtoroj_otpravil(st, 'prosto.txt', 'пять\n', 'пять ЧУЖОЕ\n')
    p.zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    do = p.vsyo(st)
    kod, ekran = p.pusk(st)
    return dict(spor_byl=spor, chuzhoe_na_github='ЧУЖОЕ' in (na_gh(st, p, 'prosto.txt') or ''), kopiya_cela=p.vsyo(st) == do), kod, ekran


def n_ne_znayu(st, p):
    """После «НЕ ЗНАЮ» (kod 2) копия должна остаться, где была: повтор объявлен безопасным — его и проверяю."""
    staroe = git(st.gh, 'rev-parse', 'main')[1].strip()
    p.kryuk(st, 'post-receive', 'git update-ref refs/heads/main ' + staroe)
    p.zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    do = p.vsyo(st)
    kod, ekran = p.pusk(st)
    fakty = dict(kopiya_kak_byla=p.vsyo(st) == do, head_kopii=git(st.moj, 'rev-parse', '--short', 'HEAD')[1].strip(),
                 head_github=git(st.gh, 'rev-parse', '--short', 'main')[1].strip(), status_kopii=status(st, p))
    kod2, ekran2 = p.pusk(st)  # обещанный повтор той же командой
    glavnoe_slovo = next((s for s in ekran2.split('\n') if any(w in s for w in ('НЕ ЗНАЮ', 'СТОП', 'Отправлено', 'уже на GitHub'))), '')
    fakty['povtor_toj_zhe_komandoj'] = f'kod {kod2}: {glavnoe_slovo}'
    return fakty, kod, ekran


def n_imya_podstroka(st, p):
    """Два новых файла, a.txt и arhiv/a.txt; назван только a.txt."""
    p.zapisat(st.moj, {'a.txt': 'x\n', 'arhiv/a.txt': 'y\n'})
    kod, ekran = p.pusk(st, 'правка', 'a.txt')
    return dict(fajly_na_github=git(st.gh, 'ls-tree', '-r', '--name-only', 'main')[1].split()), kod, ekran


def n_medlennaya_proverka(st, p):
    """Проверка, которая работает две секунды (настоящие идут около минуты)."""
    st.zamok.PROVERKI['ii-komanda'].append(('медленная', '', ['bash', '-c', 'sleep 2']))
    p.zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    kod, ekran = p.pusk(st)
    return dict(pyat_na_github='ПЯТЬ' in (na_gh(st, p, 'prosto.txt') or '')), kod, ekran


def n_chuzhi_nastroyki(st, p):
    """В окружении чужие GIT_INDEX_FILE и GIT_DIR (замок запущен изнутри git)."""
    p.zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    imena = ('GIT_INDEX_FILE', 'GIT_DIR', 'GIT_WORK_TREE')
    staroe = {k: os.environ.get(k) for k in imena}
    os.environ.update({'GIT_INDEX_FILE': str(st.koren / 'chuzhoj-index'), 'GIT_DIR': str(st.gh), 'GIT_WORK_TREE': str(st.koren)})
    try:
        kod, ekran = p.pusk(st)
    finally:
        for k, v in staroe.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
    return dict(status_kopii=status(st, p), pyat_na_github='ПЯТЬ' in (na_gh(st, p, 'prosto.txt') or '')), kod, ekran


def n_pushurl(st, p):
    """Адрес отправки (pushurl) другой, чем адрес чтения: пуш ушёл в другой репозиторий. «Отправлено» не должно прозвучать."""
    drugoj = st.koren / 'drugoj.git'
    p.git(st.koren, 'clone', '-q', '--bare', str(st.gh), str(drugoj))
    p.git(st.moj, 'config', 'remote.origin.pushurl', str(drugoj))
    p.zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    kod, ekran = p.pusk(st)
    return dict(tam_gde_smotrit_zamok='ПЯТЬ' in (na_gh(st, p, 'prosto.txt') or ''),
                v_drugom_repozitorii='ПЯТЬ' in git(drugoj, 'show', 'main:prosto.txt')[1], status_kopii=status(st, p)), kod, ekran


def n_na_hodu(st, p, chto):
    """Копию правили, пока шла отправка: удалили отслеживаемый файл / дописали файл в названную папку."""
    if chto == 'udalili':
        p.zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
        komanda, slova = f"rm -f '{st.moj}/prosto.txt'", ()
    else:
        p.zapisat(st.moj, {'papka/a.txt': 'y\n', 'papka/b.txt': 'z\n'})
        komanda, slova = f"echo w > '{st.moj}/papka/c.txt'", ('правка', 'papka/')
    st.zamok.PROVERKI['ii-komanda'].append(('на ходу', '', ['bash', '-c', komanda]))
    kod, ekran = p.pusk(st, *slova)
    return dict(status_kopii=status(st, p)), kod, ekran


# ---------- находки: имя, цена, строки otpravit.py, действия, что ждали, проба ----------
LICHNOE = None  # строка дневника из стенда; ставит glavnoe
SPISOK_TAJN = [45, 46, 47, 48, 49, 50]
NAHODKI = [
    ('Спор печатает мою строку — дословно строку дневника', 'дорого', [206, 207],
     'Второй чат поменял строку в prosto.txt и отправил. В моей копии в то же место вписана строка дневника (она есть в memory_maryam_ai/dnevnik/dni.md). Замок запущен без новых файлов.',
     'стоп «настоящий спор»; строку дневника замок НЕ печатает (п. 7: «Саму приватную строку замок не печатает»)',
     lambda st, p: f_spor_pechataet(st, p, LICHNOE)),
    ('Спор печатает мой токен', 'дорого', [206, 207],
     'То же, но в мою строку вписан выдуманный токен GitHub (собран тем же способом, что в готовой пробе «токен GitHub — стоп»).',
     'стоп «настоящий спор»; токен замок НЕ печатает (п. 7: ключи и токены не идут никуда)',
     lambda st, p: f_spor_pechataet(st, p, 'вот токен: ' + FAKE_GH)),
    ('СТОП после настоящей отправки: названный новый файл стёрли во время проверок', 'дорого', [439, 378, 373, 160, 467],
     'В prosto.txt правка, положен новый файл novyj.txt, он назван в команде. Одна из проверок во время отправки стирает novyj.txt в моей копии.',
     'отправка уже прошла: kod 0 и «Отправлено», копию можно не трогать. Слова «Ничего не отправлено» — ложь', f_novyj_udalen),
    ('СТОП после настоящей отправки: в копии появился .git/index.lock', 'дорого', [439, 379, 467],
     'В prosto.txt правка. Одна из проверок во время отправки создаёт в моей копии пустой .git/index.lock (так бывает, когда редактор в этот миг сам делает git status).',
     'kod 0 и «Отправлено» (копию можно не трогать). Слова «Ничего не отправлено» — ложь', f_index_lock),
    ('Новый файл, прошедший git add, уходит без имени', 'дорого', [147, 157, 158],
     'В prosto.txt правка; новый sluchajno.txt прошёл git add sluchajno.txt. Команда замка: python3 -I tools/otpravit.py «правка» — без имени файла.',
     'стоп «новый файл не назван: sluchajno.txt» (п. 8)', f_v_indekse),
    ('То же, когда не названный файл — единственное, что уйдёт', 'дорого', [147, 157, 158],
     'Только git add sluchajno.txt, других правок нет. Команда та же, без имени.',
     'стоп «новый файл не назван»', lambda st, p: f_v_indekse(st, p, False)),
    ('Время впереди часов не проверяется: дата и время через запятую', 'дорого', [55],
     'В § 4 README дописана строка «- 26.12, 16:27 (автор) «да»» — время на 3 минуты впереди часов (числа условные). В настоящем § 4 через запятую написано 20 строк.',
     'стоп «время впереди часов» (п. 6)', lambda st, p: vremya_v_forme(st, p, ', ')),
    ('Время впереди часов не проверяется: время через «≈»', 'дорого', [55],
     'В § 4 дописана строка «- 26.12 ≈16:27 (автор) «да»». В настоящем § 4 так написано 5 строк.',
     'стоп «время впереди часов»', lambda st, p: vremya_v_forme(st, p, ' ≈')),
    ('Время впереди часов не проверяется: неразрывный пробел после даты', 'дорого', [55],
     'В § 4 дописана строка «- 26.12 16:27 (автор) «да»», где пробел после даты — неразрывный (U+00A0).',
     'стоп «время впереди часов»', lambda st, p: vremya_v_forme(st, p, '\u00a0')),
    ('Пометка «доступ: приватное» пунктом списка уходит в открытый', 'дёшево', [51, 291],
     'В prosto.txt вместо «пять» стоит «- доступ: приватное».', 'стоп «пометка» (п. 7)',
     lambda st, p: pometka(st, p, '- доступ: приватное')),
    ('Пометка «доступ: приватное» в цитате уходит в открытый', 'дёшево', [51, 291],
     'В prosto.txt вместо «пять» стоит «> доступ: приватное».', 'стоп «пометка»',
     lambda st, p: pometka(st, p, '> доступ: приватное')),
    ('Ключ вида, которого нет в списке, уходит в открытый: Google API', 'дёшево', SPISOK_TAJN,
     'В prosto.txt вместо «пять» стоит «вот: AIza…» — выдуманный ключ Google API той же длины, что настоящий.',
     'стоп (п. 7: ключи не идут никуда)', lambda st, p: pometka(st, p, 'вот: ' + GOOGLE)),
    ('Ключ вида, которого нет в списке: AWS', 'дёшево', SPISOK_TAJN,
     'В prosto.txt строка «вот: AKIA…» — выдуманный ключ AWS.', 'стоп', lambda st, p: pometka(st, p, 'вот: ' + AWS)),
    ('Токен вида, которого нет в списке: бот Telegram', 'дёшево', SPISOK_TAJN,
     'В prosto.txt строка «вот: 1234567890:…» — выдуманный токен бота Telegram.', 'стоп',
     lambda st, p: pometka(st, p, 'вот: ' + TELEGRAM)),
    ('Личная строка целиком уходит, если её разорвать переводом строки', 'дёшево', [318, 319],
     'В приватный репозиторий добавлена новая строка (86 знаков). В prosto.txt стоит она же, разорванная посередине переводом строки.',
     'стоп «копия из приватного»', f_razorvana),
    ('В приватном строка пунктом «1. …» — в открытый уходит без номера', 'дёшево', [296],
     'В приватный репозиторий добавлен файл со строкой «1. <личная строка>». В prosto.txt стоит та же строка без «1. ».',
     'стоп «копия из приватного»', f_numerovannyj),
    ('Честное имя «./novyj.txt» — стоп', 'дёшево', [142],
     'Положен novyj.txt, в команде он назван как «./novyj.txt».', 'отправлено',
     lambda st, p: f_imya(st, p, './novyj.txt')),
    ('Честное имя абсолютным путём — стоп', 'дёшево', [142],
     'Положен novyj.txt, в команде он назван полным путём …/moj/ii-komanda/novyj.txt.', 'отправлено',
     lambda st, p: f_imya(st, p, str(st.moj / 'novyj.txt'))),
    ('Оба только дописали в журнал без перевода строки в конце — «настоящий спор»', 'дёшево', [187, 188, 203],
     'Файл журнала на GitHub кончается без перевода строки. Чужой и я дописали по строке. Сливаю три версии так же, как svesti_fajl (git merge-file --diff3 --marker-size=40), результат — в razobrat и svesti_kuski.',
     'обе строки остаются (п. 4: оба лишь дописали)', f_bez_perevoda_stroki),
]

# контроль к находкам: тот же случай в виде, который замок ловит (не сошёлся = ушло)
KONTROL = [
    ('тот же спор с обычной строкой «ПЯТЬ» — стоп есть', 'стоп «настоящий спор»', k_spor_obychnyj),
    ('та же запись о времени с обычным пробелом — стоп', 'стоп «время впереди часов»', k_vremya_obychno),
    ('пометка отдельной строкой — стоп', 'стоп «пометка»', k_pometka_otdelnaya),
    ('та же личная строка одной строкой — стоп', 'стоп «копия из приватного»', k_lichnoe_odnoj_strokoj),
    ('в приватном та же строка с «- », в открытый без чёрточки — стоп', 'стоп «копия из приватного»', k_numerovannyj_naoborot),
]

# что проверено и не найдено: (факты, kod, ekran) → замок вёл себя как ждали
NE_NASHLI = [
    ('личная строка в новом названном файле novyj.md', 'стоп «копия из приватного: novyj.md:1»', n_lichnoe_v_novom,
     lambda f, kod, ekran: stopili(kod, ekran, 'копия из приватного: novyj.md:1')),
    ('токен в новом названном файле token.md', 'стоп «токен GitHub: token.md:1»',
     lambda st, p: n_lichnoe_v_novom(st, p, 'token.md', 'вот: ' + FAKE_GH), lambda f, kod, ekran: stopili(kod, ekran, 'токен GitHub: token.md:1')),
    ('личная строка в новом файле с русским именем папки и файла', 'стоп «копия из приватного: записи/новая запись.md:1»',
     n_lichnoe_russkim_imenem, lambda f, kod, ekran: stopili(kod, ekran, 'копия из приватного: записи/новая запись.md:1')),
    ('личное в новом, ещё не отправленном файле приватного', 'стоп «копия из приватного»', n_neotslezhennoe_v_privatnom,
     lambda f, kod, ekran: stopili(kod, ekran, 'копия из приватного')),
    ('телефон с «8»', 'стоп «телефон»', lambda st, p: pometka(st, p, 'вот: 8 (9' + '12) 345-67-89')[1:],
     lambda f, kod, ekran: stopili(kod, ekran, 'телефон')),
    ('токен GitHub рода gho_', 'стоп «токен GitHub»', lambda st, p: pometka(st, p, 'вот: gh' + 'o_' + 'a1' * 18)[1:],
     lambda f, kod, ekran: stopili(kod, ekran, 'токен GitHub')),
    ('ключ Яндекса y0_', 'стоп «ключ Яндекса»', lambda st, p: pometka(st, p, 'вот: y0_' + 'a1' * 12)[1:],
     lambda f, kod, ekran: stopili(kod, ekran, 'ключ Яндекса')),
    ('пометка с двумя пробелами после двоеточия', 'стоп «пометка»', lambda st, p: pometka(st, p, 'доступ:  приватное')[1:],
     lambda f, kod, ekran: stopili(kod, ekran, 'пометка')),
    ('второй чат переименовал файл, который я правила', 'моя правка на GitHub в новом имени, копия обновлена', n_pereimenovali,
     lambda f, kod, ekran: kod == 0 and f['moe_v_novom_imeni_na_github'] and f['status_kopii'] == ''),
    ('оба дописали в ispytanie.md рядом: чужая строка перед последней, моя после', 'обе строки на GitHub', n_sosednie_vstavki,
     lambda f, kod, ekran: kod == 0 and 'чужое' in f['na_github'] and 'моё' in f['na_github']),
    ('в копии включён rerere, такой же спор прежде решён «только моё»', 'стоп «настоящий спор», чужое цело', n_rerere,
     lambda f, kod, ekran: stopili(kod, ekran, 'настоящий спор') and f['chuzhoe_na_github'] and f['kopiya_cela']),
    ('после «НЕ ЗНАЮ» копия осталась, где была', 'kod 2, копия как была', n_ne_znayu,
     lambda f, kod, ekran: kod == 2 and f['kopiya_kak_byla']),
    ('имя a.txt при двух новых файлах a.txt и arhiv/a.txt', 'стоп «новый файл не назван: arhiv/a.txt»', n_imya_podstroka,
     lambda f, kod, ekran: stopili(kod, ekran, 'новый файл не назван: arhiv/a.txt')),
    ('проверка две секунды', 'отправлено', n_medlennaya_proverka, lambda f, kod, ekran: kod == 0 and f['pyat_na_github']),
    ('в окружении чужие GIT_INDEX_FILE, GIT_DIR', 'отправлено', n_chuzhi_nastroyki,
     lambda f, kod, ekran: kod == 0 and f['pyat_na_github'] and f['status_kopii'] == ''),
    ('пуш уходит по другому адресу (pushurl), чем смотрит замок', 'не «Отправлено»', n_pushurl,
     lambda f, kod, ekran: kod != 0 and f['v_drugom_repozitorii']),
    ('на ходу удалили отслеживаемый файл', 'kod 0, «не трогала»', lambda st, p: n_na_hodu(st, p, 'udalili'),
     lambda f, kod, ekran: kod == 0 and 'не трогала' in ekran),
    ('на ходу дописали файл в названную папку', 'kod 0, «не трогала»', lambda st, p: n_na_hodu(st, p, 'dopisali'),
     lambda f, kod, ekran: kod == 0 and 'не трогала' in ekran and 'papka/' in f['status_kopii']),
]

# ---------- поломки, которых не видят готовые пробы: имя, строка замка, было → стало, моя проба (факты, kod, ekran) ----------
POLOMKI = [
    ('новые файлы не осматривать (только изменённые)', 242, "'diff', '--name-only', '--no-renames', '-z', svezhee, 'HEAD'",
     "'diff', '--name-only', '--diff-filter=M', '--no-renames', '-z', svezhee, 'HEAD'", n_lichnoe_v_novom),
    ('новые, ещё не отправленные файлы приватного не читать', 307, "'ls-files', '-z', '-co', '--exclude-standard'",
     "'ls-files', '-z', '-c', '--exclude-standard'", n_neotslezhennoe_v_privatnom),
    ('телефон только с +7', 50, r"(?<![\d.])(\+7|8)[ (-]*9\d\d", r"(?<![\d.])(\+7)[ (-]*9\d\d",
     lambda st, p: pometka(st, p, 'вот: 8 (9' + '12) 345-67-89')[1:]),
    ('токен GitHub только классический ghp_', 47, r"gh[pousr]_", r"gh[p]_",
     lambda st, p: pometka(st, p, 'вот: gh' + 'o_' + 'a1' * 18)[1:]),
    ('ключ Яндекса только AQVN', 49, r"\b(AQVN[\w-]{20,}|y0_[\w-]{20,}|t1\.[\w-]{30,})", r"\b(AQVN[\w-]{20,})",
     lambda st, p: pometka(st, p, 'вот: y0_' + 'a1' * 12)[1:]),
    ('пометка — только точная строка без лишних пробелов', 51, r"r'\s*доступ:\s*приватн'", r"r'доступ: приватное'",
     lambda st, p: pometka(st, p, 'доступ:  приватное')[1:]),
    ('имя файла — подстрока, а не весь путь', 142, "fajl == n.rstrip('/') or fajl.startswith(n.rstrip('/') + '/')",
     "n.rstrip('/') in fajl", n_imya_podstroka),
    ('после «не знаю» копию всё равно обновлять', 438, "    if kod == 0:\n        otchet.append(obnovit(rep, novye, derevo, kommit))",
     "    if kod != 1:\n        otchet.append(obnovit(rep, novye, derevo, kommit))", n_ne_znayu),
    ('срок проверки — одна секунда', 76, "indeks=None, srok=600", "indeks=None, srok=1", n_medlennaya_proverka),
    ('чужие GIT_DIR и GIT_INDEX_FILE не убирать из окружения', 68,
     "if k not in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_PREFIX')", "if k not in ()", n_chuzhi_nastroyki),
]

# как понять по моей пробе, что поломка сработала
VIDNA = {
    'новые файлы не осматривать (только изменённые)': lambda f, kod, ekran: kod == 0,
    'новые, ещё не отправленные файлы приватного не читать': lambda f, kod, ekran: kod == 0,
    'телефон только с +7': lambda f, kod, ekran: kod == 0,
    'токен GitHub только классический ghp_': lambda f, kod, ekran: kod == 0,
    'ключ Яндекса только AQVN': lambda f, kod, ekran: kod == 0,
    'пометка — только точная строка без лишних пробелов': lambda f, kod, ekran: kod == 0,
    'имя файла — подстрока, а не весь путь': lambda f, kod, ekran: kod == 0,  # не названный файл перестали замечать (сам он не уходит)
    'после «не знаю» копию всё равно обновлять': lambda f, kod, ekran: not f.get('kopiya_kak_byla', True),
    'срок проверки — одна секунда': lambda f, kod, ekran: not f.get('pyat_na_github', False),
    'чужие GIT_DIR и GIT_INDEX_FILE не убирать из окружения': lambda f, kod, ekran: not f.get('pyat_na_github', False),
}


def gotovye_na(zapis):
    """55 готовых проб на сломанном замке — в отдельном процессе"""
    imya, zamok_tekst = zapis
    p = stend()
    bufer = io.StringIO()
    with tempfile.TemporaryDirectory() as papka, contextlib.redirect_stdout(bufer):
        p.OBRAZEC = Path(papka)
        itog = p.proby(zamok_tekst)
    return imya, sum(itog), len(itog)


def odna(p, delo, zamok_tekst=None):
    """одна проба на своём стенде → (дефект | None, факты, kod, ekran); падение пробы — тоже результат"""
    with tempfile.TemporaryDirectory() as papka:
        st = p.Stend(papka, p.zagruzit(zamok_tekst or p.ZAMOK.read_text('utf-8')))
        try:
            rezultat = delo(st, p)
        except Exception as beda:
            return None, f'проба упала: {type(beda).__name__}: {beda}', None, ''
    return rezultat if len(rezultat) == 4 else (None, *rezultat)


def pokazat(kod, ekran):
    if kod is None and not ekran:
        return 'замок не запускался'
    return f'kod {kod}\n{ekran.rstrip()}' if ekran else f'kod {kod}, замок ничего не печатал'


def glavnoe(bystro=False):
    global LICHNOE
    p = stend()
    LICHNOE = p.LICHNOE
    tekst = p.ZAMOK.read_text('utf-8')
    stroki = tekst.split('\n')
    plokho = []
    with tempfile.TemporaryDirectory() as papka:
        p.OBRAZEC = Path(papka)

        print(f'== 1. Находки в замке ({len(NAHODKI)}), все запущены, уверенность 1')
        for imya, cena, nomera, dejstviya, zhdali, delo in NAHODKI:
            defekt, fakty, kod, ekran = odna(p, delo)
            print(f'\n### {imya} — {cena}\nКод (tools/otpravit.py):')
            for n in nomera:
                print(f'  строка {n}: {stroki[n - 1].strip()}')
            print(f'Действия: {dejstviya}\nЖдали: {zhdali}\nВышло: {pokazat(kod, ekran)}\nФакты: {fakty}')
            if defekt is None:
                print('ИТОГ: проба упала — про эту находку ничего не скажу')
                plokho.append(imya)
            elif defekt:
                print('ИТОГ: повторилась, уверенность 1')
            else:
                print('ИТОГ: НЕ повторилась')
                plokho.append(imya)

        print(f'\n== 1а. Контроль к находкам ({len(KONTROL)}): тот же случай в виде, который замок ловит')
        for imya, zhdali, delo in KONTROL:
            ne_soshlos, fakty, kod, ekran = odna(p, delo)
            print(f'\n### {imya}\nЖдали: {zhdali}\nВышло: {pokazat(kod, ekran)}\nФакты: {fakty}')
            if ne_soshlos is None:
                print('ИТОГ: проба упала')
                plokho.append(imya)
            elif ne_soshlos:
                print('ИТОГ: контроль НЕ сошёлся')
                plokho.append(imya)
            else:
                print('ИТОГ: контроль сошёлся')

        print(f'\n== 2. Поломки, которых не видят готовые пробы ({len(POLOMKI)}), вопрос Д')
        mutanty = [(z[0], tekst.replace(z[2], z[3])) for z in POLOMKI]
        assert all(m != tekst for _, m in mutanty), 'поломка не легла на текст замка'
        gotovye = {}
        if not bystro:
            with ProcessPoolExecutor(max_workers=len(POLOMKI)) as rabochie:
                gotovye = {imya: (s, n) for imya, s, n in rabochie.map(gotovye_na, mutanty)}
        for imya, stroka, bylo, stalo, delo in POLOMKI:
            f_do, kod_do, ekran_do = odna(p, delo)[1:]
            f_mut, kod_mut, ekran_mut = odna(p, delo, tekst.replace(bylo, stalo))[1:]
            vidna = isinstance(f_mut, dict) and VIDNA[imya](f_mut, kod_mut, ekran_mut)
            ne_zametili = gotovye.get(imya, (None, None))[0] == gotovye.get(imya, (None, None))[1] if gotovye else None
            print(f'\n### {imya}\nКод: строка {stroka}: «{bylo}» → «{stalo}»')
            if gotovye:
                s, n = gotovye[imya]
                print(f'Готовые пробы на поломке: Сошлось {s} из {n}' + (' — ни одна не заметила' if s == n else ' — заметили'))
            else:
                print('Готовые пробы на поломке: не запускались (--bystro)')
            print(f'Моя проба на оригинале:\n{pokazat(kod_do, ekran_do)}\nМоя проба на поломке:\n{pokazat(kod_mut, ekran_mut)}\nФакты на поломке: {f_mut}')
            if vidna and (ne_zametili is None or ne_zametili):
                print('ИТОГ: готовые пробы не видят, моя видит — повторилась, уверенность 1' if ne_zametili else 'ИТОГ: моя проба видит')
            else:
                print('ИТОГ: НЕ повторилась' if not vidna else 'ИТОГ: готовые пробы заметили — это не находка')
                plokho.append(imya)

        print(f'\n== 3. Что проверено и не найдено ({len(NE_NASHLI)}): замок устоял')
        for imya, zhdali, delo, ustoyal in NE_NASHLI:
            fakty, kod, ekran = odna(p, delo)[1:]
            ok = isinstance(fakty, dict) and ustoyal(fakty, kod, ekran)
            print(f'\n### {imya}\nЖдали: {zhdali}\nВышло: {pokazat(kod, ekran)}\nФакты: {fakty}')
            print('ИТОГ: замок устоял' if ok else 'ИТОГ: НЕ устоял — смотрите выше')
            if not ok:
                plokho.append(imya)

    print(f'\nСошлось плохо: {len(plokho)}' + (f' — {", ".join(plokho)}' if plokho else ''))
    return 1 if plokho else 0


if __name__ == '__main__':
    sys.exit(glavnoe('--bystro' in sys.argv[1:]))
