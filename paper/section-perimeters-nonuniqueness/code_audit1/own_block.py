"""The block T_omega|M_4 in spherical harmonics, from the raw definition (2.4) of omega on great circles.
No use of Lemma 4.1, of the Volterra equation or of the pole conditions. Same bodies as in own_determinant.py."""
import numpy as np, sys
from own_determinant import Profile, Solver, Dmatrix, comp, X20, W20
def legendre(z,m,L):
    """orthonormal on S^2 together with cos(m chi): array [l=m,m+2,..,L] x z (only l-m even)"""
    z=np.asarray(z,float); P=np.zeros((L+1,len(z))); c=1.0
    for k in range(1,m+1): c*=(2*k+1)/(2*k)
    P[m]=np.sqrt(c/(2*np.pi))*(1-z*z)**(m/2)          # int P^2 cos^2(m chi) = 1 for m>0
    if L>m: P[m+1]=np.sqrt(2*m+3)*z*P[m]
    for l in range(m+2,L+1):
        a=np.sqrt((4*l*l-1)/(l*l-m*m)); b=np.sqrt(((l-1)**2-m*m)/(4*(l-1)**2-1)); P[l]=a*(z*P[l-1]-b*P[l-2])
    return P[m::2]
def P0(L):
    p=np.ones(L+1); 
    for l in range(2,L+1,2): p[l]=-p[l-2]*(l-1)/l
    return p
def row(pr,P,m,L):
    """T_omega Y_l^m at u_{P,0}, l=m,m+2,..,L"""
    l=np.sqrt(1+P*P); e1=np.array([1/l,0,P/l]); e2=np.array([0,1.,0]); br=[0,.5/l]
    while br[-1]<np.pi/2: br.append(br[-1]*1.45)
    br[-1]=np.pi/2; br=list(np.concatenate([np.linspace(a,b,2+int((b-a)*L/8))[:-1] for a,b in zip(br[:-1],br[1:])]+[[np.pi/2]]))
    for vb in list(np.linspace(0,3,13)[1:])+([pr.vc] if hasattr(pr,'vc') else []):
        if vb<P: ch=np.arccos(vb/P); br.append(np.arctan(np.tan(ch)/l))
    t,q=comp(np.unique(np.array(br))); th=np.outer(np.cos(t),e1)+np.outer(np.sin(t),e2); et=-np.outer(np.sin(t),e1)+np.outer(np.cos(t),e2)
    rho=np.hypot(th[:,0],th[:,1]); er=np.stack([th[:,0]/rho,th[:,1]/rho],1); v=th[:,2]/rho; g,g1,g2=pr.G(v); N=g-v*g1
    hr=et[:,0]*er[:,0]+et[:,1]*er[:,1]; hc=-et[:,0]*er[:,1]+et[:,1]*er[:,0]; hz=et[:,2]
    D2=N/rho*hc**2+g2/rho*(hz-v*hr)**2; Ga=rho*g; dG=N*hr+g1*hz; om=D2/(Ga**2+dG**2)**1.5
    cx=er[:,0]; cos4=8*cx**4-8*cx**2+1 if m==4 else np.cos(m*np.arccos(np.clip(cx,-1,1)))
    return 4*legendre(th[:,2],m,L)@(q*om*cos4)
def block(pr,m,L):
    tb=np.arctan(pr.vc) if hasattr(pr,'vc') else 1.2          # polar angle of the planes P=v_c (kink of the image)
    n1=2+int(tb*L/6); n2=2+int((np.pi/2-tb)*L/6); th,q=comp(np.concatenate([np.linspace(0,tb,n1),np.linspace(tb,np.pi/2,n2)[1:]])); x=np.cos(th); q=q*np.sin(th)
    Y=legendre(x,m,L); A=np.array([row(pr,np.tan(z),m,L) for z in th])       # x-nodes times l
    return (2*np.pi if m==0 else 2*np.pi)*(Y*q)@A/(2*np.pi*P0(L)[m::2])[:,None]
if __name__=='__main__':
    class Ball:                                    # unit ball: G=sqrt(1+v^2), omega=1, normalized block = identity
        def G(s,v): q=np.sqrt(1+v*v); return q,v/q,1/q**3
    M=block(Ball(),4,60); print('unit ball, L=60: |normalized block - identity| = %.1e'%np.abs(M-np.eye(len(M))).max())
    for c,ref in ((6.,-.08258),(8.,.08503),(12.,.20905)):
        Ls=(60,100,140) if c<10 else (100,150)
        for L in Ls:
            f=lambda w: np.linalg.slogdet(block(Profile(w,c),4,L)); w0,w1=ref-.06,ref+.06; s0,s1=f(w0)[0],f(w1)[0]; d=[]
            xs=np.linspace(w0,w1,4); ys=[]
            for x in xs: s_,l_=f(x); ys.append(s_*np.exp(l_-0)); 
            ys=np.array(ys)/np.abs(ys).max(); p=np.polyfit(xs,ys,3); r=[z.real for z in np.roots(p) if abs(z.imag)<1e-9 and w0<z.real<w1]
            wr=r[0] if r else np.nan; sv=np.linalg.svd(block(Profile(wr,c),4,L),compute_uv=False) if r else [np.nan]*2
            print('c=%g L=%d: sign of det at w=%.3f, %.3f: %+d %+d; det=0 at w=%.5f (Volterra with pole conditions: %.5f); two smallest singular values there: %.1e %.2e'%(c,L,w0,w1,s0,s1,wr,ref,sv[-1],sv[-2]),flush=True)
