import numpy as np,glob
from PIL import Image
def page(pid,p):
    t=np.array(Image.open(f'/home/claude/render/{pid}/bands/p{p}-top.png').convert('L')).astype(int)
    b=np.array(Image.open(f'/home/claude/render/{pid}/bands/p{p}-bot.png').convert('L')).astype(int)
    a=np.full((1979,1530),255); a[:t.shape[0]]=t; a[1979-b.shape[0]:]=b
    return a
def lines(a):
    ink=(a[232:1762]<128).sum(1)>0; out=[];s=None
    for i,v in enumerate(ink):
        if v and s is None:s=i
        if not v and s is not None:
            if out and s-out[-1][1]<4: out[-1][1]=i
            else: out.append([s,i])
            s=None
    if s is not None: out.append([s,len(ink)])
    r=[]
    for s,e in out:
        L=a[232+s:232+e]; c=np.where((L<128).sum(0)>0)[0]
        r.append((232+s,c[0],(L[:,c[0]:c[-1]+1])))
    return r
O=[(p,)+l for p in range(2,20) for l in lines(page('2023-111',p))]
S=[(p,)+l for p in range(2,20) for l in lines(page('2023-112',p))]
def d(a,b):
    if abs(a.shape[0]-b.shape[0])>3 or abs(a.shape[1]-b.shape[1])>4: return 9
    h=min(a.shape[0],b.shape[0]);w=min(a.shape[1],b.shape[1])
    best=9
    for dy in range(0,abs(a.shape[0]-b.shape[0])+1):
      for dx in range(0,abs(a.shape[1]-b.shape[1])+1):
        A=a[dy if a.shape[0]>h else 0:][:h,dx if a.shape[1]>w else 0:][:,:w]; B=b[dy if b.shape[0]>h else 0:][:h,dx if b.shape[1]>w else 0:][:,:w]
        if A.shape!=B.shape: continue
        best=min(best,np.abs(A-B).mean()/max(1,(255-a).mean()))
    return best
print(len(O),len(S))
for p,y,x,L in S:
    m=min(((d(L,l),op,oy) for op,oy,ox,l in O),key=lambda t:t[0])
    if m[0]>0.12: print(p,y,x,L.shape,'best %.2f p%d y%d'%m)
