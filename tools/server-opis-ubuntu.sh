#!/usr/bin/env bash
# Сервер команды (SCATIKSERVER, раньше WSL Ubuntu): опись — что поставлено руками, что стартует само, что занимает место.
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
  grep -h '^Commandline: .*install' /var/log/apt/history.log 2>/dev/null | sed 's/^Commandline: //' | cut -c1-200 | tail -20
}

snapy()  { est snap && snap list 2>/dev/null || echo "нет"; }
svoi()   { ls ~/.local/bin ~/bin 2>/dev/null | grep -v ':$' | sed '/^$/d' | paste -sd' '; }
sluzhby() {                      # включённые службы
  est systemctl && systemctl list-unit-files --type=service --state=enabled --no-legend 2>/dev/null | awk '{print $1}' | paste -sd' ' | fold -s -w 110
}
chuzhie() {                      # пакеты не из Ubuntu: имя и версия (Chrome, ZCode, Karing…)
  est apt || { echo "apt нет"; return; }
  local kod; kod=$(. /etc/os-release; echo "$VERSION_CODENAME")
  # оба признака: источник — не архив Ubuntu, и сопровождающий — не Ubuntu и не Debian
  join <(LC_ALL=C apt list --installed 2>/dev/null | awk -v k="$kod" -F'[/ ]' 'NF>3 && $2 !~ k {print $1, $3}' | LC_ALL=C sort) \
       <(dpkg-query -W -f='${Package}\t${Maintainer}\n' | grep -vi -e ubuntu -e debian | cut -f1 | LC_ALL=C sort -u)
}
versii() {                       # рабочие программы команды: версия или НЕТ
  local p
  for p in git gh curl python3 pip3 swipl gforth node npm tmux ssh ffmpeg docker google-chrome yandex-browser-stable claude; do
    est "$p" || { printf '%-22s НЕТ\n' "$p"; continue; }
    case "$p" in ssh) printf '%-22s %s\n' "$p" "$(ssh -V 2>&1 | cut -c1-60)" ;;
      tmux) printf '%-22s %s\n' "$p" "$(tmux -V)" ;;
      ffmpeg) printf '%-22s %s\n' "$p" "$(ffmpeg -version 2>/dev/null | head -1 | cut -c1-60)" ;;
      *) printf '%-22s %s\n' "$p" "$(timeout 20 "$p" --version 2>&1 </dev/null | head -1 | cut -c1-60)" ;;
    esac
  done
  printf '%-22s %s\n' playwright "$(python3 -c 'from importlib.metadata import version; print(version("playwright"))' 2>/dev/null || echo НЕТ)"
}
okonnye() {                      # программы с окном — что видно в меню
  grep -L '^NoDisplay=true' /usr/share/applications/*.desktop ~/.local/share/applications/*.desktop 2>/dev/null |
    xargs -r -d '\n' -n1 basename -s .desktop | sort -u | paste -sd' ' | fold -s -w 110
}
npm-obshchie() { est npm && npm ls -g --depth=0 2>/dev/null | tail -n +2; }
pip-svoi()     { est pip3 && pip3 list --user 2>/dev/null | tail -n +3; }
tajmery()      { est systemctl && systemctl --user list-timers --all --no-legend --no-pager 2>/dev/null | grep -o '[^ ]*\.timer' | paste -sd' '; }
raspisanie() { crontab -l 2>/dev/null | grep -cv -e '^#' -e '^\s*$' || true; }
mesto()  { du -sh ~/rezerv ~/ii-komanda ~/.cache ~/.local 2>/dev/null | sed "s#$HOME#~#"; }

echo "=== Для Марьям (опись Ubuntu) $(date '+%d.%m.%Y %H:%M') ==="
razdel "программы команды";       versii
razdel "не из Ubuntu";            chuzhie
razdel "в меню";                  okonnye
razdel "папка /opt";              ls /opt 2>/dev/null | paste -sd' '
razdel "npm общие";               npm-obshchie
razdel "pip свои";                pip-svoi
razdel "свои таймеры";            tajmery
razdel "поставлено руками";       rukami
razdel "команды apt install";     istoriya
razdel "snap";                    snapy
razdel "свои программы";          svoi
razdel "службы при запуске";      sluzhby
razdel "строк в cron";            raspisanie
razdel "место";                   mesto
razdel "память";                  free -m | head -2
echo "=== конец ==="
