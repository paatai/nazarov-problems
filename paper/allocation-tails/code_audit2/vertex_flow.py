# Lemma 5.3: exit sides of ascending curves for entrance heights |y| <= 6*lambda0 (the printed range is lambda0/4),
# exit abscissa, and the exit of the ascending separatrix when |ytilde| > lambda0/4. Evidence only.
import numpy as np
from scipy.integrate import solve_ivp
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from model_checks import P,dP,grad,saddle,r,xs
X1,Y1,X2=6.0,6.0,30.0
def flow(w0,l,ig2,sgn=1,T=60):
    f=lambda t,v: (lambda g:[sgn*g.real,sgn*g.imag])(grad(v[0]+1j*v[1],l,ig2))
    ev=[lambda t,v:v[1]-Y1,lambda t,v:v[1]+Y1,lambda t,v:v[0]+X1+1e-9 if sgn>0 else v[0]+X1]
    for e in ev: e.terminal=True
    ev[2].direction=-1
    S=solve_ivp(f,(0,T),[w0.real,w0.imag],events=ev,rtol=1e-10,atol=1e-13)
    return S.y[0,-1]+1j*S.y[1,-1],S.t[-1],S
lam0=0.01
for ig2 in (0.0,1e-3):
  for l in (-lam0,-0.3*lam0,0.0,0.3*lam0,lam0):
    s=saddle(l,ig2)
    # inner separatrix, downwards to Re=-X1
    e,t,_=flow(s-1e-6,l,ig2,-1); yt=e.imag
    up,_,_=flow(s+1e-6j,l,ig2); dn,_,_=flow(s-1e-6j,l,ig2)
    bad=0; tm=0; xr=[99,-99]
    for y in np.concatenate([np.linspace(-6*lam0,6*lam0,25),yt+np.array([1e-3,-1e-3,1e-5,-1e-5,1e-7,-1e-7])]):
        if abs(y-yt)<1e-12: continue
        e,t,_=flow(-X1+1j*y,l,ig2)
        ok=(e.imag>0)==(y>yt) and abs(abs(e.imag)-Y1)<1e-6 and float(xs)-0.1<=e.real<=X2-1
        bad+= (not ok); xr=[min(xr[0],e.real),max(xr[1],e.real)]
        tm=max(tm,t-np.log(1/abs(y-yt))/6)
    print(f"1/g^2={ig2:g} lambda={l:+.3f} ytilde={yt:+.5f} ({yt/lam0:+.2f} lambda0) wrong exits={bad} exit Re in [{xr[0]:.3f},{xr[1]:.3f}] sep exits {up.real:.3f}{up.imag:+.1f}i {dn.real:.3f}{dn.imag:+.1f}i  max(time-log(1/|y-yt|)/6)={tm:.2f}")
