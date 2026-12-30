# Curated by Paata Ivanisvili
# explicit bound: E/(pi L W) <= min{1+h, max(r1, r2)} + o(1), L=1, l1=s/(1+s), l2=1/(1+s)
import numpy as np
from scipy.optimize import minimize_scalar, brentq
lc=lambda a: np.log(1/np.tan(a/2))
def r1(h): return (1+2*h)/np.pi*lc(np.pi*h/(1+2*h))
def r2(s,h):
    l1=s/(1+s);l2=1/(1+s)
    def f(t):
        A=(1-t)/2+t*l1;C=(1-t)*h-t*l1
        if C<=1e-12: return 9.
        return l2-A/2+(A+C)/np.pi*lc(np.pi/2*C/(A+C))
    tm=h/(h+l1); ts=np.linspace(0,tm*(1-1e-6),400); v=[f(t) for t in ts]; i=int(np.argmin(v)); a=ts[max(i-1,0)];b=ts[min(i+1,399)]
    r=minimize_scalar(f,bounds=(a,b),method='bounded',options={'xatol':1e-12}); return min(r.fun,v[i])
R=lambda s,h: max(r1(h),r2(s,h))
if __name__=="__main__":
    print('r1:',[(h,round(r1(h),4)) for h in (.5,.25,.15,.1,.07,.05,.04,.03,.02)])
    for s in (1e-4,.01,.05,.1,.2,.3,.5,.7,1.):
        print('s',s,[(h,round(r2(s,h),4)) for h in (.5,.3,.25,.2,.15,.12,.1,.07,.05,.03)],'h_c: %.4f'%brentq(lambda h:R(s,h)-1,.005,.6),'max min(1+h,R): %.4f at h=%.4f'%(lambda hh:(1+hh,hh))(brentq(lambda h:R(s,h)-1-h,.002,.6)))
    ss=np.exp(np.linspace(np.log(1e-5),0,60)); hc=[brentq(lambda h:R(s,h)-1,.004,.6) for s in ss]; hx=[brentq(lambda h:R(s,h)-1-h,.002,.6) for s in ss]; print('sup h_c %.5f at s=%.5f ; sup crossing 1+h: %.5f at s=%.5f'%(max(hc),ss[int(np.argmax(hc))],1+max(hx),ss[int(np.argmax(hx))]))
