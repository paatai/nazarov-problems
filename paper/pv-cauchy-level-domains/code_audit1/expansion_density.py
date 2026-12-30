# Curated by Paata Ivanisvili
# Section 1.6, displayed limit: (U(x+ry)-U(x))/r -> pi g(x) dist(y,l) + Re(y C(nu)(x)) in L^1(|y|<1), for a density on a curve
# with C(nu)(x) != 0. Curve z(s) = s + i(0.4 s^2 - 0.3 s^3), -1 < s < 1, density (1+s/2) with respect to length, x = z(0.3).
# Also: asymmetry of the level domain D_t(x) at small scale, which must not tend to 0 when C(nu)(x) != 0.
import numpy as np
gl,gw=np.polynomial.legendre.leggauss(20)
s0=0.3; cuts=np.concatenate([[-1],s0-1.3*2.0**-np.arange(0,20),(s0+0.7*2.0**-np.arange(0,20))[::-1]]); cuts=np.unique(np.round(cuts,15))
S=np.concatenate([(a+b)/2+(b-a)/2*gl for a,b in zip(cuts[:-1],cuts[1:])]); W=np.concatenate([(b-a)/2*gw for a,b in zip(cuts[:-1],cuts[1:])])
z=lambda s: s+1j*(0.4*s**2-0.3*s**3); dz=lambda s: 1+1j*(0.8*s-0.9*s**2); g=lambda s: 1+s/2
x=z(s0); w=z(S)-x; m=W*g(S)*np.abs(dz(S)); tau=dz(s0)/abs(dz(s0))
# principal value: subtract g tau^{-1} ds/(s-s0) analytically
f=g(S)*np.abs(dz(S))/w-(g(s0)*abs(dz(s0))/dz(s0))/(S-s0)
C=-(np.sum(W*f)+(g(s0)*abs(dz(s0))/dz(s0))*np.log((1-s0)/(1+s0)))
print('C(nu)(x) = %.6f%+.6fi'%(C.real,C.imag))
rng=np.random.default_rng(1); Y=np.sqrt(rng.uniform(0,1,3000))*np.exp(2j*np.pi*rng.uniform(0,1,3000))
for r in [1e-1,1e-2,1e-3,1e-4]:
    # the nodes are refined geometrically at s0 only; near x+ry the logarithm is integrated on a second graded mesh
    err=[]
    for y in Y[:400]:
        c=s0+r*(y/tau).real/abs(dz(s0)); c=min(max(c,-0.999),0.999)
        k=np.unique(np.concatenate([[-1,1,s0],c-(c+1)*2.0**-np.arange(0,40),c+(1-c)*2.0**-np.arange(0,40),s0-(s0+1)*2.0**-np.arange(0,40),s0+(1-s0)*2.0**-np.arange(0,40)]))
        a,b=k[:-1,None],k[1:,None]; ss=(a+b)/2+(b-a)/2*gl[None]; ww=(b-a)/2*gw[None]*g(ss)*np.abs(dz(ss))
        d=z(ss)-x; v=np.sum(ww*np.log(np.abs(1-r*y/d)))/r
        err.append(abs(v-(np.pi*g(s0)*abs((y/tau).imag)+(y*C).real)))
    print('r = %g: mean of |difference| over |y|<1: %.5f'%(r,np.mean(err)))
a=np.pi*g(s0); q=C*tau; n=700                                         # limit domain a|y2| + Re(q y) < 1 in the coordinates of the tangent
X=np.linspace(-8/a,8/a,2*n+1); XX,YY=np.meshgrid(X,X); V=a*np.abs(YY)+(q*(XX+1j*YY)).real; D=V<1
h=1/abs(max(abs(a-q.imag),abs(a+q.imag),0)+0) ; h=min(1/np.hypot(q.real,a-q.imag),1/np.hypot(q.real,a+q.imag))
B=np.hypot(XX,YY)<4*h; dA=(X[1]-X[0])**2
print('limit domain: a_4 = %.4f (0 only if C(nu)(x) = 0)'%(np.sum((D^D[::-1,::-1])&B)*dA/h**2))
