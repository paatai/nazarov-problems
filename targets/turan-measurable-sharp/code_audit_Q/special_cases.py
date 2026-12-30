# Curated by Paata Ivanisvili
# Special cases for (star) and Theorem Q: very long intervals (h|I| large), E close to I, E = I, degenerate factors, the Example E_delta
import numpy as np
from math import *
def V(M): return np.sin((np.arange(M)+.5)*pi/(2*M))**2
def D(iv,d,x,r,M=200000):
    iv=np.array(iv,float); a=iv[:,0]; l=iv[:,1]-iv[:,0]; c=np.concatenate([[0],np.cumsum(l)]); be=c[-1]
    y=be*V(M); k=np.minimum(np.searchsorted(c,y,side='right')-1,len(a)-1); t=a[k]+(y-c[k])
    g=((1-r)**2+4*r*np.sin(pi*(t-x)/d)**2)/((1-r)**2+4*r*np.sin(pi*(1-x)/d)**2)
    return .5*np.mean(np.log(np.maximum(g,1e-300)))-log(be/4)
print('long intervals, F = intervals of half length w around all zeros, or F=[0,1]; D must be >= 0:')
for m in (50,200,1000):
    d=1/(m-.5); x=1-d/2; Z=x-d*np.arange(m)
    out=[D([(max(z-w*d,0),min(z+w*d,1)) for z in Z[::-1]],d,x,1.) for w in (1e-6,1e-3,.05,.2,.4)]+[D([(0,1)],d,x,1.)]
    print('  m=%4d:'%m,' '.join('%.4f'%o for o in out),'  (small sets, uniform weight, m large: limit log 4 - 1 - log(2/pi) = %.4f)'%(log(4)-1-log(2/pi)))
print('E close to I, two zeros at distance d, F=[0,1] minus a gap around t=1 or none:')
for d in (.5,.6,.65,.7,.8,1.,1.9):
    print('  d=%.2f:'%d,' '.join('%.4f'%D([(0,1-g)],d,1-z*d,1.) for g in (0,.01,.05) for z in (.3,.5)))
print('polynomial limit h->0 (the extremal case m=1): D for F=[0,b], zero at b/2 and at b:')
for b in (.5,.1,.01,.001): print('  b=%.3f: %.5f %.5f'%(b,D([(0,b)],1e4,b/2,1.),D([(0,b)],1e4,b,1.)))
print('no real zeros (r != 1), h large and small:',' '.join('%.3f'%D([(.1,.3),(.7,.72)],d,.2,r) for d in (.05,.5,5) for r in (.01,.7,.99,1.5,30)))
# Example E_delta, p=sin(pi t), t0=1/2 is an interior point: the measure of Step 1 (split at t0) against the arcsine measure of the whole set
for de in (.1,.01,.001):
    M=200000; v=V(M); t=de/2*v; one=-np.mean(np.log(np.sin(pi*t)))          # both halves give the same value by symmetry
    s=de*v; whole=-np.mean(np.log(np.sin(pi*np.where(s<de/2,s,1-de+s))))
    print('  Example delta=%.3f: -int log|p| dmu = %.4f (split at t0), %.4f (whole set); log(4/delta) = %.4f'%(de,one,whole,log(4/de)))
