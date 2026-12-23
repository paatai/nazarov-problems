# Curated by Paata Ivanisvili
# Floating-point check (evidence only) of the neck between a crest and its side crest (Section 6), for moderate X.
# usage: python3 check_neck.py
import numpy as np
from math import erf
AL,D0,NU=0.95,0.3,0.1; E=NU/(2*AL*D0)
th=lambda w: -AL*((w-1-E)**2-E*E)+NU*np.log((1.3-w)/D0)
dth=lambda w: -2*AL*(w-1-E)-NU/(1.3-w)
def phi(z): return np.exp(-z*z/2)/np.sqrt(2*np.pi)
def Phi(z,m=60):                                 # complex normal distribution function
    x,y=z.real,z.imag; b=np.array([0.5*(1+erf(t/np.sqrt(2))) for t in np.ravel(x)]).reshape(np.shape(x))
    s=(np.arange(m)+.5)/m; return b+1j*y*np.mean(phi(x[...,None]+1j*y[...,None]*s),axis=-1)
class Neck:
    def __init__(s,X,fac,qP):
        s.X=X; s.t1=np.sqrt(2*np.log(X)); s.dl=(X+s.t1)**2; s.fac=fac; s.qP=qP
        s.kap=np.array([1/(1+j)**2 for j in range(60)]+[1.0])
    def lamJ(s,z):                                # Psi/omega and lambda=omega/Psi at complex z (Re z < 1.25 X)
        X=s.X; um=np.maximum(z.real-X,0)+9; g=np.linspace(0,1,501); c=np.log(1+200*9.0); v=(np.exp(c*g)-1)/(np.exp(c)-1); u=v*um[...,None]
        A=X*X*(th((z[...,None]-u)/X)-th(z[...,None]/X)); f=np.exp(A); J=np.sum((f[...,1:]+f[...,:-1])/2*np.diff(u,axis=-1),axis=-1); return J
    def grad(s,z):                                # gradient of U in the coordinate of the side crest; phase factor -i in P
        X=s.X; J=s.lamJ(z); lam=1/J
        R=sum(k*Phi(j-z/X) for j,k in enumerate(s.kap)); dR=-sum(k*phi(j-z/X) for j,k in enumerate(s.kap))/X
        a=-2*z-1j*s.qP; b=lam+dR/R
        logD=s.dl-z*z+np.log(s.fac)-1j*np.pi/2-(X*X*th(z/X)+np.log(J)+np.log(om0(X)))-np.log(R)
        w=np.where(logD.real>0,1/(1+np.exp(-logD)),np.exp(np.minimum(logD.real,0)+1j*logD.imag)/(1+np.exp(np.minimum(logD.real,0)+1j*logD.imag)))
        m=b+w*(a-b); return m.real-1j*(2*z.imag+m.imag),logD
def om0(X):
    x=np.linspace(-8,.29*X,40001); I=np.sum(np.exp(X*X*th(1+x/X)))*(x[1]-x[0]); return 1/I
for X in (30,60,120,300):
  for fac in (0.3,1.0,5.0):
    N=Neck(X,fac,X**-5.); t2=N.t1+1; xs=np.linspace(X/2,X+t2,300)
    yp=.1/X*(2-xs/X); ym=-(1.1/X)*(1+(X+t2-xs)/(10*X)); dyp=-.1/X**2; dym=.11/X**2
    g,_=N.grad(xs+1j*yp); up=g.imag-dyp*g.real
    g,_=N.grad(xs+1j*ym); lo=g.imag-dym*g.real
    # interior: smallest |grad U| relative to slope scale
    mn=9e9
    for f in np.linspace(0,1,11):
        g,_=N.grad(xs+1j*(ym+f*(yp-ym))); mn=min(mn,np.abs(g).min())
    # wedge of the side crest up to 1.2 X
    xw=np.linspace(X+t2,1.2*X,150); hp=.1/X*(1-t2/X)+(xw-X-t2)/20; hm=1.1/X+(xw-X-t2)/20
    g,_=N.grad(xw+1j*hp); wp=g.imag-g.real/20; g2,_=N.grad(xw-1j*hm); wm=g2.imag+g2.real/20
    print('X=%d fac=%.1f  neck: max outward at upper side %.3e, min inward at lower side %.3e, min|grad U|*X = %.4f | wedge: %.3e, %.3e'%(X,fac,up.max(),lo.min(),mn*X,wp.max(),wm.min()))
