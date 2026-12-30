# Curated by Paata Ivanisvili
# Lemmas 2.2, 2.3, 2.5, 3.1 and the Lipschitz constant in Section 9.2: random attempts to refute them.
import numpy as np, itertools, math
rng=np.random.default_rng(5)
G=4096; x=np.arange(G)/G
def ev(freqs,c): return np.exp(2j*np.pi*np.outer(x,freqs)) @ c
# Lemma 2.2 / 2.3: worst ratios int_E|P|^2/||P||^2 for sublevel sets E of |P| of measure m
w22=1e9; w23=1e9
def tv(v,m): return m/(2*v)*(m/4)**(2*4**v)
for t in range(400):
    v=int(rng.integers(1,4)); fr=rng.choice(np.arange(-40,40),v,replace=False); c=rng.normal(size=v)+1j*rng.normal(size=v)
    P=np.abs(ev(fr,c))**2; m=rng.uniform(.05,1); k=max(1,int(m*G)); I=np.sort(P)[:k].sum()/G; w22=min(w22,math.log(I/P.mean()+1e-300)-math.log(tv(v,k/G)))
    n=int(rng.integers(1,9)); c=rng.normal(size=n)+1j*rng.normal(size=n); P=np.abs(ev(np.arange(1,n+1),c))**2
    # extremal f for a random union of arcs: smallest eigenvector
    E=np.zeros(G,bool)
    for _ in range(int(rng.integers(1,4))): a=rng.integers(G); E[(a+np.arange(int(rng.integers(20,600))))%G]=True
    F=np.exp(2j*np.pi*np.outer(x[E],np.arange(1,n+1))); H=F.conj().T @ F/G; lam=np.linalg.eigvalsh(H)[0]; m=E.mean()
    w23=min(w23,math.log(max(lam,1e-17))-(2*n+1)*math.log(m/20))
print('Lemma 2.2 min log(ratio/bound)',w22,' Lemma 2.3',w23)
# Lemma 3.1
mx=0
for t in range(3000):
    N=int(rng.integers(1,200)); c=rng.pareto(rng.uniform(.3,3),N); c/=np.linalg.norm(c); s0=1/ c.max()**2*rng.uniform(.3,1); s0=max(1,min(s0,1/c.max()**2))
    a=np.sort(c)[::-1]; i=0;k=0;S=0
    while i<N:
        sk=2**k*s0; b=a[i:i+int(sk)]; S+=sk*b[0]**2; i+=int(sk); k+=1
    mx=max(mx,S)
print('Lemma 3.1 max sum alpha^2 =',mx,'(bound 5)')
# Lemma 2.5
for t in range(200):
    N=int(rng.integers(1,4)); Q=rng.integers(-30,30,N); kap=rng.uniform(.3,.9)
    L1=int((2*N/kap)**2)+1; 
    H={0}; L=0; Hs=[H]
    def HL(L): return {sum(j*r for j,r in zip(js,Q)) for js in itertools.product(range(L+1),repeat=N)}
    L=0; A=HL(0)
    while True:
        B=HL(L+1)
        if len(B)<=(1+kap)*len(A): break
        A=B; L+=1
    assert L<L1
    for r in Q: assert len(A & {h+r for h in A})>=(1-kap)*len(A)-1e-9
    assert len({a-b for a in A for b in A})<=(3*N/kap)**(4*N)
print('Lemma 2.5 ok')
# Lipschitz constant of Phi in 9.2 and inequality |Phi|^2<=Phi conj z
def Phi(z,l): r=np.abs(z); return np.clip(2*r/l-1,0,1)*z
z=(rng.normal(size=10**6)+1j*rng.normal(size=10**6)); w=z+ (rng.normal(size=10**6)+1j*rng.normal(size=10**6))*10**rng.uniform(-4,0,10**6)
print('Lip',np.max(np.abs(Phi(z,1.3)-Phi(w,1.3))/np.abs(z-w)))
