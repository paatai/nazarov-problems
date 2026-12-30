# Curated by Paata Ivanisvili
# Infinite corner with angle alpha (two rays from 0), z = 1 on the first ray. j = kernel of the trace of planar Brownian motion on the two rays (both sides).
# Sector of opening b, k = pi/b: same ray (k^2/pi) r^{k-1}/(1-r^k)^2, other ray (k^2/pi) r^{k-1}/(1+r^k)^2.
# (1) exact identity: int l_X j = 0 for all X (s = 0; test of kernel and quadrature); (2) sign of I_s = int l_X |w-z|^{-s} j, normalised by the jump rate at the distance of X. l_X(w) = log(|w-X|/|z-X|).
import numpy as np, sys, warnings
from scipy.integrate import quad
warnings.filterwarnings('ignore')
def I(al,R,ray,s):
    e=np.exp(1j*al); X=R*(1 if ray==0 else e); lz=np.log(abs(1-X)); ks=[np.pi/al,np.pi/(2*np.pi-al)]
    js=lambda r: sum(k*k/np.pi*r**(k-1)/np.expm1(k*np.log(r))**2 for k in ks); jo=lambda r: sum(k*k/np.pi*np.exp((k-1)*np.log(r)-2*np.logaddexp(0,k*np.log(r))) for k in ks)
    F=lambda r:(np.log(max(abs(r-X),1e-300))-lz)*abs(r-1)**(-s)*js(r); G=lambda r:(np.log(max(abs(r*e-X),1e-300))-lz)*abs(r*e-1)**(-s)*jo(r)
    H=lambda t:(F(1+np.exp(t))+F(1-np.exp(t)))*np.exp(t); c=abs(R-1); lo=np.log(min(1,abs(1-X)))-14
    def q(f,a,b,brk):
        br=sorted([a]+[x for x in brk if a<x<b]+[b]); return sum(quad(f,u,v,limit=400,epsabs=1e-11,epsrel=1e-10)[0] for u,v in zip(br[:-1],br[1:]))
    lb=[np.log(c)] if (ray==0 and 0<c<0.5) else []
    near=q(H,lo,np.log(0.5),lb+[np.log(abs(1-X))]+list(range(-40,0,2)))
    E=lambda f:(lambda t:f(np.exp(t))*np.exp(t)); lR=[np.log(R)]; T=60.0; g=[-30,-15,-8,-4,-2,-1,1,2,4,8,15,30]
    return near+q(E(F),-T,np.log(0.5),lR+g)+q(E(F),np.log(1.5),T,lR+g)+q(E(G),-T,T,lR+[0.0]+g)
if __name__=="__main__":
    degs=[float(a) for a in sys.argv[1].split(',')]; ss=[float(a) for a in sys.argv[2].split(',')]; Rs=np.exp(np.linspace(-5,5,31)); Rs=np.concatenate([Rs[np.abs(Rs-1)>1e-3],[0.9,0.97,1.03,1.1]])
    for deg in degs:
        al=np.radians(deg); kc=min(np.pi/al,np.pi/(2*np.pi-al)); out=[]
        for s in ss:
            vals=[]
            for ray in (0,1):
                for R in Rs:
                    dz=abs(1-R*(1 if ray==0 else np.exp(1j*al))); rate=(1/dz if dz<1 else max(R,1)**(-kc))*dz**(-s); vals.append((I(al,R,ray,s)/rate,ray,R))
            v=np.array([a[0] for a in vals]); k=int(np.argmax(np.abs(v) if s==0 else v))
            out.append(('s=0: max |I|/rate = %.1e'%abs(v[k])) if s==0 else 's=%.2f: max I/rate = %+.4f (I/(s rate) = %+.3f) at ray %d R=%.3g, positive for %d of %d X'%(s,v[k],v[k]/s,vals[k][1],vals[k][2],(v>0).sum(),len(v)))
        print('angle %g: '%deg+' ; '.join(out),flush=True)
