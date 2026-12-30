# Curated by Paata Ivanisvili
# N203 paper audit 2: Lemma 5.4(b) = (5.10), the merging formula (5.11) with all coincidences, and Lemma 5.5; brute force for small n,k,m, quadrature in u.
import numpy as np, itertools as it, math
rng=np.random.default_rng(5); rho=1/2.002
def nodes(m,sig,b,t,M,L):
    # u_1..u_{m-1} on a uniform grid; for the last variable use Omega, split at Omega=0 (sgn jumps there), Gauss-Legendre on each half
    g=np.linspace(-L,L,M); h=g[1]-g[0]; xg,wg=np.polynomial.legendre.leggauss(160); om=np.concatenate([(xg+1)/2*L*1.6,-(xg+1)/2*L*1.6]); wo=np.concatenate([wg,wg])/2*L*1.6
    G=np.meshgrid(*([g]*(m-1)+[om]),indexing='ij'); W=np.ones_like(G[0])*h**(m-1); W=W*wo.reshape((1,)*(m-1)+(-1,))
    U=[a.ravel() for a in G[:-1]]; O=G[-1].ravel(); W=W.ravel(); last=O-sum(U)-sum(t) if m>1 else O-sum(t); U.append(last)
    v=[b+1j*U[r] for r in range(m-1)]+[-m*b-rho*abs(O)+1j*U[-1]]
    dnu=(sig/math.sqrt(2*math.pi))**m*np.exp(sig**2/2*sum(z*z for z in v))*(1+1j*rho*np.sign(O))*W
    return U,O,dnu
def test(n,k,m,sig,b,M,L):
    x=tuple(rng.integers(0,2,n)); y=tuple(rng.integers(0,2,n))
    while x==y: y=tuple(rng.integers(0,2,n))
    d=min(i for i in range(1,n+1) if x[i-1]!=y[i-1]); z=[np.exp(-rng.uniform(.05,1)+1j*rng.uniform(-3,3)) for _ in range(k-1)]
    eps=rng.choice([-1,1],m); t=rng.uniform(-2.5,2.5,m); t[-1]=-t[:-1].sum()+rng.uniform(-b,b) if m>1 else rng.uniform(-b,b)
    par=[[c if e==1 else np.conj(c) for c in z] for e in eps]; Wd=lambda l: math.exp(-l*l/(2*sig**2))
    def A(w,r): return sum(np.prod([w[i-1] for i in I])*np.prod([par[r][h]**(I[h+1]-I[h]) for h in range(k-1)])*Wd(I[-1]-d)*np.exp(1j*t[r]*(I[-1]-d)) for I in it.combinations(range(1,n+1),k))
    direct=np.prod([A(y,r) for r in range(m)])-np.prod([A(x,r) for r in range(m)])
    types={}
    for fam in it.product(it.combinations(range(1,n+1),k),repeat=m):
        pl=sorted(set(sum(fam,()))); types.setdefault(tuple(tuple(pl.index(i) for i in I) for I in fam),[]).append(pl)
    tot=0; Hf=np.prod([1+1/(-math.log(abs(c))) for c in z]) if k>1 else 1.0; hmax=0; cache={}
    for ty,fams in types.items():
        order=sorted(range(m),key=lambda r:(ty[r][-1],r)); tt=[t[r] for r in order]; v=max(max(I) for I in ty)+1
        if len(fams)!=math.comb(n,v): return None
        key=tuple(order)
        if key not in cache: cache[key]=nodes(m,sig,b,tt,M,L)
        U,O,dnu=cache[key]; s1=b+rho*abs(O); S=np.cumsum([U[r]+tt[r] for r in range(m)],axis=0); zeta=[np.exp(-(r+1)*b-1j*S[r]) for r in range(m-1)]
        zz=[np.ones_like(O,dtype=complex) for _ in range(v-1)]; aa=np.zeros(v-1); cr=np.zeros(v-1,int)
        for r in range(m):
            I=ty[order[r]]
            for h in range(k-1):
                for a in range(I[h],I[h+1]): zz[a]=zz[a]*par[order[r]][h]; aa[a]-=math.log(abs(z[h])); cr[a]+=1
        for r in range(m-1):
            for a in range(ty[order[r]][-1],ty[order[r+1]][-1]): zz[a]=zz[a]*zeta[r]; aa[a]+=(r+1)*b; cr[a]+=1
        assert (cr>0).all()
        hmax=max(hmax,np.prod(1+1/aa)/(Hf**m*(1+1/b)**(m-1)))
        sig_=0
        for pl in it.combinations(range(1,n+1),v):
            D=np.prod([y[i-1] for i in pl])-np.prod([x[i-1] for i in pl])
            if D:
                w=np.exp((-s1+1j*O)*(pl[-1]-d))
                for a in range(v-1): w=w*zz[a]**(pl[a+1]-pl[a])
                sig_=sig_+D*w
        tot+=np.sum(sig_*dnu)
    return direct,tot,len(types),hmax
for (n,k,m,sig,b,M,L,rep) in [(6,1,1,1.7,.3,2,9,3),(6,2,1,1.7,.2,2,9,3),(6,1,2,1.6,.25,161,8,4),(5,2,2,1.6,.2,161,8,4),(5,3,2,1.5,.2,161,8,2),(5,1,3,1.8,.15,81,8,3),(4,2,3,1.8,.12,81,8,2)]:
    for _ in range(rep):
        r=test(n,k,m,sig,b,M,L)
        print("n=%d k=%d m=%d"%(n,k,m),"count of a type is not binomial" if r is None else "Delta[Pi]=%.6f%+.6fi  (5.11)=%.6f%+.6fi  |diff|=%.1e  types=%d  max height/(H_f^m(1+1/b)^(m-1))=%.3f"%(r[0].real,r[0].imag,r[1].real,r[1].imag,abs(r[0]-r[1]),r[2],r[3]),flush=True)
