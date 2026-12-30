# Curated by Paata Ivanisvili
import numpy as np
from combn import comb_n
def scal(S,n=6000):
    """m(S)=max u_S and c(S): theta'(x)=1+c/x^2+..., theta'=P(x)/sqrt(prod(x-e))"""
    S=[(float(a),float(b)) for a,b in S]; mid=(S[0][0]+S[-1][1])/2; S=[(a-mid,b-mid) for a,b in S]
    e=np.array([x for s in S for x in s],dtype=np.longdouble); k=len(S); t=(2*np.arange(1,n+1,dtype=np.longdouble)-1)*np.pi/(2*n); A=np.zeros((k,k));rr=np.zeros(k)
    for j,(a,b) in enumerate(S):
        x=(a+b)/2+(b-a)/2*np.cos(t); f=np.ones(n,dtype=np.longdouble)
        for y in e:
            if y!=a and y!=b: f=f/np.sqrt(np.abs(x-y))
        for m in range(k): A[j,m]=np.sum(f*x**m)
        rr[j]=-np.sum(f*x**k)
    c=np.linalg.solve(A,rr)
    # P(x)=x^k+c[k-1]x^{k-1}+c[k-2]x^{k-2}..; prod(x-e)^(-1/2)=x^{-k}(1+s1/(2x)+(3 s1^2/8 - e2/2)/x^2), s1=sum e, e2=sum_{i<j}e_i e_j
    s1=float(e.sum()); e2=float((s1**2-(e**2).sum())/2); q1=s1/2; q2=3*s1**2/8-e2/2
    p1=c[k-1]; p2=c[k-2] if k>=2 else 0.
    return comb_n(S,n), q2+p1*q1+p2, p1+q1
