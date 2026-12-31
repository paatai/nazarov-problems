# Curated by Paata Ivanisvili
# Can (FLUX) for N = 2 be derived linearly from block inequalities at one level s?  blocks: 1e,12 (a,v>s), 2 (leg 2: a>s>=v), 3 (leg e: v>s>=a), 4e,42 (a,v<=s)
import numpy as np, itertools
from scipy.optimize import linprog
B=['1e','12','2','3','4e','42']; leg={'1e':'e','12':'2','2':'2','3':'e','4e':'e','42':'2'}; hi={'1e':(1,1),'12':(1,1),'2':(1,0),'3':(0,1),'4e':(0,0),'42':(0,0)}
idx={}; 
def var(n):
    if n not in idx: idx[n]=len(idx)
    return idx[n]
pairs=list(itertools.combinations(range(6),2))
for (i,j) in pairs:
    for t in ('AA','VV','AV'): var((i,j,t))
for b in range(6):
    for t in ('L1','L2','G','mu'): var((b,t))
n=len(idx)
def vec(): return np.zeros(n)
def br(i,j,f,g):   # integral over i x j of (f(x)-g(x')) w, f,g in {A,V}
    v=vec()
    if i<j:
        if (f,g)==('A','A'): v[idx[(i,j,'AA')]]=1
        elif (f,g)==('V','V'): v[idx[(i,j,'VV')]]=1
        elif (f,g)==('A','V'): v[idx[(i,j,'AV')]]=1
        else: v[idx[(i,j,'AA')]]=1; v[idx[(i,j,'VV')]]=1; v[idx[(i,j,'AV')]]=-1
        return v
    return -br(j,i,g,f)
Mt=lambda b:'A' if leg[B[b]]=='2' else 'V'
Nt=lambda b:'V' if leg[B[b]]=='2' else 'A'
ty={'a':lambda b:'A','v':lambda b:'V','M':Mt,'n':Nt}
def flux(b,f): return sum(br(b,j,ty[f](b),ty[f](j)) for j in range(6) if j!=b)
Aub=[];bub=[];Aeq=[];beq=[]
ge=lambda v:(Aub.append(-v),bub.append(0.))
for (i,j) in pairs:
    for f in 'AV':
        for g in 'AV':
            hf=hi[B[i]][0 if f=='A' else 1]; hg=hi[B[j]][0 if g=='A' else 1]
            if hf and not hg: ge(br(i,j,f,g))
            if hg and not hf: ge(-br(i,j,f,g))
    for g in 'AV':
        d=br(i,j,'A',g)-br(i,j,'V',g); ge(d if leg[B[i]]=='2' else -d)
        d=br(i,j,g,'V')-br(i,j,g,'A'); ge(d if leg[B[j]]=='2' else -d)
def e(b,t): v=vec(); v[idx[(b,t)]]=1; return v
for b in range(6):
    for t in ('L1','L2','G','mu'): ge(e(b,t))
    ge(e(b,'L1')-e(b,'L2'))
    if leg[B[b]]=='2':
        Aeq+= [flux(b,'a')+flux(b,'M')-2*e(b,'L1')+e(b,'mu'), flux(b,'v')+flux(b,'n')-2*e(b,'L2')-e(b,'mu')]; beq+=[0,0]
    else:
        Aeq+= [flux(b,'v')+flux(b,'M')+2*e(b,'G')+e(b,'mu')]; beq+=[0]
        if B[b]=='1e': Aeq+=[flux(b,'a')+flux(b,'n')-2*(e(b,'L1')+e(b,'L2')+e(b,'G'))-e(b,'mu')]; beq+=[0]
goal=sum(br(i,j,'V','V') for i in (0,1,2) for j in (3,4,5))
r=linprog(goal,A_ub=np.array(Aub),b_ub=bub,A_eq=np.array(Aeq),b_eq=beq,bounds=[(-1,1)]*n,method='highs'); print("min of goal:",r.fun)
if r.fun<-1e-9:
    for k,v in idx.items():
        if abs(r.x[v])>1e-9: print(k if len(k)==2 else (B[k[0]],B[k[1]],k[2]),round(r.x[v],3), end='; ')
print()
for kap in (0,.2,.5,.8,1.):
    for gam in (.05,.3,1,5):
        A2=list(Aeq); b2=list(beq)
        for b in range(6): A2+=[e(b,'L2')-kap*e(b,'L1'), e(b,'G')-gam*e(b,'L1')]; b2+=[0,0]
        r=linprog(goal,A_ub=np.array(Aub),b_ub=bub,A_eq=np.array(A2),b_eq=b2,bounds=[(-1,1)]*n,method='highs'); print("l2/l1=%.1f g/l1=%.2f min goal %.4f"%(kap,gam,r.fun),end=' | ')
    print()
