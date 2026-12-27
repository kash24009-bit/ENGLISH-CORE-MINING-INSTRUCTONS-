import subprocess,io,sys,os
from PIL import Image,ImageDraw
D='/home/claude/vault/work/_intake/ENGLISH_CORE_15_.zip/ENGLISH_CORE/'; C='/home/claude/vault/work/_intake/English_Core_14_.zip/English_Core/'
P={'141':D+'1-4-1 ENGLISH (Core).pdf','142':D+'1-4-2 ENGLISH (Core).pdf','143':D+'1-4-3 ENGLISH (Core).pdf','151':D+'1-5-1 (English Core).pdf','152':D+'1-5-2 (English Core).pdf','153':D+'1-5-3 (English Core).pdf','1C1':C+'1_C_1 ENGLISH CORE.pdf','1C2':C+'1_C_2 ENGLISH CORE.pdf','1C3':C+'1_C_3 ENGLISH CORE.pdf'}
R={
'143':[(1,0,.38),(4,.10,.17),(6,.19,.50),(9,.11,.17),(9,.48,.96),(10,.11,.16),(10,.53,.96),(18,.48,.73)],
'153':[(1,0,.38),(5,.10,.18),(6,.60,.78),(9,.11,.42),(15,.45,.56)],
'141':[(1,0,.38),(2,.15,.22),(3,.37,.52),(3,.70,.80),(4,.10,.17),(6,.19,.50),(7,.28,.35),(7,.52,.58),(9,.11,.17),(9,.50,.96),(16,.11,.17),(17,.11,.54),(17,.52,.96),(18,.11,.17),(18,.27,.35),(18,.50,.62)],
'1C2':[(1,0,.38),(4,.72,.80),(6,.15,.50),(8,.13,.20),(8,.39,.80),(9,.05,.45)],
'1C3':[(1,0,.38),(4,.72,.80),(6,.15,.50),(9,.05,.55),(18,.78,.96)],
'1C1':[(1,0,.38),(2,.13,.20),(3,.77,.96),(4,.72,.80),(6,.15,.86),(8,.14,.20),(8,.39,.58),(9,.05,.60),(11,.12,.65),(13,.06,.10),(13,.62,.72),(18,.43,.61)],
'152':[(1,0,.38),(5,.10,.18),(6,.60,.78),(8,.15,.19),(8,.26,.38),(8,.56,.96),(9,.11,.48)],
'142':[(1,0,.38),(4,.10,.17),(6,.19,.50),(8,.19,.24),(8,.42,.66),(8,.78,.96),(9,.11,.16),(9,.57,.96),(10,.11,.54),(10,.52,.96),(11,.11,.67)],
'151':[(1,0,.38),(2,.44,.52),(3,.70,.96),(4,.11,.19),(5,.10,.18),(6,.60,.78),(8,.56,.96),(10,.41,.48),(11,.48,.54),(13,.65,.72),(14,.11,.28),(15,.23,.46)]}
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
        f=f'{out}{pid}-{i}.png';o.save(f,optimize=True);print(f.split('/')[-1],W,H,os.path.getsize(f)//1024,'K')
