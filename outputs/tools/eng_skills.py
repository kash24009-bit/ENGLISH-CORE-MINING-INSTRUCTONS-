#!/usr/bin/env python3
"""eng_skills.py - the skills report of the English Core (301) pattern phase (step C3 of her prompt of 2026-12-23).

  python3 eng_skills.py            writes outputs/reports/ENG-SKILLS.csv and ENG-SKILLS.md

Read only on the vault: every table is read through the kit's own table(), so ERRATA apply. Every count is computed
here and stands beside the instance ids behind it.

What is counted: a question is one origin row (a question printed in several sets of a series is one question; the
papers that print it are listed with it). A long answer on two or more texts is counted for every text it names, so
the texts add up to more than the total; the totals count each question once.

ENG-SKILLS.csv, one line per count:
  key, section, chapter, text, skill, code, name, format, theme, year, questions, question_ids, papers_n, papers
  sections: T total (skill by year) · A skill by text by year · B ideas in short and long answers by text and year ·
            C long answers on two or more texts, for every text they name · D writing jobs by year · E writing themes
            X total (skill by year) of the texts outside the 2026-27 syllabus (every topic row DELETED), which T leaves out

Edition 2026-12-29: 2023 and 2022 added; texts outside the 2026-27 syllabus (chapters 27 and 28, asked in 2022) are
counted apart, in X and in a part of their own at the end of the .md (truth rule 10: method layer only).
"""
import csv, os, re, sys
from collections import defaultdict
sys.path.insert(0, os.environ.get('ENG_KIT_DIR', '/home/claude'))
import pyqkit as K
V = os.environ.get('ENG_VAULT', '/home/claude/vault')
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), 'reports')
THEMES = os.path.join(os.path.dirname(HERE), 'logs', 's6eng', 'THEMES.csv')
YEARS = ['2026', '2025', '2024', '2023', '2022', '2027']
YNAME = {**{y: y for y in YEARS}, '2027': 'Sample paper 2026-27'}
SKILLS = ['detail', 'inference', 'word-meaning', 'tone', 'purpose', 'main-idea', 'device', 'evidence-line', 'data',
          'comparison', 'evaluation', 'application', 'character', 'theme', 'incident', 'format', 'other']
HEAD = ['key', 'section', 'chapter', 'text', 'skill', 'code', 'name', 'format', 'theme', 'year', 'questions',
        'question_ids', 'papers_n', 'papers']


def table(rel):
    t = K.table(V, rel)
    return list(t[1] if isinstance(t, tuple) else t)


def deleted():
    """chapters whose every topic row is DELETED in the 2026-27 syllabus table"""
    st = defaultdict(set)
    for x in table('j/SYLLABUS.csv'):
        st[x['chapter']].add(x['status'])
    return {c for c, v in st.items() if v == {'DELETED'}}


def load():
    inst = table('l1/INSTANCES.csv')
    code = {x['instance_id']: x['code'] for x in table('j/CLASSIFY.csv')}
    reg = {x['code']: x for x in table('j/REGISTRY.csv')}
    text = {}
    for x in table('j/SYLLABUS.csv'):
        text.setdefault(x['chapter'], x.get('chapter_name') or x.get('chapter_title') or x['chapter'])
    papers = defaultdict(set)
    for x in inst:
        papers[x['instance_id'] if x['rel'] == 'origin' else x['rel_to']].add(x['paper_id'])
    rows = []
    for x in inst:
        if x['rel'] != 'origin':
            continue
        r = reg[code[x['instance_id']]]
        m = re.search(r'also_chapter=([^;]*)', x['extra'] or '')
        also = [c.strip() for c in m.group(1).split(',') if c.strip()] if m else []
        rows.append(dict(id=x['instance_id'], year=x['year'], chapter=x['chapter'], qt=x['q_type'], code=r['code'],
                         name=r['name'], family=r['family'], skill=re.match(r'skill=([a-z-]+)', r['note']).group(1),
                         texts=[x['chapter']] + also, papers=sorted(papers[x['instance_id']])))
    return rows, reg, text


def build(rows, text):
    cells = defaultdict(list)      # key tuple -> rows
    out_of = deleted()
    for r in rows:
        y = r['year']
        cells[('X' if r['chapter'] in out_of else 'T', '', r['skill'], '', '', y)].append(r)
        for c in r['texts']:
            cells[('A', c, r['skill'], '', '', y)].append(r)
            if c >= '07' and r['qt'] in ('SAQ', 'LAQ'):
                cells[('B', c, r['skill'], r['code'], '', y)].append(r)
            if len(r['texts']) > 1:
                cells[('C', c, r['skill'], r['code'], '', y)].append(r)
        if '03' <= r['chapter'] <= '06':
            cells[('D', r['chapter'], r['skill'], r['code'], '', y)].append(r)
            cells[('E', r['chapter'], r['skill'], r['code'], r['theme'], y)].append(r)
    out = []
    for k in sorted(cells, key=lambda k: (k[0], k[1], SKILLS.index(k[2]), k[3], k[4], YEARS.index(k[5]))):
        s, c, sk, code, th, y = k
        rs = sorted(cells[k], key=lambda r: r['id'])
        pp = sorted({p for r in rs for p in r['papers']})
        key = '-'.join(x for x in (s, c, code or sk, th.replace(' ', '_'), y) if x)
        q = {r['qt'] for r in rs}
        fmt = '' if s in 'TAX' else ('writing' if s in 'DE' else 'long' if q == {'LAQ'} else 'short')
        out.append(dict(key=key, section=s, chapter=c, text=text.get(c, 'all texts'), skill=sk, code=code,
                        name=rs[0]['name'] if code else '', format=fmt, theme=th, year=y, questions=len(rs),
                        question_ids=' '.join(r['id'] for r in rs), papers_n=len(pp), papers=' '.join(pp)))
    return out


def md(rows, out, reg, text):
    by = {o['key']: o for o in out}
    byid = {r['id']: r for r in rows}
    used = {r['code'] for r in rows}
    L = []
    w = L.append

    def show(i):
        r = byid[i]
        own = re.match(r'(.*?)-Q', i).group(1)
        rest = [p.split('-')[-1] for p in r['papers'] if p != own]
        return i + (' (also ' + ', '.join(rest) + ')' if rest else '')

    w('# English Core: what the papers ask, 2022 to 2026 and the 2026-27 sample paper')
    w('')
    w('Written by `outputs/tools/eng_skills.py` from the vault. The same counts, one line each, are in `ENG-SKILLS.csv`.')
    w('')
    w('- **A question** is counted once, even when several sets of a series print it. Those sets are named after "also".')
    w('- **A long answer on two or more texts** is counted for every text it names, so the texts add up to more than the total.')
    w('- **The ids** behind a count are the vault\'s: year, paper, question. 2026C is the July 2026 compartment paper; 2023C, 2024C and 2025C the same for their years. T2-2022 is Term II of 2022 and T2-2022C its compartment paper.')
    w('- **2022 is Term II only:** 40 marks, six questions, no notice, and ten of the texts and tasks below. Its counts are small for that reason.')
    w('- **Marks:** a short answer is 2 marks in every year. A long answer is 5 marks, 4 in 2022. A notice, invitation or reply is 4 marks from 2024, 5 in 2023 (invitations and replies 3 in 2022). The patterns are the same.')
    w('- **Two texts of 2022 are not in the 2026-27 syllabus** (Should Wizard Hit Mommy? and Evans Tries an O-level). They are left out of the table of all questions and stand in a part of their own at the end.')
    w('')
    ny = len(YEARS)

    def total_table(sec):
        w('| Skill | ' + ' | '.join(YNAME[y] for y in YEARS) + ' | Total |')
        w('|---|' + '---|' * (ny + 1))
        tot = defaultdict(int)
        for sk in SKILLS:
            n = [by.get(f'{sec}-{sk}-{y}', {}).get('questions', 0) for y in YEARS]
            if sum(n):
                w(f'| {sk} | ' + ' | '.join(str(a) if a else '' for a in n) + f' | {sum(n)} |')
            for y, a in zip(YEARS, n):
                tot[y] += a
        w('| **All** | ' + ' | '.join(str(tot[y]) if tot[y] else '' for y in YEARS) + f' | {sum(tot.values())} |')
        w('')
        w('<details><summary>The questions behind these counts</summary>')
        w('')
        for sk in SKILLS:
            for y in YEARS:
                o = by.get(f'{sec}-{sk}-{y}')
                if o:
                    w(f"- `{o['key']}` = {o['questions']}: {o['question_ids']}")
        w('')
        w('</details>')
        w('')

    w('## All questions by skill')
    w('')
    total_table('T')

    def skill_table(c):
        w('| Skill | ' + ' | '.join(YNAME[y] for y in YEARS) + ' | Total |')
        w('|---|' + '---|' * (ny + 1))
        for sk in SKILLS:
            n = [by.get(f'A-{c}-{sk}-{y}', {}).get('questions', 0) for y in YEARS]
            if sum(n):
                w(f'| {sk} | ' + ' | '.join(str(a) if a else '' for a in n) + f' | {sum(n)} |')
        w('')
        w('<details><summary>The questions behind these counts</summary>')
        w('')
        for sk in SKILLS:
            for y in YEARS:
                o = by.get(f'A-{c}-{sk}-{y}')
                if o:
                    w(f"- `{o['key']}` = {o['questions']}: {o['question_ids']}")
        w('')
        w('</details>')
        w('')

    def idea_table(sec, c, codes, first):
        w(f'| {first} | Skill | Asked | ' + ' | '.join(YNAME[y] for y in YEARS) + ' |')
        w('|---|---|---|' + '---|' * ny)
        def total(k):
            return sum(by.get(f'{sec}-{c}-{k}-{y}', {}).get('questions', 0) for y in YEARS)
        def rank(k):
            return (-total(k), [-by.get(f'{sec}-{c}-{k}-{y}', {}).get('questions', 0) for y in YEARS], k)
        for k in sorted(codes, key=rank):
            cs = []
            for y in YEARS:
                o = by.get(f'{sec}-{c}-{k}-{y}')
                cs.append('' if not o else str(o['questions']) if sec == 'D' else
                          f"**{o['questions']}**: " + '; '.join(show(i) for i in o['question_ids'].split()))
            sk = re.match(r'skill=([a-z-]+)', reg[k]['note']).group(1)
            tw = [t for t in re.findall(r'twin (EN-\d\d-\d\d\d)', reg[k]['note']) if t in used]
            note = f' (same idea with the other text named first: {", ".join(tw)})' if tw else ''
            w(f"| {reg[k]['name']} `{k}`{note} | {sk} | {total(k)} | " + ' | '.join(cs) + ' |')
        w('')

    w('## Reading: skills by passage type')
    w('')
    for c in ('01', '02'):
        w(f'### {c} {text[c]}')
        w('')
        skill_table(c)
    w('## Writing: the jobs and their themes')
    w('')
    for c in ('03', '04', '05', '06'):
        w(f'### {c} {text[c]}')
        w('')
        codes = sorted({o['code'] for o in out if o['section'] == 'D' and o['chapter'] == c})
        idea_table('D', c, codes, 'Job')
        w('Themes, by job and year, with the question behind each:')
        w('')
        for k in codes:
            for y in YEARS:
                th = [o for o in out if o['section'] == 'E' and o['code'] == k and o['year'] == y]
                if th:
                    w(f"- **{reg[k]['name']}, {YNAME[y]}:** " + '; '.join(
                        o['theme'] + (f" ({o['questions']})" if o['questions'] > 1 else '') + f" [{o['question_ids'].replace(' ', ', ')}]" for o in th))
        w('')
    out_of = deleted()

    def literature(c):
        w(f'### {c} {text[c]}')
        w('')
        w('**Skills**')
        w('')
        skill_table(c)
        two = {o['code'] for o in out if o['section'] == 'C' and o['chapter'] == c}
        for fmt, q in (('Ideas asked in short answers', 'short'), ('Ideas asked in long answers', 'long')):
            codes = {o['code'] for o in out if o['section'] == 'B' and o['chapter'] == c and o['format'] == q} - two
            if codes:
                w(f'**{fmt}**')
                w('')
                idea_table('B', c, codes, 'Idea')
        if two:
            w('**Long answers with another text**')
            w('')
            idea_table('C', c, two, 'Shared idea')

    asked = [c for c in sorted(text) if c.isdigit() and int(c) >= 7 and any(o['section'] == 'A' and o['chapter'] == c for o in out)]
    w('## Literature: every text')
    w('')
    for c in asked:
        if c not in out_of:
            literature(c)
    if any(c in out_of for c in asked):
        w('## Texts outside the 2026-27 syllabus')
        w('')
        w('Asked in 2022 and no longer prescribed. They are here for the method only and never belong in a mock or a prediction for 2027.')
        w('')
        total_table('X')
        for c in asked:
            if c in out_of:
                literature(c)
    return '\n'.join(L).rstrip() + '\n'


def main():
    rows, reg, text = load()
    th = {t['instance_id']: t['theme'] for t in csv.DictReader(open(THEMES, encoding='utf-8'))}
    miss = [r['id'] for r in rows if '03' <= r['chapter'] <= '06' and r['id'] not in th]
    if miss:
        sys.exit('no theme in THEMES.csv for: ' + ' '.join(miss))
    for r in rows:
        r['theme'] = th.get(r['id'], '')
    out = build(rows, text)
    if len({o['key'] for o in out}) != len(out):
        sys.exit('a key is not unique')
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, 'ENG-SKILLS.csv'), 'w', encoding='utf-8', newline='') as f:
        wr = csv.DictWriter(f, HEAD, lineterminator='\n')
        wr.writeheader()
        wr.writerows(out)
    s = md(rows, out, reg, text)
    with open(os.path.join(OUT, 'ENG-SKILLS.md'), 'w', encoding='utf-8') as f:
        f.write(s)
    n = defaultdict(int)
    for o in out:
        n[o['section']] += 1
    print(f'ENG-SKILLS: {len(rows)} questions, {len({r["code"] for r in rows})} patterns, {len(out)} counts '
          + ' '.join(f'{k}:{v}' for k, v in sorted(n.items())) + f' · md {len(s) // 1024} KB')


if __name__ == '__main__':
    main()
