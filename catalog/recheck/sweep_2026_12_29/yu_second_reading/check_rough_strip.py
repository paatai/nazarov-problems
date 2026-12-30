# Curated by Paata Ivanisvili
# Second reading of Yu (N100): test of the strip estimate (9), ||w||_lam <= C ||F||_2 if lam*delta <= eps, with constants
# that do not depend on the oscillations of the boundary. Evidence only.
# d = 4, functions without longitude dependence: w = y/cos(s) turns L_lam into -(d_t-lam)^2 - d_s^2 on {delta*g(t) < s < pi/2}, Dirichlet
# (own derivation; the lam-norm becomes int |y_t|^2+|y_s|^2+lam^2|y|^2, since a = 1). Boundary: g = square wave with values -1/2, 1/2, period P = p*delta.
# Floquet parameter tau; finite differences; the norm of F -> w is computed by power iteration.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
def norm_inv(lam, delta, p, tau, shape, n=8, seed=0):
    h=delta/n; nt=int(round(p*n)); P=nt*h
    M=int(round((np.pi/2)/h)); h_s=(np.pi/2)/M
    k0=int(np.ceil(0.5*delta/h_s))+1
    s=np.arange(-k0,M+1)*h_s; ns=len(s)
    t=(np.arange(nt)+0.5)*h
    if shape=='square': g=np.where(np.arange(nt)<nt//2,-0.5,0.5)
    elif shape=='flat': g=np.zeros(nt)
    elif shape=='low': g=-0.5*np.ones(nt)
    elif shape=='comb': g=np.where(np.arange(nt)%nt==0,0.5,-0.5)
    inside=(s[None,:]>delta*g[:,None]+1e-12)&(s[None,:]<np.pi/2-1e-12)
    idx=-np.ones((nt,ns),int); idx[inside]=np.arange(inside.sum()); N=inside.sum()
    # forward differences on edges
    ph=np.exp(1j*tau*P)
    def edges_t():
        r=[];c=[];v=[];m=0
        for i in range(nt):
            j=(i+1)%nt; f=ph if i==nt-1 else 1
            for q in range(ns):
                a,b=idx[i,q],idx[j,q]
                if a<0 and b<0: continue
                if a>=0: r.append(m);c.append(a);v.append(-1/h)
                if b>=0: r.append(m);c.append(b);v.append(f/h)
                m+=1
        return sp.csr_matrix((v,(r,c)),shape=(m,N),dtype=complex)
    def edges_s():
        r=[];c=[];v=[];m=0
        for i in range(nt):
            for q in range(ns-1):
                a,b=idx[i,q],idx[i,q+1]
                if a<0 and b<0: continue
                if a>=0: r.append(m);c.append(a);v.append(-1/h_s)
                if b>=0: r.append(m);c.append(b);v.append(1/h_s)
                m+=1
        return sp.csr_matrix((v,(r,c)),shape=(m,N),dtype=complex)
    def central():
        r=[];c=[];v=[]
        for i in range(nt):
            for q in range(ns):
                a=idx[i,q]
                if a<0: continue
                j=(i+1)%nt; f=ph if i==nt-1 else 1; b=idx[j,q]
                if b>=0: r.append(a);c.append(b);v.append(f/(2*h))
                j=(i-1)%nt; f=np.conj(ph) if i==0 else 1; b=idx[j,q]
                if b>=0: r.append(a);c.append(b);v.append(-f/(2*h))
        return sp.csr_matrix((v,(r,c)),shape=(N,N),dtype=complex)
    Dt,Ds,C=edges_t(),edges_s(),central(); I=sp.identity(N,format='csr',dtype=complex)
    K=(Dt.getH() @ Dt+Ds.getH() @ Ds).tocsr()
    A=(K+2*lam*C-lam**2*I).tocsc(); G=(K+lam**2*I).tocsr()
    lu=sla.splu(A); luH=sla.splu(A.getH().tocsc())
    rng=np.random.default_rng(seed); x=rng.normal(size=N)+1j*rng.normal(size=N); x/=np.linalg.norm(x); val=0
    for it in range(400):
        y=luH.solve(G @ lu.solve(x)); nv=np.linalg.norm(y); x=y/nv
        if abs(nv-val)<1e-7*nv: break
        val=nv
    return np.sqrt(nv)
def sup_tau(lam,delta,p,shape,n):
    P=p*delta
    ts=[t for t in (0,0.05,0.2,0.5,1.0,2.0,lam) if t<=np.pi/P]
    return max(norm_inv(lam,delta,p,t,shape,n) for t in ts)
print("model half-space (exact, flat boundary at s=0): sup over mu=2,4,6,.. and tau of sqrt(mu^2+lam^2+tau^2)/|mu^2-(lam-i tau)^2| is close to 1/(2*dist)*sqrt(2)")
import sys
QUICK=len(sys.argv)>1   # with an argument: only the larger values of lam*delta
for eps in ((0.2,0.4,0.8) if QUICK else (0.05,0.1,0.2,0.4,0.8)):
    for k in ((1,3,7,15) if QUICK else (1,3,7,15,31)):
        lam=k+1.5; delta=eps/lam
        n=6 if lam<20 else 4
        r=[sup_tau(lam,delta,p,'square',n) for p in (2,6)]+[sup_tau(lam,delta,6,'comb',n)]
        print("eps=lam*delta=%.2f lam=%5.1f delta=%.4f : ||L^-1|| (F in L2 -> lam-norm) square P=2delta %.3f, P=6delta %.3f, comb %.3f ; flat %.3f"%(eps,lam,delta,r[0],r[1],r[2],sup_tau(lam,delta,2,'flat',n)),flush=True)
