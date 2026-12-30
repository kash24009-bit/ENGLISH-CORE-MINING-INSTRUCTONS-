#!/usr/bin/env python3
"""review_list.py - the work list of the review of 2023 and 2022 (B11), one file per part: W/lists/S6-REVIEW-<n>__LIST.md.
Reads the vault through the kit; the registry before B11 is the BEFORE copy of the first B11 unit (chapter 08).
Per chapter it lists: codes issued in B11 (open), old codes whose text changed in B11 (open), look-alike pairs with a
new or changed name (open), and every 2023 or 2022 origin row whose confidence is not H (open). Old rulings stand."""
import csv, glob, json, sys
from collections import defaultdict
sys.path.insert(0, '/home/claude'); sys.path.insert(0, '/mnt/project')
import pyqkit as K, eng_s6 as S
V = '/home/claude/vault'; W = V + '/work'
PARTS = {6: '01 02 03 04 05', 7: '06 07 08 09 10', 8: '11 12 13 14 15', 9: '16 17 18 19 20', 10: '21 22 23 24 25', 11: '27 28'}
def rd(p): return list(csv.DictReader(open(p, encoding='utf-8')))
before = {r['code']: r for r in rd(sys.argv[1])}
reg = {r['code']: r for r in rd(V + '/j/REGISTRY.csv')}
I = {r['instance_id']: r for r in K.table(V, 'l1/INSTANCES.csv')}; C = {r['instance_id']: r for r in K.table(V, 'j/CLASSIFY.csv')}
use = defaultdict(list)
for i, c in C.items():
    if I[i]['rel'] == 'origin': use[c['code']].append(i)
F = ('name', 'asks_you_to', 'skeleton', 'traps', 'q_type', 'family')
nt = lambda s: s.replace('2022-2026 schemes', '2024-2026 schemes')
ver = {c: g for c, g in reg.items() if g['status'] == 'VERIFIED'}
chg = {c: [f for f in F if nt(before[c][f]) != nt(g[f])] for c, g in ver.items() if c in before}
tot = defaultdict(int)
for n, chs in PARTS.items():
    L = [f'# S6-REVIEW-{n} · work list · chapters {chs}', '']
    for cc in chs.split():
        cs = sorted(c for c, g in ver.items() if g['chapter'] == cc)
        yr = lambda c: ' '.join(f'{y}:{k}' for y in ('2027', '2026', '2025', '2024', '2023', '2022') if (k := sum(I[i]['year'] == y for i in use[c])))
        L += [f'## Chapter {cc}: {len(cs)} codes, {sum(len(use[c]) for c in cs)} origin rows', '### New codes (kind=new)']
        new = [c for c in cs if c not in before or before[c]['status'] != 'VERIFIED']
        for c in new: L.append(f"- {c} {ver[c]['q_type']} · {ver[c]['family']} · {ver[c]['name']} · {len(use[c])} row(s): {' '.join(use[c][:12])}"); tot['new'] += 1
        L.append('### Old codes with changed text (kind=changed)')
        for c in cs:
            if c not in new and chg.get(c): L.append(f"- {c} {ver[c]['q_type']} · {ver[c]['name']} · changed: {', '.join(chg[c])} · {yr(c)}"); tot['changed'] += 1
        L.append('### Look-alike names with a new or renamed code (kind=lookalike)')
        for a, x in enumerate(cs):
            for y in cs[a + 1:]:
                tx, ty = S.toks(ver[x]['name']), S.toks(ver[y]['name'])
                fresh = lambda c: c in new or 'name' in chg.get(c, [])
                if (fresh(x) or fresh(y)) and ver[x]['q_type'] == ver[y]['q_type'] and tx and len(tx & ty) / len(tx | ty) >= 0.5:
                    L.append(f"- {x} '{ver[x]['name']}' · {y} '{ver[y]['name']}' ({len(use[x])} and {len(use[y])} rows)"); tot['lookalike'] += 1
        L.append('### Rows of 2023 and 2022 not decided with full confidence (kind=row)')
        for c in cs:
            q = [i for i in use[c] if I[i]['year'] in ('2023', '2022') and C[i]['confidence'] != 'H' and I[i].get('vi_alt') != 'y']
            if q: L.append(f"- {c} {ver[c]['name']}: " + ' '.join(f"{i}({C[i]['confidence']})" for i in q)); tot['rows'] += len(q)
        L.append('')
    open(f'{W}/lists/S6-REVIEW-{n}__LIST.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print(n, chs, len('\n'.join(L)), 'bytes')
print(dict(tot))
