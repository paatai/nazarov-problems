# Curated by Paata Ivanisvili
# Proposition 6.15: P_K - M_K = (1 + O(eps)) V_f/2 with a RELATIVE error, eps = C^2-norm of f; d = 3, 4, 5, also for high degrees at a fixed C^2-norm.
import numpy as np,sys
from bodies import *
rng=np.random.default_rng(1)
def c2(terms,d):
    U=rng.normal(size=(4000,d));U/=np.linalg.norm(U,axis=1)[:,None]; v,g,h=Body(terms).H(U); f=v.real-1; T=g.real-U*(v.real)[:,None]; A=h.real-(np.eye(d)[None]-U[:,:,None]*U[:,None,:])*v.real[:,None,None]
    return (abs(f)+np.linalg.norm(T,axis=1)+np.linalg.norm(A,axis=(1,2),ord=2)).max()
def main():
    # check of the code: section area for d=3 from boundary points x(v)=grad H(v) (no support functions of sections)
    K=Body([(.02,null(rng,3),3),(.015,null(rng,3),4),(.01,null(rng,3),5)]); X,W=sphere(2,64); s=.03
    th=2*np.pi*np.arange(4000)/4000; q=np.zeros(4000)
    for it in range(50):
        V=np.stack([np.cos(th),np.sin(th),q],1); v,g,h=K.H(V); q=q-((g[:,2]-s)/h[:,2,2]).real
    B=K.H(np.stack([np.cos(th),np.sin(th),q],1))[1].real; Bx,By=B[:,0],B[:,1]
    # spectral derivative of the closed curve
    def der(y): c=np.fft.fft(y);k=np.fft.fftfreq(len(y),1/len(y)); return np.fft.ifft(1j*k*c).real
    area=.5*(Bx*der(By)-By*der(Bx)).sum()*2*np.pi/4000
    print('code check: section area from boundary points %.13f, from h_s %.13f, heights of the points: max|x3-s| %.1e'%(area,section(K,X,W,s)[0].real,abs(B[:,2]-s).max()))
    for d,m in ((3,60),(4,26),(5,14)):
        X,W=sphere(d-1,m)
        for degs in ((3,),(1,2,3),(3,4,5,6)):
            base=[(rng.normal()+1j*rng.normal(),null(rng,d),k) for k in degs for _ in range(2)]; n0=c2(base,d); out=[]
            for eps in (.1,.05,.025,.0125):
                T=[(c*eps/n0,a,k) for c,a,k in base]; K=Body(T); P,b=projection(K,X,W); b=b.real; Vf=(W*b*b).sum()-(W*b).sum()**2/W.sum(); M,s=critical(K,X,W,(W*b).sum()/W.sum()); out.append(((P-M).real/(Vf/2)-1)/eps)
            print('d=%d degrees %-12s ((P-M)/(V/2)-1)/eps for eps=.1,.05,.025,.0125: %s'%(d,degs,' '.join('%.4f'%o for o in out)),flush=True)
if __name__=="__main__": main()
