#!/bin/bash
# usage: s5next.sh <done pid> <done set> <next pid> <next fid> <pages> [origin fid origin pages]
set -e; cd /home/claude
bash scripts/s5commit.sh $1 $2 Y2025 2>&1 | grep -E "PASS|FAIL|ERROR|pack|filed|conventions"
bash scripts/s5prep.sh $3 $4 $5 $6 $7 2>&1 | grep -E "G3 · .*text layer|rows needing"
grep -m1 "next ERRATA" render/$3/PREP.md
