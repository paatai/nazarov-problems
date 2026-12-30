# Curated by Paata Ivanisvili
# Paper audit 1 of N121: h_{1,d} = c_d/2. Random concave functions 0 <= F <= sqrt(1-x^2) and the function F_0; (d-1)/d * int F^d / int F^(d-1) against c_d.
import numpy as np, mpmath as mp
rng=np.random.default_rng(11); x=np.linspace(-1,1,4001); cap=np.sqrt(np.maximum(0,1-x*x))
def cn(n):
    f=lambda g: mp.quad(lambda t:(t-g)*t**(n-2)*mp.sqrt(1-t*t),[mp.mpf(n+1)/n*g,1])-(mp.mpf(n+1)/n*g)**n/((n-1)*n*(n+1))
    return float(mp.findroot(f,(0.4 if n<4 else 1-1.6/n,n/(n+1)-1e-4),solver='anderson'))
def ratio(F,d): return (d-1)/d*(F**d).sum()/(F**(d-1)).sum()
def hull(px,py):
    o=np.argsort(px); px,py=px[o],py[o]; H=[]
    for p in zip(px,py):
        while len(H)>1 and (H[-1][0]-H[-2][0])*(p[1]-H[-2][1])-(H[-1][1]-H[-2][1])*(p[0]-H[-2][0])>=0: H.pop()
        H.append(p)
    H=np.array(H); return np.interp(x,H[:,0],H[:,1])
for d in (2,3,4,5,8,12):
    c=cn(d); eta=(d+1)/d*c; q=np.sqrt(1-eta**2); F0=np.where(abs(x)<=q,cap,eta*(1-abs(x))/(1-q)); best=0
    for _ in range(20000):
        k=rng.integers(1,9); px=rng.uniform(-1,1,k)*rng.random()**.5; py=np.sqrt(1-px**2)*(1 if rng.random()<.7 else rng.random(k)); 
        F=np.minimum(hull(np.r_[-1,px,1],np.r_[0,py,0]),cap); best=max(best,ratio(F,d))
    print("d=%d: c_d = %.6f, F_0 gives %.6f, best of 20000 random F: %.6f"%(d,c,ratio(F0,d),best))
