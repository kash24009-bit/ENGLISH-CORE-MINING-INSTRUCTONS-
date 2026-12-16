#!/usr/bin/env python3
"""File a reader's NOTES-DRAFT.md: notes -> notes/Y<year>.md; qqueue -> QQUEUE.md (Q-nnn · kind · open) + PROGRESS Open list.
usage: file_drafts.py <draft> <year-file-name e.g. Y2027> <unit>"""
import sys, re, os
V='/home/claude/vault'; draft, yname, unit = sys.argv[1:4]
txt=open(draft).read(); sec=None; notes=[]; qq=[]
for ln in txt.splitlines():
    if ln.strip()=='## notes': sec='n'; continue
    if ln.strip()=='## qqueue': sec='q'; continue
    if ln.startswith('- ') and sec=='n': notes.append(ln)
    if ln.startswith('- ') and sec=='q': qq.append(ln[2:])
yf=f'{V}/notes/{yname}.md'
if not os.path.exists(yf): open(yf,'w').write(f'# Notes · {yname}\n')
with open(yf,'a') as f:
    for n in notes: f.write(n+'\n')
q=open(f'{V}/QQUEUE.md').read(); nums=[int(x) for x in re.findall(r'Q-(\d{3})',q)]; nxt=max(nums,default=0)+1
prog=open(f'{V}/PROGRESS.md').read(); short=[]
with open(f'{V}/QQUEUE.md','a') as f:
    for item in qq:
        parts=[p.strip() for p in item.split('|')]
        kind,full,sh=(parts+['','',''])[:3]
        qid=f'Q-{nxt:03d}'; nxt+=1
        f.write(f'- {qid} · {kind} · open · {unit} · {full}\n'); short.append(f'- {qid} ({kind}): {sh}')
if short:
    head,rest=prog.split('## Open\n',1); body,tail=rest.split('\n## ',1)
    lines=[l for l in body.strip().splitlines() if l.strip() and l.strip()!='- none']
    prog=head+'## Open\n'+'\n'.join(lines+short)+'\n\n## '+tail
    open(f'{V}/PROGRESS.md','w').write(prog)
print(f'filed {len(notes)} notes to {yname}, {len(qq)} queue items')
