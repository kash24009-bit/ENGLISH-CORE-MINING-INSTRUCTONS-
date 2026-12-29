import csv,subprocess,os,re
V='/home/claude/vault'; P='2023-113'; O='2023-111'; F='FL-ca0d1735e0'; CODE='1/1/3'
R=f'/home/claude/render/{P}/REPEATS.csv'
def rd(p): return list(csv.DictReader(open(p,newline='')))
def hd(t): return next(csv.reader(open(f'{V}/l1/{t}.csv',newline='')))
org=[x for x in rd(f'{V}/l1/INSTANCES.csv') if x['paper_id']==O]; od={x['instance_id']:x for x in org}
# ---------- pages of this paper, from the bands
pg={}
def s(ids,p):
    for i in ids.split(): pg[f'{P}-{i}']=p
s('Q01-i Q01-ii Q01-iii Q01-iv',3); s('Q01-v Q01-vi Q01-vii Q01-viii Q01-ix Q01-x',4)
s('Q02-i Q02-ii',6); s('Q02-iii Q02-iv Q02-v Q02-v-VI Q02-vi',7); s('Q02-vii Q02-viii Q02-ix Q02-x',8)
s('Q07A-i Q07A-ii Q07A-iii Q07A-iv Q07A-v Q07A-vi',12); s('Q07B-i Q07B-iii',13); s('Q07B-iv Q07B-v Q07B-vi',14)
s('Q08A-i',14); s('Q08A-ii Q08A-iii Q08A-iv Q08B-i',15); s('Q08B-ii Q08B-iii Q08B-iv',16)
s('Q09A-i',16); s('Q09A-ii Q09A-iii Q09A-iv Q09A-v Q09A-vi',17); s('Q09B-i Q09B-ii Q09B-iii Q09B-iv Q09B-v Q09B-vi',18)
s('Q10-a Q10-b Q10-c Q10-d Q10-e Q10-f',19); s('Q12A Q12B Q13B',19)
moved={f'{P}-Q12A':f'{O}-Q13A',f'{P}-Q12B':f'{O}-Q13B',f'{P}-Q13B':f'{O}-Q12A'}
src={k:moved.get(k,k.replace(P,O)) for k in pg}
assert all(v in od for v in src.values()) and len(set(src.values()))==len(src)==61
def split(iid):
    m=re.match(r'^2023-113-Q(\d\d)([AB]?)(?:-(.+))?$',iid); q,sd,pt=m.groups(); return str(int(q)),sd,(pt or '').replace('-VI','')
# ---------- shuffle list (REPEATS.csv)
def write_repeats():
    cols=list(csv.DictReader(open(R)).fieldnames); rows=[]
    for k,p in pg.items():
        q,sd,pt=split(k); o=od[src[k]]
        rows.append(dict(status='confirmed',sib_id=k,origin_row=src[k],rel_to=src[k],q_no=q,side=sd,part=pt,section=o['section'],
          choice_pair_id=f'OR-{P}-Q{int(q):02d}' if sd else '',case_id=f'CS-{P}-Q{int(q):02d}{sd}' if o['case_id'] else '',source_page=p,q_page=p,
          fig_pages='5;6' if k.endswith('Q02-v') else '',extra_pages='figure_page=5' if k.endswith('Q02-v') else '',note_add=''))
    with open(R,'w',newline='') as f: w=csv.DictWriter(f,cols); w.writeheader(); w.writerows(rows)
    return len(rows)
# ---------- new rows
H=hd('INSTANCES'); base=od[f'{O}-Q03A']; new=[]
def row(iid,**k):
    q,sd,pt=split(iid); r={h:'' for h in H}
    r.update(instance_id=iid,paper_id=P,file_id=F,year=base['year'],exam=base['exam'],paper_code=CODE,q_no=q,side=sd,part=pt,
      section='B' if int(q)<7 else 'C',choice_pair_id=f'OR-{P}-Q{int(q):02d}' if sd else '',has_figure='n',wants_figure='n',wants_graph='n',
      read_from='image',rel='origin',syllabus_status='IN',batch='10'); r.update(k); assert set(r)==set(H); new.append(r)
L='Attempt any one from (A) and (B) given below : '
row(f'{P}-Q03A',q_marks_printed='5',chapter='03',topic_id='T-03-01',q_type='NTC',command_verb='draft a notice',source_page='8',extra='words=50',unknown='notice',
 givens='writer: Dr. Sen, Principal, Derry Public School; readers: parents; event: schools shut for a week, an orange alert having been sounded in the city because of extreme temperature due to the cold wave; mention day, date and duration',
 stem=L+'An orange alert has been sounded in your city because of extreme temperature due to the cold wave. Schools have been shut for a week. As Principal, Derry Public School, draft a notice in 50 words informing parents of the same. Mention day, date and duration. You are Dr. Sen.',
 note="resembles 2023-111-Q03A: same format (a notice on a weather warning) but another writer, readers and matter (a Principal tells parents that the school is shut for a week in a cold wave, where 2023-111 has the Coast Guard warning fishermen, tourists and the public of a sea storm); header prints '5' (italic; 400 dpi crop) and no mark is printed beside side (A) or side (B), so marks_part is blank on both; 'one' printed in bold italics; 'OR' printed between the sides; the word limit is printed inside each side ('in 50 words', no 'about'), not in the header; one name only for the writer, 'Dr. Sen' (400 dpi crop); no city or date printed; Section B heading prints '(20 marks)'")
row(f'{P}-Q03B',q_marks_printed='5',chapter='03',topic_id='T-03-01',q_type='NTC',command_verb='Write a notice',source_page='8',extra='words=50',unknown='notice',
 givens='writer: Shila/Samir, Secretary of Saket Kunj, Saket, Navi Mumbai, Resident Welfare Association; readers: all the residents; event: no electricity in the colony for one day due to repair of the transformer and relaying of cables; mention date and time',
 stem='You are the (sic) Shila/Samir, Secretary of Saket Kunj, Saket, Navi Mumbai, Resident Welfare Association. Write a notice in 50 words to be circulated to all the residents informing them that there will be no electricity in your colony for one day due to repair of tranformer (sic) and relaying of cables. Mention date and time.',
 note="resembles 2023-111-Q03B: the same association, place and wording of the task, but the writer is Shila/Samir, not Anuj/Anu, and the matter is no electricity for one day (repair of a transformer, relaying of cables; mention date and time), where 2023-111 has no water supply for two days (repair and maintenance work; mention dates and tanker timings); (sic): 'You are the Shila/Samir' printed with a stray 'the', as 2023-111-Q03B prints 'You are the Anuj/Anu', and 'tranformer' for 'transformer' (400 dpi crops); 'relaying' printed as one word; no mark printed beside side (B)")
row(f'{P}-Q04A',q_marks_printed='5',chapter='04',topic_id='T-04-01',q_type='INV',command_verb='draft a formal letter of invitation',source_page='9',extra='words=50',unknown='formal letter of invitation',
 givens="writer: Dr. Sinha, Secretary of Army Wives Welfare Association; to: the members; event: a lecture on 'Yoga and its Benefits' to be delivered by an eminent Yoga guru; mention day, date, time and venue",
 stem=L+"As Dr. Sinha, Secretary of Army Wives Welfare Association, draft a formal letter of invitation in 50 words for the members to attend a lecture on 'Yoga and its Benefits' to be delivered by an eminent Yoga guru. Metion (sic) day, date, time and veune (sic).",
 note="resembles 2023-111-Q04A: same format (a formal invitation letter from a secretary) but to the members of the Army Wives Welfare Association for a lecture on yoga, where 2023-111 invites the school's Chairman to inaugurate a Diwali Mela; (sic): 'Metion' for 'Mention' and 'veune' for 'venue' (400 dpi crop); header prints '5' (italic); no mark printed beside either side; the word limit is printed inside each side ('in 50 words', no 'about', where 2023-111 prints 'in about 50 words'); the lecture's title in single quotes; no name printed for the guru; no day, date, time or venue printed")
row(f'{P}-Q04B',q_marks_printed='5',chapter='04',topic_id='T-04-03',q_type='RPL',command_verb='Write a reply',source_page='9',extra='words=50',unknown='reply declining the invitation',
 givens="writer: Shanti/Shivam Deshpande; invited as: the Master of Ceremonies at an award function, 'Puraskar', for budding journalists; declining the invitation, expressing inability to attend due to a personal commitment; mention day, date, time and venue",
 stem="You are Shanti/Shivam Deshpande. You have been invited to be the Master of Ceremonies at an award function, 'Puraskar' for budding journalists. Write a reply in 50 words declining the invitation, expressing your inability to attend due to a personal commitment. Metion (sic) day, date, time and venue.",
 note="resembles 2023-111-Q04B: same format (a reply declining an invitation) but to be the Master of Ceremonies at an award function and with the reason printed ('due to a personal commitment'), where 2023-111 declines a dinner at Army Parade Grounds; the reply is side (B) here as in 2023-111 (side (A) in 2023-112); (sic): 'Metion' for 'Mention' (400 dpi crop); 'venue' printed right here; no mark printed beside side (B); 'in 50 words', no 'about'; the task says 'a reply', not a formal one; no comma after 'Puraskar'; no host, day, date, time or venue printed")
row(f'{P}-Q05A',q_marks_printed='5',chapter='05',topic_id='T-05-02',q_type='EDT',command_verb="Write a letter to the editor of 'Navbharat Times'",source_page='9',extra='words=120-150',unknown='letter to the editor',
 givens="writer: Mala/Mohan of M.G. Road, Jhansi; to: the editor of 'Navbharat Times'; subject: health issues faced by teenagers, most of them related to excessive use of gadgets (a survey), with views and solutions; cues (GADGETS & HEALTH): Problems: sedentary lifestyle, obesity, social isolation, emotional disorders; Solutions: disciplined use of gadgets, spend family time, follow an exercise routine",
 stem=L+"A survey reveals that most of the health issues faced by teenagers are related to excessive use of gadgets. You are concerned about this. Write a letter to the editor of 'Navbharat Times' in 120 – 150 words expressing your views on the topic. Offer solutions. You are Mala/Mohan of M.G. Road, Jhansi. You may use the cues given below. GADGETS & HEALTH : Problems : (i) Sedentary lifestyle; (ii) Obesity; (iii) Social isolation; (iv) Emotional disorders; Solutions : (v) Disciplined use of gadgets; (vi) Spend family time; (vii) Follow an exercise routine",
 note="resembles 2023-111-Q05A: same format (a letter to the editor on what a survey reveals, from a cue box) but on teenagers' health and gadgets, to a named newspaper and with the writer's address, where 2023-111 has misleading advertisements and 'a national daily'; header prints '5' (italic); no mark printed beside either side; the word limit is printed inside each side ('in 120 – 150 words'; 400 dpi crop); cue box printed below the task, headed 'GADGETS & HEALTH', with two sub-headings, 'Problems' (four bullets) and 'Solutions' (three), written (i)-(vii) in printed order; a box the task calls 'cues', so no figure")
row(f'{P}-Q05B',q_marks_printed='5',chapter='05',topic_id='T-05-01',q_type='JOB',command_verb='Write an application along with your resume',has_figure='y',source_page='10',extra='words=120-150; figure_page=10',unknown='job application with resume',
 givens="writer: Anita/Amit of Civil Lines, Kanpur; source: an advertisement in 'The World News' (printed, F-2023-113-03); post: Sales Manager in a reputed export house; to: the Personnel Manager, Dezine Furniture Exports, Kanpur ('Tara Deep, Kanpur' in the advertisement); with the resume",
 stem="Anita/Amit of Civil Lines, Kanpur, sees the following advertisement in 'The World News' and decides to apply for the job of a Sales Manager in a reputed export house. Write an application along with your resume in 120 – 150 words to the Personnel Manager, Dezine Furniture Exports, Kanpur.",
 note="resembles 2023-111-Q05B: the same frame ('... of ..., Kanpur, sees the following advertisement in ... and decides to apply for the job of a ...') but another writer, newspaper, post and firm (Sales Manager, Dezine Furniture Exports, where 2023-111 has Marketing Executive, India Book House), and 'an application along with your resume' where 2023-111 prints 'a letter of application along with the biodata'; no mark printed beside side (B); printed on page 10 after the 'OR' at the foot of page 9; 'resume' printed with no accents; 'Dezine' kept as printed, a firm's name (400 dpi crop); advertisement printed below the task in a box (F-2023-113-03, page 10 of the PDF), which prints the address to apply to but no date or deadline")
row(f'{P}-Q06A',q_marks_printed='5',chapter='06',topic_id='T-06-02',q_type='RPT',command_verb='Write a report',source_page='10',extra='words=120-150',unknown='report',
 givens="writer: Radha/Ranjan of Daulat Ram Public School, Vadodara, student correspondent of the school magazine; for: the school magazine; event: the school's recent celebration of twenty-five years of meritorious service to the cause of education; cues (Programme): PowerPoint presentation on the school's achievements; speech by Chief Guest; cultural programme; talks by former students; vote of thanks",
 stem=L+"You are Radha/Ranjan of Daulat Ram Public School, Vadodara. Your school recently celebrated twenty-five years of meritorious service to the cause of education. You were asked to cover this event as a student correspondent of the school magazine. Write a report in 120 – 150 words. You may use the following cues : Programme : PowerPoint Presentation on the School's Achievements; Speech by Chief Guest; Cultural Programme; Talks by former students; Vote of thanks",
 note="resembles 2023-112-Q06A: the same frame ('You were asked to cover this event as a student correspondent of the school magazine', a 'Programme' box, a school in Vadodara) but another writer, school and event (twenty-five years of service, where 2023-112 has the Annual Day), and no 'Mention day, date, time and venue'; also as 2023-111-Q06A (a school magazine report from a programme box); header prints '5' (italic); no mark printed beside either side; the word limit is printed inside each side ('in 120 – 150 words'; 400 dpi crop); cue box headed 'Programme' (bold) with five entries on their own lines and no bullets or numbers, written in printed order with semicolons; a box the task calls 'cues', so no figure; no date, time or venue printed")
row(f'{P}-Q06B',q_marks_printed='5',chapter='06',topic_id='T-06-01',q_type='ART',command_verb='Write an article',source_page='11',extra='words=120-150',unknown='article',
 givens='writer: Surabhi/Suresh, who has just finished Class 12 and is seeking admission in college; subject: what college life spells for the writer; context: looking forward to freedom from parents and from the strict discipline of school life, but realising that freedom brings responsibility and a mature preparation for the forthcoming career; cues (College Life): Freedom: choosing friends, following own schedule, pursuing your interests; Responsibilities: making informed choices, following a disciplined lifestyle, academic focus',
 stem='You have just finished Class 12 and are seeking admission in college. You are looking forward to the freedom from parents and the strict discipline of school life. However, you also realise that freedom brings with it responsibility and a mature preparation for your forthcoming career. Write an article in 120 – 150 words on what college life spells for you. You are Surabhi/Suresh. Suport (sic) your ideas with the cues given below : College Life : Freedom : (i) choosing friends; (ii) following own schedule; (iii) pursuing your interests; Responsibilities : (iv) making informed choices; (v) following a disciplined lifestyle; (vi) academic focus',
 note="resembles 2023-112-Q06B: same format (an article by a student at the end of Class 12 from a cue box) but on what college life means, where 2023-112 has informed choices after a career fair (and 2023-111-Q06B pollution); (sic): 'Suport' for 'Support' (400 dpi crop); no mark printed beside side (B); printed on page 11 after the 'OR' at the foot of page 10; 'in 120 – 150 words', no 'about'; cue box headed 'College Life' (bold) with two underlined sub-headings, 'Freedom' (three bullets) and 'Responsibilities' (three), written (i)-(vi) in printed order; a box the task calls 'cues', so no figure; neither a title nor a place of publication printed for the article")
o=od[f'{O}-Q07B-ii']; k={h:o[h] for h in H if h in('q_marks_printed','chapter','topic_id','q_type','command_verb','options','extra')}
row(f'{P}-Q07B-ii',case_id=f'CS-{P}-Q07B',source_page='13',**k,
 stem='The poet appeals to the people that they should I. keep quiet; II. not move; III. celebrate festivals; IV. not hibernate. Choose the most appropriate option :',
 note="identical to 2023-112-Q07B-ii (sibling's new row); resembles 2023-111-Q07B-ii: the same words, items and options, but the four items are printed with no full stop here (400 dpi crop, and line images matched with 2023-112's), where 2023-111 prints one after each, so a full row; statement-type MCQ: four items labelled I. to IV. in one column, then the options in one column")
h11="header 'Answer any two of the following in about 40 – 50 words each :' and '2×2=4' (400 dpi crop), three parts printed (a)-(c); no mark printed beside any part; 'two' printed in bold italics; "
e11='printed_split=2x2; words=about 40-50; chapter_from=content'
row(f'{P}-Q11-a',q_marks_printed='4',chapter='21',topic_id='T-21-02',q_type='SAQ',command_verb='Why did ... sell',source_page='19',extra=e11,
 stem='Why did the shopkeeper sell the wooden tiger at a cheap price ?',
 note="resembles 2023-111-Q11-a: the same text but asks about the shopkeeper and the wooden tiger, where 2023-111 asks how the infant surprised the astrologer (2023-112-Q11-a the hundredth tiger); "+h11+"no title printed: the shopkeeper and the wooden tiger belong to The Tiger King (chapter 21); the question takes the price as cheap, where in the story (the prescribed text, not printed here) the toy had cost two annas and a quarter and the shopkeeper quoted three hundred rupees; kept as printed (400 dpi crop), queued")
row(f'{P}-Q11-b',q_marks_printed='4',chapter='20',topic_id='T-20-02',q_type='SAQ',command_verb='Do you think that; Why / Why not',source_page='19',extra=e11,
 stem='Do you think that the third level was a medium of escape ? Why / Why not ?',
 note="resembles 2023-111-Q11-c: the same text but asks whether the third level was a medium of escape, where 2023-111 asks what Charley found among his first day covers (2023-112-Q11-b the old-style currency); "+h11+"two linked questions in one part; 'the third level' printed in small letters and with no quotation marks, so the words name the place, not the title: the text is The Third Level (chapter 20)")
row(f'{P}-Q11-c',q_marks_printed='4',chapter='24',topic_id='T-24-02',q_type='SAQ',command_verb='What does this tell you about',source_page='19',extra=e11,
 stem="Derek (sic) wants to go back to Mr. Lamb's house against his mother's will. What does this tell you about Mr. Lamb ?",
 note="resembles 2023-111-Q11-b: the same text and the same printed name 'Derek' but asks what the boy's wish to go back tells about Mr. Lamb, where 2023-111 asks how Mr. Lamb puts him at ease (2023-112-Q11-c why Derry enters the garden); 'Derek' printed for the boy, who is Derry in this paper's own Q8(B): kept with (sic) (400 dpi crop), queued; "+h11+"a statement and one question in one part; no title printed: Mr. Lamb belongs to On the Face of It (chapter 24)")
o=od[f'{O}-Q12B']; k={h:o[h] for h in H if h in('q_marks_printed','chapter','topic_id','q_type','command_verb','extra')}
row(f'{P}-Q13A',source_page='19',**k,
 stem="Answer any one of the following in about 120 – 150 words : How has human civilization impacted our environment ? Comment with reference to the lesson 'Journey to the End of the Earth'.",
 note="resembles 2023-111-Q12B: the same words, but the title is printed in single quotes here (400 dpi crop), where 2023-111 and 2023-112 (its Q13(a)) print double quotes, so a full row; printed as Q13(a) here, Q12(b) in 2023-111, so the question header's words stand on this row; header prints '5' (400 dpi crop); no mark printed beside either side; 'one' printed in bold italics; 'OR' printed between the sides")
if __name__=='__main__':
    print(write_repeats(),'shuffles listed')
    W=f'{V}/work/{P}__'
    def wr(t,rs):
        with open(W+t+'.csv','w',newline='') as f: w=csv.DictWriter(f,hd(t)); w.writeheader(); w.writerows(rs)
    for t in('INSTANCES','CASES','FIGURES','BLUEPRINTS','FORMULAE'):
        if os.path.exists(W+t+'.csv'): os.remove(W+t+'.csv')
    wr('INSTANCES',new)
    fg={h:'' for h in hd('FIGURES')}
    fg.update(figure_id=f'F-{P}-03',instance_id=f'{P}-Q05B',fig_type='advertisement',printed_or_demanded='printed',values='3 – 5 years',source_page='10',from_image='y',batch='10',
     description="Boxed job advertisement printed below the task (input for the job application), text only, no logo, sans-serif, left-aligned, no bullets. Words as printed, one line each: Dezine Furniture Exports – requires Sales Manager : / Qualification : B.Com. / Experience : 3 – 5 years / Job requirement – Managing executives, setting targets and timelines. / Apply to : / The Personnel Manager / Dezine Furniture Exports / Tara Deep / Kanpur. No date or deadline.")
    wr('FIGURES',[fg])
    b=[x for x in rd(f'{V}/l1/BLUEPRINTS.csv') if x['paper_id']==O][0]; wr('BLUEPRINTS',[dict(b,paper_id=P,batch='10')])
    print(len(new),'new')
