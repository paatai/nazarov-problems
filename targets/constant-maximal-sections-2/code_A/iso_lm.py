# Curated by Paata Ivanisvili
# LM for the reduced isoparametric problem; residual rho_k = V_k/|R_k| (units of phi'^2) times (1+k)^sigma, k>=2, normalized by V_0=1.
import numpy as np, sys
from iso_build import build, polys
def prob(m,J,sig,k0scale=1.0):
    js,ks,B,mu,R=build(m,J)
    A=B/np.abs(R)[:,None,None]; A[1:]*=((1.0+ks[1:])**sig)[:,None,None]
    S=1.0/(3.0*js)          # precondition: unknown y = c*js*3 (size of phi')
    A=A*S[None,:,None]*S[None,None,:]
    A=0.5*(A+A.transpose(0,2,1))
    return js,ks,A,mu,R,S
def lm(y,A,lam=1e-2,it=300,big=1e3,extra=None):
    def res(y):
        Ay=A @ y; q=Ay @ y; r=np.concatenate([[big*(q[0]-1)],q[1:]]); J=2*Ay; J=np.vstack([big*J[0],J[1:]])
        if extra is not None: r=np.concatenate([r,extra @ y]); J=np.vstack([J,extra])
        return r,J
    r,Jm=res(y); f=r @ r
    for _ in range(it):
        H=Jm.T @ Jm; g=Jm.T @ r; ok=False
        for t in range(14):
            try: d=np.linalg.solve(H+lam*np.diag(np.diag(H)+1e-30),-g)
            except np.linalg.LinAlgError: lam*=10; continue
            r2,J2=res(y+d); f2=r2 @ r2
            if f2<f: ok=True; break
            lam*=4
        if not ok: break
        rel=(f-f2)/f; y=y+d; r,Jm,f=r2,J2,f2; lam=max(lam/5,1e-15)
        if rel<1e-11 and t==0: break
    return y,f
def search(m,J,sig,ns,seed=0):
    js,ks,A,mu,R,S=prob(m,J,sig); n=len(js); rng=np.random.default_rng(seed); out=[]
    for s in range(ns):
        y=rng.normal(size=n)*js**(-rng.uniform(0,2.0)); q=y @ A[0] @ y; y/=np.sqrt(q); y,f=lm(y,A)
        out.append((f,y*np.sign(y[np.argmax(abs(y))])))
    out.sort(key=lambda t:t[0]); uniq=[]
    for f,y in out:
        if any(abs(f-g)<1e-5*max(f,1e-14) for g,_ in uniq): continue
        uniq.append((f,y))
    return js,ks,A,mu,R,S,uniq
if __name__=="__main__":
    m=float(sys.argv[1]); sig=float(sys.argv[2]); ns=int(sys.argv[3])
    for J in [int(a) for a in sys.argv[4:]]:
        js,ks,A,mu,R,S,u=search(m,J,sig,ns)
        print(f"m={m} J={J} sig={sig}: f=", " ".join(f"{f:.3e}" for f,_ in u[:6]), "| y=",np.array2string(u[0][1][:7],precision=3,suppress_small=True,max_line_width=200),flush=True)
