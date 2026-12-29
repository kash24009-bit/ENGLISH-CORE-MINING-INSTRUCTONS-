import csv,re
V='/home/claude/vault/'
D=[r for r in csv.DictReader(open(V+'work/YC-2023__DIFF.csv'))]
I={r['instance_id']:r for r in csv.DictReader(open(V+'l1/INSTANCES.csv'))}
F={r['file_id']:r for r in csv.DictReader(open(V+'l1/FILES.csv'))}
E={}
for r in csv.DictReader(open(V+'l1/ERRATA.csv')): E.setdefault(r['row_id'],[]).append(r)
extra=['2023-122-Q05B','2023-123-Q05A','2023-152-Q05A','2023-152-Q05B']
for i in [d['instance_id'] for d in D[:47] if d['field']=='numbers']+extra:
    r=I.get(i)
    if not r: print(i,'MISSING'); continue
    lim=[m.group(0) for m in re.finditer(r'[^.]{0,60}\bwords?\b[^.]{0,20}',r['stem'])]
    w=re.findall(r'words=[^;]*',r['extra'])
    print(i,r['file_id'],'p'+r['source_page'],r['rel'],r['rel_to'],w,'| STEM:',lim, '| ERR:' if i in E else '', [(e['field'],e['new'][:80]) for e in E.get(i,[])])
