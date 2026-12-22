"""One bump on the boundary of the half space (rho=1): D = {z > tau*B(x-q)}, q=(2,0), h_0 = x_1 z.
w = harmonic function in D with w = x_1 tau B(x-q) on the bump, w = 0 on the rest of the boundary (this is h_0 there), h_1 = h_0 - w.
w is represented as the Poisson integral of a density s on the disc |x-q|<1/2, z=0 (constant on small squares; the kernel is integrated exactly
with the solid angle of a square; this works for small tau only), and s is found from w = x_1 phi on the graph.
Printed: d_z w(0)/tau  (exact and first order formula (1/2 pi) int x_1 phi /|x|^3 dx), and the displacement psi of the zero of
g_1(t) = t - d_z w(t,0) in the direction of the bump (Section 4.4 / Lemma 5.1, Step 1), divided by tau."""
import numpy as np
from scipy.optimize import brentq
def B(r):
    t=np.clip((.5-r)/.25,0,1); f=lambda s: np.where(s>0,np.exp(-1/np.maximum(s,1e-9)),0); return f(t)/(f(t)+f(1-t))
def solid(dx,dy,z,h):
    """solid angle / (2 pi) of the square with centre (0,0) and side h seen from (dx,dy,z)"""
    s=0
    for sx in (1,-1):
        for sy in (1,-1):
            a,b=sx*h/2-dx,sy*h/2-dy; s=s+sx*sy*np.arctan2(a*b,z*np.sqrt(a*a+b*b+z*z))
    return s/(2*np.pi)
q=np.array([2.,0.])
for h in (.05,.025):
    X=np.arange(-.5+h/2,.5,h); xx,yy=np.meshgrid(X,X,indexing='ij'); m=np.hypot(xx,yy)<.5; P=np.c_[xx[m],yy[m]]+q; b0=B(np.hypot(xx,yy)[m])
    for tau in (.1,.05,.02,.01):
        phi=tau*b0; M=solid(P[:,None,0]-P[None,:,0],P[:,None,1]-P[None,:,1],np.maximum(phi,1e-12)[:,None],h); s=np.linalg.solve(M,P[:,0]*phi)
        dz=lambda t,s: (s*h*h/(2*np.pi*((P[:,0]-t)**2+P[:,1]**2)**1.5)).sum()
        psi=brentq(lambda t: t-dz(t,s),-.5,.5)
        print("h=%.3f tau=%.2f  d_z w(0)/tau=%.5f  first order %.5f   psi/tau=%.5f  max w on the graph/tau=%.3f"%(h,tau,dz(0,s)/tau,dz(0,P[:,0]*phi)/tau,psi/tau,(P[:,0]*phi).max()/tau))
