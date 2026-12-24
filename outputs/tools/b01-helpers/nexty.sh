#!/bin/bash
# usage: next.sh <done_pid> <stage> <progress> <next_pid> <next_fid> <series> <Yyear>
set -e; cd /home/claude
python3 scripts/file_drafts.py render/$1/NOTES-DRAFT.md $7 $1
python3 eng_gate.py commit $1 --stage $2 --single-read --progress "$3" 2>&1 | tail -6
mkdir -p render/$4
python3 /home/user/english-core-mining-instructons-/outputs/tools/eng_s4_prep.py --pid $4 --fid $5 --series $6 --out render/$4/PREP.md 2>&1 | tail -1
grep "^| [0-9]" render/$4/PREP.md | cut -d'|' -f2-6 | tr '\n' ';'
