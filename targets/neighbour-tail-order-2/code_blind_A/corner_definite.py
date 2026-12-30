# Curated by Paata Ivanisvili
# Linear model of a corner (rates -mu, lam=mu+2; stop at r=0 with speed xc). Hermitian form D (localized form of H.8,
# constraint at the stop) on h' = exp(zeta z)(z-z0)^m R(z), deg R <= d, relative to int e^{-2r}|E|^2|R|^2/(1+|kappa_m|) dr.
# Prints the smallest and largest eigenvalue: one sign = definite. zeta=1 in units of 1/|zeta|, psi=arg(zeta e_a).
import numpy as np
p=16
xg,wg=np.polynomial.legendre.leggauss(p)
# differentiation from nodes incl. left end: build integration matrix on nodes (int from -1 to x_i)
P=np.array([np.polynomial.legendre.legval(xg,np.eye(p+1)[k]) for k in range(p+1)])   # P[k,i]
IL=np.zeros((p,p))
for k in range(p):
    ck=(2*k+1)/2*wg*P[k]
    ik=((P[k+1]-(P[k-1] if k>0 else 0*xg))/(2*k+1)) if k>0 else xg+1
    if k>0: ik=ik-0  # value at -1 is zero for k>0
    IL+=np.outer(ik,ck)
def form(mu,xc,psi,m,d,turn=1):
    lam=mu+2; a=xc/np.sqrt(2)
    ez=np.exp(1j*psi)                       # zeta e_a
    A=lambda r:a*np.expm1(-mu*r)/mu if mu!=0 else -a*r
    B=lambda r:a*np.expm1(lam*r)/lam
    pos=lambda r:(-A(r)+turn*1j*B(r))*ez    # zeta (z-z0)
    Xf=lambda r:(a*np.exp(-mu*r)+turn*1j*a*np.exp(lam*r))*ez   # zeta X
    J=lambda r:pos(r).real-r+(m*np.log(np.abs(pos(r))+1e-300) if m else 0)
    rr=np.linspace(-60/max(mu,0.02)-20,30,400001); 
    with np.errstate(all='ignore'): j=J(rr); j[~np.isfinite(j)]=-1e300
    top=j.max(); ok=np.where(j>top-60)[0]; r1,r2=rr[ok[0]]-0.05,rr[ok[-1]]+0.05
    def panels(u,v):
        # step limited by 1/|kappa_m| and 0.05
        e=[u]
        while e[-1]<v:
            x=abs(Xf(e[-1])); y=abs(Xf(min(e[-1]+0.02,v))); q=max(x,y)*(1+m/max(abs(pos(e[-1])),1e-3*m+1e-9))
            e.append(min(v,e[-1]+min(0.05,3/(1+q))))
        return np.array(e)
    if r1>=0: E=panels(r1,r2)            # only the departure matters (the rest is < e^{-60})
    elif r2<=0: E=panels(r1,r2)          # only the arrival matters
    else: E=np.concatenate([panels(r1,0.0),panels(0.0,r2)[1:]])
    h=np.diff(E)/2; R=(E[:-1,None]+h[:,None]*(xg+1)); W=h[:,None]*wg
    z=pos(R); X=Xf(R); kap=X+(m*X/z if m else 0)
    x=np.abs(X); c=(1+mu)*np.exp(-2j*np.arctan2(turn*np.exp(lam*R),np.exp(-mu*R)))
    logE=z+(m*np.log(z) if m else 0)-R; Ee=np.exp(logE-top)*X/np.conj(X)
    wt=np.sqrt(np.abs(Ee)**2/(1+np.abs(kap))*W)
    i0=np.unravel_index(np.argmax(np.abs(Ee)),Ee.shape); zs=z[i0]; big=np.abs(Ee)>np.exp(-12); sc=np.max(np.abs(z-zs)[big])
    Vd=np.stack([((z-zs)/sc)**k for k in range(d+1)],-1)
    Q,T=np.linalg.qr((Vd*wt[...,None]).reshape(-1,d+1)); Rv=(np.linalg.solve(T.T,Vd.reshape(-1,d+1).T).T).reshape(Vd.shape)
    src=Ee[...,None]*Rv; S=np.zeros_like(src); n=len(h); k0=int(np.argmin(np.abs(E)))
    I=np.eye(p); one=np.ones(p)
    s=np.zeros(d+1,complex)
    for k in range(k0,n):       # forward after the stop
        M=I-h[k]*IL*np.conj(c[k])[None,:]; S[k]=np.linalg.solve(M,one[:,None]*s+h[k]*IL @ src[k])
        s=s+h[k]*wg @ (np.conj(c[k])[:,None]*S[k]+src[k])
    s=np.zeros(d+1,complex); IR=IL-np.outer(one,wg)   # int from +1 to x_i
    for k in range(k0-1,-1,-1): # backward before the stop
        M=I-h[k]*IR*np.conj(c[k])[None,:]; S[k]=np.linalg.solve(M,one[:,None]*s+h[k]*IR @ src[k])
        s=s-h[k]*wg @ (np.conj(c[k])[:,None]*S[k]+src[k])
    w=W.reshape(-1); s1=src.reshape(-1,d+1); S1=S.reshape(-1,d+1); cI=c.imag.reshape(-1)
    K=(s1.T*w) @ np.conj(S1); D=(K-K.conj().T)/(2j)-(S1.T*(w*cI)) @ np.conj(S1)
    e=np.linalg.eigvalsh((D+D.conj().T)/2); return e[0],e[-1],n
if __name__=="__main__":
    print("A. small rounding, factor (z-z0)^m, d=5")
    for mu in (0.02,0.2,1.0,6.0):
        for m in (30,300,3000):
            for psi in (0.4,1.2):
                e=form(mu,0.05,psi,m,5); print(f"mu={mu:5} m={m:5} psi={psi:4}: eigenvalues in [{e[0]:+.4f},{e[1]:+.4f}] panels {e[2]}")
    print("B. large rounding xc, m=0, constraint inside, d=5")
    for mu in (0.02,1.0,6.0):
        for xc in (30,300,3000,30000):
            for psi in (0.4,1.2):
                e=form(mu,xc,psi,0,5); print(f"mu={mu:5} xc={xc:6} psi={psi:4}: eigenvalues in [{e[0]:+.4f},{e[1]:+.4f}] panels {e[2]}")
    print("C. no factor at a small rounding (m=0): not covered by the lemma")
    for mu in (0.2,1.0,6.0):
        e=form(mu,0.05,0.8,0,5); print(f"mu={mu:5}: eigenvalues in [{e[0]:+.4f},{e[1]:+.4f}] panels {e[2]}")
