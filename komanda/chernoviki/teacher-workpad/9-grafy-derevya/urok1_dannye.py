# Данные урока 1 «Пути в сети» для teacher-workpad (задание 049): пример set1 + задачи из zadachi1.json.
# Ответы задач — только из json; ответы примера — puti.py, сверка с razbory.md (165 / 15 / 33, зачёркнуто 13).
# Запуск: python3 urok1_dannye.py <папка урока>   (по-фортовски: маленькие слова)
import sys, json, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from puti import chisla, bez_uzla, zacherknut_mimo, perebor

def primer():
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'set1.py')).read()
    ns = {}; exec(src.split("DUGI_DUGOJ")[0].split("from puti import *")[1], ns)
    P, S, XY = ns['P'], ns['S'], ns['XY']
    D = [(a, b) for a in S for b in S[a]]
    uzly = ''.join(u for u in P if u in XY)
    vse = chisla(D, 'А', uzly)['П']; bez = chisla(bez_uzla(D, 'Ж'), 'А', uzly.replace('Ж', ''))['П']
    c = zacherknut_mimo(D, 'К'); cherez = chisla(c, 'А', uzly)['П']
    assert (vse, bez, cherez, len(D) - len(c)) == (165, 15, 33, 13), (vse, bez, cherez, len(D) - len(c))
    assert vse == perebor(D, 'А', 'П')
    return dict(uzly=uzly, dugi=[a + b for a, b in D], xy={u: list(XY[u]) for u in uzly},
                otvety=dict(vse=vse, bez=['Ж', bez], cherez=['К', cherez]))

def zadacha(z):
    assert z['vse'] == z['perebor'] and z['cherez'][2] == z['cherez_perebor']
    return dict(uzly=z['uzly'], dugi=z['dugi'], xy=z['xy'],
                otvety=dict(vse=z['vse'], bez=z['bez'], cherez=[z['cherez'][0], z['cherez'][2]]))

def slovo(imya, chto, dannye):
    # слово JS: строка «имя: что делает», данные одной строкой, один return (учитель 04.12: «Сделать из них слова»)
    return ('// %s: %s\nfunction %s() {\n  return %s;\n}\n' % (imya, chto, imya, json.dumps(dannye, ensure_ascii=False)))

def slova(d):
    o = ['// Собрано программой ii-komanda komanda/chernoviki/teacher-workpad/9-grafy-derevya/urok1_dannye.py',
         '// из set1.py и zadachi1.json — руками не править.',
         slovo('primer', 'сеть примера set1 (razbory.md, Экран 1) и её ответы', d['primer'])]
    o += [slovo('zadacha%d' % i, 'сеть задачи 1-%d из zadachi1.json и её ответы' % i, z) for i, z in enumerate(d['zadachi'], 1)]
    o.append('window.DANNYE_URKA = { primer: primer(), zadachi: [%s] };\n' % ', '.join('zadacha%d()' % i for i in range(1, len(d['zadachi']) + 1)))
    return '\n'.join(o)

if __name__ == '__main__':
    put = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'zadachi1.json')
    d = dict(primer=primer(), zadachi=[zadacha(z) for z in json.load(open(put))])
    tekst = slova(d)
    open(os.path.join(sys.argv[1], 'dannye.js'), 'w').write(tekst)
    print('пример', d['primer']['otvety'], '| задач', len(d['zadachi']), [q['otvety'] for q in d['zadachi']])
