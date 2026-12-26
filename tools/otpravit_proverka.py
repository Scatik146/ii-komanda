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


# chuzhoj_vyvod: упавшая проверка печатает тайну; в моём стопе её нет ни целиком, ни куском
def chuzhoj_vyvod(tajna_zdes, kusok):
    def proba(st):
        st.zamok.PROVERKI['ii-komanda'].append(('болтливая', '', ['python3', '-c', f'print({tajna_zdes!r}); raise SystemExit(3)']))
        zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
        kod, ekran = pusk(st)
        return kod == 1 and 'болтливая' in ekran and kusok not in ekran
    return proba


def p_otvet_github_s_tajnoj(st):
    token = 'gh' + 'p_' + 'a1' * 18
    kryuk(st, 'pre-receive', f'echo {token}; exit 1')
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    kod, ekran = pusk(st)
    return kod == 1 and 'GitHub не принял' in ekran and token not in ekran


def p_uborka_ne_udalas(st):
    staroe = git(st.gh, 'rev-parse', 'main')

    class Upryamaya(tempfile.TemporaryDirectory):  # после отправки временная папка не убирается
        def cleanup(self):
            super().cleanup()
            if git(st.gh, 'rev-parse', 'main') != staroe and not self._ignore_cleanup_errors:
                raise OSError('папка занята')
    st.zamok.tempfile = types.SimpleNamespace(TemporaryDirectory=Upryamaya)
    zamenit(st.moj, 'prosto.txt', 'пять', 'ПЯТЬ')
    kod, ekran = pusk(st)
    return kod == 0 and 'Отправлено' in ekran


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
    ('оба дописали журнал без перевода строки в конце — обе строки', p_zhurnal_bez_perevoda),
    # дописано по чужой проверке 071 (DeepSeek, 26.12)
    ('пометка после номера, жирная — стоп', pometka('1. **доступ' + ':** приватное')),
    ('токен в выводе упавшей проверки закрыт', chuzhoj_vyvod('gh' + 'p_' + 'a1' * 18, 'a1a1a1')),
    ('токен на границе обрезки закрыт', chuzhoj_vyvod('gh' + 'p_' + 'a1' * 18 + ' ' + 'я' * 480, 'a1a1a1')),
    ('закрытый ключ закрыт весь', chuzhoj_vyvod('-----BEGIN ' + 'RSA PRIVATE KEY-----\n' + 'Zz9' * 20 + '\n-----END', 'Zz9Zz9')),
    ('токен в ответе GitHub закрыт', p_otvet_github_s_tajnoj),
    ('временная папка не убралась после отправки — код 0', p_uborka_ne_udalas)]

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
    ('знаки после номера не срезать', r").strip(' \t\r|>*-#')", ')'),
    ('чужой вывод не закрывать', "f'<{vid}>', tekst)", "lambda m: m[0], tekst)"),
    ('закрывать после обрезки', '    for vid, obrazec in TAJNY.items():\n        do_kontsa', '    tekst = tekst.strip()[-n:]\n    for vid, obrazec in TAJNY.items():\n        do_kontsa'),
    ('от закрытого ключа закрывать только начало', "if vid == 'закрытый ключ'", 'if False'),
    ('ответ GitHub не закрывать', 'ещё раз.\\n  {konec(beda, 400)}', 'ещё раз.\\n  {beda}'),
    ('сбой уборки — падение', 'ignore_cleanup_errors=True', ''),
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
