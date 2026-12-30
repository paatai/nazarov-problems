# Curated by Paata Ivanisvili
# Numerical check of the steps (4.1)-(4.5) of Proposition 12 (constructor_B3.md) on small examples in Z_n (group version).
# F_p^3 example: A={(s,cs,cs^2)}, B={(-t,ct,ct^2)}; plus a random projection. Not part of the proof.
import itertools, math, random
import numpy as np
rng=np.random.default_rng(1)
def Pt(r,t,m=200000):
    z=(rng.normal(size=m)+1j*rng.normal(size=m))/math.sqrt(2)
    c=(rng.normal(size=m)+1j*rng.normal(size=m))/math.sqrt(2)
    w=r*z+math.sqrt(max(0,1-r*r))*c
    return np.mean((abs(z)**2>=t)&(abs(w)**2>=t))
print('Lemma 13: t, r, P_t(r), lower e^-2t, upper e^-2t+r^2 e^-t')
for t in (0.5,1.0,2.0):
    for r in (0.0,0.3,0.6,0.9,1.0):
        print(t,r,round(Pt(r,t),4),round(math.exp(-2*t),4),round(math.exp(-2*t)+r*r*math.exp(-t),4))
def test(p,N,mix,tau=0.0):
    G=lambda x:tuple(v%p for v in x)
    cl=range(1,p)
    A=[(c,s) for c in cl for s in range(p) if s!=0]; B=[(c,t) for c in cl for t in range(p) if t!=0]
    pa={(c,s):G((s,c*s,c*s*s)) for c,s in A}; pb={(c,t):G((-t,c*t,c*t*t)) for c,t in B}
    ptsA=sorted(set(pa.values())); ptsB=sorted(set(pb.values())-set(ptsA))
    na,nb=len(ptsA),len(ptsB); lam=ptsA+ptsB; n=na+nb
    if mix=='struct':
        V=np.zeros((n,N),complex)
        idx={v:i for i,v in enumerate(lam)}
        for l in range(N):
            c=l+1
            for s in range(1,p): V[idx[pa[(c,s)]],l]=1
            for t in range(1,p):
                if pb[(c,t)] in idx: V[idx[pb[(c,t)]],l]=1
        V,_=np.linalg.qr(V+1e-9*rng.normal(size=V.shape))
    else:
        V,_=np.linalg.qr(rng.normal(size=(n,N))+1j*rng.normal(size=(n,N)))
    rho=V @ V.conj().T/N; d=np.real(np.diag(rho))
    ia={v:i for i,v in enumerate(ptsA)}
    diff=lambda x,y:tuple((a-b)%p for a,b in zip(x,y)); add=lambda x,y:tuple((a+b)%p for a,b in zip(x,y))
    # multiplicities
    from collections import Counter
    RA=max(Counter(diff(x,y) for x in ptsA for y in ptsA if x!=y).values()); RB=max(Counter(diff(x,y) for x in ptsB for y in ptsB if x!=y).values()); R=max(RA,RB)
    ks=sorted(set(diff(a,b) for a in ptsA for b in ptsB))
    w={k:0 for k in ks}
    for i,a in enumerate(ptsA):
        for j,b in enumerate(ptsB): w[diff(a,b)]+=rho[i,na+j]
    eps=sum(abs(x)**2 for x in w.values())
    # block matrix
    M=np.zeros((nb*N,nb*N),complex)
    for k in ks:
        z=np.zeros(nb*N,complex)
        for j,b in enumerate(ptsB):
            a=add(b,k)
            if a in ia: z[j*N:(j+1)*N]=V[ia[a]]/math.sqrt(N)
        M+=np.outer(z,z.conj())
    for j in range(nb): M[j*N:(j+1)*N,j*N:(j+1)*N]=0
    ev=np.linalg.eigvalsh(M); tr3=float(np.sum(ev**3)); hs=float(np.sum(ev**2))
    print(mix,'p',p,'N',N,'R',R,'eps',round(eps,4),'minev*N',round(ev[0]*N,3),'HS2<=R^2:',round(hs,4),'(4.1):',round(tr3,5),'>=',round((max(eps-1/N,0))**3-R*R/N,5))
    # triangle sum
    lines={}
    for j,b in enumerate(ptsB):
        for i,a in enumerate(ptsA): lines.setdefault(diff(a,b),{})[j]=i
    pair={}
    for k,Y in lines.items():
        for j1,i1 in Y.items():
            for j2,i2 in Y.items():
                if j1!=j2: pair.setdefault((j1,j2),[]).append((i1,i2))
    S=0; t=1.0
    r=abs(rho[:na,:na])/np.sqrt(np.outer(d[:na],d[:na]))
    # P_t via chaos: numerical integration of Laguerre series
    from numpy.polynomial import laguerre as La
    x=np.linspace(t,60,20001); cn=[]
    for m in range(60):
        cm=np.zeros(m+1); cm[m]=1; y=La.lagval(x,cm)*np.exp(-x); cn.append(np.trapezoid(y,x) if hasattr(np,'trapezoid') else np.trapz(y,x))
    P=sum((np.minimum(r,1)**(2*m))*cn[m]**2 for m in range(60))
    kap=np.sqrt(np.outer(d[:na],d[:na]))*math.exp(t)*P
    KK=0
    for (j1,j2),L in pair.items():
        for a12,a21 in L:
            for j3 in range(nb):
                for a23,a32 in pair.get((j2,j3),[]):
                    for a31,a13 in pair.get((j3,j1),[]):
                        S+=rho[a12,a13]*rho[a23,a21]*rho[a31,a32]
                        if a12!=a13 and a23!=a21 and a31!=a32: KK+=kap[a12,a13]*kap[a23,a21]*kap[a31,a32]
    # int (F-p)^3 by DFT on Z_p^3
    Fh=np.zeros((p,p,p))
    for i,a in enumerate(ptsA):
        for i2,a2 in enumerate(ptsA):
            Fh[diff(a,a2)]+=kap[i,i2]
    Fh[0,0,0]=0
    F=np.real(np.fft.fftn(Fh)); I3=float(np.mean(F**3))
    print('   (4.2) tr M^3',round(tr3,6),'triangles',np.round(S,6),'| (4.5)',round(KK,5),'<= R*int',round(R*I3,5))
test(5,4,'struct'); test(5,6,'random'); test(7,6,'struct')
