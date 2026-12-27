import csv,re,subprocess
T={}
for p in range(2,20):
    t=subprocess.run(['python3','/home/claude/pyqkit.py','pages','--vault','/home/claude/vault','FL-891d6372c6','--text',str(p)],capture_output=True,text=True).stdout
    T[p]=t
def n(s): return re.findall(r"[a-z0-9]+",re.sub(r"[‘’“”'\"]",' ',s.lower()))
for r in csv.DictReader(open('/home/claude/vault/work/2023-112__INSTANCES.csv')):
    p=int(r['source_page']); bag=n(T[p]+T.get(p-1,'')*(r['q_no'] in('1','2','7','8','9')))
    st=re.sub(r'\(underlined:[^)]*\)|\(sic\)|\bA\)|\bB\)|\bC\)|\bD\)|\((i|ii|iii|iv|v|vi)\)','',r['stem']+' '+r['options'])
    from collections import Counter
    m=Counter(n(st))-Counter(bag)
    if m: print(r['instance_id'],r['rel'],dict(m))
