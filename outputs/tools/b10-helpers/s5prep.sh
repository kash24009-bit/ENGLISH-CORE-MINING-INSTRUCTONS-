#!/bin/bash
# usage: s5prep.sh <pid> <scheme_fid> <pages a-b> [origin_fid origin_pages]
set -e; cd /home/claude; T=/home/user/english-core-mining-instructons-/outputs/tools
mkdir -p render/$1; [ -f render/$1/NOTES-DRAFT.md ] && mv render/$1/NOTES-DRAFT.md render/$1/NOTES-DRAFT-paper.md; true
if [ -n "$4" ]; then O="--origin-scheme $4 --origin-pages $5"; else O=""; fi
python3 $T/eng_s5_prep.py --pid $1 --scheme $2 --pages $3 $O --out render/$1/PREP.md 2>&1 | tail -1
python3 /mnt/project/eng_marks.py --fid $2 --pages $3 --out render/$1/PREP.md 2>&1 | tail -1
echo "G3 · $1 · scheme $2: $(grep -m1 'located' render/$1/PREP.md)"
grep -c "^| $1-" render/$1/PREP.md | sed 's/^/rows needing lines: /'
N=$(python3 -c "import csv;print([r['name'] for r in csv.DictReader(open('vault/l1/FILES.csv')) if r['file_id']=='$2'][0].replace(chr(92),'/').split('/')[-1])")
P=$(find vault/work/_intake -name "*$N" | head -1); a=${3%-*}; b=${3#*-}
{ echo; echo "## Page map by script (main session, B01; the locator above misses this scheme's numbering)"; python3 scripts/s5map.py "$P" $a $b; } >> render/$1/PREP.md
echo "G3 · $1 · $(tail -1 render/$1/PREP.md)"; tail -2 render/$1/PREP.md | head -1
