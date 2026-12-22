# Curated by Paata Ivanisvili
# Spot checks by the recorder for Part 6 of ../AUDIT.md and for ../../centroid-circumcentre-diameter-large-d/AUDIT.md (evidence only; no proof uses this file).
import numpy as np, math
from scipy.integrate import quad
rng=np.random.default_rng(11)
# (1) blind report: closed form of Lambda(tau;s) and H against direct quadrature of (4.2)
def Lam(t,s):
    Dm=math.sqrt(1+s*s-2*s*t); Dp=math.sqrt(1+s*s+2*s*t)
    return .25*(t*math.log((s-t+Dm)*(s+t+Dp))-math.log((s*t-1+Dm)*(1+s*t+Dp))+2*math.log(s)+(1-t)*math.log(1-t*t))
def LamQ(t,s):
    b=math.acos(t)
    def f(p):
        X=math.cos(p-b); a=s*math.cos(p)
        return 0. if X==0 or a<=abs(X) else X*math.log(a/abs(X))
    pts=sorted(x for x in (math.atan((s-t)/math.sin(b)),-math.atan((s+t)/math.sin(b)),b-math.pi/2) if -math.pi/2<x<math.pi/2)
    return .25*sum(quad(f,u,v,limit=400,epsabs=1e-12)[0] for u,v in zip([-math.pi/2]+pts,pts+[math.pi/2]))
e=max(abs(Lam(t,s)-LamQ(t,s)) for t in (-.94,-.5,-.1,.3,.8,.97) for s in (.6,1.,1.05,1.2)); print('Lambda: closed form against quadrature, largest error %.1e'%e)
# (2) both reports: (d+1)^2 G^2+2(1+dt)G <= d^2-1 for random polytopes with balanced contact points (d=2,3): exact centroids
from scipy.spatial import ConvexHull, Delaunay
def cen(P):
    T=Delaunay(P); S=P[T.simplices]; v=np.abs(np.linalg.det(S[:,1:]-S[:,:1])); return (S.mean(1)*v[:,None]).sum(0)/v.sum()
from scipy.optimize import linprog
worst=9; n=0; wM=9
def per(P):
    H=ConvexHull(P); return H.area
def V3(P):
    H=ConvexHull(P); E={}
    for f,s in enumerate(H.simplices):
        for a,b in ((0,1),(1,2),(0,2)): E.setdefault(tuple(sorted((s[a],s[b]))),[]).append(f)
    return sum(np.linalg.norm(P[a]-P[b])*math.acos(max(-1,min(1,float(H.equations[x][:3]@H.equations[y][:3]))))/(2*math.pi) for (a,b),(x,y) in E.items())
for it in range(6000):
    d=2 if it%2 else 3; k=rng.integers(2,d+2); C=rng.normal(size=(k,d)); 
    if k==2: C[1]=-C[0]+(0 if rng.random()<.5 else 0)
    C/=np.linalg.norm(C,axis=1)[:,None]
    r=linprog(np.zeros(k),A_eq=np.vstack([C.T,np.ones(k)]),b_eq=np.r_[np.zeros(d),1],bounds=[(0,None)]*k)
    if r.status!=0: continue
    c=rng.normal(size=d); c/=np.linalg.norm(c); X=c*rng.uniform(.5,1)+rng.normal(size=(rng.integers(1,12),d))*rng.uniform(.01,.6); X/=np.maximum(1,np.linalg.norm(X,axis=1))[:,None]; P=np.vstack([C,X])
    try: g=cen(P)
    except Exception: continue
    G=np.linalg.norm(g); v=g/G; w=r.x>1e-12; t=-(C[w]@v).min(); worst=min(worst,d*d-1-(d+1)**2*G*G-2*(1+d*t)*G); n+=1
    M=per(P)/4 if d==2 else V3(P)/2
    if d==3: wM=min(wM,M-2*G)      # d=3: (d+1)/(d-1)=2; the inequality M > 2G is OPEN for d=3 (information only)
print('(2.3): %d bodies, smallest slack %.4f (>= 0)'%(n,worst),'| d=3, information only: smallest M-2G = %.4f'%wM)
# (3) blind report of the diameter: constants in Lemma 2 and in the case d=5 of Theorem 1 (a)
print('Lemma 2 constant: %.2f <= 20'%(4+4*quad(lambda x:2*x*2**-x,1,200)[0]),'| d=5: %.4f < %.5f'%(3/math.sqrt(5)*quad(lambda u:(1-.4*u)*math.sqrt(u)*math.exp(-.325*u),0,1)[0],.9**5))
