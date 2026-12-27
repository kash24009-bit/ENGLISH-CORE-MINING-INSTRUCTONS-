import csv,os,re
V='/home/claude/vault/';O='/home/claude/render/YC-2023/'
D=list(csv.DictReader(open(V+'work/YC-2023__DIFF.csv')))
I={r['instance_id']:r for r in csv.DictReader(open(V+'l1/INSTANCES.csv'))}
R={r['award_id']:r for r in csv.DictReader(open(V+'l1/STEP-AWARDS.csv'))}
# read from the crops (image), one per row
T={1:'formal letter in 50 words expressing',2:'renowned daily in 120-150 words on',3:'letter of application in 120-150 words along with',4:'Draft an article in 120-150 words to be published',
5:'bio-data in 120 – 150 words applying for',6:'Write an article in 120 – 150 words on the',7:'the biodata in 120 – 150 words to the Personnel Manager',8:'write an article in about 120 – 150 words to be published',
9:'Answer any one of the following in about 120 – 150 words :',10:'formal printed invitation in 50 words to be sent',11:'Write a formal letter in 50 words to the Principal',12:'Draft a notice in 50 words about the postponement',
13:'Draft a letter in 50 words, stating',14:'Write a letter of application in 120 – 150 words along with',15:'write a report on the event in 120 – 150 words to be published',16:"write an article in 120 – 150 words on 'Education",
18:'detailed biodata in 120 – 150 words in response',19:'Write a letter in 120 – 150 words to the editor',20:'Write a report on the event in 120 – 150 words based on',21:'Write an article in 120 – 150 words to be published',
22:'Answer any one of the following in about 120 – 150 words :',23:'Write a letter of application in 120 – 150 words along with',24:'position advertised in about 120-150 words',25:'along with your bio-data in 120 – 150 words to the Director',
26:'Draft a notice in about 50 words informing',27:'Write a reply in about 50 words expressing',28:'(Word limit 120 – 150 words)',29:'Write an application in 120 – 150 words with bio-data',30:'Draft a notice in about 50 words giving',
31:'Write an application in 120 – 150 words along with',32:'Write a letter in 120 – 150 words to the editor',33:'Write a letter of application in 120 – 150 words along with',34:'Draft a notice in 50 words for the school',
35:'informal invitation letter in 50 words to your',36:'letter of application in 120 – 150 words with detailed',37:"'The Times of India' in 120 – 150 words explaining",38:'Write a report on the festival in 120 – 150 words to be published',
39:'draft a notice in about 50 words informing',40:'Draft a notice in 50 words for your school',41:'formal letter of acceptance in 50 words',42:'letter of application in 120 – 150 words to Anil Vij',43:'covering this event in 120 – 150 words for your school',
44:'Write an article in about 120 – 150 words highlighting',45:"'Navbharat Times' in 120 – 150 words expressing",46:'your resume in 120 – 150 words to the Personnel Manager',47:'bio-data in about 120-150 words to The Manager'}
q=lambda s:s.replace('’',"'").replace('‘',"'")
out=[];bad=[]
for n,d in enumerate(D,1):
    i=d['instance_id'];r=I[i];p=int(r['source_page']);c=O+f'adj-{n}/p{p}.png'
    if d['field']=='numbers':
        t=T[n];lim=re.search(r'(about )?(120\s*[-–]\s*150|50)(?= words)',t);want=(lim.group(1) or '')+re.sub(r'\s*–\s*','-',lim.group(2))
        w=re.search(r'words=([^;]*)',r['extra']).group(1).strip();stem_ok=q(t) in q(r['stem']);only=len(re.findall(r'\bwords\b',r['stem']))
        if w!=want or not stem_ok or not os.path.exists(c): bad.append((n,i,t,w,want,stem_ok))
        if n in(9,22): h="printed in the question's own heading, which both sides share"
        elif n==39: h="printed in side (b)'s own text; the heading of Q3 prints the same limit, 'in about 50 words'"
        else: h="printed in the side's own text; the question heading prints no limit"
        hp=[f for f in sorted(os.listdir(O+f'adj-{n}')) if f.startswith('heading')]
        note=f"p{p} prints '{t}' ({h}{'; heading crop '+hp[0]+' in the same folder' if hp and n not in(9,22) else ''}); the stem prints the same phrase and extra has words={w}, which agree with the page ('about' {'printed and kept' if 'about ' in want else 'not printed, none stored'}); the difference is only the printed word limit, which the vault keeps in the stem and in words= (card B-ENG 5, CONVENTIONS B00) and the checker's brief leaves out"
        out.append([i,d['field'],'extractor_right',d['part_value'],c,note]);continue
    if n==17:
        c=O+'adj-17/p6-table.png';fv=d['part_value'];note="1, 2, 4 and 7 are printed on p6: they are row numbers of the boxed 'TABLE I. REASONS FOR BOOM IN EDTECH', rows '1.' to '8.', which the vault keeps as F-2023-131-02 on this row, values 'rows numbered 1, 2, 3, 4, 5, 6, 7, 8' (the checker read the graph alone); the graph F-2023-131-01 (crop p6-graph.png in the same folder) prints 10 to 80 in tens on its axis and Grade 3 – 5, 6 – 8, 9 – 12 in its key, as stored, and no value on any bar; 400 is printed in neither: it is the compare reading the words '400 dpi crops' in the figure's description (and 0 the words 'no 0 printed'), and no values field holds it"
    elif n==48:
        c=O+'adj-48/p16.png';s=R['SA-2023-131-Q08A-i-01'];fv=s['step_text'].split(' (question row')[0];note="the 1/3/1 scheme p16 prints an open answer with no option letter: 'Dr. Sadao’s arrest / the authorities coming to know about the presence of POW in their house / of the servants having informed about the presence of the POW', mark 1; the vault's key line holds these words and marks 1, as the checker reads them; the 'A' is the compare taking the side label '(A)' from the cited question row 'Attempt any one of the two extracts (A) and (B)' (p15, crop p15.png in the same folder); the paper's part (i) is a blank to fill, with no options (crop p14-paper.png)"
        assert q("Dr. Sadao's arrest / the authorities coming to know about the presence of POW in their house / of the servants having informed about the presence of the POW")==q(fv) and s['marks']=='1'
    else:
        pre='SA-'+i+'-';m=[R[f'{pre}{k:02d}']['marks'] or '?' for k in range(1,7)];assert ' | '.join(m)==d['part_value']
        c=O+('adj-49/p20.png' if n==49 else 'adj-50/p21.png');fv=d['part_value']
        note=("p20 prints 'CONTENT – 3 EXPRESSION – 2 (fluency – 1 + accuracy – 1)' for Q.13 and one '5' beside the answer, seven dashed points with no mark of their own, '(any other relevant point)' and '(any three)'" if n==49 else "p20 prints 'CONTENT – 3 EXPRESSION – 2 (fluency – 1 + accuracy – 1)' for Q.13 (crop p20.png in the same folder) and p21 one '5' beside the answer, five dashed points with no mark of their own, '(any three)' and '(any other suitable point)'")+"; the vault's three point lines carry blank marks (the '?') and its three component lines 3, 1 and 1, which are the checker's marks and add up to the printed 5: the documented convention of card B-ENG 11 and CONVENTIONS 'Marks distribution, 2023 board schemes'"
    out.append([i,d['field'],'extractor_right',fv,c,note])
print('bad',bad,'rows',len(out),'missing crops',[r[4] for r in out if not os.path.exists(r[4])])
if not bad and len(out)==len(D)==50:
    fn=V+'work/YC-2023__ADJUDICATE.csv';assert not os.path.exists(fn)
    with open(fn,'w',newline='') as f: w=csv.writer(f);w.writerow('instance_id,field,decision,final_value,crop,note'.split(','));w.writerows(out)
    B=list(csv.DictReader(open(fn)));print(len(B),{b['decision'] for b in B},[(b['instance_id'],b['field']) for b in B]==[(d['instance_id'],d['field']) for d in D])
for i in ['2023-122-Q05B','2023-123-Q05A','2023-152-Q05A','2023-152-Q05B']: print(i,'words=' in I[i]['extra'],bool(re.search(r'\d+ words|word limit',I[i]['stem'],re.I)))
