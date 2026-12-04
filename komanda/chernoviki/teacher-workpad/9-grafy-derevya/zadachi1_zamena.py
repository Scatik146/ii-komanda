# Заменить задачи 1 и 3 (учитель 21:31: упростить), задачи 2 и 4 оставить
import json, sys; sys.path.insert(0, '.')
from zadachi1 import podobrat, risunok, peresecheniya
vse = json.load(open('zadachi1.json'))
for z in vse: z['xy'] = {k: tuple(v) for k, v in z['xy'].items()}
for i, n, seed in [(0, 12, 11), (2, 14, 13)]:
    zan = {v for j, q in enumerate(vse) if j != i for v in (q['vse'], q['bez'][1], q['cherez'][2])}
    z = None
    for s2 in range(seed, seed + 6):
        z = podobrat(n, s2, zan, 20, 99)
        if z: break
    assert z, ('не нашлось', i)
    assert z['vse'] == z['perebor'] and z['cherez'][2] == z['cherez_perebor']
    vse[i] = z; risunok(z, f'zadacha1-{i+1}.svg')
for i, z in enumerate(vse, 1):
    D = [(d[0], d[1]) for d in z['dugi']]
    print(i, len(z['uzly']), 'узлов', len(D), 'дуг | пересечений', peresecheniya(z['xy'], D), '| все', z['vse'],
          '| без', z['bez'][0], z['bez'][1], '| через', z['cherez'][0], z['cherez'][2],
          '| входы', ''.join(str(sum(1 for d in z['dugi'] if d[1] == u)) for u in z['uzly'][1:]),
          '| ловушки', ' '.join(z['lovushki']))
json.dump(vse, open('zadachi1.json', 'w'), ensure_ascii=False, indent=1)
