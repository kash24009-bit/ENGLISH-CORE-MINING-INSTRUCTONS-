#!/bin/bash
# s6step.sh - the main session's steps for one chapter of 2023 and 2022 (B11). Unit S6-CH<cc>-Y2322.
#   s6step.sh sheet <cc>     every row of the chapter still without a code (visually-impaired alternatives too) -> sheet
#   s6step.sh wait <cc>      waits for the sort reader's mark work/<unit>__READY, then does commit and prints its new codes
#   s6step.sh commit <cc>    checks, gate commit, coverage, blind sample, close pairs
#   s6step.sh compare <cc>   blind codes against the decisions, and the close pairs still to rule (nothing saved)
#   s6step.sh finish <cc>    compare, then prove at once when nothing disagrees and no pair is open
#   s6step.sh prove <cc>     blind compare, proof file, checkpoint "blind k of m"
set -o pipefail
CC=$2; U=S6-CH$CC-Y2322
R=/home/claude/english-core-mining-instructons-; T=$R/outputs/tools; W=/home/claude/vault/work; L=$R/outputs/logs/s6eng
K6="python3 /mnt/project/eng_s6.py"; G="python3 /home/claude/eng_gate.py"
case $1 in
sheet)
  python3 - "$CC" > /tmp/ids-$CC.txt <<'P'
import sys; sys.path.insert(0, '/home/claude'); import pyqkit as K
V = '/home/claude/vault'; C = {r['instance_id'] for r in K.table(V, 'j/CLASSIFY.csv')}
print('\n'.join(r['instance_id'] for r in K.table(V, 'l1/INSTANCES.csv') if r['chapter'] == sys.argv[1] and r['rel'] == 'origin' and r['instance_id'] not in C))
P
  N=$(grep -c . /tmp/ids-$CC.txt); $K6 sheet --chapter $CC --ids /tmp/ids-$CC.txt --unit $U
  M=$(($(wc -l < $W/${U}__TODO.csv) - 1)); echo "open origin rows $N · on the TODO $M"
  python3 - "$W/${U}__TODO.csv" /tmp/ids-$CC.txt <<'P'
import csv, sys
t = {r['instance_id'] for r in csv.DictReader(open(sys.argv[1]))}
x = [i.strip() for i in open(sys.argv[2]) if i.strip() and i.strip() not in t]
vi = [i for i in x if i.endswith('-VI')]                  # the sheet never lists them: added to the TODO here
with open(sys.argv[1], 'a', encoding='utf-8') as f:
    f.write(''.join(i + '\n' for i in vi))
x = [i for i in x if i not in vi]
print('added to the TODO:', ' '.join(vi) or 'none')
g = {r['instance_id']: r['group_id'] for r in csv.DictReader(open('/home/claude/vault/work/S6-GROUPS.csv'))}
print('not on the TODO:', len(x), 'repeats' if all(i in g for i in x) else ' '.join(i for i in x if i not in g))
P
  ;;
wait)
  for i in 1 2 3; do [ -e $W/${U}__READY ] && break; sleep 5; done
  [ -e $W/${U}__READY ] || { echo "no READY mark yet for $U"; exit 3; }
  rm -f $W/${U}__READY; sleep 1; "$0" commit $CC || exit 2
  python3 - "$CC" "$U" <<'P'
import csv, os, sys
d = f'/home/claude/vault/work/done/{sys.argv[2]}-OTHER/'; p = d + sys.argv[2] + '__REGISTRY.csv'
dec = {}
for r in csv.DictReader(open(d + sys.argv[2] + '__DECISIONS.csv')): dec.setdefault(r['code'], []).append(r['instance_id'])
if os.path.exists(p):
    for r in csv.DictReader(open(p)):
        new = True
        if r['issued_batch'] == 'B11': print(('NEW ' if new else 'changed ') + r['code'], r['q_type'], '|', r['name'], '|', r['family'][:9], '|', (r['asks_you_to'] + ' | ' + r['skeleton'][:300]) if new else r['note'][:60], '|', ' '.join(dec.get(r['code'], [])))
q = f'/home/claude/vault/work/PAIRS-{sys.argv[2]}.csv'
if os.path.exists(q):
    for r in csv.DictReader(open(q)): print('PAIR', r['row_a'], r['code_a'], r['row_b'], r['code_b'], r['overlap'], r['ruling'], '|', r['reason'])
P
  ;;
commit)
  $K6 check --unit $U | tail -4 && python3 $T/eng_s6_rules.py $U && $G commit $U --stage OTHER --no-progress | grep -iE 'PASS|FAIL|REFUS|push|error|x ' | head -12 && \
  python3 $T/check_s6.py prepare $U && python3 $T/eng_pairs.py --chapter $CC --write --take $U | tail -1 && grep -c . $L/PAIRS-CH$CC.csv
  $K6 coverage | grep -E '^ *202[23]:'
  ;;
compare)
  python3 $T/check_s6.py compare $U; python3 - "$L/PAIRS-CH$CC.csv" <<'P'
import csv, sys, subprocess
o = [r for r in csv.DictReader(open(sys.argv[1])) if not r['ruling']]
print(len(o), 'pair(s) to rule')
for r in o: print(r['row_a'], r['code_a'], '|', r['row_b'], r['code_b'], r['overlap'])
P
  ;;
prove)
  python3 $T/check_s6.py compare $U && python3 $T/check_s6.py proof $U && \
  $G checkpoint --message "$U proved: $(grep -o 'blind [0-9]* of [0-9]*' $L/${U}__PROOF.md | head -1)" | grep -iE 'PASS|FAIL|REFUS|push|error' | head -8
  ;;
finish)
  O=$("$0" compare $CC); echo "$O"
  if echo "$O" | grep -q 'disagree 0 ' && echo "$O" | grep -q '^0 pair(s) to rule'; then "$0" prove $CC; else echo "NOT PROVED: a ruling is needed"; exit 4; fi
  ;;
*) sed -n 2,10p "$0";;
esac
