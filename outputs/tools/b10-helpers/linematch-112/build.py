import csv,subprocess,os,re
V='/home/claude/vault'; P='2023-112'; O='2023-111'; F='FL-891d6372c6'
R='/home/claude/render/2023-112/REPEATS.csv'
def rd(p): return list(csv.DictReader(open(p,newline='')))
def hd(t): return next(csv.reader(open(f'{V}/l1/{t}.csv',newline='')))
org=[x for x in rd(f'{V}/l1/INSTANCES.csv') if x['paper_id']==O]; od={x['instance_id']:x for x in org}
# ---------- pages of this paper, from the bands
pg={}
def s(ids,p):
    for i in ids.split(): pg[f'{P}-{i}']=p
s('Q01-i Q01-ii Q01-iii Q01-iv',3); s('Q01-v Q01-vi Q01-vii Q01-viii Q01-ix Q01-x',4)
s('Q02-i Q02-ii',6); s('Q02-iii Q02-iv Q02-v Q02-v-VI Q02-vi',7); s('Q02-vii Q02-viii Q02-ix Q02-x',8)
s('Q07A-i',11); s('Q07A-ii Q07A-iii Q07A-iv Q07A-v Q07A-vi',12); s('Q07B-i Q07B-iii Q07B-iv',13); s('Q07B-v Q07B-vi',14)
s('Q08A-i Q08A-ii',14); s('Q08A-iii Q08A-iv Q08B-i Q08B-ii Q08B-iii Q08B-iv',15)
s('Q09A-i Q09A-ii Q09A-iii',16); s('Q09A-iv Q09A-v Q09A-vi Q09B-i Q09B-ii Q09B-iii',17); s('Q09B-iv Q09B-v Q09B-vi',18)
s('Q10-a Q10-b Q10-c Q10-d Q10-e Q10-f',18); s('Q12A Q12B Q13A Q13B',19)
moved={f'{P}-Q12A':f'{O}-Q13A',f'{P}-Q12B':f'{O}-Q13B',f'{P}-Q13A':f'{O}-Q12B',f'{P}-Q13B':f'{O}-Q12A'}
src={k:moved.get(k,k.replace(P,O)) for k in pg}
assert all(v in od for v in src.values()) and len(set(src.values()))==len(src)==62
def split(iid):
    m=re.match(r'^2023-112-Q(\d\d)([AB]?)(?:-(.+))?$',iid); q,sd,pt=m.groups(); return str(int(q)),sd,(pt or '').replace('-VI','')
cols=list(csv.DictReader(open(R)).fieldnames)
add={'Q02-v':'pie chart and Table I compared with the origin on 400 and 260 dpi crops: same sectors, names and rows',
}
rows=[]
for k,p in pg.items():
    q,sd,pt=split(k); o=od[src[k]]
    rows.append(dict(status='confirmed',sib_id=k,origin_row=src[k],rel_to=src[k],q_no=q,side=sd,part=pt,section=o['section'],
      choice_pair_id=f'OR-{P}-Q{int(q):02d}' if sd else '',case_id=f'CS-{P}-Q{int(q):02d}{sd}' if o['case_id'] else '',source_page=p,q_page=p,
      fig_pages='5;6' if k.endswith('Q02-v') else '',extra_pages='figure_page=5' if k.endswith('Q02-v') else '',note_add=''))
csv.DictWriter(open(R,'w',newline=''),cols).writeheader()
with open(R,'a',newline='') as f: csv.DictWriter(f,cols).writerows(rows)
# ---------- new rows
H=hd('INSTANCES'); base=od[f'{O}-Q03A']
new=[]
def row(iid,**k):
    q,sd,pt=split(iid); r={h:'' for h in H}
    r.update(instance_id=iid,paper_id=P,file_id=F,year=base['year'],exam=base['exam'],paper_code='1/1/2',q_no=q,side=sd,part=pt,
      section='B' if int(q)<7 else 'C',choice_pair_id=f'OR-{P}-Q{int(q):02d}' if sd else '',has_figure='n',wants_figure='n',wants_graph='n',
      read_from='image',rel='origin',syllabus_status='IN',batch='10'); r.update(k); new.append(r)
L='Attempt any one from (A) and (B) given below : '
row(f'{P}-Q03A',q_marks_printed='5',chapter='03',topic_id='T-03-01',q_type='NTC',command_verb='draft a notice',source_page='8',extra='words=50',unknown='notice',
 givens='writer: Raina/Rahul, President of R.W.A.; place: Ajay Complex, Bhopal; context: many residents have undertaken the responsibility of feeding the street dogs in the Complex; purpose: to fix feeding spots and timings to avoid inconvenience to other residents',
 stem=L+'Many residents of Ajay Complex, Bhopal have undertaken the responsibility of feeding the street dogs in the Complex. As Raina/Rahul, President of R.W.A., draft a notice in 50 words to fix feeding spots and timings to avoid inconvenience to other residents.',
 note="resembles 2023-111-Q03B: same format (a notice from a residents' association) but another writer, place and matter (feeding spots and timings for street dogs, where 2023-111 has no water supply for two days); header prints '5' (italic; 400 dpi crop) and no mark is printed beside side (A) or side (B), so marks_part is blank on both; 'one' printed in bold italics; 'OR' printed between the sides; the word limit is printed inside each side ('in 50 words', no 'about'), not in the header; no date, spot or timing printed; Section B heading prints '(20 marks)'")
row(f'{P}-Q03B',q_marks_printed='5',chapter='03',topic_id='T-03-01',q_type='NTC',command_verb='Draft a notice',source_page='8',extra='words=50',unknown='notice',
 givens='writer: Nishi/Nishant, Academic Incharge; event: a five-week certified module on Graphic Design introduced by the school during the summer vacation; readers: interested students; purpose: asking them to register for the same latest by 20th April; mention relevant details like fee, timing and course coverage',
 stem='Your school is introducing a five-week certified module on Graphic Design during the summer vacation. Draft a notice in 50 words asking interested students to register for the same latest by 20th April. Mention relevant details like fee, timing and course coverage. You are Nishi/Nishant, Academic Incharge.',
 note="new question; same format (a notice) as 2023-111-Q03A and -Q03B, but a school notice asking students to register for a module; no mark printed beside side (B); '20th' printed with a superscript 'th' (400 dpi crop); 'Incharge' printed as one word; no school name, fee or timing printed")
row(f'{P}-Q04A',q_marks_printed='5',chapter='04',topic_id='T-04-03',q_type='RPL',command_verb='Draft a formal letter of reply',source_page='9',extra='words=50',unknown='formal letter of reply accepting the invitation',
 givens='writer: Kavita/Karan Sharma; to: Priti Public School; event: the Inter-School Debate Competition on 28th February organised by Priti Public School; accepting the invitation to be the Guest of Honour; mention day, date, time and venue',
 stem=L+'You are Kavita/Karan Sharma. Draft a formal letter of reply in 50 words, accepting the invitation to be the Guest of Honour on 28th February at the Inter-School Debate Competition being organised by Priti Public School. Mention day, date, time and venue.',
 note="resembles 2023-111-Q04B: same format (a formal letter of reply about an invitation for 28th February) but accepting, as Guest of Honour at an Inter-School Debate Competition of Priti Public School, where 2023-111 declines a dinner at Army Parade Grounds; the reply is side (A) here and the invitation side (B), the other way round from 2023-111; header prints '5' (italic); no mark printed beside either side; the word limit is printed inside each side ('in 50 words', no 'about', where 2023-111 prints 'in about 50 words'); '28th' printed with a superscript 'th' (400 dpi crop); no year, day, time or venue printed")
row(f'{P}-Q04B',q_marks_printed='5',chapter='04',topic_id='T-04-01',q_type='INV',command_verb='draft a formal invitation',source_page='9',extra='words=50',unknown='formal invitation',
 givens='writer: Naina/Niraj Gupta, Principal of Harmony Public School; to: parents; event: an orientation workshop on Effective Parenting by Dr. S.K. Hridhay; mention day, date, time and venue',
 stem='As the (sic) Naina/Niraj Gupta, Principal of Harmony Public School, draft a formal invitation to parents in 50 words, inviting them to attend an orientation workshop on Effective Parenting by Dr. S.K. Hridhay. Mention day, date, time and venue.',
 note="resembles 2023-111-Q04A: same format (a school's formal invitation) but from a Principal to parents for an orientation workshop, where 2023-111 invites the school's Chairman to inaugurate a Diwali Mela; (sic): 'As the Naina/Niraj Gupta' printed with a stray 'the' (400 dpi crop), as 2023-111-Q03B prints 'You are the Anuj/Anu'; no mark printed beside side (B); a wide gap printed between 'orientation' and 'workshop' with no word missing (400 dpi crop); no day, date, time or venue printed")
row(f'{P}-Q05A',q_marks_printed='5',chapter='05',topic_id='T-05-02',q_type='EDT',command_verb='Write a letter ... to the editor of a national daily',source_page='9',extra='words=120-150',unknown='letter to the editor',
 givens='writer: Hamida/Hamid; to: the editor of a national daily; subject: the increase in the number of incidents taking place on poorly lit roads in the city, with views and solutions; cues (BE SAFE): poorly lit roads, do not travel alone at night, be alert of your surroundings, road accidents – hit and run incidents, petty crimes — snatching valuables at knife point',
 stem=L+'You are concerned at the increase in the number of incidents taking place on poorly lit roads in your city. Write a letter in 120 – 150 words to the editor of a national daily expressing your views and suggesting solutions. You are Hamida/Hamid. You may use the cues given below. BE SAFE : (i) Poorly lit roads; (ii) Do not travel alone at night; (iii) Be alert of your surroundings; (iv) Road accidents – hit and run incidents; (v) Petty crimes — snatching valuables at knife point',
 note="resembles 2023-111-Q05A: same format (a letter to the editor of a national daily from a cue box) but on incidents on poorly lit roads, where 2023-111 has misleading advertisements; header prints '5' (italic); no mark printed beside either side; the word limit is printed inside each side ('in 120 – 150 words'); cue box printed below the task, headed 'BE SAFE' with five bullets, written (i)-(v) in printed order; 'alert of' kept as printed; a short dash in (iv) and a long one in (v) (400 dpi crop); a box the task calls 'cues', so no figure; no address of the writer printed")
row(f'{P}-Q05B',q_marks_printed='5',chapter='05',topic_id='T-05-01',q_type='JOB',command_verb='Write a letter of application ... along with your biodata',has_figure='y',source_page='10',extra='words=120-150; figure_page=10',unknown='job application with bio-data',
 givens='writer: Anita/Andrew of B-15, M.G. Road, Jammu; source: an advertisement in the local newspaper (printed, F-2023-112-03); post: Accounts Officer; to: the Managing Director, World Solutions, Galaxy Building, Geetanjali Enclave, New Delhi (from the advertisement); with the biodata',
 stem='You are Anita/Andrew of B-15, M.G. Road, Jammu. You read the advertisement for an Accounts Officer in the local newspaper and wish to apply for the same. Write a letter of application in 120 – 150 words along with your biodata.',
 note="resembles 2023-111-Q05B: same format (job application with biodata from a printed advertisement) but another writer, post and firm (Accounts Officer, World Solutions, where 2023-111 has Marketing Executive, India Book House); no mark printed beside side (B); printed on page 10 after the 'OR' at the foot of page 9; 'biodata' printed as one word; advertisement printed below the task in a box (F-2023-112-03, page 10 of the PDF), which prints the address to apply to but no date or deadline; the newspaper is not named")
row(f'{P}-Q06A',q_marks_printed='5',chapter='06',topic_id='T-06-02',q_type='RPT',command_verb='Write a report',source_page='10',extra='words=120-150',unknown='report',
 givens='writer: Mira/Mohan of Rose Public School, Vadodara, student correspondent of the school magazine; for: the school magazine; event: the Annual Day recently celebrated by the school; mention day, date, time and venue; cues (Programme): welcome address; speech by Chief Guest; cultural programme; award ceremony; honouring scholastic students; felicitation of teachers who have completed 25 years of service; vote of thanks',
 stem=L+'You are Mira/Mohan of Rose Public School, Vadodara. Your school recently celebrated its Annual Day. You were asked to cover this event as a student correspondent of the school magazine. Write a report in 120 – 150 words. Support your ideas with outline cues given below. Mention day, date, time and venue. Programme : Welcome address; Speech by Chief Guest; Cultural Programme; Award ceremony; Honouring Scholastic Students. Felicitation of Teachers who have completed 25 years of service; Vote of thanks',
 note="resembles 2023-111-Q06A: same format (a school magazine report on a school event from a programme box) but another writer and event (the Annual Day of Rose Public School, already held, where 2023-111 has a National Integration Day assembly still to come); header prints '5' (italic); no mark printed beside either side; the word limit is printed inside each side ('in 120 – 150 words'); cue box headed 'Programme' (bold) with six entries on their own lines and no bullets or numbers, written in printed order with semicolons; the fifth entry holds two sentences, 'Honouring Scholastic Students. Felicitation of Teachers ...' (400 dpi crop); a box the task calls 'cues', so no figure; no day, date, time or venue printed")
row(f'{P}-Q06B',q_marks_printed='5',chapter='06',topic_id='T-06-01',q_type='ART',command_verb='write an article',source_page='11',extra='words=120-150',unknown='article',
 givens='writer: Rita/Rahul, a student studying in Class 12; subject: the importance of making informed choices (which course to pursue after school); context: attended a career fair and interacted with professionals from various fields and admission officers from different institutions; cues: different courses, eligibility, admission procedures, aptitude testing, education loans, further prospects',
 stem='As a student studying in Class 12, you are confused about which course to pursue after school. To gain clarity you attended a career fair in which you interacted with professionals from various fields and admission officers from different institutions. Based on your experience, write an article in 120 – 150 words on the importance of making informed choices. You are Rita/Rahul. Support your ideas with the cues given below : (i) Different courses; (ii) Eligibility; (iii) Admission procedures; (iv) Aptitude testing; (v) Education loans; (vi) Further prospects',
 note="resembles 2023-111-Q06B: same format (an article from a cue box) but on making informed choices after a career fair, where 2023-111 has pollution after an awareness drive; no mark printed beside side (B); printed on page 11 after the 'OR' at the foot of page 10; the word limit prints no 'about' here, where 2023-111 prints 'in about 120 – 150 words'; cue box with no heading and six bullets, written (i)-(vi) in printed order; neither a title nor a place of publication printed for the article")
o=od[f'{O}-Q07B-ii']; k={h:o[h] for h in H if h in('q_marks_printed','chapter','topic_id','q_type','command_verb','options','extra')}
row(f'{P}-Q07B-ii',case_id=f'CS-{P}-Q07B',source_page='13',**k,
 stem='The poet appeals to the people that they should I. keep quiet; II. not move; III. celebrate festivals; IV. not hibernate. Choose the most appropriate option :',
 note="resembles 2023-111-Q07B-ii: the same words, items and options, but the four items are printed with no full stop here ('keep quiet', 'not move', 'celebrate festivals', 'not hibernate'), where 2023-111 prints one after each (400 dpi crop, and both papers' bands), so a full row; statement-type MCQ: four items labelled I. to IV. in one column, then the options in one column")
h11="header 'Answer any two of the following in about 40 – 50 words each :' and '2×2=4' (400 dpi crop), three parts printed (a)-(c); no mark printed beside any part; 'two' printed in bold italics; "
e11='printed_split=2x2; words=about 40-50; chapter_from=content'
row(f'{P}-Q11-a',q_marks_printed='4',chapter='21',topic_id='T-21-02',q_type='SAQ',command_verb='Did ... manage to; Why / Why not',source_page='19',extra=e11,
 stem='Did the Tiger King manage to kill the hundredth tiger ? Why / Why not ?',
 note="resembles 2023-111-Q11-a: the same text and character but asks whether he killed the hundredth tiger, where 2023-111 asks how the infant surprised the astrologer; "+h11+"two linked questions in one part; no title printed: 'Tiger King' is printed as the character of The Tiger King (chapter 21)")
row(f'{P}-Q11-b',q_marks_printed='4',chapter='20',topic_id='T-20-02',q_type='SAQ',command_verb='Why did ... buy',source_page='19',extra=e11,
 stem='Why did Charley buy old-style currency ?',
 note="resembles 2023-111-Q11-c: the same text but asks why Charley bought old-style currency, where 2023-111 asks what he found among his first day covers; "+h11+"'old-style' printed with a hyphen; no title printed: Charley belongs to The Third Level (chapter 20)")
row(f'{P}-Q11-c',q_marks_printed='4',chapter='24',topic_id='T-24-02',q_type='SAQ',command_verb='Why does ... enter',source_page='19',extra=e11,
 stem="Why does Derry enter Mr. Lamb's garden ?",
 note="resembles 2023-111-Q11-b: the same text but asks why the boy enters the garden, where 2023-111 asks how Mr. Lamb puts him at ease; 'Derry' printed here (400 dpi crop), where 2023-111-Q11-b prints 'Derek' (sic); "+h11+"no title printed: Derry and Mr. Lamb belong to On the Face of It (chapter 24); the text layer drops 'Mr. Lamb's garden ?'")
W=f'{V}/work/{P}__'
def wr(t,rs):
    h=hd(t)
    with open(W+t+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,h); w.writeheader(); w.writerows(rs)
for t in('INSTANCES','CASES','FIGURES','BLUEPRINTS'):
    if os.path.exists(W+t+'.csv'): os.remove(W+t+'.csv')
wr('INSTANCES',new)
fh=hd('FIGURES'); fg={h:'' for h in fh}
fg.update(figure_id=f'F-{P}-03',instance_id=f'{P}-Q05B',fig_type='advertisement',printed_or_demanded='printed',values='Minimum 2 years',source_page='10',from_image='y',batch='10',
 description="Boxed job advertisement printed below the task (input for the job application), text only, no logo, sans-serif, left-aligned, no bullets. Words as printed, one line each: World Solutions Delhi – Requires Accounts Officer / Qualification – B.Com. / Experience – Minimum 2 years / Job Requirement – Maintaining books of accounts, preparation of Balance Sheets / Knowledge of basic computer skills / Apply to : / Managing Director / World Solutions / Galaxy Building / Geetanjali Enclave / New Delhi. No date or deadline.")
wr('FIGURES',[fg])
b=[x for x in rd(f'{V}/l1/BLUEPRINTS.csv') if x['paper_id']==O][0]; b=dict(b,paper_id=P); wr('BLUEPRINTS',[b])
print(len(new),'new',len(rows),'shuffles')
