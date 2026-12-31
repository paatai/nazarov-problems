# Curated by Paata Ivanisvili
# n! m_n(tau) = tau eta |Gamma(w)|^2 Phi(w), w = (n-1)/2 - 2 + i eta, from formula (*) of kernel.py (monomials of B only):
#  Phi = A + |g|^2 C + pi^{-1/2} ( B1 Im g/eta + B2 Re g ),  g = Gamma(w+1/2)/Gamma(w),  A,B1,B2,C in Q[X,e], X=Re w, e=eta^2.
from fractions import Fraction as Fr
from math import factorial
from collections import defaultdict
from kernel import *
SHIFT=10                                         # (n+15)/2 = X+10; smallest exponent of P in B is -10
def rgam(c2):                                    # 1/Gamma(-c), c=c2/2: rational, or rational * pi^{-1/2}
    if c2%2==0: m=-c2//2; return Fr(1,factorial(m-1)) if m>=1 else Fr(0)
    m=(-c2-1)//2; g=Fr(1)                        # -c = m+1/2 ; Gamma(m+1/2)=sqrt(pi)*g
    for j in range(m): g*=Fr(2*j+1,2)
    for j in range(m,0): g/=Fr(2*j+1,2)
    return 1/g
def poch(half,m):                                # coefficients of (w+half)(w+half+1)...(m factors) in powers of w
    p=[Fr(1)]
    for j in range(m):
        c=j+(Fr(1,2) if half else 0); q=[Fr(0)]*(len(p)+1)
        for i,x in enumerate(p): q[i]+=c*x; q[i+1]+=x
        p=q
    return p
def bi(f,sel):                                   # polynomial in (wbar,w): sum coef*rgam*(wbar..)(w..)
    h=defaultdict(Fr); cache={}
    for (a,b,c),x in f.items():
        if (a%2,b%2)!=sel: continue
        t=x*rgam(c)
        if not t: continue
        pa=cache.setdefault(a,poch(a%2,(2*SHIFT+a-a%2)//2)); pb=cache.setdefault(b,poch(b%2,(2*SHIFT+b-b%2)//2))
        assert 2*SHIFT+a>=0 and 2*SHIFT+b>=0
        for i,y in enumerate(pa):
            for j,z in enumerate(pb): h[i,j]+=t*y*z
    return {m:x for m,x in h.items() if x}
from math import comb
def split(f):                                    # f(wbar,w)=F1(X,e)+i*eta*F2(X,e)
    F1=defaultdict(Fr); F2=defaultdict(Fr)
    for (i,j),x in f.items():                    # (X-i eta)^i (X+i eta)^j
        for p in range(i+1):
            for q in range(j+1):
                m=p+q; co=x*comb(i,p)*comb(j,q)*(-1)**p; r=i+j-m      # (i eta)^m
                if m%2==0: F1[r,m//2]+=co*(-1)**(m//2)
                else: F2[r,m//2]+=co*(-1)**(m//2)
    cl=lambda F:{m:x for m,x in F.items() if x}
    return cl(F1),cl(F2)
def dive(F,k=1):
    assert all(j>=k for (_,j) in F),'not divisible by e'
    return {(i,j-k):x for (i,j),x in F.items()}
def parts(B):
    TA1,TA2=split(bi(B,(0,0))); TC1,TC2=split(bi(B,(1,1))); M1,M2=split(bi(B,(0,1)))
    assert not TA2 and not TC2
    h=Fr(1,2)
    return dict(A=scal(h,dive(TA1)),C=scal(h,dive(TC1)),B2=scal(h,dive(M1)),B1=scal(-h,M2))      # T_A, T_C carry the factor 1/2 of (*): see below
def assemble(B):
    p=parts(B)                                   # (*) has 1/2; the mixed terms occur twice (complex conjugates)
    return dict(A=scal(Fr(1,2),p['A']),C=scal(Fr(1,2),p['C']),B1=p['B1'],B2=p['B2'])
def ev(F,X,e): return sum((x.numerator*X**i*e**j/x.denominator for (i,j),x in F.items()),0*X)
