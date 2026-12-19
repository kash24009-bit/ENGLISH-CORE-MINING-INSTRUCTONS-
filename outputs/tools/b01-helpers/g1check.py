import sys,hashlib,os,glob,collections; sys.path.insert(0,'/home/claude'); import pyqkit as K
from pypdf import PdfReader
year=sys.argv[1]; roots=sys.argv[2:]
rows=[f for f in K.table('/home/claude/vault','l1/FILES.csv') if f['year']==year]
allf=collections.defaultdict(list)
for r in roots:
    for p in glob.glob(r+'/**/*.pdf',recursive=True):
        if '/.git/' not in p: allf[os.path.basename(p)].append(p)
bad=0
for f in rows:
    base=f['name'].replace('\\','/').split('/')[-1]
    c=allf.get(base,[])
    hs={}
    for p in c:
        h=hashlib.sha256(open(p,'rb').read()).hexdigest(); hs.setdefault(h,[]).append(p)
    ok=f['sha256'] in hs
    try: n=len(PdfReader(hs[f['sha256']][0]).pages) if ok else None
    except Exception as e: n='ERR'
    flag='' if ok and str(n)==f['pages'] and len(hs)==1 else ' <-- CHECK'
    if flag: bad+=1
    print(f"{f['file_id']} {base[:45]:45} sha {'match' if ok else 'NO MATCH'} pages {n}/{f['pages']} copies {len(c)} distinct {len(hs)}{flag}")
print(f"G1 · {year}: {len(rows)} FILES rows, {len(rows)-bad} matched one distinct file by sha256 and page count, {bad} to check")
