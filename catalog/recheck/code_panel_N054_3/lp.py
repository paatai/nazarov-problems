# Curated by Paata Ivanisvili
# Key step: if nu >= 0, nu != 0 on a simple real-analytic arc G has K(x) = int Im(tau(x)/(x-w)) dnu(w) = 0 for all x in G, then G is straight.
# Test: t* = min over probability vectors nu of max_x |K nu(x)|; t* must be 0 for a segment and > 0 for every curved arc.
import numpy as np
from scipy.optimize import linprog
def arc(name, N):
    s=np.linspace(-1,1,N)
    f={'segment':(lambda x:x+0j, lambda x:1+0*x, lambda x:0*x),
       'circle 1 rad':(lambda x:np.exp(.5j*x), lambda x:.5j*np.exp(.5j*x), lambda x:-.25*np.exp(.5j*x)),
       'y=.05x^3':(lambda x:x+.05j*x**3, lambda x:1+.15j*x**2, lambda x:.3j*x),
       'y=.5x^3':(lambda x:x+.5j*x**3, lambda x:1+1.5j*x**2, lambda x:3j*x),
       'y=2x^3':(lambda x:x+2j*x**3, lambda x:1+6j*x**2, lambda x:12j*x),
       'y=.3sin4x':(lambda x:x+.3j*np.sin(4*x), lambda x:1+1.2j*np.cos(4*x), lambda x:-4.8j*np.sin(4*x)),
       'y=.05sin9x':(lambda x:x+.05j*np.sin(9*x), lambda x:1+.45j*np.cos(9*x), lambda x:-4.05j*np.sin(9*x)),
       'y=x^3-.5x^2':(lambda x:x+1j*(x**3-.5*x**2), lambda x:1+1j*(3*x**2-x), lambda x:1j*(6*x-1))}[name]
    return f[0](s),f[1](s),f[2](s)
def tstar(name,N):
    z,z1,z2=arc(name,N); tau=z1/abs(z1); d=z[:,None]-z[None,:]; np.fill_diagonal(d,1)
    k=(tau[:,None]/d).imag; np.fill_diagonal(k,((np.conj(z1)*z2).imag/abs(z1)**3)/2)
    A=np.block([[k,-np.ones((N,1))],[-k,-np.ones((N,1))]]); r=linprog(np.r_[np.zeros(N),1],A_ub=A,b_ub=np.zeros(2*N),A_eq=[np.r_[np.ones(N),0]],b_eq=[1],method='highs')
    curv=abs((np.conj(z1)*z2).imag/abs(z1)**3).max(); sv=np.linalg.svd(k/N,compute_uv=False)
    return r.fun,curv,sv[-1]
for n in ['segment','circle 1 rad','y=.05x^3','y=.5x^3','y=2x^3','y=.3sin4x','y=.05sin9x','y=x^3-.5x^2']:
    out=[tstar(n,N) for N in (100,200,400)]
    print('%-14s max curvature %7.3f   t* = %s   smallest singular value %.0e'%(n,out[-1][1],'  '.join('%.5f'%o[0] for o in out),out[-1][2]))
