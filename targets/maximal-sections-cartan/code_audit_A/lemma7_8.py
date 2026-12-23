# Curated by Paata Ivanisvili
# constructor_A2.md, Lemmas 7 and 8 on rough invariant bodies (evidence only; one-dimensional integrals, all m).  The meridian curve in the plane D is a convex polygon-like curve: h_K = max of finitely many
# support functions, that is, K is the convex hull of finitely many orbits (edges and focal cones, no smoothness), and bodies with oscillating r_0.
#   (a) int rho^n dsigma = (1/|S^n|) int_{dK} cos(alpha),  int |grad Phi|^2 dsigma = (1/|S^n|) int_{dK} |x|^{n-2} sin^2/cos   (2.2), both sides from independent parametrizations (position angle / normal angle)
#   (b) (6.2) for the hull of an orbit G u_p, 0 < p < pi/3: K = {x : <x,g u_q> <= ...}: int f1 dS_K computed from the volume: d V(K[d-1],L) by the numerical derivative of Vol(K + eps L), L = conv(G u_{pi/6}), h_L = f1.
import numpy as np
from math import pi
from numpy.polynomial.legendre import leggauss
xg,wg=leggauss(4000); th=pi/6*(1+xg); w=pi/6*wg
for m in (1,2,4,8):
    n=3*m+1; k=6; c=.85/(9*k*k-1); h=1+c*np.cos(3*k*th)+.01*np.cos(3*th); h1=-3*k*c*np.sin(3*k*th)-.03*np.sin(3*th); r0=h-9*k*k*c*np.cos(3*k*th)-.09*np.cos(3*th)
    r=[h+h1/np.tan(th-j*pi/3) for j in range(3)]; sK=r0*(r[0]*r[1]*r[2])**m; J=w*np.sin(3*th)**m; Z=J.sum(); al=np.arctan(h1/h); x=np.hypot(h,h1); pos=th+al
    from scipy.interpolate import CubicSpline
    R=CubicSpline(np.concatenate([[0],pos,[pi/3]]),np.concatenate([[1+c+.01],x,[1+c*np.cos(k*pi)-.01]])); rho=R(th); d1=R(th,1)
    print('m=%d: r_0 in [%.2f,%.2f] | int rho^n %.9f = %.9f | int |grad Phi|^2 %.7e = %.7e'%(m,r0.min(),r0.max(),(J*rho**n).sum()/Z,(J*sK*np.cos(al)).sum()/Z,(J*(rho**(n-2)*d1)**2).sum()/Z,(J*sK*x**(n-2)*np.sin(al)**2/np.cos(al)).sum()/Z))
    # hull of the orbit of u_p: h(theta) = cos(theta - p) on the chamber; L: h_L = cos(theta - pi/6); K + eps L is the hull-type body with h = cos(theta-p) + eps cos(theta-pi/6) = |v| cos(theta - arg v)
    p=.3; xs,ws=leggauss(60)
    def pieces(a): return [((b0+b1)/2+(b1-b0)/2*xs,(b1-b0)/2*ws) for b0,b1 in ((0,a),(a,pi/3))]
    def rad(v,t): a=np.arctan2(v[1],v[0]); l=np.hypot(*v); return np.where(t<a,l*np.cos(a)/np.cos(t),l*np.cos(pi/3-a)/np.cos(pi/3-t))
    Z2=sum((W*np.sin(3*t)**m).sum() for t,W in pieces(p))
    # Vol of conv(G v), v = (r cos a, r sin a) in the chamber: in the plane D it is the hexagon with the vertices W v; edges are orthogonal to the walls
    def vol(v): return sum((W*np.sin(3*t)**m*rad(v,t)**(n+1)).sum() for t,W in pieces(np.arctan2(v[1],v[0])))/Z2/(n+1)
    v=np.array([np.cos(p),np.sin(p)]); q=np.array([np.cos(pi/6),np.sin(pi/6)]); e=1e-3; D=lambda e:(vol(v+e*q)-vol(v-e*q))/(2*e); dV=(4*D(e/2)-D(e))/3
    R2=sum((W*rad(v,t)**n*3*m*np.sin(2*t+pi/6)*np.sin(3*t)**(m-1)).sum() for t,W in pieces(p))/Z2/n
    print('      hull of one orbit (no smoothness): d V(K[d-1],L) = d/de Vol(K+eL) = %.11f, int_K Delta f1 = %.11f (both divided by |S^n|)'%(dV,R2))
