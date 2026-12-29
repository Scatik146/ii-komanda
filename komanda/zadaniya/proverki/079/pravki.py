"""Правки 079 в книгу. Из корня ii-komanda:
python3 -I komanda/zadaniya/proverki/079/pravki.py            - сверить, ничего не меняя
python3 -I komanda/zadaniya/proverki/079/pravki.py vnesti П Ф - внести группы (только после «согласен» автора; решения - по одному: vnesti В1 В2)
python3 -I … vnesti --krome 12.Н2,1.Я3 П Ф Я                  - внести, кроме названных"""
import re, sys
from collections import Counter
from pathlib import Path
TUT = Path(__file__).resolve().parent; KNIGA = Path('logika/kniga')
sys.path.insert(0, str(TUT)); from verdikty import V, RESH
FAILY = [f for d in ('chast-1-bit', 'chast-2-trit') for f in sorted((KNIGA/d).glob('*.md')) if f.name != 'plan.md'] + [KNIGA/'zaklyuchenie.md', KNIGA/'dejstvuyushchie-lica.md']
# obrazec: фраза → образец, где пробел - любой пробел или перевод строки (и отступ списка)
obrazec = lambda s: re.compile(r'\s+'.join(map(re.escape, s.split())))
def najti(teksty, s): return [(f, len(obrazec(s).findall(t))) for f, t in teksty.items() if obrazec(s).search(t)]
VSE = {**V, **{k: (k, 'решение автора', z) for k, z in RESH.items()}}
# SPUTNIKI: правка → проверка книги, которая держит у себя старую фразу: (файл, сейчас, станет)
SPUTNIKI = {'19.Н3': ('logika/kniga/proverka_P4.py', 'за 55 (лучший известный) -\\n757;', 'за 55 (как в статьях, если бы он принимал и −1) - 757;')}
def sputniki(vneseny):
    for k, (f, bylo, stalo) in SPUTNIKI.items():
        if k in vneseny: Path(f).write_text(Path(f).read_text(encoding='utf8').replace(bylo, stalo), encoding='utf8')
def sverit(teksty):
    bedy = [f'спутник {k}: фразы нет в {f}' for k, (f, b, _) in SPUTNIKI.items() if Path(f).read_text(encoding='utf8').count(b) != 1]
    gde = {}
    for k, (kod, _, zam) in VSE.items():
        for z in zam:
            m = najti(teksty, z[0]); n = sum(c for _, c in m); nado = z[2] if len(z) > 2 else 1
            if n != nado: bedy.append(f'{k}: «{z[0][:70]}» - {n} раз, нужно {nado}')
            else: gde.setdefault(k, []).append([(f, teksty[f][:obrazec(z[0]).search(teksty[f]).start()].count('\n') + 1) for f, _ in m])
    return bedy, gde
def main(a):
    teksty = {f: f.read_text(encoding='utf8') for f in FAILY}
    bedy, gde = sverit(teksty)
    print(*bedy, sep='\n'); print(f'правок с заменами: {len(gde)}, замен: {sum(map(len, gde.values()))}, бед: {len(bedy)}')
    if bedy or a[:1] != ['vnesti']: return bool(bedy)
    krome = set(a[a.index('--krome') + 1].split(',')) if '--krome' in a else set(); grup = set(a[1:]) - {'--krome', ','.join(krome)}
    n = Counter()
    for k, (kod, _, zam) in VSE.items():
        if kod not in grup or k in krome: continue
        for z in zam:
            for f in teksty:
                teksty[f], c = obrazec(z[0]).subn(lambda _: z[1], teksty[f]); n[f.name] += c
    for f, t in teksty.items(): f.write_text(t, encoding='utf8')
    sputniki({k for k, (kod, _, _) in VSE.items() if kod in grup and k not in krome})
    print('внесено:', dict(+n)); return 0
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
