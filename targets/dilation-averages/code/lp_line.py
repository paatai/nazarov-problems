# Curated by Paata Ivanisvili
# Theorem 1 / Theorem 4 on a line: LP value sup{w(g)} against the explicit certificate and 1-Phi.
import numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(1)
def run(n,delta,Cint,l0,l1,M=400):
    # K=[0,1], density l(u)^(n-1), l affine from l0 to l1, C = union of intervals (list)
    edges=np.linspace(0,1,M+1); mid=(edges[1:]+edges[:-1])/2
    F=lambda u:(l0+(l1-l0)*u)**n
    w=np.abs(F(edges[1:])-F(edges[:-1])) if l0!=l1 else np.full(M,1/M)
    w=w/w.sum()
    inC=np.zeros(M,bool); ends=[]
    for a,b in Cint:
        ia,ib=int(round(a*M)),int(round(b*M)); inC[ia:ib]=True; ends+= [ia,ib]
    A=[];b=[]
    for e in ends:               # end points of the gaps suffice on a line
        for f in range(M+1):
            if f==e: continue
            lo,hi=min(e,f),max(e,f); r=np.zeros(M); r[lo:hi]=1; A.append(r); b.append(delta*(hi-lo))
    ub=np.where(inC,0,1.0)
    res=linprog(-w,A_ub=np.array(A),b_ub=b,bounds=list(zip(np.zeros(M),ub)),method='highs')
    Z=w[inC].sum(); bound=1-(delta*Z**(1/n)+1-delta)**n
    # explicit certificate: orient so that density is nonincreasing
    psi=w*M
    if l1>l0: psi=psi[::-1]; inc=inC[::-1]
    else: inc=inC
    idx=np.where(inc)[0]; b0=idx[0]; W=psi/M
    Y=W[b0:].sum(); k=delta*b0; kk=int(np.floor(k)); first=W[:kk].sum()+(k-kk)*(W[kk] if kk<M else 0)
    cert=first+delta*(Y-Z)
    return -res.fun,cert,bound,Z
print(" n delta      LP        certificate  1-Phi(Z)   Z")
worst=0
for t in range(40):
    n=int(rng.integers(1,8)); d=float(rng.uniform(.1,.9)); k=int(rng.integers(1,4))
    pts=np.sort(rng.choice(np.arange(5,395),2*k,replace=False))/400; C=[(pts[2*i],pts[2*i+1]) for i in range(k)]
    l=np.sort(rng.uniform(0,1,2)); l=l if rng.random()<.5 else l[::-1]
    v,c,bd,Z=run(n,d,C,*l); worst=max(worst,v-c,c-bd)
    if t<12: print(f"{n:2d} {d:.3f}  {v:.6f}   {c:.6f}    {bd:.6f}   {Z:.4f}")
print("largest violation of LP <= certificate <= bound:",worst)
