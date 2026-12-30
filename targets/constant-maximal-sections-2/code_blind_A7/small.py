# Curated by Paata Ivanisvili
import numpy as np
# 1) d=4, p = Re (theta.zeta0)^3: the cos(6t)-coefficient of V_p at u=(r cos t, r sin t, sqrt(1-r^2), 0) must be beta_3 r^6/2,
#    beta_3 = 9*4*pi*(1/5-1/9) = 16 pi/5
gz,gw=np.polynomial.legendre.leggauss(24); ph=2*np.pi*np.arange(48)/48
Zs=np.array([[np.sqrt(1-z*z)*np.cos(f),np.sqrt(1-z*z)*np.sin(f),z] for z in gz for f in ph]); W=np.repeat(gw,48)*2*np.pi/48
def V4(u):
    Q,_=np.linalg.qr(np.column_stack([u,np.eye(4)[:,[0,2,3]]+1e-3*np.arange(12).reshape(4,3)])); th=Zs @ Q[:,1:4].T
    s=th[:,0]+1j*th[:,1]; du=np.real(3*s**2*(u[0]+1j*u[1])); return W @ du**2-(W @ du)**2/(4*np.pi)
for r in (1.0,0.8,0.5):
    t=2*np.pi*np.arange(32)/32; v=np.array([V4(np.array([r*np.cos(a),r*np.sin(a),np.sqrt(1-r*r),0])) for a in t])
    print('d=4 r=%.1f coefficient %.10f expected %.10f'%(r,2*np.mean(v*np.cos(6*t)),16*np.pi/5*r**6/2))
# 2) d=3, formula (1.1) on the circle u perp e for phi = theta1^2 theta3 + 0.7 theta1 theta2^2 - 0.3 theta2 theta3^2
def grad(x): a,b,c=x; return np.array([2*a*c+0.7*b*b, 1.4*a*b-0.3*c*c, a*a-0.6*b*c])
N=4000
for al in (0.3,1.1,2.5):
    u=np.array([np.cos(al),np.sin(al),0.]); t=2*np.pi*np.arange(N)/N; q=np.array([-u[1],u[0],0.])
    x=np.outer(np.cos(t),[0,0,1.])+np.outer(np.sin(t),q); du=np.array([grad(y) @ u for y in x]); V=2*np.pi*np.var(du)
    th=np.pi*(np.arange(N)+.5)/N; be=al+np.pi/2; y=np.array([np.sin(th)*np.cos(be),np.sin(th)*np.sin(be),np.cos(th)]).T
    b=np.array([-np.sin(be),np.cos(be),0.]); g=np.array([grad(w) @ b for w in y]); print('d=3 alpha=%.1f V=%.10f (1.1)=%.10f'%(al,V,2*np.pi*np.var(g)))
