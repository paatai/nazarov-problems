"""Hostile audit A, N062: Theorem 2(b), direct computation for f_r(z)=1-(1-rz)^(-alpha), alpha=2-2eps/pi.
Polar coordinates zeta=1-rz=rho e^{i phi}; dA=r^-2 rho drho dphi, 1-|z|^2=r^-2*y, y=2 rho cos(phi)-rho^2-(1-r^2).
Total mass T, sector mass S (|arg f_r|<eps), ratio S/T for s=1-r^2 -> 0, for q=alpha p below, at, above 2+beta.
No formula from the text is used except the definition of f_r.  Also: univalence of f_r on the closed disc is tested by the
argument principle (winding numbers of the boundary curve), and f_r(0)=0."""
import numpy as np
def quad_ratio(p,beta,eps,s,Nrho=1600,Nphi=1600):
    al=2-2*eps/np.pi; r=np.sqrt(1-s)
    # rho from s/(1+r) (point z=1) to 1+r (point z=-1); log grid in rho, Gauss-Legendre panels
    lo=np.log(1-r) if r<1-1e-9 else np.log(s/2); hi=np.log(1+r)
    x,w=np.polynomial.legendre.leggauss(8)
    P=Nrho//8; ed=np.linspace(lo,hi,P+1); mid=(ed[1:]+ed[:-1])/2; hw=(ed[1:]-ed[:-1])/2
    L=(mid[:,None]+hw[:,None]*x).ravel(); WL=(hw[:,None]*w).ravel(); rho=np.exp(L)
    T=0.;S=0.
    xg,wg=np.polynomial.legendre.leggauss(8); Pp=Nphi//8
    for rh,wl in zip(rho,WL):
        c=(rh*rh+s)/(2*rh)
        if c>=1: continue
        pm=np.arccos(max(c,-1.0))           # phi in (0,pm) by symmetry
        # substitution phi=pm*(1-t^m) resolves the endpoint y=0 (weight y^beta, beta>-1) and the thin sector layer
        m=6 if beta<0 else 4
        ed2=np.linspace(0,1,Pp+1); mid2=(ed2[1:]+ed2[:-1])/2; hw2=(ed2[1:]-ed2[:-1])/2
        t=(mid2[:,None]+hw2[:,None]*xg).ravel(); wt=(hw2[:,None]*wg).ravel()
        ph=pm*(1-t**m); jac=pm*m*t**(m-1)
        # y=2 rho (cos ph - cos pm) computed without cancellation
        y=4*rh*np.sin((pm+ph)/2)*np.sin(pm*t**m/2)
        if c<-1: y=2*rh*np.cos(ph)-rh*rh-s
        za=rh**(-al)*np.exp(-1j*al*ph); f=1-za
        den=abs(f)**p*(y/(1-s))**beta*rh*rh/(1-s)*jac*wt*wl*2
        T+=den.sum(); S+=den[abs(np.angle(f))<eps].sum()
    return S/T,T,S
if __name__=="__main__":
    cases=[("p=1,beta=0 (Theorem 1: ratio must stay >0)",1,0,0.3),("p=1.5,beta=0,eps at threshold pi/3",1.5,0,np.pi/3),
           ("p=1.5,beta=0,eps=0.9*pi/3",1.5,0,0.9*np.pi/3),("p=1.5,beta=0,eps=1.1*pi/3",1.5,0,1.1*np.pi/3),
           ("p=1,beta=-1/2,eps at threshold pi/4",1,-0.5,np.pi/4),("p=1,beta=-1/2,eps=pi/8",1,-0.5,np.pi/8),
           ("p=3,beta=2,eps at threshold pi/3",3,2,np.pi/3),("p=0.7,beta=-0.8,eps at threshold",0.7,-0.8,np.pi*(1-1.2/1.4)),
           ("p=2,beta=2 (=2p-2, q<2+beta for every eps), eps=0.1",2,2,0.1)]
    for name,p,b,e in cases:
        al=2-2*e/np.pi; print("##",name,": q-(2+beta)=%.4f"%(al*p-2-b))
        for k in (1,2,3,4,6,8,10,12):
            s=10.0**(-k); R,T,S=quad_ratio(p,b,e,s)
            print("   1-r^2=1e-%02d ratio=%.6f  T=%.5g S=%.5g  ratio*log10(1/s)=%.4f"%(k,R,T,S,R*k))
    # univalence on the closed disc: winding number of f_r(e^{it})-w0 is 0 or 1
    rng=np.random.default_rng(0)
    for e,r in ((0.05,0.99),(0.3,0.999),(1.0,0.9),(2.5,0.9999)):
        al=2-2*e/np.pi; t=np.concatenate([np.linspace(-np.pi,-0.2,20001),np.sign(np.linspace(-1,1,200001))*0.2*abs(np.linspace(-1,1,200001))**5,np.linspace(0.2,np.pi,20001)])
        g=1-(1-r*np.exp(1j*t))**(-al); w0=1-(1-r*0.9999*np.sqrt(rng.random(2000))*np.exp(2j*np.pi*rng.random(2000)))**(-al)
        wn=np.array([np.sum(np.angle((g[1:]-w)/(g[:-1]-w)))/(2*np.pi) for w in w0[:400]])
        print("univalence eps=%.2f r=%.4f: winding numbers about image points: min %.4f max %.4f; f_r(0)=%g"%(e,r,wn.min(),wn.max(),abs(1-(1-0j)**(-al))))
