# Numerical sanity checks for constructor_A.md (evidence only).  K = int [-v,v] dN(v), zonotopes with random generators.
import numpy as np, itertools
rng=np.random.default_rng(1)
def hull_area(P):   # area of the planar zonotope sum [-p,p]
    return 2*sum(abs(a[0]*b[1]-a[1]*b[0]) for a in P for b in P)
def basis(x):
    x=x/np.linalg.norm(x); a=np.cross(x,[.3,.5,.8]); a/=np.linalg.norm(a); return np.array([a,np.cross(x,a)])
V=rng.normal(size=(6,3)); n=len(V)
hK=lambda x: np.abs(V@x).sum(); vol=4/3*sum(abs(np.linalg.det(np.array(t))) for t in itertools.product(V,repeat=3))
W=np.array([2*np.cross(a,b) for a in V for b in V]); hPi=lambda w: np.abs(W@w).sum()
x=rng.normal(size=3); x/=np.linalg.norm(x)
print('(1) h_{Pi K}(x) = area of K|x^perp:', hPi(x), hull_area(V@basis(x).T))
hPi2=lambda x: 2*sum(abs(np.dot(x,np.cross(a,b))) for a in W for b in W)
q4=0; q1=0; m=0; pair=0
for i,j,k,l in itertools.product(range(n),repeat=4):
    d=lambda a,b,c: np.dot(V[a],np.cross(V[b],V[c])); lam=[d(j,k,l),-d(i,k,l),d(i,j,l),-d(i,j,k)]; q=[lam[r]*(V[s]@x) for r,s in enumerate((i,j,k,l))]
    s=sum(abs(q[0]+q[r]) for r in (1,2,3)); t=sum(map(abs,q)); mm=min(map(abs,q)) if sorted(np.sign(np.round(q,12)))==[-1,-1,1,1] else 0
    q4+=s; q1+=t; m+=mm; pair=max(pair,abs(s-(t-2*mm)))
print('(2) h_{Pi^2K}=(8/3) sum over pairings:', hPi2(x), 8/3*q4, ' (3) sum|q_i| = 3|K|h_K:', q1, 3*vol*hK(x), ' (4) Hlawka identity, max error', pair)
print('(5) 8|K|h_K - h_{Pi^2K} = (16/3) int m:', 8*vol*hK(x)-hPi2(x), 16/3*m)
h=hK(x); T=np.linspace(-h,h,4001)[1:-1]     # (6) lower formula: 4 V_2(int K_x(t)dt), checked for the ellipsoid-free case of a box and by support functions of sections (LP by projection onto planes)
B=basis(x); val=[]
th=np.linspace(0,np.pi,181)[:-1]; wid=np.array([hull_area((V@np.array([x,np.cos(t)*B[0]+np.sin(t)*B[1]]).T))/2 for t in th])  # h of int K_x(t)dt in direction t = half the area of K|m^perp
tt=np.concatenate([th,th+np.pi]); w2=np.concatenate([wid,wid]); d=tt[1]-tt[0]; dw=(np.roll(w2,-1)-np.roll(w2,1))/(2*np.sin(d)); print('(6) 4 V_2(int sections) ~', 4*0.5*np.sum(w2**2-dw**2)*d, ' vs ', hPi2(x))
def cr(a,b): return a[...,0]*b[...,1]-a[...,1]*b[...,0]
def rho(w,U,p):
    H=lambda z: sum(pi*np.abs(cr(z,u)) for pi,u in zip(p,U)); Z=sum(p[i]*p[j]*abs(cr(U[i],U[j])) for i in range(len(U)) for j in range(len(U))); G=0
    for i in range(len(U)):
        for j in range(len(U)):
            A=abs(cr(U[i],U[j])); G+=p[i]*p[j]*(min(abs(w[2])*A,abs(cr(w[:2],U[j]))*H(U[i]))+min(abs(w[2])*A,abs(cr(w[:2],U[i]))*H(U[j])))
    return G/Z/min(abs(w[2]),H(w[:2]))
def dirs(a): return np.array([[np.cos(t),np.sin(t)] for t in a])
for name,U,p in (('parallelogram',dirs([0,1.1]),[1,.7]),('hexagon',dirs([0,np.pi/3,2*np.pi/3]),[1,1,1]),('irregular hexagon',dirs([0,.5,2]),[1,.2,1]),('24-gon',dirs(np.arange(12)*np.pi/12),[1]*12)):
    r=[]
    for _ in range(20000):
        v=rng.normal(size=3)*np.exp(rng.uniform(-6,6,1)*np.array([1,1,0])); r.append(rho(v,U,p))
    print('(7) min over w of G_0(w)/(Z Phi(w)), %s: %.4f'%(name,min(r)))
def mix(L,U,p,steps):
    H=lambda z: sum(pi*np.abs(z@u) for pi,u in zip(p,U)); Wt=np.array([[p[i]*p[j]*abs(cr(U[i],U[j])) for j in range(len(U))] for i in range(len(U))]).ravel(); Wt/=Wt.sum(); out=[]
    for _ in range(steps):
        L=L-L.mean(0); out.append(H(L).mean()); M=len(L); c=rng.choice(len(Wt),M,p=Wt); i,j=c//len(U),c%len(U); a=(L[rng.integers(0,M,M)]*U[i]).sum(1); b=(L[rng.integers(0,M,M)]*U[j]).sum(1)
        D=cr(U[i],U[j]); L=np.stack([(a*U[j][:,1]-b*U[i][:,1])/D,(-a*U[j][:,0]+b*U[i][:,0])/D],1)
    return np.array(out)/out[0]
L0=rng.choice([-1,1],(400000,1))*np.array([[1.,.4]])
for name,U,p in (('parallelogram',dirs([0,1.1]),[1,.7]),('hexagon',dirs([0,np.pi/3,2*np.pi/3]),[1,1,1]),('irregular hexagon',dirs([0,.5,2]),[1,.2,1])): print('(8) first moment under the mixing map, %s:'%name, np.round(mix(L0,U,p,7),3))
