Принять после исправлений
DeepSeek
    sys.exit(glavnoe(sys.argv[1:]))

Не запускал, проследил по коду и тестам.

## А. Закрывает ли каждая правка свою ошибку

1. **Да.** `s_lecheniem` теперь вызывает `beda` для любого словаря, поэтому `error` в HTTP 200 даёт `Otkaz` и для `/responses`, и для `/chat/completions`, и для `/images`, и для `/models`.

2. **Нет полностью.** `dostat` закрывает отсутствующие `choices`, `data`, `call_id`, `name`, но `modeli` всё ещё индексирует `m['id']` напрямую; `po_skheme` ловит только `ValueError`, а не `TypeError` при нестроковом `content`.

3. **Да.** `vypolnennye` исключает пустой `code` и `status`, отличный от `completed`/`None`; `kod` на таких ответах даёт `ОТКАЗ`.

4. **Да для исходной поломки.** Хвостовая `--glubina` и лишние аргументы теперь дают код 2 без запроса. Но появилась ложная отмена для вопроса, начинающегося с `--`.

5. **Да.** Новый `fakty` с `\s*('(?:[^']|'')*'|[^,]+)` и `pole` читает запятую и удвоенную кавычку внутри кавычек; тест `test_kavychki_prologa` это проверяет.

6. **Да.** `test_ssylku_ne_chitaem` создаёт symlink в git и проверяет `ValueError`.

## Б. Что правка сломала

- `argi_verny` отвергает нормальный вопрос или промпт, начинающийся с `--`: раньше `sprosit "--что"` уходил в сервис, теперь возвращается код 2 и печатается документация. То же для `kartinka "--кот"`.
- `argi_verny` отвергает сайт без точки для `najti`, например `localhost`: раньше запрос уходил, теперь код 2. Для доменов это, возможно, желательно, но это новое поведение.

## В. Поломка этих правок, которую тесты не заметят

Можно убрать проверку `--` из `argi_verny`:

Было:
```python
    return bool(argi) and not any(a.startswith('--') for a in argi) and (not sajty or mozhno_sajty)
```
Стало:
```python
    return bool(argi) and (not sajty or mozhno_sajty)
```

Все текущие тесты `test_nevernaya_stroka_ne_tratit` при этом проходят: `['sprosit','?','--glubina']` и `['najti','?','--model']` всё равно отсеиваются условием `mozhno_sajty`/`not sajty`. Но команда

```bash
python3 -I tools/yandeks.py najti "?" --a.ru
```

начнёт приниматься как сайт `--a.ru` и отправит запрос, хотя сейчас даёт код 2.

## Находки

1. **`modeli` всё ещё падает на ответе без `id`.**  
   Строка:
   ```python
       return {'текст': '\n'.join(sorted(bez_tajn(m['id'], k) for m in d.get('data') or [])), 'рублей': 0}
   ```
   Вход: HTTP 200 `{'data': [{}]}`.  
   Ждём: `ОТКАЗ` «незнакомый вид ответа». Выйдет: `KeyError: 'id'`, `Traceback`. Дёшево по деньгам, но падение вместо отказа. Уверенность 1 по коду; поведение сервиса — 0.

2. **`po_skheme` падает, если `content` не строка.**  
   Строка:
   ```python
       except ValueError:
   ```
   Вход: `{'choices': [{'message': {'content': {'a': 1}}}]}`.  
   Ждём: `ОТКАЗ` «не JSON». Выйдет: `TypeError` из `json.loads`, не пойманный `except ValueError`, `Traceback`. Дёшево. Уверенность 1 по коду; сервис — 0.

3. **`kartinka` падает на неверном base64.**  
   Строка:
   ```python
       Path(kuda).write_bytes(base64.b64decode(dostat(d, 'data', 0, 'b64_json')))
   ```
   Вход: `{'data': [{'b64_json': '!!!'}]}`.  
   Ждём: `ОТКАЗ`. Выйдет: `binascii.Error`/`ValueError` из `b64decode` вне `s_lecheniem`, `Traceback`. Дёшево. Уверенность 1 по коду; сервис — 0.

4. **`argi_verny` даёт ложный отказ на вопрос с `--` в начале.**  
   Строка:
   ```python
       return bool(argi) and not any(a.startswith('--') for a in argi) and (not sajty or mozhno_sajty)
   ```
   Вход: `python3 -I tools/yandeks.py sprosit "--что"`.  
   Ждём: запрос ушёл или хотя бы вопрос не считается опцией. Выйдет: `argi_verny` вернёт `False`, `glavnoe` напечатает документацию и вернёт 2, запрос не послан. Дёшево, но ложная отмена. Уверенность 1 по коду.
