# Curated by Paata Ivanisvili
# Test of the coefficients (6.4) for SU(3): second differences of W computed from the Harish-Chandra formula (6.1); floating point.
import numpy as np
th=lambda k,e:k*np.pi/3+(-1)**k*e
def S(psi,t,e): return 4/(np.cos(3*t)*np.cos(3*e))*sum((-1)**k*psi(np.cos(t-th(k,e))) for k in range(6))
plus=lambda t,e,tau:S(lambda s:np.maximum(s-tau,0)**4/24,t,e)
P=lambda t,e,tau:S(lambda s:np.maximum(s-tau,0)**3/6,t,e)
f=lambda t,e:S(lambda s:s**3*abs(s)/24,t,e)
def W(t,tp,e,tau):
    a=tp-t; h=1e-5; d=(plus(t+h,e,tau)-plus(t-h,e,tau))/(2*h)
    return .5*f(tp,e)-(np.cos(a)*(plus(t,e,tau)+tau*P(t,e,tau))+np.sin(a)*d)
for t,tp in ((0.1,-0.3),(-0.35,0.2),(0.4,0.45),(0.2,np.pi/6-1e-4),(0.3,-0.52)):
    a=tp-t; e=0.02; W0=W(t,tp,0,0)
    n=lambda x,y:W(t,tp,x,y)+W(t,tp,-x,-y)-2*W0
    print('theta %.2f theta\' %.4f: c %.5f / %.5f   b %.5f / %.5f   D %.5f / %.5f'%(t,tp,n(0,e)/e**2,np.cos(tp)/np.cos(t)**2,(n(e,e)-n(e,-e))/(4*e*e),-np.sin(a)/(2*np.cos(t)**2),n(e,0)/e**2,9/16*np.sin(a)**2/(np.cos(tp)*np.cos(t)**2)))
