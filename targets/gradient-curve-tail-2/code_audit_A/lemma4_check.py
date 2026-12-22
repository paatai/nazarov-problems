# Curated by Paata Ivanisvili
# Hostile audit A of N064: numerical test of Lemma 4 (evidence only).
# u = log|P| - |z|^2/2, P random of degree N with Weyl weights, D a disc of radius d.
#   I1 = int dv/mu(v), mu(v) = min{|grad u| : z in D, u = v}, mu computed on level curves;
#   I2 = H^1({J=0} cap D) + 2 pi d;  Lemma 4 says I1 <= I2 <= 6 pi (N+1) d + 2 pi d;
#   arc = longest arc in D of gradient trajectories started on a grid of D; it must be <= I1.
import numpy as np, math, sys
from contourpy import contour_generator
rng=np.random.default_rng(7)
def setup(N):
    c=(rng.normal(size=N+1)+1j*rng.normal(size=N+1))/np.sqrt(2)
    return np.poly1d((c/np.sqrt([math.factorial(k) for k in range(N+1)]))[::-1])
def fields(P,z):
    P1=P.deriv(); P2=P1.deriv(); p,p1,p2=P(z),P1(z),P2(z)
    w=p1/p-np.conj(z); ux,uy=w.real,-w.imag; q=p2/p-(p1/p)**2
    uxx,uyy,uxy=q.real-1,-q.real-1,-q.imag
    u=np.log(np.abs(p))-0.5*np.abs(z)**2
    gx=2*(uxx*ux+uxy*uy); gy=2*(uxy*ux+uyy*uy)
    return u,ux,uy,gx*uy-gy*ux,np.abs(p)
def run(N,d,z0,n=801,nlev=700):
    P=setup(N); e=1.02*d
    x=np.linspace(-e,e,n); X,Y=np.meshgrid(x,x); Z=z0+X+1j*Y
    u,ux,uy,J,ap=fields(P,Z); ins=np.hypot(X,Y)<=d
    vmax=u[ins].max(); vmin=max(u[ins].min(),vmax-14)     # the part u<vmin has 1/mu ~ exp(v): negligible
    lev=np.linspace(vmin,vmax,nlev+1); mid=(lev[1:]+lev[:-1])/2; dv=lev[1]-lev[0]
    cg=contour_generator(x,x,u); I1=0.0
    for v in mid:
        m=np.inf
        for a in cg.lines(v):
            b=a[np.hypot(a[:,0],a[:,1])<=d]
            if len(b):
                _,p,q,_,_=fields(P,z0+b[:,0]+1j*b[:,1]); m=min(m,np.hypot(p,q).min())
        if np.isfinite(m): I1+=dv/m
    Jt=J*ap**6; Jt=np.sign(Jt)*np.abs(Jt)**(1/3); L=0.0
    for a in contour_generator(x,x,Jt).lines(0.0):
        c=(a[1:]+a[:-1])/2; seg=np.hypot(*(a[1:]-a[:-1]).T); L+=seg[np.hypot(c[:,0],c[:,1])<=d].sum()
    I2=L+2*np.pi*d
    best=0.0; r=d*0.98*np.sqrt(np.linspace(0.02,1,8)); zs=(z0+r[:,None]*np.exp(1j*np.linspace(0,2*np.pi,12,endpoint=False))[None,:]).ravel()
    tot=np.zeros(len(zs))
    for sgn in (+1,-1):
        zz=zs.copy(); ln=np.zeros(len(zz)); act=np.ones(len(zz),bool); h=0.004*d
        for _ in range(6000):
            if not act.any(): break
            za=zz[act]
            def dirn(q):
                _,a,b,_,_=fields(P,q); s=np.hypot(a,b); return sgn*(a+1j*b)/s, s
            k1,s1=dirn(za); k2,_=dirn(za+0.5*h*k1); znew=za+h*k2
            uo=fields(P,za)[0]; un=fields(P,znew)[0]
            ok=(np.abs(znew-z0)<=d)&(sgn*(un-uo)>0)&(s1>1e-3)&(s1<50/d)
            ia=np.flatnonzero(act); zz[ia[ok]]=znew[ok]; ln[ia[ok]]+=h; act[ia[~ok]]=False
        tot+=ln
    return I1,I2,6*np.pi*(N+1)*d+2*np.pi*d,tot.max()
print(" N   d    longest arc    I1=int dv/mu    H1(Y)    bound of Lemma 4")
bad=0
for N in (3,6,10,16):
    for d in (0.3,1.0):
        for t in range(3):
            z0=rng.uniform(0,0.6*np.sqrt(N))*np.exp(2j*np.pi*rng.uniform())
            r=run(N,d,z0); flag='' if (r[0]<=r[1]*1.02 and r[3]<=r[0]*1.02) else '  <-- check'; bad+=flag!=''
            print(f"{N:2d} {d:4.1f}  {r[3]:9.3f}  {r[0]:13.3f}  {r[1]:11.3f}  {r[2]:12.1f}{flag}",flush=True)
print("cases to check:",bad)
