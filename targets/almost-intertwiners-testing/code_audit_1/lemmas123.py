# Curated by Paata Ivanisvili
# Audit of N013, constructor_S.md: Lemmas 1, 2, 3, 4-hypotheses and identities (5.5), (5.13) on random
# discrete matrix measures (rank-deficient atoms, rotating directions, clustered positions).
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def psd_pow(M,p,tol=1e-13):
    w,V=np.linalg.eigh((M+M.conj().T)/2); m=max(w.max(),0)
    d=np.array([x**p if x>tol*max(m,1e-300) else 0. for x in w]); return (V*d) @ V.conj().T
def measure(kind,n,r,depth):
    if kind=='random': t=rng.random(n)
    elif kind=='lacunary': t=(0.37+np.array([2.0**(-1-k*(depth-1)/n)*(1+.3*rng.random()) for k in range(n)]))%1
    else: t=(0.1+0.5*rng.random(n)**6)%1
    S=[]
    for k in range(n):
        if kind=='lacunary':
            a=0.9*k; v=np.zeros(r,complex); v[0]=np.cos(a); v[1%r]+=np.sin(a)
        else:
            v=rng.normal(size=r)+1j*rng.normal(size=r)
        A=np.outer(v,v.conj())
        if rng.random()<.2: u=rng.normal(size=r)+0j; A=A+.01*np.outer(u,u.conj())
        S.append(A*np.exp(rng.normal()*2.0))
    return t,S
def run(kind,n,r,depth):
    t,S=measure(kind,n,r,depth)
    V=[np.hstack([np.eye(r),np.exp(-2j*np.pi*x)*np.eye(r)]) for x in t]
    H=[V[k].conj().T @ S[k] @ V[k] for k in range(n)]
    sh=[psd_pow(S[k],.5) for k in range(n)]; dim=n*r
    # x = (sh_k phi_k); functional: int_P V* dsigma phi = sum V_k* sh_k x_k
    F=np.zeros((2*r,dim),complex); 
    for k in range(n): F[:,k*r:(k+1)*r]=V[k].conj().T @ sh[k]
    tot=sum(H); w,U=np.linalg.eigh(tot); keep=w>1e-11*w.max(); Xb=U[:,keep]   # basis of frakX
    red=lambda M: Xb.conj().T @ M @ Xb
    d=Xb.shape[1]
    nodes={}
    for j in range(depth+1):
        for k in range(n):
            key=(j,int(t[k]*2**j)); nodes.setdefault(key,[]).append(k)
    sig={P:red(sum(H[k] for k in ks)) for P,ks in nodes.items()}
    def FP(P):
        G=np.zeros((2*r,dim),complex)
        for k in nodes[P]: G[:,k*r:(k+1)*r]=F[:,k*r:(k+1)*r]
        return Xb.conj().T @ G
    m={};g={};de={};y={};Y={}
    par=lambda P:(P[0]-1,P[1]//2)
    for P in sorted(nodes):
        m[P]=sig[P]+(m[par(P)]/4 if P[0]>0 else 0)
        rhs=FP(P)+(m[par(P)] @ g[par(P)]/4 if P[0]>0 else 0)
        g[P]=np.linalg.solve(m[P],rhs)
        phi=psd_pow(sig[P],-1,1e-11) @ FP(P)
        gp=g[par(P)] if P[0]>0 else 0*g[P]
        de[P]=g[P]-gp; Y[P]=np.eye(d)-np.linalg.solve(m[P],sig[P]); y[P]=phi-g[P]
        # identity (5.5) modulo ker sigma(P)
        e=np.abs(sig[P] @ (y[P]-Y[P] @ (phi-gp))).max()/max(np.abs(sig[P]).max(),1e-300)
        assert e<1e-3*(1+np.abs(phi).max()),('5.5',e)
    L1=sum(de[P].conj().T @ m[P] @ de[P] for P in nodes)
    l1=np.linalg.eigvalsh((L1+L1.conj().T)/2).max()
    # random Lambda_P, vanishing on ker sigma(P)
    Lam={}
    for P in nodes:
        q=psd_pow(sig[P],.5); v=rng.normal(size=d)+1j*rng.normal(size=d); v=q @ v
        Lam[P]=np.outer(v,v.conj())*np.exp(rng.normal()*2)*(rng.random()<.7)
    ch={P:[Q for Q in nodes if Q[0]==P[0]+1 and Q[1]//2==P[1]] for P in nodes}
    # Lemma 2: minimal B
    Ls={};B2=0
    for P in sorted(nodes,reverse=True):
        Ls[P]=Lam[P]+sum((Ls[C] for C in ch[P]),0*Lam[P])
    for S_ in nodes:
        M=0*Lam[S_]; A=S_
        while True:
            M=M+(2.0**(A[0]-S_[0]))**3*sig[A]
            if A[0]==0: break
            A=par(A)
        q=np.linalg.cholesky(M+1e-14*np.trace(M).real*np.eye(d)); qi=np.linalg.inv(q)
        B2=max(B2,np.linalg.eigvalsh(qi @ Ls[S_] @ qi.conj().T).max())
    E2=sum(g[P].conj().T @ Lam[P] @ g[P] for P in nodes); l2=np.linalg.eigvalsh((E2+E2.conj().T)/2).max()/B2
    # Lemma 3: minimal B
    LL={};B3=0
    for P in sorted(nodes,reverse=True):
        In=Lam[P]+sum((LL[C] for C in ch[P]),0*Lam[P]); LL[P]=Y[P].conj().T @ In @ Y[P]
        qi=psd_pow(sig[P],-.5,1e-10); B3=max(B3,np.linalg.eigvalsh(qi @ LL[P] @ qi).max())
    E3=sum(y[P].conj().T @ Lam[P] @ y[P] for P in nodes); l3=np.linalg.eigvalsh((E3+E3.conj().T)/2).max()/max(B3,1e-300)
    return l1,l2,l3
if __name__=='__main__':
    for r in (1,2,3):
        for kind in ('random','lacunary','cluster'):
            best=np.zeros(3)
            for it in range(60):
                n=int(rng.integers(2,14)); depth=int(rng.integers(3,11))
                best=np.maximum(best,run(kind,n,r,depth))
            print(r,kind,'max over 60: Lemma1 %.6f  Lemma2 %.3f  Lemma3 %.3f'%tuple(best),flush=True)
