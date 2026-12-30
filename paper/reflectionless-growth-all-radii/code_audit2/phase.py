# Curated by Paata Ivanisvili
# maxima of S_l(eta), formula (2.5): intervals of s with max S_0 > pi, and position of the maximum in l
import numpy as np
from scipy.special import loggamma
from scipy.optimize import brentq, minimize_scalar
def Gam(x,eta):
    x=np.asarray(x,float)
    if np.ndim(x)==0 and x==0: return np.imag(loggamma(1+1j*eta))-np.pi/2
    return np.imag(loggamma(x+1j*eta))
def S(l,eta,d,s):
    return Gam((l+s-1)/2,eta)+Gam((l+d+1-s)/2,eta)-Gam(l/2,eta)-Gam((l+d)/2,eta)
etas=np.concatenate([np.linspace(1e-3,12,2400),np.linspace(12,80,600)])
def mx(l,d,s):
    v=S(l,etas,d,s); i=int(np.argmax(v)); a=etas[max(i-1,0)]; b=etas[min(i+1,len(etas)-1)]
    r=minimize_scalar(lambda e:-S(l,e,d,s),bounds=(a,b),method='bounded',options={'xatol':1e-10}); return max(-r.fun,v[i])
for d in (19,20,21,24,30):
    mid=d/2+1; f=lambda s: mx(0,d,s)-np.pi
    print(d,'max at s=d/2+1:',mx(0,d,mid)/np.pi, end='  ')
    if f(mid)>0:
        lo=brentq(f,5.0,mid,xtol=1e-6); print('interval (%.4f, %.4f)'%(lo,d+2-lo),'symmetric check',f(d+2-lo), end=' ')
    print(' maxima l=0..4 at mid /pi:',[round(mx(l,d,mid)/np.pi,4) for l in range(5)])
# is the maximum always at l=0 ?
bad=[]
for d in range(5,41):
    for s in np.linspace(1.02,d-1.02,40):
        v=[mx(l,d,s) for l in range(0,7)]
        if np.argmax(v)!=0: bad.append((d,round(s,3),int(np.argmax(v)),v[0]/np.pi,max(v)/np.pi))
print('cases with the maximum not at l=0:',len(bad),bad[:5])
print('sup over s for d=19:',max(mx(0,19,s) for s in np.linspace(5,15,201))/np.pi)
