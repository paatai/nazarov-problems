# Curated by Paata Ivanisvili
"""Exact data for the form of order 15 (H = 8), K = 2:
L = sum_{k<=2} (D/(PQ))^k sum beta_k(u,v) (P^{u-H}Q^{v-H}-P^{v-H}Q^{u-H}) R^{1-u-v},  u>v>=0 in (1/2)Z, u+v<=10.  form15.json: entries [k,u,v,beta].
With z=x_n+i*eta, x_n=(n-1)/2, w=z-2, g(w)=Gamma(w+1/2)/Gamma(w), the multipliers m_n(tau), eta=tau/2, are
  m_n = (tau/n!) |Gamma(w)|^2 * ( Im S_A(wbar,w) + pi^{-1/2} Im[S_B(wbar,w) g(w)] + |g(w)|^2 Im S_C(wbar,w) ),
S_A, S_B, S_C polynomials with rational coefficients (dictionaries (a,b) -> coefficient of wbar^a w^b)."""
import json, os
from fractions import Fraction as Fr
from math import comb
H=Fr(8); KMAX=2; HERE=os.path.dirname(os.path.abspath(__file__)); HALF=Fr(1,2)
def load(fn='form15.json'): return {(k,Fr(u),Fr(v)):Fr(b) for k,u,v,b in json.load(open(os.path.join(HERE,fn)))}
def rgamma_half(t):                 # 1/Gamma(t), t integer: rational; t half-integer: the rational multiple of pi^{-1/2}
    if t.denominator==1:
        if t<=0: return Fr(0)
        r=Fr(1)
        for j in range(1,int(t)): r/=j
        return r
    r=Fr(1); s=HALF
    while s<t: r/=s; s+=1
    while s>t: s-=1; r*=s
    return r
def mul(A,B):
    C={}
    for (a,b),x in A.items():
        for (c,d),y in B.items(): C[(a+c,b+d)]=C.get((a+c,b+d),0)+x*y
    return {k:v for k,v in C.items() if v}
def add(A,B,t=1):
    C=dict(A)
    for k,v in B.items(): C[k]=C.get(k,0)+t*v
    return {k:v for k,v in C.items() if v}
_R={}
def rising(start,m,bar):            # prod_{j<m} (w+start+j), or its conjugate
    key=(start,m,bar)
    if key not in _R:
        P={(0,0):Fr(1)}
        for j in range(m): P=mul(P,{((1,0) if bar else (0,1)):Fr(1),(0,0):start+j})
        _R[key]={k:v for k,v in P.items() if v}
    return _R[key]
def polys(beta):
    SA,SB,SC={},{},{}
    N={(1,0):Fr(1),(0,1):Fr(1),(0,0):Fr(5)}              # n=2x+1=w+wbar+5
    fall=[{(0,0):Fr(1)}]
    for i in range(1,KMAX+1): fall.append(mul(mul(fall[-1],add(N,{(0,0):Fr(2*i-2)},-1)),add(N,{(0,0):Fr(2*i-1)},-1)))   # n(n-1)...(n-2i+1)
    def p(t,bar,i): return rising(Fr(0),int(2-i+t),bar) if t.denominator==1 else rising(HALF,int(Fr(3,2)-i+t),bar)     # Gamma(z-i+t)=p(w)Gamma(w) or p(w)Gamma(w+1/2)
    acc={}
    for (k,u,v),b in beta.items():
        rg=rgamma_half(u+v-1)
        if rg==0: continue
        for i in range(k+1):
            c=b*rg*comb(k,i)*Fr(-4)**(k-i); acc[(i,u,v)]=acc.get((i,u,v),0)+c
    for (i,u,v),c in acc.items():
        if c==0: continue
        cu,cv=u.denominator==1,v.denominator==1
        if cu and cv: SA=add(SA,mul(fall[i],mul(p(v,True,i),p(u,False,i))),c)
        elif cv: SB=add(SB,mul(fall[i],mul(p(v,True,i),p(u,False,i))),c)               # u half-integer
        elif cu: SB=add(SB,mul(fall[i],mul(p(u,True,i),p(v,False,i))),-c)              # v half-integer
        else: SC=add(SC,mul(fall[i],mul(p(v,True,i),p(u,False,i))),c)
    return SA,SB,SC
