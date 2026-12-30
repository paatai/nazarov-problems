# Curated by Paata Ivanisvili
# Hostile audit A of N233: planted structure A = S+B (Lemma 4 fails for |B| large). Test of (6.2), (6.3) in a case where Psi is NOT small.
import numpy as np
from potential import maximizer,J,s_w
rng=np.random.default_rng(3)
def sq(F): return np.sum(np.abs(F)**2,axis=1)
def test(ns,nb,K,eps,reps,n=300):
    L=2*n+7; x=np.arange(L)
    while True:
        S=rng.choice(np.arange(1,n//2),ns,replace=False); B=rng.choice(np.arange(1,n//2),nb,replace=False)
        T=(S[:,None]+B[None,:]).ravel()
        if len(set(T.tolist()))==ns*nb: break
    M=nb; f={}
    c=np.exp(2j*np.pi*rng.random(ns))/np.sqrt(ns*M)
    for i,s in enumerate(S):
        for j,b in enumerate(B):
            v=np.zeros(M,complex); v[j]=c[i]; f[int(s+b)]=v
    A=list(f); E={a:np.exp(2j*np.pi*a*x/L) for a in A}
    P=lambda I: sum((E[a][:,None]*f[a][None,:] for a in I),np.zeros((L,M),complex))
    F=P(A); wl=np.ones(L); winf=1+sq(F)       # one level: omega_l = 1, omega_infinity = 1+|f|^2
    ph=maximizer(sq(F),winf,eps)[0]; Psi=J(ph,sq(F),winf); Psi1=J(maximizer(sq(F),wl,eps)[0],sq(F),wl)
    first=[];second=[];near=[];cond=[]
    for t in range(reps):
        lab={a:int(rng.integers(1,K+1)) for a in A}; f1=s2=co=0; nm=0
        for k in range(1,K+1):
            r=K-k+1; Sk=[a for a in A if lab[a]<k]; D=[a for a in A if lab[a]==k]; R=[a for a in A if lab[a]>=k]
            FS=P(Sk); FD=P(D); phi=maximizer(sq(FS),wl,eps)[0]; h=sq(FS+FD)-sq(FS)
            f1+=np.mean(phi*h); s2+=np.mean(s_w(h,wl))
            Yh=np.fft.fft(phi[:,None]*FS,axis=0)/L; pR=sum(np.linalg.norm(f[a])**2 for a in R)
            nb_=sum(np.linalg.norm(f[a])*np.linalg.norm(Yh[a]) for a in R); nm=max(nm,nb_)
            co+=2/r*nb_+(eps/r+1/r**2)*pR
        first.append(f1);second.append(s2);near.append(nm);cond.append(co)
    m=np.mean
    print("|S|=%d |B|=M=%d K=%d eps=%.2f: Psi(omega_inf)=%.3f Psi(omega=1)=%.3f <= first %.3f + second %.3f = %.3f;  first <= bound (6.3) %.3f; Near=%.3f"%(ns,nb,K,eps,Psi,Psi1,m(first),m(second),m(first)+m(second),m(cond),m(near)))
for (ns,nb,K,eps,reps) in [(12,6,6,0.2,6),(12,6,20,0.2,4),(12,6,60,0.2,3),(20,5,60,0.2,3),(6,12,60,0.3,3)]:
    test(ns,nb,K,eps,reps)
# the same with random spectrum without structure
def rnd(N,M,K,eps,reps,n=300):
    L=2*n+7; x=np.arange(L); A=[int(a) for a in rng.choice(np.arange(1,n+1),N,replace=False)]
    U=np.linalg.qr(rng.standard_normal((N,M))+1j*rng.standard_normal((N,M)))[0]/np.sqrt(M); f={a:U[i] for i,a in enumerate(A)}
    E={a:np.exp(2j*np.pi*a*x/L) for a in A}; P=lambda I: sum((E[a][:,None]*f[a][None,:] for a in I),np.zeros((L,M),complex))
    F=P(A); Psi=J(maximizer(sq(F),np.ones(L),eps)[0],sq(F),np.ones(L)); fi=[];se=[]
    for t in range(reps):
        lab={a:int(rng.integers(1,K+1)) for a in A}; f1=s2=0
        for k in range(1,K+1):
            FS=P([a for a in A if lab[a]<k]); FD=P([a for a in A if lab[a]==k]); phi=maximizer(sq(FS),np.ones(L),eps)[0]; h=sq(FS+FD)-sq(FS)
            f1+=np.mean(phi*h); s2+=np.mean(s_w(h,np.ones(L)))
        fi.append(f1);se.append(s2)
    print("random A, N=%d M=%d K=%d: Psi=%.3f <= first %.3f + second %.3f"%(N,M,K,Psi,np.mean(fi),np.mean(se)))
rnd(72,6,60,0.2,3); rnd(72,24,60,0.2,3)
