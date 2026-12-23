# Curated by Paata Ivanisvili
# Numerical illustration for constructor_A3.md (not used in the proof), even d: W = s0*sqrt(q_2+Gamma) with a sign s0 that alternates
# on intervals of length 1/N (start: g = 1 on (0,1/N]). Printed: min of (q_2+Gamma)/q_2 on [0.3,0.95]; it tends to 1 as N grows.
import numpy as np
from math import comb
def setup(d):
    al=(d-2)//2
    p=np.array([1.0])
    for j in range(1,al+1): p=np.append(p,0)+np.append(0,p)/(2*j-1)
    # theta^k q in y=1/(1-S^2)
    polys=[np.array([0,1.0])]
    for k in range(al):
        P=polys[-1]; Q=np.zeros(len(P)+1)
        for i,ci in enumerate(P):
            if i: Q[i+1]+=2*i*ci; Q[i]-=2*i*ci
        polys.append(Q)
    q2=np.zeros(al+2)
    for k in range(al+1): q2[:len(polys[k])]+=p[k]*polys[k]
    rows=[np.eye(al+1)[0]]
    for k in range(1,al):
        r=rows[-1]; n=np.zeros(al+1)
        for i in range(al):
            lam=d-3-2*i; n[i+1]+=r[i]*lam; n[i]-=r[i]*lam
        rows.append(n)
    return al,p,q2,np.array(rows)
def run(d,N,S1=0.95,z0=None):
    al,p,q2p,rows=setup(d); lam=np.array([d-3-2*i for i in range(al)],float)
    q2=lambda S: np.polyval(q2p[::-1],1/(1-S*S))
    def Gam(x):
        u=np.append(0,rows[1:]@np.append(x,0)) if al>1 else np.array([0.0])
        return sum(p[k]*sum(comb(k,i)*u[i]*u[k-i] for i in range(1,k)) for k in range(2,al+1))
    x=np.ones(al); S=1.0/N; mn=1e9; mx=0          # g = 1 on (0,1/N]
    h=1.0/N/200; sgn=-1; 
    while S<S1:
        def F(S,x):
            E=q2(S)+Gam(x); g=x[0]+sgn*np.sqrt(max(E,0)); xx=np.append(x,g); return lam*(xx[1:]-xx[:-1])/S
        for _ in range(200):
            k1=F(S,x);k2=F(S+h/2,x+h/2*k1);k3=F(S+h/2,x+h/2*k2);k4=F(S+h,x+h*k3); x=x+h/6*(k1+2*k2+2*k3+k4); S+=h
            if S>0.3:
                mn=min(mn,(q2(S)+Gam(x))/q2(S)); mx=max(mx,np.abs(x).max()/np.sqrt(q2(S)))
        sgn=-sgn
    return mn,mx
for d in (8,12):
    for N in (20,40,80,160): print(d,N,'min (q2+Gamma)/q2 = %.4f'%run(d,N)[0])
