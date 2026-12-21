#!/usr/bin/env bash
# SCATIKSERVER: щупальце GLM — очередь заданий без окна. По частям папки: «Прочитай zadanie.md и выполни его для части X».
# Часть — новый чат ZCode. Лимит кончился — ждёт сброса (время берёт из ответа z.ai) и запускает часть снова. Готовые не повторяет.
# Запуск:   bash ~/ii-komanda/tools/server-glm-ochered.sh ПАПКА E1 E2 …      — проба связи, затем очередь в tmux «glm»
#           bash …/server-glm-ochered.sh --hod ПАПКА                         — чем занято: последние строки журнала
#           bash …/server-glm-ochered.sh --vhod                              — войти в z.ai через браузер, если вход не найден
#           bash …/server-glm-ochered.sh --stop                              — остановить; потом тот же запуск продолжит
# Права: GLM в песочнице (bwrap) видит только ПАПКУ, свои настройки ~/.zcode и связку ключей
#        системы (там его вход); файлов с ключами и репозиториев не видит.
# Песочницы нет — без команд (Bash закрыт): вычитка пойдёт, программ проверки не будет.
# Модель: GLM-5.4, усилие max, личный Coding Plan z.ai. Другая — MODEL=… USILIE=… POSTAVSHCHIK=… перед командой.

SAM=$(realpath "$0"); SESSIYA=glm
NE_NADO="AskUserQuestion EnterPlanMode ExitPlanMode WebFetch WebSearch"
PAUZA="${PAUZA:-300}"; PREDEL="${PREDEL:-3h}"            # пауза после сбоя, предел на одну часть
CJS="${ZCODE_CJS:-/opt/ZCode/resources/glm/zcode.cjs}"
NABOR="${ZCODE_NABOR:-/opt/ZCode/resources/config/provider/zcode-builtin.json}"   # встроенный список моделей: без окна сама не находит
NASTROJKI="$HOME/.zcode/v2/provider_config.json"          # настройки окна: только читаем
SVOI="$HOME/.zcode/v2/ochered-provider.json"             # копия с выбранной моделью
MODEL="${MODEL:-GLM-5.4}"; USILIE="${USILIE:-max}"; POSTAVSHCHIK="${POSTAVSHCHIK:-account:zai-individual-coding-plan}"

pishi() { echo "$(date '+%d.%m %H:%M') $*" | tee -a "$PAPKA/zhurnal.txt"; }
beda()  { echo "СТОП: $*"; [ -d "$PAPKA" ] && echo "$(date '+%d.%m %H:%M') СТОП: $*" >> "$PAPKA/zhurnal.txt"; exit 1; }

dvizhok() {                      # node внутри ZCode: своя версия, системная 22 для него старая
  [ -n "$ZCODE_NODE" ] && { echo "$ZCODE_NODE"; return; }
  find /opt/ZCode -maxdepth 1 -type f -executable -size +50M 2>/dev/null | head -1
}

SHINA=                            # путь к фильтру связки ключей; пусто — связка напрямую
yashchik() {                     # команда внутри песочницы: чужого дома не видно
  local svyazka=(); [ -n "$SHINA" ] && svyazka=(--bind "$SHINA" /tmp/bus)
  bwrap --ro-bind / / --dev /dev --proc /proc --tmpfs /tmp --tmpfs /home --tmpfs /run/user "${svyazka[@]}" \
        --bind "$HOME/.zcode" "$HOME/.zcode" --bind "$PAPKA" "$PAPKA" \
        --unshare-pid --die-with-parent --chdir "$PAPKA" "$@"
}
est-yashchik() { command -v xdg-dbus-proxy >/dev/null && SHINA= yashchik true >/dev/null 2>&1; }

glm() {                          # glm "текст" → ответ; ошибки в stderr. Вход ZCode лежит в связке ключей системы
  local adres="${DBUS_SESSION_BUS_ADDRESS:-unix:path=/run/user/$(id -u)/bus}" papka_shiny filtr kod
  local sreda=(env -i HOME="$HOME" PATH=/usr/local/bin:/usr/bin:/bin LANG=C.UTF-8 ELECTRON_RUN_AS_NODE=1
    ZCODE_BUILTIN_PROVIDER_CONFIG_FILE="$NABOR" ZCODE_PERSONAL_PROVIDER_CONFIG_FILE="$SVOI")
  local zcode=("$(dvizhok)" "$CJS" --prompt "$1" --cwd "$PAPKA" --no-color)
  if est-yashchik; then
    papka_shiny=$(mktemp -d); SHINA="$papka_shiny/bus"
    xdg-dbus-proxy "$adres" "$SHINA" --filter --talk=org.freedesktop.secrets & filtr=$!
    for _ in 1 2 3 4 5 6 7 8 9 10; do [ -e "$SHINA" ] && break; sleep 0.2; done
    export -f yashchik; export SHINA PAPKA
    timeout -k 60 "$PREDEL" bash -c 'yashchik "$@"' _ "${sreda[@]}" DBUS_SESSION_BUS_ADDRESS=unix:path=/tmp/bus \
      "${zcode[@]}" --mode yolo --disallowed-tools "$NE_NADO" </dev/null
    kod=$?; kill "$filtr" 2>/dev/null; wait "$filtr" 2>/dev/null; rm -rf "$papka_shiny"; SHINA=
  else
    ( cd "$PAPKA" && timeout -k 60 "$PREDEL" "${sreda[@]}" DBUS_SESSION_BUS_ADDRESS="$adres" \
        "${zcode[@]}" --mode edit --disallowed-tools "$NE_NADO Bash" </dev/null )
    kod=$?
  fi
  return "$kod"
}

# vybrat-model: копия настроек ZCode, где моделью записана MODEL с усилием USILIE; печатает, что выбрано.
# Настройки окна не меняются. Ключи из файла не печатаем.
vybrat-model() {
  python3 -I - "$NASTROJKI" "$SVOI" "$POSTAVSHCHIK" "$MODEL" "$USILIE" <<'P'
import json, os, sys
otkuda, kuda, postavshchik, model, usilie = sys.argv[1:]
d = json.load(open(otkuda)) if os.path.exists(otkuda) else {
    "schemaVersion": 1, "config": {"providerConfigRules": {"providerRules": []},
    "modelConfigRules": {"providerModelRules": [], "manualProviderModelRules": []}}}
d["config"]["defaultModelSelection"] = {
    "providerId": postavshchik, "modelId": model, "options": {"reasoningLevel": usilie}}
with os.fdopen(os.open(kuda, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w") as f:
    json.dump(d, f, ensure_ascii=False)
print(f"модель: {model}, усилие {usilie}, поставщик {postavshchik}")
P
}

vid-bedy() {                     # файл ошибок → limit | nelzya | sboj
  if   grep -qE '\b(1309|1311|1313)\b|fair.?use|公平使用' "$1"; then echo nelzya
  elif grep -qiE '\b(1308|1310|1316)\b|usage limit|usage cap|quota|使用上限|限额' "$1"; then echo limit
  else echo sboj; fi
}

skolko-zhdat() {                 # секунд до сброса; времени в тексте нет — полчаса. Время z.ai — пекинское (+08)
  local kogda sek
  kogda=$(grep -iE 'reset|重置' "$1" | grep -oE '[0-9]{4}-[0-9]{2}-[0-9]{2}[ T][0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]+Z|Z)?' | head -1)
  [ -z "$kogda" ] && { echo 1800; return; }
  case "$kogda" in *Z) ;; *) kogda="$kogda +0800" ;; esac
  sek=$(( $(date -d "${kogda/T/ }" +%s 2>/dev/null || echo 0) - $(date +%s) + 120 ))
  [ "$sek" -ge 60 ] && [ "$sek" -le 691200 ] && echo "$sek" || echo 1800
}

chast() {                        # одна часть до готовности; 0 — готова, 1 — не вышло
  local x="$1" sboev=0 zhdat osh="$PAPKA/.oshibka-$1.txt"
  while :; do
    [ -f "$PAPKA/.gotovo-$x" ] && { pishi "$x: уже готова"; return 0; }
    [ -f "$PAPKA/otvet-$x.md" ] && mv "$PAPKA/otvet-$x.md" "$PAPKA/nedopisan-$x-$(date +%s).md"
    pishi "$x: начали"
    if glm "Прочитай zadanie.md и выполни его для части $x." >"$PAPKA/.razgovor-$x.txt" 2>"$osh" && [ "$(wc -c 2>/dev/null <"$PAPKA/otvet-$x.md" || echo 0)" -gt 500 ]; then
      touch "$PAPKA/.gotovo-$x"; pishi "$x: ГОТОВА"; return 0
    fi
    cat "$PAPKA/.razgovor-$x.txt" >> "$osh.vse"; cat "$osh" >> "$osh.vse"
    case "$(vid-bedy "$osh")" in
      nelzya) beda "$x: z.ai отказал (подписка или правила использования): $(tail -c 300 "$osh")" ;;
      limit)  zhdat=$(skolko-zhdat "$osh"); pishi "$x: лимит, ждём до $(date -d "+$zhdat sec" '+%d.%m %H:%M')"; sleep "$zhdat" ;;
      *)      sboev=$((sboev + 1)); pishi "$x: сбой $sboev из 3: $(tail -c 200 "$osh" | tr '\n' ' ')"
              [ "$sboev" -ge 3 ] && return 1; sleep "$PAUZA" ;;
    esac
  done
}

ochered() {
  local x net=()
  for x in "$@"; do chast "$x" || net+=("$x"); done
  [ ${#net[@]} -eq 0 ] && pishi "=== ВСЁ ГОТОВО ===" || pishi "=== КОНЕЦ, не вышли: ${net[*]} ==="
}

case "$1" in
  --hod)  tail -15 "$2/zhurnal.txt"; exit ;;
  --stop) tmux kill-session -t "$SESSIYA" && echo "остановлено"; exit ;;
  --vhod) ELECTRON_RUN_AS_NODE=1 ZCODE_BUILTIN_PROVIDER_CONFIG_FILE="$NABOR" ZCODE_PERSONAL_PROVIDER_CONFIG_FILE="$SVOI" \
          "$(dvizhok)" "$CJS" login zai; exit ;;
  --ochered) PAPKA="$2"; shift 2; ochered "$@"; exit ;;
esac
PAPKA=$(realpath "$1" 2>/dev/null); shift
[ -f "$PAPKA/zadanie.md" ] && [ $# -gt 0 ] || beda "нужны папка с zadanie.md и имена частей"
for x in "$@"; do [ -f "$PAPKA/$x.md" ] || beda "нет файла $x.md"; done
[ -f "$CJS" ] && [ -n "$(dvizhok)" ] || beda "не нашла программу ZCode"
[ -f "$NABOR" ] || beda "не нашла список моделей $NABOR"
tmux has-session -t "$SESSIYA" 2>/dev/null && beda "очередь уже идёт: --hod $PAPKA"
vybrat-model || beda "не записала выбор модели"
est-yashchik && echo "песочница: да" || echo "песочница: НЕТ, поэтому без программ проверки"
echo "проба связи, до 3 минут…"
NET_VHODA="нет входа из терминала (входа в окне ZCode мало): bash $SAM --vhod, потом та же команда"
PROBA=$(mktemp); PREDEL=3m glm "Ответь одним словом: да" 2>"$PROBA" | tail -3
if [ "${PIPESTATUS[0]}" -ne 0 ]; then
  [ "$(vid-bedy "$PROBA")" = limit ] && echo "лимит кончился, очередь подождёт сброса" || { grep -q "Select a model before" "$PROBA" && beda "$NET_VHODA"; beda "GLM не ответил: $(tail -c 500 "$PROBA")"; }
fi
tmux new-session -d -s "$SESSIYA" "bash '$SAM' --ochered '$PAPKA' $*" || beda "tmux не запустился"
echo "=== ОЧЕРЕДЬ ПОШЛА: $* — терминал можно закрыть ==="
echo "посмотреть: bash $SAM --hod $PAPKA"
