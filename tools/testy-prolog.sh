#!/bin/sh
# testy-prolog.sh - все тесты библиотеки Ксандры настоящим SWI-Prolog. Одна команда для сервера и для сборки SourceCraft.
# Запуск из корня ii-komanda:  sh tools/testy-prolog.sh
# Сначала проверяет себя: нарочно сломанный тест должен упасть. Не упал - верить проверке нельзя, код 2.
# Код выхода: 0 - прошли все; 1 - есть упавшие; 2 - запустить нечем или проверка не ловит поломку.
# kuda_test.pl не запускает: ему нужна раскладка iskat.py --proverit (клон drakon-graf).

MIMO="kuda_test.pl"

# proverit: файл теста -> код SWI-Prolog; ошибка загрузки - тоже провал
proverit() {
  swipl --on-error=status -g run_tests -t halt "$1" </dev/null 2>&1
}

command -v swipl >/dev/null 2>&1 || { echo "0: нет swipl"; exit 2; }
[ -d kolybel ] || { echo "0: запускать из корня ii-komanda"; exit 2; }
swipl --version

SLOMAN=$(mktemp -d) || exit 2
printf ':- use_module(library(plunit)).\n:- begin_tests(s).\ntest(s) :- fail.\n:- end_tests(s).\n' > "$SLOMAN/s.pl"
if proverit "$SLOMAN/s.pl" >/dev/null; then
  rm -r "$SLOMAN"; echo "СТОП: сломанный тест не упал, проверке верить нельзя"; exit 2
fi
rm -r "$SLOMAN"

VSEGO=0; UPALO=0
for F in kolybel/*_test.pl; do
  [ "$(basename "$F")" = "$MIMO" ] && { echo "МИМО  $F"; continue; }
  VSEGO=$((VSEGO + 1))
  if VYVOD=$(proverit "$F"); then
    echo "да    $F: $(printf '%s\n' "$VYVOD" | tail -1)"
  else
    UPALO=$((UPALO + 1)); echo "НЕТ   $F"; printf '%s\n' "$VYVOD" | tail -25
  fi
done
echo "файлов $VSEGO, упало $UPALO"
[ "$UPALO" -eq 0 ] && [ "$VSEGO" -gt 0 ]
