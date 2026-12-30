# Curated by Paata Ivanisvili
# Search for bad sets E: inf over f in L^2_Lambda and mu(E)=m of int_E |f|^2, by alternating minimisation (E = m-quantile of |f|^2, f = lowest eigenvector).
# E is a union of cells of length 1/G; the matrix of the compression is exact for such E. The values are upper bounds for the infimum (evidence only).
import numpy as np, itertools, sys
from collections import Counter
rng=np.random.default_rng(11)
def plane(q):
    P=[(1,a,b) for a in range(q) for b in range(q)]+[(0,1,a) for a in range(q)]+[(0,0,1)]; n=len(P)
    return [(i,n+j) for i,x in enumerate(P) for j,y in enumerate(P) if sum(s*t for s,t in zip(x,y))%q==0],2*n
petersen=[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]+[(5+i,5+(i+2)%5) for i in range(5)]
def labels(E,n,L):                                    # random labels with R(L1),R(L2) <= 2 and at most 2 non-special representations
    while True:
        r=[int(z) for z in rng.choice(np.arange(1,L),n,replace=False)]; A=[r[u]+r[v] for u,v in E]
        if len(set(A+r))<len(A)+n: continue
        c1=Counter(a-b for a in A for b in A if a!=b); c2=Counter(a-b for a in r for b in r if a!=b); s={(r[u]+r[v],r[w]) for u,v in E for w in (u,v)}
        c3=Counter(a-b for a in A for b in r if (a,b) not in s)
        if max(c1.values())<=2 and max(c2.values())<=2 and max(c3.values())<=2: return A+r
def inf(lam,m,G,starts,it=40):
    lam=np.array(lam); D=lam[:,None]-lam[None,:]; K=len(lam); best=9; assert abs(D).max()<G//4
    kk=np.where(D==0,1,D); fac=np.where(D==0,1/G,np.sin(np.pi*kk/G)/(np.pi*kk))*np.exp(-1j*np.pi*D/G); q=int(round(m*G))
    for s in range(starts):
        c=rng.normal(size=K)+1j*rng.normal(size=K); old=9
        for _ in range(it):
            a=np.zeros(G,complex); a[lam%G]=c*np.exp(1j*np.pi*lam/G); f=abs(np.fft.ifft(a))**2
            e=np.zeros(G,np.float32); e[np.argpartition(f,q)[:q]]=1; h=np.fft.fft(e)
            w,V=np.linalg.eigh((h[D%G]*fac+(h[D%G]*fac).conj().T)/2); c=V[:,0]
            if old-w[0]<1e-4*w[0]: break
            old=w[0]
        best=min(best,w[0])
    return best
fam=[('star K_1,8',[(0,i) for i in range(1,9)],9,2**13),('path P_9',[(i,i+1) for i in range(8)],9,2**13),('Petersen',petersen,10,2**14)]
E2,n2=plane(2); fam.append(('PG(2,2)',E2,n2,2**15)); E3,n3=plane(3); fam.append(('PG(2,3)',E3,n3,2**17))
for name,E,n,L in fam:
    G=L*16; lam=labels(E,n,L); st=30 if G<=2**19 else 6
    ref=[int(z) for z in rng.choice(np.arange(1,2*L),len(lam),replace=False)]
    print('%-11s #Lambda=%2d  '%(name,len(lam))+'  '.join('m=%.2f: %.4f (random set of the same size %.4f)'%(m,inf(lam,m,G,st),inf(ref,m,G,st)) for m in (.5,.25))); sys.stdout.flush()
