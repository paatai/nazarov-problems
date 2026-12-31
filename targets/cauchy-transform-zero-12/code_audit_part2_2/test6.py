# Curated by Paata Ivanisvili
# Test 6: for an embedding with Z = q_1+O(q_1^2): U(Z(u,v)) = u+k_0, k_0 = int_{w not 0} min(0,log|w|)dnu, and |Z(u,v)| >= e^{(u-K)/m}-1 with
# K = (m-m_1)log^+(4e^{-b/m_1}). Line example: atom at 0, intervals [a,b], [-d,-c] (level 0, isolated at b=0), scaled by 1/A.
import numpy as np
from test1 import two
pi=np.pi
xg,wg=np.polynomial.legendre.leggauss(400)
for (a,b,d) in ((1.,2.,3.),(1.,4.,2.),(1.,1.3,5.),(1.,20.,30.)):
    c,m1,mr,ml,A,C1=two(a,b,d)
    t=(xg+1)/2*pi; w=wg/2*pi
    def dens(x): return np.abs(1/x*np.sqrt(np.abs((x-a)*(x+c)/((x-b)*(x+d)))))/pi
    x1=(a+b)/2+(b-a)/2*np.cos(t); g1=dens(x1)*(b-a)/2*np.sin(t)*w
    x2=-(c+d)/2+(d-c)/2*np.cos(t); g2=dens(x2)*(d-c)/2*np.sin(t)*w
    X=np.concatenate([x1,x2])/A; W=np.concatenate([g1,g2])
    U=lambda z: m1*np.log(abs(z))+np.sum(W*(np.log(np.abs(z-X))-np.maximum(0,np.log(np.abs(X)))))
    k0=np.sum(W*np.minimum(0,np.log(np.abs(X))))
    K=(1-m1)*np.log(4.)
    # u at the points iy: u = Re int F; at the end a u = 0, so compare U(a/A) with k0
    print("a,b,d=%g %g %g: mass %.6f, U(a)=%.6f, U(-c)=%.6f, k_0=%.6f, -K=%.6f"%(a,b,d,m1+W.sum(),U(a/A*(1-1e-9)),U(-c/A*(1-1e-9)),k0,-K))
