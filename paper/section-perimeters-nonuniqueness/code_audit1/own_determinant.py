"""Independent check of Sections 4-9 (written for the audit; no code of the paper is used).
Body: exact spherical ends (Section 8.2), psi_w(v)=B(v)(1-w+w v^2), B(v)=exp(1-1/(1-(v/Z)^2)), Z=3.
(1) solutions of the equation on the infinite cylinder, m(A), A_*, the law a(v) ~ -m(a) v^-3;
(2) D_i alpha of (9.7) from the Volterra equation, c^2 mu(w) of Prop. 9.3 against the limit int psi_w A_*;
(3) zero of the determinant against the singular value of the block T_omega|M_4, discretized with
    spherical harmonics from the raw definition (2.3) of omega (no use of Lemma 4.1 and of pole conditions).
"""
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
X20,W20=leggauss(20); X40,W40=leggauss(40)
Z=3.0
def B(v):
    x=np.abs(np.asarray(v,float))/Z; o=np.zeros_like(x); m=x<1; o[m]=np.exp(1-1/(1-x[m]**2)); return o
psi=lambda v,w: B(v)*(1-w+w*np.asarray(v)**2)
T4=lambda y: 8*y**4-8*y**2+1
def gl(a,b,X=X20,W=W20): return (a+b)/2+(b-a)/2*X,(b-a)/2*W
def comp(edges,X=X20,W=W20):
    q=[gl(a,b,X,W) for a,b in zip(edges[:-1],edges[1:]) if b>a]; return np.concatenate([x for x,_ in q]),np.concatenate([w for _,w in q])
# moments int_0^v psi, int_0^v y psi on a fine table (piecewise GL, polynomial interpolation by panels)
class Profile:
    def __init__(s,w,c):
        s.w=w; s.c=c; e=np.linspace(0,Z,61); s.e=e
        x,q=comp(e,X20,W20); s.p0=(q*psi(x,w)).sum(); s.p1=(q*x*psi(x,w)).sum()
        if c is None: return
        s.nu=1-s.p1/c**2; s.th=s.p0/c**2; n=np.hypot(s.nu,s.th); s.r=(1-s.th*c)/n
        s.rc=s.r*s.nu/n; s.zc=c+s.r*s.th/n; s.vc=s.zc/s.rc; s.cp=c/s.r; s.bb=np.sqrt(s.cp**2-1)
        x=x.reshape(-1,20); q=q.reshape(-1,20); s.c0=np.concatenate([[0],np.cumsum((q*psi(x,w)).sum(1))]); s.c1=np.concatenate([[0],np.cumsum((q*x*psi(x,w)).sum(1))])
    def mom(s,v):                       # int_0^v psi, int_0^v y psi
        v=np.minimum(np.asarray(v,float),Z); k=np.minimum((v/(Z/60)).astype(int),59); a=s.e[k]
        y=(a+v)[...,None]/2+(v-a)[...,None]/2*X20; q=(v-a)[...,None]/2*W20; f=psi(y,s.w)*q
        return s.c0[k]+f.sum(-1), s.c1[k]+(f*y).sum(-1)
    def G(s,v):                         # G, G', G'' for v>=0
        v=np.asarray(v,float); c=s.c
        if c is None: return np.ones_like(v),np.zeros_like(v),np.zeros_like(v)
        m0,m1=s.mom(v); g=1+(v*m0-m1)/c**2; g1=m0/c**2; g2=psi(v,s.w)/c**2
        o=v>s.vc
        if o.any():
            r=s.r; V=v[o]; S=np.sqrt(r*r*V*V-(c*c-r*r)); g[o]=(c*V-S)/(c*c-r*r); g1[o]=(c-r*r*V/S)/(c*c-r*r); g2[o]=r*r/S**3
        return g,g1,g2
    def k(s,r,v):
        g,g1,g2=s.G(v); N=g-v*g1; return (N+r*g2)/(g*g+r*(N*N+g1*g1))**1.5
def quad_v(P,vmax,edges):
    """nodes v, weights for int_0^vmax F(v) dv/sqrt(P^2-v^2), F smooth on the panels; graded near v=P"""
    mid=min(P/np.sqrt(2),vmax); e=[x for x in edges if x<mid]+[mid]; v,w=comp(np.array(e)); w=w/np.sqrt(P*P-v*v)
    if vmax>mid:
        smin=np.sqrt(max(P*P-vmax*vmax,0)); smax=P/np.sqrt(2)
        br=[smin]; h=0.5
        while br[-1]<smax: br.append(br[-1]+h); h*=1.6
        br[-1]=smax; br+= [np.sqrt(P*P-x*x) for x in edges if mid<x<vmax]; br=np.unique(np.array(br)); 
        t,q=comp(br); vv=np.sqrt(P*P-t*t); v=np.concatenate([v,vv]); w=np.concatenate([w,q/vv])
    return v,w
class Solver:
    def __init__(s,pr,V,n=12):
        s.pr=pr; e=[0,.4]
        while e[-1]<Z-1e-9: e.append(min(e[-1]+.2,Z))
        h=.3
        while e[-1]<V-1e-9: e.append(min(e[-1]+h,V)); h=min(h*1.25,max(.35*e[-1],.3))
        s.e=np.array(e); s.n=n; s.m=len(e)-1; N=s.m*n
        A=np.zeros((N,N)); rhs=np.zeros((N,2)); A[0,0]=1; rhs[0,0]=1; A[1,1]=1/.4**2; rhs[1,1]=1; row=2
        cn=np.cos(np.pi*(np.arange(n)+.5)/n)[::-1]
        for i in range(s.m):
            a,b=s.e[i],s.e[i+1]; Ps=(a+b)/2+(b-a)/2*cn if i else .4*np.sqrt((1+np.cos(np.pi*(np.arange(n-2)+.5)/(n-2)))/2)[::-1]
            for P in Ps:
                v,q=quad_v(P,P,s.e); f=q*pr.k(P*P-v*v,v)*T4(v/P)
                A[row]=s.basis(v).T@f*(1/P**4 if i==0 else P); row+=1
        s.cond=np.linalg.cond(A); s.x=np.linalg.solve(A,rhs)
    def basis(s,v):
        v=np.asarray(v,float); k=np.clip(np.searchsorted(s.e,v,side='right')-1,0,s.m-1); M=np.zeros((len(v),s.m*s.n))
        y=np.where(k==0,(v/s.e[1])**2,(2*v-s.e[k]-s.e[k+1])/(s.e[k+1]-s.e[k])); p0=np.ones_like(y); p1=y.copy(); r=np.arange(len(v))
        M[r,k*s.n]=1
        for j in range(1,s.n):
            M[r,k*s.n+j]=np.where(k==0,y**j,p1); p0,p1=p1,2*y*p1-p0
        return M
    def a(s,v): return s.basis(np.atleast_1d(v))@s.x           # columns: data (1,0), (0,1)
def cylinder(V=60.):
    s=Solver(Profile(0,None),V); v,q=comp(s.e); a=s.a(v); m=(q[:,None]*a).sum(0)/(1+1/(2*V*V)); return s,v,q,a,m
def Dmatrix(pr,s):
    """D_i alpha, i=0,1; columns alpha=(1,0),(0,1)"""
    vc,bb=pr.vc,pr.bb; out=np.zeros((2,2))
    def Lam(P):
        v,q=quad_v(P,vc,s.e); return (1+P*P)*((q*pr.k(P*P-v*v,v)*T4(v/P))@s.a(v))
    wi=lambda x,i: x**(2*i)*np.sqrt(1-x*x)*bb*bb/(x*x+bb*bb)
    br=[0.]; h=.5
    while br[-1]<vc: br.append(br[-1]+h); h*=1.6
    br[-1]=vc; t,q=comp(np.array(br))
    for tt,qq in zip(t,q):
        P=np.sqrt(vc*vc+tt*tt); L=Lam(P); 
        for i in (0,1): out[i]+=qq*wi(bb/P,i)*L*bb*tt/P**3
    x,q=comp(np.linspace(0,bb/(vc*np.sqrt(2)),4))
    for xx,qq in zip(x,q):
        L=Lam(bb/xx)
        for i in (0,1): out[i]+=qq*wi(xx,i)*L
    return out
f_=lambda x: np.where(x>0,np.exp(-1/np.maximum(x,1e-300)),0); St=lambda x: f_(x)/(f_(x)+f_(1-x))
def fmom(bb=None):
    """f=c1 F1+c2 F2, constant near 0, zero for x>=.8, with (9.1); returns int w_i f"""
    x,q=comp(np.linspace(0,1,41)); F1=St((.8-x)/.6); F2=St((x-.1)/.3)*St((.8-x)/.3); s=np.sqrt(1-x*x)
    M=np.array([[(q*F*s*x**(2*i)).sum() for F in (F1,F2)] for i in (0,1)]); c=np.linalg.solve(M,[np.pi/4,np.pi/16]); f=c[0]*F1+c[1]*F2
    if bb is None: return M@c
    return np.array([(q*f*s*x**(2*i)*bb*bb/(x*x+bb*bb)).sum() for i in (0,1)])
if __name__=='__main__':
    s,v,q,a,m=cylinder(); np.set_printoptions(precision=8,suppress=True)
    print('cylinder: cond %.1e, m(A_1),m(A_2) ='%s.cond,m)
    As=a@np.array([1,-m[0]/m[1]]); print('A_*: data (1,%.6f), int=%.1e'%(-m[0]/m[1],(q*As).sum()))
    g=np.linspace(.01,6,600); z=s.a(g)@np.array([1,-m[0]/m[1]]); i=np.where(z[1:]*z[:-1]<0)[0]; print('   zeros of A_* in (0,6):',[round(float(g[j]-z[j]*(g[j+1]-g[j])/(z[j+1]-z[j])),4) for j in i],' min %.4f at %.2f; A_*(2)=%.4f, A_*(4)=%.4f'%(z.min(),g[z.argmin()],(s.a(2.)@[1,-m[0]/m[1]])[0],(s.a(4.)@[1,-m[0]/m[1]])[0]))
    for V in (10.,20.,40.,58.): print('   v=%g: v^3 a(v)/(-m(a)) ='%V,(V**3*s.a(V)[0]/-m), ' v^3 A_*=%.4f'%(V**3*(s.a(V)[0]@[1,-m[0]/m[1]])))
    q0=lambda v: np.exp(-(v-2)**2*4)                      # test functional (rapidly decreasing instead of compact support)
    nq=(q*q0(v)*As).sum(); L=lambda w: (q*psi(v,w)*As).sum()/nq
    winf=L(0)/(L(0)-L(1)); print('limit c=infinity: int psi_w A_* = 0 at w=%.6f'%winf)
    I=[np.pi/4,np.pi/16,np.pi/32]
    for c in (6.,8.,12.,20.,40.,80.):
        line=[]; dets=[]
        ws=np.linspace(0,1,5)
        for w in ws:
            pr=Profile(w,c); S=Solver(pr,pr.vc); D=Dmatrix(pr,S); vv,qq=comp(S.e); third=(qq*q0(vv))@S.a(vv)
            fm=fmom(pr.bb); M=np.zeros((3,3)); M[:2,:2]=c*c*D; M[0,2]=-fm[0]; M[1,2]=-fm[1]; M[2,:2]=third
            muh=np.linalg.solve(M,[0,0,1])[2]; line.append(muh); dets.append(np.linalg.det(D)*c**4)
        p=np.polyfit(ws,dets,4); r=[x.real for x in np.roots(p) if abs(x.imag)<1e-9 and -.5<x.real<1.5]
        print('c=%3g: v_c=%.3f b/v_c=%.4f; c^2 mu(w), w=0,1/4,1/2,3/4,1:'%(c,pr.vc,pr.bb/pr.vc),np.array(line),'; det D=0 at w=',np.round(r,5),flush=True)
    print('limit : int psi_w A_*/int q0 A_*                      :',np.array([L(w) for w in np.linspace(0,1,5)]))
