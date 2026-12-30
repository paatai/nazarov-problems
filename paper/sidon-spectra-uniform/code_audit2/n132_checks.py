# Curated by Paata Ivanisvili
# Paper audit 2, N132 (paper/sidon-spectra-uniform): attempts to break single lemmas.
import numpy as np, itertools, math
from collections import Counter
rng=np.random.default_rng(7)
def Rmax(L):
    c=Counter(a-b for a in L for b in L if a!=b); return max(c.values()) if c else 0
def greedyB(n,g,lim):           # random set with R <= g in [0,lim)
    S=[]; c=Counter()
    for x in rng.permutation(lim):
        x=int(x); d=Counter(); ok=True
        for s in S:
            d[x-s]+=1; d[s-x]+=1
        if all(c[t]+m<=g for t,m in d.items()):
            S.append(x); c.update(d)
        if len(S)>=n: break
    return S
# (A) Proposition 3.1, Step 1: sum_{v!=v'}|(M*M)_{v'v}|^2 <= R ||psi||_4^4 and #(B_i cap B_i') <= R
worst=0; wint=0
for _ in range(60):
    g=int(rng.integers(1,4)); lim=int(rng.integers(150,500)); D=lim
    L1=greedyB(40,g,lim)
    L2=[x+int(rng.integers(0,4)) for x in L1] if rng.random()<.5 else greedyB(40,g,lim)
    L2=sorted(set(L2)); R=max(Rmax(L1),Rmax(L2))
    K=2*lim+10
    typ=rng.integers(0,3)
    r=np.arange(-K,K+1)
    if typ==0: c=(rng.normal(size=K)+1j*rng.normal(size=K))/np.arange(1,K+1)**rng.uniform(.3,1)
    elif typ==1: c=np.sin(np.pi*np.arange(1,K+1)*rng.uniform(.1,.5))/(np.pi*np.arange(1,K+1))*(1+0j)
    else: c=(rng.random(K)<.1)*np.exp(2j*np.pi*rng.random(K))
    ph=np.concatenate([np.conj(c[::-1]),[0.4],c])
    eps=np.quantile(np.abs(ph),rng.uniform(.5,1)); p=np.where((np.abs(ph)<eps)&(r!=0),np.abs(ph),0)
    M=np.array([[ph[u-v+K] if p[u-v+K]>0 else 0 for v in L1] for u in L2])
    G=M.conj().T @ M; off=(np.abs(G)**2).sum()-(np.abs(np.diag(G))**2).sum()
    psi4=(np.abs(np.convolve(p,p[::-1]))**2).sum()   # || |psi|^2 ||_2^2
    if psi4>0: worst=max(worst,off/(R*psi4))
    S2=set(L2)
    for a,b in itertools.combinations(L1,2): wint=max(wint,sum(1 for x in L2 if x-a+b in S2)-R)
print("(A) max ratio off-diagonal HS^2/(R||psi||_4^4) =",worst," max(#(B_i cap B_j)-R) =",wint)
# (B) Lemma 6.4: good => R <= 2 (integers); in Z/3 the bound 3 occurs
def good(B):
    B=list(B)
    for m in range(1,5):
        for C in itertools.combinations(B,m):
            for s in itertools.product((1,-1),repeat=m-1):
                if C[0]+sum(x*y for x,y in zip(s,C[1:]))==0: return False
    return True
cnt=Counter()
for _ in range(4000):
    n=int(rng.integers(3,8)); B=set(int(x) for x in rng.integers(1,60,n))
    if rng.random()<.5: B=set(x if rng.random()<.5 else -x for x in B)
    if good(B): cnt[Rmax(B)]+=1
print("(B) distribution of R(B) over random good sets of integers:",dict(cnt)," example {1,3,5}: good",good({1,3,5}),"R",Rmax({1,3,5}))
# (C) Example 9.1
for q in (5,7,11,13,17):
    chi=np.array([0]+[1 if pow(x,(q-1)//2,q)==1 else -1 for x in range(1,q)])
    inv=[0]+[pow(x,-1,q) for x in range(1,q)]
    s,t=np.meshgrid(np.arange(q),np.arange(q),indexing='ij')
    f=sum(chi[x]*np.exp(2j*np.pi*((s*x+t*inv[x])%q)/q) for x in range(1,q))
    E=chi[s]*chi[t]==-1
    L=[(x,inv[x]) for x in range(1,q)]
    c=Counter(((a[0]-b[0])%q,(a[1]-b[1])%q) for a in L for b in L if a!=b)
    u=np.fft.fft2(chi[s]*chi[t])/q**2
    print("(C) q=%d: R=%d, max|f| on E_q=%.1e, mu(E_q)-0.5(1-1/q)^2=%.1e, max|u^|*q=%.3f, norm^2=%g"%(q,max(c.values()),np.abs(f[E]).max(),E.mean()-.5*(1-1/q)**2,np.abs(u).max()*q,(np.abs(f)**2).mean()))
# (D) (8.1) for theta_j=3^j, f = sum_{|m|<=2} c_m e_m
N=6; th=[3**j for j in range(N)]
fr=[0]+[s*a for a in th for s in (1,-1)]+[s1*a+s2*b for a,b in itertools.combinations(th,2) for s1 in (1,-1) for s2 in (1,-1)]
assert len(set(fr))==len(fr)
mx={}
X=8192; x=np.arange(X)/X; W=np.exp(2j*np.pi*np.outer(x,fr))
for tr in range(300):
    c=rng.normal(size=len(fr))+1j*rng.normal(size=len(fr))
    if tr%3==0: c=np.ones(len(fr))
    if tr%3==1: c=np.abs(c)
    F=np.abs(W @ c); n2=np.linalg.norm(c)
    for q in (4,6,8): mx[q]=max(mx.get(q,0),(F**q).mean()**(1/q)/n2/(8*q))
print("(D) max of ||f||_q/(8q||f||_2):",{k:round(float(v),4) for k,v in mx.items()})
# (E) graph example: incidence graph of PG(2,q), theta_v=3^v
for q in (2,3,5):
    P=[p for p in itertools.product(range(q),repeat=3) if any(p) and next(a for a in p if a)==1]
    ed=[(i,len(P)+j) for i,a in enumerate(P) for j,b in enumerate(P) if sum(x*y for x,y in zip(a,b))%q==0]
    th=[3**i for i in range(2*len(P))]
    L1=[th[a]+th[b] for a,b in ed]
    print("(E) q=%d: %d edges, R(Lambda_1)=%d, R(Lambda_2)=%d, R(union)=%d"%(q,len(ed),Rmax(L1),Rmax(th),Rmax(L1+th)))
# complete graph: sums theta_u+theta_v without the condition on R
th=[3**i for i in range(12)]; L=[a+b for a,b in itertools.combinations(th,2)]
print("(E') complete graph on 12 vertices: R(Theta_2-sums)=",Rmax(L))
# (F) constants in Lemma 6.2
print("(F) 2pi/38=%.5f < 1/6=%.5f"%(2*math.pi/38,1/6))
