# Curated by Paata Ivanisvili
# Numerical tests: concavity (3.5) also near the walls; (4.2) for the unit ball; Lemma 2.5 by Monte Carlo; both sides of the divergence step
import numpy as np
from math import gamma,pi
rng=np.random.default_rng(3)
def ups(X,Y): return abs(X**2-Y**2)*(abs(X)**3-abs(Y)**3)*np.minimum(X**2,Y**2)
def Us(v): X,Y,Z=v.T; return ups(X,Y)+ups(Y,Z)+ups(Z,X)
def Pi(v): X,Y,Z=v.T; return (X**2-Y**2)*(X**2-Z**2)*(Y**2-Z**2)
def g(v):                                             # from (3.6) in the chamber, stable near the walls
    a=np.sort(abs(v),axis=1)[:,::-1]; X,Y,Z=a.T; Q=Y**4+Y**3*Z+Y**2*Z**2+Y*Z**3+Z**4
    return X-Y**2*Z**2/((X+Y)*(X**2-Z**2))-Q/((Y+Z)*(X**2-Z**2))
def grad(v,h=1e-6): return np.stack([(g(v+h*e)-g(v-h*e))/(2*h) for e in np.eye(3)],1)
def chamber(n,walls):
    a=np.sort(abs(rng.normal(size=(n,3))),axis=1)[:,::-1].copy()
    if walls: a[:,1]=np.where(rng.random(n)<.4,a[:,0]*(1-10**rng.uniform(-4,-1,n)),a[:,1]); a[:,2]=np.where(rng.random(n)<.4,a[:,1]*(1-10**rng.uniform(-4,-1,n)),a[:,2]*10**rng.uniform(-4,0,n))
    a[:,2]*=rng.choice([-1,1],n); a/=np.linalg.norm(a,axis=1)[:,None]
    bad=(a[:,0]-a[:,1]<1e-5)|(a[:,1]-abs(a[:,2])<1e-5)      # the difference quotient (step 1e-6) must not cross a wall
    a[bad]=[.8,.6*.8,.6*.6]; return a
v=chamber(1000,False); print('g = Upsilon#/Pi:',abs(g(v)-Us(v)/Pi(v)).max())
worst=-9; far=-9
for wl in (False,True):
    for _ in range(40):
        x=chamber(20000,wl); n=chamber(20000,wl); d=g(n)-(n*grad(x)).sum(1); worst=max(worst,d.max()); m=np.linalg.norm(x-n,axis=1)>.05; far=max(far,(d[m]/np.linalg.norm(x-n,axis=1)[m]**2).max())
print('(3.5): largest g(nu)-<nu,grad g(x)> =',worst,'; for |x-nu|>0.05 divided by |x-nu|^2:',far)
# grids on S(t)
nz,nt=400,1440; zt,wz=np.polynomial.legendre.leggauss(nz); Z=zt; th=(np.arange(nt)+.5)*2*pi/nt
R=np.sqrt(1-Z**2); P=np.stack([np.outer(R,np.cos(th)).ravel(),np.outer(R,np.sin(th)).ravel(),np.repeat(Z,nt)],1); Wt=np.repeat(wz,nt)*2*pi/nt
k14=pi**7/gamma(8); s14=2*pi**7.5/gamma(7.5); cE=s14/(Wt @ Pi(P)**2); print('c_E =',cE,' integral of g over S(E) =',cE*(Wt @ (Pi(P)*Us(P))),' formula 3 c_E I10/84 J:',3*cE*(63*pi/256)/84*(64/63-26*2**.5/105))
for _ in range(4):
    u=chamber(1,False)[0]; lhs=Pi(u[None])[0]*k14; rhs=6/5*cE*(Wt @ (Pi(P)*abs(P @ u)**5))/14        # int_0^1 r^{6+5+2} dr = 1/14
    print('(4.2) for the ball:',lhs,rhs)
# Lemma 2.5, phi(t)=t^8 and |t|: Haar measure by QR
def haar(n):
    A=rng.normal(size=(n,4,4))+1j*rng.normal(size=(n,4,4)); q,r=np.linalg.qr(A); d=np.einsum('nii->ni',r); return q*(d/abs(d))[:,None,:]
C=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/2; import itertools
x=chamber(1,False)[0]; u=chamber(1,False)[0]; q=haar(400000); T=np.einsum('i,nji,j->n',C @ x,abs(q)**2,C @ u)
for name,phi,Phi in (('t^8',lambda t:t**8,lambda t:t**14/(14*13*12*11*10*9)),('|t|',abs,lambda t:abs(t)**7/5040)):
    s=0
    for w in itertools.permutations(range(4)):
        sg=np.linalg.det(np.eye(4)[list(w)]); s+=sg*Phi((C @ x)[list(w)] @ (C @ u))
    print('Lemma 2.5,',name,': Monte Carlo',phi(T).mean(),'+-',phi(T).std()/len(T)**.5,' formula',12/(Pi(x[None])[0]*Pi(u[None])[0])*s)
