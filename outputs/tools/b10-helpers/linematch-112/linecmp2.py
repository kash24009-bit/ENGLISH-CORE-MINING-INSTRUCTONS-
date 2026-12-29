import sys; sys.path.insert(0,'/home/claude/render/2023-112/tools')
src=open('/home/claude/render/2023-112/tools/linecmp.py').read().split("def d(a,b)")[0]
exec(src)
def dil(m,r):
    o=m.copy()
    for dy in range(-r,r+1):
        for dx in range(-r,r+1):
            o|=np.roll(np.roll(m,dy,0),dx,1)
    return o
def pad(a,h,w):
    o=np.full((h,w),255); o[4:4+a.shape[0],4:4+a.shape[1]]=a; return o
def res(a,b,r=2):
    if abs(a.shape[0]-b.shape[0])>5 or abs(a.shape[1]-b.shape[1])>12: return 10**6
    h=max(a.shape[0],b.shape[0])+10; w=max(a.shape[1],b.shape[1])+20
    A=pad(a,h,w)<140; best=10**6
    for dy in (-2,-1,0,1,2):
      for dx in (-2,0,2):
        B=np.roll(np.roll(pad(b,h,w)<140,dy,0),dx,1)
        best=min(best,(A&~dil(B,r)).sum()+(B&~dil(A,r)).sum())
        if best==0: return 0
    return best
n=0
for p,y,x,L in S:
    c=[(op,oy,l) for op,oy,ox,l in O]
    m=min(((res(L,l),op,oy) for op,oy,l in c),key=lambda t:t[0])
    if 0<m[0]<=8: print(p,y,x,L.shape,'resid %d p%d y%d'%m)
    elif 0: pass
    else: n+=1
print('matched',n,'of',len(S))
