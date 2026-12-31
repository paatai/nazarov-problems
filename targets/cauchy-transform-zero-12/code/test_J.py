# Curated by Paata Ivanisvili
# Outside of the disc |w-1|<r: range of J=c1*c2/kappa = -c1*f0, f(w)=w+c1 w^2+.. at 0, f(w)=f1*w+f0+.. at oo (case C: J=1 wanted).
import numpy as np, sys
from scipy.optimize import minimize
from test_disc1_lib import slitmap,jinv,add,sc
def J(par,r,n):
    z=(-1/r+0j,1/r,0); a=1/r; b=-1/r+0j
    for k in range(n):
        al=par[2*k]; h=abs(par[2*k+1]); s=h*h/(1+h); z=slitmap(z,al,h); a,b=(1+s/4)*a,(1+s/4)*b+s/2*np.exp(1j*al)
    t=np.tanh(abs(par[2*n]))*np.exp(1j*par[2*n+1]); F=add(z,sc(jinv(z),t))
    f1=F[1]; return -(F[2]/f1)*((b-F[0])/f1)
rng=np.random.default_rng(2)
for r in (.5,.8,.95):
    pts=[]; n=6
    for th in np.arange(12)*np.pi/6:
        best=None
        for tr in range(8):
            x0=np.empty(2*n+2); a=rng.uniform(0,6.28); x0[0:2*n:2]=a+np.linspace(0,rng.uniform(-3,3),n); x0[1:2*n:2]=rng.exponential(.4,n); x0[2*n]=1.; x0[2*n+1]=rng.uniform(0,6.28)
            q=minimize(lambda x:-(np.exp(-1j*th)*J(x,r,n)).real,x0,method='BFGS',options={'maxiter':120})
            if best is None or -q.fun>best[0]: best=(-q.fun,J(q.x,r,n))
        pts.append(best)
    H=np.array([p[0] for p in pts]); w=H[:6]+H[6:]
    print('r',r,'support function in 12 directions',np.round(H,4)); print('   widths in 6 directions',np.round(w,4),' extreme points',np.round([p[1] for p in pts][:7],3))
