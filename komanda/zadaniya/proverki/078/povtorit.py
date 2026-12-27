"""Повторить находки 078 (Марьям, 28.12.2026). Из корня ii-komanda: python3 -I komanda/zadaniya/proverki/078/povtorit.py
Строка: находка, что вышло. Без сети и ключей: сервис подменён. Код выхода: 0 — все дают отказ или подсказку, 1 — ошибка ещё есть."""
import contextlib
import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path('tools').resolve()))
import ii  # noqa: E402
import yandeks as ya  # noqa: E402

OSHIBKA = {'error': {'code': 'rate_limit_exceeded'}}
SLOVA = {'type': 'message', 'content': [{'type': 'output_text', 'text': 'ответ'}]}


# otvet: части ответа → ответ сервиса с кодом 200
def otvet(*chasti):
    return {'status': 'completed', 'output': list(chasti), 'usage': {}}


# vyshlo: ответ сервиса и строка запуска → код выхода или имя падения, и что послано
def vyshlo(servis, argi, slovo=None):
    poslano = []

    def set_podmenena(adres, zag, telo=None, tajmaut=None):
        poslano.append(telo)
        if isinstance(servis, Exception):
            raise servis
        return servis
    ii.najti_klyuchi = lambda imena: ({ya.KLYUCH: 'К', ya.KATALOG: 'N'}, {})
    ii.http_post = ya.http_get = set_podmenena
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            itog = slovo() if slovo else ya.glavnoe(argi)
    except ya.Otkaz:
        itog = 1
    except Exception as e:
        itog = type(e).__name__
    return itog, poslano


VYZOV = {'type': 'code_interpreter_call'}
NAHODKI = [
    ('1. kod: пустой вызов, ответа нет', otvet(VYZOV), ['kod', '?'], None),
    ('1а. kod: пустой вызов, есть ответ', otvet(VYZOV, SLOVA), ['kod', '?'], None),
    ('1б. kod: вызов со status failed', otvet({**VYZOV, 'code': 'x', 'status': 'failed'}, SLOVA), ['kod', '?'], None),
    ('2. po_skheme: error в 200', OSHIBKA, [], lambda: ya.po_skheme('?', {})),
    ('2а. po_skheme: choices пуст', {'choices': []}, [], lambda: ya.po_skheme('?', {})),
    ('3. kartinka: error в 200', OSHIBKA, ['kartinka', '?'], None),
    ('4. funkcii: вызов без имени', otvet({'type': 'function_call'}), ['funkcii', '?'], None),
    ('5. modeli: error в 200', OSHIBKA, ['modeli'], None),
    ('6. не JSON в 200', json.JSONDecodeError('x', '<html>', 0), ['sprosit', '?'], None),
    ('7. --glubina без значения', otvet(SLOVA), ['sprosit', '?', '--glubina'], None),
    ('8. najti: --model без значения', otvet(SLOVA), ['najti', '?', '--model'], None),
    ('9. вопрос без кавычек', otvet(SLOVA), ['sprosit', 'сколько', 'будет', 'два'], None)]

ploho = 0
for imya, servis, argi, slovo in NAHODKI:
    itog, poslano = vyshlo(servis, argi, slovo)
    verno = itog == 2 and not poslano if argi[2:] else itog == 1   # строка запуска неверна — ничего не послать
    ploho += not verno
    print('ок ' if verno else 'НЕТ', imya, '->', itog, '| послано:', len(poslano))
polya = [f for f in ya.fakty('где_источники') if f[0] == 'ответ'][0]
ploho += len(polya) != 2
print('ок ' if len(polya) == 2 else 'НЕТ', '10. запятая внутри кавычек ->', polya)
print('осталось:', ploho)
sys.exit(ploho > 0)
