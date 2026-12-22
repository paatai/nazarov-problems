"""Numerical checks for the audit of constructor_A2.md (evidence only; no proof depends on them).
A. Step 6.4: for |z| = 1 and an n-plane tau orthogonal to z, the Jacobian of the projection to T on tau is <= |z_N|.
B. Step 6.4: int_{W_0} |z_N| dH^n >= omega_n for surfaces W_0 in the unit sphere with boundary the unit sphere of T
   (n = 2; W_0 = graph over the disc with a random direction field theta: D -> S^{d-3}).
C. Theorem 11 for n = d-1 in the flat case and for a perturbed competitor: b mu(A) <= int_Y |grad u|.
D. Steps 3.1, 3.2 (combinatorial part) for a Cantor-type set: n(eps eps') >= n(8 eps) n(eps')."""
import numpy as np
from math import pi, gamma
rng=np.random.default_rng(5)
omega=lambda n: pi**(n/2)/gamma(n/2+1)

# A
worst=0; best=0
for n,d in((2,4),(2,5),(3,5),(3,6),(4,7),(5,9)):
    w=0; b=0
    for _ in range(4000):
        z=rng.normal(size=d); z[n:]*=rng.choice([1,.1,.01]); z/=np.linalg.norm(z)
        G=rng.normal(size=(d,n)); 
        if rng.random()<.5: G[n:]*=.05                       # planes close to T
        G-=np.outer(z,z@G); Q,_=np.linalg.qr(G)               # orthonormal basis of tau, tau orthogonal to z
        J=abs(np.linalg.det(Q[:n])); zN=np.linalg.norm(z[n:]); w=max(w,J/zN)
        # extremal plane: tau = z^perp in T + R z_N
        e=z.copy(); e[:n]=0; e/=np.linalg.norm(e); B=np.zeros((d,n+1)); B[:n,:n]=np.eye(n); B[:,n]=e
        P=B-np.outer(z,z@B); U,s,_=np.linalg.svd(P,full_matrices=False); b=max(b,abs(abs(np.linalg.det(U[:n,:n]))/zN-1))
    print(f'A. n={n} d={d}: max J/|z_N| = {w:.6f} (must be <= 1); extremal plane: | J/|z_N| - 1 | <= {b:.1e}')

# B
def surf(d,amp,N=400,M=400):
    r=(np.arange(N)+.5)/N; t=2*pi*(np.arange(M)+.5)/M; R,Th=np.meshgrid(r,t,indexing='ij')
    k=d-3; c=rng.normal(size=(k,6))*amp
    def F(x,y):
        s=np.sqrt(np.maximum(1-x*x-y*y,0)); m=np.stack([np.ones_like(x),x,y,x*y,x*x-y*y,x*x+y*y],-1)
        v=np.concatenate([np.ones(x.shape+(1,)),m@c.T],-1); v/=np.linalg.norm(v,axis=-1,keepdims=True)
        return np.concatenate([x[...,None],y[...,None],s[...,None]*v],-1)
    r=np.sin(pi/2*r); dr=pi/2*np.cos(pi/2*(np.arange(N)+.5)/N)/N; R,Th=np.meshgrid(r,t,indexing='ij'); W=(dr[:,None]*R)*(2*pi/M)
    x,y=R*np.cos(Th),R*np.sin(Th); h=1e-6*np.maximum(1-R*R,1e-9)
    Fx=(F(x+h,y)-F(x-h,y))/(2*h[...,None]); Fy=(F(x,y+h)-F(x,y-h))/(2*h[...,None])
    E=(Fx*Fx).sum(-1); G=(Fy*Fy).sum(-1); H=(Fx*Fy).sum(-1); A=np.sqrt(np.maximum(E*G-H*H,0)); zN=np.sqrt(np.maximum(1-x*x-y*y,0))
    return (A*zN*W).sum()
for d in(4,5,6):
    print(f'B. d={d}: int |z_N| / omega_2 = '+', '.join(f'{surf(d,a)/omega(2):.4f}' for a in(0,.3,1,3))+'  (amplitude 0: half sphere, value 1)')

# C: n=2, d=3, mu = H^2 on the plane, u = b|x_3|, b = 2 pi; competitor = graph over the unit disc
b=2*pi
N=600; r=(np.arange(N)+.5)/N; 
for h in(.05,.5,2):
    f=h*(1-r*r); df=-2*h*r; Y=(2*pi*r*np.sqrt(1+df*df)).sum()/N
    print(f'C. height {h}: b mu(A) = {b*pi:.4f} <= int_Y |grad u| = {b*Y:.4f}')

# D: Cantor-type set, class = all homothetic copies around its points
lv=9; pts=np.array([0.])
for k in range(lv): pts=np.concatenate([pts,pts+2*3.**(-k-1)])
pts=np.sort(pts)
def sep(P,e):
    c=0; last=-9
    for p in P:
        if p-last>=e-1e-12: c+=1; last=p
    return c
def nmin(e,radii=(1,1/3,.6,1/9,.2)):
    return min(sep(pts[np.abs(pts-x)<=R+1e-12],e*R) for R in radii for x in pts[::7])
ok=True
for e in(1/8,1/16,1/27):
    for e2 in(1/3,1/9,.2,.5):
        a,bb,c=nmin(e*e2),nmin(8*e),nmin(e2); ok&=a>=bb*c
print('D. n(eps eps\') >= n(8 eps) n(eps\') on a Cantor set, 12 pairs:',ok)
