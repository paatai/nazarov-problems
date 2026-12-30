# Curated by Paata Ivanisvili
# Bodies of revolution: K={|z|<=z(r), r<=1}, Y=-z'(r), m=r^2 uniform on [0,1]; B(s)=E sqrt(Y^2-s^2)_+ ; Q=int_0^inf B^2 C ds, C=E (Y^2-s^2)_+^(-1/2)
# |Pi K| = 16 pi Q, |K| = pi E sqrt(m) Y.  Test: sqrt(Q) convex in Y?
import numpy as np, sys, time
gx,gw=np.polynomial.legendre.leggauss(24); gx=(gx+1)/2; gw=gw/2
def Q(Y,p):
    o=np.argsort(Y); Y=Y[o]; p=p[o]; Z=np.concatenate([[0],np.unique(Y[Y>0])]); tot=np.pi/2*np.sum(p[Y<=0])*np.dot(p,Y)**2
    for a,b in zip(Z[:-1],Z[1:]):
        th=gx*np.pi/2; s=a+(b-a)*np.sin(th)**2; ds=(b-a)*2*np.sin(th)*np.cos(th)*np.pi/2*gw
        D=Y[None]**2-s[:,None]**2; ok=Y[None]>(a+b)/2; D=np.where(ok,D,1.); B=(np.sqrt(np.maximum(D,0))*ok) @ p; C=(ok/np.sqrt(np.maximum(D,1e-300))) @ p
        tot+=np.sum(ds*B*B*C)
    return tot
if __name__=="__main__":
    n=400; m=(np.arange(n)+.5)/n; p=np.ones(n)/n; Y=np.sqrt(m/(1-m)); 
    V=np.pi*np.sum(p*np.sqrt(m)*Y); N=16*np.pi*Q(Y,p); print('ball: |K|',V,4*np.pi/3,'|N|',N,np.pi**3*4*np.pi/3,'P',N/V**2,3*np.pi**2/4)
    rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2]); t0=time.time(); k=0; worst=9
    while time.time()-t0<T:
        n=int(rng.integers(2,9)); p=rng.dirichlet(np.ones(n)*rng.choice([.3,1,3])); 
        Y0=np.sort(np.exp(rng.normal(size=n)*rng.choice([.3,1,2]))); Y1=np.sort(np.exp(rng.normal(size=n)*rng.choice([.3,1,2])))
        if rng.random()<.3: Y0[:rng.integers(1,n)]=0
        if rng.random()<.3: Y1[:rng.integers(1,n)]=0
        q0,q1=np.sqrt(Q(Y0,p)),np.sqrt(Q(Y1,p)); Y0/=q0; Y1/=q1; g=1-np.sqrt(Q((Y0+Y1)/2,p)); k+=1
        if g<worst: worst=g; print(k,'gap',g,p.round(3),Y0.round(3),Y1.round(3),flush=True)
    print('tests',k,'worst',worst)
