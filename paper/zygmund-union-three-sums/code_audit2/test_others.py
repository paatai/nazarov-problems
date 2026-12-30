# Curated by Paata Ivanisvili
# Tests (floating point): Lemma 4.1 and (4.2) for the functions that are smallest on E; Proposition 5.1; Remark 6.2 (number 0.18); Lemma 7.3.
import numpy as np, itertools, collections, functools
print=functools.partial(print,flush=True)
from helpers import rng, greedy_B3, make_B, R_of
def Ehat(iv,k):                                         # Fourier coefficient of the indicator of a union of intervals
    return sum((h-l) if k==0 else (np.exp(-2j*np.pi*k*l)-np.exp(-2j*np.pi*k*h))/(2j*np.pi*k) for l,h in iv)
bad=0; best=0; low=9
for trial in range(150):
    A=greedy_B3(int(rng.integers(4,11)),300); sh=[int(x) for x in rng.choice(np.arange(1,60),3,replace=False)]; B=make_B(A,sh,1.0,int(rng.integers(1,4)),2,300)
    if len(B)<2: continue
    R=max(1,R_of(A),R_of(B)); L=A+B; n=len(L); pts=np.sort(rng.random(2*int(rng.integers(1,6)))); iv=[(pts[2*i],pts[2*i+1]) for i in range(len(pts)//2)]; m=sum(h-l for l,h in iv)
    M=np.array([[Ehat(iv,b-a) for a in L] for b in L]); M=(M+M.conj().T)/2       # <M v,v> = int_E |sum v_a e_a|^2
    ev,V=np.linalg.eigh(M.T)
    for N in range(1,n+1):
        W=V[:,:N]; D=ev[:N].mean(); rho=W @ W.conj().T/N; d=np.real(np.diag(rho)); sA=len(A); s=collections.defaultdict(float); g=collections.defaultdict(complex)
        for i,a in enumerate(A):
            for j,b in enumerate(B): s[a-b]+=d[i]; g[a-b]+=rho[i,sA+j]
        bound=np.pi/(2*m*m)*(np.sqrt(max(D,0))+np.sqrt(2*R/N)); best=max(best,max(s.values())/bound); bad+=max(s.values())>bound*(1+1e-9)
        lo=m-2*np.sqrt(R/N)-2*np.sqrt(sum(abs(x)**2 for x in g.values())); low=min(low,D-lo); bad+=D<lo-1e-9
print('Lemma 4.1: violations',bad,' largest s_k/bound %.3f; (4.2): smallest margin %.3f'%(best,low))
mx=0
for trial in range(200):                                # Proposition 5.1
    A=greedy_B3(int(rng.integers(5,15)),3000); mode=trial%3
    if mode==0: B=[a-k for a in A for k in rng.integers(1,200,int(rng.integers(2,8)))]
    elif mode==1: B=[a+b-c for a in A for b in A for c in A if rng.random()<.05]
    else: B=[-a for a in A]+[a+int(k) for a in A[:4] for k in rng.integers(-50,50,6)]
    B=list(dict.fromkeys(B)); nu=collections.Counter(a-b for a in A for b in B); n=max(len(A),len(B))
    for K in range(2,6): mx=max(mx,sum(v*v for v in nu.values() if K<=v<=n/K)*K/n**2)
    # (a): z not in A has at most two a with z-a in A-A
    D={a-b for a in A for b in A}; SA=set(A)
    for z in {a+b-c for a in A for b in A for c in A}-SA:
        assert sum((z-a) in D for a in A)<=2
print('Prop. 5.1: largest K*sum/n^2 = %.3f (bound 20); (a) holds in all cases'%mx)
L1=[-22,-12,-4,0,2,28]; L2=[x+1 for x in L1]; G=4096; x=(np.arange(G)+.5)/G; e1=np.exp(2j*np.pi*np.outer(x,L1)); e2=np.exp(2j*np.pi*np.outer(x,L2)); bestd=9
for t in range(60):
    a=rng.normal(size=6)+1j*rng.normal(size=6); b=rng.normal(size=6)+1j*rng.normal(size=6)
    for it in range(300):
        w=np.sign(np.real((e1 @ a)*np.conj(e2 @ b))); w[w==0]=1; Mx=(e1.conj().T*w) @ e2/G; U,S,Vh=np.linalg.svd(Mx); a,b=U[:,0],Vh[0].conj()
        dd=np.sqrt(max(0,2-2*S[0]))
        if it>5 and abs(dd-old)<1e-10: break
        old=dd
    bestd=min(bestd,dd)
print('Remark 6.2: smallest ||alpha-w beta|| found: %.4f (paper: < 0.18)'%bestd)
def Zq(q,S):                                            # largest number of zeros of 1+sum c_r w^{jr}
    w=np.exp(2j*np.pi/q); best=0
    for r in range(q,0,-1):
        for J in itertools.combinations(range(q),r):
            M=np.array([[w**(j*s) for s in S] for j in J]).reshape(r,len(S)); y=-np.ones(r)
            c=np.linalg.lstsq(M,y,rcond=None)[0] if S else np.zeros(0); res=np.abs(M @ c-y).max() if S else 1
            if res<1e-9: return r
    return 0
print('Z(5,{1,2})=%d Z(6,{2,4})=%d Z(4,{2})=%d Z(6,{1})=%d Z(4,{1,2,3})=%d'%tuple(Zq(*v) for v in ((5,(1,2)),(6,(2,4)),(4,(2,)),(6,(1,)),(4,(1,2,3)))))
