# Numerical attack on Theorem B and on every intermediate step (constructor_A.md).  Sections of polytopes are computed exactly, integrals over S^2 by product quadrature.
import numpy as np, sys
from scipy.spatial import ConvexHull
def sphere(nz,nf):
    z,wz=np.polynomial.legendre.leggauss(nz); k=z>0; z,wz=z[k],wz[k]; f=(np.arange(nf)+.5)*2*np.pi/nf
    Z,F=np.meshgrid(z,f,indexing='ij'); s=np.sqrt(1-Z**2); w=np.repeat(wz[:,None],nf,1)/nf
    return np.stack([s*np.cos(F),s*np.sin(F),Z],-1).reshape(-1,3),w.ravel()      # weights: mean over S^2 of even functions
U,WU=sphere(96,192); X,WX=sphere(200,400)
def hull(V):
    V=np.vstack([V,-V]); H=ConvexHull(V); return V,H
def isotropic(V):
    for _ in range(2):
        P,H=hull(V); a,b,c=(P[H.simplices[:,i]] for i in range(3)); v=np.abs(np.einsum('ij,ij->i',a,np.cross(b,c)))/6; s=a+b+c
        M=np.einsum('i,ij,ik->jk',v/20,s,s)+sum(np.einsum('i,ij,ik->jk',v/20,q,q) for q in (a,b,c)); e,Q=np.linalg.eigh(M); T=Q@np.diag(e**-.5)@Q.T; V=V@T
    return V
def area(P,T,u):           # exact area of K cap u^perp: sum over the triangles of the boundary, apex at 0
    out=np.empty(len(u))
    for i0 in range(0,len(u),2048):
        d=u[i0:i0+2048]@P.T; al,be,ga=(d[:,T[:,i]] for i in range(3)); tot=np.zeros(d.shape[0])
        for x,y,z,i,j,k in ((al,be,ga,0,1,2),(be,ga,al,1,2,0),(ga,al,be,2,0,1)):     # vertex i alone on its side
            m=(x>0)!=(y>0); m&=(x>0)!=(z>0); q,f=np.nonzero(m); A,B,C=P[T[f,i]],P[T[f,j]],P[T[f,k]]; xx,yy,zz=x[q,f],y[q,f],z[q,f]
            p1=A+(xx/(xx-yy))[:,None]*(B-A); p2=A+(xx/(xx-zz))[:,None]*(C-A); np.add.at(tot,q,np.abs(np.einsum('ij,ij->i',np.cross(p1,p2),u[i0:i0+2048][q]))/2)
        out[i0:i0+2048]=tot
    return out
def LJ(V):
    P,H=hull(V); A=area(P,H.simplices,U); c=(WU@A/np.pi)**-.5; A=A*c**2; S=H.area*c**2; vol=H.volume*c**3
    L=np.log(S/4/np.pi)-2/3*np.log(vol/(4*np.pi/3)); J=np.log(WU@(A/np.pi)**4)-4/3*np.log(WU@(A/np.pi)**3); return L,J,P*c,H,A,S,vol,c
def full(name,V,verbose=True):
    V=isotropic(V); L,J,P,H,A,S,vol,c=LJ(V); N=H.equations[:,:3]; h=-H.equations[:,3]*c; N,ix=np.unique(np.round(N,9),axis=0,return_index=True); h=h[ix]
    rho=np.empty(len(X)); hn=np.empty(len(X))
    for i in range(0,len(X),4096):
        q=X[i:i+4096]@(N/h[:,None]).T; j=q.argmax(1); rho[i:i+4096]=1/q[np.arange(len(j)),j]; hn[i:i+4096]=h[j]
    E=lambda f: WX@f; lam=(E(rho**5)/E(rho**3)); r=np.sqrt(.6*lam); e=E((rho-1)**2); sec=rho/hn; D=E(rho**2*(sec-1)); t=A/np.pi-1; T2=WU@t**2
    gr=E(r/(r+rho)*rho**2*(sec**2-1)); om=2*np.sqrt(r*(r+rho)); var=E(om**2)-E(om)**2
    def deg2(f): M=np.einsum('i,i,ij,ik->jk',WX,f,X,X); M=M-np.eye(3)*np.trace(M)/3; return 7.5*np.sum(M*M)     # ||f_2||^2
    SS=2*np.sqrt(r)/(np.sqrt(r+rho)+np.sqrt(r+1)); PP=1+rho+rho**2+rho**3+rho**4; d=20*SS**2-.36-14*(SS-PP/24)**2; k=2/3*(rho+.5)+3.28*(9/64*(rho+1)**2+7/64*(rho+1-PP/6)**2)
    x2=(rho-1)**2; Rmax=np.linalg.norm(P,axis=1).max(); vb=S/4/np.pi
    ck={'E rho^2=1':abs(E(rho**2)-1)<2e-4,'V=E rho^2 sec':abs(E(rho**2*sec)/vb-1)<2e-3,'(rho^5)_2=0':deg2(rho**5)<1e-6,'r<=h':h.min()>=r-1e-4,'rho<=(2lam)^.5':Rmax<=np.sqrt(2*lam)+1e-4,'lam':1<=lam+1e-6<=1.4571,'e':e<=.0854,
        't':t.min()>=-.3915 and t.max()<=2**.5-1,'Et^2':T2<=.063,'(4.2)':D>=gr-1e-9,'(4.3)':gr>=20*var-14*deg2(om)-2e-5,'Lemma 3':D>=E(x2*d)-1e-9,'Lemma 4':J<=3.28*T2+1e-9,'Lemma 5':2/3*np.log(E(rho**3))+J<=E(x2*k)+1e-9,'Thm B':L>=J-1e-7,'end':E(x2*(.78*d-k))>=.29*e-1e-12}
    bad=[n for n in ck if not ck[n]]
    if verbose: print(f'{name:34s} L={L:.5f} J={J:.6f} L/J={L/J if J>1e-7 else float("nan"):7.2f} quotient={np.exp(3*(L-J)):.4f} lam={lam:.4f} r/minh={r/h.min():.4f} max rho/bound={Rmax/np.sqrt(2*lam):.4f} e={e:.4f} Et2={T2:.5f}','ALL STEPS HOLD' if not bad else 'FAILS: '+str(bad),flush=True)
    return L/J,bad,L,J
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1); g=(1+5**.5)/2; from itertools import product
    cube=np.array([v for v in product((-1,1),repeat=3) if v[0]>0],float); ngon=lambda m: np.array([[np.cos(2*np.pi*j/m),np.sin(2*np.pi*j/m)] for j in range(m)])
    pris=lambda m,a: np.hstack([ngon(m),a*np.ones((m,1))]); bip=lambda m,a: np.vstack([np.hstack([ngon(m),np.zeros((m,1))]),[[0,0,a]]])
    ico=np.array([[0,1,g],[0,1,-g],[1,g,0],[1,-g,0],[g,0,1],[-g,0,1]]); dod=np.vstack([cube,[[0,1/g,g],[0,1/g,-g],[1/g,g,0],[1/g,-g,0],[g,0,1/g],[-g,0,1/g]]])
    cub=np.array([[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]],float)
    zon=lambda G: np.array([np.array(s)@G for s in product((-1,1),repeat=len(G)) if s[0]>0])
    fib=lambda n: np.array([[np.sqrt(1-z*z)*np.cos(f),np.sqrt(1-z*z)*np.sin(f),z] for z,f in (((i+.5)/n,np.pi*(3-5**.5)*i) for i in range(n))])
    L=[('cube',cube),('box 1 x 1 x 50',cube*[1,1,50]),('box 1 x 40 x 50',cube*[1,40,50]),('octahedron',np.eye(3)),('long octahedron 1:1:100',np.diag([1,1,100.])),('icosahedron',ico),('dodecahedron',dod),('cuboctahedron',cub),
       ('rhombic dodecahedron',zon(np.array([[1,1,1],[1,1,-1],[1,-1,1],[-1,1,1.]]))),('hexagonal prism',pris(6,1)),('hexagonal bipyramid',bip(6,1)),('cylinder (200-gon), long',pris(200,30)),('cylinder (200-gon), flat',pris(200,.02)),('double cone (200-gon), long',bip(200,30)),('double cone (200-gon), flat',bip(200,.02)),
       ('ellipsoid 1:1:30 (3000 points)',fib(1500)*[1,1,30]),('ellipsoid 1:20:30 (3000 points)',fib(1500)*[1,20,30]),('cube cut to near octahedron',np.vstack([cube*.55,np.eye(3)*1.0]))]
    Y4=lambda x: x[:,0]**4+x[:,1]**4+x[:,2]**4-.6; w=fib(4000)
    for eps in (.03,-.03,.06,-.06): L.append((f'1+{eps}*cubic harmonic of degree 4',w*(1+eps*Y4(w))[:,None]))
    res=[full(n,v) for n,v in L]; print('fixed bodies: smallest L/J (non-balls):',min(q[0] for q in res if q[3]>1e-5),'violations:',[q[1] for q in res if q[1]])
