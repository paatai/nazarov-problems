"""Hostile audit A, N062: explicit adversarial families for Theorem 1 (p=1, beta=0), small sectors.
For each f with f(0)=0 we print, for the best rotation of the sector (min over the direction t0 of the sector),
  R = min_t0 int_{|arg(f e^{-i t0})|<eps}|f|dA / int|f|dA    and R/(eps/pi)  (R/(eps/pi)=1 for z^n).
Polar grid: Gauss-Legendre panels, dyadic in 1-r; angles uniform, or graded towards the peaks where |f| is concentrated."""
import numpy as np
def rgrid(depth,per=6,npan=2):
    x,w=np.polynomial.legendre.leggauss(per); R=[];W=[]
    ed=[1.0]+[2.0**(-j/npan) for j in range(1,depth*npan+1)]+[0.0]      # s=1-r
    for a,b in zip(ed[1:],ed[:-1]):
        s=(a+b)/2+(b-a)/2*x; R.append(1-s); W.append((b-a)/2*w*(1-s))
    return np.concatenate(R),np.concatenate(W)
def graded(pts,Nt,m=5):
    """angular nodes and weights, graded (power m) towards the angles in pts: resolves peaks of width far below 2 pi/Nt"""
    p=np.sort(np.mod(pts,2*np.pi)); q=np.append(p,p[0]+2*np.pi); n=Nt//(2*len(p)); t=(np.arange(n)+0.5)/n; T=[];W=[]
    for a,b in zip(q[:-1],q[1:]):
        h=(b-a)/2; T+=[a+h*t**m,b-h*t**m]; W+=[h*m*t**(m-1)/n]*2
    return np.concatenate(T),np.concatenate(W)
def stats(fun,depth,Nt,epss,ndir=720,pts=None):
    r,W=rgrid(depth); H=np.zeros(ndir*4); core=0; tot=0; nb=len(H)
    if pts is None: th=2*np.pi*(np.arange(Nt)+0.5)/Nt; wt=2*np.pi/Nt
    else: th,wt=graded(pts,Nt)
    for ri,wi in zip(r,W):
        f=fun(ri*np.exp(1j*th)); m=abs(f)*wi*wt; H+=np.bincount(((np.angle(f)+np.pi)/(2*np.pi)*nb).astype(int)%nb,weights=m,minlength=nb)
        s=m.sum(); tot+=s; core+=s*(ri<0.5)
    out=[]
    c=np.concatenate([[0],np.cumsum(np.concatenate([H,H]))])
    for e in epss:
        L=max(1,int(round(2*e/(2*np.pi)*nb))); v=(c[L:L+nb]-c[:nb])/tot; out.append(v.min()/(L/nb))
    return tot,core/tot,out
def koebe(z): return z/(1-z)**2
if __name__=="__main__":
    eps=[np.deg2rad(t) for t in (5,10,20,45)]; rng=np.random.default_rng(5)
    F=[]
    F.append(("z^3 (exact 1)",lambda z:z**3,12,4096))
    for M in (1,3,8,20): F.append(("z exp(%g z)"%M,lambda z,M=M:z*np.exp(M*(z-1)),12,4096))
    for M in (1,5): F.append(("z exp(%g z^8)"%M,lambda z,M=M:z*np.exp(M*(z**8-1)),12,8192))
    P0=[0.0]
    F.append(("z exp((1+az)/(1-az)/4), a=0.99",lambda z:z*np.exp((1+.99*z)/(1-.99*z)/4-49.75),20,16384,P0))
    F.append(("z exp(-(1+z)/(1-z)) (singular inner)",lambda z:z*np.exp(-(1+.999999*z)/(1-.999999*z)),22,16384,P0))
    F.append(("Koebe dilated 1-1e-5",lambda z:koebe((1-1e-5)*z),22,16384,P0))
    F.append(("Koebe(z^5) dilated 1-1e-5",lambda z:koebe(((1-1e-5)*z)**5),22,20480,[2*np.pi*j/5 for j in range(5)]))
    F.append(("z*(1-z)^-2.9 dilated 1-1e-5",lambda z:z*(1-(1-1e-5)*z)**-2.9,22,16384,P0))
    for e0 in (5,10,20):
        al=2-2*np.deg2rad(e0)/np.pi
        for rr in (0.99,0.9999,1-1e-6): F.append(("1-(1-rz)^-%.3f, eps0=%d deg, 1-r=%.0e"%(al,e0,1-rr),lambda z,al=al,rr=rr:1-(1-rr*z)**(-al),24,16384,P0))
        def multi(z,al=al):   # 1-phi^alpha, phi = Herglotz transform of a multi-scale atomic measure
            ph=0; w=np.array([0.4,0.25,0.15,0.1,0.06,0.04]); t=2*np.pi*np.array([0,.31,.52,.71,.86,.97]); s=10.0**-np.array([1,2,3,4,5,6.])
            for a,b,c in zip(w,t,s): u=(1-c)*np.exp(-1j*b)*z; ph=ph+a*(1+u)/(1-u)
            return 1-ph**al
        F.append(("1-phi^alpha, 6 atoms on 6 scales, eps0=%d"%e0,multi,24,24576,list(2*np.pi*np.array([0,.31,.52,.71,.86,.97]))))
        def cantor(z,al=al,J=9):   # phi for a dilated Cantor-type (Riesz product) measure: Re phi = prod(1+cos(4^j t))
            # outer function of the Riesz product via FFT on the circle, evaluated by its Taylor coefficients
            return 1-cantor_phi(z)**al
        F.append(("1-phi^alpha, Riesz-product measure, eps0=%d"%e0,cantor,12,2**15))
    # Herglotz transform of the Riesz product prod_{j=0}^{5}(1+cos 4^j t)
    n=2**14; t=2*np.pi*np.arange(n)/n; mu=np.ones(n)
    for j in range(6): mu*=1+np.cos(4**j*t)
    cf=np.fft.fft(mu)/n; cc=2*cf[:n//2]; cc[0]=cf[0]
    nz=[(k,cc[k]) for k in range(n//2) if abs(cc[k])>1e-12]
    def cantor_phi(z):
        r=abs(z[0]); Nt=len(z); c=np.zeros(Nt,complex)
        for k,v in nz: c[k%Nt]+=v*r**k
        th0=np.angle(z[0]); c=c*np.exp(1j*th0*np.arange(Nt)); return np.fft.ifft(c)*Nt
    for J in (4,7,10):
        F.append(("lacunary sum z^(2^j), j<=%d"%J,lambda z,J=J:sum(z**(2**j) for j in range(J+1)),13,2**14))
        F.append(("lacunary sum 2^j z^(2^j), j<=%d"%J,lambda z,J=J:sum(2.0**j*z**(2**j) for j in range(J+1)),13,2**14))
        F.append(("-z prod(1-0.9 z^(2^j)), j<=%d"%J,lambda z,J=J:-z*np.prod([1-0.9*z**(2**j) for j in range(J+1)],axis=0),13,2**14))
        F.append(("1-exp(1.5 lac(4^j)), j<=%d"%(J//2),lambda z,J=J:1-np.exp(1.5*sum(z**(4**j) for j in range(J//2+1))),13,2**14))
    F.append(("strip map: log((1+z)/(1-z)) squared",lambda z:np.log((1+.99999*z)/(1-.99999*z))**2,22,16384,[0.0,np.pi]))
    F.append(("g-g(0), g onto thin sector |arg|<9 deg",lambda z:((1+.99999*z)/(1-.99999*z))**0.1-1,22,16384,[0.0,np.pi]))
    F.append(("-(g-g(0)), g=((1+z)/(1-z))^1.9",lambda z:1-((1+.99999*z)/(1-.99999*z))**1.9,22,16384,[0.0,np.pi]))
    print("%-48s %10s %8s   R/(eps/pi) for eps=5,10,20,45 deg"%("function","norm","core"))
    for name,fun,d,Nt,*pp in F:
        T,c,o=stats(fun,d,Nt,eps,pts=pp[0] if pp else None); print("%-48s %10.4g %8.4f   "%(name,T,c)+" ".join("%.4f"%v for v in o),flush=True)
