"""Тесты disk.py: вместо Яндекса - свой маленький Диск на 127.0.0.1, запросы настоящие.
Запуск из корня ii-komanda: python3 -I tools/test_disk.py"""
import contextlib
import hashlib
import io
import json
import os
import stat
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
import disk  # noqa: E402
import ii  # noqa: E402

SEKRET = 'SEKRET-TOKEN'


class Disk(BaseHTTPRequestHandler):
    fajly, papki, chuzhoj, kod_zagruzki, bez_klyucha = {}, set(), None, 201, []

    def log_message(self, *a):
        pass

    def otvet(self, kod, telo=b''):
        self.send_response(kod)
        self.send_header('Content-Length', str(len(telo)))
        self.end_headers()
        self.wfile.write(telo)

    def delo(self):
        u = urlsplit(self.path)
        put = parse_qs(u.query).get('path', [''])[0]
        poverh = parse_qs(u.query).get('overwrite') == ['true']
        if u.path.startswith('/hran'):
            Disk.bez_klyucha.append(self.headers.get('Authorization'))
            self.hranilishche(u.path[5:])
        elif self.headers.get('Authorization') != 'OAuth ' + SEKRET:
            self.otvet(401)
        elif u.path == '/resources':
            self.resurs(put)
        elif u.path == '/resources/upload' and put in Disk.fajly and not poverh:
            self.otvet(409)
        elif u.path == '/resources/download' and put not in Disk.fajly:
            self.otvet(404)
        else:
            from urllib.parse import quote
            href = Disk.chuzhoj or f'http://127.0.0.1:{self.server.server_port}/hran' + quote(put)
            self.otvet(200, json.dumps({'href': href}).encode())

    def resurs(self, put):
        if self.command == 'PUT':
            Disk.papki.add(put)
            self.otvet(201, b'{}')
        elif put in Disk.fajly:
            md5 = hashlib.md5(Disk.fajly[put]).hexdigest()
            self.otvet(200, json.dumps({'type': 'file', 'md5': md5}).encode())
        elif put in Disk.papki:
            self.otvet(200, json.dumps({'type': 'dir'}).encode())
        else:
            self.otvet(404)

    def hranilishche(self, put):
        from urllib.parse import unquote
        put = unquote(put)
        if self.command == 'PUT':
            Disk.fajly[put] = self.rfile.read(int(self.headers['Content-Length']))
            self.otvet(Disk.kod_zagruzki)
        else:
            self.otvet(200, Disk.fajly[put])

    do_GET = do_PUT = delo


class Krug(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(('127.0.0.1', 0), Disk)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        disk.API, disk.HOZYAEVA = f'http://127.0.0.1:{cls.server.server_port}', ('127.0.0.1',)

    def setUp(self):
        Disk.fajly, Disk.papki, Disk.chuzhoj, Disk.kod_zagruzki, Disk.bez_klyucha = {}, set(), None, 201, []
        self.klyuch = {disk.TOKEN: SEKRET}
        ii.najti_klyuchi = lambda imena: (self.klyuch, {})

    def zapusk(self, *slova):
        ekran = io.StringIO()
        with contextlib.redirect_stdout(ekran):
            kod = disk.main(list(slova))
        self.assertNotIn(SEKRET, ekran.getvalue())
        return kod, ekran.getvalue()

    def test_krug_i_povtor(self):
        self.assertEqual(self.zapusk('krug')[0], 0)
        kod, ekran = self.zapusk('krug')
        self.assertEqual(kod, 0)
        self.assertIn('уже лежит', ekran)
        self.assertIn('+70000000002', disk.najti(disk.PROBA, 'Фамилия', 'Клёнова', 'Заметка'))

    def test_ostalnoe_ne_tronuto(self):
        self.zapusk('krug')
        list_ = disk.otkryt(Disk.fajly['app:/' + disk.PROBA]).worksheets[0]
        stroki = [[k.value for k in s] for s in list_.iter_rows()]
        self.assertEqual([stroki[0], stroki[1], stroki[3]], [disk.VYDUMANO[0], disk.VYDUMANO[1], disk.VYDUMANO[3]])

    def test_klyuch_v_hranilishche_ne_idyot(self):
        self.zapusk('krug')
        self.assertTrue(Disk.bez_klyucha)
        self.assertEqual(set(Disk.bez_klyucha), {None})

    def test_chuzhaya_pravka_ne_zatiraetsya(self):
        disk.polozhit('t.xlsx', disk.novaya(disk.VYDUMANO))
        telo, md5 = disk.vzyat('t.xlsx')
        Disk.fajly['app:/t.xlsx'] = b'chuzhoe'
        with self.assertRaisesRegex(disk.Otkaz, 'изменили'):
            disk.vernut('t.xlsx', telo, md5)
        self.assertEqual(Disk.fajly['app:/t.xlsx'], b'chuzhoe')

    def test_gotovyj_fajl_ne_zatiraetsya(self):
        disk.polozhit('t.xlsx', b'1')
        with self.assertRaisesRegex(disk.Otkaz, '409'):
            disk.polozhit('t.xlsx', b'2')

    def test_prinyato_ne_gotovo(self):
        Disk.kod_zagruzki = 202
        with self.assertRaisesRegex(disk.Otkaz, '202'):
            disk.polozhit('t.xlsx', b'1')

    def test_chuzhaya_ssylka(self):
        Disk.chuzhoj = 'https://zloj.example/x'
        with self.assertRaisesRegex(disk.Otkaz, 'не к Яндексу'):
            disk.polozhit('t.xlsx', b'1')

    def test_naruzhu_nelzya(self):
        for put in ('disk:/Личные документы', '../x', 'a/../../x'):
            with self.assertRaises(disk.Nechem):
                disk.svoj_put(put)

    def test_net_stroki_i_dve_stroki(self):
        disk.polozhit('t.xlsx', disk.novaya(disk.VYDUMANO + [['Соснин', '1', None]]))
        for familiya, skolko in (('Дубов', '0'), ('Соснин', '2')):
            kod, ekran = self.zapusk('najti', 't.xlsx', 'Фамилия', familiya, 'Телефон')
            self.assertEqual((kod, f': {skolko}, нужна одна' in ekran), (1, True))

    def test_token(self):
        self.klyuch = {disk.TOKEN: 'staryj'}
        self.assertIn('401', self.zapusk('spisok')[1])
        self.klyuch = {}
        self.assertEqual(self.zapusk('spisok')[0], 2)

    def vvod(self, slovo, dom):
        bylo = disk.getpass.getpass, disk.Path.home
        disk.getpass.getpass, disk.Path.home = lambda _: slovo, lambda: Path(dom)
        ii.najti_klyuchi = lambda imena: ({disk.TOKEN: os.environ.get(disk.TOKEN)}, {})
        try:
            itog = self.zapusk('token')
        finally:
            disk.getpass.getpass, disk.Path.home = bylo
        return itog

    def test_token_sohranyaetsya(self):
        with tempfile.TemporaryDirectory() as dom:
            fajl = Path(dom) / '.ii-komanda.env'
            fajl.write_text('YANDEX_API_KEY=a\nYANDEX_DISK_TOKEN=staryj\n')
            self.assertEqual(self.vvod('nevernyj', dom)[0], 1)
            self.assertIn('staryj', fajl.read_text())
            self.assertEqual(self.vvod('dva slova', dom)[0], 2)
            Disk.papki.add('app:/')
            self.assertEqual(self.vvod(SEKRET, dom)[0], 0)
            self.assertEqual(fajl.read_text(), f'YANDEX_API_KEY=a\nYANDEX_DISK_TOKEN={SEKRET}\n')
            self.assertEqual(stat.S_IMODE(fajl.stat().st_mode), 0o600)
        self.assertNotIn(disk.TOKEN, os.environ)

    def test_shkolnyj_i_lichnyj_ne_putayutsya(self):
        Disk.papki.add('app:/')
        self.klyuch = {disk.SHKOLNYJ: SEKRET}
        self.assertEqual(self.zapusk('--shkola', 'spisok')[0], 0)
        self.assertEqual(self.zapusk('spisok')[0], 2)
        self.klyuch = {disk.LICHNYJ: SEKRET}
        self.assertEqual(self.zapusk('--shkola', 'spisok')[0], 2)
        self.assertEqual(self.zapusk('spisok')[0], 0)

    def test_vyzov(self):
        self.assertEqual(self.zapusk('udalit', 'x')[0], 2)


if __name__ == '__main__':
    unittest.main()
