#!/usr/bin/env bash
# Собрать папку 069 для GLM: задание, части и копия открытого репозитория без истории git.
# Из корня свежего ii-komanda: bash komanda/zadaniya/069/glm/sobrat_papku.sh НОВАЯ_ПАПКА
set -e
[ -e "$1" ] && { echo "СТОП: $1 уже есть, не трогаю"; exit 1; }
mkdir -p "$1/repo"
cp komanda/zadaniya/069/glm/{zadanie,P1,P2}.md "$1/"
git archive HEAD | tar -x -C "$1/repo"
echo "собрано: $1, версия $(git rev-parse --short=7 HEAD)"
