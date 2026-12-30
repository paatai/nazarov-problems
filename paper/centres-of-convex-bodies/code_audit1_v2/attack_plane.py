# Curated by Paata Ivanisvili
# Paper audit 1 (N121, version 2): attempts to refute Theorems 6 and 7 in the plane by hill climbing over polygons,
# and a check of the numbers of Theorem 7. Evidence only, not a proof.
import numpy as np, math, sys
from scipy.optimize import minimize_scalar
rng=np.random.default_rng(12345)
def hull(P):
    P=sorted(map(tuple,P)); 
    def half(P):
        h=[]
        for p in P:
            while len(h)>=2 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(p[0]-h[-2][0])<=1e-15: h.pop()
            h.append(p)
        return h
    a=half(P); b=half(P[::-1]); return np.array(a[:-1]+b[:-1])
def mec(P):
    # smallest enclosing circle, brute force over pairs and triples of hull points (small n)
    n=len(P); best=None
    from itertools import combinations
    def ok(c,r): return np.all(np.hypot(P[:,0]-c[0],P[:,1]-c[1])<=r+1e-10)
    for i,j in combinations(range(n),2):
        c=(P[i]+P[j])/2; r=np.hypot(*(P[i]-P[j]))/2
        if (best is None or r<best[1]) and ok(c,r): best=(c,r)
    for i,j,k in combinations(range(n),3):
        A=2*np.array([P[j]-P[i],P[k]-P[i]]); d=np.linalg.det(A)
        if abs(d)<1e-13: continue
        b=np.array([P[j]@P[j]-P[i]@P[i],P[k]@P[k]-P[i]@P[i]]); c=np.linalg.solve(A,b); r=np.hypot(*(P[i]-c))
        if (best is None or r<best[1]) and ok(c,r): best=(c,r)
    return best
def data(P,need_o=True):
    P=P-P.mean(0); P=P/np.ptp(P,0).max()            # normalise (otherwise the scale drifts and the area is lost to rounding)
    H=hull(P); n=len(H)
    if n<3: return None
    E=np.roll(H,-1,0)-H; L=np.hypot(E[:,0],E[:,1]); an=np.arctan2(E[:,1],E[:,0])
    ext=(an-np.roll(an,1))%(2*math.pi)
    s=(ext[:,None]*H).sum(0)/(2*math.pi)
    X=np.roll(H,-1,0); cr=H[:,0]*X[:,1]-X[:,0]*H[:,1]; A=cr.sum()/2
    if A<1e-5: return None
    g=((H+X)*cr[:,None]).sum(0)/(6*A)
    D=max(np.hypot(*(H[i]-H[j])) for i in range(n) for j in range(i))
    o=mec(H) if need_o else (None,None)
    return s,g,o[0],o[1],D,L.sum()/math.pi
def climb(fun,n,it=6000,init=None):
    P=init if init is not None else rng.normal(size=(n,2)); f=fun(P); st=0.5
    for k in range(it):
        Q=P.copy(); i=rng.integers(n); Q[i]+=st*rng.normal(size=2)*np.ptp(P,0).max()
        v=fun(Q)
        if v>f: P,f=Q,v; st=min(1,st*1.3)
        else: st=max(1e-7,st*0.985)
        if st<=1e-7: st=0.05
    return f,P
def f_diam(P):
    r=data(P,False); return -1 if r is None else np.hypot(*(r[0]-r[1]))/r[4]
def f_mw(P):
    r=data(P,False); return -1 if r is None else np.hypot(*(r[0]-r[1]))/r[5]
def f_so(P):
    r=data(P,True); return -1 if r is None or r[2] is None else np.hypot(*(r[0]-r[2]))/r[5]
if __name__=="__main__":
    q=lambda a:(math.cos(a)+a/2*math.sin(a))/(2+math.pi-2*a+4*math.sin(a/2))
    r=minimize_scalar(lambda a:-q(a),bounds=(0,math.pi/2),method="bounded",options={"xatol":1e-14}); print("alpha0=%.9f kappa=%.10f q(0)=%.9f q(pi/2)=%.6f"%(r.x,-r.fun,q(0),q(math.pi/2)))
    # K_alpha0 as a fine polygon: ratio |s-o|/mean width
    a0=r.x; T=np.linspace(a0,math.pi-a0,4001); K=np.vstack([[[1,0],[-1,0]],np.c_[np.cos(T),np.sin(T)]]); H=hull(K)
    E=np.roll(H,-1,0)-H; an=np.arctan2(E[:,1],E[:,0]); ext=(an-np.roll(an,1))%(2*math.pi); s=(ext[:,None]*H).sum(0)/(2*math.pi)
    print("K_alpha0: |s|=%.9f, mean width=%.9f, ratio=%.9f"%(np.hypot(*s),np.hypot(E[:,0],E[:,1]).sum()/math.pi,np.hypot(*s)/(np.hypot(E[:,0],E[:,1]).sum()/math.pi)))
    for name,fun,bound,ns in (("|s-g|/diam  <1/6",f_diam,1/6,(3,4,5,6,8)),("|s-g|/wbar  <pi/12",f_mw,math.pi/12,(3,4,5,6,8))):
        b=max(climb(fun,n,4000)[0] for n in ns for _ in range(4)); print(name,"best %.9f bound %.9f"%(b,bound), "VIOLATION" if b>=bound else "ok")
    b=max(climb(f_so,n,2500)[0] for n in (4,5,6,7,8) for _ in range(2)); print("|s-o|/wbar <=kappa best %.9f bound %.9f"%(b,-r.fun),"VIOLATION" if b>-r.fun+1e-12 else "ok")
