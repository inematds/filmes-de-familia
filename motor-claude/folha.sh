#!/usr/bin/env bash
# folha.sh <pasta de saída> <largura> <cena.py:t1,t2 ...>  → desenha instantes de várias cenas, 4 ao mesmo tempo, para olhar
S=$1; L=$2; shift 2; mkdir -p "$S"; R="$(dirname "$(readlink -f "$0")")/estudio/roda.py"
export S L R; printf '%s\n' "$@" | xargs -P 4 -I{} bash -c 'c="{}"; f="${c%%:*}"; n=$(basename "$f" .py); env -u DISPLAY timeout 280 blender -b -P "$R" -- "$f" "$S/$n" --t "${c#*:}" --largura "$L" --amostras 16 > "$S/$n.log" 2>&1; grep -E "Traceback|^[A-Za-z]*Error|PRONTO|line [0-9]+, in" "$S/$n.log" | tail -5 | sed "s/^/$n: /"'
