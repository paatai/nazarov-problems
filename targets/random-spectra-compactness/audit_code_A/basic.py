# Curated by Paata Ivanisvili
# Hostile audit A of N233: test of Lemma 8, (6.2), decomposition h=h1+..+h6, (6.3) on Z_L
import numpy as np, itertools
from potential import maximizer,J,s_w
rng=np.random.default_rng(7)
def poly(fS,L,idx):   # fS: dict a-> vector; returns L x M array
    M=len(next(iter(fS.values()))) if fS else 1
    x=np.arange(L); out=np.zeros((L,M),complex)
    for a in idx: out+=np.exp(2j*np.pi*a*x/L)[:,None]*fS[a][None,:]
    return out
def sq(F): return np.sum(np.abs(F)**2,axis=1)
W8a=[];W8b=[];W62=[];Wdec=[];W63=[]
for trial in range(60):
    n=18; L=2*n+int(rng.integers(3,12)); M=int(rng.integers(1,5)); eps=float(rng.choice([1.0,0.4,0.15,0.05])); K=int(rng.integers(2,5)); i0=int(rng.integers(1,4))
    A=sorted(rng.choice(np.arange(1,n+1),size=int(rng.integers(5,13)),replace=False).tolist())
    lev={a:int(rng.integers(1,8)) for a in A}
    f={}
    for a in A:
        v=rng.standard_normal(M)+1j*rng.standard_normal(M); v*=np.sqrt(rng.uniform(0.5001,1))/np.linalg.norm(v); f[a]=2**(-lev[a]/2)*v
    tot=sum(np.linalg.norm(f[a])**2 for a in A)
    while tot>2:
        for a in A: lev[a]+=1; f[a]=f[a]/np.sqrt(2)
        tot=sum(np.linalg.norm(f[a])**2 for a in A)
    lmin=min(lev.values())-i0-1; lmax=max(lev.values())+1
    F={}; om={}; ph={}
    cur=np.ones(L)
    for l in range(lmin,lmax+1):
        F[l]=poly(f,L,[a for a in A if lev[a]<l]) if any(lev[a]<l for a in A) else np.zeros((L,M),complex)
        cur=np.maximum(cur,1+sq(F[l])); om[l]=cur.copy(); ph[l]=maximizer(sq(F[l]),om[l],eps)[0]
    p={l:sum(np.linalg.norm(f[a])**2 for a in A if lev[a]==l) for l in range(lmin-5,lmax+2)}
    for l in range(lmin,lmax):
        X=ph[l+1][:,None]*F[l+1]-ph[l][:,None]*F[l]
        if p[l]>0: W8a.append(np.mean(sq(X))/p[l])
    lhs=J(ph[lmax],sq(F[lmax]),om[lmax])
    rhs=0
    for l in range(lmin,lmax):
        Al=[a for a in A if lev[a]==l]
        if not Al: continue
        lab={a:int(rng.integers(1,K+1)) for a in Al}
        for k in range(1,K+1):
            S=[a for a in A if lev[a]<l]+[a for a in Al if lab[a]<k]; D=[a for a in Al if lab[a]==k]; R=[a for a in Al if lab[a]>=k]
            FS=poly(f,L,S) if S else np.zeros((L,M),complex); FD=poly(f,L,D) if D else np.zeros((L,M),complex)
            phi=maximizer(sq(FS),om[l],eps)[0]; h=sq(FS+FD)-sq(FS)
            rhs+=np.mean(phi*h)+np.mean(s_w(h,om[l]))
            l1=l-i0
            if l1>=lmin:
                Y=phi[:,None]*FS-ph[l1][:,None]*F[l1]; ps=sum(p[j] for j in range(l1,l+1))
                if ps>0: W8b.append(np.mean(sq(Y))/((i0+1)*ps))
            # decomposition
            if R:
                r=K-k+1; So=[a for a in Al if lab[a]<k]
                Fl=F[l]; FSo=poly(f,L,So) if So else np.zeros((L,M),complex); FR=poly(f,L,R)
                x=np.arange(L); e=lambda a: np.exp(2j*np.pi*a*x/L)
                z={b:(1.0 if b in D else 0.0)-1/r for b in R}
                ip=lambda U,V: np.sum(U*np.conj(V),axis=1)
                h1=2/r*np.real(ip(Fl,FR)); h2=2/r*np.real(ip(FSo,FR))
                h3=2*np.real(sum(z[b]*ip(FS,e(b)[:,None]*f[b][None,:]) for b in R))
                h4=sum(np.linalg.norm(f[b])**2 for b in D)
                h5=sum((z[b]*z[c]*np.vdot(f[c],f[b])*e(b-c) for b in R for c in R if b!=c),np.zeros(L,complex))
                h5=h5+2/r*np.real(sum(z[b]*ip(e(b)[:,None]*f[b][None,:],FR-e(b)[:,None]*f[b][None,:]) for b in R))
                h6=(sq(FR)-sum(np.linalg.norm(f[b])**2 for b in R))/r**2
                Wdec.append(np.max(np.abs(h-(h1+h2+h3+h4+h5+h6))))
    W62.append(lhs-rhs)
print("Lemma 8(a): max ||X_l||^2/p_l =",max(W8a)," (bound 100)")
print("Lemma 8(b): max ratio =",max(W8b)," (bound 50)")
print("(6.2): max(LHS-RHS) =",max(W62)," number of tests",len(W62))
print("decomposition h=h1+..+h6: max error",max(Wdec))
