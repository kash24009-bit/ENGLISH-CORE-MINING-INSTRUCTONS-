#!/usr/bin/env python3
"""rule.py <cc> <row_a> <row_b> <different|same> "<reason>" - one ruling into outputs/logs/s6eng/PAIRS-CH<cc>.csv (either order)"""
import csv, os, sys
cc, a, b, ruling, reason = sys.argv[1:6]
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'logs', 's6eng', f'PAIRS-CH{cc}.csv')
rows = list(csv.DictReader(open(p, newline='', encoding='utf-8')))
hit = [r for r in rows if {r['row_a'], r['row_b']} == {a, b}]
assert len(hit) == 1 and ruling in ('different', 'same') and reason.strip(), 'no such pair, or no ruling or reason'
hit[0].update(ruling=ruling, reason=reason)
with open(p, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(rows)
print('ruled', a, b, ruling, '· open', sum(1 for r in rows if not r['ruling']))
