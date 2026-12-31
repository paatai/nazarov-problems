# Curated by Paata Ivanisvili
# Lemmas 4.1-4.3 and the lower bound of Theorem 1.3(a) on random data
import numpy as np, math
rng=np.random.default_rng(9)
# Lemma 4.1
w=0
for _ in range(20000):
    L=rng.integers(1,6); g=1.; m=g+abs(rng.normal(size=L))*rng.choice([.1,1,5])+1j*rng.normal(size=L)*rng.choice([0,1,5]); c=rng.normal(size=L)+1j*rng.normal(size=L)
    t=rng.choice([.3,1,3,8]); ts=np.linspace(0,t,400); u=lambda s:(c[:,None]*np.exp(-m[:,None]*s)).sum(0)
    w=max(w,abs(u(np.array([t])))[0]/(8.**L*math.exp(-(L+1)/(2*L)*g*t)*abs(u(ts)).max()))
print('Lemma 4.1: largest quotient',w)
# Lemma 4.2: numerical range and contraction in the sector; also: larger angle fails
ex=0; ex2=0
for _ in range(4000):
    n=rng.integers(2,5); p=rng.choice([2.5,3,4,8]); th=math.acos(1-2/p); pi=np.exp(rng.normal(size=n)); W=np.exp(rng.normal(size=(n,n))*2); W=W+W.T; np.fill_diagonal(W,0); N=np.diag(W.sum(1)/pi)-W/pi[:,None]
    f=rng.normal(size=n)+1j*rng.normal(size=n); e,V=np.linalg.eig(N); r=rng.choice([.001,.01,.1,1])/np.abs(e).max()
    for k,a in enumerate((th,1.12*th)):
        z=r*np.exp(1j*a*rng.choice([-1,1])); g=V @ (np.exp(-z*e)*np.linalg.solve(V,f)); q=((pi*abs(g)**p).sum()/(pi*abs(f)**p).sum())**(1/p)
        if k==0: ex=max(ex,(q-1)/r)
        else: ex2=max(ex2,(q-1)/r)
print('Lemma 4.2: largest (||P_z f||/||f||-1)/|z| on the ray theta_p: %.2e (<= 0 up to rounding); for the angle 1.12 theta_p: %.2e'%(ex,ex2))
# Theorem 1.3(a), lower bound: random chains, sums of L eigenfunctions
mn=9
for _ in range(20000):
    n=rng.integers(3,8); p=rng.choice([2.5,3,4,8]); pi=np.exp(rng.normal(size=n)*rng.choice([.5,2])); W=np.exp(rng.normal(size=(n,n))*2); W=W+W.T; np.fill_diagonal(W,0); s=np.sqrt(pi); S=np.diag(W.sum(1)/pi)-W/np.outer(s,s); lam,V=np.linalg.eigh(S)
    k=rng.integers(1,n); L=rng.integers(1,n-k+1); f=(V[:,k:k+L] @ rng.normal(size=L))/s; Nf=(S @ (s*f))/s; I=(pi*np.sign(f)*abs(f)**(p-1)*Nf).sum()/(pi*abs(f)**p).sum()
    om=2/math.pi*math.asin(1-2/p); mn=min(mn,I/lam[k]/((p-1)*(p-2)/(9*p**3)*L**(-om)))
print('Theorem 1.3(a): least quotient I_p/(a_p L^{-omega_p} lambda_1) = %.2f (must be >= 1)'%mn)
