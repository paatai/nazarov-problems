"""Own numerical tests for the paper audit (no proof uses them).
(1) Lemma 4.1: integrals over D_{a,d} of windowed models, direct lattice sums, a,d = 6..8.
(2) (6.2): |int_D chi_delta e(T e.y) dy| * 4 pi T^{3/2} >= 1 for T delta^2 large.
(3) Lemma 2.1(2): the counting inequality for real and for integer m'.
(4) Theorem 5.2, frame: |T(m)-T_0(m)| M for A = nearest integer matrix to H O, and |det A|/H^2."""
import numpy as np, math
def hb(y): return np.sinc(y/8)**2
rng=np.random.default_rng(1)
def box_integral(a,d,ind,npt=24,K=None):
    L1,L2=2**a,2**d; K1,K2=12*L1,12*L2
    k1=np.arange(-K1,K1+1); k2=np.arange(-K2,K2+1); w1=hb(k1/L1); w2=hb(k2/L2)
    A=ind(k1[:,None],k2[None,:]).astype(float)*w1[:,None]*w2[None,:]
    x,wx=np.polynomial.legendre.leggauss(npt); u=0.75+0.25*x; wu=0.25*wx; tot=0
    for s1 in (1,-1):
        E1=np.exp(2j*np.pi*np.outer(s1*u/L1,k1)); B=E1@A
        for s2 in (1,-1):
            E2=np.exp(2j*np.pi*np.outer(k2,s2*u/L2)); F=np.abs(B@E2); tot+=(wu[:,None]*wu[None,:]*F).sum()/(L1*L2)
    return tot
print('(1) quadrants (claim 0.04):',[round(float(box_integral(a,d,lambda x,y:(x>=0)&(y>=0))),4) for a,d in ((6,6),(7,6))])
for kap in (5/6,1.0,6/5,1/3,3.0):
    r=[]
    for a,d in ((7,6),(7,7),(8,6)):
        al=kap*2**(d-a); y0=rng.uniform(-1,1); r.append(round(float(box_integral(a,d,lambda x,y:y>=y0+al*x)),4))
    print('    edge kappa=%.3f (claim 0.04 for 5/6..6/5):'%kap,r)
def chi(r):
    r=np.asarray(r,float); o=np.zeros_like(r); o[r<=1]=1; m=(r>1)&(r<2); f=lambda s:np.exp(-1/s); s=2-r[m]; o[m]=f(s)/(f(s)+f(1-s)); return o
def osc(T,dl,th0,n=3000):
    # polar-type coordinates around the circle: y=(1-rho)(sin th, cos th)
    th=np.linspace(-2.2*dl,2.2*dl,n); rh,wr=np.polynomial.legendre.leggauss(900); R=2.1*dl; rh=(rh+1)*R/2; wr=wr*R/2
    TH,RH=np.meshgrid(th,rh); y1=(1-RH)*np.sin(TH); y2=(1-RH)*np.cos(TH)
    c=chi(np.hypot(y1,y2-1)/dl)*np.exp(2j*np.pi*T*(y1*np.sin(th0)+y2*np.cos(th0)))*(1-RH)
    return abs((c.sum(1)*(th[1]-th[0])*wr).sum())
print('(2) ratio |integral| * 4 pi T^{3/2} (claim >= 1 for T delta^2 >= C_2):')
for dl in (0.25,0.1):
    print('    delta=%.2f:'%dl,[ (round(Y,1),round(float(osc(Y/dl**2,dl,th)*4*math.pi*(Y/dl**2)**1.5),2)) for Y in (2,5,10) for th in (0,dl/4)])
bad=0
for mp in np.arange(0,40,0.25):
    r=math.ceil(mp/2)
    if r+1>(mp+3)/2+1e-12: bad+=1
print('(3) r+1 <= (m\'+3)/2 fails for',bad,'of 160 real m\' in [0,40) (never for integers:',all(math.ceil(m/2)+1<=(m+3)/2 for m in range(400)),')')
worst=9
for J in range(1,300):
    v=np.array([1/min(j,J+1-j) for j in range(1,J+1)]); v.sort()
    for m in range(0,J+1):
        s=v[:J-m].sum(); worst=min(worst,s-2*math.log(J/(m+3)) if J>m+3 else 9)
print('    sum over the good columns minus 2 ln(J/(m\'+3)), minimum over J<300 and all integers m\':',round(worst,4))

w=0; dt=9
for _ in range(400):
    N=float(np.exp(rng.uniform(np.log(1e3),np.log(1e12)))); H=math.floor(math.sqrt(N)); M=N/H; ph=rng.uniform(0,2*np.pi)
    O=np.array([[np.cos(ph),-np.sin(ph)],[np.sin(ph),np.cos(ph)]]); A=np.rint(H*O); F=O.T@A/H-np.eye(2)
    for c in ((2,2),(2,-2),(-2,2)): w=max(w,M*np.linalg.norm(F@np.array(c,float)))
    dt=min(dt,abs(np.linalg.det(A))/H**2)
print('(4) max M|T-T_0| on [-2,2]^2: %.2f (claim <= 12); min |det A|/H^2: %.4f (claim >= 5/6)'%(w,dt))
