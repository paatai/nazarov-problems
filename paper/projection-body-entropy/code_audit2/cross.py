# Curated by Paata Ivanisvili
# cross-check of counter_S.py against the spectral method of the integrator's program (d=3)
import sys; sys.path.insert(0,'.')
import numpy as np
from counter_S import run,bump,panels,graded,profile,Sval
src=open('../integration/n108/paper/projection-body-entropy/code/test_monotone_revolution.py').read().split("bad=0;tot=0")[0]
exec(src)
s=setup(3,Lmax=600,n=1200);t=s['t']
rho=lambda x:.05+(1-x*x)**4
for eps in (0.3,0.15):
    mass=1.0
    r=run(rho,mass,eps)
    f=rho(t)+mass*bump(np.arccos(np.abs(t)),eps)
    h2,g,a2,b2=cosine(s,f)            # h_L/const, f_L/const^2
    print('eps',eps,'S(PiK): 1d-quadrature',r[1],' spectral',S(s,h2,g)-2*np.log(4*np.pi/3))
    # S(K) through h_K: K from f by the profile; compare with zonoid check: K0=Z(f) has density g, so the profile of g must give h2
    phi,w=panels(np.unique(np.concatenate([np.linspace(0,np.pi/4,12),graded(np.pi/4,np.pi/2,np.pi/2,eps)])))
    order=np.argsort(np.arccos(np.clip(t,-1,1)));
    gi=np.interp(phi,np.arccos(np.clip(t[order],-1,1)),g[order]);rr,z,h=profile(phi,w,gi)
    hi=np.interp(phi,np.arccos(np.clip(t[order],-1,1)),h2[order]);print('  profile(h from density) against spectral h: max rel. difference %.2e'%np.max(abs(h/hi-1)))
    print('  S(K) by profile',r[0],' S(K)-S(PiK)',r[0]-r[1])
