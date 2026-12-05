# Данные урока 3 «Алгоритм Дейкстры» для teacher-workpad (задание 049): пример из dejkstra-primer.json, задачи из zadachi3.json.
# Ответы — только из json; «без X» и «через X» примера — из razbory.md («Экран 3»: без Г — 16, через Ж — 19).
# Каждый ответ пересчитан способом учителя (tablica_uchitelya в dejkstra.py) и должен совпасть.
# Запуск: python3 urok3_dannye.py <папка урока>   (по-фортовски: маленькие слова)
import sys, json, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dejkstra import B, XY, tablica_uchitelya, bez

PAPKA = os.path.dirname(os.path.abspath(__file__))
PRIMER_BEZ, PRIMER_CHEREZ = ['Г', 16], ['Ж', 19]   # razbory.md, «Экран 3», пример (22:07)
VIDY = ['tablica', 'tablica', 'shema', 'shema']    # задачи: 2 ненаправленных таблицей (как в ОГЭ), 2 направленных схемой

def chitat(f):
    return json.load(open(os.path.join(PAPKA, f)))

def dugi(z):
    # {(a, b): цена} — как в dejkstra.py
    return {(k[0], k[1]): w for k, w in z['ves'].items()}

def odin_raz(z):
    # ненаправленное ребро — один раз, буквы по порядку (как в razbory.md: «АБ8 АВ1 …»)
    return {k: w for k, w in z['ves'].items() if z['napravlen'] or B.index(k[0]) < B.index(k[1])}

def uchitel(z, vid=None, x=None):
    # ответ способом учителя: обычный, без x, через x
    v = dugi(z)
    return tablica_uchitelya(bez(v, x) if vid == 'bez' else v, 'А', 'З', x if vid == 'cherez' else None)[1]

def graf(z, vid, b, c):
    # граф урока: ответы из json сверены со способом учителя
    assert (uchitel(z), uchitel(z, 'bez', b[0]), uchitel(z, 'cherez', c[0])) == (z['dlina'], b[1], c[1]), (z['put'], b, c)
    return dict(uzly=B, xy={u: list(XY[u]) for u in B}, ves=odin_raz(z), napravlen=z['napravlen'], start='А', cel='З', vid=vid,
                put=z['put'], otvety=dict(vse=z['dlina'], bez=b, cherez=c))

def slovo(imya_, chto, dannye):
    # слово JS: строка «имя: что делает», данные одной строкой, один return (учитель 04.12: «Сделать из них слова»)
    return ('// %s: %s\nfunction %s() {\n  return %s;\n}\n' % (imya_, chto, imya_, json.dumps(dannye, ensure_ascii=False)))

def slova(p, zz):
    o = ['// Собрано программой ii-komanda komanda/chernoviki/teacher-workpad/9-grafy-derevya/urok3_dannye.py',
         '// из dejkstra-primer.json и zadachi3.json — руками не править. ves — цены рёбер (ненаправленное — один раз).',
         slovo('primer', 'пример (razbory.md, Экран 3): направленный граф схемой и таблицей; 13, без Г — 16, через Ж — 19', p)]
    o += [slovo('zadacha%d' % i, 'задача 3-%d из zadachi3.json (%s)' % (i, 'таблицей' if z['vid'] == 'tablica' else 'схемой'), z) for i, z in enumerate(zz, 1)]
    o.append('window.DANNYE_URKA = { primer: primer(), zadachi: [%s] };\n' % ', '.join('zadacha%d()' % i for i in range(1, len(zz) + 1)))
    return '\n'.join(o)

if __name__ == '__main__':
    p = graf(chitat('dejkstra-primer.json'), 'oba', PRIMER_BEZ, PRIMER_CHEREZ)
    zz = [graf(z, vid, z['bez'], z['cherez']) for z, vid in zip(chitat('zadachi3.json'), VIDY)]
    assert [z['napravlen'] for z in zz] == [False, False, True, True] and p['napravlen']
    assert [(z['otvety']['vse'], z['otvety']['bez'], z['otvety']['cherez']) for z in zz] == [
        (15, ['В', 20], ['Е', 17]), (6, ['Б', 9], ['Г', 12]), (7, ['Г', 10], ['Ж', 11]), (22, ['Б', 25], ['Е', 29])]   # razbory.md, «Задачи экрана 3»
    open(os.path.join(sys.argv[1], 'dannye.js'), 'w').write(slova(p, zz))
    print('пример', p['otvety'], '| задачи', [z['otvety'] for z in zz])
