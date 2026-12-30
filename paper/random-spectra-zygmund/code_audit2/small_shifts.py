# Curated by Paata Ivanisvili
# Steps (b), (c) of the proof of Proposition 7.1 for random spaces V.
# Prop 7.1, claim: test of the construction on random spaces V (k=1..3) in L^2_A, A random finite set:
# Is there y with d(y)=gamma, new space V' with mu{N_V' <= lambda} >= mu{N_V<=psi}-omega ?  (with the constants of the paper they are trivial;
# here only the geometric inequalities (b),(c) are tested with moderate lambda_i, gamma)
import numpy as np
rng=np.random.default_rng(2)
G=2048; x=np.arange(G)/G
def N(Bs,E): return (np.abs(E @ Bs)**2).sum(1)
bad=0
for t in range(300):
    n=int(rng.integers(3,10)); fr=np.sort(rng.choice(np.arange(-60,60),n,replace=False)); E=np.exp(2j*np.pi*np.outer(x,fr))
    k=int(rng.integers(1,min(n,4))); B=np.linalg.qr(rng.normal(size=(n,k))+1j*rng.normal(size=(n,k)))[0]; P=B @ B.conj().T
    gam=rng.uniform(.02,.14); lam_i=10**rng.uniform(-2,0.5)
    def Py(y): D=np.exp(2j*np.pi*fr*y); C=D[:,None]*B; return C @ C.conj().T,C
    ys=np.linspace(0,.5,4001); d=np.array([np.linalg.norm(P-Py(y)[0],2) for y in ys[:400]]); 
    idx=np.where(d>=gam)[0]
    if len(idx)==0: continue
    lo,hi=ys[idx[0]-1],ys[idx[0]]
    for _ in range(40):
        mid=(lo+hi)/2
        if np.linalg.norm(P-Py(mid)[0],2)>=gam: hi=mid
        else: lo=mid
    y=hi; Q,C=Py(y); I=np.eye(n)
    NV=N(B,E); NVy=N(C,E)
    h=B-Q @ B; 
    assert (np.linalg.norm(h,axis=0)<=gam+1e-9).all()
    H=(np.abs(E @ h)**2).sum(1); assert (NV<=2*NVy+2*H+1e-9).all()
    a=np.linalg.norm((I-Q) @ P,2); b=np.linalg.norm((I-P) @ Q,2)
    if a>=b: V1,V2,P1=C,B,Q
    else: V1,V2,P1=B,C,P
    u,s,vh=np.linalg.svd((I-P1) @ V2); f=V2 @ vh[0].conj(); g=f-P1 @ f; assert abs(np.linalg.norm(g)-gam)<1e-6
    V=np.column_stack([V1,g/np.linalg.norm(g)]); NN=N(V,E); ok=(NV<=lam_i)&(NVy<=lam_i)
    if (NN[ok]>5*lam_i/gam**2+1e-6).any(): bad+=1
print('violations of (c):',bad)
