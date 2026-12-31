# Curated by Paata Ivanisvili
# Region (i): |z|<=R0, z=y+i eta, y=(15+n)/2, integer n. E_n(eta)=n! m_n(eta)|z|^8/|Gamma(z)|^2 = eta*G, G = sum_{ij} u_i A_ij t_j, t_b=z^4 Gamma(z-b)/Gamma(z), u_a = same at conj(z).
# Claim checked: E_n(eta) >= e0*eta^2/|z| for 0<eta<=eta_max(n), and E_1(0)>0.
from vlib import *
def shapes(F,z0,sg,N,polar):
    """series in h of t_b (sg=+1: z=z0+ih) or u_b (sg=-1: z=z0-ih); for the polar exponent the series of eta*t_b"""
    zs=acb_series([z0,acb(0,sg)],N); g=zs.rgamma(); z4=zs*zs; z4=z4*z4*g; out=[None]*F.n
    for key,L in F.cl.items():
        lo=L[0]; b=ac(lo); cur=(zs-b).gamma()*z4; k=lo; hi=L[-1]; S=set(L)
        while True:
            if k in S: out[F.ix[k]]=need(cur,N)
            if k==hi: break
            k=(k[0]+1,k[1])
            if k==polar: cur=cur*acb(0,-sg)           # eta/(z-b)=eta/(sg*i*eta)=-sg*i
            else: cur=cur/(zs-ac(k))
    return out
def supdisc(F,z0,sg,rho,polar,eta0):
    """upper bounds (floats) of |t_b| (or |eta t_b| for polar b) on |h|<=rho, by the maximum principle on 16 arcs"""
    m=np.zeros(F.n)
    for q in range(16):
        c=acb(0,arb(2*q)/16*arb.pi()).exp()*rho; ball=acb(c.real+arb(0,float(rho)*0.2),c.imag+arb(0,float(rho)*0.2)); z=z0+acb(0,sg)*ball; g=z.rgamma()*z**4
        for key,L in F.cl.items():
            k=L[0]; cur=(z-ac(k)).gamma()*g; S=set(L)
            while True:
                if k in S: v=float(abs(cur).upper()); m[F.ix[k]]=max(m[F.ix[k]],v)
                if k==L[-1]: break
                k=(k[0]+1,k[1]); cur=cur*acb(0,-sg) if k==polar else cur/(z-ac(k))
    return m
def taylorE(F,n,etac,N,rho,dl,polar):
    y=arb(15+n)/2; e=arb(etac); z=acb(y,e); zb=acb(y,-e); t=shapes(F,z,1,N,polar); u=shapes(F,zb,-1,N,polar); zero=acb_series([0],N); eta=acb_series([acb(e),1],N); P=zero; ip=F.ix[polar] if polar in F.ix else -1
    # V_j = sum_i u_i A_ij
    acc=[None]*F.n
    for (i,j),k in F.K.items():
        for a,b,s in ((i,j,1),(j,i,-1)):
            if ip in (a,b):  # pair with the polar exponent: product already contains eta
                P=P+(u[a]*t[b])*(k*s)
            else: acc[b]=(u[a]*(k*s)) if acc[b] is None else acc[b]+u[a]*(k*s)
    Q=zero
    for b in range(F.n):
        if acc[b] is not None: Q=Q+acc[b]*t[b]
    E=need(P+Q*eta,N); mt=supdisc(F,z,1,rho,polar,etac); mu=supdisc(F,zb,-1,rho,polar,etac); w=np.full((F.n,F.n),abs(etac)+float(rho)+1e-9)
    if ip>=0: w[ip,:]=1; w[:,ip]=1
    Sb=float((mu[:,None]*F.absA*mt[None,:]*w).sum())*1.0000001; r=float(dl)/float(rho); rem=Sb*r**N/(1-r)*1.0000001
    co=[E[k].real for k in range(N)]; return co,rem
def positive(poly,lo,hi,rem,depth=0):
    m=(lo+hi)/2; x=arb(m,(hi-lo)/2*1.0000001+1e-300); v=poly(x)
    if float(v.lower())>rem: return float(v.lower())-rem
    if depth>=22: return None
    a=positive(poly,lo,m,rem,depth+1)
    if a is None: return None
    b=positive(poly,m,hi,rem,depth+1); return None if b is None else min(a,b)
def region1(F,R0,e0,step=0.06,rho=0.4,N=30,nlist=None,verbose=True):
    """returns dict n -> certified min of E*|z|/eta^2 lower test; raises on failure"""
    res={}; t0=time.time(); nmax=2*R0-15
    for n in (range(0,nmax) if nlist is None else nlist):
        y=(15+n)/2; em=(R0*R0-y*y)**.5; k=int(em/(2*step))+2; polar=(Fr(8),Fr(0)) if n==1 else ((Fr(15,2),Fr(0)) if n==0 else None); mn=None; ok=True
        # first interval [0,step] centre 0; then centres (2j)*step
        for j in range(0,k):
            etac=2*j*step; Nj,rj=N,rho
            if n==0:       # removable singularities at eta=|Im e|, Re e=15/2: the circle |h|=rho has to stay away from them
                for e in F.ex:
                    if e[0]==Fr(15,2) and e[1]!=0:
                        dd=abs(etac-abs(float(e[1]))); assert dd>0.005
                        if 0.27<=dd<=0.53: Nj,rj=64,0.2
            co,rem=taylorE(F,n,etac,Nj,arb(rj),step,polar); zmin=(y*y+max(0,etac-step)**2)**.5; c=arb(e0)/arb(zmin)
            if j==0:
                if n==1: p=arb_poly(co); v=positive(p,0.,step,rem)      # E_1>0 including eta=0 ; compare with e0 eta^2/|z| below
                else:
                    # E even, E(0)=0 exactly: E/h^2 = sum_{k>=2} co_k h^{k-2}, remainder rem/step^2 on |h|<=step (Cauchy tail is O(h^N))
                    assert co[0].contains(0) and co[1].contains(0); p=arb_poly(co[2:])-arb_poly([c]); v=positive(p,0.,step,rem/step**2*1.0001)
                if n==1 and v is not None: v= v if v>e0*step**2/y else None
            else:
                p=arb_poly(co)-arb_poly([c*arb(etac)**2,2*c*arb(etac),c]); v=positive(p,-step,step,rem)
            if v is None: ok=False; print("FAIL n=%d eta=%.3f rem=%.1e value %s"%(n,etac,rem,co[0].str(8)),flush=True); break
        res[n]=ok
        if verbose: print("n=%d ok=%s intervals %d last remainder %.1e (%.0fs)"%(n,ok,k,rem,time.time()-t0),flush=True)
        if not ok: return res
    return res
