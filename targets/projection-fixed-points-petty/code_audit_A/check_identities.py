# Audit A, own program: identities C2, C3, (1.2), (1.3) and P <= 8, with random polytopes; everything from facets and sections
import numpy as np, itertools
from scipy.spatial import ConvexHull, HalfspaceIntersection
rng=np.random.default_rng(20261222)
def facets(V):                      # merged facets: outer normals and areas
    h=ConvexHull(V); d={}
    for s,e in zip(h.simplices,h.equations):
        a=.5*np.linalg.norm(np.cross(V[s[1]]-V[s[0]],V[s[2]]-V[s[0]])); k=tuple(np.round(e,7)); d[k]=d.get(k,0)+a
    return np.array([k[:3] for k in d]),np.array(list(d.values())),h.volume,h.equations
def gen_Pi(V):                      # vectors b with h_{Pi K}(w) = sum |w.b|
    n,a,vol,eq=facets(V); return .5*a[:,None]*n,vol,eq
def h_zon_proj(B,x):                # area of the projection of sum[-b,b] onto x^perp (x unit), from planar geometry: sort the edges
    x=x/np.linalg.norm(x); e1=np.cross(x,[.31,.57,.76]); e1/=np.linalg.norm(e1); e2=np.cross(x,e1); P=B@np.array([e1,e2]).T
    P=P[np.linalg.norm(P,axis=1)>1e-13]; P[P[:,1]<0]*=-1; P=P[np.argsort(np.arctan2(P[:,1],P[:,0]))]
    v=np.cumsum(np.vstack([-P.sum(0),2*P]),0); v=np.vstack([v,-v[1:]]); return .5*abs(np.sum(v[:,0]*np.roll(v[:,1],-1)-v[:,1]*np.roll(v[:,0],-1)))
def section_formula(V,eq,x):        # 4 V_2( int K_x(t) dt ): sections by half-spaces, Gauss-Legendre between the heights of the vertices
    x=x/np.linalg.norm(x); e1=np.cross(x,[.31,.57,.76]); e1/=np.linalg.norm(e1); e2=np.cross(x,e1); E=np.array([e1,e2])
    th=np.linspace(0,np.pi,721)[:-1]; M=np.stack([np.cos(th),np.sin(th)]); H=np.zeros(len(th)); br=np.unique(np.round(V@x,10)); gx,gw=np.polynomial.legendre.leggauss(3)
    for a,b in zip(br[:-1],br[1:]):
        if b-a<1e-9: continue
        for g,w in zip(gx,gw):
            t=.5*(a+b)+.5*(b-a)*g; A=eq[:,:3]@E.T; c=eq[:,3]+t*(eq[:,:3]@x); ip=interior(V,x,t,E)
            Q=HalfspaceIntersection(np.c_[A,c],ip).intersections; H+=.5*(b-a)*w*(Q@M).max(0)
    h=np.r_[H,H]; d=np.pi/720; s=(h[(np.arange(1440)+1)%1440]+h[np.arange(1440)-1]-2*np.cos(d)*h)/np.sin(d)     # edge lengths of the circumscribed polygon with these normals
    return 4*.5*np.sum(h*s)
def interior(V,x,t,E):              # a point in the relative interior of the section (K symmetric: scale a vertex average on the right side)
    z=V@x; up=V[z>t]; lo=V[z<t]; p=up.mean(0); q=lo.mean(0); s=(t-q@x)/(p@x-q@x); return E@(q+s*(p-q))
print('C3: h_{Pi^2K}(x) from facets of K and of Pi K, against 4 V_2(int K_x(t)dt); K = conv(+-random points), 10 to 60 vertices')
worst=0
for k in range(40):
    n=rng.integers(5,31); W=rng.normal(size=(n,3))*np.exp(rng.normal(size=3)*.5); V=np.vstack([W,-W]); V=V[ConvexHull(V).vertices]; B,vol,eq=gen_Pi(V); x=rng.normal(size=3); x/=np.linalg.norm(x)
    a=h_zon_proj(B,x); b=section_formula(V,eq,x); worst=max(worst,abs(b/a-1))
print('   largest relative difference (720 directions):',worst)
def zonotope(A): return np.array([np.array(s)@A for s in itertools.product([-1,1],repeat=len(A))])
def four(A,x):                      # the integrals of C2 with N = sum of atoms (even functions)
    n=len(A); D=np.einsum('ia,jb,kc,abc->ijk',A,A,A,np.array([[[ (a-b)*(b-c)*(c-a)/2 for c in range(3)] for b in range(3)] for a in range(3)])); q=A@x
    Q=np.stack([np.einsum('i,jkl->ijkl',q,D),-np.einsum('j,ikl->ijkl',q,D),np.einsum('k,ijl->ijkl',q,D),-np.einsum('l,ijk->ijkl',q,D)])
    pos=(Q>1e-11).sum(0); neg=(Q<-1e-11).sum(0); m=np.where((pos==2)&(neg==2),np.abs(Q).min(0),0)
    pair=sum(np.abs(Q[0]+Q[k]) for k in(1,2,3)); return np.abs(D).sum()*4/3,8/3*pair.sum(),16/3*m.sum(),np.abs(pair-np.abs(Q).sum(0)+2*m).max(),np.abs(Q.sum(0)).max()
print('C2 for random zonotopes: volume, h_{Pi^2K}, remainder against the values from the facets')
w=np.zeros(4); mn=9; mx=0
for k in range(60):
    n=rng.integers(3,10); A=rng.normal(size=(n,3))*np.exp(rng.normal(size=(n,1))); V=zonotope(A); V=V[ConvexHull(V).vertices]; B,vol,eq=gen_Pi(V); x=rng.normal(size=3); x/=np.linalg.norm(x)
    v4,h4,r4,e13,s0=four(A,x); hK=np.abs(A@x).sum(); h2=h_zon_proj(B,x); w=np.maximum(w,[abs(v4/vol-1),abs(h4/h2-1),abs((8*vol*hK-h2-r4)/h2),e13/np.abs(A).max()**4]); mn=min(mn,h2/(vol*hK)); mx=max(mx,h2/(vol*hK))
print('   largest relative errors: volume %.1e, h %.1e, remainder %.1e, pointwise (1.3) %.1e'%tuple(w),' range of h_{Pi^2K}/(|K|h_K): %.4f %.4f'%(mn,mx))
def P(A):
    V=zonotope(A); V=V[ConvexHull(V,qhull_options='QJ').vertices] if len(A)>3 else V; B,vol,_=gen_Pi(V); n=len(B); S=0
    G=B[(B[:,0]>1e-12)|((abs(B[:,0])<=1e-12)&((B[:,1]>1e-12)|((abs(B[:,1])<=1e-12)&(B[:,2]>0))))]*2      # one of each pair
    return 4/3*np.abs(np.einsum('ia,jb,kc,abc->ijk',G,G,G,np.array([[[ (a-b)*(b-c)*(c-a)/2 for c in range(3)] for b in range(3)] for a in range(3)]))).sum()/vol**2
print('P = |Pi K|/|K|^2 for random zonotopes (Theorem A of Saroglou: = 8 for 5 segments and for prism+segment, < 8 otherwise)')
for n in (4,5,6,7,8,10): print('   %2d random segments: P from %.6f to %.6f'%((n,)+(lambda r:(min(r),max(r)))([P(rng.normal(size=(n,3))) for _ in range(25)])))
def pr(m): t=np.sort(rng.uniform(0,np.pi,m)); return np.c_[np.cos(t),np.sin(t),0*t]*rng.uniform(.3,1,(m,1))
print('   prism over a random 2m-gon + random segment, m=3,5,8:',[round(P(np.vstack([pr(m),[0,0,1.],rng.normal(size=3)])),6) for m in(3,5,8)],'; + 2 random segments:',[round(P(np.vstack([pr(m),[0,0,1.],rng.normal(size=(2,3))])),6) for m in(3,5,7)])
