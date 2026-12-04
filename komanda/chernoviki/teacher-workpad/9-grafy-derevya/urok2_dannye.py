# Данные урока 2 «Волновой алгоритм» для teacher-workpad (задание 049): граф 4×4 и лабиринт 6×6 из volna.json,
# задачи из zadachi2.json. Ответы — только из json; сверка с razbory.md («Экран 2», «Задачи экрана 2») и волной volna.py.
# Запуск: python3 urok2_dannye.py <папка урока>   (по-фортовски: маленькие слова)
import sys, json, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from volna import BUKVY, imya, volna

PAPKA = os.path.dirname(os.path.abspath(__file__))

def chitat(f):
    return json.load(open(os.path.join(PAPKA, f)))

def nazvanie(vid, k, n):
    # имя вершины: буква графа или шахматное имя комнаты
    return BUKVY[k] if vid == 'graf' else imya(k, n)

def set_rebra(rebra):
    return {frozenset(e) for e in rebra}

def dalnyaya(ch):
    # [имя, шагов]: комната с наибольшим числом (одна)
    m = max(ch.values()); far = [k for k in ch if ch[k] == m]
    assert len(far) == 1, far
    return [far[0], m]

def iz_volny(vid, n, d):
    # граф/лабиринт из volna.json: ключи-номера → имена; волна заново — должна совпасть с json
    ch = {nazvanie(vid, int(k), n): v for k, v in d['ch'].items()}
    ch2, _ = volna(n, set_rebra(d['rebra']), d['start'])
    assert {nazvanie(vid, k, n): v for k, v in ch2.items()} == ch
    return dict(vid=vid, n=n, rebra=d['rebra'], start=nazvanie(vid, d['start'], n), ch=ch)

def graf4(d):
    g = iz_volny('graf', 4, d)
    _, v = volna(4, set_rebra(d['rebra']), d['start'])
    volny = ' '.join(''.join(BUKVY[k] for k in x) for x in v)
    assert (g['start'], len(d['rebra']), volny) == ('Е', 19, 'Е БКД АПИЛ НРМ ЗС ГЖ В'), (g['start'], volny)
    return g

def labirint6(d):
    g = iz_volny('labirint', 6, d)
    g['sunduk'], g['shagov'] = dalnyaya(g['ch'])
    po_volnam = [sum(1 for x in g['ch'].values() if x == s) for s in range(0, g["shagov"] + 1)]
    assert (g['start'], g['sunduk'], g['shagov'], len(d['rebra']), po_volnam) == ('В3', 'Д3', 8, 40, [1, 3, 5, 7, 8, 5, 3, 3, 1])
    return g

def zadacha(z):
    g = dict(vid='labirint', n=6, rebra=z['rebra'], start=z['start'], ch=z['ch'], sunduk=z['sunduk'], shagov=z['shagov'])
    assert dalnyaya(z['ch']) == [z['sunduk'], z['shagov']] and len(z['rebra']) == 40
    return g

def slovo(imya_, chto, dannye):
    # слово JS: строка «имя: что делает», данные одной строкой, один return (учитель 04.12: «Сделать из них слова»)
    return ('// %s: %s\nfunction %s() {\n  return %s;\n}\n' % (imya_, chto, imya_, json.dumps(dannye, ensure_ascii=False)))

def slova(d):
    o = ['// Собрано программой ii-komanda komanda/chernoviki/teacher-workpad/9-grafy-derevya/urok2_dannye.py',
         '// из volna.json и zadachi2.json — руками не править. rebra — номера вершин 0…n²−1 по строкам; ch — числа волны.',
         slovo('graf4', 'граф 4×4 (razbory.md, Экран 2): вершины А…С по строкам, старт Е', d['graf4']),
         slovo('labirint6', 'лабиринт 6×6 (razbory.md, Экран 2): старт В3, сундук Д3, 8 шагов', d['labirint6'])]
    o += [slovo('zadacha%d' % i, 'лабиринт задачи 2-%d из zadachi2.json' % i, z) for i, z in enumerate(d['zadachi'], 1)]
    o.append('window.DANNYE_URKA = { graf4: graf4(), labirint6: labirint6(), zadachi: [%s] };\n'
             % ', '.join('zadacha%d()' % i for i in range(1, len(d['zadachi']) + 1)))
    return '\n'.join(o)

if __name__ == '__main__':
    v = chitat('volna.json'); zz = chitat('zadachi2.json')
    d = dict(graf4=graf4(v['g4']), labirint6=labirint6(v['l6']), zadachi=[zadacha(z) for z in zz])
    assert [(z['start'], z['sunduk'], z['shagov']) for z in d['zadachi']] == [('А1', 'Д6', 11), ('Г6', 'В1', 10), ('Г3', 'А1', 9)]
    open(os.path.join(sys.argv[1], 'dannye.js'), 'w').write(slova(d))
    print('граф', d['graf4']['start'], '| лабиринт', d['labirint6']['start'], d['labirint6']['sunduk'], d['labirint6']['shagov'],
          '| задачи', [(z['start'], z['sunduk'], z['shagov']) for z in d['zadachi']])
