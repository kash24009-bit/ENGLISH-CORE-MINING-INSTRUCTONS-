import csv,os,re
exec(open('/home/claude/render/2023-112/tools/build.py').read().split('# ---------- new rows')[0].split("cols=list")[0])
W=f'{V}/work/{P}__'
I=rd(W+'INSTANCES.csv'); n=0; diff=[]
KEEP={'instance_id','paper_id','file_id','paper_code','q_no','side','part','choice_pair_id','case_id','source_page','rel','rel_to','batch','note'}
notes={
'Q01-i':"p1 image: boxed 'Series FH1EG/1', 'SET~2', 'Q.P. Code 1/1/2', footer '1/1/2 1 P.T.O.'; born-digital with a text layer that has no quotation mark, apostrophe, dash or multiplication sign and drops words and whole lines (most of 2023-112-Q01-iii, -Q01-iv, -Q10-c, -Q10-e, -Q10-f, -Q12A, -Q12B, -Q13A), so every word is read on the 180 dpi bands, every repeated line also matched by script against the 2023-111 line images, and every number checked against the text layer (dual-read); calibration 12/12 at 400 dpi; the paper's first MCQ row: options printed (a)-(d), in one column; '10×1=10' printed once beside the lead-in (400 dpi crop) and no mark beside any part, so marks_part is blank",
'Q01-ii':"(sic): 'parents'' printed with a stray apostrophe here too (400 dpi crop)",
'Q01-iv':"two options fit here too: paragraph 1 prints both 'a disgrace and a dishonour'",
'Q02-i':"three options printed I., II. and III., written A) to C) in printed order",
'Q02-v':"pie chart on page 5 (400 dpi crop) and Table I on page 6 read and equal to 2023-111's: F-2023-112-01 and F-2023-112-02",
'Q02-v-VI':"visually-impaired alternative printed below 'OR' under the bold italic heading 'For the Visually Impaired Candidates only in lieu of Q.No. 2(v) :' (400 dpi crop); 'the given table' is Table I (F-2023-112-02, page 6); every option digit read on a 400 dpi crop",
'Q02-x':"45% and 55% read on a 400 dpi crop; paragraph 1 prints urban 55% and rural 45%",
'Q07A-i':"options printed in one column here (two columns in 2023-111); '6×1=6' printed beside the lead-in of each side and none beside any sub-part",
'Q08A-i':"'4×1=4' printed beside the lead-in of each side and none beside any sub-part",
'Q09B-iii':"'interstices' printed underlined here too",'Q09B-v':"'proceeding' printed underlined here too",
'Q10-a':"header 'Answer any five of the following in about 40 – 50 words each :' and '5×2=10' (400 dpi crop); no mark printed beside any part",
'Q10-d':"(sic): 'Williamson' printed here too (400 dpi crop)",
'Q12A':"printed as Q12(a) here, Q13(a) in 2023-111; header prints '5' and no mark beside either side; the text layer keeps only part of the question",
'Q12B':"printed as Q12(b) here, Q13(b) in 2023-111",
'Q13A':"printed as Q13(a) here, Q12(b) in 2023-111; question header 'Answer any one of the following in about 120 – 150 words :' printed above this side here, the stem kept as in 2023-111-Q12B",
'Q13B':"printed as Q13(b) here, Q12(a) in 2023-111; the question header stands above side (a) here, the stem kept as in 2023-111-Q12A with the header's words",
}
for r in I:
    k=r['instance_id']
    if r['rel']!='shuffle': continue
    o=od[src[k]]; q,sd,pt=split(k)
    for h in r:
        if h in KEEP: continue
        if r[h]!=o[h]: diff.append((k,h,r[h][:60],o[h][:60])); r[h]=o[h]
    want=dict(paper_id=P,file_id=F,paper_code='1/1/2',q_no=q,side=sd,part=pt,choice_pair_id=f'OR-{P}-Q{int(q):02d}' if sd else '',
      case_id=f'CS-{P}-Q{int(q):02d}{sd}' if o['case_id'] else '',source_page=str(pg[k]),rel='shuffle',rel_to=src[k],batch='10')
    for h,v in want.items():
        if r[h]!=v: diff.append((k,h,r[h],v)); r[h]=v
    t=notes.get(k.replace(P+'-',''))
    r['note']=f"shuffle of {src[k]}, text and numbers identical on the page image (sibling worksheet; confirmed on the band)"+('; '+t if t else '')
assert not [k for k in notes if f'{P}-{k}' not in pg]
order={'2023-112-'+x:i for i,x in enumerate(
 [f'Q01-{p}' for p in 'i ii iii iv v vi vii viii ix x'.split()]+[f'Q02-{p}' for p in 'i ii iii iv v v-VI vi vii viii ix x'.split()]+
 [f'Q0{q}{s}' for q in '3456' for s in 'AB']+[f'Q07{s}-{p}' for s in 'AB' for p in 'i ii iii iv v vi'.split()]+[f'Q08{s}-{p}' for s in 'AB' for p in 'i ii iii iv'.split()]+
 [f'Q09{s}-{p}' for s in 'AB' for p in 'i ii iii iv v vi'.split()]+[f'Q10-{p}' for p in 'abcdef']+[f'Q11-{p}' for p in 'abc']+['Q12A','Q12B','Q13A','Q13B'])}
I.sort(key=lambda r:order[r['instance_id']])
def wr(t,rs):
    h=next(csv.reader(open(f'{V}/l1/{t}.csv',newline='')))
    with open(W+t+'.csv','w',newline='') as f: w=csv.DictWriter(f,h); w.writeheader(); w.writerows(rs)
wr('INSTANCES',I)
# cases: origin rows with this paper's ids and page ranges
CP={'Q01':'2-4','Q02':'4-8','Q07A':'11-12','Q07B':'12-14','Q08A':'14-15','Q08B':'15','Q09A':'16-17','Q09B':'17-18'}
C0=rd(W+'CASES.csv'); C=[]
for x in rd(f'{V}/l1/CASES.csv'):
    if x['paper_id']!=O: continue
    s=x['case_id'].split('-')[-1]; y={a:b.replace(O,P) for a,b in x.items()}; y['source_page']=CP[s]; y['batch']='10'; C.append(y)
old={x['case_id']:x for x in C0}
for y in C:
    z=old.get(y['case_id'])
    if not z: diff.append(('case',y['case_id'],'missing in tool output',''))
    else:
        for h in y:
            if y[h]!=z[h]: diff.append(('case',y['case_id'],h+':'+z[h][:50],y[h][:50]))
wr('CASES',C)
FG=rd(W+'FIGURES.csv'); fo={x['figure_id']:x for x in rd(f'{V}/l1/FIGURES.csv')}
FP={'01':'5','02':'6'}; out=[x for x in FG if x['figure_id']==f'F-{P}-03']
for s,p in FP.items():
    y={a:b.replace(O,P) for a,b in fo[f'F-{O}-{s}'].items()}; y['source_page']=p; y['batch']='10'
    z=[x for x in FG if x['figure_id']==f'F-{P}-{s}' ]
    if z:
        for h in y:
            if y[h]!=z[0][h]: diff.append(('fig',s,h+':'+z[0][h][:70],y[h][:70]))
    else: diff.append(('fig',s,'missing',''))
    out.append(y)
wr('FIGURES',sorted(out,key=lambda x:x['figure_id']))
if os.path.exists(W+'FORMULAE.csv') and len(rd(W+'FORMULAE.csv'))==0: os.remove(W+'FORMULAE.csv')
for d in diff: print(d)
print(len(I),'rows',sum(r['rel']=='shuffle' for r in I),'shuffle',sum(r['rel']=='origin' for r in I),'new')
