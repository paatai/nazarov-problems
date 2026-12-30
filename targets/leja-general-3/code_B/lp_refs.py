# Curated by Paata Ivanisvili
# LP: references z_c (one per dyadic cell and ray); is there a probability measure pi on them with sum pi_c log|z_c-x| <= log|x| for all x on the rays beyond lam*(nearest reference)?
import numpy as np, sys
from scipy.optimize import linprog
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def test(angles,K,lam=0.8,beta=2.0,spread=2.0,occ=1.0,scale0=1.0,npts=60,Rmax=None):
    refs=[]; near=[]
    for th in angles:
        a=scale0*rng.uniform(1,spread)*(2.0**rng.integers(0,1)); near.append(a); refs.append(a*np.exp(1j*th))
        for k in range(1,K+1):
            if rng.uniform()<occ:
                r=scale0*2.0**k*rng.uniform(1,2)
                if r>a: refs.append(r*np.exp(1j*th))
    refs=np.array(refs); X=[]
    Rmax=Rmax or 2.0**(K+1)
    for th,a in zip(angles,near):
        X+=list(np.exp(1j*th)*np.exp(np.linspace(np.log(lam*a),np.log(Rmax),npts)))
        for d in (1e-3,1e-2,5e-2): X+=[a*(1-d)*np.exp(1j*th),a*(1+d)*np.exp(1j*th)]
    X=np.array(X)
    A=np.log(np.abs(X[:,None]-refs[None,:]))-np.log(np.abs(X))[:,None]
    w=np.abs(X)**beta
    # minimise t : w*(A pi) <= t
    n=len(refs); c=np.zeros(n+1); c[-1]=1
    Aub=np.hstack([w[:,None]*A,-np.ones((len(X),1))]); bub=np.zeros(len(X))
    Aeq=np.hstack([np.ones((1,n)),np.zeros((1,1))])
    res=linprog(c,A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=[1],bounds=[(0,None)]*n+[(None,None)],method='highs')
    return res.x[-1],res.x[:-1],refs
if __name__=="__main__":
    pi=np.pi
    shapes={"line":[0,pi],"cross":[0,pi/2,pi,3*pi/2],"T":[0,pi,-pi/2],"Y":[0,2*pi/3,4*pi/3],"corner90":[0,pi/2],"corner135":[0,3*pi/4],"star6":[k*pi/3 for k in range(6)]}
    for name,ang in shapes.items():
        for K in (0,4,8):
            for beta in (1.0,2.0):
                v=[test(ang,K,beta=beta,Rmax=2.0**10)[0] for _ in range(40)]
                print(name,"K",K,"beta",beta,"worst t %.4f"%max(v),"fraction feasible %.2f"%np.mean(np.array(v)<=1e-9),flush=True)
