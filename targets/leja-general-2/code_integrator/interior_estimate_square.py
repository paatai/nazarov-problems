# Curated by Paata Ivanisvili
# Test of (7.3) in Lemma 7.1 on the unit square: U - (1/2)log(1+h^2/t^2) <= C h eta/t^2 for x inside the square.
import numpy as np, os
here = os.path.dirname(os.path.abspath(__file__))
src=open(here + '/far_reference_square.py').read(); exec(src[:src.index("def run(")])
rng=np.random.default_rng(1)
def run(rho,fr):
    c=[0,1,1+1j,1j]; sm=1e-4*rho
    P=[side(c[0],c[1],[(0,sm),(rho,.02*fr*rho),(1,1e-4)]),side(c[1],c[2],[(0,1e-4),(1,1e-4)]),side(c[2],c[3],[(0,1e-4),(1,1e-4)]),side(c[3],c[0],[(0,1e-4),(1,sm)])]
    a=np.concatenate([p[:-1] for p in P]); b=np.concatenate([p[1:] for p in P]); mid=(a+b)/2; n=len(mid)
    A=np.zeros((n+1,n+1))
    for i in range(n): A[i,:n]=seglog(mid[i],a,b)
    A[:n,n]=1; A[n,:n]=1
    h=fr*rho; y=rho+0j; qm=y+1j*h; qp=y-1j*h
    w=np.linalg.solve(A,np.append(np.log(abs(mid-qm)),1.0))[:n]
    x=[]
    for _ in range(4000):
        t=np.exp(rng.uniform(np.log(.2*h),np.log(1.2))); ph=rng.uniform(0,np.pi) if rng.random()<.5 else np.pi*rng.choice([0,1])+rng.choice([1,-1])*10**rng.uniform(-3,-.5)
        z=y+t*np.exp(1j*ph)
        if .0005*rho<z.imag<1-.001 and .0005*rho<z.real<1-.001: x.append(z)
    for _ in range(2000):   # close to the other side at the corner
        z=10**rng.uniform(-3.5,-.5)*rho+1j*np.exp(rng.uniform(np.log(.05*rho),0))
        if z.imag<.999: x.append(z)
    x=np.array(x); t=abs(x-y); eta=np.minimum.reduce([x.real,1-x.real,x.imag,1-x.imag])
    pot=np.array([np.dot(w,seglog(z,a,b)) for z in x])
    U=.5*np.log(abs(x-qp))+.5*pot-np.log(t)
    r=(U-.5*np.log(1+h*h/t**2))/(h*eta/t**2); far=t>=.5*rho
    print('rho %.3f h/rho %.2f  max ratio C = %.3f  (t>=rho/2: %.3f)'%(rho,fr,r.max(),r[far].max()))
for rho in [.2,.05,.01]:
    for fr in [.1,.03]: run(rho,fr)
