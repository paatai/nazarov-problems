# T(K) is not >= 0 for all convex bodies (remark of the audit; floating point).
# K_eps = { |x| <= 1+eps P(x/|x|) } cut by the cube [-c,c]^3, P = x1^4+x2^4+x3^4-3/5, c > 1/sqrt 2 (at eps=0: the ball with three disjoint pairs of opposite caps cut off, T(K_0)=0).
# T = local - NL, see (6.1).  NL: H is of fourth order in the slope, so only the six facets count; on full circles around the centre of a facet the mean of the inner
# integral is 0 (support argument), so only the non-circular strip of the facet contributes; the inner integral is evaluated with formula (5.3) of constructor_A.md in polar coordinates.
import numpy as np, sys
c=float(sys.argv[1]) if len(sys.argv)>1 else .75
P=lambda x:(x**4).sum(-1)-.6
def gradP(x): g=4*x**3; return g-(g*x).sum(-1)[...,None]*x
def hessP(x):
    I=np.eye(3); H=12*np.einsum('...i,ij->...ij',x**2,I); g=4*x**3; xg=(x*g).sum(-1); Pm=I-x[...,:,None]*x[...,None,:]; return Pm@H@Pm-xg[...,None,None]*Pm
gl=np.polynomial.legendre.leggauss
lam={4:16*np.pi}
for k in range(6,61,2): lam[k]=lam[k-2]*(-(k+2)/(k-4))
def redge(eps,o):
    r=np.full(np.shape(o),np.arccos(c))
    for _ in range(80): th=np.stack([np.cos(r),np.sin(r)*np.cos(o),np.sin(r)*np.sin(o)],-1); r=np.arccos(c/(1+eps*P(th)))
    return r
def local(eps,n=500):
    z,w=gl(n); m=2*n; ph=2*np.pi*(np.arange(m)+.5)/m; A=0
    for zi,wi in zip(z,w):
        s=np.sqrt(1-zi*zi); X=np.stack([s*np.cos(ph),s*np.sin(ph),0*ph+zi],-1); rho=1+eps*P(X); out=(rho[...,None]*np.abs(X)<=c).all(-1)
        if not out.any(): continue
        X=X[out]; rho=rho[out]; g=eps*gradP(X); p=1/rho; q=2*p[:,None,None]**3*g[:,:,None]*g[:,None,:]-p[:,None,None]**2*eps*hessP(X)+p[:,None,None]*(np.eye(3)-X[:,:,None]*X[:,None,:]); V=np.cross(X,g)
        A+=.5*wi*2*np.pi/m*(p*np.einsum('ni,nij,nj->n',V,q,V)).sum()
    M=720; o=2*np.pi*np.arange(M)/M; r=redge(eps,o); th=np.stack([np.cos(r),np.sin(r)*np.cos(o),np.sin(r)*np.sin(o)],-1); rh=1+eps*P(th); k=np.fft.fftfreq(M,1/M)
    dr=np.fft.ifft(1j*k*np.fft.fft(r)).real; drh=np.fft.ifft(1j*k*np.fft.fft(rh)).real; ds=np.sqrt(dr**2+np.sin(r)**2)
    er=np.stack([-np.sin(r),np.cos(r)*np.cos(o),np.cos(r)*np.sin(o)],-1); eo=np.stack([0*o,-np.sin(o),np.cos(o)],-1); T=(dr[:,None]*er+np.sin(r)[:,None]*eo)/ds[:,None]; nu=np.cross(T,th); nu*=np.sign((nu*er).sum(-1))[:,None]
    gf=np.zeros((M,3)); gf[:,0]=1/c; gf=gf-(gf*th).sum(-1)[:,None]*th; kap=((-eps*gradP(th)/rh[:,None]**2-gf)*nu).sum(-1)
    return A+6*.5*((1/rh)*kap*(drh/ds)**2*ds).sum()*2*np.pi/M
def inner(r,o,rs,eps,NB=6000):                                  # int_{C_theta} H b du, theta at (r,o) in the facet around e_1, edge radius rs at this angle o
    x=np.tan(r); rho=c/np.cos(r); al=2*np.pi*np.arange(512)/512; h=np.fft.fft(rho*(np.sqrt(1+(x*np.sin(al))**2)-1)**2/2).real/512
    e=np.array([0,np.cos(o),np.sin(o)]); e1=np.array([1.,0,0]); th=np.cos(r)*e1+np.sin(r)*e; nd=-np.sin(r)*e1+np.cos(r)*e; t=np.cross(th,nd)
    be=2*np.pi*(np.arange(NB)+.5)/NB; A=sum(2*h[k]*lam[k]*np.cos(k*be) for k in range(4,41,2)); d=max(rs-r,1e-9)
    ed=np.concatenate([[.25*d],d*np.geomspace(.5,1e9,200)]); ed=ed[ed<np.pi/2-1e-3]; ed=np.concatenate([ed,np.linspace(max(ed[-1],.05),np.pi/2,60)[1:]]) ; ed=np.unique(ed); xg,wg=gl(6); tot=0
    pst=1/(c/np.cos(rs))                                         # value of p on the comparison ball through the edge point
    for a,b in zip(ed[:-1],ed[1:]):
        R=.5*(a+b)+.5*(b-a)*xg; X=np.cos(R)[:,None,None]*th+np.sin(R)[:,None,None]*(np.cos(be)[None,:,None]*nd+np.sin(be)[None,:,None]*t)
        pe=np.maximum(1/(1+eps*P(X)),np.abs(X).max(-1)/c); ps=np.maximum(pst,np.abs(X[...,0])/c); Q=((pe-ps)*A).mean(1)*2*np.pi; tot+=.5*(b-a)*(wg*Q/np.sin(R)**3).sum()
    return -3/(4*np.pi**2)*2*tot
def NL(eps,no=12,nr=5):
    xo,wo=gl(no); xr,wr=gl(nr); o=np.pi/8*(xo+1); wo=wo*np.pi/8*8; re=redge(eps,o); rm=redge(eps,np.linspace(0,np.pi/4,2001)).min(); tot=0
    for oi,wi,ri in zip(o,wo,re):
        for xj,wj in zip(xr,wr): rj=.5*(rm+ri)+.5*(ri-rm)*xj; tot+=wi*.5*(ri-rm)*wj*np.sin(rj)*inner(rj,oi,ri,eps)
    return 6*tot
D0=6*2*np.pi*(1-c)**2/c/(4*np.pi)
for eps in [float(s) for s in (sys.argv[2].split(',') if len(sys.argv)>2 else ['-.002','-.005','-.01','.002'])]:
    l=local(eps); nl=NL(eps); print("c=%.3f eps=%+.4f: local=%.4e NL=%.4e  T=local-NL=%.4e  T/(8 pi D)=%.2e   NL/eps=%.4e"%(c,eps,l,nl,l-nl,(l-nl)/(8*np.pi*D0),nl/eps),flush=True)
