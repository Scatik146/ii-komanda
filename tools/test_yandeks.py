"""Тесты yandeks.py без сети: сервис подменён, виды ответов — из документации Яндекса 28.12.2026.
Запуск из корня ii-komanda: python3 -I tools/test_yandeks.py"""
import base64
import http.client
import io
import json
import subprocess
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ii  # noqa: E402
import yandeks as ya  # noqa: E402

KLYUCHI = {ya.KLYUCH: 'SEKRET', ya.KATALOG: 'KATALOG9'}


# soobshchenie: ответ сервиса с текстом и ссылками
def soobshchenie(slova, ssylki=(), **dobavki):
    chast = {'type': 'output_text', 'text': slova, 'annotations': [{'type': 'url_citation', 'url': s} for s in ssylki]}
    return {'status': 'completed', 'output': [{'type': 'message', 'content': [chast]}], 'usage': {}, **dobavki}


# prosba: модель зовёт функцию
def prosba(imya, **polya):
    vyzov = {'type': 'function_call', 'name': imya, 'arguments': json.dumps(polya), 'call_id': 'c1'}
    return {'status': 'completed', 'output': [vyzov], 'usage': {}}


class Obertka(unittest.TestCase):
    def setUp(self):
        self.poslano, self.otvety = [], []
        self.bylo = ii.http_post, ii.najti_klyuchi
        ii.najti_klyuchi = lambda imena: (dict(KLYUCHI), {})
        ii.http_post = self.servis

    def tearDown(self):
        ii.http_post, ii.najti_klyuchi = self.bylo

    def servis(self, adres, zagolovki, telo, tajmaut):
        self.poslano.append((adres, zagolovki, json.loads(json.dumps(telo))))
        otvet = self.otvety.pop(0)
        if isinstance(otvet, Exception):
            raise otvet
        return otvet

    def test_vopros_prosit_ne_hranit(self):
        self.otvety = [soobshchenie('да')]
        self.assertEqual(ya.sprosit('?')['текст'], 'да')
        adres, zag, telo = self.poslano[0]
        self.assertEqual((zag['x-data-logging-enabled'], telo['store']), ('false', False))
        self.assertEqual(telo['model'], 'gpt://KATALOG9/aliceai-llm')
        self.assertNotIn('reasoning', telo)

    def test_glubina(self):
        self.otvety = [soobshchenie('7', usage={'output_tokens_details': {'reasoning_tokens': 12}})]
        self.assertEqual(ya.sprosit('?', glubina='high')['думала'], 12)
        self.assertEqual(self.poslano[0][2]['reasoning'], {'effort': 'high'})

    def test_poisk_s_istochnikom(self):
        self.otvety = [soobshchenie('Пермь', ['a.ru', 'a.ru', 'b.ru'])]
        self.assertEqual(ya.najti('?', sajty=['a.ru'])['места'], ['a.ru', 'b.ru'])
        self.assertEqual(self.poslano[0][2]['tools'][0]['filters'], {'allowed_domains': ['a.ru']})

    def test_poisk_bez_istochnika_ne_idyot(self):
        self.otvety = [soobshchenie('Пермь')]
        self.assertRaisesRegex(ya.Otkaz, 'без источника', ya.najti, '?')

    def test_cena_zhivogo_otveta(self):
        """Числа — из живой пробы 28.12: 275 входящих, 944 от поиска, 96 исходящих, один поиск."""
        usage = {'input_tokens': 275, 'input_tokens_details': {'cached_tokens': 0, 'tool_tokens': 944}, 'output_tokens': 96}
        d = soobshchenie('x', usage=usage)
        d['output'].insert(0, {'type': 'web_search_call'})
        self.assertAlmostEqual(ya.rashod(d, 'алиса_модель'), 0.1375 + 0.12272 + 0.1152 + 0.915)

    def test_kesh_ne_schitaem_dvazhdy(self):
        d = soobshchenie('x', usage={'input_tokens': 1000, 'input_tokens_details': {'cached_tokens': 1000}})
        self.assertAlmostEqual(ya.rashod(d, 'deepseek'), 0.075)

    def test_kod_200_bez_otveta(self):
        self.otvety = [{'status': 'incomplete', 'incomplete_details': {'reason': 'max_output_tokens'}, 'output': []}]
        self.assertRaisesRegex(ya.Otkaz, 'удвоить предел', ya.sprosit, '?')

    def test_oshibka_vnutri_200(self):
        self.otvety = [{'status': 'failed', 'error': {'code': 'rate_limit_exceeded'}}]
        self.assertRaisesRegex(ya.Otkaz, 'подождать', ya.sprosit, '?')

    def test_pusto(self):
        self.otvety = [soobshchenie('  ')]
        self.assertRaisesRegex(ya.Otkaz, 'пустой', ya.sprosit, '?')

    def test_otkaz_bez_tajn(self):
        self.otvety = [urllib.error.HTTPError('u', 403, 'x', {}, io.BytesIO(b'no KATALOG9 SEKRET'))]
        with self.assertRaises(ya.Otkaz) as lovushka:
            ya.sprosit('?')
        self.assertIn('проверить роли', str(lovushka.exception))
        self.assertNotRegex(str(lovushka.exception), 'SEKRET|KATALOG9')

    def test_klyuch_na_krayu_obrezki(self):
        self.otvety = [urllib.error.HTTPError('u', 403, 'x', {}, io.BytesIO(b'x' * 397 + b'SEKRET'))]
        with self.assertRaises(ya.Otkaz) as lovushka:
            ya.sprosit('?')
        self.assertNotIn('SEK', str(lovushka.exception))

    def test_net_klyuchej(self):
        ii.najti_klyuchi = lambda imena: ({ya.KLYUCH: 'SEKRET'}, {})
        self.assertEqual(ya.glavnoe(['sprosit', '?']), 2)

    def test_set_upala(self):
        self.otvety = [urllib.error.URLError('нет сети')]
        self.assertRaisesRegex(ya.Otkaz, 'сеть', ya.sprosit, '?')

    def test_poslednee_soobshchenie(self):
        d = soobshchenie('итог')
        d['output'].insert(0, soobshchenie('Let me read…')['output'][0])
        self.assertEqual(ya.tekst(d), 'итог')

    def test_funkcii(self):
        self.otvety = [prosba('calculate_expression', vyrazhenie='27-(14+11-5)'), soobshchenie('Семь')]
        otvet = ya.funkcii('?')
        self.assertEqual((otvet['текст'], otvet['звала']), ('Семь', ['calculate_expression']))
        self.assertEqual(self.poslano[1][2]['input'][-1], {'type': 'function_call_output', 'call_id': 'c1', 'output': '7'})

    def test_funkcii_po_krugu(self):
        self.otvety = [prosba('calculate_expression', vyrazhenie='1') for _ in range(ya.SHAGOV)]
        self.assertRaisesRegex(ya.Otkaz, 'шагов не ответила', ya.funkcii, '?')

    def test_oshibku_vidit_model(self):
        for polya in ({'name': 'udalit_vsyo', 'arguments': '{}'}, {'name': 'calculate_expression', 'arguments': 'не json'}):
            self.assertIn('ошибка', ya.pozvat({**polya, 'call_id': 'c'})['output'])

    def test_schet_bez_chuzhogo_koda(self):
        for plohoe in ('__import__("os")', '2**999999', 'a+1', '"а"*9', 'True+1'):
            self.assertRaises((ValueError, SyntaxError), ya.poschitat, plohoe)

    def test_chitaem_tolko_iz_git(self):
        self.assertIn('Ксандр', ya.prochitat('kolybel/README.md'))
        for chuzhoe in ('../memory_maryam_ai/README.md', '/etc/passwd', 'tools/.env', ''):
            self.assertRaises(ValueError, ya.prochitat, chuzhoe)

    def test_kod(self):
        d = soobshchenie('4')
        d['output'].insert(0, {'type': 'code_interpreter_call', 'code': 'print(2+2)'})
        self.otvety = [d]
        self.assertEqual(ya.kod('?')['программы'], ['print(2+2)'])

    def test_kod_ne_vypolnen(self):
        self.otvety = [soobshchenie('План… execute_python_code {"code": "print(1)"}')]
        self.assertRaisesRegex(ya.Otkaz, 'не выполнена.*взять deepseek', ya.kod, '?', 'алиса_модель')

    def test_kod_iz_stroki_u_deepseek(self):
        self.otvety = [soobshchenie('нет')]
        self.assertEqual(ya.glavnoe(['kod', '?']), 1)
        self.assertIn('deepseek', self.poslano[-1][2]['model'])

    def test_skhema(self):
        self.otvety = [{'choices': [{'message': {'content': '{"god": 1723}'}}]}, {'choices': [{'message': {'content': 'год 1723'}}]}]
        self.assertEqual(ya.po_skheme('?', {'type': 'object'}), {'god': 1723})
        self.assertNotIn('tools', self.poslano[0][2])
        self.assertRaisesRegex(ya.Otkaz, 'не JSON', ya.po_skheme, '?', {'type': 'object'})

    def test_kartinka(self):
        self.otvety = [{'data': [{'b64_json': base64.b64encode(b'PNG').decode()}]}]
        with tempfile.TemporaryDirectory() as papka:
            ya.kartinka('кот', papka + '/k.png')
            self.assertEqual(Path(papka, 'k.png').read_bytes(), b'PNG')
        self.assertTrue(self.poslano[0][2]['model'].startswith('art://KATALOG9/'))

    def test_error_v_200_u_vseh(self):
        dela = [lambda: ya.po_skheme('?', {}), lambda: ya.kartinka('?'), lambda: ya.sprosit('?'), lambda: ya.kod('?')]
        for delo in dela:
            self.otvety = [{'error': {'code': 'rate_limit_exceeded'}}]
            self.assertRaisesRegex(ya.Otkaz, 'подождать', delo)

    def test_modeli_s_error(self):
        bylo, ya.http_get = ya.http_get, lambda adres, zag: {'error': {'code': 'rate_limit_exceeded'}}
        try:
            self.assertEqual(ya.glavnoe(['modeli']), 1)
        finally:
            ya.http_get = bylo

    def test_chuzhoj_vid_otveta(self):
        bez_id = {'status': 'completed', 'output': [{'type': 'function_call', 'name': 'x', 'arguments': '{}'}]}
        sluchai = [({'choices': []}, lambda: ya.po_skheme('?', {})), ({'data': []}, lambda: ya.kartinka('?')),
                   ({'status': 'completed', 'output': [{'type': 'function_call'}]}, lambda: ya.funkcii('?')),
                   (bez_id, lambda: ya.funkcii('?')), ([], lambda: ya.sprosit('?'))]
        for otvet, delo in sluchai:
            self.otvety = [otvet]
            self.assertRaisesRegex(ya.Otkaz, 'незнакомый вид', delo)

    def test_modeli_bez_imeni(self):
        bylo, ya.http_get = ya.http_get, lambda adres, zag: {'data': [{}]}
        try:
            self.assertEqual(ya.glavnoe(['modeli']), 1)
        finally:
            ya.http_get = bylo

    def test_skhema_ne_strokoj(self):
        self.otvety = [{'choices': [{'message': {'content': {'a': 1}}}]}]
        self.assertRaisesRegex(ya.Otkaz, 'не JSON', ya.po_skheme, '?', {})

    def test_kartinka_s_perenosami(self):
        self.assertEqual(ya.raskodirovat('UE\r\n5H\n'), b'PNG')

    def test_kartinka_ne_prishla(self):
        with tempfile.TemporaryDirectory() as papka:
            for slova in ('!!!', 'абв', '', 7):
                self.otvety = [{'data': [{'b64_json': slova}]}]
                self.assertRaisesRegex(ya.Otkaz, 'не пришла', ya.kartinka, 'кот', papka + '/k.png')
            self.assertFalse(Path(papka, 'k.png').exists())

    def test_ne_json_i_obryv(self):
        for sboj, slova in ((json.JSONDecodeError('x', '<html>', 0), 'не JSON'), (http.client.IncompleteRead(b''), 'сеть')):
            self.otvety = [sboj]
            self.assertRaisesRegex(ya.Otkaz, slova, ya.sprosit, '?')

    def test_kod_pustoj_ili_sorvannyj(self):
        for vyzov in ({}, {'code': ''}, {'code': 'print(1)', 'status': 'failed'}):
            d = soobshchenie('4')
            d['output'].insert(0, {'type': 'code_interpreter_call', **vyzov})
            self.otvety = [d]
            self.assertRaisesRegex(ya.Otkaz, 'не выполнена', ya.kod, '?')

    def test_nevernaya_stroka_ne_tratit(self):
        for argi in (['sprosit', '?', '--glubina'], ['najti', '?', '--model'], ['sprosit', 'сколько', 'будет'],
                     ['najti', 'что', 'нового'], ['najti', '?', '--a.ru'], ['sprosit', '--что'], ['najti', '?'] + ['a.ru'] * 6):
            self.assertEqual(ya.glavnoe(argi), 2)
        self.assertEqual(self.poslano, [])

    def test_ssylku_ne_chitaem(self):
        bylo = ii.KOREN
        with tempfile.TemporaryDirectory() as papka:
            Path(papka, 'tajna').write_text('личное', encoding='utf-8')
            repo = Path(papka, 'repo')
            repo.mkdir()
            (repo / 'ssylka').symlink_to('../tajna')
            subprocess.run(['git', 'init', '-q'], cwd=repo, check=True)
            subprocess.run(['git', 'add', 'ssylka'], cwd=repo, check=True)
            ii.KOREN = repo
            try:
                self.assertRaisesRegex(ValueError, 'ссылки', ya.prochitat, 'ssylka')
            finally:
                ii.KOREN = bylo

    def test_kavychki_prologa(self):
        self.assertIn(['ответ', 'sources: url, title, used'], ya.fakty('где_источники'))
        self.assertEqual(ya.pole("'a''b'"), "a'b")

    def test_kody_vyhoda(self):
        self.assertEqual(ya.glavnoe([]), 2)
        self.assertEqual(ya.glavnoe(['sprosit']), 2)
        self.assertEqual(ya.glavnoe(['sprosit', '?', '--model', 'нет_такой']), 1)
        self.otvety = [soobshchenie('да')]
        self.assertEqual(ya.glavnoe(['sprosit', '--model', 'yandexgpt', '?']), 0)
        self.assertIn('yandexgpt-5.1', self.poslano[-1][2]['model'])


if __name__ == '__main__':
    unittest.main()
