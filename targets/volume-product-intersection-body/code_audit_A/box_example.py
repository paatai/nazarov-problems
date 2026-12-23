# Explicit bodies for which the inequality of Theorem B fails outside the isotropic position: boxes [-1,1]^2 x [-t,t] and octahedra with half-axes 1,1,t.
# Uses int A_{TK}^3 = |det T|^2 int A_K^3 and int A_{TK}^4 = |det T|^3 int |T^{-t}v| A_K(v)^4 dv, with sections of K computed exactly.
import numpy as np, bodies as B
U,W=B.sphere(400,800)
cube=np.array([[1,1,1],[1,1,-1],[1,-1,1],[1,-1,-1]],float)
for name,V,vol,surf in (('box',cube,8.,lambda t:8+16*t),('octahedron',np.eye(3),4/3,lambda t:8*.5*np.sqrt(1+2*t*t))):
    P,H=B.hull(V); A=B.area(P,H.simplices,U); i3=4*np.pi*(W@A**3)
    for t in (1,.5,.2,.1,.05,.02,2,5,20,50):
        i4=t**3*4*np.pi*(W@(np.sqrt(U[:,0]**2+U[:,1]**2+(U[:,2]/t)**2)*A**4)); Q=surf(t)**3*(t*t*i3)**4/(144*np.pi**2*(vol*t)**2*i4**3); print(f'{name:10s} t={t:<5}: S^3 (int A^3)^4/(144 pi^2 |K|^2 (int A^4)^3) = {Q:.4f}','' if Q>=1 else '  < 1: FAILS')
