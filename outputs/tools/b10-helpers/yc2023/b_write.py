import csv
V='/home/claude/vault/work/'
T4='A) True – If the statement agrees with the information | B) False – If the statement contradicts the information | C) Not Given – If there is no information on this'
T5='A) True : if the statement agrees with the information. | B) False : if the statement contradicts the information. | C) Not given : if there is no information on this.'
TC='A) True – If the statement agrees with the information. | B) False – If the statement contradicts the information. | C) Not Given – If there is no information on this.'
tf='three choices printed as True / False / Not Given without letters'; tc='three choices printed I. / II. / III.'
one='any one from (A) and (B)'; W='120 – 150 words'; S='in about 40 – 50 words each'
ad='boxed advertisement printed (its numbers left out)'
R={}
def r(i,mp,q,n='',o='',note=''): 
    assert i not in R; R[i]=(mp,q,n,o,note)
r('2023-143-Q02-i','','10','1',T4,tf+'; 10×1=10 printed at the head')
r('2023-143-Q05B','','5','','',f'{one}; in {W}; {ad}')
r('2023-143-Q06B','','5','','',f'{one}; in {W}; input box ISSUES / SOLUTIONS printed, no numbers in it')
r('2023-143-Q11-a','','4','','',f'any two; {S}; 2×2=4 printed at the head; amount printed in words: three lakh rupees')
r('2023-143-Q11-c','','4','','',f'any two; {S}; 2×2=4 printed at the head')
r('2023-153-Q02-i','','10','1',T5,tf+'; 10 × 1 = 10 printed at the head')
r('2023-153-Q05A','5','5','','',f'any ONE from (a) and (b); in about 120-150 words; {ad}')
r('2023-153-Q11-a','','4','','','any TWO; in about 40-50 words each; 2 × 2 = 4 printed at the head')
r('2023-153-Q11-b','','4','','','any TWO; in about 40-50 words each; 2 × 2 = 4 printed at the head')
r('2023-141-Q01-iv','','10','6',"A) Stress can be relieved by working overtime. | B) Nature can affect man's emotional well-being. | C) Lifestyle cannot be changed permanently. | D) Destruction of the environment is a temporary measure undertaken by man.",'10×1=10 printed at the head')
r('2023-141-Q01-ix','','10','6','','10×1=10 printed at the head')
r('2023-141-Q02-i','','10','1',T4,tf+'; 10×1=10 printed at the head')
r('2023-141-Q02-vii','','10','45 | 60','','10×1=10 printed at the head')
r('2023-141-Q05B','','5','','',f'{one}; in {W}; {ad}')
r('2023-141-Q09B-i','','6','','A) he had got severe food poisoning. | B) he had just been rescued from nearly drowning in the pool. | C) he was frightened when he saw the big man. | D) he had gone for a swim on an empty stomach.','any one of the two extracts; 6×1=6 printed at the head of (B)')
r('2023-141-Q09B-iv','','6','','','any one of the two extracts; 6×1=6 printed at the head of (B); (clue : a phrase)')
r('2023-141-Q10-c','','10','','',f'any five; {S}; 5×2=10 printed at the head')
r('2023-141-Q11-a','','4','','',f'any two; {S}; 2×2=4 printed at the head')
r('2023C-1C2-Q02-i','','10','1 | 25 | 30%',TC,tc+'; 10×1=10 printed at the head')
r('2023C-1C2-Q03B','','5','6 | 8','',f'{one}; in about 50 words; printed as classes 6th – 8th')
r('2023C-1C2-Q04A','','5','','',f'{one}; in about 50 words')
r('2023C-1C2-Q05A','','5','16','',f'{one}; (Word limit {W}); {ad}')
r('2023C-1C3-Q02-i','','10','1 | 25 | 30%',TC,tc+'; 10×1=10 printed at the head')
r('2023C-1C3-Q05A','','5','','',f'{one}; in {W}; {ad}')
r('2023C-1C3-Q11-a','','4','','',f'any two; {S}; 2×2=4 printed at the head')
r('2023C-1C3-Q11-c','','4','','',f'any two; {S}; 2×2=4 printed at the head')
r('2023C-1C1-Q01-iv','','10','3','A) educated | B) creative | C) ignorant | D) boring','10×1=10 printed at the head')
r('2023C-1C1-Q02-i','','10','1 | 25 | 30%',TC,tc+'; 10×1=10 printed at the head')
r('2023C-1C1-Q02-ii','','10','','','10×1=10 printed at the head')
r('2023C-1C1-Q02-iii','','10','','A) In order to gain relief from work pressure. | B) Learn about new people and their language. | C) Buy the latest designs in the market. | D) Undertake journeys that give relaxation, adventure, or knowledge.','10×1=10 printed at the head')
r('2023C-1C1-Q03B','','5','','',f'{one}; in about 50 words')
r('2023C-1C1-Q05A','','5','14','',f'{one}; in {W}; {ad}')
r('2023C-1C1-Q07A-i','','6','','A) deafening silence | B) swaying softly and slowly | C) pitter-patter rain | D) as white as snow','any one of the two extracts; 6×1=6 printed at the head of (A)')
r('2023C-1C1-Q07B-vi','','6','','','any one of the two extracts; 6×1=6 printed beside the last line of extract (B) on page 12; answer asked with one word')
r('2023C-1C1-Q10-b','','10','','',f'any five; {S}; 5×2=10 printed at the head')
r('2023-152-Q02-i','','10','1',T5,tf+'; 10 × 1 = 10 printed at the head')
r('2023-152-Q03B','5','5','','','any ONE; in about 50 words')
r('2023-152-Q05A','5','5','','',f'any ONE from (a) and (b); no word limit printed; {ad}')
r('2023-152-Q05B','5','5','','','any ONE from (a) and (b); no word limit printed; cue box printed, no numbers in it')
r('2023-142-Q02-i','','10','1',T4,tf+'; 10×1=10 printed at the head')
r('2023-142-Q03B','','5','','',f'{one}; in 50 words; classes printed in Roman numerals: X – XII')
r('2023-142-Q04B','','5','','',f'{one}; in 50 words')
r('2023-142-Q05B','','5','59','',f'{one}; in {W}; {ad}; advertisement on page 9, task text on page 10')
r('2023-142-Q06A','','5','','',f"{one}; in {W}; drawn picture of circles and arrows printed, its centre reads 20th February '23 (left out of numbers as a drawn picture)")
r('2023-142-Q06B','','5','','',f'{one}; in about {W}; drawn picture of five joined circles, no numbers in it')
r('2023-151-Q01-i','','10','','A) consumed only Flora classics. | B) were not aware of different forms of coffee. | C) were severely addicted to drinking coffee. | D) considered Coco gold as premium coffee.','10 × 1 = 10 printed at the head')
r('2023-151-Q01-ii','','10','2','','10 × 1 = 10 printed at the head')
r('2023-151-Q02-i','','10','1',T5,tf+'; 10 × 1 = 10 printed at the head')
r('2023-151-Q05A','5','5','','',f'any ONE from (a) and (b); in about 120-150 words; {ad}')
r('2023-151-Q07A-v','','6','','','any ONE; 6 × 1 = 6 printed at the head')
r('2023-151-Q09A-iii','','6','','','any ONE; 6 × 1 = 6 printed at the head')
for x in 'abe': r(f'2023-151-Q10-{x}','','10','','','any FIVE out of six; in about 40-50 words; 5 × 2 = 10 printed at the head')
sk=[x['instance_id'] for x in csv.DictReader(open(V+'YC-2023-B__SKELETON-PART.csv'))]
assert set(sk)==set(R) and len(sk)==54,(set(sk)^set(R),len(sk))
f=V+'YC-2023__VERIFY.csv'; b=open(f,'rb').read(); assert b.endswith(b'\n')
hdr=next(csv.reader(open(f))); ids=[l.split(',')[0] for l in b.decode().split('\n')]
assert hdr==['instance_id','marks_part','q_marks_printed','numbers','options','figure_values','note'] and not set(ids)&set(sk)
nl='\r\n' if b.split(b'\n')[0].endswith(b'\r') else '\n'
with open(f,'a',newline='') as o:
    w=csv.writer(o,lineterminator=nl)
    for i in sk: mp,q,n,op,no=R[i]; w.writerow([i,mp,q,n,op,'',no])
rows=list(csv.DictReader(open(f))); print('rows now',len(rows),'mine',sum(x['instance_id'] in R for x in rows),'bad',sum(None in x or None in x.values() for x in rows))
assert open(f,'rb').read().startswith(b)
