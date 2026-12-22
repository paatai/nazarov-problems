# Curated by Paata Ivanisvili
# Lemma F by characters (exact): for k!=0 the expectation of e(k0 (x-eta_J)+sum_{j>J} k_j theta_j) is 0, for arbitrary N_j; and Lemma G, Theorem 3 numerically.
import itertools, random, numpy as np
from fractions import Fraction as Fr
def char_zero(N,J,k0,k):          # k: dict j->k_j, j>J (1-based)
    n=len(N)
    if k0+sum(k[j]*N[j-1] for j in k)!=0: return True          # integral over x
    for i in range(J+1,n+1):                                     # integral over h_i in [0,1/N_i): e(-h_i s_i)
        s=k0+sum(k[j]*N[j-1] for j in k if j<i)
        if s!=0 and Fr(s,N[i-1]).denominator==1: return True    # h_i contributes eta_j for j<i
    return False
rng=random.Random(1); cnt=0
for _ in range(400):
    n=rng.randint(1,4); N=[rng.randint(1,12) for _ in range(n)]
    for J in range(0,n+1):
        for v in itertools.product(range(-2,3),repeat=n-J+1):
            if any(v):
                assert char_zero(N,J,v[0],{J+1+i:v[1+i] for i in range(n-J)}); cnt+=1
print("Lemma F: all",cnt,"nontrivial characters have expectation 0 (random N_j in 1..12, any order, n<=4)")
r=np.random.default_rng(3); S=20000
for Q in (10,100,1000):
    n=6; N=[Q**j for j in range(1,n+1)]; K=[(i,j) for i in range(n) for j in range(i)]
    # exact integers: x = X/Q^(n+3)
    M=Q**(n+3); X=[int.from_bytes(r.bytes(16),'little')%M for _ in range(S)]; x=np.array([[ (X_*N_%M)/M for N_ in N] for X_ in X])
    h=r.random((S,n))/np.array([float(a) for a in N]); eta=np.array([h[:,j+1:].sum(1) for j in range(n)]).T; th=(x-eta*np.array([float(a) for a in N]))%1
    c=r.normal(size=len(K))+1j*r.normal(size=len(K)); b=r.normal(size=n)+1j*r.normal(size=n); s=np.sqrt((abs(c)**2).sum()+(abs(b)**2).sum()); c/=s; b/=s
    F=lambda t: np.exp(2j*np.pi*t)@b+sum(c[l]*np.exp(2j*np.pi*(t[:,i]+t[:,j])) for l,(i,j) in enumerate(K))
    e=np.sqrt((abs(F(x)-F(th))**2).mean()); print(f"Q={Q}: ||f-f~||={e:.5f}, bound 2 pi d D/(Q-1)={4*np.pi/(Q-1):.5f}; P(|f|<=.1)={np.mean(abs(F(x))<=.1):.4f}, P(|f~|<=.1)={np.mean(abs(F(th))<=.1):.4f}")
