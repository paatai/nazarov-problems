# Curated by Paata Ivanisvili
# Paper audit 1 of N121: random tests of Proposition 2.2 (d = 2: M = perimeter/4 exactly; d = 3, 8: Monte Carlo) and of Lemma 3.1.
import numpy as np, math
from scipy.spatial import ConvexHull
from scipy.optimize import linprog
import sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 3)
N=1500; phi=(np.arange(N)+.5)*(math.pi/2)/N; w=(math.pi/2)/N; C=np.cos(phi); S=np.sin(phi)
def bound(P,lam,v,pbar,c):
    n=P.shape[1]-1
    tau=P @ v; t=-tau.min(); th=lam @ tau**2; y=th/t; m1=(lam*tau) @ (P-np.outer(tau,v)); m=np.linalg.norm(m1)
    J=0
    for k in np.linspace(0,1,11):
        r=max(0,1-th+k*th*(y-t)-k*k*m*m); V=th*(1-k*y)*(1+k*t)
        J=max(J,.5*w*np.maximum(t*C,k*th*C+np.sqrt(np.maximum(0,r*S*S-V*C*C))).sum())
    A=.5*w*np.maximum(c*C,np.sqrt(np.maximum(0,S*S-th))).sum()
    D=.5*w*np.maximum(np.maximum(c*C,np.sqrt(np.maximum(0,m*m/th*S*S-th*C*C))),.5*((c+y)*C+(m/t-math.sqrt(max(0,1-t*t))/n)*S)).sum()
    return J+max(A,D), m<=t*math.sqrt(max(0,1-y*y))+1e-9
def sample(d,N0):
    while True:
        P=rng.normal(size=(N0,d))
        if rng.random()<.6: P[:, 0]*=rng.choice([3,10,30])
        P/=np.linalg.norm(P,axis=1)[:,None]
        res=linprog(rng.normal(size=N0),A_eq=np.vstack([P.T,np.ones(N0)]),b_eq=np.r_[np.zeros(d),1],bounds=(0,None))
        if res.status==0:
            lam=res.x; k=lam>1e-9; 
            return P[k],lam[k]/lam[k].sum()
def test(d,num,MC=0):
    worst=9; bad=0
    if MC: G=rng.normal(size=(MC,d)); G=np.vstack([G,-G])
    for _ in range(num):
        P,lam=sample(d,rng.integers(d+1,d+5))
        v=rng.normal(size=d); 
        if rng.random()<.5: v=v*0.1+P[0]
        v/=np.linalg.norm(v); tau=P @ v; i=tau.argmin(); 
        if tau[i]>-1e-3: continue
        pb=P[i]; pbp=pb-(pb @ v)*v; n=d-1
        cmax=math.sqrt(max(0,1-(pbp @ pbp)/n**2)); c=cmax*(1 if rng.random()<.5 else rng.random()); q=c*v-pbp/n
        X=np.vstack([P,q])
        if d==2: 
            try: M=ConvexHull(X).area/4
            except Exception: continue
            err=0
        else:
            H=(G @ X.T).max(1); H=.5*(H[:MC]+H[MC:]); M=math.sqrt(math.pi/2)*H.mean(); err=4*math.sqrt(math.pi/2)*H.std()/math.sqrt(MC)
        b,okm=bound(P,lam,v,pb,c)
        worst=min(worst,M-b+err); bad+= (M+err+1e-6<b) or (not okm)
    print("Proposition 2.2, d = %d: %d random sets, violations %d, smallest M - bound (+ 4 standard errors) %.5f"%(d,num,bad,worst))
test(2,4000); test(3,400,60000); test(8,400,60000)
