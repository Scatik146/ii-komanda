#!/usr/bin/env bash
# Собрать папку 073 для GLM: задание, правки и копия ii-komanda. Соседние репозитории не нужны, приватных здесь нет.
# Из корня свежего ii-komanda: bash komanda/zadaniya/073/glm/sobrat_papku.sh НОВАЯ_ПАПКА
set -e
[ -e "$1" ] && { echo "СТОП: $1 уже есть, не трогаю"; exit 1; }
trap 'rm -rf "$1"; echo "СТОП: не собралась"' ERR
mkdir -p "$1/repo"
git archive HEAD | tar -x -C "$1/repo"
cp komanda/zadaniya/073/glm/{pravki.diff,P1.md,zadanie.md} "$1/"   # последними: нет задания - приёмщик не начнёт
echo "собрано: $1, версия $(git rev-parse --short=7 HEAD)"
