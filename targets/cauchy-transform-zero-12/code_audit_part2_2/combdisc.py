# Curated by Paata Ivanisvili
# Own test of Theorem E6 (a): the numbers p, p' of Theorem E1, computed from the comb alone.
# Combs with one level: mass 1, Sm = R/2piZ, H = 0 off the atom, one atom A = union of arcs; J = 0 off A x A.
# Surface: {u>0} x R/2pi glued along A to {u<0} x R/|A|; the rest of the circle u = 0 is folded in pieces ("F") or free border ("N").
# Odd functions on the double cover branched at the two ends: antiperiodic functions on both half-cylinders.
# Unknown: the trace f on u = 0. Dirichlet integral of the odd harmonic extension = double integral of f'(x)f'(y)k(x-y),
# k(t) = (1/pi) log|cot(t/4)|, on the upper and (in the variable v'/m_1) on the lower half-cylinder.
import numpy as np
def G(t):
    t=np.abs(t); out=np.zeros_like(t); m=t>0
    out[m]=t[m]**2/2*np.log(t[m])-0.75*t[m]**2
    return out
gx,gw=np.polynomial.legendre.leggauss(5)
def rho(t):
    t=np.abs(t); s=np.where(t<1e-9,1e-9,t)
    return np.log(np.abs(s/np.tan(s/4)))-np.log(np.abs(2*np.pi-s))-np.log(2*np.pi+s)
def rho_safe(t):
    # analytic for |t|<4pi; near |t| = 2pi use the limit
    t=np.abs(t); d=2*np.pi-t
    near=np.abs(d)<1e-7
    out=np.empty_like(t)
    out[~near]=rho(t[~near])
    out[near]=np.log(0.25*2*np.pi)-np.log(4*np.pi)
    return out
def M_matrix(a,b):
    """double integrals of k(x-y) over elements [a_i,b_i] x [a_j,b_j]"""
    n=len(a); h=b-a; c=(a+b)/2
    M=np.zeros((n,n))
    X=c[:,None]+h[:,None]/2*gx[None,:]; W=h[:,None]/2*gw[None,:]
    # smooth part and far pairs by Gauss points
    x=X.ravel(); w=W.ravel(); q=len(gx)
    for i in range(n):
        t=X[i][:,None]-x[None,:]
        R=rho_safe(t)*(W[i][:,None]*w[None,:])
        R=R.sum(0).reshape(n,q).sum(1)
        S=np.zeros(n)
        for shift,sgn in ((0.,-1.),(2*np.pi,1.),(-2*np.pi,1.)):
            D=np.abs(c[i]-c+shift)
            near=D<4*(h[i]+h)
            far=~near
            if near.any():
                aa=a[near]; bb=b[near]
                S[near]+=sgn*(G(b[i]-aa+shift)-G(a[i]-aa+shift)-G(b[i]-bb+shift)+G(a[i]-bb+shift))
            if far.any():
                idx=np.where(far)[0]
                tt=X[i][:,None,None]-X[idx][None,:,:]+shift
                S[idx]+=sgn*np.einsum('p,pjr,jr->j',W[i],np.log(np.abs(tt)),W[idx])
        M[i]=(S+R)/np.pi
    return (M+M.T)/2
def graded(L,left,right,nmid,ratio,hmin):
    """symmetric or one-sided graded mesh on [0,L]"""
    pts=[]
    g=[]; x=0.5
    while x>hmin: g.append(x); x*=ratio
    g=np.array(g[::-1])           # increasing up to 1/2
    # refine the coarse part
    def refine(v):
        out=[v[0]]
        for p,q_ in zip(v[:-1],v[1:]):
            k=max(1,int(np.ceil((q_-p)*nmid)))
            out+=list(p+(q_-p)*np.arange(1,k+1)/k)
        return np.array(out)
    half=refine(np.concatenate([[0.],g]))
    full=np.concatenate([half,(1-half[::-1])[1:]])
    return L*full
def solve(segs,m1,nmid=16,ratio=0.45,hmin=1e-7,verbose=False):
    """segs: list of (type,length), types 'A','F','N', in cyclic order, starting with an A-arc; total length 2pi.
    returns p, p'"""
    v=0.; nodes=[0.]; info=[]; 
    for ty,L in segs:
        g=graded(L,1,1,nmid,ratio,hmin)
        i0=len(nodes)-1
        nodes+=list(v+g[1:]); v+=L
        info.append((ty,i0,len(nodes)-1))
    nodes=np.array(nodes); assert abs(v-2*np.pi)<1e-12
    n=len(nodes)-1               # node n = - node 0
    # union-find with signs
    par=np.arange(n+1); sg=np.ones(n+1)
    def find(i):
        s=1.
        while par[i]!=i: s*=sg[i]; i=par[i]
        return i,s
    def join(i,j,s):
        ri,si=find(i); rj,sj=find(j)
        if ri==rj:
            if abs(si-s*sj)>0: zero.add(ri)
            return
        par[ri]=rj; sg[ri]=si*s*sj
    zero=set()
    join(n,0,-1.)
    arcs=[(i,j) for ty,i,j in info if ty=='A']
    for (i,j),(k,l) in zip(arcs[:-1],arcs[1:]): join(j,k,1.)
    join(arcs[-1][1],arcs[0][0],-1.)
    for ty,i,j in info:
        if ty=='F':
            for r in range((j-i)//2+1): join(i+r,j-r,1.)
    roots=sorted({find(i)[0] for i in range(n+1)}-{find(z)[0] for z in zero}); pos={r:k for k,r in enumerate(roots)}
    T=np.zeros((n+1,len(roots)))
    for i in range(n+1):
        r,s=find(i)
        if r in pos: T[i,pos[r]]=s
    a=nodes[:-1]; b=nodes[1:]; h=b-a
    Dm=(T[1:]-T[:-1])            # differences of f on the elements
    Mu=M_matrix(a,b)/(h[:,None]*h[None,:])
    K=Dm.T @ Mu @ Dm
    # lower half-cylinder, y = v'/m1 in [0,2pi)
    el=np.concatenate([np.arange(i,j) for i,j in arcs]); hl=h[el]/m1
    yb=np.cumsum(hl); ya=np.concatenate([[0.],yb[:-1]])
    assert abs(yb[-1]-2*np.pi)<1e-9,(yb[-1])
    Ml=M_matrix(ya,yb)/(hl[:,None]*hl[None,:])
    K+=Dm[el].T @ Ml @ Dm[el]
    # moments of the hat functions with cos(y/2), sin(y/2)
    Y=(ya+yb)[:,None]/2+hl[:,None]/2*gx[None,:]; Wq=hl[:,None]/2*gw[None,:]
    lam=(1+gx)/2
    def moment(fun):
        F=fun(Y)*Wq
        left=(F*(1-lam)).sum(1); right=(F*lam).sum(1)
        return T[el].T @ left+T[el+1].T @ right
    mc=moment(lambda y:np.cos(y/2)); ms=moment(lambda y:np.sin(y/2))
    def beta(Ac):
        # x_0 = Re(Ac exp(-iy/2)) = Re Ac cos + Im Ac sin; weak form: K f = int x_0 phi dy
        rhs=Ac.real*mc+Ac.imag*ms
        f=np.linalg.solve(K,rhs)
        A1=(f @ mc)/np.pi; B1=(f @ ms)/np.pi
        return (A1-1j*B1)-np.conj(Ac)
    p=beta(1+0j); pp=1j*beta(-1j)
    if verbose: print('unknowns',len(roots),'elements',n)
    return p,pp
