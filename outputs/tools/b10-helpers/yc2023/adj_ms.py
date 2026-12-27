import sys; sys.argv=['x']
import importlib.util
sys.path.insert(0,'/home/claude/scripts/yc2023')
import adj_find as a, subprocess,re,glob
Z='/home/claude/render/_zipcache/'
MS={'FL-9ea9eae4f2':'/home/claude/vault/work/_intake/English_Core_18_.zip/**/XII_301_1_3_1_MS_unsigned.pdf','FL-1532741c35':'/home/claude/vault/work/_intake/English_Core_18_.zip/**/XII_301_1_4_1_MS_unsigned.pdf','FL-b94a0adaf9':'/home/claude/vault/work/_intake/English_Core_17_.zip/**/301_1_C_1.pdf'}
import os,hashlib,shutil
for f,g in MS.items():
    p=glob.glob(g,recursive=True); h=hashlib.sha256(open(p[0],'rb').read()).hexdigest()[:10]; assert 'FL-'+h==f,(f,h)
    MS[f]=p[0]
import json; json.dump(MS,open('/home/claude/scripts/yc2023/adj_ms.json','w'))
def lines2(path,p):
    a.Z=os.path.dirname(path)+'/'; return a.lines(os.path.basename(path)[:-4],p)
for f,ps in [('FL-9ea9eae4f2',[15,16]),('FL-1532741c35',[20,21]),('FL-b94a0adaf9',[20,21])]:
    for p in ps:
        W,H,L=lines2(MS[f],p); print('==',f,p,W,H)
        for m,l in L: print('%.3f'%(m/H),' '.join(w[4] for w in l)[:110])
a.Z=Z
for f,ps in [('FL-277a75f523',[6,8]),('FL-1805a22b44',[9]),('FL-2fa1e59477',[8]),('FL-b1092806f8',[8,9])]:
    for p in ps:
        W,H,L=a.lines(f,p); print('==',f,p,W,H)
        for m,l in L:
            if p!=8 or f!='FL-277a75f523' or m/H>.3: print('%.3f'%(m/H),' '.join(w[4] for w in l)[:75])
