# Curated by Paata Ivanisvili
# Hostile audit A of N064, exponent 3/2: independent numerical tests of the lemmas (evidence only, no proof).
#  (1) Lemma 1: |grad V|^2 <= 3.5 (log rho* /2 - V), V = log(sum 2^-k |xi_k|^2)/2, rho* = sum (2/3)^k |xi_k|^2, also for deep points (clusters)
#  (2) Lemma 2: zeros in D(z0,3 s0) <= 120 s0^2, s0 = max(4, (b-V(z0))^{1/2}), b = max of log rho*/2 on D(z0,18 s0)
#  (3) Lemma 7: length of {|grad U| >= kappa} of one gradient curve in a unit disc against n + const (many zeros inside)
#  (4) (F5): P{|xi_0(w_j)| <= a} <= 2^n a^{2n}: smallest eigenvalue of the covariance matrix for a block of a 10-lattice
import numpy as np, math
rng=np.random.default_rng(17); K=400
lg=np.array([math.lgamma(k+1) for k in range(K+1)])
def coeffs_at(z,c):
    # xi_k(z): Taylor coefficients of T_z f, f = sum c_k zeta^k/sqrt(k!), via quadrature on a circle of radius r (all in logs)
    n=1024; r=3.0; th=2*np.pi*np.arange(n)/n; ze=r*np.exp(1j*th); x=z+ze
    ks=np.arange(K+1); L=np.log(np.maximum(np.abs(x),1e-300)); A=np.angle(x)
    val=np.exp(np.outer(L,ks)-0.5*lg[None,:]+1j*np.outer(A,ks))@c*np.exp(-ze*np.conj(z)-abs(z)**2/2)
    F=np.fft.fft(val)/n; kk=np.arange(0,60)
    return F[:60]*np.exp(0.5*lg[:60]-kk*math.log(r))
def Vr(z,c):
    x=np.abs(coeffs_at(z,c))**2; k=np.arange(60); return 0.5*np.log((x*0.5**k).sum()),0.5*np.log((x*(2/3)**k).sum())
def rnd(): return (rng.normal(size=K+1)+1j*rng.normal(size=K+1))/np.sqrt(2)
w1=0
for it in range(60):
    c=rnd()
    if it%3==1: c[:rng.integers(3,25)]*=np.exp(-rng.uniform(5,40))        # a deep cluster at 0
    if it%3==2: c[:rng.integers(3,25)]=0
    z=complex(*(rng.normal(size=2)*rng.uniform(0.1,3))); h=1e-4
    v,rs=Vr(z,c); g=np.hypot((Vr(z+h,c)[0]-Vr(z-h,c)[0])/(2*h),(Vr(z+1j*h,c)[0]-Vr(z-1j*h,c)[0])/(2*h))
    w1=max(w1,g*g/(3.5*max(rs-v,1e-12)))
print("(1) max of |grad V|^2/(3.5(log rho*/2 - V)) over 60 cases:",round(w1,4),"(must be <= 1)")
w2=0
for k0 in (0,20,40,80):
    c=rnd(); c[:k0]*=np.exp(-60)
    v,_=Vr(0,c); b=max(Vr(z,c)[1] for z in [0]+[r*np.exp(1j*t) for r in (3,6,9,12) for t in np.arange(0,6.28,0.8)])
    s0=max(4,math.sqrt(max(b-v,0))); m=int(1.3*(3*s0)**2+60); 
    p=(c[:min(m,K)+1]*np.exp(-0.5*lg[:min(m,K)+1]+np.arange(min(m,K)+1)*math.log(3*s0)))[::-1]
    r=np.roots(p/np.abs(p).max()); w2=max(w2,(np.abs(r)<1).sum()/(120*s0**2))
print("(2) max of (number of zeros)/(120 s0^2):",round(w2,4),"(must be <= 1)")
def curve_len(bs,q,kap=1e-3):
    best=0; tot=[]
    G=lambda z: np.conj((1/(z-bs)).sum()+np.polyval(q[::-1],z))-z
    W=lambda z: np.log(np.abs(z-bs)).sum()+np.polyval(np.concatenate([[0],q/np.arange(1,len(q)+1)])[::-1],z).real-0.5*abs(z)**2
    for z0 in 0.95*np.sqrt(rng.uniform(size=25))*np.exp(2j*np.pi*rng.uniform(size=25)):
        L=0
        for sg in (1,-1):
            z=z0; 
            for _ in range(6000):
                g=G(z); a=abs(g); h=min(0.004,0.15*np.abs(z-bs).min())
                if a<kap: break
                k1=sg*g/a; g2=G(z+0.5*h*k1); zn=z+h*sg*g2/abs(g2)
                if sg*(W(zn)-W(z))<=0 or np.abs(zn-bs).min()<1e-3: break
                z=zn; L+=h*(abs(z)<1)
                if abs(z)>2.5: break
        best=max(best,L)
    return best
rows=[]
for n in (0,5,20,60,150):
    bs=(2.5*np.sqrt(rng.uniform(size=max(n,1)))*np.exp(2j*np.pi*rng.uniform(size=max(n,1)))) if n else np.array([50.0+0j])
    q=(rng.normal(size=6)+1j*rng.normal(size=6))*np.exp(-0.7*np.arange(6)); rows.append((n,round(curve_len(bs,q),2)))
print("(3) (n, longest gradient curve in the unit disc):",rows)
P=np.array([10*(i+1j*j) for i in range(7) for j in range(7)]); C=np.exp(P[:,None]*np.conj(P[None,:])-0.5*np.abs(P[:,None])**2-0.5*np.abs(P[None,:])**2)
print("(4) smallest eigenvalue of the covariance matrix, 7x7 block of the 10-lattice:",round(np.linalg.eigvalsh(C).min(),6),"(must be >= 1/2)")
