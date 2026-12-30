# Curated by Paata Ivanisvili
# Hostile audit of Theorem 5 (N129, third text): own recomputation of the numbers in Steps 5, 6 and of (6.8). No proof except the monotone cell bound.
import numpy as np
from scipy.integrate import quad
pi=np.pi; Y=5.; v=np.log(21)
K1=lambda t:(t*t-Y*Y)/(t*t+Y*Y)**2/pi; K2=lambda t:2*Y*t/(t*t+Y*Y)**2/pi
l=lambda t: np.log(.5+abs(t)) if abs(t)>=.5 else 0.
inf=np.inf
print("Step 5")
a=Y*2*(quad(lambda t:l(t)*K1(t),Y,50)[0]+quad(lambda t:l(t)*K1(t),50,inf)[0]); d=lambda r: abs((K1(r+1e-6)-K1(r-1e-6))/2e-6)
b=Y*quad(lambda r:d(r)*2*r*np.log((.5+r)/(2*r)),0,.5)[0]; print(" d/dY up : %.5f (<=1.0222), %.6f (<=%.6f), sum %.4f (<=1.992)"%(a,b,.0398/Y**3,a+b+v/pi))
def extra(K,tm,lo,shift):   # Y * int_0^Kmax |L| log(beta/|L|) d lambda over superlevel sets of a unimodal K on (lo,inf); shift=+1/2 right side, -1/2 left side
    from scipy.optimize import brentq
    Km=K(tm); f=lambda u: (lambda t1,t2:(t2-t1)*max(0,np.log(max(t2+shift,1e-300)/(t2-t1))) if not (t1<=-shift<=t2) else 0.)(brentq(lambda t:K(t)-u*Km,lo,tm) if K(lo)<u*Km else lo, brentq(lambda t:K(t)-u*Km,tm,1e7))
    x,w=np.polynomial.legendre.leggauss(400); x=(x+1)/2; w=w/2
    return Y*Km*sum(wi*2*xi*f(xi*xi) for xi,wi in zip(x,w))
s3=np.sqrt(3)
lo1=extra(K1,s3*Y,Y,.5)+extra(K1,s3*Y,Y,-.5); c=Y*2*quad(lambda t:l(t)*abs(K1(t)),0,Y,points=[.5])[0]
print(" d/dY low: extra %.4f (<=0.156), %.4f (<=0.543), sum %.4f (<=1.67)"%(lo1,c,lo1+c+v/pi))
e=Y*(quad(lambda t:l(t)*K2(t),.5,50)[0]+quad(lambda t:l(t)*K2(t),50,inf)[0]); f1=extra(K2,Y/s3,1e-12,.5); f2=extra(K2,Y/s3,1e-12,-.5)
print(" d/dx    : %.4f (<=0.6731), extra %.4f / %.4f (<=0.1395), sum %.4f (<=1.782)"%(e,f1,f2,e+max(f1,f2)+v/pi)); print(" norm of the printed bounds %.4f (<=2.68)"%np.hypot(1.992,1.782))
g=lambda r:1/((r-.5)*np.hypot(r,Y)); A=np.sqrt(.25+Y*Y); print("Step 6: %.4f (<=3.98), %.4f (<=1.15)"%(A*g(.75),A/pi*quad(g,.75,inf)[0]))
print("(6.8), monotone cell bound")
def TA(mu,s,B): return 1+.5*np.log((np.sqrt(4*mu**2+s**2/12)+B/4)*(np.sqrt(4*mu**2+7*s**2/12)+.75*B))
def TL(mu,s,B):
    al=2*mu; ga=s+B; return ((al+ga)*np.log(al+ga)-np.where(al>0,al*np.log(np.maximum(al,1e-300)),0))/ga
best=-9; h=.004
for i in range(int(8/h)):
    s1=i*h; s2=s1+h; em=1+3*s2/(4*pi); e1=np.arange(0,em,h); e2=np.minimum(e1+h,em); mu=1+3*s2/(4*pi)-e1; B=(2.7+mu)/5+3.98*e2+1.15*s2
    val=np.minimum(TA(mu,s2,B),TL(mu,s2,B))-.5*np.log(1+s1*s1/4); j=val.argmax()
    if val[j]>best: best=val[j]; arg=(s1,e1[j])
print(" max over 0<=s<=8: %.5f at (s,e)=(%.3f,%.3f); log 9-0.005 = %.5f"%(best,*arg,np.log(9)-.005))
# s>=8: e=s*e'; mu/s=1/s+3/(4pi)-e', B/s decreasing in s; T-log(s/2) at s=8
ep=np.arange(0,1/8+3/(4*pi),.0005); mu=(1/8+3/(4*pi)-ep); b=2.7/40+mu/5+3.98*(ep+.0005)+1.15; w=np.minimum(TA(8*mu,8.,8*b),TL(8*mu,8.,8*b))-np.log(4.); print(" s>=8: T-log(s/2) <= %.4f (text 2.1135)"%w.max())
# exact T instead of T_A, T_L: how much room is there
def T(mu,s,B): return 1+quad(lambda t:np.log(np.sqrt(4*mu**2+s*s*t*t)+B*t),0,1)[0]
m=max((T(1+3*s/(4*pi)-e,s,(2.7+1+3*s/(4*pi)-e)/5+3.98*e+1.15*s)-.5*np.log(1+s*s/4),s,e) for s in np.arange(0,8.01,.1) for e in np.arange(0,1+3*s/(4*pi),.1)); print(" exact T on a grid: max %.4f at"%m[0],m[1:])
# Section 5
print("Section 5: -int log|sin pi x| arcsine =",-quad(lambda th:np.log(np.sin(pi*np.sin(th)**2)),0,pi/2,points=[1e-3,pi/4])[0]*2/pi," log4+0.11976 =",np.log(4)+.11976)
