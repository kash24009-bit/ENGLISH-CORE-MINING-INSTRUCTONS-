#!/bin/bash
# usage: s5commit.sh <pid> <set code e.g. 1/1/2> [Yyear]
set -e; cd /home/claude; D=render/$1/NOTES-DRAFT.md
if grep -q '^## conventions' $D; then
  awk '/^## conventions/{f=1;next} /^## (notes|qqueue)/{f=0} f' $D > /tmp/conv_$1.txt
  if [ -s /tmp/conv_$1.txt ]; then (echo; cat /tmp/conv_$1.txt) >> vault/CONVENTIONS.md; echo "conventions: $(wc -l < /tmp/conv_$1.txt) lines filed"; fi
  awk '/^## conventions/{f=1;next} /^## (notes|qqueue)/{f=0} !f' $D > $D.tmp && mv $D.tmp $D
fi
python3 scripts/file_drafts.py $D ${3:-Y2026} $1
python3 eng_gate.py commit $1 --stage S5 --single-read --progress "${3:-Y2026} S5 scheme $2 (" 2>&1 | tail -6
