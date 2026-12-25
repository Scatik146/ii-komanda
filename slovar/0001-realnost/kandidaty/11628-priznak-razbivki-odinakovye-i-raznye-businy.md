```атом
id: 11628-priznak-razbivki-odinakovye-i-raznye-businy
тип: код
тема: код, слой нижний, 1-klass/iiib-14-odinakovye-i-raznye-businy
описание: признак, одинаковый внутри каждого мешочка и разный у мешочков
// delitPoPriznaku: внутри мешочков признак k одинаковый, а у двух мешочков — разный
function delitPoPriznaku(nabor, k) {
  var a = odinakovyVMeshke(nabor[0], k);
  var b = odinakovyVMeshke(nabor[1], k);
  return a !== null && b !== null && a !== b;
}

// priznakRazbivki: признак, по которому разложены два мешочка (нет — null)
назначение: —
вход: nabor
выход: значение
изменяет: —
истинность: —
проверено: нет
источник: [А] teacher-workpad@319bb63 1-klass/iiib-14-odinakovye-i-raznye-businy/businy.js: «// priznakRazbivki: признак, одинаковый внутри каждого мешочка и разный у мешочков
// delitPoPriznaku: внутри мешочков признак k одинаковый, а у двух мешочков — разный
function delitPoPriznaku(nabor, k) {
  var a = odinakovyVMeshke(nabor[0], k);
  var b = odinakovyVMeshke(nabor[1], k);
  return a !== null && b !== null && a !== b;
}

// priznakRazbivki: признак, по которому разложены два мешочка (нет — null)»
лицензия: неизвестно
статус: черновик | 2026-12-13 | Claude
версия: 2026-12-26 | Марьям
автор: Claude по заданию учителя
критичный: -1
состав: нет
история:
- 2026-12-13 | Claude | создан кандидатом программой tools/slovar-iz-koda.py; описание — строка над словом, тело не проверялось
```
