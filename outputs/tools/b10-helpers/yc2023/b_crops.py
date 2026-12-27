import subprocess,io,os
from PIL import Image,ImageDraw
s=open('/home/claude/scripts/yc2023/b_sheets.py').read(); exec(s[:s.index('R={')])
# pid,page,x0,y0,x1,y1
L=[('1C1',12,.05,.51,.98,.70),
('142',10,.15,.125,.75,.165),('141',7,.15,.525,.75,.56),('141',3,.15,.385,.75,.44),('141',3,.15,.765,.6,.80),('1C1',3,.10,.80,.6,.825),
('1C1',9,.10,.10,.7,.13),('1C2',9,.10,.10,.7,.13),('1C2',8,.10,.465,.7,.505),('1C2',6,.10,.225,.7,.265),('151',4,.15,.14,.7,.18),('151',6,.15,.62,.6,.67),
('141',18,.70,.115,.98,.14),('141',18,.70,.515,.98,.54),('143',18,.70,.495,.98,.52),('1C3',18,.70,.79,.98,.82),('1C1',18,.70,.44,.98,.47),
('151',15,.75,.235,.98,.29),('153',15,.75,.455,.98,.49),('153',9,.75,.16,.98,.20),('152',8,.75,.335,.98,.375),('152',8,.75,.655,.98,.69),('152',9,.75,.215,.98,.25),('151',8,.75,.70,.98,.735),
('142',8,.80,.20,.98,.225),('142',8,.80,.605,.98,.63),('142',9,.80,.12,.98,.145),('142',10,.80,.325,.98,.35),('143',9,.80,.12,.98,.145),('143',10,.80,.12,.98,.145),('141',9,.80,.12,.98,.145),('1C1',8,.80,.145,.98,.17),('1C1',9,.80,.06,.98,.09),('1C2',8,.80,.135,.98,.165),('1C2',8,.80,.56,.98,.585),('1C2',9,.80,.06,.98,.09),('1C3',9,.80,.06,.98,.09)]
out='/home/claude/render/YC-2023/check/B/sheets/'
pg={};cs=[]
for i,(p,n,x0,y0,x1,y1) in enumerate(L):
    dpi=190 if i==0 else 400
    k=(p,n,dpi)
    if k not in pg:
        pg[k]=Image.open(io.BytesIO(subprocess.run(['pdftoppm','-r',str(dpi),'-gray','-png','-f',str(n),'-l',str(n),P[p]],capture_output=True).stdout)).convert('L')
    im=pg[k];W,H=im.size;c=im.crop((int(W*x0),int(H*y0),int(W*x1),int(H*y1)))
    if i: c=c.resize((int(c.width*.6),int(c.height*.6)),Image.LANCZOS) if c.width>1000 else c
    t=Image.new('L',(max(c.width,150),c.height+18),255);ImageDraw.Draw(t).rectangle((0,0,t.width,17),fill=200);ImageDraw.Draw(t).text((3,3),f'{p} p{n} y{y0}',fill=0);t.paste(c,(0,18));cs.append(t)
# flow layout
def flow(cs,name):
    W=1540;x=y=rh=0;pos=[]
    for t in cs:
        if x+t.width>W:x=0;y+=rh+6;rh=0
        pos.append((x,y));x+=t.width+8;rh=max(rh,t.height)
    o=Image.new('L',(W,y+rh),255)
    for t,p in zip(cs,pos):o.paste(t,p)
    o.save(out+name,optimize=True);print(name,o.size,os.path.getsize(out+name)//1024)
flow(cs[:1],'C0.png');flow(cs[1:12],'C1.png');flow(cs[12:22],'C2.png');flow(cs[22:],'C3.png')
