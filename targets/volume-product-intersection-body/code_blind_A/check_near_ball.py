# Second variation of log[ s^3 (mean a^3)^4 / (v^2 (mean a^4)^3) ] at the ball for rho = 1 + eps P_l(cos theta), against
# (3 l(l+1)/2 - 3 - 24 P_l(0)^2) ||phi||^2, ||P_l||^2 = 1/(2l+1).  Information only.
import numpy as np
from numpy.polynomial import legendre as L
x,w=L.leggauss(400); w=w/2; ps=(np.arange(2000)+.5)*np.pi/2000
def val(l,e):
    P=np.zeros(l+1); P[l]=1; f=lambda t:1+e*L.legval(t,P); d=e*L.legval(x,L.legder(P))*np.sqrt(1-x**2)          # derivative in theta, up to sign
    r=f(x); s=w@(r*np.sqrt(r**2+d**2)); v=w@r**3
    a=np.array([np.mean(f(np.sqrt(1-t*t)*np.cos(ps))**2) for t in x])                                           # great circle orthogonal to u, <u,e>=t
    return 3*np.log(s)+4*np.log(w@a**3)-2*np.log(v)-3*np.log(w@a**4)
for l in (2,4,6,8):
    P0=L.legval(0,np.eye(l+1)[l]); th=(1.5*l*(l+1)-3-24*P0**2)/(2*l+1); e=1e-3
    print(f'l={l}: numerical {(val(l,e)+val(l,-e))/(2*e*e):.5f}   formula {th:.5f}')
