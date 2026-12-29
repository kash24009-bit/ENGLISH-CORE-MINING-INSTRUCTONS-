#!/usr/bin/env python3
"""Word-image match of two papers of a series (image-only PDFs, no text layer needed).
usage: python3 -I wordmatch.py A.pdf B.pdf --a 2-5 --b 2-5 --out DIR [--dpi 300] [--top 0.13] [--bottom 0.70] [--tol 14]
A = origin, B = sibling; --a/--b are pages (2-5 or 2,3,5), read as one stream of words in reading order (page breaks may move).
--top/--bottom: page fractions kept (cuts the QR code and the footer). --tol: ink pixels that may stay unexplained in a word
after the best shift with a 1 px margin (300 dpi: a full stop is about 45 px).
Prints words per page, matched words, every mismatch / extra word with page and position, and writes DIR/mismatch.png
(left A, right B) to look at. A clean run is 'MISMATCH 0 EXTRA-A 0 EXTRA-B 0'. Locating aid: the reader still looks at the bands."""
import argparse, subprocess, tempfile, os, glob
import numpy as np
from PIL import Image, ImageDraw
def pages(s):
    r=[]
    for t in s.split(','):
        a,_,b=t.partition('-'); r+=range(int(a),int(b or a)+1)
    return r
def render(pdf,p,dpi):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(['pdftoppm','-r',str(dpi),'-f',str(p),'-l',str(p),'-gray','-png',pdf,d+'/x'],check=True,stderr=subprocess.DEVNULL)
        return np.asarray(Image.open(glob.glob(d+'/x*.png')[0]).convert('L'))<128
def longruns(m,n):
    """mask of horizontal ink runs of n px or more (rules)"""
    o=np.zeros_like(m)
    c=np.pad(np.cumsum(m,1,dtype=np.int32),((0,0),(1,0)))
    f=(c[:,n:]-c[:,:-n])==n
    for y,x in zip(*np.where(f)): o[y,x:x+n]=True
    return o
def runs(v,gap):
    g=[]
    for x in np.where(v)[0]:
        if g and x-g[-1][1]<=gap: g[-1][1]=int(x)
        else: g.append([int(x),int(x)])
    return g
def words(m,p,top,bot,dpi):
    H=m.shape[0]; m=m.copy(); k=dpi/180
    m&=~longruns(m,int(75*k)); m&=~longruns(m.T,int(45*k)).T
    y0=int(top*H); y1=int(bot*H); out=[]
    for a,b in runs(m[y0:y1].any(1),int(2*k)):
        if b-a<3*k: continue
        L=m[y0+a:y0+b+1]
        for c,d in runs(L.any(0),int(5*k)):
            w=L[:,c:d+1]; r=np.where(w.any(1))[0]; w=w[r[0]:r[-1]+1]
            if w.sum()>=8: out.append((p,y0+a,c,w,r[0]))
    return out
def dil(X):
    Y=X.copy(); Y[1:]|=X[:-1]; Y[:-1]|=X[1:]; Z=Y.copy(); Z[:,1:]|=Y[:,:-1]; Z[:,:-1]|=Y[:,1:]
    return Z
def resid(g,h,lim=10**9):
    if abs(g.shape[0]-h.shape[0])>3 or abs(g.shape[1]-h.shape[1])>6: return 10**6
    if abs(int(g.sum())-int(h.sum()))>0.15*max(g.sum(),h.sum())+30: return 10**6
    H=max(g.shape[0],h.shape[0])+4; W=max(g.shape[1],h.shape[1])+4
    P=np.zeros((H,W),bool); P[2:2+g.shape[0],2:2+g.shape[1]]=g; dP=dil(P); best=10**6
    for dy in range(H-h.shape[0]+1):
        for dx in range(W-h.shape[1]+1):
            Q=np.zeros((H,W),bool); Q[dy:dy+h.shape[0],dx:dx+h.shape[1]]=h
            v=int((Q&~dP).sum())
            if v<best: v+=int((P&~dil(Q)).sum()); best=min(best,v)
            if best==0: return 0
    return best
def main():
    ap=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('A');ap.add_argument('B');ap.add_argument('--a',required=True);ap.add_argument('--b',required=True)
    ap.add_argument('--out',required=True);ap.add_argument('--dpi',type=int,default=300);ap.add_argument('--top',type=float,default=.13)
    ap.add_argument('--bottom',type=float,default=.70);ap.add_argument('--tol',type=int,default=14);z=ap.parse_args()
    os.makedirs(z.out,exist_ok=True); S=[]
    for f,ps in((z.A,z.a),(z.B,z.b)):
        W=[]
        for p in pages(ps):
            w=words(render(f,p,z.dpi),p,z.top,z.bottom,z.dpi); print(os.path.basename(f),'p',p,'words',len(w)); W+=w
        S.append(W)
    A,B=S; memo={}
    def same(i,j):
        if (i,j) not in memo: memo[i,j]=resid(A[i][3],B[j][3])
        return memo[i,j]<=z.tol
    i=j=ok=0; mis=[];ea=[];eb=[]; worst=0; R=40
    while i<len(A) and j<len(B):
        if same(i,j): worst=max(worst,memo[i,j]); ok+=1;i+=1;j+=1;continue
        hit=None                                   # resynchronise on three words in a row
        for s in range(1,2*R):
            for a in range(max(0,s-R),min(s,R)+1):
                b=s-a
                if i+a+2<len(A) and j+b+2<len(B) and all(same(i+a+k,j+b+k) for k in range(3)): hit=(a,b);break
            if hit: break
        if not hit: hit=(len(A)-i,len(B)-j)
        a,b=hit
        for k in range(max(a,b)):
            if k<a and k<b: mis.append((i+k,j+k))
            elif k<a: ea.append(i+k)
            else: eb.append(j+k)
        i+=a;j+=b
    ea+=range(i,len(A)); eb+=range(j,len(B))
    print('matched',ok,'of',len(A),'and',len(B),'| largest residue of a matched word',worst,'px')
    print('MISMATCH',len(mis),'EXTRA-A',len(ea),'EXTRA-B',len(eb))
    for a,b in mis[:40]: print('  A p%d y%d x%d'%A[a][:3],'| B p%d y%d x%d'%B[b][:3],'residue',memo.get((a,b),'-'))
    for n,W,e in(('A',A,ea),('B',B,eb)):
        for k in e[:20]: print('  only in',n,'p%d y%d x%d'%W[k][:3])
    rows=mis+[(a,None) for a in ea]+[(None,b) for b in eb]
    if rows:
        im=Image.new('L',(1400,60*min(len(rows),24)+10),255);dr=ImageDraw.Draw(im)
        for r,ab in enumerate(rows[:24]):
            for q,(ix,W) in enumerate(zip(ab,(A,B))):
                if ix is None: continue
                p,y,x,g,_=W[ix]; dr.text((q*700+4,60*r+20),f'{"AB"[q]} p{p} y{y}',fill=0); im.paste(Image.fromarray(np.where(g,0,255).astype('uint8')),(q*700+90,60*r+5))
        im.save(z.out+'/mismatch.png'); print('wrote',z.out+'/mismatch.png')
main()
