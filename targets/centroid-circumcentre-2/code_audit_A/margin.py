# Sign of D_3 - |b_1-c_1| near the extremal bodies (d=3): exact rational arithmetic for K = {0<=t<=1, |y|<=e*l(t), 0<=z<=e^2 t}, l=(1-lam)(1-t)+lam t, all areas in closed form.
from mpmath import mp, mpf, sqrt, quad
mp.dps=40
D3=1-sqrt(mpf(2)/3)
def val(lam,e):
    l0,l1=1-lam,lam; I=lambda j: l0/mpf(j+1)+(l1-l0)/mpf(j+2)      # int t^j l
    c=I(2)/I(1)
    A=2*e*I(0); M=2*e*I(1); q=sqrt(1+e**4)                          # bottom, top
    a=A*(1+q); m=M*(1+q)
    s=2*sqrt(1+(e*(l1-l0))**2)*e**2; a+=s/2; m+=s/3                 # the two sides |y|=e l(t)
    r=2*e*l1*e**2; a+=r; m+=r                                       # the end t=1
    return c-m/a
lam=sqrt(mpf(3)/2)-1
for e in ('0.1','0.01','0.001','0.00001'): print('e=%s: D_3-(c_1-b_1) = %s'%(e,mp.nstr(D3-val(lam,mpf(e)),8)))
