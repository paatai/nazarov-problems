# Curated by Paata Ivanisvili
import numpy as np
def V(X,c):
    u=X**3; t=u+c
    V0=6*X*(u-2*c)/t**2
    V1=-12*(u*u-7*c*u+c*c)/t**3
    V2=36*X**2*(u*u-16*c*u+10*c*c)/t**4
    return V0,V1,V2
import sympy as sp
Xs,cs=sp.symbols('X c')
Vs=6*Xs*(Xs**3-2*cs)/(Xs**3+cs)**2
V3=sp.lambdify((Xs,cs),sp.diff(Vs,Xs,3))
def energy(X,c):
    V0,V1,V2=V(X,c); v3=V3(X,c)
    p0=20*V0*V1-2*v3; p1=2*V2
    return -(2*V0*p0+3*V1*p1)/7
# param t with y=1: X=1-t, c=t^3 ; scale lambda so that quasi-norm=1
def state(t):
    X=1-t;c=t**3
    V0,V1,V2=V(X,c)
    E=energy(X,c)
    r=(abs(V0)**3+abs(V1)**2)**(1/6.)  # weight 1
    a0=V0/r**2;a1=V1/r**3
    ang=np.arctan2(np.sign(a1)*abs(a1)**(1.),a0)
    return ang,E/r**7,V0,V1,V2/r**4
ts=np.concatenate([-np.exp(np.linspace(8,-6,4000)),np.exp(np.linspace(-6,8,6000))])
A=np.array([state(t)[:2] for t in ts])
ang=np.unwrap(A[:,0])
print("angle at t=-inf",ang[0]," at t=+inf",ang[-1]," max",ang.max()," at t=",ts[ang.argmax()]," min",ang.min(), ts[ang.argmin()])
np.save('ang.npy',np.c_[ts,ang,A[:,1]])
# overlap sector
lo=ang[0]; hi=ang.max()-2*np.pi
print("sector",lo,hi)
i2=ang.argmax()
for th in np.linspace(min(lo,hi)+1e-3,max(lo,hi)-1e-3,12):
    res=[]
    for shift in (0,2*np.pi,-2*np.pi):
        g=ang-(th+shift)
        idx=np.where(g[:-1]*g[1:]<0)[0]
        for i in idx: res.append((ts[i],A[i,1]))
    print(round(th,4),[(round(a,3),round(b,5)) for a,b in res])
