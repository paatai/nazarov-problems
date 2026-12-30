# Curated by Paata Ivanisvili
# Is there a determinant inequality for spaces of quasi-polynomials w^{alpha_j} P_j(w), w = e^{ix}, alpha_j REAL (not integers)?
#  |det f_i(x_l)| <= prod_{i<j}|2 sin((x_i-x_j)/2)| / prod j! * |kappa| prod_s max_l |w_l - tau_s|   (Wr in x = kappa * w^{..} prod(w-tau_s))
import numpy as np, math
from numpy.polynomial import polynomial as P
rng=np.random.default_rng(7)
def deriv(a,p,j):   # (d/dx)^j of w^a p(w): coefficients multiplied by (i(a+m))^j
    m=np.arange(len(p)); return p*(1j*(a+m))**j
def det(M):
    if len(M)==1: return M[0][0]
    s=np.array([0j])
    for c in range(len(M)):
        t=P.polymul(M[0][c],det([r[:c]+r[c+1:] for r in M[1:]])); s=P.polyadd(s,t if c%2==0 else -t)
    return s
def trim(p,eps=1e-11):
    m=np.max(abs(p))
    while len(p)>1 and abs(p[-1])<eps*m: p=p[:-1]
    return p
def run(nit,window,integer=False,fine=False):
    worst={}
    for it in range(nit):
        k=int(rng.integers(2,4)); al=rng.uniform(-3,3,k)
        if integer: al=np.round(al)+0.0
        if len(set(np.round(al,6)))<k: continue
        ps=[]
        for j in range(k):
            n=rng.integers(1,4); ps.append(rng.normal(size=n)+1j*rng.normal(size=n))
        # avoid overlapping integer supports in integer case: fine
        w=trim(det([[deriv(al[j],ps[j],i) for j in range(k)] for i in range(k)]))
        kap=w[-1]; ts=P.polyroots(w) if len(w)>1 else np.array([])
        if window=="one": x=rng.uniform(0,2*np.pi,k)
        elif window=="half": x=rng.uniform(0,np.pi,k)
        elif window=="near": x=rng.uniform(0,.3,k); x[-1]=rng.uniform(0,2*np.pi)
        else: x=rng.uniform(0,10*np.pi,k)
        M=np.array([[np.exp(1j*al[j]*z)*P.polyval(np.exp(1j*z),ps[j]) for z in x] for j in range(k)]); D=abs(np.linalg.det(M))
        V=np.prod([2*abs(np.sin((x[i]-x[j])/2)) for i in range(k) for j in range(i)])
        if V<1e-7: continue
        f=math.prod(math.factorial(j) for j in range(k)); wl=np.exp(1j*x)
        up=abs(kap)*V/f*(np.prod([max(abs(wl-t)) for t in ts]) if len(ts) else 1)
        r=D/up
        if r>worst.get(k,(0,))[0]: worst[k]=(r,np.round(al,3),np.round(x,3),len(ts))
    return worst
for w in ("near","half","one","far"):
    print("real exponents",w,run(20000,w)); 
print("integer exponents, far",run(10000,"far",integer=True))
