"""sobrat-och-kartochku: карточка ОЧ на каждый ответ — § 3, 10, 11 рабочей формы (учитель 25.11 02:55: «Берем А-Д»).

Запуск (из корня ii-komanda):  python3 tools/sobrat-och-kartochku.py
Читает komanda/vstavka/claude/03-pravila-och-rabochie.md, пишет komanda/vstavka/claude/03-och-kartochka.md.
Зачем: рабочая форма целиком (~17 тыс. знаков) перечитывалась бы на каждом запросе сессии; карточка — то,
что нужно в каждом ответе. Форма целиком — на воротах (§ 7) и после паузы. Одно знание — одно место (Л28):
карточку руками не править, пересобирать после правки формы.
Код по-фортовски: маленькие слова.
"""
import pathlib
import re

FORMA = pathlib.Path('komanda/vstavka/claude/03-pravila-och-rabochie.md')
KARTOCHKA = pathlib.Path('komanda/vstavka/claude/03-och-kartochka.md')
RAZDELY = ['3', '10', '11']
SHAPKA = ('# Карточка ОЧ — на каждый ответ\n\n'
          '**Собрано программой** `tools/sobrat-och-kartochku.py` из `03-pravila-och-rabochie.md` (§ 3, 10, 11 и пункты [слой 1]); '
          'руками не править. Рабочая форма целиком — на воротах (публикация, каталог, «готово», экспертиза) '
          'и после паузы больше получаса. Расходится с формой — верна форма; с правилами Е.2–Е.7 книги — верны правила.\n\n')


# razdely: текст формы → словарь «номер раздела → текст раздела с заголовком»
def razdely(tekst):
    kuski = re.split(r'(?m)^(?=## \d+\. )', tekst)
    return {re.match(r'## (\d+)\.', k).group(1): k.rstrip() + '\n' for k in kuski if re.match(r'## \d+\. ', k)}


# sloj_1: пункты с меткой [слой 1] из других разделов (учитель 13.12 00:32) — пункт вместе с его строками-продолжениями
def sloj_1(vse):
    punkty = []
    for n, tekst in vse.items():
        if n in RAZDELY:
            continue
        for punkt in re.split(r'(?m)^(?=- )', tekst):
            if '[слой 1]' in punkt and punkt.startswith('- '):
                punkty.append(punkt.rstrip() + f' (форма § {n})')
    return ('## Слой 1 из других разделов\n\n' + '\n'.join(punkty) + '\n') if punkty else ''


# sobrat: шапка, нужные разделы по порядку и слой 1 из остальных
def sobrat(tekst):
    vse = razdely(tekst)
    chasti = [vse[n] for n in RAZDELY] + [x for x in [sloj_1(vse)] if x]
    return SHAPKA + '\n---\n\n'.join(chasti)


if __name__ == '__main__':
    KARTOCHKA.write_text(sobrat(FORMA.read_text(encoding='utf-8')), encoding='utf-8')
    print(f'{KARTOCHKA}: {len(KARTOCHKA.read_text(encoding="utf-8"))} знаков (форма — {len(FORMA.read_text(encoding="utf-8"))})')
