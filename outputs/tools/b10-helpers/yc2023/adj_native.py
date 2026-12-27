import sys,re
s=open('/home/claude/scripts/yc2023/adj_crops.py').read()
exec(s[:s.index("manifest")] if "manifest" in s[:s.index("def nrm")] and False else s[:s.index("FB=[]")])
from PIL import ImageDraw
def nrm(x): return re.sub(r'[^a-z0-9]','',x.lower())
tiles=[]
for n,d in enumerate(a.D,1):
    if d['field']!='numbers': continue
    i=d['instance_id']; r=I[i]; fid=r['file_id']; p=int(r['source_page']); W,H,L=a.lines(fid,p)
    T=[' '.join(w[4] for w in l) for m,l in L]; st=nrm(r['stem']); lim='120' if '120' in r['extra'] else '50'
    C=[]
    for k,(m,l) in enumerate(L):
        for w in l:
            if re.fullmatch(r'\(?'+lim+r'(-150)?\)?',w[4]):
                ctx=[nrm(x) for x in T[max(0,k-1):k+2]]
                C.append((sum(len(x) for x in ctx if x and x in st)/max(1,sum(map(len,ctx))),-abs(k),w))
    if i in('2023-111-Q13A','2023-131-Q12A'):
        q=r['q_no']+'.'; C=[(1,0,w) for m,l in L if ' '.join(x[4] for x in l).startswith(q) for w in l if w[4]=='120']
    C.sort(key=lambda c:c[:2]); w=C[-1][2]
    x0=max(.05,(w[0]-72*.95)/W); x1=min(.985,(w[0]+72*.95)/W); ym=(w[1]+w[3])/2
    c=crop(Z+fid+'.pdf',p,x0,(ym-10)/H,x1,(ym+10)/H,O+f'adj-{n}/native-p{p}.png'); tiles.append((f'#{n} {i[4:]} p{p}',c))
M=MS['FL-1532741c35']; tiles.append(('#49 p20',crop(M,20,.17,.565,.55,.592,O+'adj-49/native-a.png'))); tiles.append(('#49 p20',crop(M,20,.55,.565,.82,.592,O+'adj-49/native-b.png'))); tiles.append(('#49 p20 cell',crop(M,20,.80,.70,.95,.745,O+'adj-49/native-c.png')))
M=MS['FL-b94a0adaf9']; tiles.append(('#50 p20',crop(M,20,.18,.69,.52,.716,O+'adj-50/native-a.png'))); tiles.append(('#50 p20',crop(M,20,.55,.69,.80,.716,O+'adj-50/native-b.png'))); tiles.append(('#50 p21 cell',crop(M,21,.80,.33,.95,.375,O+'adj-50/native-c.png')))
q31=Z+'FL-277a75f523.pdf'
for j,y in enumerate([.680,.706,.731,.771,.796,.822,.847,.873],1): tiles.append((f'#17 row{j}',crop(q31,6,.165,y-.012,.30,y+.012,O+f'adj-17/native-row{j}.png')))
W=1540;x=y=rh=0;pos=[];sh=0
for lab,c in tiles:
    t=Image.new('L',(max(c.width,110),c.height+16),255);d=ImageDraw.Draw(t);d.rectangle((0,0,t.width,15),fill=205);d.text((3,2),lab,fill=0);t.paste(c,(0,16))
    if x+t.width>W: x=0;y+=rh+4;rh=0
    if y+t.height>1540: sh+=1;x=y=rh=0
    pos.append((sh,x,y,t));x+=t.width+6;rh=max(rh,t.height)
for k in range(sh+1):
    P_=[q for q in pos if q[0]==k];h=max(q[2]+q[3].height for q in P_);o=Image.new('L',(W,h),255)
    for _,xx,yy,t in P_:o.paste(t,(xx,yy))
    fn=O+f'adj-sheets/N{k}.png';o.save(fn,optimize=True);print(fn,o.size,os.path.getsize(fn)//1024)
