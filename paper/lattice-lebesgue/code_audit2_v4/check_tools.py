# Second paper audit, version 4: independent numerical and exact checks of single steps (evidence only; the proofs were checked by hand).
import numpy as np
from math import pi, sqrt, floor, log
from fractions import Fraction as Fr
rng=np.random.default_rng(7)
def norm(coef,f=6):
    """L^1 norm of sum a_k e(k.x), coef: dict k->a_k in Z^2, by FFT on a grid of f times the size"""
    if not coef: return 0.0
    K=np.array(list(coef)); a=np.array(list(coef.values()),complex); K=K-K.min(0); M=f*(int(K.max())+1); G=np.zeros((M,M),complex); np.add.at(G,(K[:,0],K[:,1]),a); return np.abs(np.fft.fft2(G)).mean()
def win(v,r): d=np.hypot(*v)/r; return 0.0 if d>=1 else (2/pi)*(np.arccos(d)-d*sqrt(1-d*d))
# (1) Lemma 2.3
w=9
for _ in range(60):
    S={(int(i),int(j)):1.0 for i in range(20) for j in range(20) if rng.random()<rng.choice([.15,.5,.85])}
    A=rng.integers(-3,4,(2,2)); x0=rng.integers(0,20,2)
    if round(np.linalg.det(A))==0: continue
    T={(i,j):1.0 for i in range(-45,46) for j in range(-45,46) if (x0[0]+A[0,0]*i+A[0,1]*j,x0[1]+A[1,0]*i+A[1,1]*j) in S}
    if T: w=min(w,norm(S)/norm(T))
print(f'(1) Lemma 2.3: smallest quotient of the norms {w:.4f} (must be >= 1 up to the grid error)')
# (2) Lemma 2.4 and Step 2 of the proof of Theorem 1.4 for a complement
w1=w2=w3=0
for _ in range(25):
    N=rng.uniform(9,16); b=rng.uniform(-3,3,2); r=rng.uniform(.4,1.0); box=[(i,j) for i in range(-24,25) for j in range(-24,25)]
    R={k:1.0 for k in box if rng.random()<.5}; ph={k:win(((k[0]-b[0])/N,(k[1]-b[1])/N),r) for k in box}
    nR=norm(R); w1=max(w1,norm({k:ph[k] for k in R if ph[k]>0})/nR); w2=max(w2,norm({k:v for k,v in ph.items() if v>0})); w3=max(w3,norm({k:v for k,v in ph.items() if v>0 and k not in R})/(1+nR))
print(f'(2) largest quotient left side / right side: Lemma 2.4(1) {w1:.4f}; Lemma 2.4(2) {w2:.4f}; complement (Step 2 of Theorem 1.4) {w3:.4f} (all must be <= 1)')
# (3) Theorem 1.10, Steps 2 and 3: S_a = Z^2 cap lambda U_a
th=np.array([2**.5,3**.5-1]); al=.7; F=lambda x: np.clip(.9-np.abs(x[...,0]*1.1)**al*.6-np.abs(x[...,1])**al*.5,0,1); D=2.6; bad=0; cnt=0
fr=lambda t:t-np.floor(t)
for N,lam,K in ((3000.,10.,60),(8000.,14.,90)):
    I=np.arange(K); X,Y=np.meshgrid(I,I,indexing='ij'); cols=[]; d=[]
    for i in range(2):
        e=np.zeros(2); e[i]=floor(N/lam); t=(X+e[0])*th[0]+(Y+e[1])*th[1]; q=fr(t+.5)-.5; j=np.unravel_index(np.abs(q).argmin(),q.shape); cols.append([X[j]+e[0],Y[j]+e[1]]); d.append(q[j])
    A=np.array(cols).T; d=np.array(d); E=A*lam/N-np.eye(2); m=np.stack(np.meshgrid(np.arange(-100,101),np.arange(-100,101),indexing='ij'),-1).reshape(-1,2).astype(float)
    for _ in range(40):
        a=rng.integers(0,K,2).astype(float); u=fr(a@th)
        if not .2<u<.45: continue
        k=a+m@A.T; inS=fr(k@th)<F(k/N); x=m/lam; Phi=F(a/N+x@(np.eye(2)+E).T)-lam*(x@d); inU=(np.linalg.norm(x,axis=1)<=2*(D+1))&(Phi>u); cnt+=1; bad+=int((inS!=inU).sum())
    print(f'(3) N={N:.0f}: |d|={np.abs(d).max():.1e}, |E|={np.linalg.norm(E,2):.3f}, number of points in the last S_a: {int(inS.sum())}')
print(f'    differences between S_a and Z^2 cap lambda U_a in {cnt} cases: {bad}')
# (4) Theorem 1.11: Z^2 cap p_i W = Q_{p_i} + (R_i minus p_i Z^2), exact
ps=[5,11,23,47]; C=2; Rs=[]
for p in ps:
    Q={(i,j) for i in range(p) for j in range(p)}; Rs.append(Q|{(int(i),int(j)) for i,j in rng.integers(-C*p,C*p+1,(3*p,2))})
Z={(Fr(k[0],p),Fr(k[1],p)) for p,R in zip(ps,Rs) for k in R if k[0]%p or k[1]%p}
ok=True
for p,R in zip(ps,Rs):
    L={(int(z[0]*p),int(z[1]*p)) for z in Z if (z[0]*p).denominator==1 and (z[1]*p).denominator==1}|{(i,j) for i in range(p) for j in range(p)}
    ok&= L=={k for k in R if k[0]%p or k[1]%p}|{(i,j) for i in range(p) for j in range(p)} and len(L^R)<=(4*C+1)**2
print('(4) Theorem 1.11, the set W: identity for the lattice points of p_i W holds for p =',ps,':',ok)
# (5) norms of {0,...,m}: L_N([0,1)) <= 1+ln N for integers N, false for real N slightly above 1
x=(np.arange(2**20)+.5)/2**20; D1=lambda m: np.abs(np.sin(pi*m*x)/np.sin(pi*x)).mean()
print('(5) ||{0,..,N-1}|| - 1 - ln N for N=1,2,3,10,100:',[float(round(D1(m)-1-log(m),4)) for m in (1,2,3,10,100)],'; N=1.01:',float(round(D1(2)-1-log(1.01),4)))
