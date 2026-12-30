# Curated by Paata Ivanisvili
# Spherical-harmonic toolbox for even functions on S^2: cosine transform C (normalised, C1=1), determinant of D^2 h, functional R(f).
import numpy as np
from numpy.polynomial.legendre import leggauss
class Sph:
    """even real functions on S^2; band limit L; grid Nt x Np"""
    def __init__(s,L=48,Nt=None,Np=None):
        s.L=L; Nt=Nt or (3*L//2+2)*1; Np=Np or 3*L+4
        s.Nt,s.Np=Nt,Np
        x,w=leggauss(Nt); s.x=x; s.wt=w/2/Np
        s.th=np.arccos(x); s.ph=2*np.pi*np.arange(Np)/Np
        st=np.sin(s.th); s.st=st; s.ct=x
        # normalized associated Legendre  Pbar_l^m with int over sphere (prob) of |Y|^2 =1
        P=np.zeros((L+2,L+2,Nt))
        P[0,0]=1.0
        for m in range(1,L+2): P[m,m]=-np.sqrt((2*m+1)/(2*m))*st*P[m-1,m-1]
        for m in range(0,L+1):
            P[m+1,m]=np.sqrt(2*m+3)*x*P[m,m]
        for m in range(0,L+2):
            for l in range(m+2,L+2):
                a=np.sqrt((4*l*l-1)/(l*l-m*m)); b=np.sqrt(((l-1)**2-m*m)/(4*(l-1)**2-1))
                P[l,m]=a*(x*P[l-1,m]-b*P[l-2,m])
        s.P=P[:L+1,:L+1]
        # d/dtheta: sin * dP/dtheta = l x P_l - sqrt((2l+1)/(2l-1)(l^2-m^2)) P_{l-1}
        dP=np.zeros_like(s.P); d2P=np.zeros_like(s.P)
        for l in range(L+1):
            for m in range(l+1):
                c=np.sqrt((2*l+1)/(2*l-1)*(l*l-m*m)) if l>0 else 0
                dP[l,m]=(l*x*s.P[l,m]-(c*s.P[l-1,m] if l>m else 0))/st
                d2P[l,m]=-(x/st)*dP[l,m]+(m*m/st**2-l*(l+1))*s.P[l,m]
        s.dP,s.d2P=dP,d2P
        l=np.arange(L+1); s.l=l
        R=np.zeros(L+1); R[0]=1
        for j in range(2,L+1,2): R[j]=-R[j-2]*(j-1)/j
        C=np.zeros(L+1)
        for j in range(0,L+1,2): C[j]=1 if j==0 else -2*R[j]/((j-1)*(j+2))
        s.Rl,s.Cl=R,C
        s.vec=np.stack([st[:,None]*np.cos(s.ph),st[:,None]*np.sin(s.ph),np.repeat(x[:,None],Np,1)])
        s.w=np.repeat(s.wt[:,None],Np,1)
    def ana(s,f):
        F=np.fft.rfft(f,axis=1)/s.Np          # Nt x (Np/2+1), F_m = avg f e^{-im phi}
        L=s.L; a=np.zeros((L+1,L+1),complex)
        w=s.wt*s.Np
        for m in range(L+1): a[:,m]=s.P[:,m] @ (w*F[:,m])
        a[1::2]=0
        return a
    def _syn(s,a,P,fac=None):
        L=s.L; G=np.zeros((s.Nt,s.Np//2+1),complex)
        for m in range(L+1):
            c=a[:,m] if fac is None else a[:,m]*fac(m)
            G[:,m]=c @ P[:,m]
        return np.fft.irfft(G*s.Np,n=s.Np,axis=1)
    def val(s,a): return s._syn(a,s.P)
    def hess(s,a):
        u=s._syn(a,s.P); ut=s._syn(a,s.dP); utt=s._syn(a,s.d2P)
        up=s._syn(a,s.P,lambda m:1j*m); upp=s._syn(a,s.P,lambda m:-m*m); utp=s._syn(a,s.dP,lambda m:1j*m)
        st=s.st[:,None]; ct=s.ct[:,None]
        Qtt=utt+u; Qtp=(utp-ct/st*up)/st; Qpp=upp/st**2+ct/st*ut+u
        return u,ut,up/st,Qtt,Qtp,Qpp
    def det(s,a):
        u,_,_,A,B,D=s.hess(a); return A*D-B*B
    def C(s,f): return s.ana(f)*s.Cl[:,None]
    def av(s,f): return np.sum(s.w*f)
def R_functional(S,f):
    ka=S.C(f); k=S.val(ka); g=S.det(ka); ha=S.C(g); h=S.val(ha); f2=S.det(ha)
    Zf=S.av(f*h); Zg=S.av(h*f2); m=f*h/Zf; mp=g*k/Zf
    lg=lambda x: np.log(np.maximum(x,1e-300))
    R=S.av(m*lg(f*h**4))-S.av(mp*lg(g*k**4))-np.log(Zg/Zf)
    vpL=Zf*S.av(k**-3.0); vpPL=Zg*S.av(h**-3.0)
    return dict(R=R,P=Zg/Zf**2,chk=S.av(g*k)/Zf-1,gmin=g.min(),fmin=f.min(),vpL=vpL,vpPL=vpPL)
if __name__=="__main__":
    S=Sph(48)
    v=S.vec
    M=np.array([[1.3,.2,.1],[.2,.8,-.1],[.1,-.1,1.]])
    f=np.einsum('iab,ij,jab->ab',v,M,v)**-2.0
    print('ellipsoid',R_functional(S,f))
    rng=np.random.default_rng(0)
    for trial in range(12):
        f=np.zeros_like(v[0])
        nb=rng.integers(3,9)
        for _ in range(nb):
            u=rng.normal(size=3); u/=np.linalg.norm(u); kap=rng.uniform(5,40)
            f+=rng.uniform(.3,1)*np.exp(kap*((np.einsum('i,iab->ab',u,v))**2-1))*kap
        f+=rng.uniform(0,.5)
        r=R_functional(S,f); print(nb,{k:float('%.5g'%x) for k,x in r.items()})
