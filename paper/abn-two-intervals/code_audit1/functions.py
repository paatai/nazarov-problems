# Curated by Paata Ivanisvili
# own implementation of the objects of Sections 2-4 (double precision)
import numpy as np
e=lambda z:np.exp(2j*np.pi*z)
def gl(a,b,n):
    x,w=np.polynomial.legendre.leggauss(n); return (a+b)/2+(b-a)/2*x,(b-a)/2*w
class Pro:
    def __init__(s,c,be,n=60):
        s.c,s.be=c,be; s.t,s.w=gl(-c,c,n); d=s.t[:,None]-s.t[None,:]; K=2*be*np.sinc(2*be*d); r=np.sqrt(s.w)
        ev,V=np.linalg.eigh(r[:,None]*K*r[None,:]); s.lam=ev[-1]; v=V[:,-1]/r; s.pt=v*np.sign(v.sum()); s.pt/=np.sqrt(np.sum(s.w*s.pt**2))
        s.y,s.wy=gl(-be,be,n); s.PsI=s.Psi(s.y); s.tp,s.wp=gl(0,c,n); s.pp=s.psi(s.tp); s.n=n
    def Psi(s,y): y=np.asarray(y); return (np.cos(2*np.pi*np.multiply.outer(y,s.t)) @ (s.w*s.pt))
    def psi(s,t): t=np.asarray(t); return (np.cos(2*np.pi*np.multiply.outer(t,s.y)) @ (s.wy*s.PsI))/s.lam
    def dpsi(s,t): t=np.asarray(t); return (-(2*np.pi*s.y)*np.sin(2*np.pi*np.multiply.outer(t,s.y)) @ (s.wy*s.PsI))/s.lam
    def b(s,z):   # integral over (0,c); panels for large |z|
        z=np.asarray(z,complex); m=int(np.ceil(np.abs(z).max()*s.c/12))+1; out=0
        for k in range(m):
            t,w=gl(k*s.c/m,(k+1)*s.c/m,40); out=out+e(-np.multiply.outer(z,t)) @ (w*s.psi(t))
        return out
    def G(s,g,z):  # int_I g(y')/(z-y') dy', boundary value from below for real z
        z=np.asarray(z,complex); q=np.where(z.imag==0,1,0); gz=g(z); d=z[...,None]-s.y; same=np.abs(d)<1e-9
        qn=np.where(same,0,(g(s.y+0j)-gz[...,None])/np.where(same,1,d)); lg=np.log(np.abs((z+s.be)/(z-s.be)))+1j*(np.angle((z+s.be))-np.where((q==1)&(np.abs(z.real)<s.be),-np.pi,np.where(q==1,np.where(z.real<0,np.angle(z+s.be),0),np.angle(z-s.be))))
        far=np.abs(z)>1.5*s.be+1; dirc=(g(s.y+0j)/np.where(same,1,d)) @ s.wy
        return np.where(far,dirc,qn @ s.wy+gz*lg)
    def Psc(s,z): return e(-np.multiply.outer(z,s.t)) @ (s.w*s.pt)
    def bt(s,z): z=np.asarray(z,complex); return e(-s.c*z)*s.G(lambda y:s.Psc(y)*e(s.c*y),z)/(2j*np.pi*s.lam)
    def binf(s,z): z=np.asarray(z,complex); return s.G(s.Psc,z)/(2j*np.pi*s.lam)
    def Dth(s,y):
        b=s.b(y); bt=s.bt(y); one=(np.abs(y)<=s.be)*1.; return s.lam-one+2*s.lam*(bt/b).real, np.conj(b)/b, s.lam*(1+bt/b-np.conj(b)*bt/b**2)
if __name__=="__main__":
    for c,be in ((.7,.9),(.2,.3),(1.,2.)):
        P=Pro(c,be); y=np.array([-3.3,-1.2*be,-.6*be,.0,.31*be,.99*be,1.01*be,5.7]); b,bt,bi=P.b(y),P.bt(y),P.binf(y)
        print('c=%.1f beta=%.1f T=%.2f lam=%.10f'%(c,be,4*c*be,P.lam)); print('  b_inf-b-b_t:',np.abs(bi-b-bt).max())
        z=np.array([.3-.4j,-1.1-.2j]); T=np.linspace(0,1,1); q=[gl(c+k,c+k+1,30) for k in range(40)]; t=np.concatenate([a[0] for a in q]); w=np.concatenate([a[1] for a in q]); print('  b_t against its definition in C_-:',np.abs(P.bt(z)-e(-np.multiply.outer(z,t)) @ (w*P.psi(t))).max())
        one=(np.abs(y)<=be)*1.; print('  Re b_t formula 4.2(iii):',np.abs(bt.real-(one-P.lam)*b.real/P.lam).max()); D,th,Ph=P.Dth(y); print('  1_I-Phi=D theta:',np.abs(one-Ph-D*th).max(),' D(0)-(1-lam)=%.1e'%(P.Dth(np.array([1e-9]))[0][0]-1+P.lam))
        M=np.sum(P.wp*P.tp**2*P.pp)/np.sum(P.wp*P.pp); tt=np.array([.2*c,.7*c,1.6*c]); h=1e-4; q=lambda t:(c*c-t*t)*P.dpsi(t); print('  ODE (a):',np.abs((q(tt+h)-q(tt-h))/(2*h)+(2*np.pi*be)**2*(M-tt**2)*P.psi(tt)).max(),' nu psi(cy/beta)=Psi:',np.ptp(P.Psi(np.array([.1,.8,1.7]))/P.psi(np.array([.1,.8,1.7])*c/be)))
