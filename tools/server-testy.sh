#!/usr/bin/env bash
# Сервер команды (WSL): тесты всех наших репозиториев на свежем main — одна таблица «Для Марьям».
# Запуск в окне Ubuntu:
#   bash ~/ii-komanda/tools/server-testy.sh          — все репозитории из списка
#   bash ~/ii-komanda/tools/server-testy.sh kalendar  — один (имя из списка testy)
# Ничего не меняет в репозиториях и ничего не отправляет. Клоны — в $KOREN (те же, что у server-sborki.sh);
# клон с чужими правками не трогаем и не тестируем. node_modules нет — один раз npm install (папка в .gitignore).
# Вывод каждого теста — $LOGI/<имя>.log; в таблицу — последняя строка. Код выхода — число упавших.
# Тесты teacher-workpad берутся из его .github/workflows/proverka.yml (все шаги run:) — одно место, не копия.

VLADELEC="Scatik146"
KOREN="${KOREN:-$HOME/rezerv/rabota}"
LOGI="${LOGI:-$HOME/rezerv/testy}"
ZHURNAL="${ZHURNAL:-$HOME/rezerv/zhurnal-testov.txt}"
VYBOR="$1"

# testy: «имя репозиторий слово_теста» — список; слово теста — функция ниже
testy() {
  echo "ii-komanda ii-komanda test-ii-komanda"
  echo "drakon-graf drakon-graf test-npm"
  echo "kalendar komi-perm-game-calendar test-npm"
  echo "teacher-workpad teacher-workpad test-proverka-yml"
}
# без тестов (проверено 16.12 по дереву и Actions): scatik146.github.io, zhivoj-konspekt

stroka() { printf '%-16s %s\n' "$1" "$2"; }

# itog-loga: лог → строка итога: счёт тестов (node --test, unittest, «шагов прошло») или последняя строка
itog-loga() {
  local schet; schet=$(grep -E '^# (pass|fail) |^Ran [0-9]+ tests|^(OK|FAILED)|^шагов прошло|^упал шаг' "$1" | tr '\n' ' ')
  echo "${schet:-$(grep . "$1" | tail -1)}"
}

# svezhij-klon: папка репозиторий → клон на свежем main без своих правок; 1 — нельзя тестировать
svezhij-klon() {
  local papka="$1" repo="$2"
  [ -d "$papka/.git" ] || git clone -q "git@github.com:$VLADELEC/$repo.git" "$papka" </dev/null || return 1
  git -C "$papka" diff --quiet && git -C "$papka" diff --cached --quiet || { echo "в клоне чужие правки"; return 1; }
  git -C "$papka" checkout -q main && git -C "$papka" pull -q --ff-only </dev/null
}

# test-ii-komanda: модульные тесты Python и тест sajt-sc.mjs
test-ii-komanda() {
  ( cd tools && python3 -m unittest test_analiz test_avto test_ii ) &&
    node --test tools/sajt-sc.test.mjs
}

# zavisimosti: node_modules есть или ставятся один раз
zavisimosti() {
  [ -d node_modules ] || npm install --no-audit --no-fund
}

# test-npm: npm test репозитория (зависимости — если нет)
test-npm() {
  zavisimosti && npm test
}

# shagi-run: файл workflow → текст каждого шага run:, шаги разделены строкой «#--шаг--»
shagi-run() {
  awk '
    blok && match($0, /^ */) && RLENGTH <= otstup && NF { blok = 0 }
    blok { sub("^" pustoe, ""); print; next }
    /^ *(- )?run: *\|/ { match($0, /^ */); otstup = RLENGTH; pustoe = sprintf("%" otstup + 2 "s", "");
                         print "#--шаг--"; blok = 1; next }
    /^ *(- )?run: / { sub(/^ *(- )?run: */, ""); print "#--шаг--"; print; next }
  ' "$1"
}

# vypolnit-shagi: текст шагов (stdin) → каждый шаг отдельным bash -e; 1 — на первом упавшем
vypolnit-shagi() {
  local shag="" n=0 stroka_shaga
  while IFS= read -r stroka_shaga; do
    if [ "$stroka_shaga" = "#--шаг--" ]; then
      [ -n "$shag" ] && { n=$((n + 1)); bash -ec "$shag" || { echo "упал шаг $n"; return 1; }; }
      shag=""
    else shag+="$stroka_shaga"$'\n'
    fi
  done
  [ -n "$shag" ] && { n=$((n + 1)); bash -ec "$shag" || { echo "упал шаг $n"; return 1; }; }
  echo "шагов прошло: $n из $n"
}

# test-proverka-yml: шаги run: из proverka.yml
test-proverka-yml() {
  shagi-run .github/workflows/proverka.yml | vypolnit-shagi
}

# progon: имя репозиторий слово → строка итога; 0 — прошёл
progon() {
  local imya="$1" repo="$2" slovo="$3" papka="$KOREN/$2" log="$LOGI/$1.log" prichina
  prichina=$(svezhij-klon "$papka" "$repo" 2>&1) || { stroka "$imya" "ОШИБКА клона: ${prichina:-git}"; return 1; }
  if ( cd "$papka" && timeout 900 bash -c "$slovo" ) >"$log" 2>&1
  then stroka "$imya" "прошёл ($(git -C "$papka" rev-parse --short HEAD)): $(itog-loga "$log")"
  else stroka "$imya" "УПАЛ ($(git -C "$papka" rev-parse --short HEAD)): $(itog-loga "$log"); весь вывод — $log"; return 1
  fi
}

export -f zavisimosti shagi-run vypolnit-shagi test-ii-komanda test-npm test-proverka-yml
mkdir -p "$KOREN" "$LOGI"
upalo=0
{
  echo "=== Для Марьям (тесты) $(date '+%d.%m.%Y %H:%M') ==="
  while read -r imya repo slovo; do
    [ -n "$VYBOR" ] && [ "$VYBOR" != "$imya" ] && continue
    progon "$imya" "$repo" "$slovo" </dev/null || upalo=$((upalo + 1))
  done < <(testy)
  echo "упало: $upalo"
  echo "=== конец ==="
  exit "$upalo"
} | tee -a "$ZHURNAL"
exit "${PIPESTATUS[0]}"
