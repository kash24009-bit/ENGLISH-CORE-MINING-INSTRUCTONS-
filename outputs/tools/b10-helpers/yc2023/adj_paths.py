import csv,json,os,subprocess,glob
V='/home/claude/vault/'
F={r['file_id']:r for r in csv.DictReader(open(V+'l1/FILES.csv'))}
I={r['instance_id']:r for r in csv.DictReader(open(V+'l1/INSTANCES.csv'))}
D=list(csv.DictReader(open(V+'work/YC-2023__DIFF.csv')))
ids=[d['instance_id'] for d in D]+['2023-122-Q05B','2023-123-Q05A','2023-152-Q05A','2023-152-Q05B']
fids=sorted({I[i]['file_id'] for i in ids}|{'FL-9ea9eae4f2','FL-1532741c35','FL-b94a0adaf9'})
for f in fids:
    r=F[f]; print(f,r['paper_code'],r['kind'],r['text_chars'],r['where'],'|',r['name'],'|',r['sha256'][:12])
