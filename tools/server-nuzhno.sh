#!/usr/bin/env bash
# Сервер команды (WSL): чего не хватает нашим скриптам и «колыбели» — проверка и (по флагу) установка.
# Запуск в окне Ubuntu:
#   bash ~/ii-komanda/tools/server-nuzhno.sh             — только проверка: есть / НЕТ, кому нужно, версия
#   bash ~/ii-komanda/tools/server-nuzhno.sh --ustanovit — поставить недостающее (спросит пароль sudo)
# Список «что кому нужно» — одно место: функция nuzhno ниже. Новое требование — строкой туда.

REZHIM="proverka"; [ "$1" = "--ustanovit" ] && REZHIM="ustanovit"
NODE_MIN=20                       # drakon-graf и календарь собираются на GitHub под node 22; ниже 20 — не годится

# nuzhno: «имя команда_проверки пакет_apt кому» — пакет «-» ставится особо (функция ustanovit-osobo)
nuzhno() {
  cat <<'E'
git        git          git            все скрипты
curl       curl         curl           server-rezerv, server-forki (API GitHub)
python3    python3      python3        ii.py, колыбель, блок удивления, стенд Пролога
pip        pip3         python3-pip    установка playwright
swipl      swipl        swi-prolog     колыбель (doska.pl), Форто-Пролог
gforth     gforth       gforth         Форто-Пролог, ядро трит
node       node         nodejs         server-sborki (тест Форта), сборка drakon-graf и календаря
npm        npm          npm            server-sborki (сверка с npm), сборки сайтов
chrome     google-chrome -             стенд Пролога (prolog-stend.py)
playwright playwright   -              стенд Пролога (prolog-stend.py)
E
}

stroka() { printf '%-11s %-5s %-34s %s\n' "$1" "$2" "$3" "$4"; }

# est: имя команда → 0, если есть; печатает версию
est() {
  case "$1" in
    playwright) python3 -c 'import playwright; from importlib.metadata import version; print(version("playwright"))' 2>/dev/null ;;
    node) command -v node >/dev/null && node --version ;;
    *) command -v "$2" >/dev/null && { "$2" --version 2>&1 | head -1 | cut -c1-34; } ;;
  esac
}

# staryj-node: 0, если node есть, но ниже NODE_MIN
staryj-node() {
  local v; v=$(node --version 2>/dev/null | tr -d v | cut -d. -f1)
  [ -n "$v" ] && [ "$v" -lt "$NODE_MIN" ]
}

ustanovit-osobo() {               # chrome и playwright — не из apt Ubuntu
  case "$1" in
    chrome) local deb=/tmp/google-chrome.deb
            curl -fsSL -o "$deb" https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb &&
              sudo apt-get install -y "$deb" ;;
    playwright) pip3 install --user --break-system-packages playwright ;;   # браузер берём системный google-chrome
  esac
}

mkdir -p "$HOME/rezerv"
{
  echo "=== Для Марьям (что нужно серверу, $REZHIM) $(date '+%d.%m.%Y %H:%M') ==="
  NET_APT=(); NET_OSOBO=()
  while read -r imya komanda paket komu; do
    if versiya=$(est "$imya" "$komanda"); then
      if [ "$imya" = node ] && staryj-node; then
        stroka "$imya" "СТАР" "$versiya (нужно ≥ $NODE_MIN)" "$komu"; NET_OSOBO+=(node-novyj)
      else stroka "$imya" "есть" "$versiya" "$komu"
      fi
    else
      stroka "$imya" "НЕТ" "" "$komu"
      [ "$paket" = - ] && NET_OSOBO+=("$imya") || NET_APT+=("$paket")
    fi
  done < <(nuzhno)
  [ -f "$HOME/.ii-komanda.env" ] && stroka "ключи" "есть" "~/.ii-komanda.env" "колыбель (ИИ по API)" ||
    stroka "ключи" "НЕТ" "~/.ii-komanda.env" "колыбель (ИИ по API): tools/server-klyuchi.sh"

  if [ ${#NET_APT[@]} -eq 0 ] && [ ${#NET_OSOBO[@]} -eq 0 ]; then echo "всё на месте"
  elif [ "$REZHIM" = proverka ]; then
    echo "не хватает: ${NET_APT[*]} ${NET_OSOBO[*]}"
    echo "поставить: bash ~/ii-komanda/tools/server-nuzhno.sh --ustanovit"
  else
    [ ${#NET_APT[@]} -gt 0 ] && sudo apt-get update -q && sudo apt-get install -y "${NET_APT[@]}"
    for x in "${NET_OSOBO[@]}"; do
      if [ "$x" = node-novyj ]; then echo "node старый: ставить свежий — отдельным решением учителя (NodeSource), сам не ставлю"
      else ustanovit-osobo "$x"
      fi
    done
    echo "--- после установки:"
    REZHIM=proverka bash "$0" | grep -E 'НЕТ|СТАР|всё на месте'
  fi
  echo "=== конец ==="
} 2>&1 | tee -a "$HOME/rezerv/zhurnal-nuzhno.txt"
