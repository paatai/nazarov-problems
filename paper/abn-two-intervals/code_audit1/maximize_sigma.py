# Curated by Paata Ivanisvili
# Theorem 1.1: maximize ||P_Sigma P_E||^2 over Sigma for fixed E = two intervals of length c (alternating superlevel sets, many starts)
import numpy as np
from functions import gl
def lam0(T,n=60):
    t,w=gl(-.5,.5,n); r=np.sqrt(w); return np.linalg.eigvalsh(r[:,None]*T*np.sinc(T*(t[:,None]-t[None,:]))*r[None,:])[-1]
def run(c,gap,S,rng,L=40.,h=.002,it=60):
    t1,w1=gl(-c,0,24); t2,w2=gl(gap,gap+c,24); t=np.concatenate([t1,t2]); w=np.concatenate([w1,w2]); r=np.sqrt(w); xi=np.arange(-L/2,L/2,h)+h/2; Ex=np.exp(-2j*np.pi*np.multiply.outer(xi,t))*r[None,:]
    m=int(round(S/h)); k=rng.integers(1,7); cen=rng.uniform(-S*1.5,S*1.5,k); val=-np.min(abs(xi[:,None]-cen[None,:])/rng.uniform(.3,1,k)[None,:],axis=1); sel=np.argsort(val)[-m:]; best=0
    for _ in range(it):
        A=Ex[sel]*np.sqrt(h); ev,V=np.linalg.eigh(A.conj().T @ A); lam=ev[-1]; F=abs(Ex @ V[:,-1])**2; new=np.argsort(F)[-m:]
        if lam<=best+1e-13: break
        best=lam; sel=new
    s=np.sort(sel); return best,1+np.sum(np.diff(s)>1)
if __name__=="__main__":
    rng=np.random.default_rng(3)
    for c,S in ((.5,1.),(.5,2.)):
        l0=lam0(2*c*S)
        for gap in (0.,.02,.1,.3,1.,3.):
            res=[run(c,gap,S,rng) for _ in range(25)]; b=max(res); print('T=%.1f gap/c=%.2f: 1-lam0=%.6e  min over Sigma of 1-norm^2=%.6e  ratio %.4f  (components of best Sigma: %d)'%(2*c*S,gap/c,1-l0,1-b[0],(1-b[0])/(1-l0),b[1]),flush=True)
