# Curated by Paata Ivanisvili
# Independent test (constructor H) of (R11) and of its weighted form.
# charges: Gaussians on the axis R x, x=e_1, density m (this is dm = |y|^{-e} dmu); u = phi*m, phi=|v|^{1-s'}/(s'-1); U = extension
#  I*Q_x = int int t^a { (s+1) rho^{-s-1} U_rho^2 + H|grad U|^2 + U grad h1.grad U - c grad h0.grad U } dy dt,  c=U(x), a=s'-3
import numpy as np
from scipy.special import gamma
def lamnodes(n=161,lo=-22.,hi=22.):
    x=np.linspace(lo,hi,n); return np.exp(x),(x[1]-x[0])*np.exp(x)
def field(y1,yp,t,ch,sp):
    be=(sp-1)/2; L,wl=lamnodes(); U=0;U1=0;Up=0;Ut=0
    for (q,z,sg) in ch:
        r2=(y1-z)**2+yp**2; D=1+2*L*sg*sg; f=wl*L**(be-1)*D**-1.5/gamma(be)/(sp-1)*q
        E=np.exp(-np.multiply.outer(t*t,L)-np.multiply.outer(r2,L/D))*f
        U=U+E.sum(-1); g=(E*(L/D)).sum(-1); U1=U1-2*(y1-z)*g; Up=Up-2*yp*g; Ut=Ut-2*t*(E*L).sum(-1)
    return U,U1,Up,Ut
def dens(y1,yp,ch): return sum(q*np.exp(-((y1-z)**2+yp**2)/(2*sg*sg))/(2*np.pi*sg*sg)**1.5 for q,z,sg in ch)
def gl(a,b,n):
    x,w=np.polynomial.legendre.leggauss(n); return (b-a)/2*x+(a+b)/2,(b-a)/2*w
def comp(edges,n):
    X=[];W=[]
    for a,b in zip(edges[:-1],edges[1:]): x,w=gl(a,b,n); X.append(x);W.append(w)
    return np.concatenate(X),np.concatenate(W)
def hfun(s,sp,e,eta,gam):
    k=sp-s;n0=1-k/2
    def H(P2): return eta*(1+P2)**-gam
    # h1 = n0 rho^{-s-1}+H ; h0(y)=|y|^{e-s-1} h1(y/|y|^2) = n0 |y|^e rho^{-s-1} + |y|^{e-s-1} eta (1+1/|y|^2)^{-gam}; extended by |p| instead of |y|
    def h1(y1,yp,t):
        R2=(y1-1)**2+yp**2+t*t;P2=y1**2+yp**2+t*t; v=np.array([y1-1,yp,t]);p=np.array([y1,yp,t])
        f=n0*R2**(-(s+1)/2); return f+H(P2), -(s+1)*f/R2*v - 2*gam*eta*(1+P2)**(-gam-1)*p
    def h0(y1,yp,t):
        R2=(y1-1)**2+yp**2+t*t;P2=y1**2+yp**2+t*t; v=np.array([y1-1,yp,t]);p=np.array([y1,yp,t])
        f=n0*P2**(e/2)*R2**(-(s+1)/2); al=(e-s-1)/2+gam; g=eta*P2**al*(1+P2)**-gam
        return f+g, f*(-(s+1)/R2*v+e/P2*p)+g*(2*al/P2*p-2*gam/(1+P2)*p)
    return h1,h0,H
def test(s,sp,e,eta,gam,ch,nr=10,nth=14,nps=10):
    a=sp-3;n0=1-(sp-s)/2; I=np.pi**1.5*gamma((sp-2)/2)/gamma((sp+1)/2); h1,h0,H=hfun(s,sp,e,eta,gam)
    c=field(np.array([1.]),np.array([0.]),np.array([0.]),ch,sp)[0][0]
    # LHS: rho,theta about x
    r,wr=comp(np.concatenate([np.geomspace(1e-7,.6,14),[.9,1.1,1.5,2.2,3.5,6,12]]),nr); th,wt=comp(np.linspace(0,np.pi,7),nth)
    R,TH=np.meshgrid(r,th,indexing='ij'); w=np.outer(wr,wt)*R*R*np.sin(TH)*2*np.pi; y1=1+R*np.cos(TH);yp=R*np.sin(TH); z=0*R
    U,U1,Up,_=field(y1,yp,z,ch,sp); m=dens(y1,yp,ch); K=R**(-s-1)
    L=np.sum(w*m*(-K*((y1-1)*U1+yp*Up)+h1(y1,yp,z)[0]*U-h0(y1,yp,z)[0]*c))
    # RHS: rho, theta, psi ; t=rho sin th sin psi, yp=rho sin th cos psi, singular weight t^a: psi=q^{k}
    r,wr=comp(np.concatenate([np.geomspace(1e-6,.6,12),[.9,1.1,1.6,3,7,20,80,400,3000,3e4,1e6,1e8]]),nr); th,wt=comp([0,.02,.3,1,2,2.8,3.12,np.pi],nth-4); pw=1/(1+min(a,0)); q,wq=comp([0,.3,.7,1.],nps); ps=np.pi/2*q**pw; wps=wq*np.pi/2*pw*q**(pw-1)
    tot=0;sq=0
    for i in range(len(r)):
        TH,PS=np.meshgrid(th,ps,indexing='ij'); st=np.sin(TH); t=r[i]*st*np.sin(PS); yp=r[i]*st*np.cos(PS); y1=1+r[i]*np.cos(TH)
        w=wr[i]*np.outer(wt,wps)*2*np.pi*yp*r[i]**2*st*t**a
        U,U1,Up,Ut=field(y1,yp,t,ch,sp); G=np.array([U1,Up,Ut]); G2=(G**2).sum(0); P=np.array([y1-1,yp,t]); Ur=(P*G).sum(0)/r[i]
        _,g1=h1(y1,yp,t); _,g0=h0(y1,yp,t)
        tot+=np.sum(w*((s+1)*r[i]**(-s-1)*Ur**2+H(y1**2+yp**2+t*t)*G2+U*(g1*G).sum(0)-c*(g0*G).sum(0)))
        sq+=np.sum(w*(s+1)*r[i]**(-s-1)*(Ur-n0*(U-c)/r[i])**2)
    return I*L,tot,sq,c
if __name__=="__main__":
    rng=np.random.default_rng(1)
    for (s,sp,e,eta,gam) in [(1.4,2.57,0.,0.,1.),(1.4,2.2,0.,0.,1.),(1.7,2.25,0.,0.,1.),(1.4,2.57,.125,.3,1.6),(1.5,2.3,.4,.5,1.5)]:
        ch=[(rng.normal(),rng.uniform(-1.5,2.5),rng.uniform(.25,.6)) for _ in range(3)]
        L,R,S,c=test(s,sp,e,eta,gam,ch); print('s %.2f s1 %.2f e %.3f eta %.1f: I*Q_x = %.8f   volume form = %.8f   square = %.8f'%(s,sp,e,eta,L,R,S),flush=True)
