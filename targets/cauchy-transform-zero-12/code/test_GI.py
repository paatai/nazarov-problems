# Curated by Paata Ivanisvili
# (GI_n) on the outside of |w-1|<r with poles at x0=oo (q0=1/w) and x1=0 (q1=w), orders 1..n.
import numpy as np
rng=np.random.default_rng(4)
def slitdata(r,n,N=60,M=600):
    """real-linear maps A -> regular coefficients of P_A; returns S (complex linear), K (antilinear) as matrices: beta(S_A)=S A, beta(K_A)=K conj(A)"""
    th=2*np.pi*(np.arange(M)+.5)/M; w=1+r*np.exp(1j*th); d=2*n
    B=np.array([(r/(w-1))**k for k in range(1,N+1)]).T
    A=np.hstack([B.imag,B.real,-np.ones((M,1))])           # Im(sum (x+iy) b)=x Im b + y Re b
    pol=[w**l for l in range(1,n+1)]+[w**(-l) for l in range(1,n+1)]
    def beta(vec):
        s=sum(v*p for v,p in zip(vec,pol)); x=np.linalg.lstsq(A,-s.imag,rcond=1e-13)[0]; a=x[:N]+1j*x[N:2*N]
        out=[]
        # at oo: coefficient of w^-l of sum a_k (r/(w-1))^k ; at 0: coefficient of w^l
        from math import comb
        for l in range(1,n+1): out.append(sum(a[k-1]*r**k*comb(l-1,k-1) for k in range(1,l+1)))
        for l in range(1,n+1): out.append(sum(a[k-1]*(-r)**k*comb(k+l-1,l) for k in range(1,N+1)))
        # polar parts w^l at oo are regular at 0 (coefficient of w^l) and vice versa
        for l in range(n): out[l]+=vec[n+l]; out[n+l]+=vec[l]
        return np.array(out)
    E=np.eye(d); P1=np.array([beta(e) for e in E]).T; Pi=np.array([beta(1j*e) for e in E]).T
    return (P1-1j*Pi)/2,(P1+1j*Pi)/2
def psi_a(u):
    s=np.sqrt(u*u-4+0j); return np.where(abs(u+s)>abs(u-s),(u+s)/2,(u-s)/2)
def chain(w,r,par):
    z=(w-1)/r; m=len(par)//2-1
    for k in range(m):
        ee=np.exp(1j*par[2*k]); h=abs(par[2*k+1]); y=z/ee; s=h*h/(1+h); z=psi_a((y+1/y+2)*(4+s)/4-2)*ee
    b=np.tanh(abs(par[2*m]))*np.exp(1j*par[2*m+1]); return z+b/z
def G(f,n):
    """regular coefficients of r_A(f) for unit polar parts"""
    M=256; t=np.exp(2j*np.pi*np.arange(M)/M); e=.02; R=60.
    f0=f(np.array([1e-9+0j]))[0]; F0=f(e*t); FR=f(R*t)
    def lau(v,rad,k): return (np.fft.fft(v)/M)[k%M]/rad**k
    d=2*n; cand=[lambda v,l=l:(v-f0)**l for l in range(1,n+1)]+[lambda v,l=l:(v-f0)**(-l) for l in range(1,n+1)]
    pol=np.array([[lau(c(FR),R,l) for c in cand] for l in range(1,n+1)]+[[lau(c(F0),e,-l) for c in cand] for l in range(1,n+1)])
    reg=np.array([[lau(c(FR),R,-l) for c in cand] for l in range(1,n+1)]+[[lau(c(F0),e,l) for c in cand] for l in range(1,n+1)])
    return reg @ np.linalg.inv(pol)
for r in (.5,.8):
    for n in (1,2):
        S,K=slitdata(r,n); W=np.diag(np.tile(np.arange(1,n+1),2)); 
        print('r',r,'n',n,'S symmetric %.1e'%abs(W @ S-(W @ S).T).max(),' W K hermitian %.1e'%abs(W @ K-(W @ K).conj().T).max(),' eig(WK)',np.round(np.linalg.eigvalsh(W @ K),6))
        def mineig(g):
            q=W @ (g-S); H=np.block([[ (W @ K), q.conj().T.conj().T.conj() if False else q.conj()],[q,(W @ K).conj()]]); H=(H+H.conj().T)/2; sc=np.sqrt(np.diag(W @ K).real); sc=np.concatenate([sc,sc]); return np.linalg.eigvalsh(H/np.outer(sc,sc))[0]
        vals=[]; asym=0
        for i in range(1500):
            m=rng.integers(0,6); par=np.empty(2*m+2); par[0:2*m:2]=rng.uniform(0,6.28,m); par[1:2*m:2]=rng.exponential(.5,m); par[2*m]=rng.exponential(2.); par[2*m+1]=rng.uniform(0,6.28)
            g=G(lambda w:chain(w,r,par),n); asym=max(asym,abs(W @ g-(W @ g).T).max()); vals.append(mineig(g))
        bad=[mineig(G(lambda w,c=c:(w-1)/r+c*r/(w-1),n)) for c in (.5,.99,1.01,1.2,2.)]
        print('   injective maps: min eigenvalue over 1500 maps %.2e (>= 0 expected), symmetry of G %.1e; z+c/z for c=.5,.99,1.01,1.2,2: '%(min(vals),asym),np.round(bad,4))
