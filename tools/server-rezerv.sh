#!/usr/bin/env bash
# Сервер команды (WSL): полные копии ВСЕХ репозиториев Scatik146 с GitHub (шаг «в»).
# Копия — «зеркало» (git clone --mirror): вся история, все ветки и метки. Повторный запуск — обновляет.
# Запуск в окне Ubuntu:  bash ~/ii-komanda/tools/server-rezerv.sh
# Публичные репозитории скрипт находит сам (новые подхватятся). Приватные — по списку в ~/.ii-rezerv-privatnye
# (по имени в строке; файл вне репозитория — названия приватных репозиториев в публичный не кладём).
# SourceCraft: после обновления зеркала шлёт его ветки и метки на SourceCraft — по списку ~/.ii-rezerv-sourcecraft,
# строка «имя_на_GitHub адрес_SourceCraft». Ключ — отдельный, ~/.ssh/id_ed25519_sourcecraft (решение учителя 15.12).
# Без силы и без удаления: разошлась ветка — строка «ОШИБКА отправки», на SourceCraft ничего не затёрто.

VLADELEC="Scatik146"
PAPKA="$HOME/rezerv/github"
ZHURNAL="$HOME/rezerv/zhurnal.txt"
PRIVATNYE="$HOME/.ii-rezerv-privatnye"
SPISOK_SC="$HOME/.ii-rezerv-sourcecraft"
KLYUCH_SC="$HOME/.ssh/id_ed25519_sourcecraft"

stroka() { printf '%-26s %s\n' "$1" "$2"; }

publichnye() {                   # имена публичных репозиториев — из API GitHub, без ключа
  curl -fsS "https://api.github.com/users/$VLADELEC/repos?per_page=100" |
    python3 -c 'import json,sys; print("\n".join(r["name"] for r in json.load(sys.stdin)))'
}

privatnye() {                    # имена из файла, без пустых строк и комментариев
  [ -f "$PRIVATNYE" ] && grep -v -e '^\s*$' -e '^#' "$PRIVATNYE"
}

zerkalo() {                      # имя → создать или обновить зеркало; печатает итог
  local imya="$1" cel="$PAPKA/$1.git"
  if [ -d "$cel" ]; then
    git -C "$cel" remote update --prune </dev/null >/dev/null 2>&1 && stroka "$imya" "обновлён" || stroka "$imya" "ОШИБКА обновления"
  else
    git clone -q --mirror "git@github.com:$VLADELEC/$imya.git" "$cel" </dev/null 2>/dev/null && stroka "$imya" "скопирован" || stroka "$imya" "ОШИБКА копирования"
  fi
}

vse-zerkala() {
  { publichnye; privatnye; } | sort -u | while read -r imya; do zerkalo "$imya"; done
}

# пары-sc: строки «имя адрес» из списка SourceCraft, без пустых строк и комментариев
pary-sc() {
  [ -f "$SPISOK_SC" ] && grep -v -e '^\s*$' -e '^#' "$SPISOK_SC"
}

# na-sourcecraft: зеркало имени → ветки и метки по адресу, без силы и без удаления; печатает итог
na-sourcecraft() {
  local imya="$1" adres="$2" cel="$PAPKA/$1.git"
  GIT_SSH_COMMAND="ssh -i $KLYUCH_SC -o IdentitiesOnly=yes" \
    git -C "$cel" push -q "$adres" 'refs/heads/*:refs/heads/*' 'refs/tags/*:refs/tags/*' </dev/null >/dev/null 2>&1 \
    && stroka "$imya → SourceCraft" "отправлен" || stroka "$imya → SourceCraft" "ОШИБКА отправки"
}

vse-sourcecraft() {
  pary-sc | while read -r imya adres; do na-sourcecraft "$imya" "$adres"; done
}

mkdir -p "$PAPKA"
{
  echo "=== Для Марьям (резерв) $(date '+%d.%m.%Y %H:%M') ==="
  vse-zerkala
  vse-sourcecraft
  stroka "всего на диске" "$(du -sh "$PAPKA" | cut -f1)"
  echo "=== конец ==="
} | tee -a "$ZHURNAL"
