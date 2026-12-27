import subprocess,io,sys,os
from PIL import Image,ImageDraw
D='/home/claude/vault/work/_intake/ENGLISH_CORE_15_.zip/ENGLISH_CORE/'; C='/home/claude/vault/work/_intake/English_Core_14_.zip/English_Core/'
P={'141':D+'1-4-1 ENGLISH (Core).pdf','142':D+'1-4-2 ENGLISH (Core).pdf','143':D+'1-4-3 ENGLISH (Core).pdf','151':D+'1-5-1 (English Core).pdf','152':D+'1-5-2 (English Core).pdf','153':D+'1-5-3 (English Core).pdf','1C1':C+'1_C_1 ENGLISH CORE.pdf','1C2':C+'1_C_2 ENGLISH CORE.pdf','1C3':C+'1_C_3 ENGLISH CORE.pdf'}
R={'h4':0}
R={'141':[(3,.10,.16),(6,.10,.21)],'142':[(6,.10,.21)],'143':[(6,.10,.21)],'151':[(3,.60,.72),(6,.55,.63),(10,.40,.50),(13,.65,.75)],'152':[(6,.55,.63)],'153':[(6,.55,.63)],'1C1':[(3,.42,.52),(6,.05,.17),(12,.51,.57)],'1C2':[(6,.05,.17)],'1C3':[(6,.05,.17)]}
out='/home/claude/render/YC-2023/check/B/sheets/'
for pid,regs in R.items():
    pg={}
    strips=[]
    for p,a,b in regs:
        if p not in pg:
            d=subprocess.run(['pdftoppm','-r','190','-gray','-png','-f',str(p),'-l',str(p),P[pid]],capture_output=True).stdout
            pg[p]=Image.open(io.BytesIO(d)).convert('L')
        im=pg[p]; W,H=im.size
        c=im.crop((int(W*.04),int(H*a),int(W*.98),int(H*b)))
        if p==1: c=c.resize((c.width//2,c.height//2),Image.LANCZOS)
        lab=Image.new('L',(c.width,22),200); ImageDraw.Draw(lab).text((4,4),f'{pid} p{p} {a}-{b}',fill=0)
        s=Image.new('L',(c.width,c.height+22),255); s.paste(lab,(0,0)); s.paste(c,(0,22)); strips.append(s)
    sheets=[];cur=[];h=0
    for s in strips:
        if h+s.height>1560 and cur: sheets.append(cur);cur=[];h=0
        cur.append(s);h+=s.height
    sheets.append(cur)
    for i,c in enumerate(sheets,1):
        W=max(s.width for s in c);H=sum(s.height for s in c)
        o=Image.new('L',(W,H),255);y=0
        for s in c:o.paste(s,(0,y));y+=s.height
        f=f'{out}h-{pid}-{i}.png';o.save(f,optimize=True);print(f.split('/')[-1],W,H,os.path.getsize(f)//1024,'K')
