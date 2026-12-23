# Curated by Paata Ivanisvili
# Consistency with targets/lipschitz-cone-nodal-count: smallest change delta of the half-angle of a circular cone (from pi/2) that reverses the order of the two exponents used in a stage,
# (a) nu(Z_j)>nu(S_j) in the cone pi/2-delta (degree N=2j+1 -> N+1), (b) nu(S_j)>nu(Z_{j+1}) in the cone pi/2+delta (N=2j+2 -> N+1).  Theorem 1 requires slope*degree >= const.
# Exponents from a finite-volume discretization of the Sturm-Liouville problem on (0,gamma) with Richardson extrapolation (floating point, illustration).
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
def lam(m,j,g,n):
    h=g/n; th=(np.arange(n)+.5)*h; s=np.sin(th); f=np.sin(np.arange(n+1)*h)
    a=(f[1:]+f[:-1])/h**2/s+m*m/s**2; a[-1]+=f[-1]/h**2/s[-1]
    return eigh_tridiagonal(a,-f[1:-1]/h**2/np.sqrt(s[1:]*s[:-1]),select='i',select_range=(j,j),eigvals_only=True)[0]
def nu(m,j,g,n=3000):
    l=(4*lam(m,j,g,2*n)-lam(m,j,g,n))/3; return -.5+np.sqrt(.25+l)
print('control: nu at pi/2 minus (m+2j+1):',['%.1e'%(nu(m,j,np.pi/2)-(m+2*j+1)) for m,j in ((0,0),(0,20),(41,0),(5,7))],
      ' values of the companion (54.50, 53.03; 51.38, 49.80):',np.round([nu(0,25,np.pi/2-.1),nu(51,0,np.pi/2-.1),nu(51,0,np.pi/2+.1),nu(0,26,np.pi/2+.1)],2))
for w in 'ab':
    for j in (3,6,12,25,50,100,200):
        N=2*j+1 if w=='a' else 2*j+2; sg=-1 if w=='a' else 1; A,B=((0,j),(2*j+1,0)) if w=='a' else ((2*j+1,0),(0,j+1))
        n=max(3000,40*N); g=lambda d:nu(*A,np.pi/2+sg*d,n)-nu(*B,np.pi/2+sg*d,n); ds=np.linspace(.5/N,min(.6,8/N),40); v=[g(d) for d in ds]; i=next((i for i in range(39) if v[i]<0<=v[i+1]),None)
        if v[0]>=0: print('reversal below .5/N ??',w,j); continue
        if i is None: print('(%s) degree N=%3d: no reversal for delta<=%.2f'%(w,N,ds[-1])); continue
        d=brentq(g,ds[i],ds[i+1],xtol=1e-6); print('(%s) degree N=%3d: delta_crit=%.5f, slope*degree=%.4f (limit pi/2=1.5708), tan(delta)*mu_N=%.3f'%(w,N,d,np.tan(d)*N,np.tan(d)*(2*N+4)*np.log(2)))
