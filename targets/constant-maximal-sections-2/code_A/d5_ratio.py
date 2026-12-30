# Curated by Paata Ivanisvili
# minimize f_sigma for the reduced problem under the linear constraint m1 = r*kappa2 (focal set), random starts
import numpy as np, sys
from numpy.polynomial import legendre as Lg
from d5_lm import load
def run(J,sig,r,ns,tag="d5",seed=0,g=3):
    js,ks,Bk,mu=load(J,tag); n=len(js)
    k2=np.array([9*Lg.legval(1.0,Lg.legder(np.eye(J+1)[j])) for j in js]); m1=np.array([-3*mu[i]*Lg.legval(0.0,Lg.legder(np.eye(J+1)[j])) for i,j in enumerate(js)])
    ell=m1-r*k2; ell/=np.linalg.norm(ell)
    # basis of the orthogonal complement in weighted coordinates c_j = y_j/j^2
    S=1.0/js**2.0; l2=ell*S; l2/=np.linalg.norm(l2)
    U=np.linalg.svd(l2[None,:])[2][1:]      # rows orthonormal, orthogonal to l2
    T=(U*S).T                               # c = T y
    BT=np.einsum('kij,ia,jb->kab',Bk,T,T)
    w=(1.0+ks)**sig*np.sqrt(2/(2*ks+1.0)); rng=np.random.default_rng(seed); out=[]
    from d5_lm import lm
    for s in range(ns):
        y=rng.normal(size=n-1)*np.arange(1,n)**(-rng.uniform(0,1.5)); q=y @ BT[0] @ y; y/=np.sqrt(q)
        y,f=lm(y,BT,w,it=250); c=T @ y; out.append((f,c*np.sign(c[0])))
    out.sort(key=lambda t:t[0]); return js,out
if __name__=="__main__":
    J=int(sys.argv[1]); sig=float(sys.argv[2]); ns=int(sys.argv[3]); tag=sys.argv[4] if len(sys.argv)>4 else "d5"
    for r in (0.75,0.8,0.85,0.9,0.95,1.0):
        js,out=run(J,sig,r,ns,tag)
        print(f"J={J} sig={sig} r={r}: best f:", " ".join(f"{o[0]:.3e}" for o in out[:4]), "c:",np.array2string(out[0][1][:8],precision=3,max_line_width=200))
