#!/usr/bin/env bash
# Сервер SCATIKSERVER (Ubuntu): резерв репозиториев по расписанию — через 5 минут после включения и каждый день в 21:00.
# Запускает tools/server-rezerv.sh таймером systemd пользователя (замена задания Windows «ii-komanda rezerv»). sudo не нужен.
# Запуск:   bash ~/ii-komanda/tools/server-rezerv-raspisanie.sh          — поставить и сразу один раз прогнать
#           bash ~/ii-komanda/tools/server-rezerv-raspisanie.sh --snyat  — снять расписание (копии не трогает)
# Повторный запуск безопасен. Код выхода: 0 — таймер стоит и прогон без ошибок, 1 — есть беда.

IMYA="ii-rezerv"
UNITY="$HOME/.config/systemd/user"
SKRIPT="$HOME/ii-komanda/tools/server-rezerv.sh"
ZHURNAL="$HOME/rezerv/zhurnal.txt"

stroka() { printf '%-14s %s\n' "$1" "$2"; }
beda()   { stroka "СТОП" "$1"; exit 1; }

snyat() {
  systemctl --user disable --now "$IMYA.timer" >/dev/null 2>&1
  rm -f "$UNITY/$IMYA.timer" "$UNITY/$IMYA.service"
  systemctl --user daemon-reload
  stroka "расписание" "снято"
}

napisat-unity() {
  mkdir -p "$UNITY"
  cat > "$UNITY/$IMYA.service" <<UNIT
[Unit]
Description=ii-komanda: резерв репозиториев

[Service]
Type=oneshot
ExecStart=/bin/bash $SKRIPT
TimeoutStartSec=2h
UNIT
  cat > "$UNITY/$IMYA.timer" <<UNIT
[Unit]
Description=ii-komanda: резерв при включении и в 21:00

[Timer]
OnStartupSec=5min
OnCalendar=*-*-* 21:00

[Install]
WantedBy=timers.target
UNIT
}

vklyuchit() {
  systemctl --user daemon-reload && systemctl --user enable --now "$IMYA.timer" >/dev/null 2>&1 || beda "таймер не включился"
  stroka "таймер" "$(systemctl --user is-enabled "$IMYA.timer"), $(systemctl --user is-active "$IMYA.timer")"
  # linger: таймер работает и до входа в систему
  loginctl enable-linger >/dev/null 2>&1
  stroka "без входа" "$(loginctl show-user "$(id -un)" -p Linger --value 2>/dev/null || echo 'не знаю')"
}

progon() {                       # один прогон через systemd; итог — новые строки журнала
  local bylo; bylo=$(wc -l 2>/dev/null < "$ZHURNAL" || echo 0)
  stroka "прогон" "идёт, ждите"
  systemctl --user start "$IMYA.service" || beda "служба не отработала: journalctl --user -u $IMYA"
  local novoe; novoe=$(tail -n +"$((bylo + 1))" "$ZHURNAL")
  echo "$novoe"
  echo "$novoe" | grep -q 'конец' || beda "в журнале нет конца прогона"
  echo "$novoe" | grep -q 'ОШИБКА' && beda "в прогоне есть ОШИБКА"
  stroka "итог" "без ошибок"
}

[ "$1" = "--snyat" ] && { snyat; exit 0; }
[ -f "$SKRIPT" ] || beda "нет $SKRIPT"
echo "=== Для Марьям (расписание) ==="
napisat-unity
vklyuchit
progon
systemctl --user list-timers "$IMYA.timer" --no-pager | head -2
echo "=== конец расписания ==="
