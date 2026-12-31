# Curated by Paata Ivanisvili
# Certified version of f2_boxes.py: (F2) of constructor_B10, r_s''(x) >= 0.3 s^2 exp(-s x), for 2 <= s <= 60, 0 <= x <= 1/2.
# r = n/d, n = exp(-s x)+x Q_s(x), d = 1+2 c x+x R(x).  r'' d^3 = n'' d^2 - 2 n' d' d - n d'' d + 2 n d'^2.
# Monotonicity used: R,R',R'',Q,Q',Q'' increase in x (power series with coefficients >= 0); Q,Q',Q'',c decrease in s; exp(-s x) decreases
# in s and x; s exp(-s x), s^2 exp(-s x) are unimodal in s, so their minimum over an s-interval is at an end point.
# Rigour: (1) all transcendental inputs (exp, log, zeta values) are balls (arb, 80 bits); their midpoints are rounded to doubles; the relative
# error of every input is checked to be <= 2^-52.  (2) The rest is +,*,/ in IEEE double precision (each correctly rounded, relative error
# <= 2^-53).  Every quantity below is a sum of products of positive inputs with at most 150 operations, so its relative error is
# < 200*2^-52 < 5e-14; it is widened by the factor 1-E or 1+E, E = 1e-13, before it is used.  Differences are formed only from widened numbers and
# are lowered by E*(sum of absolute values).  (3) Tails of series are bounded explicitly.  No underflow: all exponents are > -120 in absolute terms.
import sys, time
import numpy as np
from flint import arb, ctx
ctx.prec=80
E=1e-13
def dbl(b):                       # nearest double of a ball with a check of its relative accuracy
    assert b.rel_accuracy_bits()>=60
    return float(b.mid())
nx=1000; ratio=1.0015
xs=np.linspace(0,0.5,nx+1); assert xs[0]==0 and xs[-1]==0.5 and np.all(np.diff(xs)>0)
S=[2.0]
while S[-1]<60: S.append(min(S[-1]*ratio,60.0))
assert S[-1]==60.0
K=60; zet=[None]+[arb(2*k+1).zeta() for k in range(1,K+1)]
def Rs(x):
    x=arb(x); r=arb(0); r1=arb(0); r2=arb(0)
    for k in range(1,K+1):
        z=2*zet[k]; r+=z*x**(2*k); r1+=z*2*k*x**(2*k-1); r2+=z*2*k*(2*k-1)*x**(2*k-2)
    return r,r1,r2
tailR=1e-25                       # sum_{k>60} 2 zeta(2k+1) 2k(2k-1) 2^-(2k-2) < 1e-30
R=np.zeros(nx+1);R1=np.zeros(nx+1);R2=np.zeros(nx+1)
for j,x in enumerate(xs):
    r,r1,r2=Rs(float(x))
    R[j]=0. if x==0 else dbl(r); R1[j]=0. if x==0 else dbl(r1); R2[j]=dbl(r2)
R_l,R_u=R*(1-E),R*(1+E)+tailR; R1_l,R1_u=R1*(1-E),R1*(1+E)+tailR; R2_u=R2*(1+E)+tailR
h=arb(1)/2; a0,a1,a2=Rs(0.5)      # constants used by hand for s >= 60
assert 1+h*a0+arb('1e-20')<arb('1.39') and a0+h*a1+arb('1e-20')<arb('3.1') and 2*a1+h*a2+arb('1e-20')<arb('16.9')
print("R(1/2),R'(1/2),R''(1/2) =",a0,a1,a2)
def level(s):
    Ep=np.array([dbl((-(arb(s)*arb(float(x)))).exp()) for x in xs]); Em=np.array([dbl((arb(s)*arb(float(x))).exp()) for x in xs])
    c=dbl(-((-((-arb(s)).exp())).log1p()))
    I=1
    while s*(I+0.5)<46: I+=1
    q0=np.zeros(nx+1);p1=np.zeros(nx+1);m1=np.zeros(nx+1);q2=np.zeros(nx+1)
    for i in range(1,I+1):
        e=dbl((-(arb(s)*i)).exp()); u=1/(i-xs); w=1/(i+xs); Tm=e*Em*u; Tp=e*Ep*w
        q0+=Tm+Tp; p1+=(s+u)*Tm; m1+=(s+w)*Tp; q2+=(s*s+2*s*u+2*u*u)*Tm+(s*s+2*s*w+2*w*w)*Tp
    # tail i>I: < 2 (s^2+2s+2) exp(-s(I+1/2))/(1.5(1-exp(-2))) < 1e-15 for Q,Q',Q'' (all tails are >= 0)
    q1=p1-m1; w1=E*(p1+m1)
    return dict(s=s,Ep=Ep,Em=Em,c=c,q0l=q0*(1-E),q0u=q0*(1+E)+1e-15,q1l=np.maximum(q1-w1,0),q1u=np.maximum(q1+w1,0)+1e-15,q2l=q2*(1-E))
t0=time.time(); worst=9.; ws=None; cnt=0
A=level(S[0])
x0,x1=xs[:-1],xs[1:]
d_need={}
for k in range(len(S)-1):
    B=level(S[k+1]); s0,s1=A['s'],B['s']
    cu=A['c']*(1+E); cl=B['c']*(1-E)
    q0h,q1h=A['q0u'][1:],A['q1u'][1:]; q0l,q1l,q2l=B['q0l'][:-1],B['q1l'][:-1],B['q2l'][:-1]
    nh=(A['Ep'][:-1]+x1*q0h)*(1+E); nl=(B['Ep'][1:]+x0*q0l)*(1-E)
    m=np.minimum(s0*A['Ep'][1:],s1*B['Ep'][1:])*(1-E); g=(q0h+x1*q1h)*(1+E)
    mn=m-g-E*(m+g)
    n2=(np.minimum(s0*s0*A['Ep'][1:],s1*s1*B['Ep'][1:])+2*q1l+x0*q2l)*(1-E)
    dl=(1+2*cl*x0+x0*R_l[:-1])*(1-E); dh=(1+2*cu*x1+x1*R_u[1:])*(1+E)
    d1l=(2*cl+R_l[:-1]+x0*R1_l[:-1])*(1-E); d1h=(2*cu+R_u[1:]+x1*R1_u[1:])*(1+E); d2h=(2*R1_u[1:]+x1*R2_u[1:])*(1+E)
    mid=np.where(mn>=0,2*mn*d1l*dl*(1-E),2*mn*d1h*dh*(1+E))
    pos=(n2*dl*dl+2*nl*d1l*d1l)*(1-E); neg=nh*d2h*dh*(1+E)
    N=pos-neg+mid-E*(pos+neg+np.abs(mid))
    assert N.min()>0
    L=N/(dh*dh*dh)/(s1*s1)*A['Em'][:-1]*(1-E)
    if L.min()<worst: worst=L.min(); ws=(s0,float(x0[L.argmin()]))
    cnt+=nx; A=B
assert worst>=0.3
print("boxes",cnt,"certified lower bound of r'' exp(s x)/s^2: %.6f"%worst,"attained near (s,x) =",ws,"time %.0f s"%(time.time()-t0))
