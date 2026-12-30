#!/usr/bin/env python3
"""eng_final_check.py - step D of her prompt of 2026-12-23: the final proof of the English Core pattern sorting.

  python3 eng_final_check.py            one PASS or FAIL line for each check, then the total
  python3 eng_final_check.py --write    the same, and outputs/reports/ENG-S6-VERIFICATION.md
                                        (check_s6.py table, the review, these lines)

Edition 2026-12-29: five years (2026 to 2022). The two texts outside the 2026-27 syllabus (chapters 27, 28) are checked
like the others and counted apart in ENG-SKILLS; the chapters are read from the vault; the proof file asked for is the
one of the round that sorted the rows (S6-CH<cc> for 2024 to 2026, S6-CH<cc>-Y2322 for 2023 and 2022).

It changes nothing in the vault. Tables are read through the kit's own table(), so ERRATA apply. ENG-SKILLS is
recounted here with code of its own, never with eng_skills.py's.
"""
import csv, glob, os, re, subprocess, sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.environ.get('ENG_KIT_DIR', '/home/claude'))
import pyqkit as K
V = os.environ.get('ENG_VAULT', '/home/claude/vault')
KIT = os.environ.get('ENG_KIT', '/home/claude/pyqkit.py')
TOOLS = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(TOOLS)
REP, LOG = os.path.join(OUT, 'reports'), os.path.join(OUT, 'logs', 's6eng')
CLOSED = ('2026', '2025', '2024', '2023', '2022')
LATE = ('2023', '2022')                                     # sorted from 2026-12-29 on, units S6-CH<cc>-Y2322
SKILLS = set('detail inference word-meaning tone purpose main-idea device evidence-line data comparison evaluation '
             'application character theme incident format other'.split())
SAME = [('2026-121-Q11-i', '2024-141-Q11-i'), ('2026-113-Q10-iii', '2024-141-Q10-ii'),
        ('2026C-171-Q10-i', '2024C-1S3-Q10-iii'), ('2026-141-Q10-vi', '2025-171-Q10-v'),
        ('2026-133-Q10-i', '2025C-1S2-Q10-i'), ('2025-121-Q09B-i', '2024-141-Q09A-i')]
DIFFERENT = [('2026-152-Q10-i', '2026-133-Q10-i')]


def table(rel):
    t = K.table(V, rel)
    return list(t[1] if isinstance(t, tuple) else t)


def group(q):
    return q if q in ('MCQ', 'AR') else 'written'


def sh(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout


INST = {x['instance_id']: x for x in table('l1/INSTANCES.csv')}
CODE = {x['instance_id']: x['code'] for x in table('j/CLASSIFY.csv')}
REG = {x['code']: x for x in table('j/REGISTRY.csv')}
USED = Counter(CODE.values())
_st = defaultdict(set)
for x in table('j/SYLLABUS.csv'):
    _st[x['chapter']].add(x['status'])
GONE = {c for c, v in _st.items() if v == {'DELETED'}}
UNITS = sorted({'S6-CH' + x['chapter'] + ('-Y2322' if x['year'] in LATE else '') for x in INST.values()})


def c_verified():
    bad = [i for i in INST if REG.get(CODE.get(i), {}).get('status') != 'VERIFIED']
    extra = [i for i in CODE if i not in INST]
    return bad + extra, f'{len(INST)} rows, {len(USED)} codes'


def c_shuffle():
    sh_ = [i for i, x in INST.items() if x['rel'] != 'origin']
    bad = [i for i in sh_ if INST[i]['rel_to'] not in CODE or CODE.get(i) != CODE[INST[i]['rel_to']]]
    return bad, f'{len(sh_)} shuffles'


def c_status():
    bad = [c for c in USED if REG.get(c, {}).get('status') in ('DRAFT', 'ALIAS', 'SPLIT') or c not in REG]
    st = Counter(r['status'] for r in REG.values())
    idle = [c for c, r in REG.items() if r['status'] == 'VERIFIED' and c not in USED]
    return bad + [c + ' VERIFIED but used by no row' for c in idle], 'registry: ' + ', '.join(f'{k} {n}' for k, n in sorted(st.items()))


def c_format():
    bad = [i for i, x in INST.items() if group(x['q_type']) != group(REG[CODE[i]]['q_type'])]
    n = Counter(group(x['q_type']) for x in INST.values())
    return bad, ', '.join(f'{k} {v} rows' for k, v in sorted(n.items()))


def c_calibration():
    bad = [f'{a} / {b}' for a, b in SAME if CODE[a] != CODE[b]] + [f'{a} / {b}' for a, b in DIFFERENT if CODE[a] == CODE[b]]
    return bad, f'{len(SAME)} same, {len(DIFFERENT)} different'


def c_pairs():
    o = sh(sys.executable, os.path.join(TOOLS, 'eng_pairs.py'), '--unruled')
    m = re.search(r'pairs (\d+) · unruled (\d+)', o)
    return ([] if m and m.group(2) == '0' else [o.strip()[-200:] or 'eng_pairs.py printed nothing']), (f'{m.group(1)} pairs, {m.group(2)} unruled' if m else '')


def c_skill():
    new = [c for c, r in REG.items() if r['status'] != 'DRAFT']
    bad = [c for c in new if (re.match(r'skill=([a-z-]+)\b', REG[c]['note']) or [0, ''])[1] not in SKILLS]
    return bad, f'{len(new)} codes that are not idle seeds'


def c_seeds():
    late = [c for c in REG if c[3:5] >= '07']
    seeds = [c for c in late if REG[c]['issued_batch'] == 'seed' or 'seed promoted' in REG[c]['note']]
    return [c for c in seeds if REG[c]['status'] != 'DRAFT' or c in USED], f'{len(seeds)} seeds in chapters 07 to 28, all idle'


def c_proof():
    bad = []
    for u in UNITS:
        p = os.path.join(LOG, f'{u}__PROOF.md')
        if not os.path.exists(p):
            bad.append(u)
        elif not re.search(r'blind \d+ of \d+', open(p, encoding='utf-8').read()):
            bad.append(u + ' without a blind result')
    return bad, f'{len(UNITS)} units over {len({u[5:7] for u in UNITS})} chapters'


def recount():
    """key -> (sorted question ids, sorted papers), counted from the tables"""
    theme = {t['instance_id']: t['theme'] for t in csv.DictReader(open(os.path.join(LOG, 'THEMES.csv'), encoding='utf-8'))}
    prints = defaultdict(set)
    for i, x in INST.items():
        prints[i if x['rel'] == 'origin' else x['rel_to']].add(x['paper_id'])
    want = defaultdict(set)
    for i, x in INST.items():
        if x['rel'] != 'origin':
            continue
        c, y = CODE[i], x['year']
        s = re.match(r'skill=([a-z-]+)', REG[c]['note']).group(1)
        texts = [x['chapter']]
        for part in (x['extra'] or '').split(';'):
            if part.strip().startswith('also_chapter='):
                texts += [t.strip() for t in part.split('=', 1)[1].split(',') if t.strip()]
        want[f"{'X' if x['chapter'] in GONE else 'T'}-{s}-{y}"].add(i)
        for t in texts:
            want[f'A-{t}-{s}-{y}'].add(i)
            if int(t) >= 7 and x['q_type'] in ('SAQ', 'LAQ'):
                want[f'B-{t}-{c}-{y}'].add(i)
            if len(texts) > 1:
                want[f'C-{t}-{c}-{y}'].add(i)
        if 3 <= int(x['chapter']) <= 6:
            want[f'D-{x["chapter"]}-{c}-{y}'].add(i)
            want[f'E-{x["chapter"]}-{c}-{theme[i].replace(" ", "_")}-{y}'].add(i)
    return {k: (sorted(v), sorted({p for i in v for p in prints[i]})) for k, v in want.items()}


def c_skills():
    want, bad = recount(), []
    lines = list(csv.DictReader(open(os.path.join(REP, 'ENG-SKILLS.csv'), encoding='utf-8')))
    got = {x['key']: x for x in lines}
    bad += [k + ' missing' for k in want if k not in got] + [k + ' not in the vault' for k in got if k not in want]
    for k, x in got.items():
        if k in want and (x['question_ids'].split(), x['papers'].split(), int(x['questions']), int(x['papers_n'])) != \
                (want[k][0], want[k][1], len(want[k][0]), len(want[k][1])):
            bad.append(k)
    # the numbers printed in the .md: skill tables, idea and job tables, id lines, themes
    n, chap, head = 0, '', []
    cols = ['2026', '2025', '2024', '2023', '2022', '2027']
    m0 = len(cols)
    num = lambda s: int(re.match(r'\**(\d+)', s).group(1)) if re.match(r'\**\d', s) else 0
    size = lambda k: len(want[k][0]) if k in want else 0
    sect = ''
    for ln in open(os.path.join(REP, 'ENG-SKILLS.md'), encoding='utf-8'):
        ln = ln.rstrip('\n')
        m = re.match(r'### (\d\d) ', ln)
        if m:
            chap = m.group(1)
        if ln == '## Texts outside the 2026-27 syllabus':
            chap = 'X'
        m = re.match(r'- `([^`]+)` = (\d+): (.*)$', ln)
        if m:
            n += 1
            if m.group(1) not in want or int(m.group(2)) != size(m.group(1)) or m.group(3).split() != want[m.group(1)][0]:
                bad.append('md ' + m.group(1))
            continue
        if ln.startswith('| ') and 'Sample paper 2026-27' in ln:
            head = [c.strip() for c in ln.strip('|').split('|')]
            sect = {'Skill': 'X' if chap == 'X' else 'A' if chap else 'T', 'Job': 'D', 'Idea': 'B', 'Shared idea': 'C'}[head[0]]
            continue
        if not ln.startswith('| ') or not sect:
            if not ln.startswith('|'):
                sect = ''
            continue
        cell = [c.strip() for c in ln.strip().strip('|').split('|')]
        if sect in 'ATX':
            nums = [num(c) for c in cell[1:m0 + 2]]
            if '**All**' in cell[0]:
                exp = [sum(len(v[0]) for k, v in want.items() if k.startswith(sect + '-') and k.endswith(y)) for y in cols]
            else:
                exp = [size('-'.join(p for p in (sect, chap if sect == 'A' else '', cell[0], y) if p)) for y in cols]
        else:
            code = re.search(r'`(EN-\d\d-\d\d\d)`', cell[0]).group(1)
            nums = [num(c) for c in cell[3:3 + m0]] + [num(cell[2])]
            exp = [size(f'{sect}-{chap}-{code}-{y}') for y in cols]
            for y, c in zip(cols, cell[3:3 + m0]):
                if sect in 'BC' and c and sorted(re.findall(r'[A-Z0-9-]+-Q[0-9A-Z]+(?:-(?:[ivxIVX0-9]+|[a-z]))*(?![a-z])', c)) != want[f'{sect}-{chap}-{code}-{y}'][0]:
                    bad.append(f'md ids {sect}-{chap}-{code}-{y}')
        n += 1
        if nums != exp + [sum(exp)]:
            bad.append(f'md {sect} {chap} {cell[0][:60]}: {nums} against {exp}')
    return bad, f'{len(got)} counts in the csv, {n} lines of the md'


def c_closed():
    bad = []
    with ThreadPoolExecutor(3) as ex:
        res = list(ex.map(lambda y: sh(sys.executable, KIT, 'year-close', V, y, '--xlsx-dir', REP), CLOSED))
    for y, o in zip(CLOSED, res):
        n = len(re.findall(r'^\| \d+ \|.*\| PASS \|', o, re.M))
        if f'YEAR-CLOSE {y}: PASS' not in o or n != 10:
            bad.append(f'{y}: {n} of 10')
        if not os.path.exists(os.path.join(REP, f'ENG-YEAR-{y}-REPORT.md')):
            bad.append(f'{y}: no report')
    prog = open(os.path.join(V, 'PROGRESS.md'), encoding='utf-8').read()
    for y in CLOSED:
        for s in ('S6', 'S7', 'S8'):
            if not re.search(rf'^- \[x\] Y{y} {s}\b', prog, re.M):
                bad.append(f'Y{y} {s} not ticked')
    return bad, ', '.join(CLOSED) + ', 10 of 10 each'


CHECKS = [('every row is coded to a VERIFIED code', c_verified), ("every shuffle carries its origin's code", c_shuffle),
          ('no DRAFT, ALIAS or SPLIT code is in use', c_status), ("every row's format group matches its code's", c_format),
          ('every calibration pair holds', c_calibration), ('no close pair is left unruled', c_pairs),
          ('every new code has a skill= tag', c_skill), ('no code in chapters 07 to 28 is a promoted seed', c_seeds),
          ('every chapter has a proof file for each round of years', c_proof), ('every count in ENG-SKILLS agrees with the vault', c_skills),
          ('five years are closed', c_closed)]


REVIEWS = {1: '01 to 05', 2: '06 to 10', 3: '11 to 15', 4: '16 to 20', 5: '21 to 25'}   # last week's parts
for _n in range(6, 12):                                      # the parts of 2023 and 2022, chapters from their first line
    _p = os.path.join(LOG, f'S6-REVIEW-{_n}__RULINGS.csv')
    if os.path.exists(_p):
        _c = sorted({x[3:5] for r in csv.DictReader(open(_p, encoding='utf-8')) for x in (r['code_a'], r['code_b']) if x.startswith('EN-')})
        REVIEWS[_n] = f'{_c[0]} to {_c[-1]}'


def review_table(parts):
    L = ['| Part | Chapters | Items ruled | Kept | Merged | Moved | Split | Reworded |', '|---|---|---|---|---|---|---|---|']
    tot = Counter()
    for n in parts:
        r = list(csv.DictReader(open(os.path.join(LOG, f'S6-REVIEW-{n}__RULINGS.csv'), encoding='utf-8')))
        c = Counter(x['ruling'].strip() for x in r)
        tot.update(c)
        L.append(f'| {n} | {REVIEWS[n]} | {len(r)} | ' + ' | '.join(str(c[k]) for k in ('keep', 'merge', 'move', 'split', 'reword')) + ' |')
    L.append(f'| All | | {sum(tot.values())} | ' + ' | '.join(str(tot[k]) for k in ('keep', 'merge', 'move', 'split', 'reword')) + ' |')
    pat = re.compile('S6-REVIEW-(' + '|'.join(map(str, parts)) + r')(?!\d)')
    late = min(parts) > 5                                    # `eng_s6.py alias` writes no unit: in B11 every merge is the review's
    moved = [e for e in csv.DictReader(open(os.path.join(V, 'l1', 'ERRATA.csv'), encoding='utf-8'))
             if e['field'] == 'code' and (pat.search(e['reason']) or late and e['batch'] == '11' and e['reason'].startswith('S6 merge '))]
    org = sorted({e['row_id'] for e in moved if INST[e['row_id']]['rel'] == 'origin'})
    return L, len(moved), org


def main():
    res, out = [], []
    for name, f in CHECKS:
        try:
            bad, info = f()
        except Exception as e:                                   # a check that cannot run is a FAIL, never a pass
            bad, info = [f'{type(e).__name__}: {e}'], ''
        res.append(not bad)
        out.append(f"{'PASS' if not bad else 'FAIL'} | {name} | {info}" + ('' if not bad else f' | {len(bad)}: ' + '; '.join(map(str, bad[:8]))))
    out.append(f"FINAL CHECK: {sum(res)} of {len(res)} PASS")
    print('\n'.join(out))
    if '--write' in sys.argv:
        t = sh(sys.executable, os.path.join(TOOLS, 'check_s6.py'), 'table').strip()
        old5 = [n for n in REVIEWS if n <= 5]
        new5 = [n for n in REVIEWS if n > 5]
        rt, moved, org = review_table(old5)
        rt2, moved2, org2 = review_table(new5)
        ali = sorted(c for c, r in REG.items() if r['status'] == 'ALIAS')
        late = [i for i, x in INST.items() if x['rel'] == 'origin' and x['year'] in LATE]
        fresh = {c for c, r in REG.items() if r['issued_batch'] == 'B11' and c in USED}
        per = []
        for y in LATE:
            q = [i for i in late if INST[i]['year'] == y]
            allr = sum(1 for x in INST.values() if x['year'] == y)
            per.append(f"| {y} | {allr} | {len(q)} | {sum(CODE[i] not in fresh for i in q)} | {sum(CODE[i] in fresh for i in q)} | "
                       f"{len({CODE[i] for i in q} - fresh)} | {len({CODE[i] for i in q} & fresh)} |")
        q = late
        per.append(f"| Both | {sum(1 for x in INST.values() if x['year'] in LATE)} | {len(q)} | {sum(CODE[i] not in fresh for i in q)} | {sum(CODE[i] in fresh for i in q)} | "
                   f"{len({CODE[i] for i in q} - fresh)} | {len(fresh)} |")
        fx = Counter(m.group(0) for e in csv.DictReader(open(os.path.join(V, 'l1', 'ERRATA.csv'), encoding='utf-8'))
                     for m in [re.search(r'S6-FIX-\d\d', e['reason'] + ' ' + e['evidence'])] if m and e['field'] == 'code')
        old = [e for e in csv.DictReader(open(os.path.join(V, 'l1', 'ERRATA.csv'), encoding='utf-8'))
               if e['field'] == 'code' and e['old'] in ('EN-04-006', 'EN-04-007')]
        if old:
            fx['S6-FIX-04'] = len(old)
        fixes = 'Chapters corrected before their last blind sample: ' + ', '.join(f'{k[-2:]} (unit {k}, {n} rows)' for k, n in sorted(fx.items())) + '.'
        s = ['# English Core pattern sorting: verification, 2022 to 2026 and the 2026-27 sample paper', '',
             'Written by `outputs/tools/eng_final_check.py --write`. Every number is counted from the vault or from the proof files in `outputs/logs/s6eng/`.', '',
             '## 2023 and 2022: how many joined the patterns of 2024 to 2026', '',
             'A question is one origin row; the rows count its repeats in the other sets too.', '',
             '| Year | Rows sorted | Questions | Joined an earlier pattern | On a new pattern | Earlier patterns met again | New patterns |',
             '|---|---|---|---|---|---|---|', *per, '',
             '## Every chapter, checked blind', '',
             'A second reader coded a fixed-seed sample of each chapter from the codebook alone, before the reviews below. '
             'The column Fixes counts wrong codes that a blind sample found. ' + fixes, '', t, '',
             '## The review of 2024 to 2026 (2026-12-24)', '',
             f'The review came after the blind samples: it changed the code of {len(org)} questions ({moved} rows with their shuffles), and the changes are in ERRATA. '
             'A code can be ruled in more than one line (as a code used once, and again as an item of the list), so the table counts rulings, not codes. Every ruling with its reason: `outputs/logs/s6eng/S6-REVIEW-1__RULINGS.csv` to `-5`.', '', *rt, '',
             '- Questions whose code changed: ' + ' '.join(org), '',
             '## The review after 2023 and 2022 joined', '',
             f'It changed the code of {len(org2)} questions ({moved2} rows with their shuffles). Every ruling with its reason: `outputs/logs/s6eng/S6-REVIEW-{new5[0]}__RULINGS.csv` to `-{new5[-1]}`.', '', *rt2, '',
             '- Questions whose code changed: ' + (' '.join(org2) or 'none'), '',
             '- Merged codes (ALIAS) of both reviews and of unit S6-FIX-04: ' + ', '.join(f"{c} into {REG[c]['alias_of']}" for c in ali), '',
             '## Final check', '', '```', *out, '```', '']
        open(os.path.join(REP, 'ENG-S6-VERIFICATION.md'), 'w', encoding='utf-8').write('\n'.join(s))
        print('ENG-S6-VERIFICATION.md written')
    sys.exit(0 if all(res) else 1)


if __name__ == '__main__':
    main()
