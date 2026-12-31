# Curated by Paata Ivanisvili
# Is the ratio 1.12 of lemmaE_test.py a finite-t effect? Slopes of log(1/delta) per c = pi t |S||Sigma| on windows moving to large c;
# limit predicted by Theorem W: at most 2m(S)/|S| (equality for one interval Sigma).
import sys
import os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','R_reflection','code_blind_R'))
from delta import slope
from martin import Martin
S=[(0.0,1.0),(1.021,1.337)]; mS=sum(b-a for a,b in S); lim=2*Martin(S).m()/mS
print('S =',S,' predicted limit for an interval 2m(S)/|S| = %.4f'%lim)
conf={'one interval':[(0.0,1.0)],'two':[(0.0,.6),(.75,1.15)],'two, small gap':[(0.0,.5),(.52,1.02)],'three':[(0.0,.4),(.5,.8),(1.0,1.3)]}
for w in ((10,16),(20,30),(40,55),(70,90),(110,140)):
    prec=int(220+3.2*w[1]); r=[]
    for n,Sig in conf.items():
        r.append('%s %.4f (/lim %.4f)'%(n,*(lambda s:(s,s/lim))(slope(S,Sig,*w,prec=prec)[0])))
    print('c in',w,' ; '.join(r),flush=True)
