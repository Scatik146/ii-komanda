#!/usr/bin/env bash
# Сервер команды (WSL): чужие сборки, лежащие у нас файлами (WAForth, swipl-wasm в drakon-graf), — свежи ли; обновить с проверкой.
# Запуск в окне Ubuntu:
#   bash ~/ii-komanda/tools/server-sborki.sh            — только сверка с npm, ничего не меняет
#   bash ~/ii-komanda/tools/server-sborki.sh --obnovit  — отставшие: скачать с npm, заменить файлы, прогнать тесты стенда;
#                                                         тесты прошли — коммит и push в drakon-graf; нет — ничего не отправлено
# Наша версия — файл lib/VERSIYA стенда («пакет версия»), одно место. Заменяются только файлы, которые уже лежат в lib/:
# каждый ищется в пакете по имени; не нашёлся или нашёлся дважды — ОШИБКА, ничего не тронуто (кроме LICENSE — остаётся старый).
# Нужны: npm, node; для Пролога — google-chrome и python3 playwright. Нет программы для теста — не отправляем.

VLADELEC="Scatik146"
REPO="$HOME/rezerv/rabota/drakon-graf"
ZHURNAL="$HOME/rezerv/zhurnal-sborki.txt"
REZHIM="proverka"; [ "$1" = "--obnovit" ] && REZHIM="obnovit"

# сборки: «имя папка_стенда тест» — список сборок; тест — имя функции ниже
sborki() {
  echo "forth site/experiments/forth test-forth"
  echo "prolog site/experiments/prolog test-prolog"
}

stroka() { printf '%-8s %s\n' "$1" "$2"; }

# test-forth: 0, если «N из N» (все 20 тестов WAForth)
test-forth() {
  local itog; itog=$(cd "$REPO/site/experiments/forth" && timeout 120 node run-node.cjs 2>&1 | tail -1)
  echo "$itog"; [[ "$itog" =~ ^([0-9]+)\ из\ ([0-9]+) ]] && [ "${BASH_REMATCH[1]}" = "${BASH_REMATCH[2]}" ]
}

# test-prolog: 0, если стенд дал все три «совпало» и без ошибок страницы (код выхода стенда всегда 0 — судим по строкам)
test-prolog() {
  local v; v=$(cd "$REPO" && timeout 300 python3 tools/prolog-stend.py 2>/dev/null)
  echo "$v" | grep -E 'Совпало|вернулись|вложенности|ошибки страницы' | tr '\n' ' '
  echo "$v" | grep -qE 'Совпало ([0-9]+) из \1\.' &&
    echo "$v" | grep -qE ' ([0-9]+) из \1 вернулись' &&
    echo "$v" | grep -q 'Ошибки вложенности совпали' &&
    echo "$v" | grep -q 'ошибки страницы: нет' &&
    ! echo "$v" | grep -q '✗'
}

# svezhij-klon: drakon-graf рядом, без своих правок, на свежем main
svezhij-klon() {
  [ -d "$REPO/.git" ] || git clone -q "git@github.com:$VLADELEC/drakon-graf.git" "$REPO" </dev/null || return 1
  git -C "$REPO" diff --quiet && git -C "$REPO" diff --cached --quiet || { echo "в клоне чужие правки"; return 1; }
  git -C "$REPO" checkout -q main && git -C "$REPO" pull -q --ff-only </dev/null
}

# zamenit: lib пакет_папка → файлы lib/ из пакета (по имени); 1 — если хоть один не нашёлся однозначно
zamenit() {
  local lib="$1" pkg="$2" f imya najdeno
  for f in "$lib"/*; do
    imya=$(basename "$f"); [ "$imya" = VERSIYA ] && continue
    najdeno=$(find "$pkg" -type f -name "$imya")
    if [ "$(printf '%s' "$najdeno" | grep -c .)" = 1 ]; then cp "$najdeno" "$f"
    elif [ "$imya" = LICENSE ]; then :
    else echo "файл $imya: в пакете найдено $(printf '%s' "$najdeno" | grep -c .)"; return 1
    fi
  done
}

# obnovit: имя папка тест пакет старая новая → строка итога
obnovit() {
  local imya="$1" papka="$REPO/$2" test="$3" paket="$4" st="$5" nov="$6" tmp itog
  tmp=$(mktemp -d)
  ( cd "$tmp" && npm pack -s "$paket@$nov" >/dev/null 2>&1 && tar xzf ./*.tgz ) ||
    { stroka "$imya" "ОШИБКА: npm pack $paket@$nov"; rm -rf "$tmp"; return; }
  itog=$(zamenit "$papka/lib" "$tmp/package") ||
    { git -C "$REPO" checkout -q -- .; stroka "$imya" "ОШИБКА замены: $itog — откатила"; rm -rf "$tmp"; return; }
  rm -rf "$tmp"
  echo "$paket $nov" > "$papka/lib/VERSIYA"
  sed -i "/$paket/I s/${st//./\\.}/$nov/g" "$papka/README.md"   # точки версии — буквально
  if itog=$($test); then
    git -C "$REPO" add -A "$2" &&
      git -C "$REPO" commit -qm "Сборки: $paket $st → $nov (server-sborki.sh; тест: $itog)" &&
      git -C "$REPO" push -q </dev/null >/dev/null 2>&1 &&
      stroka "$imya" "ОБНОВЛЁН $st → $nov и отправлен; тест: $itog" ||
      stroka "$imya" "ОШИБКА коммита или отправки ($st → $nov); тест прошёл: $itog"
  else
    git -C "$REPO" checkout -q -- .; stroka "$imya" "ТЕСТ НЕ ПРОШЁЛ на $nov — откатила, ничего не отправлено: $itog"
  fi
}

# sverit: имя папка тест → строка итога (и обновление в режиме --obnovit)
sverit() {
  local imya="$1" papka="$2" test="$3" paket st nov
  read -r paket st < "$REPO/$papka/lib/VERSIYA" 2>/dev/null || { stroka "$imya" "ОШИБКА: нет $papka/lib/VERSIYA"; return; }
  command -v npm >/dev/null || { stroka "$imya" "ОШИБКА: на сервере нет npm (sudo apt install npm)"; return; }
  nov=$(npm view "$paket" version 2>&1) || { stroka "$imya" "ОШИБКА: npm view $paket — $(echo "$nov" | grep -m1 -i err)"; return; }
  if   [ "$st" = "$nov" ];         then stroka "$imya" "свежий: $paket $st"
  elif [ "$REZHIM" = proverka ];   then stroka "$imya" "отстаёт: $paket $st, на npm $nov (обновить: --obnovit)"
  else obnovit "$imya" "$papka" "$test" "$paket" "$st" "$nov"
  fi
}

mkdir -p "$(dirname "$REPO")"
{
  echo "=== Для Марьям (сборки, $REZHIM) $(date '+%d.%m.%Y %H:%M') ==="
  if svezhij-klon; then
    sborki | while read -r imya papka test; do sverit "$imya" "$papka" "$test"; done
  else stroka "клон" "ОШИБКА: drakon-graf в $REPO"
  fi
  echo "=== конец ==="
} | tee -a "$ZHURNAL"
