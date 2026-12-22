# Curated by Paata Ivanisvili
# Evidence only: numerical tests of Statements 4, 5, 7, 9 and of the identities used in their proofs.
import numpy as np
rng=np.random.default_rng(3)
def expser(p,N):                       # coefficients of exp(sum_{q>=1} p[q] w^q) up to degree N
    e=np.zeros(N+1,complex); e[0]=1
    for m in range(1,N+1): e[m]=sum(q*p[q]*e[m-q] for q in range(1,m+1))/m
    return e
E=lambda c,N: expser(np.r_[0,np.full(N,c)],N).real          # E_j(c)
def Tn(c,n): e=E(c,n); return np.array([[e[i-m] if i>=m else 0 for m in range(n)] for i in range(n)])
def Cmat(d,ks):                        # rows: coefficients of C_k, k in ks
    N=max(ks); return np.array([[np.conj(d[k-i]) if i<=k else 0 for i in range(N+1)] for k in ks])
def delta(mh,t,N): return expser(-2*t*mh[:N+1],N)
print('--- Statement 4: worst quotients over 300 random sets (n<=6, k<=25, a,b<=12)')
w1=w2=0
for _ in range(300):
    n=rng.integers(1,7); ks=np.sort(rng.choice(26,n,replace=False)); a,b=np.sort(rng.uniform(0,12,2)); one=np.r_[0,np.ones(25)]
    A=Cmat(expser(-a*one,25).real,ks); Bb=Cmat(expser(-b*one,25).real,ks)       # <L_k,L_l>_a = <C_k,C_l>, L_k(a) = C_k(1)
    Ga=(A@A.conj().T).real; Gb=(Bb@Bb.conj().T).real; l=A.sum(1).real
    q1=l@np.linalg.solve(Ga,l)/n; Li=np.linalg.inv(np.linalg.cholesky(Gb)); q2=np.linalg.eigvalsh(Li@Ga@Li.T)[-1]**.5
    nT=np.linalg.norm(Tn(b-a,n),2); w1=max(w1,q1); w2=max(w2,q2/nT); assert nT<=E(b-a,n)[:n].sum()*(1+1e-12)
print('max of sup|Q(a)|^2/(n|Q|_a^2) =',round(w1,6),'  max of sup(|Q|_a/|Q|_b)/|T_n(b-a)| =',round(w2,6))
for n in (2,5): 
    a,b=1.3,4.1; one=np.r_[0,np.ones(25)]; ks=np.arange(n); A=Cmat(expser(-a*one,25).real,ks); Bb=Cmat(expser(-b*one,25).real,ks); l=A.sum(1).real
    Li=np.linalg.inv(np.linalg.cholesky((Bb@Bb.conj().T).real)); print('  full block n =',n,': ratios',l@np.linalg.solve((A@A.conj().T).real,l)/n,np.linalg.eigvalsh(Li@(A@A.conj().T).real@Li.T)[-1]**.5/np.linalg.norm(Tn(b-a,n),2))
def cost(d,K):                         # least norm with v_0=1, coefficients of delta v at K equal to 0
    C=Cmat(d,[0]+list(K)); x=np.linalg.lstsq(C.conj(),np.r_[1,np.zeros(len(K))],rcond=None)[0]; return np.linalg.norm(x)
print('--- Statement 5: worst cost^2/bound over 300 random (N,zeta,M,K)')
w=0
for _ in range(300):
    N=rng.integers(1,6); z=np.exp(2j*np.pi*rng.random()); M=rng.uniform(0,3); n=rng.integers(1,6); K=np.sort(rng.choice(np.arange(1,31),n,replace=False))
    if rng.random()<.5: K=np.sort(rng.choice(np.arange(1,31//N+1),min(n,31//N-1),replace=False))*N
    pts=np.exp((np.log(z)+2j*np.pi*np.arange(N))/N); mh=np.array([(M/N*pts**(-q)).sum() for q in range(31)]); w=max(w,cost(delta(mh,1,30),K)**2/(E(2*M,len(K))**2).sum())
print('max =',round(w,6))
print('--- Statement 7: random probability measures')
def path(mh,K,M,steps=1500):
    ks=[0]+list(K); n=len(K); N=max(ks); dt=M/steps; P=np.zeros(n+1); I=np.zeros(n+1); mat=np.array([[mh[j-i] if j>=i else np.conj(mh[i-j]) for j in range(N+1)] for i in range(N+1)])
    al=np.zeros(n+1,complex); al[0]=1
    def GH(t):
        C=Cmat(delta(mh,t,N),ks); R=np.linalg.inv(np.linalg.cholesky(C@C.conj().T)); e=R@C; return e@mat@e.conj().T,R      # int e_i conj(e_j) dmu
    rhs=lambda t,x:(lambda G:(np.real(np.diag(G))-1)*x+2*np.tril(G.conj(),-1)@x)(GH(t)[0])
    for s in range(steps):
        t=s*dt; g=np.real(np.diag(GH(t+dt/2)[0])); P=np.maximum.accumulate(P)+g*dt; I+=g*dt
        if s%3==0 and s+3<=steps:
            h=3*dt; k1=rhs(t,al); k2=rhs(t+h/2,al+h/2*k1); k3=rhs(t+h/2,al+h/2*k2); k4=rhs(t+h,al+h*k3); al=al+h/6*(k1+2*k2+2*k3+k4)
    R=GH(M)[1]; return P.max(),I,-np.log(np.real(np.diag(R))),np.linalg.norm(al),cost(delta(mh,M,N),K)
for tr in range(-3,8):
    n=rng.integers(1,5); K=np.sort(rng.choice(np.arange(1,13),n,replace=False)); M=rng.uniform(.5,3); m=rng.integers(1,7); wt=rng.dirichlet(np.ones(m)); th=np.exp(2j*np.pi*rng.random(m))
    mh=np.array([(wt*th**(-q)).sum() for q in range(14)])
    if tr<0:                           # two atoms, path values P > M
        K,M,w0,z0=[([3],8.,21/32,-1),([5],12.,.6,np.exp(2.2j)),([2,3],10.,.5,np.exp(3.04j))][tr+3]; mh=np.array([w0+(1-w0)*z0**(-float(q)) for q in range(14)])
    if tr>=5:                          # normalized Lebesgue measure on random arcs, beta=1/3
        cen=rng.random(3); be=1/3; q=np.arange(1,14); mh=np.r_[1,[(np.exp(-2j*np.pi*x*cen)*np.sin(np.pi*x*be/3)/(np.pi*x*be/3)).mean() for x in q]]
    P,I,L,na,c=path(mh,K,M); bd=min((1+2/e)**n*np.exp((1+e)*P-M) for e in (.05,.1,.2,.5,1,2,5))
    print(f'K={list(map(int,K))} M={M:.3f} P={P:.4f} cost={c:.5f} |alpha(M)|={na:.5f} best bound without (n+1)^(1/2) ={bd:.4g} ok={c<=bd}  max(int G_ii - M)={max(I-M):.2e}  max|M-int G_ii-log dist_i|={abs(M-I-L).max():.1e}')
print('--- Statement 9: cost^2 = 1+max|T_M(zg)(0)|^2/|T_M g|^2 ,  T_M(zg)(0) = -2 int_0^M int z T_t g dmu dt ,  cost^2 <= 1+4 M^2 kappa^2/beta')
x,wq=np.polynomial.legendre.leggauss(40)
for tr in range(6):
    n=rng.integers(1,5); K=np.sort(rng.choice(np.arange(1,13),n,replace=False)); M=rng.uniform(.5,3); cen=rng.random(2); be=rng.choice([.5,.25,.1]); q=np.arange(1,14)
    cen=np.r_[0,.5]+.1*cen; mh=np.r_[1,[(np.exp(-2j*np.pi*x0*cen)*np.sin(np.pi*x0*be/2)/(np.pi*x0*be/2)).mean() for x0 in q]]
    Km=[int(k)-1 for k in K]; N=max(K); C1=Cmat(delta(mh,M,N),Km); G=C1@C1.conj().T; c0=np.array([np.conj(delta(mh,M,N)[k]) for k in K])     # T_M(zg)(0) = sum g_k conj(d_k)
    val=1+np.real(c0.conj()@np.linalg.solve(G,c0)); g=rng.normal(size=n)+1j*rng.normal(size=n); s=0; kap=0; Li=np.linalg.inv(np.linalg.cholesky(G.T))
    for xx,ww in zip(np.r_[x,1],np.r_[wq,0]):
        t=(xx+1)*M/2; Ct=Cmat(delta(mh,t,N),Km); p=g@Ct; s+=ww*M/2*sum(p[j]*np.conj(mh[j+1]) for j in range(len(p))); kap=max(kap,np.linalg.eigvalsh(Li@(Ct@Ct.conj().T).T@Li.conj().T)[-1]**.5)
    kap=max(kap,1/np.linalg.eigvalsh(G)[0]**.5); cc=cost(delta(mh,M,N),K)
    print(f'K={list(map(int,K))} beta={be} M={M:.3f} cost^2={cc**2:.8f} formula={val:.8f} |identity error|={abs(g@c0+2*s):.1e}  bound {1+4*M*M*kap*kap/be:.4g} ok={cc**2<=1+4*M*M*kap*kap/be}')
