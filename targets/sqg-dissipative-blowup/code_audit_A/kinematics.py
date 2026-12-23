# Curated by Paata Ivanisvili
# Audit A.  (1) the frame identities (7.4), (7.12) for a random trace-free M(t);  (2) facts (F1)-(F3): growth of |v| for the
# system (7.14) with r=L^-22 e^{hs}, h=lambda L^-12, S=8 Gamma/h, for increasing L, in the scaled time s=L^12 sigma, z=L^-11 zeta.
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(1)
# (1)
c=rng.normal(size=(3,4)); 
def M(t):
    a,b,d=(c[i,0]+c[i,1]*np.sin(2*t+c[i,2])+c[i,3]*t for i in range(3)); return np.array([[a,b],[d,-a]])
sol=solve_ivp(lambda t,v:M(t)@v,(0,2),[1,0],rtol=1e-12,atol=1e-14,dense_output=True)
def frame(t):
    v=sol.sol(t); g=np.linalg.norm(v); e=v/g; O=np.column_stack([e,[-e[1],e[0]]]); return g,O
err=0; w=.3
for t in np.linspace(.1,1.9,7):
    e=1e-5
    def flow_coord(t0,dt,z):   # zeta=O^t z/delta along dz/dt=Mz
        k=solve_ivp(lambda s,y:M(s)@y,(t0,t0+dt),z,rtol=1e-13,atol=1e-15).y[:,-1]; g,O=frame(t0+dt); return O.T@k*g/w
    z=rng.normal(size=2); g,O=frame(t)
    d=(flow_coord(t,e,z)-flow_coord(t,-e,z))/(2*e)
    gam=O[:,0]@M(t)@O[:,0]; m=O[:,0]@M(t)@O[:,1]+O[:,1]@M(t)@O[:,0]; X,Y=O.T@z*g/w
    err=max(err,abs(d[0]-(2*gam*X+m*Y)),abs(d[1]))
print('(7.4): d/dt (X,Y) = (2 gamma X+mY, 0), max error %.1e'%err)
# (7.12)
err=0; N=rng.normal(size=(2,2)); N[1,1]=-N[0,0]
def M2(t): g,O=frame(t); return M(t)+3*np.cos(t)*O@N@O.T
s2=solve_ivp(lambda t,v:M2(t)@v,(0,2),[1,0],rtol=1e-12,atol=1e-14,dense_output=True)
def vrel(t): g,O=frame(t); return O.T@s2.sol(t)/g
for t in np.linspace(.1,1.9,7):
    e=1e-5; d=(vrel(t+e)-vrel(t-e))/(2*e); g,O=frame(t)
    gam=O[:,0]@M(t)@O[:,0]; m=O[:,0]@M(t)@O[:,1]+O[:,1]@M(t)@O[:,0]
    err=max(err,np.abs(d-(np.array([[0,m],[0,-2*gam]])+3*np.cos(t)*N)@vrel(t)).max())
print('(7.12): max error %.1e'%err)
# (2)
def grow(L,Gam,seed,lam=.62,cs=.5,Cs=1.,tau=1/(4+4*.65)):
    rg=np.random.default_rng(seed); ph=rg.uniform(0,6,6)
    S=8*Gam/lam         # in units of L^12
    r=lambda u:np.exp(lam*u)            # r L^22
    b=lambda u:cs+(Cs-cs)*(.5+.5*np.sin(3*u+ph[0]))
    k=lambda u:cs+(Cs-cs)*(.5+.5*np.sin(2*u+ph[1]))      # C_21=k r
    a=lambda u:Cs*np.sin(5*u+ph[2])                      # C_11=-C_22=a r
    def f(u,y):          # zeta=L^11 z ; ell=log v1
        z=y[0]; rr=r(u)
        return [L*(k(u)*rr-b(u)*z*z)-2*a(u)*rr*z*L**-10+0*z, L*b(u)*z+a(u)*rr*L**-10]
    so=solve_ivp(f,(-S,0),[0.,0.],method='LSODA',rtol=1e-9,atol=1e-12,dense_output=True)
    y=so.sol; ell=lambda u:y(u)[1]+.5*np.log1p((y(u)[0]*L**-11)**2)
    us=np.linspace(-S,0,20001); e=np.array([ell(u) for u in us]); run=np.minimum.accumulate(e[::-1])[::-1]
    drop=(e-run).max()   # largest later loss of log|v|
    tt=np.linspace(-1.5*tau,0,50); zz=[y(u)[0] for u in tt]
    return ell(0)-ell(-1.75*tau),ell(0)-ell(-S),drop,min(zz),max(zz)
print('L, log|v(0)|/|v(u)| over L for u=-(7/4)tau L^12 and u=-S;  largest loss;  range of L^11 z on the last (3/2)tau L^12')
for L in (30,100,300,1000,3000):
    R=[grow(L,L/.05,s) for s in range(3)]
    print(L,' '.join('%.3f %.3f %.1e [%.2f,%.2f];'%(q[0]/L,q[1]/L,q[2],q[3],q[4]) for q in R))
