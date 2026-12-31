# Curated by Paata Ivanisvili
# Version 1.0, Section 7.4, Step 3: scales theta_i = (8 nu0)^(-i) theta_0, 0 <= i <= 2 nu0. Random systems of at most nu0 short intervals;
# S_f and T_f use arbitrary subsets. Test: some i < 2 nu0 has n(i) = n(i+1); then the chains agree for both sets,
# their distances are >= theta_i, their hulls have a length <= theta_i/4.
import random
from fractions import Fraction as Fr
random.seed(7)
def chains(I,th):
    out=[]
    for a in sorted(I):
        if out and a[0]-out[-1][-1][1]<th: out[-1].append(a)
        else: out.append([a])
    return out
bad_old=0; bad_new=0; bad_hull=0; bad_dist=0; N=20000
for _ in range(N):
    nu=random.randint(1,5); th=[Fr(1,(8*nu)**i) for i in range(2*nu+1)]; L=th[-1]/1000
    k=random.randint(1,nu); x=Fr(0); I=[]
    for j in range(k):
        I.append((x,x+L)); e=random.randint(0,2*nu)
        x+=L+th[e]*Fr(random.choice([999,1001,500,2000,1000]),1000)
    A=[a for a in I if random.random()<.8]; B=[a for a in I if random.random()<.8]
    if not A and not B: continue
    n=[len(chains(A,t))+len(chains(B,t)) for t in th]
    ok=[i for i in range(2*nu) if n[i]==n[i+1]]
    if not ok: bad_new+=1; continue
    if not [i for i in ok if i<nu]: bad_old+=1
    i=random.choice(ok)
    for S in (A,B):
        C=chains(S,th[i])
        if C!=chains(S,th[i+1]): bad_hull+=1
        if any(c[-1][1]-c[0][0]>th[i]/4 for c in C): bad_hull+=1
        if any(d[0][0]-c[-1][1]<th[i] for c,d in zip(C,C[1:])): bad_dist+=1
print("systems:",N," no index with nu0+1 scales:",bad_old," no index with 2nu0+1 scales:",bad_new," wrong hulls:",bad_hull," wrong distances:",bad_dist)
