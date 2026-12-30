#!/bin/bash
# review_step.sh <n> - saves one review part of 2023 and 2022: needs W/S6-REVIEW-<n>__READY, checks, commits, prints the rulings that change something
set -o pipefail
N=$1; U=S6-REVIEW-$N; R=/home/claude/english-core-mining-instructons-; W=/home/claude/vault/work; L=$R/outputs/logs/s6eng
G="python3 /home/claude/eng_gate.py"
[ -e $W/${U}__READY ] || { echo "no READY mark for $U"; exit 3; }
rm -f $W/${U}__READY
python3 - "$U" <<'P'
import csv, sys
from collections import Counter
u = sys.argv[1]; r = list(csv.DictReader(open(f'/home/claude/english-core-mining-instructons-/outputs/logs/s6eng/{u}__RULINGS.csv', encoding='utf-8')))
print(u, len(r), 'rulings', dict(Counter((x['kind'], x['ruling']) for x in r)))
for x in r:
    if x['ruling'] in ('merge', 'move', 'split'): print(' ', x['kind'], x['code_a'], x['code_b'], x['rows'][:80], x['ruling'], '|', x['reason'][:220])
P
if [ -e $W/${U}__CLASSIFY.csv ] || [ -e $W/${U}__ERRATA.csv ]; then
  python3 /mnt/project/eng_s6.py check --unit $U | tail -4 && $G commit $U --stage OTHER --no-progress | grep -iE 'PASS|FAIL|REFUS|push|error|x ' | head -12
else
  mkdir -p $W/done/$U-OTHER; mv $W/${U}__* $W/done/$U-OTHER/
  $G checkpoint --message "$U: review, names and texts only" | grep -iE 'PASS|FAIL|REFUS|push|error' | head -8
fi
