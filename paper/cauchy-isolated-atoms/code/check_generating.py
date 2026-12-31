# Curated by Paata Ivanisvili
# Exact test (rational arithmetic) of Lemma 7.1 of Paper III, formula (7.3), for random jets at x_0 (pole) and at two points:
# -T_y'(u)T_{y'}'(v)/(T_y(u)-T_{y'}(v))^2 = -delta/(u-v)^2 + sum gamma_{y,l;y',m} u^{l-1}v^{m-1}, gamma = l [r_A(T)]_{y,l}, A = q_{y'}^{-m}.
from fractions import Fraction as F
import random
import sympy as sp
random.seed(5)
N=3; L=2*N+1
u,v,w=sp.symbols('u v w')
def R(): return sp.Rational(random.randint(-5,5),random.randint(1,4))
def nz():
    r=R()
    while r==0: r=R()
    return r
T0=lambda q,b=[R() for _ in range(L)]: 1/q+sum(b[l-1]*q**l for l in range(1,L+1))
bA=[sp.Rational(2)]+[nz()]+[R() for _ in range(L-1)]
bB=[sp.Rational(-3)]+[nz()]+[R() for _ in range(L-1)]
TA=lambda q: sum(bA[l]*q**l for l in range(L+1))
TB=lambda q: sum(bB[l]*q**l for l in range(L+1))
pts=[('x0',T0,None),('a',TA,bA[0]),('b',TB,bB[0])]
def rat(j,m):
    """r_A with polar part q^{-m} at the point j: polynomial in w (pole at oo) or in 1/(w-b0)"""
    name,T,b0=pts[j]
    q=sp.symbols('q')
    x=T(q) if b0 is None else 1/(T(q)-b0)
    # x = c/q+..., find coefficients of a polynomial p with p(x) = q^{-m}+O(1)
    ser=[sp.Integer(1)]
    xs=sp.series(sp.together(x*q),q,0,m+2).removeO()   # x = xs/q
    pw=[sp.Integer(1)]
    for k in range(1,m+1): pw.append(sp.series(sp.expand(pw[-1]*xs),q,0,m+2).removeO())
    target={-m:sp.Integer(1)}
    coeffs={}
    cur={}
    rem=[sp.Integer(0)]*(m+1)  # rem[i] = coefficient of q^{-i} still to be produced
    rem[m]=sp.Integer(1)
    for k in range(m,0,-1):
        lead=sp.expand(pw[k]).coeff(q,0)
        c=rem[k]/lead
        coeffs[k]=c
        for i in range(k,0,-1):
            rem[i]-=c*sp.expand(pw[k]).coeff(q,k-i)
    X=w if b0 is None else 1/(w-b0)
    return sum(c*X**k for k,c in coeffs.items())
ok=True
gam={}
for j in range(3):
    for m in range(1,N+1):
        r=rat(j,m)
        for i in range(3):
            name,T,b0=pts[i]
            q=sp.symbols('q')
            e=sp.together(r.subs(w,T(q)))
            if i==j: e=sp.together(e-q**(-m))
            s=sp.series(e,q,0,N+1).removeO()
            for l in range(1,N+1): gam[(i,l,j,m)]=l*sp.expand(s).coeff(q,l)
for i in range(3):
    for j in range(3):
        for l in range(1,N+1):
            for m in range(1,N+1):
                if gam[(i,l,j,m)]!=gam[(j,m,i,l)]: ok=False; print('not symmetric',i,l,j,m)
print('symmetric:',ok)
# the identity itself: compare at small numbers with high precision
import mpmath as mp
mp.mp.dps=60
def num(i,j,uu,vv):
    Ti=sp.lambdify(u,pts[i][1](u),'mpmath'); Tj=sp.lambdify(v,pts[j][1](v),'mpmath')
    dTi=sp.lambdify(u,sp.diff(pts[i][1](u),u),'mpmath'); dTj=sp.lambdify(v,sp.diff(pts[j][1](v),v),'mpmath')
    lhs=-dTi(uu)*dTj(vv)/(Ti(uu)-Tj(vv))**2
    rhs=sum(mp.mpf(sp.Rational(gam[(i,l,j,m)]).p)/sp.Rational(gam[(i,l,j,m)]).q*uu**(l-1)*vv**(m-1) for l in range(1,N+1) for m in range(1,N+1))
    if i==j: rhs-=1/(uu-vv)**2
    return abs(lhs-rhs)
for i in range(3):
    for j in range(3):
        a=num(i,j,mp.mpf('1e-3'),mp.mpf('0.6e-3')); b=num(i,j,mp.mpf('1e-4'),mp.mpf('0.6e-4'))
        print(pts[i][0],pts[j][0],mp.nstr(a,3),mp.nstr(b,3),'order about',mp.nstr(mp.log(a/b)/mp.log(10),3) if b>0 else '')
