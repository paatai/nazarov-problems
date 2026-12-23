# Theorem 5: len(Z(f)) <= (2 pi/t)(log P_n(cosh 2t)/2 + log q(f)) for random f and for special f (evidence only); Theorem 1 length bounds; leydold bound table
import numpy as np, math
from scipy.special import sph_harm_y as Y, eval_legendre
rng=np.random.default_rng(5)
def lenZ(F,th,ph):                      # length of the zero set of a function given on a grid, marching squares on the sphere
    tot=0.0
    X=lambda t,p: np.stack([np.sin(t)*np.cos(p),np.sin(t)*np.sin(p),np.cos(t)],-1)
    T,P=np.meshgrid(th,ph,indexing='ij'); pts=X(T,P)
    for a,b,c in (((0,0),(1,0),(0,1)),((1,1),(1,0),(0,1))):
        g=[F[i:F.shape[0]-1+i,j:F.shape[1]-1+j] for i,j in (a,b,c)]; q=[pts[i:F.shape[0]-1+i,j:F.shape[1]-1+j] for i,j in (a,b,c)]
        cr=[]
        for u,v in ((0,1),(1,2),(2,0)):
            s=g[u]*g[v]<0; w=np.where(s,g[u]/(g[u]-g[v]+(~s)),0)[...,None]; cr.append((s,q[u]*(1-w)+q[v]*w))
        for u,v in ((0,1),(1,2),(2,0)):
            s=cr[u][0]&cr[v][0]; tot+=np.linalg.norm(cr[u][1]-cr[v][1],axis=-1)[s].sum()
    return tot
th=np.linspace(1e-6,math.pi-1e-6,1001); ph=np.linspace(0,2*math.pi,2001); T,P=np.meshgrid(th,ph,indexing='ij'); W=np.sin(T); W/=W[:,:-1].sum()
for n in (4,9,16,25):
    for kind in ('random','zonal','sectoral'):
        if kind=='random':
            F=np.zeros_like(T)
            for m in range(0,n+1):
                y=Y(n,m,T,P); F+=(rng.normal()*y.real+(rng.normal()*y.imag if m else 0))*(math.sqrt(2) if m else 1)
        elif kind=='zonal': F=eval_legendre(n,np.cos(T))
        else: F=np.sin(T)**n*np.cos(n*P+.1)
        L=lenZ(F,th,ph); q=0.5*math.log((F**2*W)[:,:-1].sum())-(np.log(np.abs(F)+1e-300)*W)[:,:-1].sum()
        Pn=lambda x: math.log(eval_legendre(n,x)) if n<30 else None
        B=min(2*math.pi/t*(0.5*Pn(math.cosh(2*t))+q) for t in np.linspace(0.02,3,300)/ (n/4))
        print(n,kind,'len/(2 pi n)=%.4f'%(L/(2*math.pi*n)),'log q=%.4f'%q,'bound (1.3)/(2 pi n)=%.4f'%(B/(2*math.pi*n)),'OK' if L<=B*(1+1e-3) and L<=2*math.pi*n*(1+1e-3) else 'VIOLATION')
print([(n,(n-1)*(n-3)+4,n*(n+2)//2 if n%2==0 else (n+1)**2//2) for n in range(2,11)])
