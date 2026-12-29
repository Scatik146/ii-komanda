"""Собирает документы 079 из verdikty.py, zamechaniya.json и resheniya.py.
Запуск: python3 -I komanda/zadaniya/proverki/079/sobrat.py (из корня ii-komanda). Готовые .md и verdikty.pl руками не править."""
import json, sys
from collections import Counter
from pathlib import Path
TUT = Path(__file__).resolve().parent; sys.path.insert(0, str(TUT))
from verdikty import V, RESH
from resheniya import R
import pravki
Z = {z['id']: z for z in json.loads((TUT/'zamechaniya.json').read_text(encoding='utf8'))}
SHAPKA = '<!-- собрано sobrat.py, руками не править -->\n'
VIDY = {'Р': 'обвинение', 'О': 'ошибка', 'Н': 'неясно', 'Я': 'язык'}
kod = lambda k: V[k][0]
vid = lambda k: VIDY[k.split('.')[1][0]]
# koren: по цепочке дублей до главного пункта
def koren(k): return koren(kod(k)[2:]) if kod(k).startswith('Д:') else k
kletka = lambda s: ' '.join(s.split()).replace('|', '\\|')
spisok = lambda ks: ', '.join(ks) or 'нет'
S = {f: f.read_text(encoding='utf8') for f in pravki.FAILY}
BEDY, GDE = pravki.sverit(S)
# mesto: файл и строка первой замены
def mesto(k, i): f, n = GDE[k][i][0]; return str(f.relative_to('logika/kniga')), n
def resheniya():
    t = [SHAPKA, '# Решения автора: 14 вопросов\n\nПо одному. Отвечать можно коротко: «В1 да». Ничего в книгу не внесено.\n']
    for n, imya, cena, sut, rek, ranshe, primer in R:
        kto = [k for k in V if kod(koren(k)) == n]
        t.append(f'\n## {n}. {imya}\n\n**Что не так.** {sut}\n\n**Пример.** {primer}\n\n**Рекомендую.** {rek} Цена ошибки: {cena}.\n\n**Раньше.** {ranshe}\n\nПункты оппонента: {spisok(kto)}.\n')
        for i, z in enumerate(RESH.get(n, [])):
            f, s = mesto(n, i)
            t.append(f'\n`{f}`, строка {s}\n\nСейчас:\n\n> ' + z[0].replace('\n', '\n> ') + '\n\nСтанет:\n\n> ' + z[1].replace('\n', '\n> ') + '\n')
    return ''.join(t)
def pravki_md():
    po = {}
    for k in V:
        if kod(k) in 'ПФАЯ':
            for i, z in enumerate(V[k][2]): f, s = mesto(k, i); po.setdefault(f, []).append((s, k, z))
    t = [SHAPKA, '# Готовые правки\n\nОтметки: **П** - правка готова; **Ф** - факт, источник я открыла; **А** - факт, источник ещё смотрит Алиса; **Я** - на вкус, можно не брать.\n',
         f'\nВсего замен: {sum(map(len, po.values()))}. Не нравится - назовите номер, и я его пропущу.\n']
    for f in sorted(po):
        t.append(f'\n## {f}\n\n| строка | № | | сейчас | станет | почему |\n|---|---|---|---|---|---|\n')
        t += [f'| {s} | {k} | {kod(k)} | {kletka(z[0])} | {kletka(z[1]) or "(убрать)"} | {kletka(V[k][1])} |\n' for s, k, z in sorted(po[f], key=lambda x: x[0])]
    return ''.join(t)
def ne_vnosim():
    ryad = lambda c: ''.join(f'| {k} | {kletka(Z[k]["now"])[:160]} | {kletka(V[k][1])} |\n' for k in V if kod(k) == c)
    dub = ''.join(f'| {k} | {koren(k)} | {kod(koren(k))} |\n' for k in V if kod(k).startswith('Д:'))
    sh = '| № | место в книге | почему |\n|---|---|---|\n'
    return (SHAPKA + '# Что не вносим, повторы и работы\n\n## Не вносим\n\n' + sh + ryad('О') + '\n## Работы: одной фразой не исправить\n\n' + sh + ryad('Р')
            + '\n## Повторы\n\nОппонент назвал место дважды; решает главный пункт.\n\n| № | главный | его отметка |\n|---|---|---|\n' + dub)
def baza():
    q = lambda s: "'" + ' '.join(s.split()).replace('\\', '\\\\').replace("'", "\\'") + "'"
    otm = lambda k: f'повтор({q(kod(k)[2:])})' if kod(k)[:2] == 'Д:' else f'решает_автор({kod(k)[1:]})' if kod(k)[0] == 'В' else {'П': 'правка', 'Ф': 'факт_открыт', 'А': 'факт_алисе', 'Я': 'вкус', 'О': 'не_вносим', 'Р': 'работа'}[kod(k)]
    f = ''.join(f'замечание({q(k)}, {Z[k]["step"]}, {vid(k)}, {otm(k)}, {q(V[k][1])}).\n' for k in V)
    return '% verdikty.pl - 258 замечаний оппонента и мои вердикты. Собрано sobrat.py, руками не править. Правила - voprosy.pl.\n% замечание: номер, шаг, вид, вердикт, причина.\n' + f
def main():
    if BEDY: print(*BEDY, sep='\n'); return 1
    for imya, t in (('02-RESHENIYA-AVTORA.md', resheniya()), ('03-PRAVKI.md', pravki_md()), ('05-NE-VNOSIM.md', ne_vnosim()), ('verdikty.pl', baza())): (TUT/imya).write_text(t, encoding='utf8')
    c = Counter('Д' if kod(k)[0] == 'Д' else kod(k)[0] for k in V); print(dict(c), sum(c.values()), 'из', len(Z)); return int(set(V) != set(Z))
if __name__ == '__main__': sys.exit(main())
