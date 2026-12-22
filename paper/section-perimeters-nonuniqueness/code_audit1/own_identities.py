"""(a) Lemma 2.1(i): central finite differences of perimeters (length of the curve, trapezoidal rule, FFT derivative) against -T_omega g
    for a body without symmetry of revolution;
(b) exact Wronskian of the two solutions on the infinite cylinder: W = -kappa^(lambda)^6/(8 pi^2), hence W(0)=-8/pi^2 and
    int_0^inf v^2 A_* dv = -8/(pi^2 m(A_2)) for A_*=A_1-(m(A_1)/m(A_2))A_2  (audit: exact form of the argument of Lemma 7.1);
(c) Lemma 8.2 for a random continuous a, without Lemma 4.1: integrals of curvature times normal velocity over plane sections of the sphere."""
import numpy as np
from own_determinant import cylinder, comp, psi, B
rng=np.random.default_rng(5)
# (a)
Q=rng.standard_normal((3,3)); S1=np.eye(3)+.15*(Q+Q.T)
def gam(x,s,gm): 
    q2=np.einsum('...i,ij,...j->...',x,S1,x); n=np.sqrt((x**2).sum(-1)); y=x/n[...,None]
    g=y[...,0]**2*y[...,2]**2+.5*y[...,0]*y[...,1]-.3*y[...,1]**4*y[...,2]*y[...,0]
    return (q2**2+.2*(x**4).sum(-1))**.25+s*n*g*gm, n*g
def curve(u,N=512):
    a=np.cross(u,[.3,.2,.9]); a/=np.linalg.norm(a); b=np.cross(u,a); t=2*np.pi*np.arange(N)/N; return np.outer(np.cos(t),a)+np.outer(np.sin(t),b)
def der(f,n=1): k=np.fft.fftfreq(len(f),1/len(f)); return np.fft.ifft((1j*k)**n*np.fft.fft(f)).real
def per(G): return np.sum(np.sqrt(G**2+der(G)**2)/G**2)*2*np.pi/len(G)
e=0
for _ in range(20):
    u=rng.standard_normal(3); u/=np.linalg.norm(u); x=curve(u); G0,g=gam(x,0,1); om=(G0+der(G0,2))/(G0**2+der(G0)**2)**1.5; assert om.min()>0
    h=1e-4; fd=(per(gam(x,h,1)[0])-per(gam(x,-h,1)[0]))/(2*h); e=max(e,abs(fd+np.sum(om*g)*2*np.pi/len(g)))
print('(a) first variation: max |finite difference + T_omega g| over 20 planes: %.1e'%e)
# (b)
s,v,q,a,m=cylinder(120.); V=120.; As=a@np.array([1,-m[0]/m[1]])
I2=(q*v*v*As).sum(); tail=V**3*(s.a(V)[0]@[1,-m[0]/m[1]])
print('(b) m(A_1)=%.6f m(A_2)=%.6f; int_0^V v^2 A_* = %.5f (V=%g; v^3 A_*(V)=%.1e), exact value -8/(pi^2 m(A_2)) = %.5f'%(m[0],m[1],I2,V,tail,-8/np.pi**2/m[1]))
C=[(q*v*v*a[:,i]).sum()+m[i]*np.log(V) for i in (0,1)]; print('    m(A_2)C_1-m(A_1)C_2 = %.5f, exact -8/pi^2 = %.5f'%(m[1]*C[0]-m[0]*C[1],-8/np.pi**2))
# (c)
cc,r=7.3,.93; vc=(cc+.05)/(.93); cp=cc/r; bb=np.sqrt(cp*cp-1); co=rng.standard_normal(5)
zeta=lambda w: np.cos(co[0]*w)*co[1]+co[2]*np.abs(np.sin(co[3]*w))+co[4]        # normal velocity as a function of w=1/v=rho/z
def arc(P):                                               # int curvature*ndot dl over the part z>vc*rho of the plane section
    n=np.array([P,0,-1])/np.hypot(1,P); d=-cp/np.hypot(1,P)   # plane P X1 - X3 = c'  ->  <X,n>=cp/hypot
    ce=n*(cp/np.hypot(1,P)); R=np.sqrt(1-(cp/np.hypot(1,P))**2); e2=np.array([0,1.,0]); e1=np.cross(e2,n); e1=e1 if e1[2]>0 else -e1
    f=lambda ph: (lambda X:(X[...,2]+cp)-vc*np.hypot(X[...,0],X[...,1]))(ce+R*(np.multiply.outer(np.cos(ph),e1)+np.multiply.outer(np.sin(ph),e2)))
    g=np.linspace(0,np.pi,4001); y=f(g); pos=np.where(y>0)[0]; tot=0
    if len(pos)==0: return 0.
    for st in np.split(pos,np.where(np.diff(pos)>1)[0]+1):
        lo,hi=g[st[0]],g[st[-1]]
        def bis(a_,b_):
            for _ in range(60):
                m_=(a_+b_)/2
                if (f(m_)>0)==(f(a_)>0): a_=m_
                else: b_=m_
            return (a_+b_)/2
        if st[0]>0: lo=bis(g[st[0]-1],g[st[0]])
        if st[-1]<4000: hi=bis(g[st[-1]],g[st[-1]+1])
        ph,w=comp(np.linspace(lo,hi,9)); X=ce+R*(np.outer(np.cos(ph),e1)+np.outer(np.sin(ph),e2)); rho=np.hypot(X[:,0],X[:,1]); ch=np.arctan2(X[:,1],X[:,0])
        tot+=2*np.sum(w*R*(1/R)*zeta(rho/(X[:,2]+cp))*np.cos(4*ch)/R)          # dl=R dphi, curvature 1/R, ndot=zeta cos/R (radius scaled to 1)
    return tot
br=np.linspace(0,bb/vc,25); br=np.concatenate([br[:-1],br[-1]-(br[-1]-br[-2])*np.array([.5,.2,.05,.01,0])]); x,qq=comp(br); A=np.array([arc(bb/z) for z in x])
for i in (0,1,2): print('(c) i=%d: int w_i Lambda = %+.1e   (integral of the absolute value %.1e)%s'%(i,(qq*x**(2*i)*np.sqrt(1-x*x)*bb*bb/(x*x+bb*bb)*A).sum(),(qq*x**(2*i)*np.sqrt(1-x*x)*bb*bb/(x*x+bb*bb)*np.abs(A)).sum(),'' if i<2 else '   no relation expected'))
