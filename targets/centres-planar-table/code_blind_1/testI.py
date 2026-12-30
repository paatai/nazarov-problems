# Curated by Paata Ivanisvili
# Random test of Theorem I: J_k(K)<=m(k), |b-o|<=k4 R, <=(k4/2)D, <=C3 w for random polygons normalised to circumcentre 0, circumradius 1.
import numpy as np, itertools
from scipy.spatial import ConvexHull
from costT import eta,q
rng=np.random.default_rng(7); k4=0.389004676940475; C3=0.237882573995777
ks=np.array([.05,.2,.389,.6,.777,.78]); mk=np.array([2*np.sqrt(1-k*k)-2*k*np.arccos(k)-2*k-2*q(k,0.) for k in ks])
def mec(P):
    # minimal enclosing circle by brute force on hull vertices
    best=None
    def ok(c,r): return (np.hypot(*(P-c).T)<=r*(1+1e-9)).all()
    for i,j in itertools.combinations(range(len(P)),2):
        c=(P[i]+P[j])/2; r=np.hypot(*(P[i]-P[j]))/2
        if (best is None or r<best[1]) and ok(c,r): best=(c,r)
    if best: return best
    for i,j,l in itertools.combinations(range(len(P)),3):
        A=2*np.array([P[j]-P[i],P[l]-P[i]]); 
        if abs(np.linalg.det(A))<1e-12: continue
        c=np.linalg.solve(A,np.array([(P[j]**2).sum()-(P[i]**2).sum(),(P[l]**2).sum()-(P[i]**2).sum()])); r=np.hypot(*(P[i]-c))
        if (best is None or r<best[1]) and ok(c,r): best=(c,r)
    return best
def Kk(k,n=9):
    e=eta(k,0.); c=e*(k-e); y=np.linspace(0,e,5); x=np.sqrt(1-e*e)+c*(np.arccosh((k-y)/c)-np.arccosh((k-e)/c)); a=np.linspace(np.arcsin(e),np.pi/2,n)
    R=np.vstack([np.column_stack([x,y]),np.column_stack([np.cos(a),np.sin(a)])]); return np.vstack([R,R*[-1,1]])
base=[Kk(k) for k in (.2,.389,.6,.777)]; worst=-9*np.ones(len(ks)); w2=w3=w4=-9
for it in range(6000):
    t=it%4
    if t==0: P=rng.normal(size=(rng.integers(3,9),2))
    elif t==1: P=base[rng.integers(4)]+rng.normal(size=(28,2))*10**rng.uniform(-4,-1)
    elif t==2:
        a=rng.uniform(0,2*np.pi,rng.integers(2,5)); P=np.vstack([np.column_stack([np.cos(a),np.sin(a)]),rng.uniform(.3,1)*np.column_stack([np.cos(b:=rng.uniform(0,np.pi,6)),np.sin(b)])])
    else: P=base[rng.integers(4)]*[1,rng.uniform(.6,1)]
    V=P[ConvexHull(P).vertices]; c,r=mec(V); V=(V-c)/r; W=np.roll(V,-1,0); l=np.hypot(*(W-V).T); L=l.sum(); b=(l[:,None]*(V+W)/2).sum(0)/L; n=np.hypot(*b)
    D=max(np.hypot(*(V[i]-V).T).max() for i in range(len(V)))
    worst=np.maximum(worst,L*(n-ks)-mk); w4=max(w4,n-k4); w2=max(w2,n-k4*D/2); w3=max(w3,n-C3*L/np.pi)
print("bodies 6000 (rotated so that b is vertical). max of J_k-m(k) for k =",ks,":",np.round(worst,6)); print("max |b-o|-k4R: %.6f, -(k4/2)D: %.6f, -C3 w: %.6f"%(w4,w2,w3))
