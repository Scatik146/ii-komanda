#!/usr/bin/env bash
# Собрать папку 072 для GLM: задание, части, копия ii-komanda и рядом открытые репозитории. Приватных здесь нет.
# Из корня свежего ii-komanda: bash komanda/zadaniya/072/glm/sobrat_papku.sh НОВАЯ_ПАПКА
set -e
[ -e "$1" ] && { echo "СТОП: $1 уже есть, не трогаю"; exit 1; }
trap 'rm -rf "$1"; echo "СТОП: не собралась"' ERR
mkdir -p "$1/repo"
git archive HEAD | tar -x -C "$1/repo"
for r in teacher-workpad drakon-graf zhivoj-konspekt komi-perm-game-calendar; do
  git clone -q --depth 1 "https://github.com/Scatik146/$r" "$1/$r" </dev/null
done
git -C "$1/komi-perm-game-calendar" fetch -q --depth 1 origin +refs/heads/mir-knigi:refs/remotes/origin/mir-knigi </dev/null
# ветка мира книги - ещё и папкой: читать удобнее, чем через git
mkdir "$1/mir-knigi"; git -C "$1/komi-perm-game-calendar" archive origin/mir-knigi docs/mir | tar -x -C "$1/mir-knigi"
cp komanda/zadaniya/072/glm/{P1,P2,zadanie}.md "$1/"   # последними: нет задания - приёмщик не начнёт
echo "собрано: $1, версия $(git rev-parse --short=7 HEAD)"
