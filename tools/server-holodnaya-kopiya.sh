#!/usr/bin/env bash
# Сервер команды (WSL): холодная копия — все зеркала ~/rezerv/github в папку с датой, по одному файлу .bundle.
# Зачем: зеркала обновляются сами и повторят порчу на GitHub; холодная копия с датой не меняется (учитель 18.12.2026 20:58).
# Запуск в окне Ubuntu:  bash ~/ii-komanda/tools/server-holodnaya-kopiya.sh
# Проверить готовую копию (и ту, что на флешке):  bash …/server-holodnaya-kopiya.sh --proverit ПАПКА
# Ничего не удаляет и готовую копию не переписывает. Код выхода: 0 — копия целая, 1 — есть беда.
# В копии есть приватные репозитории, без шифра: флешку держать дома. Имена на экран выводятся только при ошибке.

ZERKALA="${ZERKALA:-$HOME/rezerv/github}"
HOLOD="${HOLOD:-$HOME/rezerv/holodnaya}"

# beda: сообщение об ошибке → на экран; код 1
beda() { echo "БЕДА: $1"; return 1; }

# imena: имена зеркал, по одному в строке
imena() { find "$ZERKALA" -mindepth 1 -maxdepth 1 -type d -name '*.git' -printf '%f\n' | sed 's/\.git$//' | sort; }

# pusto: зеркало исправно, но в нём нет ни одной ветки и метки (испорченное — не пустое: пойдёт в упаковку и даст БЕДУ)
pusto() {
  local ssylki
  ssylki="$(git --git-dir="$ZERKALA/$1.git" for-each-ref --count=1 2>/dev/null)" && [ -z "$ssylki" ]
}

# upakovat: зеркало имени → файл имя.bundle в папке (вся история, все ветки и метки)
upakovat() { git --git-dir="$ZERKALA/$1.git" bundle create -q "$2/$1.bundle" --all </dev/null 2>/dev/null; }

# upakovat-vse: каждое зеркало → файл; пустые — в список pustye.txt; код 1, если хоть одно не вышло
upakovat-vse() {
  local papka="$1" imya kod=0
  while read -r imya; do
    if pusto "$imya"; then
      echo "$imya" >> "$papka/pustye.txt"
    else
      upakovat "$imya" "$papka" || { beda "не упакован $imya"; kod=1; }
    fi
  done < <(imena)
  return "$kod"
}

# pamyatka: как вернуть репозиторий из файла — рядом с файлами
pamyatka() {
  cat > "$1/KAK-VERNUT.txt" <<'T'
Холодная копия репозиториев. Один файл .bundle - один репозиторий со всей историей.
Вернуть в папку:          git clone ИМЯ.bundle ИМЯ
Вернуть целиком (зеркало): git clone --mirror ИМЯ.bundle ИМЯ.git
Проверить целость файлов: sha256sum -c SUMMY.txt
T
}

# summy: контрольные суммы всех файлов .bundle → SUMMY.txt
summy() { (cd "$1" && sha256sum -- *.bundle > SUMMY.txt); }

# summy-sovpali: файлы те же, что при сборке
summy-sovpali() { (cd "$1" && sha256sum --quiet -c SUMMY.txt) || beda "файлы не совпали с SUMMY.txt"; }

# otkryvaetsya: файл разворачивается в настоящий репозиторий, объекты целы (проба во временной папке)
otkryvaetsya() {
  local proba kod=0
  proba="$(mktemp -d)"
  git clone -q --mirror "$1" "$proba/r.git" </dev/null 2>/dev/null && git -C "$proba/r.git" fsck --no-dangling >/dev/null 2>&1 || kod=1
  rm -rf -- "$proba"
  return "$kod"
}

# otkryvayutsya-vse: каждый файл папки открывается; код 1, если хоть один нет
otkryvayutsya-vse() {
  local fajl kod=0
  for fajl in "$1"/*.bundle; do
    otkryvaetsya "$fajl" || { beda "не открывается $(basename "$fajl")"; kod=1; }
  done
  return "$kod"
}

# proverit: папка копии → суммы совпали и все файлы открываются
proverit() {
  local kod=0
  [ -f "$1/SUMMY.txt" ] || { beda "в папке нет SUMMY.txt: $1"; return 1; }
  summy-sovpali "$1" || kod=1
  otkryvayutsya-vse "$1" || kod=1
  return "$kod"
}

# sobrat: новая папка с датой → упаковать, посчитать суммы; недоделанная остаётся с хвостом .nedodelana
sobrat() {
  local chern="$1.nedodelana"
  [ -n "$(imena)" ] || { beda "нет зеркал в $ZERKALA — сначала server-rezerv.sh"; return 1; }
  mkdir -p "$HOLOD" && mkdir "$chern" || { beda "папка не создана: $chern"; return 1; }
  upakovat-vse "$chern" && pamyatka "$chern" && summy "$chern" && proverit "$chern" && mv -T -- "$chern" "$1"
}

# itog: сводка для чата, без имён репозиториев
itog() {
  echo "зеркал: $(imena | wc -l), файлов в копии: $(find "$1" -name '*.bundle' | wc -l), пустых: $(cat "$1/pustye.txt" 2>/dev/null | wc -l)"
  echo "размер: $(du -sh "$1" | cut -f1)"
  echo "папка: $1"
}

glavnoe() {
  local papka="$HOLOD/$(date '+%Y-%m-%d_%H%M')" kod=0
  echo "=== Для Марьям (холодная копия) $(date '+%d.%m.%Y %H:%M') ==="
  if [ "$1" = "--proverit" ]; then proverit "$2" || kod=1; else sobrat "$papka" && itog "$papka" || kod=1; fi
  [ "$kod" = 0 ] && echo "итог: копия целая" || echo "итог: НЕ ГОТОВО"
  echo "=== конец ==="
  return "$kod"
}

glavnoe "$@"
