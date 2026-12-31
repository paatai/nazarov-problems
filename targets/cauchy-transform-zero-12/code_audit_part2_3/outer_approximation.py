# Curated by Paata Ivanisvili
# Audit of constructor_B_ends, 3.5 (V = intersection of the V_N) on Om = {|z|>1} u {oo}, x_0 = oo, one more end x_1 = p = 2, q_1 = z-p:
# support function of V_N = {D_1/A_1 : (G_N) solvable} (local maximization over the unknowns of (G_N), interior point method, automatic derivatives)
# against the exact disc of all univalent maps (elliptic integrals; Theorem E1 of [A]).
import numpy as np, torch
from math import comb,pi
from scipy.special import ellipk,ellipe
torch.set_num_threads(1); torch.set_default_dtype(torch.float64); C=torch.complex128
p=2.; MM=80; m=np.arange(1,MM+1); ell1=[p**(-m*1.),-m*p**(-m-1.),m*(m+1)/2*p**(-m-2.)]                  # [z^-m]_{1,i}
def setup(N):
    L=np.array([np.where(m==n,pi*n,0.) for n in range(1,N+1)]+ell1); G=L @ np.diag(1/(pi*m)) @ L.T; return torch.tensor(np.linalg.inv(np.linalg.cholesky(G)),dtype=C)
def matrix(b,t,A,D,N,Li):                                                    # normalized matrix of (G_N): (G_N) <=> largest singular value <= 1
    z=torch.zeros(1,dtype=C); one=torch.ones(1,dtype=C); ser=torch.cat([one,z,b]); n0=2*N+2; ser=torch.cat([ser,torch.zeros(n0,dtype=C)])[:n0]
    cur=torch.cat([one,torch.zeros(n0-1,dtype=C)]); loc=torch.cat([one,z,z]); J1=torch.stack([t,A,D]); cols=[]; rows=[]
    for d in range(1,N+1):
        cur=torch.stack([(cur[:k+1]*ser[:k+1].flip(0)).sum() for k in range(n0)]); loc=torch.stack([loc[0]*J1[0],loc[0]*J1[1]+loc[1]*J1[0],loc[0]*J1[2]+loc[1]*J1[1]+loc[2]*J1[0]])
        s=torch.stack([cur[d-n] if n<=d else 0*t for n in range(1,N+1)]); up=[pi*n*cur[d+n] for n in range(1,N+1)]
        Sp=[sum(s[n-1]*(comb(n,i)*p**(n-i)) for n in range(max(i,1),N+1)) for i in range(3)]
        cols.append(torch.stack(up+[loc[i]-(cur[d] if i==0 else 0)-Sp[i] for i in range(3)])); rows.append(s)
    B=torch.stack(cols,1); SJ=torch.stack(rows); GJ=SJ.conj() @ torch.diag(torch.tensor(pi*np.arange(1,N+1),dtype=C)) @ SJ.T; R=torch.linalg.cholesky((GJ+GJ.conj().T)/2)
    return torch.linalg.solve_triangular(R,(Li @ B).conj().T,upper=False).conj().T
def unpack(x,N): c=torch.complex(x[:len(x)//2],x[len(x)//2:]); return c[:2*N-1],p+c[2*N-1]/p,1-c[2*N]/p**2,c[2*N+1]/p**3
def solve(N,al,lam,Li):
    c=np.zeros(2*N+2,complex); c[0]=lam; c[2*N-1:]=lam; x=torch.tensor(np.concatenate([c.real,c.imag]),requires_grad=True); w=torch.tensor(np.exp(-1j*al),dtype=C)
    for ep in 10.**-np.arange(1.,6.1,1.):
        o=torch.optim.LBFGS([x],lr=1,max_iter=250,history_size=40,line_search_fn='strong_wolfe',tolerance_grad=1e-12,tolerance_change=1e-15)
        def cl():
            o.zero_grad()
            try:
                b,t,A,D=unpack(x,N); X=matrix(b,t,A,D,N,Li); ev=torch.linalg.eigvalsh(torch.eye(N,dtype=C)-X.conj().T @ X)
                if ev[0]<=0: raise ValueError
                v=-(w*D/A).real/ep-torch.log(ev).sum(); v.backward(); return v
            except Exception: x.grad=torch.zeros_like(x); return torch.tensor(1e8)
        o.step(cl)
    with torch.no_grad(): b,t,A,D=unpack(x,N); return float((w*D/A).real),float(torch.linalg.svdvals(matrix(b,t,A,D,N,Li))[0])
if __name__=='__main__':
    r=1/p; q=ellipe(r*r)/ellipk(r*r); cen=(4*q/(1-r*r)-4-2*r*r/(1-r*r))/(2*p); R=4*(1-q)/(1-r*r)/(2*p); print('exact disc: centre %.6f, radius %.6f'%(cen,R)); rng=np.random.default_rng(3); als=(0,np.pi/2,np.pi)
    ex=[(np.exp(-1j*a)*cen).real+R for a in als]; print('exact V, a = 0, 90, 180 degrees:',' '.join('%.6f'%v for v in ex))
    for N in (1,2,3,4):
        Li=setup(N); out=[]
        for a in als:
            v=[solve(N,a,l*np.exp(2j*np.pi*rng.uniform()),Li) for l in (.2,.5)]; out.append(max(u for u,g in v if g<1))
        print('N=%d: max Re(e^{-ia}D/A) over V_N: %s;  minus exact: %s'%(N,' '.join('%.6f'%v for v in out),' '.join('%+.1e'%(u-v) for u,v in zip(out,ex))),flush=True)
