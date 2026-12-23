# Every inequality in the proof of Theorem 2 on the sheet N113, tested on bodies in isotropic position with mean of rho = 1 (floating point; evidence only).
import sys, numpy as np
from itertools import product
sys.path.insert(0,'../code_audit_A'); import bodies as B
B.U,B.WU=B.sphere(64,128); X,W=B.sphere(140,280); U,WU=B.U,B.WU; Q=(10/3)**.5; rng=np.random.default_rng(4)
def deg2(f): M=np.einsum('i,i,ij,ik->jk',W,f,X,X); M-=np.eye(3)*np.trace(M)/3; return 7.5*np.sum(M*M)
def test(name,V,show=True):
    V=B.isotropic(V); P,H=B.hull(V); N=H.equations[:,:3]; h=-H.equations[:,3]; N,ix=np.unique(np.round(N,9),axis=0,return_index=True); h=h[ix]
    rho=np.empty(len(X)); hn=np.empty(len(X))
    for i in range(0,len(X),4096): q=X[i:i+4096]@(N/h[:,None]).T; j=q.argmax(1); rho[i:i+4096]=1/q[np.arange(len(j)),j]; hn[i:i+4096]=h[j]
    c=1/(W@rho); rho*=c; hn*=c; A=B.area(P,H.simplices,U)*c*c; S=H.area*c*c; vol=H.volume*c**3; a=A/np.pi; s=S/4/np.pi; v=vol/(4*np.pi/3); E=lambda f:W@f; EU=lambda f:WU@f
    xi=rho-1; eta=E(xi**2); q=1+rho+rho**2+rho**3+rho**4; E1=E(xi**2*(1-q/18)**2); E2=E(xi**2*(1+rho-q/6)**2); mu=EU(a); sec=rho/hn; tan2=sec**2-1; Xx=8*eta-4.9*E1; Z=45/32*E((rho**2-1)**2)+35/32*E2; Y=E(rho**3)-1
    psi=20-2*rho-14.7*(1-q/18)**2-45/32*(1+rho)**2-35/32*(1+rho-q/6)**2; quo=s**3*EU(a**3)**4/(v**2*EU(a**4)**3); R=np.linalg.norm(P,axis=1).max()*c; r=h.min()*c; tol=2e-5
    ck={'R<=Qr':R<=Q*r*(1+1e-6),'1/Q<=rho<=Q':rho.min()>=1/Q-1e-6 and R<=Q+1e-6,'|a/mu-1|<=sqrt2-1':abs(a/mu-1).max()<=2**.5-1+1e-6,'P2 rho^5=0':deg2(rho**5)<1e-6,'||P2 rho||^2<=E1':deg2(rho)<=E1+tol,'||P2 rho^2||^2<=E2':deg2(rho**2)<=E2+tol,
        's=mean rho^2 sec':abs(E(rho**2*sec)/s-1)<3e-3,'sec>=1+(7/20)tan^2':(sec>=1+.35*tan2-1e-9).all(),'gradient':E(rho**2*tan2)>=20*eta-14*deg2(rho)-3e-4,'(b) s>=1+X':s>=1+Xx-tol,'Var a':EU((a-mu)**2)<=9/64*E((rho**2-1)**2)+7/64*E2+tol,'(c)':EU(a**4)**3<=(1+Z)*EU(a**3)**4+tol,
        '3X-2Y-Z':abs(3*Xx-2*Y-Z-E(xi**2*psi))<1e-3,'3X>=2Y+Z':3*Xx>=2*Y+Z-tol,'psi>0':psi.min()>0,'Theorem 2':quo>=1-1e-6,'stability':quo>=1+eta-1e-6}
    bad=[k for k in ck if not ck[k]]
    if show: print(f'{name:28s} quotient {quo:.4f}  1+eta {1+eta:.4f}  R/r {R/r:.4f} (<=1.8257)  |a/mu-1| {abs(a/mu-1).max():.4f}  s-1 {s-1:.4f} X {Xx:.4f} (2Y+Z)/3 {(2*Y+Z)/3:.4f}','all steps hold' if not bad else 'FAILS '+str(bad),flush=True)
    return quo,eta,bad
g=(1+5**.5)/2; cube=np.array([v for v in product((-1,1),repeat=3) if v[0]>0],float); ng=lambda m:np.array([[np.cos(2*np.pi*j/m),np.sin(2*np.pi*j/m)] for j in range(m)])
L=[('cube',cube),('octahedron',np.eye(3)),('icosahedron',np.array([[0,1,g],[0,1,-g],[1,g,0],[1,-g,0],[g,0,1],[-g,0,1]])),('cuboctahedron',np.array([[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1.]])),('hexagonal prism',np.hstack([ng(6),np.ones((6,1))])),
   ('cylinder (120-gon)',np.hstack([ng(120),np.ones((120,1))])),('double cone (120-gon)',np.vstack([np.hstack([ng(120),np.zeros((120,1))]),[[0,0,1]]])),('long box 1:1:30',cube*[1,1,30]),('flat box 1:20:30',cube*[1,20,30])]
res=[test(n,V) for n,V in L]
rnd=[]
for i in range(120):
    n=int(rng.integers(3,25)); G=rng.normal(size=(n,3)); k=i%4
    V=G/np.linalg.norm(G,axis=1)[:,None] if k==0 else G if k==1 else rng.uniform(-1,1,(n,3)) if k==2 else np.vstack([G/np.linalg.norm(G,axis=1)[:,None],np.diag(rng.uniform(1,3,3))])
    try: rnd.append(test('random',V,False))
    except Exception as e: print('skipped',type(e).__name__)
print(f'{len(rnd)} random polytopes: quotient from {min(q[0] for q in rnd):.4f} to {max(q[0] for q in rnd):.4f}; smallest (quotient-1)/eta {min((q[0]-1)/q[1] for q in rnd):.2f}; failures {[q[2] for q in rnd if q[2]]}')
print('smallest (quotient-1)/eta of the named bodies',round(min((q[0]-1)/q[1] for q in res),2))
