"""Audit check of Lemma 1 (constants, homogeneity) in the plane, without using the author's code.
n=2, k=1-beta/2.  f even trigonometric polynomial on S^1, W=(f_[k])^ from the multipliers, M a non-round smooth star body.
q(W,v_M)=int_S int_{R^2}|W(t)-W(e)|^2||t-e||_M^{-(2+beta)} de dt by direct quadrature, compared with 2 int_S f^2 psi_M,
psi_M(x)=gamma_beta int_S rho_M^{2+beta}|x.w|^beta dw, gamma_beta=(2pi)^beta int_0^infty(1-cos t)t^{-1-beta}dt.
Smooth cut-off: near e=t polar coordinates about t, elsewhere polar coordinates about 0 (W is singular at e=0)."""
import numpy as np
from scipy.special import gamma as G
n=2
def gam(beta): return (2*np.pi)**beta*np.pi/(2*G(1+beta)*np.sin(np.pi*beta/2))
def lam(k): return np.pi**(n/2-k)*G(k/2)/G((n-k)/2)
def mult(j,k): return (-1)**j*G(j+k/2)*G((n-k)/2)/(G(j+(n-k)/2)*G(k/2))
def chi(s,a=.25,b=.75):               # smooth, 1 for s<a, 0 for s>b
    x=np.clip((s-a)/(b-a),1e-12,1-1e-12); e=lambda y:np.exp(-1/y); return np.where(s<=a,1.,np.where(s>=b,0.,e(1-x)/(e(x)+e(1-x))))
def gl(a,b,m,parts=1):
    x,w=np.polynomial.legendre.leggauss(m); E=np.linspace(a,b,parts+1)
    return np.concatenate([(p+q)/2+(q-p)/2*x for p,q in zip(E[:-1],E[1:])]),np.concatenate([(q-p)/2*w for p,q in zip(E[:-1],E[1:])])
def run(beta,cf,cm,Nt=24,Na=360):
    k=1-beta/2; tri=lambda c,p,m=lambda j:1.:sum(m(j)*(a*np.cos(2*j*p)+b*np.sin(2*j*p)) for j,(a,b) in enumerate(c))
    f=lambda p:tri(cf,p); w=lambda p:lam(k)*tri(cf,p,lambda j:mult(j,k)); rM=lambda p:np.exp(tri(cm,p))
    P=2*np.pi*np.arange(720)/720; Pg=(np.arange(20000)+.5)*2*np.pi/20000
    psi=gam(beta)*np.array([np.mean(rM(Pg)**(2+beta)*abs(np.cos(x-Pg))**beta) for x in P])*2*np.pi
    rhs=2*np.mean(f(P)**2*psi)*2*np.pi
    ang=(np.arange(Na)+.5)*2*np.pi/Na; da=2*np.pi/Na
    # region 1: s=x^{1/(2-beta)}, s^{1-beta}ds=dx/(2-beta)
    x,wx=gl(0,.75**(2-beta),24,4); s=np.maximum(x**(1/(2-beta)),1e-6)   # the difference quotient is constant up to O(1e-6) below 1e-6 (avoids cancellation)
    # region 2: r=e^{-u} and r=e^{u}, u in (0,36/beta), dr=r du
    y,wy=gl(0,36/beta,12,int(120/beta)); r1=np.exp(-y); r2=np.exp(y)
    tot=0
    for t in 2*np.pi*np.arange(Nt)/Nt:
        ex=np.cos(t)+s[:,None]*np.cos(ang); ey=np.sin(t)+s[:,None]*np.sin(ang); W=np.hypot(ex,ey)**(-k)*w(np.arctan2(ey,ex))
        tot+=np.sum(wx[:,None]/(2-beta)*chi(s)[:,None]*((w(t)-W)/s[:,None])**2*rM(ang)**(2+beta))*da
        wa=w(ang)
        for r,jac in((r1,r1**2),(r2,r2**2)):
            ex=r[:,None]*np.cos(ang)-np.cos(t); ey=r[:,None]*np.sin(ang)-np.sin(t); d=np.hypot(ex,ey)
            W=r[:,None]**(-k)*wa
            tot+=np.sum(wy[:,None]*jac[:,None]*(1-chi(d))*(w(t)-W)**2*(rM(np.arctan2(ey,ex))/np.maximum(d,1e-9))**(2+beta))*da
    lhs=tot*2*np.pi/Nt
    print(f"beta={beta:4.2f} k={k:5.3f}  q(W,v_M)={lhs:15.9f}  2 int f^2 psi_M={rhs:15.9f}  ratio-1={lhs/rhs-1:9.2e}",flush=True)
if __name__=='__main__':
    cf=[(1,0),(.35,-.2),(.1,.3)]; cm=[(0,0),(.25,.1),(-.1,.12)]
    for beta in(.5,1.0,1.4,1.8): run(beta,cf,cm)
    run(1.0,[(.1,0),(1,.4),(-.3,.5)],cm)       # f and W change sign
