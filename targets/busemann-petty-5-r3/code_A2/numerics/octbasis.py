# Curated by Paata Ivanisvili
# icosahedral invariant harmonics with gradients and Hessians on the fundamental triangle
import numpy as np
from numpy.polynomial.legendre import leggauss, legval, legder
g=(1+5**.5)/2
def norm(v): v=np.array(v,float); return v/np.linalg.norm(v)
V4=[norm(v) for v in [(0,0,1),(1,0,0),(0,1,0)]]
V5=[norm(v) for v in [(0,1,g),(0,-1,g),(1,g,0),(-1,g,0),(g,0,1),(g,0,-1)]]
V3=[norm(v) for v in [(1,1,1),(1,1,-1),(1,-1,1),(-1,1,1),(0,g,1/g),(0,g,-1/g),(g,1/g,0),(g,-1/g,0),(1/g,0,g),(-1/g,0,g)]]
def group():
    G=[]
    import itertools
    for p in itertools.permutations(range(3)):
        for sg in itertools.product((1,-1),repeat=3):
            M=np.zeros((3,3))
            for i in range(3): M[i,p[i]]=sg[i]
            if np.linalg.det(M)>0: G.append(M)
    return G
G=group(); assert len(G)==24
p5=norm((0,0,1.));p3=norm((1.,1,1));p2=norm((1.,0,1))   # p5 = 4-fold axis here
def orbit_axes(q):
    o=[]
    for a in G:
        v=a@q
        if not any(min(np.abs(v-w).max(),np.abs(v+w).max())<1e-8 for w in o): o.append(v)
    return np.array(o)
def tri_grid(n):
    x,w=leggauss(n);x=(x+1)/2;w=w/2
    P=[];W=[]
    d=abs(np.linalg.det(np.array([p5,p3,p2])))
    for i in range(n):
        for j in range(n):
            a=x[i];b=x[j]*(1-a)     # Duffy
            y=(1-a-b)*p2+a*p5+b*p3
            r=np.linalg.norm(y)
            P.append(y/r);W.append(w[i]*w[j]*(1-a)*d/r**3)
    P=np.array(P);W=np.array(W);return P,W/W.sum()
def ninv(k):
    # number of invariants of even degree k: generating function 1/((1-t^6)(1-t^10)) for full group
    return sum(1 for a in range(0,k//4+1) for b in range(0,k//6+1) if 4*a+6*b==k)
def frames(P):
    E1=np.cross(P,np.where(np.abs(P[:,[2]])<.9,np.array([[0,0,1.]]),np.array([[1.,0,0]])));E1/=np.linalg.norm(E1,axis=1)[:,None]
    E2=np.cross(P,E1);return E1,E2
def zon(k,q,P,E1,E2):
    c=np.zeros(k+1);c[k]=1
    d1=legder(c);d2=legder(d1)
    O=orbit_axes(q)
    f=0;g1=0;g2=0;h11=0;h12=0;h22=0
    for v in O:
        t=P@v;a=E1@v if False else (E1*v).sum(1);b=(E2*v).sum(1)
        p0=legval(t,c);p1=legval(t,d1);p2_=legval(t,d2)
        f=f+p0;g1=g1+p1*a;g2=g2+p1*b
        h11=h11+p2_*a*a-t*p1;h12=h12+p2_*a*b;h22=h22+p2_*b*b-t*p1
    return np.array([f,g1,g2,h11,h12,h22])/len(O)
def basis(Kmax,P,W,pts=None,extra=None):
    """returns list of (k, arrays[6,N]) orthonormal in L2(W) ; extra: further points where the same functions are evaluated"""
    E1,E2=frames(P)
    if extra is not None: X1,X2=frames(extra)
    rng=np.random.default_rng(1)
    out=[];oute=[];ks=[]
    for k in range(4,Kmax+1,2):
        m=ninv(k)
        if m==0: continue
        qs=[p5,p3,p2]+[norm(.2*p5+rng.random()*p3+rng.random()*p2) for _ in range(m+2)]
        got=[];gote=[]
        for q in qs:
            if len(got)==m: break
            a=zon(k,q,P,E1,E2); b=zon(k,q,extra,X1,X2) if extra is not None else None
            n0=np.sqrt((W*a[0]**2).sum())
            for _ in range(2):
                for x,y in zip(got,gote):
                    s=(W*x[0]*a[0]).sum(); a=a-s*x
                    if b is not None: b=b-s*y
            n1=np.sqrt((W*a[0]**2).sum())
            if n1<1e-3*n0 or n1<1e-6: continue
            got.append(a/n1);gote.append(b/n1 if b is not None else 0)
        assert len(got)==m,(k,m,len(got))
        for x,y in zip(got,gote): ks.append(k);out.append(x);oute.append(y)
    return np.array(ks),np.array(out),(np.array(oute) if extra is not None else None)
def mk(k):
    c=np.zeros(k+1);c[k]=1;return 2*legval(0.,c)
if __name__=='__main__':
    P,W=tri_grid(40)
    ks,B,Be=basis(40,P,W,extra=np.array([p5,p3,p2]))
    print(ks)
    for k,b,be in zip(ks,B,Be):
        D=(W*(b[1]**2+b[2]**2)).sum()
        print(k,'mk %.4f'%mk(k),'D/k(k+1)=%.6f'%(D/k/(k+1)),'lap err %.1e'%np.abs(b[3]+b[5]+k*(k+1)*b[0]).max(),'values at p5,p3,p2',np.round(be[0],3))
    Gm=(B[:,0]*W)@B[:,0].T; print('orth err',np.abs(Gm-np.eye(len(ks))).max())
