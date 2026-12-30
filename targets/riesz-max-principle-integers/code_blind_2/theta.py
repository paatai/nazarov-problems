# Curated by Paata Ivanisvili
import numpy as np
from scipy.special import loggamma
T=np.concatenate([np.geomspace(1e-4,1,50),np.geomspace(1.02,300,250)])
def phi(z):
    if z>0: return loggamma(z+1j*T).imag
    return phi(z+1)-np.angle(z+1j*T)   # arg in (0,pi] for z<=0
def Th(s,t,a,k):
    d=s+t
    return phi((k+s+a)/2)+phi((k+t-a)/2)-phi((k-1+a)/2)-phi((k+d+1-a)/2)
def scan(s,t,K=6):
    best=(-9,);low=9
    for a in np.concatenate([[1e-4,1e-3,.01],np.linspace(.05,.95,19),[.99,.999]]):
        for k in range(K):
            v=Th(s,t,a,k); low=min(low,v.min())
            r=(np.pi-v)/(np.pi*np.minimum(1,T))   # margin relative to T for small T
            i=r.argmin()
            if best[0]==-9 or r[i]<best[0]: best=(r[i],a,k,2*T[i])
    return best,low
if __name__=="__main__":
    for (s,t) in [(1.5,2),(2,2),(2,3),(3,2),(2,60),(3,3),(3,8),(3,60),(60,3),(8,3),(4,7),(7,4),(5,6),(6,5),(5.5,5.5),(4,11),(11,4),(5,7),(7,5),(6,6),(4,12),(12,4)]:
        b,l=scan(s,t); print((s,t),"margin %.4f at a=%.4f k=%d tau=%.4f; min Theta=%.2e"%(b+(l,)))
