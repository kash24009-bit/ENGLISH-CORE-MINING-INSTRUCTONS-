set -e
V=/home/claude/vault
python3 - <<'P' > /home/claude/render/S1-2022/list.txt
import csv
for r in csv.DictReader(open('/home/claude/vault/l1/FILES.csv')):
    if r['batch']=='10' and r['year']=='2022': print(r['file_id'],r['kind'],r['paper_code'],r['pages'])
P
while read f k c p; do
  pg=1; [ $k = MS ] && pg=1,2,3
  python3 /home/claude/pyqkit.py render --vault $V $f $pg --dpi 110 --out /home/claude/render/S1-2022/$f >/dev/null || echo FAIL $f
done < /home/claude/render/S1-2022/list.txt
wc -l /home/claude/render/S1-2022/list.txt
