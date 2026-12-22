# Curated by Paata Ivanisvili
# N056, numerical test [no proof]. One-function family: B = sum_j a_j area^{2j} B0_{s+2j}, B0_{s'} the kernel of targets/riesz-square-function of order s'.
# Vertex sum: combination of the odd homogeneous kernels |x-y|^{-s}|x-z|^{-s} cos(angle) sin(angle)^{2j}; s real. Coefficient of C^n, C=2cos(angle):
#   m_n = sum_j a_j sum_i binom(j,i)(-1/4)^i m0_{n-2i}(H+j),  m0_n(H') = tau/n! Im[Gamma(x_n-i eta)Gamma(x_n+H'+i eta)]/Gamma(H'-1), H=(s+1)/2, x_n=(n-1)/2, eta=tau/2.
# Conditions: m_n>=0 for all n and tau>0, >=margin (relative) for n=0.   usage: python3 lp_onefunction.py s:J ...
import sys, math, time
import numpy as np, flint
from scipy.optimize import linprog
flint.ctx.prec=400; arb,acb=flint.arb,flint.acb
taus=sorted(set([10**k for k in np.arange(-2,3.01,.2)]+[.5*j for j in range(1,30)])); ns=list(range(0,24))+[26,30,35,40,50,60,80,100,140,200,300]
def m0(n,Hp,tau,cache={}):
    if n<0: return arb(0)
    k=(n,str(Hp),tau)
    if k not in cache:
        x=arb(n-1)/2; e=arb(tau)/2; cache[k]=arb(tau)*(acb(x,-e).gamma()*acb(x+Hp,e).gamma()).imag/arb(Hp-1).gamma()/arb(n+1).gamma()
    return cache[k]
for spec in sys.argv[1:]:
    s,J=spec.split(':'); s=float(s); J=int(J); H=arb(s+1)/2; t0=time.time(); rows=[];lab=[]
    for n in ns:
        for tau in taus:
            r=[sum((arb(math.comb(j,i))*(arb(-1)/4)**i*m0(n-2*i,H+j,tau) for i in range(j+1) if n-2*i>=0),arb(0)) for j in range(J+1)]; rows.append(r); lab.append((n,tau))
    # column scaling, orthonormalization in multiprecision, row scaling
    w=[max([abs(v) for v in r],key=lambda v: float(v.log()) if v>0 else -1e9) for r in rows]; M=[[ (v/w[i]) for v in r] for i,r in enumerate(rows)]; N=len(M)
    Q=[]
    for j in range(J+1):
        c=[arb(M[i][j].mid()) for i in range(N)]
        for _ in range(2):
            for q in Q: d=sum((a*b for a,b in zip(q,c)),arb(0)); c=[arb((a-d*b).mid()) for a,b in zip(c,q)]
        nr=sum((a*a for a in c),arb(0)).sqrt(); Q.append([arb((a/nr).mid()) for a in c])
    A=np.array([[float(Q[j][i]) for j in range(J+1)] for i in range(N)])*math.sqrt(N); out=[]
    for z in (np.ones(N),np.array([float(l[0]==0) for l in lab])):
        res=linprog(np.r_[np.zeros(J+1),-1.0],A_ub=np.c_[-A,z],b_ub=np.zeros(N),bounds=[(-1,1)]*(J+1)+[(None,None)],method='highs-ds'); out.append(-res.fun if res.x is not None else float('nan'))
    print(f's={s} J={J}: margin all n {out[0]:.2e}, n=0 only {out[1]:.2e} [{time.time()-t0:.0f}s]',flush=True)
