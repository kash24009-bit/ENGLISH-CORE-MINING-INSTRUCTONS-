#!/bin/bash
# usage: s4n22.sh <done pid> <done series> [<next pid> <next fid> <next series>]
set -e; cd /home/claude
grep -A30 '^## qqueue' render/$1/NOTES-DRAFT.md | cut -c1-260
bash scripts/ucommit.sh $1 S4 "Y2022 S4 siblings $2" Y2022
if [ -n "$3" ]; then mkdir -p render/$3; python3 /home/user/english-core-mining-instructons-/outputs/tools/eng_s4_prep.py --pid $3 --fid $4 --series $5 --out render/$3/PREP.md 2>&1 | tail -1; fi
