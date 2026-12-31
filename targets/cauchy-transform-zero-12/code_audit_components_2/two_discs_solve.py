# Curated by Paata Ivanisvili
# Audit of constructor_B_components, Theorem H6 against the exact answer H5 (a): M = two unit discs with one end each at the centre, numbers c_1^*, c_2^*; the end of X_0 at oo
# (gam = 0: no condition on c_1^*), the end of X_1 at a finite point, balanced: t = beta_0+beta_1(omega+c omega^2+...), c = c_2^*.  Exact: possible iff |c| < 2.
# For fixed R (|beta_1| >= 1/R) and N: the largest quotient of the two inequalities (4.1), i = 0, 1, is minimized over all jets (local optimization, several starts: an upper bound of the minimum).
# By a rotation of the plane and of X_0 we may assume beta_1 > 0.
# <= 1: (G_N^M) is solvable (certain); > 1 for all starts: probably not.
import numpy as np, torch, sys
torch.set_num_threads(1); torch.set_default_dtype(torch.float64); C=torch.complex128
def mul(a,b,n): return torch.stack([(a[:k+1]*b[:k+1].flip(0)).sum() for k in range(n)])
def inv(a,n):                                                                # 1/a, a[0]=1
    o=[torch.ones((),dtype=C)]
    for k in range(1,n): o.append(-sum(a[j]*o[k-j] for j in range(1,k+1)))
    return torch.stack(o)
def quot(pole,fin,N):                                                        # pole: z*w as a power series (w = 1/z+..), fin: power series of w on the other disc
    n=2*N+2; one=torch.zeros(n,dtype=C); one[0]=1; P=one; Q=one; S=[];A=[];F=[]
    for d in range(1,N+1):
        P=mul(P,pole,n); Q=mul(Q,fin,n); S.append(torch.stack([P[d-k] if k<=d else 0*P[0] for k in range(1,N+1)])); A.append(P[d+1:d+N+1]); F.append(Q[1:N+1])
    r=torch.sqrt(torch.arange(1,N+1,dtype=torch.float64)).to(C); S,A,F=[torch.stack(x)*r for x in (S,A,F)]                       # rows: J = w^d
    L=torch.linalg.cholesky(S.conj() @ S.T); X=torch.linalg.solve_triangular(L,torch.cat([A,F],1).conj(),upper=False); return torch.linalg.eigvalsh(X @ X.conj().T)
def both(x,N,c,R):
    n=2*N+2; m=len(x)//2; v=torch.complex(x[:m],x[m:]); b=v[:2*N-1]; b0=v[2*N-1]; e=v[2*N:]; be=1/R+e[0].abs()**2+0j; one=torch.ones(1,dtype=C); z=torch.zeros(1,dtype=C)
    p0=torch.cat([one,z,b,z.repeat(3)])[:n]; in1=torch.cat([one,c*one,e[1:],z.repeat(3)])[:n]; f1=torch.cat([b0[None],be*in1])[:n]
    p1=inv(in1,n); den=p0.clone(); den=den-torch.cat([z,b0[None],z.repeat(n)])[:n]; f0=torch.cat([z,be*inv(den,n)])[:n]
    return quot(p0,f1,N),quot(p1,f0,N),be,b0
def start(N,c,kind,prev,rng):
    m=4*N; v=np.zeros(m,complex); k=np.arange(3,2*N+2); a=min(c,2.)/2
    v[2*N]=.01; v[2*N+1:]=(k*a**(k-1) if kind=='koebe' else c**(k-1.))[:2*N-1]                                    # Koebe type omega+c omega^2+..., or the Moebius map omega/(1-c omega)
    if kind=='koebe': v[0]=.5*rng.uniform()*np.exp(2j*np.pi*rng.uniform()); v[2*N-1]=.3*rng.normal()
    if kind=='prev' and prev is not None: M=len(prev)//4; v[:2*M-1]=prev[:2*M-1]; v[2*N-1]=prev[2*M-1]; v[2*N:2*N+2*M]=prev[2*M:]
    return v*(1+.02*rng.normal(size=m))
def minimum(N,c,R,prev,rng):
    best=(np.inf,np.nan,None)
    for kind in ('koebe','moebius','prev','prev'):
        v=start(N,c,kind,prev,rng); x=torch.tensor(np.concatenate([v.real,v.imag]),requires_grad=True)
        for p in (4.,16.,64.,256.):
            o=torch.optim.LBFGS([x],lr=1,max_iter=150,history_size=30,line_search_fn='strong_wolfe',tolerance_grad=1e-10,tolerance_change=1e-13)
            def cl():
                o.zero_grad()
                try: l0,l1,_,_=both(x,N,c,R); u=torch.logsumexp(p*torch.log(torch.cat([l0,l1]).clamp(min=1e-12)),0)/p; u.backward(); return u
                except Exception: x.grad=torch.zeros_like(x); return torch.tensor(1e6)
            o.step(cl)
        with torch.no_grad():
            try:
                l0,l1,be,b0=both(x,N,c,R); q=float(max(l0[-1],l1[-1]))
                if q<best[0]: z=x.numpy(); best=(q,abs(complex(be)),z[:4*N]+1j*z[4*N:])
            except Exception: pass
    return best
if __name__=='__main__':
    rng=np.random.default_rng(1)
    for R,c in ((20.,3.),(20.,2.2),(20.,1.8)):
        prev=None; print('R=%g c=%.1f (exact answer: %s): smallest quotient found, N=1..5:'%(R,c,'solvable for large R' if c<2 else 'no solution for any R'),end=' ',flush=True)
        for N in (1,2,3,4,5): q=minimum(N,c,R,prev,rng); prev=q[2]; print('%.4f (b_1 = %.3f)'%q[:2],end='  ',flush=True)
        print(flush=True)
