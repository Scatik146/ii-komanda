#!/usr/bin/env bash
# Сервер команды (WSL): форки Scatik146 — свежи ли против оригинала (upstream); обновить, если можно без риска.
# Запуск в окне Ubuntu:
#   bash ~/ii-komanda/tools/server-forki.sh            — только проверка, ничего не меняет
#   bash ~/ii-komanda/tools/server-forki.sh --obnovit  — ещё и перемотать отставшие форки (только fast-forward)
# Оригинал и ветки скрипт берёт из API GitHub (без ключа): ветка по умолчанию форка против ветки по умолчанию оригинала.
# Перемотка — только если в форке НЕТ своих коммитов. Есть свои — строка «СВОИ КОММИТЫ», ничего не трогаем:
# слияние решает учитель. Без силы и без удаления.
# Отправка — в GitHub по ключу ~/.ssh/id_ed25519 (server-git.sh); на SourceCraft форк уйдёт ночным server-rezerv.sh.
# Для проверки без API: FORKI_SPISOK=файл со строками «имя ветка владелец/оригинал ветка_оригинала».

VLADELEC="Scatik146"
PAPKA="$HOME/rezerv/forki"
ZHURNAL="$HOME/rezerv/zhurnal-forki.txt"
REZHIM="proverka"; [ "$1" = "--obnovit" ] && REZHIM="obnovit"

stroka() { printf '%-12s %s\n' "$1" "$2"; }

# imena-forkov: имена публичных форков — из API GitHub
imena-forkov() {
  curl -fsS "https://api.github.com/users/$VLADELEC/repos?per_page=100" |
    python3 -c 'import json,sys; print("\n".join(r["name"] for r in json.load(sys.stdin) if r["fork"]))'
}

# opisanie: имя → строка «имя ветка оригинал ветка_оригинала»
opisanie() {
  curl -fsS "https://api.github.com/repos/$VLADELEC/$1" |
    python3 -c 'import json,sys; d=json.load(sys.stdin); p=d["parent"]; print(d["name"], d["default_branch"], p["full_name"], p["default_branch"])'
}

forki() {
  if [ -n "$FORKI_SPISOK" ]; then grep -v -e '^\s*$' -e '^#' "$FORKI_SPISOK"
  else imena-forkov | while read -r imya; do opisanie "$imya"; done
  fi
}

# vzyat: имя адрес ветка ссылка → ветку адреса в ссылку склада; код выхода git
vzyat() {
  git -C "$PAPKA/$1.git" fetch -q --no-tags "$2" "+refs/heads/$3:$4" </dev/null 2>/dev/null
}

# peremotat: имя ветка → ветка форка в GitHub = оригинал (только вперёд, без силы)
peremotat() {
  git -C "$PAPKA/$1.git" push -q "git@github.com:$VLADELEC/$1.git" "refs/forki/orig:refs/heads/$2" </dev/null >/dev/null 2>&1
}

# sverit: имя ветка оригинал ветка_оригинала → строка итога
sverit() {
  local imya="$1" vetka="$2" orig="$3" vetka_o="$4" cel="$PAPKA/$1.git" svoi otstaet itog
  [ -d "$cel" ] || git init -q --bare "$cel"
  vzyat "$imya" "https://github.com/$VLADELEC/$imya.git" "$vetka" refs/forki/nash &&
    vzyat "$imya" "https://github.com/$orig.git" "$vetka_o" refs/forki/orig ||
    { stroka "$imya" "ОШИБКА чтения ($orig $vetka_o)"; return; }
  read -r svoi otstaet < <(git -C "$cel" rev-list --left-right --count refs/forki/nash...refs/forki/orig)
  itog="свои $svoi, отстаёт на $otstaet; оригинал $orig ($vetka_o), наша ветка $vetka"
  if   [ "$otstaet" = 0 ];          then stroka "$imya" "свежий; $itog"
  elif [ "$svoi" != 0 ];            then stroka "$imya" "СВОИ КОММИТЫ — не трогаю, решает учитель; $itog"
  elif [ "$REZHIM" = proverka ];    then stroka "$imya" "можно перемотать (--obnovit); $itog"
  elif peremotat "$imya" "$vetka";  then stroka "$imya" "ПЕРЕМОТАН на $(git -C "$cel" rev-parse --short refs/forki/orig); $itog"
  else                                   stroka "$imya" "ОШИБКА отправки; $itog"
  fi
}

mkdir -p "$PAPKA"
{
  echo "=== Для Марьям (форки, $REZHIM) $(date '+%d.%m.%Y %H:%M') ==="
  forki | while read -r imya vetka orig vetka_o; do sverit "$imya" "$vetka" "$orig" "$vetka_o"; done
  echo "=== конец ==="
} | tee -a "$ZHURNAL"
