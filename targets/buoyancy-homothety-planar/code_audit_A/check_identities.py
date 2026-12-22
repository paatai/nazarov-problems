# Curated by Paata Ivanisvili
# Audit checks (numerics; evidence only).
# 1. The two identities of the buoyancy section for a general (non-symmetric) convex body:
#    2 delta Q(g,e') = int_A w dQ,   2 delta d/dphi Q(g,e') = int_A v dQ,
#    and int_{dK} L dQ = 0 (centroid 0), t' = <c,e'>, delta g' = (2/3) l^3 e'.
# 2. Linearization at the disc: D_k(gamma) = int_{-gamma}^{gamma} (cos b - cos gamma) cos(k b) db, k >= 3, against D_2.
import numpy as np
rng=np.random.default_rng(1)
N=200000
def body(kmax=6,amp=0.35):
    k=np.arange(2,kmax+1)
    a=rng.normal(size=k.size)/(k**2-1); b=rng.normal(size=k.size)/(k**2-1)
    s=amp/np.sum(np.hypot(a,b)*(k**2-1))
    a*=s*2.2; b*=s*2.2
    ph=np.linspace(0,2*np.pi,N,endpoint=False)
    h=1+sum(a[i]*np.cos(k[i]*ph)+b[i]*np.sin(k[i]*ph) for i in range(k.size))
    hp=sum(-a[i]*k[i]*np.sin(k[i]*ph)+b[i]*k[i]*np.cos(k[i]*ph) for i in range(k.size))
    R=1+sum((1-k[i]**2)*(a[i]*np.cos(k[i]*ph)+b[i]*np.sin(k[i]*ph)) for i in range(k.size))
    assert R.min()>0, R.min()
    X=np.c_[h*np.cos(ph)-hp*np.sin(ph),h*np.sin(ph)+hp*np.cos(ph)]
    return X
def cen(P):
    x,y=P.T; x1,y1=np.roll(P,-1,0).T
    cr=x*y1-x1*y; A=cr.sum()/2
    return A,np.array([((x+x1)*cr).sum(),((y+y1)*cr).sum()])/(6*A)
def cap(P,phi,s):
    # polygon part {<y,e> >= s}; returns polygon with the two chord ends, E_- first
    e=np.array([np.cos(phi),np.sin(phi)])
    d=P@e-s
    pos=d>0
    i=np.where(~pos&np.roll(pos,-1))[0][0]    # enters
    j=np.where(pos&~np.roll(pos,-1))[0][0]    # leaves
    n=len(P)
    def cross(i):
        i1=(i+1)%n; lam=d[i]/(d[i]-d[i1]); return P[i]+lam*(P[i1]-P[i])
    Em=cross(i); Ep=cross(j)
    idx=np.arange(i+1,i+1+((j-i)%n))%n
    return np.vstack([Em,P[idx],Ep]),Em,Ep
def level(P,phi,delta):
    e=np.array([np.cos(phi),np.sin(phi)]); lo,hi=(P@e).min(),(P@e).max()
    for _ in range(60):
        m=(lo+hi)/2
        try: A=cen(cap(P,phi,m)[0])[0]
        except IndexError: A=0
        if A>delta: lo=m
        else: hi=m
    return (lo+hi)/2
worst=np.zeros(6)
for trial in range(6):
    P=body(); A,c0=cen(P); P=P-c0; A,c0=cen(P)
    delta=rng.uniform(0.05,0.95)*A; phi=rng.uniform(0,2*np.pi)
    M=rng.normal(size=(2,2)); M=M+M.T
    def data(phi):
        t=level(P,phi,delta); C,Em,Ep=cap(P,phi,t); a,g=cen(C); return t,C,Em,Ep,g
    t,C,Em,Ep,g=data(phi)
    e=np.array([np.cos(phi),np.sin(phi)]); ep=np.array([-np.sin(phi),np.cos(phi)])
    c=(Em+Ep)/2; l=np.linalg.norm(Ep-Em)/2
    q=np.einsum('ij,jk,ik->i',C,M,C); dq=np.diff(q); mid=(C[1:]+C[:-1])/2
    I1=((mid@e-t)*dq).sum(); I2=(((mid-c)@ep)*dq).sum()
    G=lambda ph,gg: gg@M@np.array([-np.sin(ph),np.cos(ph)])
    H=1e-3
    tp,_,_,_,gp=data(phi+H); tm,_,_,_,gm=data(phi-H)
    dG=(G(phi+H,gp)-G(phi-H,gm))/(2*H)
    F=np.vstack([P,P[:1]]); qF=np.einsum('ij,jk,ik->i',F,M,F); mF=(F[1:]+F[:-1])/2
    cl=np.array([(mF[:,0]*np.diff(qF)).sum(),(mF[:,1]*np.diff(qF)).sum()])
    err=[abs(2*delta*G(phi,g)-I1),abs(2*delta*dG-I2),np.abs(cl).max(),abs((tp-tm)/(2*H)-c@ep),
         np.abs(delta*(gp-gm)/(2*H)-2/3*l**3*ep).max(),0]
    worst=np.maximum(worst,err)
print("max errors: identity1 %.1e identity2 %.1e closed %.1e t' %.1e g' %.1e"%tuple(worst[:5]))
g=np.linspace(1e-3,np.pi-1e-3,40001)
def D(k):
    f=lambda x: 2*np.sin(x)*np.sin(k*x)/k
    # closed form of int_0^g 2 sin s sin(ks)/k ds
    return (np.sin((k-1)*g)/(k-1)-np.sin((k+1)*g)/(k+1))/k
D2=2/3*np.sin(g)**3
print("D_2 closed form ok:",np.abs(D(2)-D2).max())
r=[(D(k)/D2).max() for k in range(3,400)]
rm=[(D(k)/D2).min() for k in range(3,400)]
print("k>=3: sup D_k/D_2 =",max(r),"at k=",3+int(np.argmax(r))," inf =",min(rm))
# at k: 1 - D_k/D_2 near the end points gamma->0, pi
for k in (3,4,5,6): print(k,(D(k)/D2)[[0,1000,20000,39000,-1]])
# closed form: D_k/D_2 = C_{k-2}^{(2)}(cos gamma)/C_{k-2}^{(2)}(1) (Gegenbauer polynomials), so |D_k| < D_2 for k >= 3 and 0 < gamma < pi
from scipy.special import eval_gegenbauer as geg
print("Gegenbauer formula, k=3..60, max error:",max(np.abs(D(k)/D2-geg(k-2,2,np.cos(g))/geg(k-2,2,1.0))[200:-200].max() for k in range(3,61)))
