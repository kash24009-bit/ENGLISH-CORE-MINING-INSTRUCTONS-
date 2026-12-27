#!/usr/bin/env python3
"""closeq.py <file with 'Q-nnn | resolution' lines>: marks open QQUEUE items closed and drops them from PROGRESS Open."""
import sys,re
V='/home/claude/vault'; res={}
for l in open(sys.argv[1]):
    if l.strip(): k,v=l.rstrip('\n').split(' | ',1); res[k.strip()]=v.strip()
q=open(V+'/QQUEUE.md').read().splitlines(); done=[]
for i,l in enumerate(q):
    m=re.match(r'- (Q-\d{3}) · ([^·]+) · open · ',l)
    if m and m.group(1) in res:
        q[i]=l.replace(' · open · ',f' · closed ({res[m.group(1)]}) · ',1); done.append(m.group(1))
open(V+'/QQUEUE.md','w').write('\n'.join(q)+'\n')
p=open(V+'/PROGRESS.md').read().splitlines()
p=[l for l in p if not (re.match(r'- (Q-\d{3}) \(',l) and re.match(r'- (Q-\d{3})',l).group(1) in done)]
open(V+'/PROGRESS.md','w').write('\n'.join(p)+'\n')
print('closed',len(done),'not found',sorted(set(res)-set(done)),'open now',sum(' · open · ' in l for l in q))
