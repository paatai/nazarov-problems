# Curated by Paata Ivanisvili
# Test of Lemma 5: |A-B| <= C M e^{-rho} varrho^{-q} with C independent of rho and of the frequencies.
import numpy as np
rng=np.random.default_rng(5)
def null(d):
    X=rng.normal(size=d);X/=np.linalg.norm(X);Y=rng.normal(size=d);Y-=X*(X @ Y);Y/=np.linalg.norm(Y)
    return X-1j*Y
def test(d,rho,ns,align,trials=6):
    kap=d;q=d+1;worst=0;worstB=0
    for _ in range(trials):
        Q,_=np.linalg.qr(rng.normal(size=(d,d)));a,b=Q[:,0],Q[:,1];E=Q[:,2:]
        zs=[];cs=[]
        for n in ns:
            z=(a-1j*b) if align else null(d)
            if align: # small tilt so that the function is concentrated near the pair but has tangential structure
                th=0.5/np.sqrt(n)*rng.normal(size=d-2); 
                aa=a+E @ th;aa/=np.linalg.norm(aa); bb=b-aa*(aa @ b);bb/=np.linalg.norm(bb); z=aa-1j*bb
            zs.append(z);cs.append((rng.normal()+1j*rng.normal()))
        zs=np.array(zs);cs=np.array(cs);nn=np.array(ns)
        # phi(z)=sum c_j (z.zeta_j e^{-rho})^{n_j}
        phi=lambda z:np.sum(cs*(zs @ z*np.exp(-rho))**nn)
        dphi=lambda z,v:np.sum(cs*nn*(zs @ z*np.exp(-rho))**(nn-1)*(zs @ v)*np.exp(-rho))
        # M: sup over rho-1<=t<rho of (rho-t)^kap |phi| ; estimate from random points and from the peaks
        M=0
        for t in rho-np.concatenate([np.linspace(1e-3,1,60),kap/np.array(ns,float)]):
            if t<rho-1 or t>=rho: continue
            pts=[]
            for z in zs: # peak of |z.zeta|: z=conj direction
                X=z.real/np.linalg.norm(z.real);Y=-z.imag/np.linalg.norm(z.imag)
                for s in np.linspace(0,2*np.pi,24,endpoint=False):
                    pts.append(np.cos(s+1j*t)*X+np.sin(s+1j*t)*Y)
            for s in np.linspace(0,2*np.pi,24,endpoint=False): pts.append(np.cos(s+1j*t)*a+np.sin(s+1j*t)*b)
            M=max(M,(rho-t)**kap*max(abs(phi(z)) for z in pts))
        # Fourier coefficients of g on the real circle: exact by binomial expansion
        # z.zeta on gamma(tau) = p e^{-i tau}+ r e^{i tau}, p=(a+ib).zeta/2, r=(a-ib).zeta/2
        from math import comb
        def Gfun(tau):
            tot=0
            for c,z,n in zip(cs,zs,ns):
                p=((a+1j*b) @ z)/2*np.exp(-rho);r=((a-1j*b) @ z)/2*np.exp(-rho)
                for j in range(0,n+1):
                    k=n-2*j
                    if k<3: break
                    tot+=c*float(comb(n,j))*(-1j*k)*(p*np.exp(-1j*tau))**(n-j)*(r*np.exp(1j*tau))**j
            return tot
        for d0 in (1.0,0.3,0.1,0.03):
            for _ in range(4):
                tau=rng.uniform(0,2*np.pi)+1j*(rho-d0)
                for x1 in (1-1e-9,0.99,0.9,0.6,0.3,0.1,0.03,0.01,np.exp(2-rho)*1.01,np.exp(1-rho),np.exp(-rho)):
                    if x1>=1: continue
                    e=E @ rng.normal(size=d-2);e/=np.linalg.norm(e)
                    g=lambda t:np.cos(t)*a+np.sin(t)*b
                    A=dphi(x1*g(tau+np.pi/2)+np.sqrt(1-x1**2)*e,g(tau))
                    B=-Gfun(tau+np.pi/2+1j*np.log(x1))/x1
                    vr=min(1,d0-np.log(x1))
                    worst=max(worst,abs(A-B)*vr**q*np.exp(rho)/M);worstB=max(worstB,(abs(A)+abs(B))*vr**q/M)
    return worst,worstB
for d in (3,5):
    for align in (False,True):
        for ns in ((3,5,7),(3,9,15,21),(21,31,41)):
            print(d,align,ns,[tuple(round(v,4) for v in test(d,rho,ns,align)) for rho in (5.,7.,9.,11.)])
