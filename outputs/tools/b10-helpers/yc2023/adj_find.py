import re,subprocess,html
exec(open('/home/claude/scripts/yc2023/adj_paths.py').read().split("for f in fids:")[0])
Z='/home/claude/render/_zipcache/'
def lines(fid,p):
    pth=Z+fid+'.pdf'
    x=subprocess.run(['pdftotext','-bbox-layout','-f',str(p),'-l',str(p),pth,'-'],capture_output=True,text=True).stdout
    W,H=map(float,re.search(r'<page width="([\d.]+)" height="([\d.]+)"',x).groups())
    ws=[(float(a),float(b),float(c),float(d),html.unescape(t)) for a,b,c,d,t in re.findall(r'<word xMin="([\d.-]+)" yMin="([\d.-]+)" xMax="([\d.-]+)" yMax="([\d.-]+)">(.*?)</word>',x)]
    ws.sort(key=lambda w:(w[1]+w[3])/2)
    L=[]
    for w in ws:
        m=(w[1]+w[3])/2
        if L and abs(m-L[-1][0])<4: L[-1][1].append(w)
        else: L.append([m,[w]])
    return W,H,[(m,sorted(l)) for m,l in L]
if __name__=='__main__':
    seen=set()
    for i in ids:
        r=I[i]; 
        if r['paper_id']=='x' : continue
        q=r['q_no']; k=(r['file_id'],q)
        if k in seen or r['q_no'] in('2','8'): continue
        seen.add(k)
        for p in range(int(r['source_page'])-1,int(r['source_page'])+1):
            W,H,L=lines(r['file_id'],p)
            for m,l in L:
                t=' '.join(w[4] for w in l)
                if re.match(r'^'+q+r'\s*\.',t) or re.search(r'\bword(s|\b)',t): print(r['paper_id'],'Q'+q,'p%d'%p,'y%.3f'%(m/H),t[:130])
