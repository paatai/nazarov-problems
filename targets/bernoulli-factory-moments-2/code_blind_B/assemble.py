import sys,subprocess
here='/agent/repos/nazarov-problems/targets/bernoulli-factory-moments-2/'
h=open(here+'code_blind_B/part0_header.md').read()
t=subprocess.run(['date','+%H:%M'],capture_output=True,text=True,env={'TZ':'America/Los_Angeles','PATH':'/usr/bin:/bin'}).stdout.strip()
rows=dict(VERSION_LINE=sys.argv[1].replace('TIME',t),
 SUFFICIENCY_ROW=open(here+'code_blind_B/row_suff.txt').read().strip(),
 THEOREM2_ROW=open(here+'code_blind_B/row_thm2.txt').read().strip(),
 COROLLARY_ROWS=open(here+'code_blind_B/row_cor.txt').read().strip())
for k,v in rows.items(): h=h.replace(k,v)
import os
parts=[h]
for f in ['part1_necessity.md','part2_sufficiency.md','part3_theorem2.md','part4_literature.md']:
    if os.path.exists(here+'code_blind_B/'+f): parts.append(open(here+'code_blind_B/'+f).read())
open(here+'blind_reconstruction_B.md','w').write('\n'.join(p.rstrip()+'\n' for p in parts))
