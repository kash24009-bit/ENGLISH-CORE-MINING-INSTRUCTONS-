import csv,sys
sys.path.insert(0,'/home/claude/render/2023-113/tools'); from build import *
W=f'{V}/work/{P}__'; I=rd(W+'INSTANCES.csv'); bad=0
FREE={'instance_id','paper_id','file_id','paper_code','source_page','choice_pair_id','case_id','rel','rel_to','batch','note'}
for r in I:
    if r['rel']!='shuffle': continue
    o=od[r['rel_to']]; mv=r['instance_id'] in moved
    for h in r:
        if h in FREE or (mv and h in('q_no','side')): continue
        if r[h]!=o[h]: bad+=1; print('DIFF',r['instance_id'],h,r[h][:80],'|',o[h][:80])
    if r['batch']!='10' or not r['note'].startswith('shuffle of '+r['rel_to']): print('note/batch',r['instance_id'])
    if (r['case_id']!='')!=(o['case_id']!='') or (r['choice_pair_id']!='')!=(o['choice_pair_id']!=''): print('case/pair',r['instance_id'])
print('shuffle field differences',bad)
cid={c['case_id'] for c in rd(W+'CASES.csv')}; print('case ids ok',all(r['case_id'] in cid for r in I if r['case_id']),len(cid))
print('ARSET rows',[r['instance_id'] for r in I if 'ARSET' in r['extra']],'| pages same as 2023-111 except',[(r['instance_id'][9:],r['source_page'],od[r['rel_to']]['source_page']) for r in I if r['rel']=='shuffle' and r['source_page']!=od[r['rel_to']]['source_page']])
import re
print('stray ids of other papers in shuffle/figure/case text:',[ (f,x.get('figure_id') or x.get('case_id')) for f in('FIGURES','CASES') for x in rd(W+f+'.csv') if re.search(r'2023-11[12]',' '.join(x.values()))])
for x in rd(W+'FIGURES.csv'): print(x['figure_id'],x['instance_id'],x['fig_type'],x['values'],'p'+x['source_page'],'b'+x['batch'],x['description'][:60])
for x in rd(W+'CASES.csv'): print(x['case_id'],x['q_no'],x['chapter'],x['n_subparts'],x['subpart_types'],x['source_page'],x['batch'])
print(rd(W+'BLUEPRINTS.csv'))
s112={x['instance_id']:x for x in rd(f'{V}/l1/INSTANCES.csv') if x['paper_id']=='2023-112'}
a=[r for r in I if r['instance_id'].endswith('Q07B-ii')][0]; b=s112['2023-112-Q07B-ii']; print('Q07B-ii vs 112:',[h for h in a if a[h]!=b[h]])
a=[r for r in I if r['instance_id'].endswith('Q13A')][0]; b=od['2023-111-Q12B']; print('Q13A vs 111-Q12B:',[h for h in a if a[h]!=b[h]])
