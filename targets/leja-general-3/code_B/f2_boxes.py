# Curated by Paata Ivanisvili
# Verification of (F2) of constructor_B10 for 2 <= s <= 60, 0 <= x <= 1/2 on boxes, with monotone enclosures.
# r = n/d, n = exp(-s x)+x Q_s(x), d = 1+2 c x+x R(x), Q_s(0)=2c.  R,R',R'',Q_s,Q_s',Q_s'' are increasing in x (power series with positive
# coefficients), Q_s,Q_s',Q_s'',c are decreasing in s, exp(-s x) is decreasing in both.  Rounding errors: all bounds are relaxed by 1e-9.
import numpy as np
from scipy.special import digamma, polygamma
g=np.euler_gamma
R=lambda x:-2*g-digamma(1+x)-digamma(1-x)
R1=lambda x:polygamma(1,1-x)-polygamma(1,1+x)
R2=lambda x:-polygamma(2,1+x)-polygamma(2,1-x)
def Q(s,x):
    q0=0;q1=0;q2=0
    for i in range(1,24):
        for sg in (1,-1):
            b=i+sg*x; e=np.exp(-s*b)/b
            q0=q0+e; q1=q1-sg*(s+1/b)*e; q2=q2+(s*s+2*s/b+2/b**2)*e
    return q0,q1,q2
nx=1000; ratio=1.0015
xs=np.linspace(0,0.5,nx+1); x0=xs[:-1]; x1=xs[1:]
R_lo,R_hi=R(x0),R(x1); R1_lo,R1_hi=R1(x0),R1(x1); R2_lo,R2_hi=R2(x0),R2(x1)
s=2.0; worst=9; ws=None; cnt=0; tab={}
while s<60:
    s0=s; s1=min(s*ratio,60.0); 
    c_hi=-np.log1p(-np.exp(-s0)); c_lo=-np.log1p(-np.exp(-s1))
    q0h,q1h,q2h=Q(s0,x1); q0l,q1l,q2l=Q(s1,x0)
    E_hi=np.exp(-s0*x0); E_lo=np.exp(-s1*x1)
    n_hi=E_hi+x1*q0h; n_lo=E_lo+x0*q0l
    mn1_lo=s0*np.exp(-s0*x1)                      # lower bound of s exp(-s x) for s in [s0,s1]
    mn1_lo=np.minimum(s0*np.exp(-s0*x1),s1*np.exp(-s1*x1))-q0h-x1*q1h
    n2_lo=np.minimum(s0**2*np.exp(-s0*x1),s1**2*np.exp(-s1*x1))+2*q1l+x0*q2l
    d_lo=1+2*c_lo*x0+x0*R_lo; d_hi=1+2*c_hi*x1+x1*R_hi
    d1_lo=2*c_lo+R_lo+x0*R1_lo; d1_hi=2*c_hi+R_hi+x1*R1_hi
    d2_hi=2*R1_hi+x1*R2_hi
    mid=np.where(mn1_lo>=0,2*mn1_lo*d1_lo*d_lo,2*mn1_lo*d1_hi*d_hi)
    N=n2_lo*d_lo**2+mid-n_hi*d2_hi*d_hi+2*n_lo*d1_lo**2-1e-9
    assert N.min()>0,(s0,x0[N.argmin()],N.min())
    L=N/d_hi**3*np.exp(s0*x0)/s1**2
    if L.min()<worst: worst=L.min(); ws=(s0,x0[L.argmin()])
    cnt+=nx; s=s1
print("boxes",cnt,"lower bound of r'' exp(s x)/s^2 on all boxes: %.4f"%worst,"near (s,x)=",ws)
