# Curated by Paata Ivanisvili
# paper audit 1: Lemma 2.2. h is evaluated from its list of frequencies (no product formula), then compared with D_n(y)E(tau);
# pointwise test of (2.3), of the symmetry, of the covering, and the two integral bounds with refinement near the end points.
import numpy as np
from math import pi, log
rng=np.random.default_rng(12345)
def coeff(n):
    p=np.ones(n); q=np.convolve(p,p); return np.convolve(q,q)/n**3
def direct(L,n,b,t):
    P=L+1-b; c=coeff(n); s=np.zeros(len(t),complex); tot=0
    fr=[]; co=[]
    for i in range(4*n-3):
        for l in range(L):
            fr.append(i*P+l); co.append((-1)**(i+l)*c[i])
    fr=np.array(fr); co=np.array(co)
    g=np.diff(fr); assert np.all((np.abs(g-1)<1e-9)|(np.abs(g-(2-b))<1e-9)); assert abs(np.sum(np.abs(co))-n*L)<1e-9*n*L
    return np.exp(2j*pi*np.outer(t,fr)) @ co
def Dc(n,y):   # complex D_n
    s=np.sin(pi*y); z=np.abs(s)<1e-12
    r=np.where(z,n*np.where(np.round(y)%2*(n-1)%2==0,1,1),np.sin(pi*n*y)/np.where(z,1,s))
    return (r*np.exp(1j*pi*(n-1)*y))**4/n**3
def Ec(L,tau):
    s=np.sin(pi*tau); z=np.abs(s)<1e-14
    return np.where(z,L,np.sin(pi*L*tau)/np.where(z,1,s))*np.exp(1j*pi*(L-1)*tau)
mx=0
for _ in range(60):
    L=2*int(rng.integers(1,12)); n=int(rng.integers(1,9)); b=float(rng.uniform(0.001,0.5))
    tau=rng.random(200); y=(L+1-b)*tau+b/2
    mx=max(mx,np.max(np.abs(direct(L,n,b,tau-.5)-Dc(n,y)*Ec(L,tau))))
print("product formula, complex values, max error",mx)
# odd L: formula must fail (sanity)
L,n,b=5,3,.3; tau=rng.random(200); y=(L+1-b)*tau+b/2
print("odd L (should be large):",np.max(np.abs(direct(L,n,b,tau-.5)-Dc(n,y)*Ec(L,tau))))
x,w=np.polynomial.legendre.leggauss(24)
def integrals(L,n,b):
    P=L+1-b
    # nodes in y, breakpoints at integers and half integers refined at scale 1/n near integers
    base=np.unique(np.concatenate([[-.5],-np.geomspace(.5,.01/n,26),[0],np.geomspace(.01/n,.5,26),[.5]]))
    U=V=H=H2=0.; bad=-1e9
    for m0 in range(0,L//2+2,2048):
        m=np.arange(m0,min(m0+2048,L//2+2))[:,None]
        lo=np.maximum(m+base[:-1],b/2); hi=np.minimum(m+base[1:],P/2+b/2)
        ok=hi>lo; lo=lo[ok]; hi=hi[ok]
        # split so that E oscillation (period 1/L in tau ~ 1 in y) is resolved: pieces are < 1/2 long, fine
        Y=(lo[:,None]+hi[:,None])/2+(hi-lo)[:,None]/2*x; W=(hi-lo)[:,None]/2*w
        tau=(Y-b/2)/P
        D=np.abs(np.where(np.abs(np.sin(pi*Y))<1e-13,n,np.sin(pi*n*Y)/np.where(np.abs(np.sin(pi*Y))<1e-13,1,np.sin(pi*Y))))**4/n**3
        E=np.abs(np.where(tau*L<1e-10,L,np.sin(pi*L*tau)/np.where(tau*L<1e-10,1,np.sin(pi*tau))))
        E2=np.maximum(E-pi/2,0)
        with np.errstate(divide='ignore',invalid='ignore'):
            bad=max(bad,np.nanmax(np.where(tau>=1/(2*P),E2-(np.abs(np.sin(pi*Y))+pi*b/2)/(2*tau),-1e9)))
        U+=2*np.sum(W*(D*np.minimum(E,pi/2))**2)/P; V+=2*np.sum(W*D*E2)/P; H+=2*np.sum(W*D*E)/P; H2+=2*np.sum(W*(D*E)**2)/P
    return U,V,H,H2,bad
if __name__=="__main__":
    worst=[0,0,-1e9]; arg=[None,None]
    for L in [2,4,6,8,16,64,256,1024,4096]:
        for n in [1,2,3,5,10,30,100]:
            for b in [.5,.2,.1,.05,.02,.002]:
                U,V,H,H2,bad=integrals(L,n,b)
                r1=U/(4*n); r2=V/(9*((b+1/n)*log(L)+(n*b)**-3))
                if r1>worst[0]: worst[0]=r1; arg[0]=(L,n,b)
                if r2>worst[1]: worst[1]=r2; arg[1]=(L,n,b)
                worst[2]=max(worst[2],bad)
    print("largest int|u|^2/(4n), int|v|/bound, max of |E''|-bound(2.3):",worst,arg)
    # check quadrature against the direct sum
    for (L,n,b) in [(2,1,.5),(4,3,.3),(16,7,.1),(32,12,.25)]:
        P=L+1-b; M=200000
        if (4*n-3)*L>2000: M=60000
        t=(np.arange(M)+.5)/M-.5
        v=np.concatenate([direct(L,n,b,s) for s in np.array_split(t,40)])
        U,V,H,H2,bad=integrals(L,n,b)
        print("direct sum: int|h| %.6f (quadrature %.6f), int|h|^2 %.6f (%.6f)"%(np.mean(np.abs(v)),H,np.mean(np.abs(v)**2),H2),(L,n,b))
