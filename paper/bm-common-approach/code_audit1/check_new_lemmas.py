# Curated by Paata Ivanisvili
# Paper audit 1, evidence only: tests of statements whose proofs are new in the paper.
# (a) Lemma 10.1, (10.1) and (10.2), and the measure in the proof of Lemma 10.2, for F(z)=e^{-i pi sigma z}p(e^{2 pi i z/T}), p a random polynomial of
#     degree n, sigma=n/T, normalized by |F|<=1 on R; all zeros of F are known from the roots of p.
# (b) Lemma 8.1 (selection of a subfamily) for random families of disjoint intervals with lengths on many scales.
# (c) Lemma 2.2: |D|G_M = pi delta_0 - beta_M, tested on Gaussians; Section 12: the numerical constants.
import numpy as np, math
rng=np.random.default_rng(150)
def test_jensen(trials=300):
    w1=w2=w3=-1e9; mass=0
    for _ in range(trials):
        n=int(rng.integers(3,40)); T=float(rng.uniform(1,8)); sg=n/T; ro=np.exp(rng.normal(0,rng.choice([.02,.3,1.]),n))*np.exp(2j*math.pi*rng.random(n)); ro[:n//3]=ro[0]*np.exp(1j*rng.normal(0,.05,n//3))
        z0=np.log(ro)/(2j*math.pi)*T; zs=np.concatenate([z0+m*T for m in range(-14,15)])                                                                                    # zeros of F
        lF=lambda x: (np.log(np.abs(np.exp(2j*math.pi*x[:,None]/T)-ro[None,:]))).sum(1)
        g=np.arange(0,T,T/6000); c0=lF(g).max()+1e-3; u=lambda x: c0-lF(np.atleast_1d(np.asarray(x,float)))                                                                # u=-log|F|>=0
        for _ in range(6):
            r=float(np.exp(rng.uniform(-3,1.2)))*min(T,3); x=float(rng.uniform(0,T)); xp=x+float(rng.uniform(-r,r)); ux,uxp=u(x)[0],u(xp)[0]; d=np.abs(zs-x)
            w1=max(w1,(np.log(r/d[d<r])).sum()-(2*sg*r+ux)); w2=max(w2,ux-(9*math.pi*sg*r+3*uxp+(np.log(2*r/d[d<2*r])).sum()))
            c=np.linspace(x,x+r,4001)[:-1]+r/8000; uc=u(c); a=uc.mean(); k=np.argmin(np.abs(uc-a)+1e9*(uc>a)); xq=c[k]; N=zs[np.abs(zs-xq)<3*r]; t=np.clip(N.real,x,x+r)
            pot=9*math.pi*sg*r+3*a+(np.log(4*r/np.maximum(np.abs(c[:,None]-t[None,:]),1e-12))).sum(1); w3=max(w3,(uc-pot).max()); mass=max(mass,(9*math.pi*sg*r+3*a+len(N))/(a+sg*r))
    print(f'(a) max of left minus right (must be <=0): (10.1) {w1:.3f}, (10.2) {w2:.3f}, pointwise bound in Lemma 10.2 {w3:.3f}; largest mass/(mean+sigma|c|) {mass:.1f} (bound {9*math.pi+12/math.log(2):.1f})')
def test_select(trials=200):
    s1=9.; s2=0
    for _ in range(trials):
        m=int(rng.integers(5,300)); h=np.exp(rng.uniform(-rng.uniform(1,9),0,m)); gap=np.exp(rng.uniform(-9,0,m))*rng.choice([0,1,.01]); o=np.cumsum(h+gap)-h; x=o+h/2
        M=h[None,:]**2/((x[:,None]-x[None,:])**2+h[None,:]**2); S=(M*(h[None,:]>=h[:,None])).sum(1); G=S<=4*math.pi
        t=np.concatenate([x,o,o+h,rng.uniform(o[0],o[-1]+h[-1],4000)]); s1=min(s1,(h[G]**2).sum()/(h**2).sum()); s2=max(s2,(h[G]**2/((t[:,None]-x[G])**2+h[G]**2)).sum(1).max())
    s3=9.; s4=0                                                    # families that accumulate at 0 on K dyadic scales, on both sides, with random parts of the dyadic intervals
    for K in (20,60,120,240):
        for full in (True,False):
            iv=[]
            for k in range(K):
                for sgn in (1,-1):
                    a0,b0=2.**-k,2.**(1-k); w=b0-a0; l=w if full else w*rng.uniform(.3,1); y=a0+(0 if full else rng.uniform(0,w-l)); iv.append((sgn*(y+l/2),l))
            x=np.array([p for p,_ in iv]); h=np.array([l for _,l in iv]); M=h[None,:]**2/((x[:,None]-x[None,:])**2+h[None,:]**2); S=(M*(h[None,:]>=h[:,None]*(1-1e-12))).sum(1); G=S<=4*math.pi
            t=np.concatenate([x,[0.],np.sign(rng.uniform(-1,1,6000))*2.**(-rng.uniform(0,K,6000))]); s3=min(s3,(h[G]**2).sum()/(h**2).sum()); s4=max(s4,(h[G]**2/((t[:,None]-x[G])**2+h[G]**2)).sum(1).max()); kept=G.mean()
    print(f'(b) random families: smallest share of the squares {s1:.3f} (>=0.5), largest sum {s2:.2f} (<= {40*math.pi:.1f}); accumulating families: share {s3:.3f}, sum {s4:.2f}, part of the intervals kept in the last one {kept:.2f}')
def test_kernel():
    from scipy.integrate import quad
    worst=0
    for M,c,v in ((1.,0.,.5),(1.5,.7,.3),(2.,-1.4,.8),(1.2,2.5,.4)):
        ph=lambda x: math.exp(-((x-c)/v)**2); D=lambda x: quad(lambda r: (2*ph(x)-ph(x+r)-ph(x-r))/r**2,1e-7,30,limit=400,points=[.1,1,abs(x-c)+.01])[0]/math.pi+2*ph(x)/(30*math.pi)
        G=lambda s: math.log((M+math.sqrt(M*M-s*s))/abs(s)); L=quad(lambda y: 2*y*G(y*y)*(D(y*y)+D(-y*y)),1e-4,math.sqrt(M),limit=200)[0]
        R=math.pi*ph(0)-quad(lambda f: ph(M/math.cos(f))+ph(-M/math.cos(f)),0,math.pi/2,limit=400)[0]; worst=max(worst,abs(L-R))
    print(f'(c) kernel identity: largest error {worst:.1e}; Section 12: 1/6-2 pi e/240-1/12 = {1/6-2*math.pi*math.e/240-1/12:.4f} > 0, (1+1/960)/20 = {(1+1/960)/20:.4f} <= 1/12 = {1/12:.4f}')
test_jensen(); test_select(); test_kernel()
