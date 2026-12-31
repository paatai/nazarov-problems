# Curated by Paata Ivanisvili
# Region (ii): |z|>=R0, all real y>=8 (n>=1); for t>=10 all theta in [0,pi/2]. z=exp(zeta), zeta=t+i th. X_b(zeta)=z^4 Gamma(z-b)/Gamma(z); G(t,th)=Re sum_ij X_i(conj) A_ij X_j(zeta), odd in th.
# Claim checked: G >= e0 sin(th) for t0<=t<=t1, 0<=th<=pi/2, y>=8.
from vlib import *
D=16                                  # total degree kept in the real polynomial
IDX=[(p,q) for m in range(D+1) for p in range(m+1) for q in [m-p]]; IX={pq:i for i,pq in enumerate(IDX)}
def _w():
    # (h1+i h2)^j (h1-i h2)^k = sum_q w[q] h1^{j+k-q} h2^q  (exact Gaussian integers)
    W={}
    from math import comb
    for j in range(D+1):
        for k in range(D+1-j):
            v=[0j]*(j+k+1)
            for a in range(j+1):
                for b in range(k+1): v[a+b]+=comb(j,a)*comb(k,b)*(1j)**a*(-1j)**b
            W[(j,k)]=[(int(round(x.real)),int(round(x.imag))) for x in v]
    return W
WW=_w()
def xseries(F,z0,N):
    """Taylor coefficients in s of X_b(zeta0+s), z=z0 exp(s)"""
    ez=acb_series([0,1],N).exp()*z0; l0=ez.lgamma(); l4=ez.log()*4; out=[None]*F.n
    for key,L in F.cl.items():
        k=L[0]; cur=((ez-ac(k)).lgamma()-l0+l4).exp(); S=set(L)
        while True:
            if k in S: out[F.ix[k]]=need(cur,N)
            if k==L[-1]: break
            k=(k[0]+1,k[1]); cur=cur/(ez-ac(k))
    return out
def supX(F,rmin,rmax,thm,rho):
    """upper bound of |X_b| for rmin*e^-rho<=|z|<=rmax*e^rho, |arg z|<=thm+rho<=2.45 (Lemma R in the report): |Gamma(z-b0)z^b0/Gamma(z)|<=2 for the first element of each class, then division by (1-b/z)"""
    lo=rmin*np.exp(-rho); hi=rmax*np.exp(rho); assert lo>13.0 and thm+rho<=2.45; m=np.zeros(F.n); an=2.45
    for (f,ka),L in F.cl.items():
        assert 0<=f<1 and abs(ka)<=1.5
        for k in L:
            # X_k from the base exponent f+i ka: k above: divide by (z-b), b=base+1..k ; k below: multiply by (z-b), b=k+1..base
            c=2.0*np.exp(abs(float(ka))*an); d=k[0]-f; assert d.denominator==1
            for q in range(1,int(d)+1): c/=(1-abs(complex(float(f+q),float(ka)))/lo)
            for q in range(0,-int(d)): c*=(1+abs(complex(float(f-q),float(ka)))/lo)
            e=4-float(k[0]); m[F.ix[k]]=c*(hi**e if e>=0 else lo**e)*1.0001
    return m
def taylorG(F,t0,th0,at,ath,N,rho,rmin,rmax):
    z0=acb(arb(t0),arb(th0)).exp(); X=xseries(F,z0,N); n=F.n
    P=acb_mat(n,N,[X[i][k] for i in range(n) for k in range(N)]); inv={i:F.ix.get((e[0],-e[1])) for i,e in enumerate(F.ex)}
    # X_b(conj zeta0 + s') : coefficients = conj of those of X_{conj b}
    Qm=[]
    for i,e in enumerate(F.ex):
        j=inv[i]
        if j is None: raise ValueError("exponent set not closed under conjugation")
        Qm+= [X[j][k].conjugate() for k in range(N)]
    Q=acb_mat(n,N,Qm); C=Q.transpose()*(F.A*P)          # C[k][j]: coefficient of s'^k s^j , s=h1+i h2, s'=h1-i h2
    s=(at+ath)*1.0000001; q=s/rho;        # |h1|+|h2|: valid also for complex h2, |h2|<=ath (needed for the division by h2 in the row th0=0)
    m=supX(F,rmin,rmax,abs(th0),rho); rem=3*float((m[:,None]*F.absA*m[None,:]).sum())*q**N/(1-q)*1.001
    g=[arb(0)]*len(IDX)
    for k in range(N):
        for j in range(N):
            c=C[k,j]
            if j+k<=D:
                w=WW[(j,k)]; re=c.real; im=c.imag
                for a,(x,y) in enumerate(w):
                    if x or y:
                        i=IX[(j+k-a,a)]; g[i]=g[i]+(re*x if x else 0)-(im*y if y else 0)
            else: rem+=float(abs(c).upper())*s**(j+k)*1.0001
    gd=np.array([float(x.mid()) for x in g]); er=np.array([float(x.rad()) for x in g])+np.abs(gd)*3e-16
    return gd,er,rem
PP=np.array([p for p,q in IDX]); QQ=np.array([q for p,q in IDX])
def mons(h1,h2,dp,dq):
    f=np.ones(len(IDX)); 
    for r in range(dp): f=f*(PP-r)
    for r in range(dq): f=f*(QQ-r)
    a=np.power(h1[:,None],np.maximum(PP-dp,0)[None,:]); b=np.power(h2[:,None],np.maximum(QQ-dq,0)[None,:]); return a*b*f[None,:]
CACHE={}
DER3=((3,0),(2,1),(1,2),(0,3)); DER4=((4,0),(3,1),(2,2),(1,3),(0,4))
def absder(gd,dp,dq,at,ath):
    return float((np.abs(gd)*mons(np.array([at]),np.array([ath]),dp,dq)[0]).sum())
def monmat(h1,h2):
    a=np.ones((len(h1),D+1)); b=np.ones((len(h1),D+1))
    for k in range(1,D+1): a[:,k]=a[:,k-1]*h1; b[:,k]=b[:,k-1]*h2
    return a[:,PP]*b[:,QQ]
DERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))+DER3
def dermat(gd):
    """columns: coefficient vectors of p and of its derivatives of order 1,2,3 in the same monomial basis"""
    M=np.zeros((len(IDX),len(DERS)))
    for c,(dp,dq) in enumerate(DERS):
        for i,(p,q) in enumerate(IDX):
            if p>=dp and q>=dq:
                f=1.
                for r in range(dp): f*=p-r
                for r in range(dq): f*=q-r
                M[IX[(p-dp,q-dq)],c]+=f*gd[i]
    return M
def evalset(dm,h1,h2,key=None):
    if key is not None:
        if key not in CACHE: CACHE[key]=monmat(h1,h2)
        M=CACHE[key]
    else: M=monmat(h1,h2)
    return list((M @ dm).T)
def quadlower(v,e1,e2,T4,err):
    f,g1,g2,a,b,c=v[:6]; t=v[6:]; Q=lambda x,y: f+g1*x+g2*y+.5*(a*x*x+2*b*x*y+c*y*y); best=np.full(len(f),np.inf)
    with np.errstate(all='ignore'):
        for sx in (-e1,e1):
            for sy in (-e2,e2): best=np.minimum(best,Q(sx,sy))
            y=np.clip(np.nan_to_num(np.where(c>0,-(g2+b*sx)/c,0.)),-e2,e2); best=np.minimum(best,Q(sx,y))
        for sy in (-e2,e2):
            x=np.clip(np.nan_to_num(np.where(a>0,-(g1+b*sy)/a,0.)),-e1,e1); best=np.minimum(best,Q(x,sy))
        det=a*c-b*b; x=np.nan_to_num((-g1*c+g2*b)/det); y=np.nan_to_num((-g2*a+g1*b)/det); ins=(a>0)&(det>0)&(np.abs(x)<=e1)&(np.abs(y)<=e2); best=np.where(ins,np.minimum(best,Q(x,y)),best)
    c3=np.abs(t[0])*e1**3/6+np.abs(t[1])*e1*e1*e2/2+np.abs(t[2])*e1*e2*e2/2+np.abs(t[3])*e2**3/6
    # an interior critical point just outside the box or rounding in its position is covered: Q is evaluated at feasible points only and the loss is second order in the position error; err includes 1e-11*scale
    c4=T4[0]*e1**4/24+T4[1]*e1**3*e2/6+T4[2]*e1*e1*e2*e2/4+T4[3]*e1*e2**3/6+T4[4]*e2**4/24
    return best-c3-c4-err
def cell(F,t0,th0,at,ath,N,rho,e0,K=12):
    """certified lower bound of G - e0 (or G/h2 - e0 in the first row th0=0) on the cell, only where y>=8; None if it fails"""
    rmin=np.exp(t0-at)*(1-1e-12); rmax=np.exp(t0+at)*(1+1e-12); gd,er,rem=taylorG(F,t0,th0,at+0.,ath+0.,N,rho,rmin,rmax); first=(th0==0)
    if first:
        # odd in h2: coefficients of h2^0 vanish exactly; divide by h2
        g2=np.zeros(len(IDX)); e2_=np.zeros(len(IDX))
        for i,(p,q) in enumerate(IDX):
            if q>=1: g2[IX[(p,q-1)]]=gd[i]; e2_[IX[(p,q-1)]]=er[i]
            else: assert abs(gd[i])<=er[i]+1e-20*(1+abs(gd[i])) or abs(gd[i])<1e-25*max(1,np.abs(gd).max()),("parity",p,q,gd[i],er[i])
        gd,er=g2,e2_; rem=rem/ath
    ab=mons(np.array([at]),np.array([ath]),0,0)[0]; err=float((er*ab).sum())+rem+1e-11*float((np.abs(gd)*ab).sum()); T4=[absder(gd,*d,at,ath) for d in DER4]
    lo2=0. if first else -ath; e1=at/K; e2=(ath-lo2)/2/K; c1=(-at+e1*(2*np.arange(K)+1)); c2=(lo2+e2*(2*np.arange(K)+1)); h1,h2=[x.ravel() for x in np.meshgrid(c1,c2,indexing='ij')]
    dm=dermat(gd); key=(at,ath,first,K); mn=np.inf; lev=0; tot=0
    while True:
        # drop boxes with y<8 everywhere
        ymax=np.exp(t0+h1+e1)*np.cos(np.maximum(0,th0+h2-e2)); keep=(ymax>=8*(1-1e-12)) if t0<10 else (th0+h2-e2<=np.pi/2+1e-12); 
        v=evalset(dm,h1,h2,key if lev==0 else None); cy=(np.exp(t0+h1)*np.cos(th0+h2)>=8*(1+1e-9)) if t0<10 else (th0+h2<=np.pi/2); ng=np.where(cy&(v[0]-e0<=err))[0]
        if len(ng): i=ng[0]; return None,err,("value",t0+h1[i],th0+h2[i],float(v[0][i]))
        L=quadlower(v,e1*(1+1e-8),e2*(1+1e-8),T4,err)-e0;        # boxes overlap by a relative 1e-8
        L=L[keep]; h1k=h1[keep]; h2k=h2[keep]; tot+=len(h1); bad=L<=0
        if (~bad).any(): mn=min(mn,float(L[~bad].min()))
        if not bad.any(): return mn,err,tot
        lev+=1
        if lev>5 or bad.sum()>40000: i=np.argmin(L); return None,err,(t0+h1k[i],th0+h2k[i],float(L[i]),float(v[0][keep][i]))
        s=(2*np.arange(6)-5)/6.; a,b=[x.ravel() for x in np.meshgrid(s,s,indexing='ij')]; h1=(h1k[bad][:,None]+a[None,:]*e1).ravel(); h2=(h2k[bad][:,None]+b[None,:]*e2).ravel(); e1/=6; e2/=6
def region2(F,t0,t1,e0,at=.04,ath=np.pi/2/39,N=24,rho=.8,verbose=True,thmax=np.pi/2):
    # rows [0,ath],[ath,3ath],...,[37ath,39ath], 39 ath = pi/2
    nt=int(np.ceil((t1-t0)/(2*at))); T=time.time(); worst=np.inf; ncell=0
    for i in range(nt):
        tc=t0+at*(2*i+1); mn=np.inf; bad=None; j=0
        while True:
            th=0. if j==0 else ath*2*j            # first row covers [0,ath], next rows [ath(2j-1),ath(2j+1)]
            if th-ath>thmax-1e-9: break
            if tc<10 and np.exp(tc+at)*np.cos(min(np.pi/2,max(0,th-ath)))<8*(1-1e-12): break
            r=cell(F,tc,th,at,ath,N,rho,e0); ncell+=1
            if r[0] is None: bad=(th,)+tuple(r); break
            mn=min(mn,r[0]); j+=1
        worst=min(worst,mn)
        if bad: print("FAIL t=%.3f r=%.3g"%(tc,np.exp(tc)),bad,flush=True); return None
        if verbose and i%20==0: print("t=%.2f r=%.3g min(G-e0) here %.3e, so far %.3e cells %d (%.0fs)"%(tc,np.exp(tc),mn,worst,ncell,time.time()-T),flush=True)
    return worst,ncell

def region0(F,lo,hi,e0,step=.02,rho=.3,N=24):
    """n=0, z=15/2+i eta, eta=exp(sigma), lo<=eta<=hi: G(z)>=e0 (>= e0 sin). Taylor in sigma."""
    from v1 import positive
    s0=np.log(lo); k=int(np.ceil((np.log(hi)-s0)/(2*step))); mn=np.inf; inv=[F.ix[(e[0],-e[1])] for e in F.ex]
    for i in range(k):
        c=s0+step*(2*i+1); et=np.exp(c); assert et*np.exp(-rho)-7.5>13.0; ez=acb_series([0,1],N).exp()*acb(0,arb(c).exp())+acb_series([arb('7.5')],N); l0=ez.lgamma(); l4=ez.log()*4; X=[None]*F.n
        for key,L in F.cl.items():
            q=L[0]; cur=((ez-ac(q)).lgamma()-l0+l4).exp(); S=set(L)
            while True:
                if q in S: X[F.ix[q]]=need(cur,N)
                if q==L[-1]: break
                q=(q[0]+1,q[1]); cur=cur/(ez-ac(q))
        U=[acb_series([X[inv[b]][j].conjugate() for j in range(N)],N) for b in range(F.n)]      # X_b(conj z) for real sigma
        G=acb_series([0],N)
        for (a,b),K in F.K.items(): G=G+(U[a]*X[b]-U[b]*X[a])*K
        need(G,N); m=supX(F,et*np.exp(-rho)-7.5,et*np.exp(rho)+7.5,np.pi/2+rho+.05-0.0,0.0); q_=step/rho; rem=float((m[:,None]*F.absA*m[None,:]).sum())*q_**N/(1-q_)*1.001
        v=positive(arb_poly([G[j].real for j in range(N)])-arb_poly([arb(e0)]),-step,step,rem)
        if v is None: print("FAIL n=0 eta=%.4f"%et,G[0].real.str(8)); return None
        mn=min(mn,v)
    return mn,k

def line0(F,c,N):
    ez=acb_series([0,1],N).exp()*acb(0,arb(c).exp())+acb_series([arb('7.5')],N); l0=ez.lgamma(); l4=ez.log()*4; X=[None]*F.n
    for key,L in F.cl.items():
        q=L[0]; cur=((ez-ac(q)).lgamma()-l0+l4).exp(); S=set(L)
        while True:
            if q in S: X[F.ix[q]]=need(cur,N)
            if q==L[-1]: break
            q=(q[0]+1,q[1]); cur=cur/(ez-ac(q))
    return X
