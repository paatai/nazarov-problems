# (K): direct check of (P2)(a)-type growth and of (P3)(b),(c) for random polynomials Q; also of the embedding (3.2) by exact quadrature
import numpy as np, math, itertools
from scipy.integrate import quad
from scipy.special import eval_legendre
rng=np.random.default_rng(5)
m=2
def frame(c):
    q,_=np.linalg.qr(np.column_stack([c,rng.normal(size=(m+1,m))])); q=q*np.sign(q[:,0]@c); return q[:,1:]
worstb=-9; worstc=-1e300; ratio=-1e300
for it in range(3000):
    n=int(10**rng.uniform(4,6.5)); r=10**rng.uniform(0,0.25); rp=10**rng.uniform(0,0.25)
    if 240*(r+rp)>math.sqrt(n)*math.pi/2: continue
    g=min(int(3*r*r),8)
    idx=[(i,j) for i in range(g+1) for j in range(g+1-i)]
    co=np.array([(rng.normal()+1j*rng.normal())/math.sqrt(math.factorial(i)*math.factorial(j)) for i,j in idx])
    def Q(s): return sum(a*s[0]**i*s[1]**j for a,(i,j) in zip(co,idx))
    sup=0
    for _ in range(200):
        s=rng.normal(size=2)+1j*rng.normal(size=2); s*=r/np.linalg.norm(s); sup=max(sup,abs(Q(s)))
    nrm=math.sqrt(sum(abs(a)**2*math.factorial(i)*math.factorial(j)/np.prod([1-k/n for k in range(i+j)]) for a,(i,j) in zip(co,idx)))
    worstb=max(worstb,math.log(nrm/sup)/r**2)
    c=np.array([1.,0,0]); D=rng.uniform(240*(r+rp),math.sqrt(n)*math.pi/2)
    e=rng.normal(size=3); e-=e@c*c; e/=np.linalg.norm(e); cp=np.cos(D/math.sqrt(n))*c+np.sin(D/math.sqrt(n))*e
    if rng.random()<.5: cp=-cp
    O=frame(cp); Oc=frame(c)
    s=rng.normal(size=2)+1j*rng.normal(size=2); s*=12*rp*rng.random()/np.linalg.norm(s)
    z=(cp+O@s/math.sqrt(n))/np.sqrt(1+np.sum(s*s)/n)
    cz=c@z; Phi=math.sqrt(n)*(Oc.T@z)/cz
    val=n*math.log(abs(cz))+math.log(abs(Q(Phi)))-math.log(sup)      # log |W[Q](chi_c'(s))| / |Q|_r
    worstc=max(worstc,val-(7*24**2*rp**2-D*D/50)); ratio=max(ratio,val/(D*D))
print('max log(||W||/|Q|_r)/r^2 (bounded):',worstb,'  max of log|W|-(7*24^2 r\'^2-D^2/50) (<=0):',worstc,' max log|W|/D^2 (bound of the text: about -1/50):',ratio)
# embedding constant: quadratic form is O(3)-invariant; on H_n restricted to degree-j harmonics, eigenvalue ratio
def emb(n):
    # h=(z.e)^n-type test is not enough; use invariance: int |h|^2 dmu1 = sum_j |h_j|^2 int P_j(1+2b^2) e^{-15 n b^2} n^2 2 pi b db, |h|_H^2=sum |h_j|^2/s_j
    # (x.y)^n=sum_j s_j (2j+1)/(4pi) P_j(x.y)
    x,w=np.polynomial.legendre.leggauss(n+5)
    best=0
    for j in range(n%2,n+1,2):
        s=2*np.pi*np.sum(w*x**n*eval_legendre(j,x))
        I=quad(lambda b: eval_legendre(j,1+2*b*b)*math.exp(-15*n*b*b)*n*n*2*math.pi*b,0,6/math.sqrt(n))[0]
        best=max(best,s*I)
    return best
print('norm^2 of the embedding (3.2), m=2:',[round(emb(n),4) for n in (1,2,5,10,20,40,80)])
