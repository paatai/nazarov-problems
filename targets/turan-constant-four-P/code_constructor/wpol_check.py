# Curated by Paata Ivanisvili
# Check of the determinant inequality for k-dimensional spaces of polynomials at COMPLEX points:
# |det(f_i(x_l))| prod_{j<k} j! <= |kappa| |Delta(x)| prod_s max_l |x_l - tau_s|,  Wr(f_1..f_k) = kappa prod (z - tau_s)
import numpy as np, math
from numpy.polynomial import polynomial as P
rng=np.random.default_rng(5)
def wr(fs):
    k=len(fs)
    rows=[[P.polyder(f,j) if j>0 else f for f in fs] for j in range(k)]
    def det(M):
        if len(M)==1: return M[0][0]
        s=np.array([0j])
        for c in range(len(M)):
            minor=[r[:c]+r[c+1:] for r in M[1:]]
            t=P.polymul(M[0][c],det(minor)); s=P.polyadd(s,t if c%2==0 else -t)
        return s
    return det(rows)
def trim(p,eps=1e-11):
    p=np.array(p,dtype=complex); m=np.max(abs(p))
    while len(p)>1 and abs(p[-1])<eps*m: p=p[:-1]
    return p
worst={}
for it in range(60000):
    k=rng.integers(2,5); typ=rng.integers(0,3)
    if typ==0:   # generic polynomials of different degrees
        degs=np.sort(rng.choice(np.arange(0,7),k,replace=False)); fs=[rng.normal(size=d+1)+1j*rng.normal(size=d+1) for d in degs]
    else:        # blocks w^{a_j} P_j
        a=0; fs=[]
        for j in range(k):
            a+=rng.integers(0,3) if j else 0; n=rng.integers(1,4)
            fs.append(np.concatenate([np.zeros(a),rng.normal(size=n)+1j*rng.normal(size=n)])); a+=n
    w=trim(wr(fs)); kap=w[-1]; ts=P.polyroots(w) if len(w)>1 else np.array([])
    if typ==2: x=np.exp(1j*rng.uniform(0,2*np.pi,k))
    else: x=(rng.normal(size=k)+1j*rng.normal(size=k))*rng.choice([.3,1,3])
    if rng.random()<.5: x=x[0]+(x-x[0])*np.concatenate([[1],np.where(rng.random(k-1)<.5,.05,1)])
    M=np.array([[P.polyval(z,f) for z in x] for f in fs]); D=abs(np.linalg.det(M))
    V=np.prod([abs(x[i]-x[j]) for i in range(k) for j in range(i)])
    f=math.prod(math.factorial(j) for j in range(k))
    up=abs(kap)*V/f*np.prod([max(abs(x-t)) for t in ts]) if len(ts) else abs(kap)*V/f
    if V<1e-9: continue
    r=D/up; key=(int(k),int(typ)); worst[key]=max(worst.get(key,0),r)
print(worst)
