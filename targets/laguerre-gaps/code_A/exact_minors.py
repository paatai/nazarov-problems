r"""Curated by Paata Ivanisvili.  Exact leading principal minors (Bareiss elimination over Q[a]) of the matrix
A_mn = l_m l_n M_{m-1,n-1} - l_{m-1} l_{n-1} M_mn (m,n>=1), l_m = L_m(-a), M_mn = <X_m,X_n> (constructor_A.md, Section 3.4).
Usage: python3 exact_minors.py K   (K = size; K = 24 takes a few seconds).  Needs python-flint, or sympy as a slower replacement."""
import sys, time
from fractions import Fraction as F
from math import comb, factorial
try:
    from flint import fmpq_poly, fmpq
    P=lambda c: fmpq_poly([fmpq(x.numerator,x.denominator) for x in map(F,c)])
    coeffs=lambda p:[F(int(x.p),int(x.q)) for x in p.coeffs()]
    div=lambda p,q: p//q
except ImportError:
    from sympy import QQ, ring
    R,x=ring('x',QQ)
    def P(c):
        r=R(0)
        for i,v in enumerate(c): v=F(v); r+=QQ(v.numerator,v.denominator)*x**i
        return r
    coeffs=lambda p:[F(int(p.coeff(x**i if i else 1).numerator),int(p.coeff(x**i if i else 1).denominator)) for i in range((p.degree() if p else -1)+1)]
    div=lambda p,q: p.exquo(q)
K=int(sys.argv[1])
E=[P([1])]+[P([0]+[F(comb(m-1,j-1),factorial(j)) for j in range(1,m+1)]) for m in range(1,K+1)]
L=[P([1])]; S=[P([1])]
for m in range(1,K+1): L.append(L[-1]+E[m]); S.append(S[-1]+E[m]*E[m])
inv=lambda c:P([F(1,1)*c])
A=[[None]*K for _ in range(K)]
for m in range(1,K+1):
    for n in range(1,K+1):
        if m==n: A[m-1][n-1]=(E[m]*E[m]+P([2])*E[m]*L[m-1])*S[m]-E[m]*E[m]*(E[m]+L[m-1])*(E[m]+L[m-1])
        else: A[m-1][n-1]=P([F(1,m-n)])*(P([m])*L[n-1]*(E[n]+L[n-1])*E[m]*E[m]-P([n])*L[m-1]*(E[m]+L[m-1])*E[n]*E[n])
prev=P([1]); t0=time.time()
for k in range(K):
    c=coeffs(A[k][k]); lo=next(i for i,v in enumerate(c) if v!=0)
    print('leading minor',k+1,'degree',len(c)-1,'lowest power',lo,'all coefficients >=0:',all(v>=0 for v in c),'positive ones',sum(v>0 for v in c),round(time.time()-t0,1),'s',flush=True)
    for i in range(k+1,K):
        for j in range(k+1,K):
            A[i][j]=div(A[k][k]*A[i][j]-A[i][k]*A[k][j],prev)
    prev=A[k][k]
