#!/bin/bash
# usage: s4next.sh <done_pid> <stage> <progress> <next_pid> <next_fid> <next series> <Yyear>
set -e; cd /home/claude
bash scripts/ucommit.sh $1 $2 "$3" $7
mkdir -p render/$4
python3 /home/user/english-core-mining-instructons-/outputs/tools/eng_s4_prep.py --pid $4 --fid $5 --series $6 --out render/$4/PREP.md 2>&1 | tail -1
