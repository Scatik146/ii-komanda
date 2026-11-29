# schet.py: пересчёт чисел урока 9 кл. № 11 «Эмулятор чат-бота» (сверка § 3, черновик GLM)
import re

MASTERA = ['Анна', 'Лена', 'Олег']
USLUGI = ['стрижка', 'окрашивание', 'маникюр']
PRAJS = [[1000, 3000, 1500], [700, 2000, 1100], [800, 2500, 1300]]
ZVEZDA = {'стрижка': 'Анна', 'окрашивание': 'Олег', 'маникюр': 'Анна'}
STOP = {'меня', 'мою', 'мне', 'нашу', 'вас', 'если', 'можно', 'есть', 'какая'}
DANNYE = ('анн', 'лен', 'олег', 'стриж', 'окраш', 'маник', 'понед', 'вторн', 'сред', 'четв', 'пятн', 'субб', 'завтр')

# osnovy: основы слов фразы (4 буквы), без коротких слов, данных и чисел
def osnovy(fraza):
    slova = re.findall(r'[а-яё]+', fraza.lower().replace('ё', 'е'))
    vse = [s[:4] for s in slova if len(s) > 2 and s not in STOP and not s.startswith(DANNYE)]
    return vse

# obuchit: для каждой метки — множество основ её фраз
def obuchit(nabor):
    model = {}
    for fraza, metka in nabor:
        model.setdefault(metka, set()).update(osnovy(fraza))
    return model

# ugadat: метка с наибольшим числом совпавших основ; ничья или 0 — None
def ugadat(model, fraza):
    schet = {m: len(set(osnovy(fraza)) & o) for m, o in model.items()}
    luchshee = max(schet.values())
    pobediteli = [m for m, s in schet.items() if s == luchshee]
    otvet = pobediteli[0] if luchshee > 0 and len(pobediteli) == 1 else None
    return otvet, schet

BAZA = [('Запишите меня к Анне на стрижку во вторник в 14:00', 'записаться'),
        ('Отмените мою запись к Анне на вторник', 'отменить'),
        ('Сколько стоит стрижка у Лены?', 'узнать цену'),
        ('Хочу к Лене на окрашивание в пятницу в 18:00', 'записаться'),
        ('Не смогу прийти к Лене в пятницу, отмените', 'отменить')]
ZV = [('А сколько берёт Олег за окрашивание?', 'узнать цену'),
      ('Можно к Олегу на маникюр в субботу в 12:00?', 'записаться'),
      ('Передумала на маникюр к Анне, снесите запись', 'отменить'),
      ('Хочу записаться к Олегу на стрижку, есть место завтра в 15:00?', 'записаться'),
      ('Цена маникюра у Анны какая?', 'узнать цену')]
TEST = [('Передумала, нашу запись к Лене на четверг можно снести?', 'отменить'),
        ('Сколько возьмёт Олег, если подкрасить корни?', 'узнать цену'),
        ('Хочу к Анне на маникюр, найдётся окошко в четверг в 16:00?', 'записаться'),
        ('Не получится прийти в субботу, уберите меня из записи', 'отменить'),
        ('Почём у вас маникюр?', 'узнать цену')]

def popadaniya(nabor):
    model = obuchit(nabor)
    stroki = [(f, m, *ugadat(model, f)) for f, m in TEST]
    return sum(1 for f, m, o, s in stroki if o == m), stroki

print('Этапы 3+6+3+4+12+4+5+2+1 =', sum([3, 6, 3, 4, 12, 4, 5, 2, 1]))
print('Сочетаний мастер×услуга:', len(MASTERA) * len(USLUGI))
for u, m in [('стрижка', 'Лена'), ('маникюр', 'Анна')]:
    i, j = MASTERA.index(m), USLUGI.index(u)
    print(f'Ошибка 2: {u} у {m}: верно {PRAJS[i][j]}, бот [+1][+1] → {USLUGI[(j+1)%3]} у {MASTERA[(i+1)%3]} = {PRAJS[(i+1)%3][(j+1)%3]}')
for imya, nabor in [('5 фраз', BAZA), ('10 фраз (★)', BAZA + ZV)]:
    print(imya, 'метки:', {m: sum(1 for _, x in nabor if x == m) for m in {x for _, x in nabor}})
    n, stroki = popadaniya(nabor)
    print(f'  попаданий {n} из {len(TEST)}')
    for f, m, o, s in stroki:
        print('   ', 'да ' if o == m else 'нет', f, '→', o, s)
# ошибка разметки: «отменить» и «записаться» перепутаны в фразе 2
plohoj = [BAZA[0], (BAZA[1][0], 'записаться')] + BAZA[2:]
print('5 фраз, одна метка неверна: попаданий', popadaniya(plohoj)[0])
