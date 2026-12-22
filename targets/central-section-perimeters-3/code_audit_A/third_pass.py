# Third pass, points not covered by the first numerics: (1) (9.3), the two-body identity, integrated over the sphere against b = C^{-1} w ;
# (2) the bound N[Z] <= C eps gbar through the size of Z itself; (3) Lemma 2.1 on random rough convex bodies (polytopes close to the ball).
import numpy as np, itertools, sys
import os; HERE=os.path.dirname(os.path.abspath(__file__))
rng=np.random.default_rng(5)
import types,io,contextlib
src=open(HERE+'/check_identities.py').read().split('fv,fG,fH=sph(f,X)')[0]
g={}
with contextlib.redirect_stdout(io.StringIO()): exec(src,g)
Poly,sph,X,WX,C,bC,m,wv,wH,HB,mu=[g[k] for k in ('Poly','sph','X','WX','C','bC','m','wv','wH','HB','mu')]
def rnd(eps,deg=4): return Poly({a:eps*rng.normal() for a in itertools.product(range(deg+1),repeat=3) if sum(a)<=deg and sum(a)%2==0})
for eps in (.03,.01,.003):
    f1=rnd(eps); f2=rnd(eps); v1,G1,H1=sph(f1,X); v2,G2,H2=sph(f2,X); r1=1+v1; r2=1+v2; gg=r2-r1; Gg=G2-G1; Vg=np.cross(X,Gg)
    left=(WX*(2*gg*(np.trace(wH,axis1=1,axis2=2)+2*wv)+wv*(Gg**2).sum(-1)+np.einsum('ia,iab,ib->i',Vg,wH,Vg))).sum()
    l1=np.einsum('ia,ika->ik',np.cross(X,G1),C); l2=np.einsum('ia,ika->ik',np.cross(X,G2),C); l=l2-l1; R1=r1[:,None]; R2=r2[:,None]; gk=gg[:,None]
    F1=np.sqrt(R1**2+l1**2); F2=np.sqrt(R2**2+l2**2); D=F2-F1; a=1/F1; tau=np.cross(C,X[:,None,:]); Xl1=np.einsum('ika,iab,ikb->ik',tau,H1,tau)
    Xal=Xl1*R1**2/F1**3-l1*R1*l1/F1**3
    Z=2*gk*(1-a*R1)+(1-a)*l**2-a*gk**2+a*D**2+2*gk*Xal
    right=(WX*((2*D+Z)*bC).sum(-1)*2*np.pi/m).sum(); gbar=np.abs(gg)+(Gg**2).sum(-1); e1=max(np.abs(v1).max(),np.sqrt((G1**2).sum(-1)).max(),np.abs(H1).max(),np.abs(v2).max())
    print("eps=%.3f: (9.3) left %.12f right %.12f defect %.1e;  max |Z|/(eps*gbar) = %.3f"%(eps,left,right,left-right,(np.abs(Z).max(1)/(e1*gbar)).max()))
# (3) |grad f(x)|^2 / M f(x) for symmetric polytopes: convex hull of N random points +-x_i on the sphere (rho<=1); M over caps, sampled
from scipy.spatial import ConvexHull
for N in (100,400,1600):
    P=rng.normal(size=(N,3)); P/=np.linalg.norm(P,axis=1)[:,None]; P=np.vstack([P,-P]); hull=ConvexHull(P); A=hull.equations[:,:3]/(-hull.equations[:,3:4])   # <A_j,x><=1
    Y=rng.normal(size=(60000,3)); Y/=np.linalg.norm(Y,axis=1)[:,None]; fy=np.concatenate([1/(A@Y[i:i+5000].T).max(0)-1 for i in range(0,60000,5000)])
    T=rng.normal(size=(300,3)); T/=np.linalg.norm(T,axis=1)[:,None]; worst=0
    for x in T:
        s=A@x; j=s.argmax(); rho=1/s[j]; gr=-rho**2*(A[j]-s[j]*x); c=Y@x; o=np.argsort(-c); k=np.arange(1,60001); M=(np.cumsum(np.abs(fy[o]))/k)[80:].max(); M=max(M,abs(rho-1)); worst=max(worst,(gr@gr)/M)
    print("random polytope, %d vertices: ||f||_inf = %.4f, largest |grad f|^2/(M f) at 300 points: %.2f"%(2*N,np.abs(fy).max(),worst))
