#!/usr/bin/env bash
# Сервер команды (WSL Ubuntu): опись — что поставлено руками, что стартует само, что занимает место.
# Только читает: ничего не ставит и не удаляет, sudo не нужен. Версии и железо — соседний tools/server-svodka.sh.
# Запуск в окне Ubuntu одной строкой:
#   curl -fsSL https://raw.githubusercontent.com/Scatik146/ii-komanda/main/tools/server-opis-ubuntu.sh | bash
# Без адресов, ключей и имён приватных репозиториев. Итог — в komanda/SERVER.md (переносит Марьям).

razdel() { printf '\n--- %s ---\n' "$1"; }
est() { command -v "$1" >/dev/null 2>&1; }

rukami() {                       # пакеты, поставленные после установки системы, а не вместе с ней
  est apt-mark || { echo "apt нет"; return; }
  local iznachalno=/var/log/installer/initial-status.gz
  if [ -r "$iznachalno" ]; then
    comm -23 <(apt-mark showmanual | sort -u) <(gzip -dc "$iznachalno" | sed -n 's/^Package: //p' | sort -u)
  else
    echo "исходного списка системы нет, поэтому только число: $(apt-mark showmanual | wc -l); смотреть команды ниже"
  fi | paste -sd' ' | fold -s -w 110
}

istoriya() {                     # что ставили через apt, последние 20 команд
  grep -h '^Commandline: .*install' /var/log/apt/history.log 2>/dev/null | sed 's/^Commandline: //' | tail -20
}

snapy()  { est snap && snap list 2>/dev/null || echo "нет"; }
svoi()   { ls ~/.local/bin ~/bin 2>/dev/null | grep -v ':$' | sed '/^$/d' | paste -sd' '; }
sluzhby() {                      # включённые службы
  est systemctl && systemctl list-unit-files --type=service --state=enabled --no-legend 2>/dev/null | awk '{print $1}' | paste -sd' ' | fold -s -w 110
}
raspisanie() { crontab -l 2>/dev/null | grep -cv -e '^#' -e '^\s*$' || true; }
mesto()  { du -sh ~/rezerv ~/ii-komanda ~/.cache ~/.local 2>/dev/null | sed "s#$HOME#~#"; }

echo "=== Для Марьям (опись Ubuntu) $(date '+%d.%m.%Y %H:%M') ==="
razdel "поставлено руками";       rukami
razdel "команды apt install";     istoriya
razdel "snap";                    snapy
razdel "свои программы";          svoi
razdel "службы при запуске";      sluzhby
razdel "строк в cron";            raspisanie
razdel "место";                   mesto
razdel "память";                  free -m | head -2
echo "=== конец ==="
