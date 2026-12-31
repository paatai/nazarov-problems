# Curated by Paata Ivanisvili
# N131, fresh idea (M2): S_s = phi^{-1}(-s,s), phi(x) = x - Sum c_k/(x-p_k) (Boole function), |S_s| = 2s for every s in (0,oo).
# E(s) = log 1/(1-lambda_0(S_s,T)).  Question (CONV): is E convex in s on (0,oo)?  [E(s) ~ slope <= 2 pi |T| for s -> oo by the one-interval theorem.]
import numpy as np, sys, time
GL={k:np.polynomial.legendre.leggauss(k) for k in (24,40)}
def preim(y,c,p):   # real roots of phi(x) = y : polynomial (x-y) prod(x-p) - sum c_k prod_{j!=k}(x-p_j)
    P=np.poly1d([1.]); 
    for q in p: P=P*np.poly1d([1.,-q])
    R=np.poly1d([1.,-y])*P
    for k in range(len(p)):
        L=np.poly1d([1.])
        for j in range(len(p)):
            if j!=k: L=L*np.poly1d([1.,-p[j]])
        R=R-c[k]*L
    return np.sort(R.roots.real)
def comps(s,c,p): a=preim(-s,c,p); b=preim(s,c,p); return list(zip(a,b))
def eps0(S,T,full=False):
    h=max(b for a,b in T)-min(a for a,b in T); X=[];W=[]; c0=(max(b for a,b in T)+min(a for a,b in T))/2; T=[(a-c0,b-c0) for a,b in T]
    for a,b in S:
        m=int(np.ceil((b-a)*h/6.))+0; m=max(m,1); ed=np.linspace(a,b,m+1)
        for u,v in zip(ed[:-1],ed[1:]): g=GL[24 if m==1 and (b-a)*h<1 else 40]; X.append((v-u)/2*g[0]+(u+v)/2); W.append((v-u)/2*g[1])
    x=np.concatenate(X); w=np.concatenate(W); d=x[:,None]-x[None,:]; K=np.zeros(d.shape,complex)
    for a,b in T: K+=np.exp(1j*np.pi*(a+b)*d)*(b-a)*np.sinc((b-a)*d)
    r=np.sqrt(w); ev=np.linalg.eigvalsh(r[:,None]*K*r[None,:]); return 1-ev[-1] if not full else 1-ev[::-1]
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); T0=time.time(); worst=[]; cnt=0
    while time.time()-T0<float(sys.argv[2]):
        M=rng.integers(1,4); p=np.sort(rng.normal(size=M))*np.exp(rng.normal()*.8); c=np.exp(rng.normal(size=M)*1.2-1.5)*np.exp(rng.normal()*.8)
        N=rng.integers(1,4); e=np.cumsum(rng.exponential(size=2*N)); e=e/e[-1]*np.exp(rng.normal()*.5)*3; T=[(e[2*i],e[2*i+1]) for i in range(N)]; tm=sum(b-a for a,b in T)
        if tm/(T[-1][1]-T[0][0])<.25: continue
        smax=2.4/tm; s=np.linspace(.02,1,26)*smax; E=np.array([-np.log(max(eps0(comps(u,c,p),T),1e-14)) for u in s]); ok=E<21
        d2=(E[2:]+E[:-2]-2*E[1:-1])/(s[1]-s[0])**2/(tm*tm); m=ok[2:]; 
        if m.sum()==0: continue
        k=np.argmin(np.where(m,d2,9)); worst.append((d2[k],s[k+1]*2*tm,M,N,c.tolist(),p.tolist(),T)); cnt+=1
    worst.sort(key=lambda t:t[0]); print("runs",cnt,"negative second differences:",sum(t[0]<-1e-3 for t in worst))
    for t in worst[:6]: print("min E''/|T|^2 = %.4f at |S||T| = %.2f, M=%d N=%d c=%s p=%s T=%s"%(t[0],t[1],t[2]+1,t[3],np.round(t[4],3).tolist(),np.round(t[5],3).tolist(),[(round(a,3),round(b,3)) for a,b in t[6]]))
