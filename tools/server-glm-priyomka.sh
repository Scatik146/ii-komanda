#!/usr/bin/env bash
# SCATIKSERVER: чужая приёмка силами GLM. Ждёт, пока освободится очередь GLM, запускает своё задание и сам отдаёт ответ в GitHub.
# Чужую очередь не трогает и не торопит. Работает в tmux «priyomka»: терминал можно закрыть, сервер — нет.
# Запуск:   bash ~/ii-komanda/tools/server-glm-priyomka.sh 069 P1 P2          — встать в очередь
#           bash …/server-glm-priyomka.sh --srazu 069 P1 P2                   — очереди сейчас нет, начинать
#           bash …/server-glm-priyomka.sh --hod 069                           — чем занято
#           bash …/server-glm-priyomka.sh --stop                              — снять приёмщика (очередь GLM не останавливает)
# Задание — komanda/zadaniya/НОМЕР/glm/: zadanie.md, части, sobrat_papku.sh. Ответ — komanda/zadaniya/proverki/НОМЕР/.
# Ответу GLM не верим на слово: файлы копии сверяются по суммам; ссылки вместо файлов, ключи и большие файлы не уходят;
# программы GLM здесь не запускаются — их проверяет Марьям у себя. Отправка обычная, без --force, со сверкой.

SAM=$(realpath "$0"); SESSIYA=priyomka; GLM_SESSIYA=glm
KOMANDA="${KOMANDA:-$HOME/ii-komanda}"; SKLAD="${SKLAD:-$HOME/priyomka}"; PERIOD="${PERIOD:-60}"
OCHERED="${OCHERED:-$KOMANDA/tools/server-glm-ochered.sh}"
ADRES="${ADRES:-git@github.com:Scatik146/ii-komanda.git}"   # по ssh: по https сервер читает, но писать не может
export GIT_TERMINAL_PROMPT=0 GIT_SSH_COMMAND="ssh -o BatchMode=yes"
DOM="$HOME/.shchupalce-glm"; PREDEL_FAJLA=500000

pishi() { echo "$(date '+%d.%m %H:%M') $*" | tee -a "$MESTO/hod.txt"; }
beda()  { echo "СТОП: $*"; exit 1; }

idet() { tmux has-session -t "=$GLM_SESSIYA" 2>/dev/null; }             # очередь GLM работает?

chya-papka() {                   # папка очереди GLM — из команды, которой она запущена; не узнала — пусто
  tmux list-panes -t "=$GLM_SESSIYA:" -F '#{pane_start_command}' 2>/dev/null | sed -n "s/.*--ochered '\([^']*\)'.*/\1/p" | head -1
}

zakonchila() { tail -1 "$1/zhurnal.txt" 2>/dev/null | grep -qE '=== (ВСЁ ГОТОВО|КОНЕЦ)|СТОП:'; }

chto-vidno() {                   # чем занимался GLM: последняя строка журнала каждой очереди за трое суток
  local f
  echo "Что вижу по журналам очередей (~/ПАПКА/zhurnal.txt):"
  find "$HOME" -maxdepth 2 -name zhurnal.txt -mtime -3 2>/dev/null | while read -r f; do echo "  $(dirname "$f"): $(tail -1 "$f" | cut -c1-120)"; done
  pgrep -f '/opt/ZCode/zcode' >/dev/null && echo "  программа ZCode открыта (работает она или ждёт — не вижу)" || echo "  программа ZCode закрыта"
}

zhdat-glm() {                    # до конца очереди; оборвана без конца (её остановили) — ждём, пока продолжат
  local papka="" skazala=""
  while :; do
    if idet; then
      [ -z "$papka" ] && papka=$(chya-papka) && pishi "GLM занят: ${papka:-папку не узнала}"; skazala=""
    elif [ -z "$papka" ] || zakonchila "$papka"; then
      break
    elif [ -z "$skazala" ]; then
      pishi "очередь $papka оборвана, не закончена: жду, пока её продолжат"; skazala=1
    fi
    sleep "$PERIOD"
  done
  pishi "GLM свободен"
}

svezhij() {                      # свежая копия ii-komanda в новой папке: ~/ii-komanda не трогаем
  rm -rf "$MESTO/klon"
  git clone -q --depth 1 "$ADRES" "$MESTO/klon" </dev/null
}

sobrat() {                       # папка для GLM и суммы её файлов; суммы лежат там, куда GLM не достаёт
  [ -f "$MESTO/summy" ] && [ -d "$PAPKA" ] && { pishi "папка уже собрана, продолжаю"; return 0; }
  svezhij && ( cd "$MESTO/klon" && bash "komanda/zadaniya/$NOMER/glm/sobrat_papku.sh" "$PAPKA" ) | tee -a "$MESTO/hod.txt"
  [ -f "$PAPKA/zadanie.md" ] || return 1
  ( cd "$PAPKA" && find . -type f -print0 | sort -z | xargs -0 sha256sum ) > "$MESTO/summy"
}

rabota() {                       # запустить очередь GLM и дождаться; заняли раньше нас — ждём ещё
  local popytka
  for popytka in 1 2 3; do
    if bash "$OCHERED" "$PAPKA" "$@" >> "$MESTO/hod.txt" 2>&1; then
      sleep 2; zhdat-glm; return 0
    fi
    idet || return 1
    zhdat-glm
  done
  return 1
}

suhoj() {                        # настоящий файл, не ссылка, не велик
  [ -f "$1" ] && [ ! -L "$1" ] && [ "$(stat -c %s "$1")" -le "$PREDEL_FAJLA" ]
}

bez-tajn() {                     # в файлах нет ключей: образцы из otpravit.py и свои ключи щупальца; 0 — чисто
  python3 -I - "$MESTO/klon/tools" "$DOM" "$@" <<'P'
import re, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import otpravit
dom, fajly = Path(sys.argv[2]), [Path(x) for x in sys.argv[3:]]
svoi = set()
for p in [dom / 'klyuch', *dom.glob('.zcode/v2/cred*.json')]:
    if p.is_file():
        svoi |= {s for s in re.findall(r'[A-Za-z0-9+/=_.:-]{32,}', p.read_text('utf-8', 'replace')) if 'coding-plan' not in s}
bedy = []
for f in fajly:
    tekst = f.read_text('utf-8', 'replace')
    bedy += otpravit.tajny([(f.name, n, s) for n, s in enumerate(tekst.split('\n'), 1)])
    bedy += [f'ключ щупальца: {f.name}'] if any(s in tekst for s in svoi) else []
print('\n'.join(bedy))
sys.exit(1 if bedy else 0)
P
}

otobrat() {                      # что можно отдать: ответы, программы проверки, журнал GLM → папка otdat
  local x f tajny; rm -rf "$MESTO/otdat"; mkdir -p "$MESTO/otdat"
  for f in zhurnal.txt $(for x in "$@"; do echo "otvet-$x.md proverka-$x.py"; done); do
    if ! [ -e "$PAPKA/$f" ] && ! [ -L "$PAPKA/$f" ]; then pishi "$f: нет"
    elif ! suhoj "$PAPKA/$f"; then pishi "$f: НЕ ОТДАЮ — ссылка или больше $PREDEL_FAJLA байт"
    elif cp -P "$PAPKA/$f" "$MESTO/proba" && ! tajny=$(bez-tajn "$MESTO/proba" 2>&1); then pishi "$f: НЕ ОТДАЮ — похоже на ключ: $(echo "$tajny" | head -2 | cut -c1-60 | tr '\n' ' ')"
    else mv "$MESTO/proba" "$MESTO/otdat/$f"; pishi "$f: есть, $(stat -c %s "$MESTO/otdat/$f") байт"; fi
  done
}

sverit-summy() {                 # менял ли GLM то, что проверял
  local bedy; bedy=$(cd "$PAPKA" && sha256sum -c --quiet "$MESTO/summy" 2>&1 | head -5 | cut -c1-200)
  [ -z "$bedy" ] && pishi "копия кода не изменена: $(wc -l < "$MESTO/summy") файлов" || pishi "ВНИМАНИЕ, файлы копии изменены: $bedy"
}

otdat() {                        # отдать «слова коммита»: только свою папку; второй чат успел — взять его и повторить
  local kuda="komanda/zadaniya/proverki/$NOMER" n zdes tam
  svezhij || { pishi "GitHub: не взяла свежее"; return 1; }
  mkdir -p "$MESTO/klon/$kuda"; cp "$MESTO/hod.txt" "$MESTO/klon/$kuda/hod.txt"
  cp "$MESTO"/otdat/* "$MESTO/klon/$kuda/" 2>/dev/null
  git -C "$MESTO/klon" add -- "$kuda" && git -C "$MESTO/klon" commit -q -m "$1" || { pishi "GitHub: нечего отдавать"; return 1; }
  for n in 1 2 3 4 5; do
    git -C "$MESTO/klon" push -q origin HEAD:main </dev/null 2>"$MESTO/oshibka"
    zdes=$(git -C "$MESTO/klon" rev-parse HEAD); tam=$(git -C "$MESTO/klon" ls-remote origin refs/heads/main </dev/null | cut -f1)
    [ "$zdes" = "$tam" ] && { pishi "на GitHub: ${zdes:0:7}, здесь тот же"; return 0; }
    sleep 5; git -C "$MESTO/klon" pull -q --rebase origin main </dev/null 2>>"$MESTO/oshibka" || git -C "$MESTO/klon" rebase --abort 2>/dev/null
  done
  pishi "GitHub: НЕ отдано: $(tail -c 300 "$MESTO/oshibka" | tr '\n' ' ')"; return 1
}

fon() {                          # вся работа по порядку
  [ -n "$SRAZU" ] || zhdat-glm
  if ! sobrat; then pishi "СТОП: папка не собралась"
  elif rabota "$@"; then sverit-summy; otobrat "$@"; pishi "=== ПРИЁМКА $NOMER: GLM ЗАКОНЧИЛ ==="
  else pishi "СТОП: очередь GLM не пошла, причина выше"; fi
  otdat "Задание $NOMER: ответ GLM с сервера, Марьям ещё не проверяла"
}

[ "$1" = --srazu ] && { SRAZU=1; shift; }
case "$1" in
  --hod)  tail -20 "$SKLAD/$2/hod.txt"; exit ;;
  --stop) tmux kill-session -t "=$SESSIYA" && echo "приёмщик снят"; exit ;;
  --fon)  shift; FON=1; [ "$1" = --srazu ] && { SRAZU=1; shift; } ;;
esac
NOMER="$1"; shift; MESTO="$SKLAD/$NOMER"; PAPKA="$MESTO/glm"
[[ "$NOMER" =~ ^[0-9]{3}[a-z]?$ ]] && [ $# -gt 0 ] || beda "нужны номер задания и части: 069 P1 P2"
[ -n "$FON" ] && { fon "$@"; exit; }

for x in tmux git python3 sha256sum; do command -v "$x" >/dev/null || beda "нет программы $x"; done
[ -f "$OCHERED" ] || beda "не нашла очередь GLM: $OCHERED"
[ -d "$KOMANDA/komanda/zadaniya/$NOMER/glm" ] || beda "нет задания $NOMER/glm: сначала git pull"
tmux has-session -t "=$SESSIYA" 2>/dev/null && beda "приёмщик уже стоит: --hod $NOMER"
idet || [ -n "$SRAZU" ] || { chto-vidno; beda "очередь GLM сейчас не идёт. Свободен — та же команда с --srazu перед номером. Занят в окне ZCode — дождитесь его."; }
mkdir -p -m 700 "$SKLAD" "$MESTO"
pishi "приёмщик $NOMER встал в очередь: $*"
otdat "Задание $NOMER: приёмщик на сервере встал в очередь GLM" || beda "отправка в GitHub не прошла, в очередь не встала"
tmux new-session -d -s "$SESSIYA" "SKLAD='$SKLAD' KOMANDA='$KOMANDA' ADRES='$ADRES' OCHERED='$OCHERED' PERIOD='$PERIOD' bash '$SAM' --fon ${SRAZU:+--srazu} '$NOMER' $*" || beda "tmux не запустился"
echo "=== ВСТАЛА В ОЧЕРЕДЬ: терминал можно закрыть, сервер не выключать ==="
echo "посмотреть: bash $SAM --hod $NOMER"
