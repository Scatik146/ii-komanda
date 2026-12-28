#!/usr/bin/env python3
"""disk.py — Яндекс Диск и таблицы из Питона (Марьям, 28.12.2026): папка, файл, строка таблицы, правка, возврат.

Знания (адреса, коды, беды) — kolybel/yandeks_disk.pl. Программа видит только СВОЮ папку: Диск → Приложения → имя приложения.
Все пути — внутри неё: «PROBA/telefony.xlsx». Удалять и открывать доступ не умеет нарочно.
Токен: строка YANDEX_DISK_TOKEN=... в ~/.ii-komanda.env; на экран не печатается. Таблицы читает openpyxl.
Запуск из корня ii-komanda:
  python3 -I tools/disk.py token                                один раз: спросить токен, проверить и сохранить
  python3 -I tools/disk.py spisok [папка]                       что лежит
  python3 -I tools/disk.py papka ПАПКА                          создать папку
  python3 -I tools/disk.py polozhit ФАЙЛ ПУТЬ                   загрузить новый файл (готовый не затирает)
  python3 -I tools/disk.py vzyat ПУТЬ ФАЙЛ                      скачать
  python3 -I tools/disk.py najti ПУТЬ СТОЛБЕЦ ЗНАЧЕНИЕ НУЖНЫЙ   найти строку, показать её другую ячейку
  python3 -I tools/disk.py zapisat ПУТЬ СТОЛБЕЦ ЗНАЧЕНИЕ НУЖНЫЙ НОВОЕ   изменить ячейку и вернуть файл
  python3 -I tools/disk.py krug [ПУТЬ]                          проба всего круга на выдуманных данных
Школьный Диск: первым словом --shkola, например: python3 -I tools/disk.py --shkola token. Токен у него свой,
YANDEX_DISK_TOKEN_SHKOLA: без этого слова программа ходит только на личный Диск.
Код выхода: 0 — сделано и проверено, 1 — отказ, 2 — нет токена, openpyxl или неверный вызов."""
import getpass
import io
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ii  # noqa: E402

# === Данные ===
API = 'https://cloud-api.yandex.net/v1/disk'
HOZYAEVA = ('.yandex.net', '.yandex.ru')     # чьим ссылкам загрузки и скачивания верим
LICHNYJ, SHKOLNYJ, TAJMAUT = 'YANDEX_DISK_TOKEN', 'YANDEX_DISK_TOKEN_SHKOLA', 60
TOKEN = LICHNYJ     # чей Диск сейчас; меняет только main по слову --shkola
BEDY = {401: 'токен не принят: получить новый', 403: 'нет права или мало места', 404: 'такого пути нет',
        409: 'уже есть или нет папки над ним', 413: 'файл велик', 423: 'Диск только для чтения: подождать',
        429: 'слишком часто: подождать', 503: 'сервис занят: повторить', 507: 'нет места'}
PROBA = 'PROBA-28-12-2026/telefony.xlsx'
VYDUMANO = [['Фамилия', 'Телефон', 'Заметка'], ['Берёзов', '8 000 000-00-01', None],
            ['Клёнова', '8 000 000-00-02', None], ['Соснин', '8 000 000-00-03', None]]


class Otkaz(Exception):
    """Не вышло: причина и что делать."""
    vyhod = 1

    def __init__(self, slova, kod=None):
        super().__init__(slova)
        self.kod = kod


class Nechem(Otkaz):
    """Нет токена или библиотеки, вызов неверен."""
    vyhod = 2


# === Нижний слой: сеть ===
# token: ключ из файла автора, без показа
def token():
    znach = ii.najti_klyuchi([TOKEN])[0].get(TOKEN)
    if not znach:
        raise Nechem(f'нет {TOKEN} в ~/.ii-komanda.env')
    return znach


# otpravit: один запрос → (код, байты)
def otpravit(metod, adres, telo=None, zagolovki=()):
    zapros = urllib.request.Request(adres, data=telo, method=metod, headers=dict(zagolovki))
    try:
        with urllib.request.urlopen(zapros, timeout=TAJMAUT) as otvet:
            itog = otvet.status, otvet.read()
    except urllib.error.HTTPError as e:
        raise Otkaz(f'{e.code}: {BEDY.get(e.code, "неизвестная беда")}', e.code) from None
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        raise Otkaz(f'нет связи с Диском: {type(e).__name__}') from None
    return itog


# svoj_put: путь внутри папки приложения; наружу не выпускает
def svoj_put(put):
    chasti = [c for c in put.replace('\\', '/').split('/') if c]
    if ':' in put or '..' in chasti:
        raise Nechem(f'путь только внутри папки приложения: {put}')
    return 'app:/' + '/'.join(chasti)


# sprosit: запрос к API Диска с токеном → разобранный ответ
def sprosit(metod, delo, put, **polya):
    vopros = urllib.parse.urlencode({'path': svoj_put(put), **polya})
    kod, telo = otpravit(metod, f'{API}{delo}?{vopros}', None,
                         {'Authorization': 'OAuth ' + token(), 'Accept': 'application/json'})
    return kod, json.loads(telo or b'{}')


# ssylka: адрес загрузки или скачивания; чужому хозяину не верит
def ssylka(delo, put, **polya):
    href = sprosit('GET', delo, put, **polya)[1]['href']
    hozyain = urllib.parse.urlsplit(href).hostname or ''
    if not hozyain.endswith(HOZYAEVA):
        raise Otkaz(f'ссылка ведёт не к Яндексу: {hozyain}')
    return href


# === Средний слой: файлы ===
# svedeniya: что известно о файле или папке; нет такого - None
def svedeniya(put):
    try:
        otvet = sprosit('GET', '/resources', put, limit=100)[1]
    except Otkaz as e:
        if e.kod != 404:
            raise
        otvet = None
    return otvet


# papka: создаёт папку; готовая - не беда
def papka(put):
    est = svedeniya(put)
    if est is None:
        sprosit('PUT', '/resources', put)
    elif est.get('type') != 'dir':
        raise Otkaz(f'{put} - файл, а не папка')
    return 'создана' if est is None else 'уже была'


# vzyat: байты файла и его md5 на Диске
def vzyat(put):
    est = svedeniya(put)
    if est is None:
        raise Otkaz(f'нет файла {put}', 404)
    return otpravit('GET', ssylka('/resources/download', put))[1], est.get('md5')


# polozhit: загружает байты; готово только при коде 201
def polozhit(put, telo, poverh=False):
    href = ssylka('/resources/upload', put, overwrite='true' if poverh else 'false')
    kod = otpravit('PUT', href, telo)[0]
    if kod != 201:
        raise Otkaz(f'{kod}: Диск принял файл, но ещё не положил; проверить позже')


# vernut: кладёт правку, если файл за это время никто не менял
def vernut(put, telo, bylo):
    if (svedeniya(put) or {}).get('md5') != bylo:
        raise Otkaz(f'{put} изменили, пока правила: ничего не записано')
    polozhit(put, telo, poverh=True)


# === Средний слой: таблица ===
# biblioteka: openpyxl или понятный отказ
def biblioteka():
    try:
        import openpyxl
    except ImportError:
        raise Nechem('нет openpyxl: sudo apt install python3-openpyxl') from None
    return openpyxl


# otkryt: байты xlsx → книга; znacheniya=True - посчитанные числа вместо формул
def otkryt(telo, znacheniya=False):
    return biblioteka().load_workbook(io.BytesIO(telo), data_only=znacheniya)


# sobrat: книга → байты xlsx
def sobrat(kniga):
    potok = io.BytesIO()
    kniga.save(potok)
    return potok.getvalue()


# novaya: список строк → байты xlsx
def novaya(stroki):
    kniga = biblioteka().Workbook()
    for stroka in stroki:
        kniga.active.append(stroka)
    return sobrat(kniga)


# stolbec: имя из первой строки → номер
def stolbec(list_, imya):
    imena = [str(k.value).strip() if k.value is not None else '' for k in list_[1]]
    if imena.count(imya) != 1:
        raise Otkaz(f'столбцов «{imya}»: {imena.count(imya)}, нужен один; есть: {", ".join(filter(None, imena))}')
    return imena.index(imya) + 1


# najti_stroku: номер единственной строки, где в столбце это значение
def najti_stroku(list_, imya, znachenie):
    n = stolbec(list_, imya)
    nashlos = [r for r in range(2, list_.max_row + 1) if str(list_.cell(r, n).value or '').strip() == znachenie]
    if len(nashlos) != 1:
        raise Otkaz(f'строк «{imya} = {znachenie}»: {len(nashlos)}, нужна одна')
    return nashlos[0]


# yachejka: ячейка найденной строки в нужном столбце
def yachejka(kniga, imya, znachenie, nuzhnyj):
    list_ = kniga.worksheets[0]
    return list_.cell(najti_stroku(list_, imya, znachenie), stolbec(list_, nuzhnyj))


# === Верхний слой ===
# najti: файл с Диска → значение ячейки
def najti(put, imya, znachenie, nuzhnyj):
    return yachejka(otkryt(vzyat(put)[0], True), imya, znachenie, nuzhnyj).value


# zapisat: взять, поправить, вернуть, прочитать снова
def zapisat(put, imya, znachenie, nuzhnyj, novoe):
    telo, md5 = vzyat(put)
    kniga = otkryt(telo)
    yachejka(kniga, imya, znachenie, nuzhnyj).value = novoe
    vernut(put, sobrat(kniga), md5)
    if str(najti(put, imya, znachenie, nuzhnyj)) != str(novoe):
        raise Otkaz('записала, но при повторном чтении значение другое')


# nabor: программа, в которую передают телефон: 8 000 000-00-02 → +70000000002
def nabor(telefon):
    cifry = ''.join(c for c in str(telefon) if c.isdigit())
    if len(cifry) != 11:
        raise Otkaz(f'в телефоне {len(cifry)} цифр, а не 11')
    return '+7' + cifry[1:]


# krug: вся проба по шагам
def krug(put=PROBA):
    print('1. Папка:', papka(put.rpartition('/')[0]))
    if svedeniya(put) is None:
        polozhit(put, novaya(VYDUMANO))
        print('2. Таблица: создана через API')
    else:
        print('2. Таблица: уже лежит, беру её')
    telefon = najti(put, 'Фамилия', 'Клёнова', 'Телефон')
    print('3. Строка найдена, телефон:', telefon)
    novoe = 'проверено, набор ' + nabor(telefon)
    print('4. Программа вернула:', novoe)
    zapisat(put, 'Фамилия', 'Клёнова', 'Заметка', novoe)
    print('5. Записано на Диск и прочитано снова: совпало')


# sohranit_token: строка токена в файл ключей; остальные строки не трогает, читать может только хозяин
def sohranit_token(znachenie, fajl):
    stroki = fajl.read_text(encoding='utf-8-sig').splitlines() if fajl.is_file() else []
    stroki = [s for s in stroki if s.split('=', 1)[0].strip() != TOKEN] + [f'{TOKEN}={znachenie}']
    novyj = fajl.with_name(fajl.name + '.novyj')
    novyj.touch(mode=0o600)
    novyj.write_text('\n'.join(stroki) + '\n', encoding='utf-8')
    os.replace(novyj, fajl)


# vvesti_token: спросить без показа, проверить у Яндекса, только потом сохранить
def vvesti_token():
    znachenie = getpass.getpass('Токен (на экране не виден), затем Enter: ').strip()
    if not znachenie or not znachenie.isascii() or any(c.isspace() for c in znachenie):
        raise Nechem('это не похоже на токен: нужна одна строка без пробелов')
    bylo = os.environ.get(TOKEN)
    os.environ[TOKEN] = znachenie
    try:
        svedeniya('')
    finally:
        os.environ.pop(TOKEN) if bylo is None else os.environ.update({TOKEN: bylo})
    sohranit_token(znachenie, Path.home() / '.ii-komanda.env')
    print('Токен принят и сохранён в ~/.ii-komanda.env')


# spisok: имена и размеры в папке
def spisok(put=''):
    est = svedeniya(put)
    if est is None:
        raise Otkaz(f'нет папки {put}', 404)
    for f in est.get('_embedded', {}).get('items', []):
        print(f['type'], f.get('size', ''), f['name'])


DELA = {
    'token': (0, 0, vvesti_token),
    'spisok': (0, 1, spisok), 'krug': (0, 1, krug),
    'papka': (1, 1, lambda p: print(papka(p))),
    'polozhit': (2, 2, lambda f, p: polozhit(p, Path(f).read_bytes())),
    'vzyat': (2, 2, lambda p, f: Path(f).write_bytes(vzyat(p)[0])),
    'najti': (4, 4, lambda *a: print(najti(*a))),
    'zapisat': (5, 5, zapisat),
}


# main: слово и его доводы → код выхода
def main(argv):
    global TOKEN
    shkola = argv[:1] == ['--shkola']
    TOKEN, argv = (SHKOLNYJ, argv[1:]) if shkola else (LICHNYJ, argv)
    delo = DELA.get(argv[0]) if argv else None
    kod = 0
    try:
        if delo is None or not delo[0] <= len(argv) - 1 <= delo[1]:
            raise Nechem('вызов неверен:\n' + __doc__)
        delo[2](*argv[1:])
        print('ГОТОВО: школьный Диск' if shkola else 'ГОТОВО')
    except Otkaz as e:
        print('ОТКАЗ:', e)
        kod = e.vyhod
    except OSError as e:
        print('ОТКАЗ: файл на компьютере:', e.strerror)
        kod = 1
    return kod


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
