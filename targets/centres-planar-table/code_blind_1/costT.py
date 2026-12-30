# Curated by Paata Ivanisvili
# numerical exploration of the cost T(t1,t2)=q(t1)+q(t2)+2cos((t1+t2)/2)(k+(sin t1+sin t2)/2), |t_i|<kappa=asin k
import numpy as np
from scipy.optimize import brentq
def eta(k,t):
    y0=-np.sin(t)
    if np.sin(t)<=-k/2: return y0
    def f(e):
        c=e*(k-e); return c*(np.arccosh(max(1,(k-y0)/c))-np.arccosh(1/e))-(np.cos(t)-np.sqrt(1-e*e))
    a=max(k/2,y0)+1e-13; b=k-1e-13
    return brentq(f,a,b,xtol=1e-15)
def q(k,t):
    y0=-np.sin(t); e=eta(k,t); c=e*(k-e); F=lambda v:(v*np.sqrt(max(v*v-c*c,0))+c*c*np.arccosh(max(v/c,1)))/2
    a,b=np.arcsin(e),np.arcsin(k); return F(k-y0)-F(k-e)+k*(b-a)+np.cos(b)-np.cos(a)
def dq(k,t):
    z=k+np.sin(t)
    if np.sin(t)<=-k/2: return z
    e=eta(k,t); c=e*(k-e); return -c*np.sin(t)+np.cos(t)*np.sqrt(z*z-c*c)
def chi(k,a,b): return 2*np.cos((a+b)/2)*(k+(np.sin(a)+np.sin(b))/2)
def dchi(k,a,b): s=(a+b)/2; return -np.sin(s)*(k+(np.sin(a)+np.sin(b))/2)+np.cos(s)*np.cos(a)
if __name__=="__main__":
    for k in [.02,.1,.2,.3,.389,.5,.6,.7,.777,.78,.8,.85,.9,.95,.99]:
        K=np.arcsin(k); ts=np.linspace(-K*(1-1e-6),K*(1-1e-6),121); Q=np.array([q(k,t) for t in ts]); dQ=np.array([dq(k,t) for t in ts]); T0=2*q(k,0)+2*k
        A,B=np.meshgrid(ts,ts,indexing='ij'); T=Q[:,None]+Q[None,:]+chi(k,A,B); ok=A+B>=-1e-12
        T1=dQ[:,None]+dchi(k,A,B)
        odd=(dQ-dQ[::-1])[61:]/ts[61:]
        h=1e-4; d2=(dq(k,h)-dq(k,-h))/(2*h)
        print("k=%.3f min(T-T0)=%.2e  min dT/dt1=%.4f  min (q'(t)-q'(-t))/t=%.4f max=%.4f q''(0)=%.4f q'(0)=%.4f num.check q' %.1e"%(k,(T-T0)[ok].min(),T1[ok].min(),odd.min(),odd.max(),d2,dq(k,0),abs((q(k,.3*K+1e-5)-q(k,.3*K-1e-5))/2e-5-dq(k,.3*K))))
