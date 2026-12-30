# Curated by Paata Ivanisvili
# Laplace estimates of Lemma 3 for d=4,5: V_phi(k a_t k_b)/(N^{3-d/2} phi(z0)^2) against -2 int_{R^{d-2}} G^2 e^{2ib.s} ds,
# phi=sum c_j sinh(mu p_j.z), several directions p_j at mutual angles ~ mu^{-1/2}, complex c_j (non-Gaussian G), generic b in R^{d-2}.
# Also: share of int F^2 that comes from |x'|^2 > K/N (the region that Step 5 throws away), K=(log N)^2.
import numpy as np, math
from scipy.optimize import minimize
rng=np.random.default_rng(7)
def frame(v,d):                                   # orthonormal pair from 2d parameters
    a=v[:d]/np.linalg.norm(v[:d]); b=v[d:]-(v[d:] @ a)*a; return a,b/np.linalg.norm(b)
def run(d,t,mu,m=4,spread=2.0):
    h=mu**-.5; P=np.zeros((m,d)); P[:,0]=1; P[:,1:]=h*rng.uniform(-spread,spread,(m,d-1)); P/=np.linalg.norm(P,axis=1)[:,None]
    c=np.exp(1j*rng.uniform(0,2*np.pi,m))*rng.uniform(.6,1.,m); sc=mu*np.cosh(t)
    def val(Z,s=0.0): e=mu*(Z @ P.T); return (0.5*(np.exp(e-sc-s)-np.exp(-e-sc-s))) @ c
    def der(Z,u): e=mu*(Z @ P.T); return (0.5*(np.exp(e-sc)+np.exp(-e-sc))*(mu*(P @ u))) @ c
    def logM(t,st):
        best=None
        for v0 in st:
            f=lambda v:(lambda ab: -math.log(abs(val((np.cosh(t)*ab[0]-1j*np.sinh(t)*ab[1])[None])[0])+1e-300))(frame(v,d))
            r=minimize(f,v0,method='BFGS',options=dict(gtol=1e-9)); r=minimize(f,r.x,method='Nelder-Mead',options=dict(xatol=1e-12,fatol=1e-14,maxiter=6000,maxfev=12000))
            if best is None or r.fun<best.fun: best=r
        return -best.fun,best.x
    st=[]
    for _ in range(12):
        v=np.zeros(2*d); v[0]=1; v[d:]=rng.normal(size=d); v[d]=0; v[:d]+=h*rng.normal(size=d)*2; st.append(v)
    L0,v=logM(t,st); dt=1e-2*h; L1,_=logM(t+dt,[v]); N=(L1-L0)/dt; lam=N**-.5
    a,be=frame(v,d); q,_=np.linalg.qr(np.c_[a,be,rng.normal(size=(d,d-2))]); k=np.c_[a,q[:,2:],be]
    if np.linalg.det(k)<0: k[:,1]*=-1
    A=np.eye(d,dtype=complex); A[0,0]=A[-1,-1]=np.cosh(t); A[-1,0]=-1j*np.sinh(t); A[0,-1]=1j*np.sinh(t); ka=k @ A
    p0=val(ka[:,0][None])[0]; Lx=9.5 if d==4 else 8.0; st_=0.1 if d==4 else 0.25
    ax=np.arange(-Lx,Lx+1e-9,st_); sg=np.stack(np.meshgrid(*[ax]*(d-2),indexing='ij'),-1).reshape(-1,d-2); dv=st_**(d-2)
    s=lam*sg; r2=np.sum(s*s,1); X=np.c_[np.sqrt(1-r2),s,0*r2]
    G=val(X @ ka.T)/p0; K=math.log(N)**2
    for bn in (0.0,0.6,1.0):
        bh=rng.normal(size=d-2); bh/=np.linalg.norm(bh); b=bn*bh; e=lam*bn; kb=np.eye(d); B=np.r_[0,bh,0]; ed=np.eye(d)[-1]
        kb=kb+(np.cos(e)-1)*(np.outer(B,B)+np.outer(ed,ed))+np.sin(e)*(np.outer(ed,B)-np.outer(B,ed)); g=ka @ kb
        F=der(X @ g.T,g[:,-1])/p0; w=lam**(d-2)*dv/np.sqrt(1-r2); S=2*math.pi**((d-1)/2)/math.gamma((d-1)/2)
        I2=2*np.sum(w*F*F); I1=2*np.sum(w*F); V=(I2-I1**2/S)/N**(3-d/2); pr=-2*np.sum(G*G*np.exp(2j*(sg @ b)))*dv
        print("d=%d t=%.2f N=%7.0f |b|=%.1f  V: %8.4f%+.4fi   predicted: %8.4f%+.4fi   mean term %.1e"%(d,t,N,bn,V.real,V.imag,pr.real,pr.imag,abs(I1**2/S/N**(3-d/2))))
    print("     max|G|e^{tanh t s^2/2}=%.6f ; non-Gaussian by %.2f ; (log N)^2=%.0f"%(np.max(abs(G)*np.exp(np.tanh(t)*np.sum(sg**2,1)/2)),np.max(abs(G-np.exp(-np.sum(sg**2,1)/2/np.tanh(t)))),K))
for d,t,mu in ((4,0.3,3e4),(4,1.2,3e4),(5,0.5,3e4),(5,1.5,1e4)): run(d,t,mu)
