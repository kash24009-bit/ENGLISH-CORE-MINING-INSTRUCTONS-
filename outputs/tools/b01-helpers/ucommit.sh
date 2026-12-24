#!/bin/bash
# usage: ucommit.sh <pid> <stage> <progress-prefix> <Yyear>
set -e; cd /home/claude; D=render/$1/NOTES-DRAFT.md
if grep -q '^## conventions' $D; then
  awk '/^## conventions/{f=1;next} /^## (notes|qqueue)/{f=0} f' $D > /tmp/conv.$$
  if [ -s /tmp/conv.$$ ]; then echo >> vault/CONVENTIONS.md; grep -v '^\s*$' /tmp/conv.$$ >> vault/CONVENTIONS.md; fi
  awk '/^## conventions/{f=1;next} /^## (notes|qqueue)/{f=0} !f' $D > /tmp/d.$$ && cp /tmp/d.$$ $D
fi
python3 scripts/file_drafts.py $D $4 $1
python3 eng_gate.py commit $1 --stage $2 --single-read --progress "$3" 2>&1 | grep -E "PASS|FAIL|ERROR|pack|refus" | tail -4
