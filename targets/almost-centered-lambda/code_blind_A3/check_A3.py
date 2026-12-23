# Curated by Paata Ivanisvili
# Evidence only (no proof depends on this file).
# (a) tool (T5): |eta||E exp(i<eta,w>)| for isotropic cube, ball, cross-polytope (sharp bound for even log-concave densities of variance 1: 2*phi(0)<=sqrt 2)
# (b) remark 6.2: for the ball in R^n and psi=|x|^{-alpha}, 0<alpha<n-2, mu(lambda)/lambda^2 -> alpha(n+2)/(2(n-2-alpha))
# (c) dimension 1 and 2 (interval, square; isotropic): Theorem 2, Propositions A and B on smooth, rough and lacunary functions
import numpy as np, math
from scipy.special import jv, gammaln
from scipy.ndimage import maximum_filter1d, uniform_filter1d
rng=np.random.default_rng(29)
def part_a():
    out=[]
    for n in (1,2,5,20,100):
        best=0
        for _ in range(4000):
            d=rng.normal(size=n)*(rng.random(n)<rng.choice([1/n,.3,1])) ; 
            if not d.any(): continue
            d/=np.linalg.norm(d); s=np.exp(rng.uniform(-1,4)); best=max(best,s*abs(np.prod(np.sinc(math.sqrt(3)*s*d/math.pi))))
        s=np.linspace(.05,60,6000); z=math.sqrt(n+2)*s; ball=np.max(s*np.abs(np.exp(gammaln(n/2+1)+n/2*np.log(2/z))*jv(n/2,z)))
        x=np.linspace(0,1,40001); sg=math.sqrt((n+1)*(n+2)/2); den=n*(1-x)**(n-1); cp=max(abs(np.trapezoid(den*np.cos(t*sg*x),x))*t for t in np.linspace(.1,12,240))
        out.append((n,round(best,3),round(ball,3),round(cp,3)))
    print('(a) n, cube, ball, cross-polytope (axis):',out,' sqrt2 =',round(math.sqrt(2),3))
def ballmean(R,r,alpha,n,ns=60,nv=80):
    vs,wv=np.polynomial.legendre.leggauss(nv); th=(vs+1)*math.pi/2; wt=wv*math.pi/2*np.sin(th)**(n-2); wt/=wt.sum(); c=np.cos(th)
    xs,ws=np.polynomial.legendre.leggauss(ns); s=(xs+1)/2; w=ws/2*n*s**(n-1)
    return float(np.sum(w[:,None]*wt[None,:]*(R*R+(r*s[:,None])**2+2*R*r*s[:,None]*c[None,:])**(-alpha/2)))
def part_b():
    for n,al in ((5,1.25),(8,2.),(20,5.)):
        res=[]
        for lam in (.2,.1,.05,.02):
            rs=np.linspace(.002,.6,300); m=max(ballmean(1-lam*r,r,al,n) for r in rs)-1; res.append(round(m/lam**2,3))
        print(f'(b) n={n} alpha={al}: mu/lambda^2 for lambda=.2,.1,.05,.02:',res,' limit',round(al*(n+2)/(2*(n-2-al)),3))
def run1(f,dx,lam,p):
    N=len(f); k=2*math.pi*np.fft.fftfreq(N,dx); F=np.fft.fft(f); norm=lambda v: (np.sum(np.abs(v)**p)*dx)**(1/p)
    M=f.copy()
    for r in np.exp(np.arange(math.log(2*dx),math.log(N*dx/16),.05)):
        h=math.sqrt(3)*r/dx; L=int(2*h)+1; A=uniform_filter1d(f,L,mode='wrap'); s=int(lam*h); M=np.maximum(M,maximum_filter1d(A,2*s+1,mode='wrap') if s else A)
    ts=np.exp(np.arange(math.log(dx*dx),math.log((N*dx/8)**2),.1)); B=(sum(.1*norm(math.sqrt(t)*np.fft.ifft(1j*k*F*np.exp(-t*k*k/2)).real)**p for t in ts))**(1/p)
    h=norm(M-f); nf=norm(f); return h/nf, B/nf, h/(lam**2*nf), lam**2*B**p/(h*nf**(p-1)), nf/(h+B)
def part_c1():
    N=2**17; X=64.; dx=X/N; x=(np.arange(N)-N/2)*dx; tests={'gaussian':np.exp(-x*x/2),'interval':(np.abs(x)<1)*1.,'power -1/3.2':np.minimum(np.abs(x)+1e-9,1e9)**(-1/3.2)*(np.abs(x)<20)}
    tests['power -1/3.2']=np.minimum(tests['power -1/3.2'],50)
    for e,K in ((.1,10),(.3,10),(.05,10),(1.,10)):
        g=np.exp(-x*x/8)
        for j in range(K): g=g*(1+e*np.cos(2**(j+1)*x+rng.uniform(0,6.28)))
        tests[f'product eps={e} scales={K}']=g
    for e in (.02,.1): tests[f'lacunary sum eps={e}']=np.exp(-x*x/8)*(1+e*sum(np.cos(2**(j+1)*x+rng.uniform(0,6.28)) for j in range(10)))
    tests={k:np.maximum(v,0) for k,v in tests.items()}
    for p in (3,4):
        for name,f in tests.items():
            print(f'(c) n=1 p={p} {name:28s}',' | '.join('lam=%.2f '%lam+'h/f %.3f B/f %.3f T2 %.2f A %.3f B %.2f'%run1(f,dx,lam,p) for lam in (1.,.3,.1)))
def part_c2():
    N=512; X=40.; dx=X/N; x=(np.arange(N)-N/2)*dx; XX,YY=np.meshgrid(x,x,indexing='ij'); p=4; lam=.3; kk=2*math.pi*np.fft.fftfreq(N,dx); KX,KY=np.meshgrid(kk,kk,indexing='ij'); norm=lambda v:(np.sum(np.abs(v)**p)*dx*dx)**(1/p)
    base=np.exp(-(XX**2+YY**2)/8); T={'gaussian':base,'disc':(XX**2+YY**2<4)*1.,'1/|x|^0.45':np.minimum((XX**2+YY**2+1e-9)**-.225,9)*(XX**2+YY**2<150)}
    g=base.copy()
    for j in range(5):
        v=rng.normal(size=2); v*=2**(j+1)/np.linalg.norm(v); g=g*(1+.3*np.cos(v[0]*XX+v[1]*YY))
    T['product eps=.3']=g
    for name,f in T.items():
        M=f.copy()
        for r in np.exp(np.arange(math.log(1.2*dx),math.log(X/16),.08)):
            h=math.sqrt(3)*r/dx; L=int(2*h)+1; A=uniform_filter1d(uniform_filter1d(f,L,axis=0,mode='wrap'),L,axis=1,mode='wrap'); s=int(lam*h)
            if s: A=maximum_filter1d(maximum_filter1d(A,2*s+1,axis=0,mode='wrap'),2*s+1,axis=1,mode='wrap')
            M=np.maximum(M,A)
        F=np.fft.fft2(f); B=0
        for t in np.exp(np.arange(math.log(dx*dx/4),math.log((X/8)**2),.15)):
            E=F*np.exp(-t*(KX**2+KY**2)/2); G=np.hypot(np.fft.ifft2(1j*KX*E).real,np.fft.ifft2(1j*KY*E).real); B+=.15*norm(math.sqrt(t)*G)**p
        B=B**(1/p); h=norm(M-f); nf=norm(f); print(f'(c) n=2 square p=4 lam=.3 {name:18s} h/f {h/nf:.3f} B/f {B/nf:.3f} T2 {h/(lam**2*nf):.2f} A {lam**2*B**p/(h*nf**3):.3f} B {nf/(h+B):.2f}')
part_a(); part_b(); part_c1(); part_c2()
print('T2 = ||h||/(lambda^2||f||) must stay away from 0; A = lambda^2 B^p/(||h|| ||f||^{p-1}) and B = ||f||/(||h||+B) must stay bounded')
