# every printed line of this paper (pp2-19) against all lines of 2023-111 and 2023-112 (180 dpi bands)
src=open('/home/claude/render/2023-112/tools/linecmp.py').read().split("O=[(p,)")[0]; exec(src)
exec("def d"+open('/home/claude/render/2023-112/tools/linecmp.py').read().split("def d")[1].split("print(len")[0])
def dil(m,r):
    o=m.copy()
    for dy in range(-r,r+1):
        for dx in range(-r,r+1): o|=np.roll(np.roll(m,dy,0),dx,1)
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
L1=[(p,)+l for p in range(2,20) for l in lines(page('2023-111',p))]
L2=[(p,)+l for p in range(2,20) for l in lines(page('2023-112',p))]
S=[(p,)+l for p in range(2,20) for l in lines(page('2023-113',p))]
print('lines 111/112/113',len(L1),len(L2),len(S))
n1=n2=0; miss=[]
for p,y,x,L in S:
    m1=min(((res(L,l),op,oy) for op,oy,ox,l in L1),key=lambda t:t[0]); m2=min(((res(L,l),op,oy) for op,oy,ox,l in L2),key=lambda t:t[0])
    n1+=m1[0]==0; n2+=m2[0]==0
    if m1[0]>0: miss.append((p,y,x,L.shape,m1,m2))
print('matched exactly: 111',n1,' 112',n2,'of',len(S))
for t in miss: print(t)
