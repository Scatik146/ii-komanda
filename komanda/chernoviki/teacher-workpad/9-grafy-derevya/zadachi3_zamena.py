# Заменить 3-2 (учитель 22:15: «Нужно разнообразие» — 3-1 и 3-2 похожи)
import json, sys; sys.path.insert(0, '.')
from dejkstra import *
vse = json.load(open('zadachi3.json'))
zan = {13, 16, 19} | {v for j, q in enumerate(vse) if j != 1 for v in (q['dlina'], q['bez'][1], q['cherez'][1])}
for seed in range(3000, 6000):
    z = podobrat(seed, False, zan)
    if not z or z['put'].startswith('АВ') or z['ves'].get('АВ') == 1: continue
    ves = {(k[0], k[1]): w for k, w in z['ves'].items()}
    bz, cz = varianty(ves, z['dlina'])
    par = [(b, c) for b in bz for c in cz if b[0] != c[0] and b[0] not in 'ВЕ' and c[0] not in 'ВЕ'
           and len({z['dlina'], b[1], c[1]}) == 3 and not ({b[1], c[1]} & zan)]
    if par: break
assert par
z['bez'], z['cherez'] = par[0]; z['sobytiya'] = sobytiya(ves, 'А', 'З'); vse[1] = z
json.dump(vse, open('zadachi3.json', 'w'), ensure_ascii=False); svg(z, 'zadacha3-2.svg')
print('3-2 | рёбер', z['rebra'], '| ответ', z['dlina'], z['put'], '| без', z['bez'], '| через', z['cherez'],
      '| жадный', z['zhadnyj'][0], '| сносы/равн.сумм/улучш./равн.мин', z['sobytiya'])
print(tablica(z))
