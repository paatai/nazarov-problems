# Curated by Paata Ivanisvili
# Hostile audit A of N233: alternating minimization of int_E |P|^2 / int |P|^2 over E (mu(E)=m, sublevel sets) and P with spectrum in random A
import numpy as np, sys
def run(n,p,m,seed,starts,rounds=60):
    rng=np.random.default_rng(seed); N=int(n**p); A=np.sort(rng.choice(np.arange(1,n+1),N,replace=False)); L=8*n
    D=(A[:,None]-A[None,:])%L; best=1
    # longest AP in A (length>=3), for structured starts
    S=set(A.tolist()); ap=[]
    for i,a in enumerate(A):
        for b in A[i+1:]:
            d=b-a
            if a-d in S: continue
            k=2
            while a+k*d in S: k+=1
            if k>=3: ap.append((k,a,d))
    ap.sort(reverse=True); vals=[]
    for st in range(starts):
        c=np.zeros(N,complex)
        if st<min(len(ap),starts//2):
            k,a,d=ap[st]; idx=[int(np.where(A==a+j*d)[0][0]) for j in range(k)]
            from math import comb
            for j,i in enumerate(idx): c[i]=(-1)**j*comb(k-1,j)
            c+=1e-3*(rng.standard_normal(N)+1j*rng.standard_normal(N))
        else:
            s=int(rng.integers(2,N+1)); I=rng.choice(N,s,replace=False); c[I]=rng.standard_normal(s)+1j*rng.standard_normal(s)
        val=1
        for r in range(rounds):
            C=np.zeros(L,complex); C[A]=c; V=np.abs(np.fft.ifft(C)*L)**2
            th=np.partition(V,int(m*L)-1)[int(m*L)-1]; E=(V<=th).astype(float); F=np.fft.fft(E)/L
            w,W=np.linalg.eigh(F[D]); c=W[:,0]; v=w[0]
            if v>val*(1-1e-3): break
            val=v
        vals.append(val); best=min(best,val)
    return N,(ap[0][0] if ap else 2),best
p=float(sys.argv[1]); m=float(sys.argv[2]); starts=int(sys.argv[4])
for n in [int(x) for x in sys.argv[3].split(',')]:
    r=[run(n,p,m,sd,starts) for sd in range(3)]
    print("p=%.2f m=%.2f n=%d N=%d"%(p,m,n,r[0][0])," longest AP",[x[1] for x in r]," best ratio found",["%.2e"%x[2] for x in r],flush=True)
