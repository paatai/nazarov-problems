# Curated by Paata Ivanisvili
# d=1: compare I=int t E[S^2 St]dt with Delta=int_0^{1/2}E S^2 dt and E Var(v|X), atomic measures
import numpy as np, sys
def quantities(x,p,nt=60,nw=1200):
    x=np.asarray(x,float); p=np.asarray(p,float); p=p/p.sum()
    G=np.exp(-(x[:,None]-x[None])**2/2); F=G @ p; e=p @ F; k=p*F/e; Pm=G*p[None]/F[:,None]
    v=(x[:,None]-x[None])**2/2; EV=(k*((Pm*v**2).sum(1)-(Pm*v).sum(1)**2)).sum(); Px=Pm @ x; Dl=(k*x*Px).sum()-(k*Px**2).sum()
    # t integration: Gauss-Legendre in s where t=sin^2(pi s/2)... use t=1/(1+e^{-z})
    zz,ww=np.polynomial.legendre.leggauss(nt); R=9+2*np.log(1+1/ (np.min(np.diff(np.sort(x)))+1e-3)); z=zz*R; ts=1/(1+np.exp(-z)); wt=ww*R*ts*(1-ts)
    lo,hi=x.min()-7,x.max()+7; I=0; D2=0; sh=[]
    for t,w_ in zip(ts,wt):
        # integrate over w: density f_t f_{1-t}; adaptive grid: union of grids around atoms with width sqrt(min(t,1-t))
        sg=np.sqrt(min(t,1-t)); g=np.unique(np.concatenate([np.linspace(lo,hi,nw)]+[xi+sg*np.linspace(-9,9,181) for xi in x])); dw=np.gradient(g)
        def post(t):
            l=-(g[:,None]-x[None])**2/(2*t)+np.log(p)[None]; m=l.max(1,keepdims=True); q=np.exp(l-m); s=q.sum(1); q/=s[:,None]; f=np.log(s)+m[:,0]-0.5*np.log(2*np.pi*t); a=q @ x; V=q @ x**2-a**2; return f,a,np.maximum(V,0)
        f1,m1,V1=post(t); f2,m2,V2=post(1-t); dens=np.exp(f1+f2)*dw; Z=dens.sum(); St=V1/t; S=V2/(1-t)
        ES2=(dens*S**2).sum()/Z; I+=w_*t*(dens*S**2*St).sum()/Z; sh.append((t,ES2))
        D2+=w_*ES2*(t<0.5)
    return EV,Dl,I,D2
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); worst=[]
    print('gaussian-like check two atoms', quantities([0,1.0],[1,1]), quantities([0,0.2],[1,1]), quantities([0,2.5],[1,1]), quantities([0,2.5],[1,1e-3]))
    print('lattice', quantities(np.arange(-12,13)*0.8,np.ones(25)))
    for i in range(n):
        N=rng.integers(2,7); x=np.sort(rng.uniform(0,rng.choice([0.5,1,2,4,8]),N)); p=np.exp(rng.standard_normal(N)*rng.choice([0.3,1,3]))
        EV,Dl,I,D2=quantities(x,p,40,600); worst.append((I/Dl,EV/Dl,D2/Dl,x.round(3).tolist(),p.round(4).tolist()))
    worst.sort(key=lambda r:r[0])
    for r in worst[:8]: print('I/Delta=%.5f EV/Delta=%.5f check=%.5f'%r[:3],r[3],r[4])
