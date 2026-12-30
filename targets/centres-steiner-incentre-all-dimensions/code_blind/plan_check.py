# Curated by Paata Ivanisvili
# Floating point test of the plan (not a proof): the two final inequalities with the true values of E_m, E'_m.
from math import *
from scipy.integrate import quad
from scipy.optimize import brentq
def S(p,x,y): return quad(lambda t:sin(t)**p,x,y,epsabs=1e-14,epsrel=1e-13)[0]
def c(m): return gamma(m/2)/(sqrt(pi)*gamma((m-1)/2))
def dF(m,a): return cos(a/2)**m-sin(a)*S(m-2,a,(pi+a)/2)
def dP(m,a): return cos(a)**(m-1)-sin(a)*S(m-2,a,a+pi/2)
def F(m,a): t=(pi+a)/2; return 1+c(m)*(sin(a)**(m-1)/(m-1)+cos(a)*S(m-2,a,t)-S(m-2,t,pi))
def P(m,a): return c(m)*(sin(a)**(m-1)/(m-1)+cos(a)*S(m-2,a,a+pi/2))
def E(m):
    a=brentq(lambda x:dF(m,x),1e-9,pi/2); return F(m,a),a
def Ep(m):
    a=pi/6 if dP(m,pi/6)>0 else brentq(lambda x:dP(m,x),1e-9,pi/6); return P(m,a),a
for d in list(range(8,21))+[25,30,40,60,100,150]:
    g=2*c(d)/(d-1); odd=d%2
    Sd=2*sqrt(d) if odd else 2*(d+1)/sqrt(d+2); B2=d+1 if odd else d+3
    e1,a1=E(d-1); e2,a2=E(d); T=c(d-1)*S(d-3,(pi+a1)/2,pi)
    A=1-g*Sd/2*(1-T); f1,b1=Ep(d-1); f2,b2=Ep(d); Ap=1-g*Sd/2*f1
    r1=2*A*e1/(A*A+B2); r2=2*Ap*f1/(Ap*Ap+B2)
    bd=4*sin(a2/2)*tan(a2/2)*(1-c(d-1)/c(d)); bp=tan(b2)**2*(1-c(d-1)/c(d))
    print(d,'a_d=%.2f'%degrees(a2),'dE=%.5f<=%.5f <%.5f'%(e2-e1,bd,r1),' dE\'=%.5f<=%.5f <%.5f'%(f2-f1,bp,r2),'A=%.3f A\'=%.3f'%(A,Ap),e2-e1<=bd<r1 and f2-f1<=bp<r2)
