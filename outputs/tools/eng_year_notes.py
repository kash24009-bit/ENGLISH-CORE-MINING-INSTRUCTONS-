#!/usr/bin/env python3
"""eng_year_notes.py - step C4 (S7) of her prompt of 2026-12-23: the observations of one year, written to the vault's
notes/Y<year>.md under one heading (a second run replaces it). Every number is counted here from the vault's tables
(read through the kit, so ERRATA apply) and every observation lists the instance ids behind it.

  python3 eng_year_notes.py 2026 [2025 ...]        (--print shows the text and writes nothing)

Edition 2026-12-29: five years, 2026 to 2022; texts outside the 2026-27 syllabus are named apart (truth rule 10).
"""
import csv, os, re, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eng_skills as S
YEARS = ('2026', '2025', '2024', '2023', '2022')
HEADING = '### S7 observations (eng_year_notes.py)'


def main():
    years = [a for a in sys.argv[1:] if a in YEARS] or sys.exit(__doc__)
    rows, reg, text = S.load()
    inst = {x['instance_id']: x for x in S.table('l1/INSTANCES.csv')}
    cl = {x['instance_id']: x for x in S.table('j/CLASSIFY.csv')}
    by = defaultdict(lambda: defaultdict(list))
    for r in rows:
        by[r['code']][r['year']].append(r['id'])
    groups = defaultdict(list)
    for g in csv.DictReader(open(os.path.join(S.V, 'work', 'S6-GROUPS.csv'), encoding='utf-8')):
        groups[g['group_id']].append(g)
    out_of = S.deleted()
    for y in years:
        rs = [r for r in rows if r['year'] == y]
        gone = [r for r in rs if r['chapter'] in out_of]
        lit = [r for r in rs if r['chapter'] >= '07' and r['chapter'] not in out_of]
        ext = [r for r in lit if inst[r['id']]['case_id']]
        saq = [r for r in lit if r['qt'] == 'SAQ' and not inst[r['id']]['case_id']]
        laq = [r for r in lit if r['qt'] == 'LAQ']
        codes = {r['code'] for r in rs}
        others = [z for z in YEARS if z != y]
        ids = lambda q: ' '.join(sorted(r['id'] for r in q))
        L = [HEADING, '']
        w = L.append
        w(f"- **Size:** {len(rs)} questions on {len(codes)} patterns; {sum(1 for c in codes if any(z in by[c] for z in others))} of these "
          f"patterns were also asked in another year from 2022 to 2026, {sum(1 for c in codes if not any(z in by[c] for z in others))} only in {y}. "
          f"Ids of every count: outputs/reports/ENG-SKILLS.csv, year {y}.")
        if gone:
            w(f"- **Texts outside the 2026-27 syllabus:** {len(gone)} of these questions are on " + ' and '.join(sorted({text[r['chapter']] for r in gone}))
              + f" ({ids(gone)}); the lines on literature below leave them out.")
        rep, within = [], []
        for g in groups.values():
            mine = [x['instance_id'] for x in g if x['year'] == y]
            if not mine:
                continue
            rest = [x['instance_id'] for x in g if x['year'] in others]
            if rest:
                rep.append(' '.join(mine) + ' = ' + ' '.join(rest))
            if len(mine) > 1:
                within.append(' = '.join(mine))
        w(f"- **Questions repeated from another year, word for word or nearly:** {len(rep)}" + (': ' + '; '.join(sorted(rep)) if rep else '') + '.')
        w(f"- **Questions repeated inside {y} across series:** {len(within)}" + (': ' + '; '.join(sorted(within)) if within else '') + '.')
        for fmt, q, nm in (('SAQ', saq, 'short'), ('LAQ', laq, 'long')):
            back = sorted({r['code'] for r in q if any(z in by[r['code']] for z in others)})
            n = sum(1 for r in q if r['code'] in back)
            w(f"- **Literature ideas asked in {nm} answers that another year also asked:** {len(back)} ideas, {n} of the year's {len(q)} {nm} answers: "
              + '; '.join(f"{reg[c]['name']} {c} (" + ' '.join(by[c][y]) + ' with ' + ' '.join(i for z in others for i in by[c][z]) + ')' for c in back) + '.')
        sk = Counter(r['skill'] for r in ext).most_common(4)
        w(f"- **What the extracts test most:** " + ('; '.join(f"{k} {n} of {len(ext)} ({ids(r for r in ext if r['skill'] == k)})" for k, n in sk)
          or 'no extract was set in this year') + '.')
        ar = [r for r in rs if r['qt'] == 'AR']
        tf = [r for r in rs if re.search(r'true(,| or) false', reg[r['code']]['name'].lower())]
        w(f"- **Assertion-reason items:** {len(ar)}" + (f" ({ids(ar)})" if ar else '') + f". **True or False items:** {len(tf)}" + (f" ({ids(tf)})" if tf else '') + '.')
        two = [r for r in laq if len(r['texts']) > 1]
        app = [r for r in laq if r['skill'] == 'application']
        w(f"- **Long answers:** {len(two)} of {len(laq)} set two or more texts side by side" + (f" ({ids(two)})" if two else '') + f"; those that ask for advice, a speech or an article "
          f"drawn from one text: {len(app)}" + (f" ({ids(app)})" if app else '') + '.')
        sp = sorted(c for c in codes if '2027' in by[c])
        allsp = [c for c in by if '2027' in by[c]]
        w(f"- **Likeness to the 2026-27 sample paper:** {len(sp)} of the sample paper's {len(allsp)} patterns were asked in {y}: "
          + '; '.join(f"{c} (" + ' '.join(by[c][y][:3]) + (f" and {len(by[c][y]) - 3} more" if len(by[c][y]) > 3 else '') + ')' for c in sp) + '.')
        d = Counter(cl[r['id']]['difficulty'] for r in rs)
        hard = [r for r in rs if cl[r['id']]['difficulty'] == 'H' and r['qt'] != 'LAQ']
        w(f"- **Difficulty as judged at sorting:** easy {d['E']}, medium {d['M']}, hard {d['H']}. {d['H'] - len(hard)} of the hard ones are long answers; the others: "
          + (ids(hard) or 'none') + '.')
        w('')
        s = '\n'.join(L)
        if '--print' in sys.argv:
            print(s)
            continue
        p = os.path.join(S.V, 'notes', f'Y{y}.md')
        t = open(p, encoding='utf-8').read()
        if HEADING in t:
            a = t.index(HEADING)
            m = re.search(r'\n(?=#{1,3} )', t[a + len(HEADING):])
            t = t[:a] + (t[a + len(HEADING) + m.start() + 1:] if m else '')
        t = t.rstrip('\n') + '\n\n' + s
        open(p, 'w', encoding='utf-8').write(t)
        print(f'notes/Y{y}.md: {len(L) - 3} observations written')


if __name__ == '__main__':
    main()
