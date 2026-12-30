# Curated by Paata Ivanisvili
# Levenberg-Marquardt: minimize f = sum_{k>=2} (1+k)^{2 sigma} |V_k|^2 (2/(2k+1)) subject to V_0=1, for the reduced problem.
import numpy as np, sys
def load(J,tag="d5"):
    z=np.load(f"/tmp/n110/{tag}_J{J}.npz"); return z['js'],z['ks'],z['Bk'],z['mu']
def lm(c,Bk,w,lam=1e-2,it=400,big=1e3):
    def res(c):
        q=np.einsum('kij,i,j->k',Bk,c,c); r=np.concatenate([[big*(q[0]-1)],w[1:]*q[1:]]); 
        J=2*np.einsum('kij,j->ki',Bk,c); J=np.vstack([big*J[0],w[1:,None]*J[1:]]); return r,J
    r,Jm=res(c); f=r @ r
    for _ in range(it):
        A=Jm.T @ Jm; g=Jm.T @ r
        ok=False
        for __ in range(12):
            d=np.linalg.solve(A+lam*np.diag(np.diag(A)+1e-30),-g)
            r2,J2=res(c+d); f2=r2 @ r2
            if f2<f: ok=True; break
            lam*=4
        if not ok: break
        c=c+d; rel=(f-f2)/f; r,Jm,f=r2,J2,f2; lam=max(lam/5,1e-14)
        if rel<1e-12 and __==0: break
    return c,f
if __name__=="__main__":
    J=int(sys.argv[1]); sig=float(sys.argv[2]); ns=int(sys.argv[3]); tag=sys.argv[4] if len(sys.argv)>4 else "d5"
    js,ks,Bk,mu=load(J,tag)
    w=(1.0+ks)**sig*np.sqrt(2/(2*ks+1.0))
    rng=np.random.default_rng(0); out=[]
    for s in range(ns):
        c=rng.normal(size=len(js))/js**rng.uniform(1.5,3.5)
        q=np.einsum('ij,i,j',Bk[0],c,c); c/=np.sqrt(q)
        c,f=lm(c,Bk,w); c=c*np.sign(c[0]); out.append((f,c))
    out.sort(key=lambda t:t[0])
    seen=[]
    for f,c in out:
        if any(abs(f-g)<1e-6*max(f,1e-12) and np.abs(c-d).max()<1e-4 for g,d in seen): continue
        seen.append((f,c))
        if len(seen)<=6:
            # kappa2 and slope of m at beta=pi/6: phi''(focal) ~ 9 phi'(X=1), m1 = 3 sum mu_j c_j P_j'(0)
            from numpy.polynomial import legendre as Lg
            C=np.zeros(J+1); C[js]=c; k2=9*Lg.legval(1.0,Lg.legder(C)); Cm=np.zeros(J+1); Cm[js]=c*mu; m1=-3*Lg.legval(0.0,Lg.legder(Cm))
            print(f"J={J} f={f:.4e} m1/k2={m1/k2:.3f} c=",np.array2string(c,precision=4,suppress_small=False,max_line_width=200))
