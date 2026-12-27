import sys,os,re,io,subprocess,json,difflib
sys.path.insert(0,'/home/claude/scripts/yc2023')
import adj_find as a
from PIL import Image,ImageDraw
Z=a.Z; I=a.I; O='/home/claude/render/YC-2023/'
MS=json.load(open('/home/claude/scripts/yc2023/adj_ms.json'))
pg={}
def page(path,p,dpi=400):
    k=(path,p,dpi)
    if k not in pg:
        pg[k]=Image.open(io.BytesIO(subprocess.run(['pdftoppm','-r',str(dpi),'-gray','-png','-f',str(p),'-l',str(p),path],capture_output=True).stdout)).convert('L')
    return pg[k]
def crop(path,p,x0,y0,x1,y1,out):
    im=page(path,p); W,H=im.size
    c=im.crop((int(W*x0),int(H*y0),int(W*x1),int(H*y1))); os.makedirs(os.path.dirname(out),exist_ok=True); c.save(out,optimize=True); return c
FB=[]; manifest=[]; strips=[]; heads={}
def nrm(s): return re.sub(r'[^a-z0-9]','',s.lower())
def head(fid,q,pmax,n):
    best=None
    for p in (pmax-1,pmax):
        W,H,L=a.lines(fid,p)
        for m,l in L:
            t=' '.join(w[4] for w in l)
            if re.match(r'^'+q+r'\s*\.\s*(Attempt|Answer)',t): best=(p,m/H,t)
    return best
for n,i in enumerate([d['instance_id'] for d in a.D],1):
    r=I[i]
    if a.D[n-1]['field']!='numbers': continue
    fid=r['file_id']; p=int(r['source_page']); W,H,L=a.lines(fid,p)
    T=[' '.join(w[4] for w in l) for m,l in L]
    st=nrm(r['stem']); C=[]
    for k,t in enumerate(T):
        if re.search(r'\bword(s|\b)',t):
            ctx=[nrm(x) for x in T[max(0,k-1):k+2]]
            C.append((sum(len(x) for x in ctx if x and x in st)/max(1,sum(map(len,ctx))),k))
    if not C or max(C)[0]<.4 and n not in (2,9): FB.append((n,i,fid,p)); print(n,i,'FALLBACK',C); continue
    s,k=max(C)
    y=L[k][0]/H; y0=L[max(0,k-1)][0]/H-.013; y1=L[min(len(L)-1,k+1)][0]/H+.013
    if y-y0>.06: y0=y-.045
    if y1-y>.06: y1=y+.045
    out=O+f'adj-{n}/p{p}.png'
    c=crop(Z+fid+'.pdf',p,.08,y0,.96,y1,out); strips.append((f'#{n} {i} p{p} y{y:.3f}',c))
    h=head(fid,r['q_no'],p,n)
    print(n,i,'p%d'%p,'score %.2f'%s,T[k][:70],'| HEAD',h and (h[0],round(h[1],3)))
    if h: heads.setdefault((r['paper_id'],r['q_no'],fid,h[0],round(h[1],4)),[]).append(n)
H=[]
for (pid,q,fid,p,y),ns in heads.items():
    for n in ns: c=crop(Z+fid+'.pdf',p,.08,y-.014,.96,y+.016,O+f'adj-{n}/heading-p{p}.png')
    H.append((f'{pid} Q{q} p{p} heading for #{ns}',c))
# specials
S=[]
for n,i,fid,p in FB:
    print('--',n,i,p,[ (round(m/a.lines(fid,p)[1],3),' '.join(w[4] for w in l)[:60]) for m,l in a.lines(fid,p)[2]])
f16=Z+'FL-192e311bc0.pdf'
def sp(n,name,path,p,b): 
    c=crop(path,p,*b,O+f'adj-{n}/{name}'); S.append((f'#{n} {name} {os.path.basename(path)} p{p}',c))
q31=Z+'FL-277a75f523.pdf'
sp(16,'p11.png',f16,11,(.08,.27,.96,.355)); sp(16,'heading-p10.png',f16,10,(.08,.455,.96,.486)); sp(22,'p19.png',q31,19,(.08,.33,.96,.455))
sp(17,'p6-graph.png',q31,6,(.08,.215,.96,.60)); sp(17,'p6-table.png',q31,6,(.08,.595,.96,.89)); sp(17,'p8.png',q31,8,(.08,.32,.96,.39))
M=MS['FL-9ea9eae4f2']; sp(48,'p15.png',M,15,(.05,.71,.97,.79)); sp(48,'p16.png',M,16,(.05,.09,.97,.18)); sp(48,'p14-paper.png',q31,14,(.05,.515,.97,.555))
M=MS['FL-1532741c35']; sp(49,'p20.png',M,20,(.05,.52,.97,.835))
M=MS['FL-b94a0adaf9']; sp(50,'p21.png',M,21,(.05,.195,.97,.47)); sp(50,'p20.png',M,20,(.05,.64,.97,.745))
f=Z+'FL-1805a22b44.pdf'; sp(51,'p9.png',f,9,(.06,.05,.97,.45)); sp(51,'heading-p8.png',f,8,(.06,.545,.97,.585))
f=Z+'FL-2fa1e59477.pdf'; sp(52,'p8.png',f,8,(.06,.45,.97,.93))
f=Z+'FL-b1092806f8.pdf'; sp(53,'p8.png',f,8,(.06,.56,.97,.93)); sp(54,'p9.png',f,9,(.06,.05,.97,.46))
def sheets(L,name,scale=None,W=1540,Hm=1540):
    cur=[];h=0;k=0
    def fl():
        nonlocal cur,h,k
        if not cur: return
        o=Image.new('L',(W,h),255);y=0
        for t in cur:o.paste(t,(0,y));y+=t.height+4
        fn=O+f'adj-sheets/{name}{k}.png';os.makedirs(O+'adj-sheets',exist_ok=True);o.save(fn,optimize=True);print(fn,o.size,os.path.getsize(fn)//1024);cur=[];h=0;k+=1
    for lab,c in L:
        f=min(1,(W)/c.width,(Hm-20)/c.height); c=c.resize((int(c.width*f),int(c.height*f)),Image.LANCZOS)
        t=Image.new('L',(W,c.height+18),255);d=ImageDraw.Draw(t);d.rectangle((0,0,W,17),fill=205);d.text((4,3),lab+f'  x{f:.2f}',fill=0);t.paste(c,(0,18))
        if h+t.height>Hm: fl()
        cur.append(t);h+=t.height+4
    fl()
sheets(strips,'L');sheets(H,'H');sheets(S,'S')
