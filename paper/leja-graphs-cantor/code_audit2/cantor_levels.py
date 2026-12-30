# Curated by Paata Ivanisvili
# Do the bounds of J_1 rho^2 and the admissible exponent s of Lemma 4.10 saturate with the level n of the finite model? (see cantor_powers.py)
import numpy as np, io, contextlib
with contextlib.redirect_stdout(io.StringIO()): import cantor_powers as C
def data(maps,n,M):
    z=np.array([0j]); r=np.array([1.0]); path=np.zeros((1,0),int)
    for l in range(n):
        path=np.vstack([np.hstack([np.full((len(path),1),k),path]) for k in range(len(maps))]); z=np.concatenate([a*z+b for a,b in maps]); r=np.concatenate([a*r for a,b in maps])
    N=len(z); G,_=C.green(z,.5*r,M); m=np.linalg.solve(G,np.ones(N)); mu=m/m.sum(); L=(np.ones((N,N))-np.diag(1/mu)) @ np.linalg.inv(G); off=~np.eye(N,dtype=bool)
    rho=np.zeros((N,N)); same=np.ones((N,N),bool); child=9
    for l in range(n+1):
        if l: same=same&(path[:,None,l-1]==path[None,:,l-1])
        new=(same*mu[None,:]).sum(1)
        if l: child=min(child,(new/old).min())
        old=new; rho=np.where(same,new[:,None],rho)
    S=np.sqrt(mu)[:,None]*L/np.sqrt(mu)[None,:]; w,U=np.linalg.eigh((S+S.T)/2); w=np.maximum(w,0); w[0]=0
    def neg(s):
        P=(U*w**(1+s)) @ U.T; J=-(P/np.sqrt(mu)[:,None])/np.sqrt(mu)[None,:]; return (J*rho**(2+s))[off].min()
    q=((-L/mu[None,:])*rho**2)[off]; lo,hi=0.0,1.0
    for _ in range(9):
        c=(lo+hi)/2
        if neg(c)>0: lo=c
        else: hi=c
    return N,child,q.min(),q.max(),lo
sq=lambda t:(0,t,1j*t,t*(1+1j))
for name,maps,ns in (('four corners 0.3',[(.3,b) for b in sq(.7)],(1,2,3,4,5)),('four corners 0.2',[(.2,b) for b in sq(.8)],(1,2,3,4,5)),('four corners 0.1',[(.1,b) for b in sq(.9)],(1,2,3,4,5)),('middle thirds',[(1/3,0),(1/3,2/3)],(2,4,6,8,10))):
    for n in ns:
        N,c,a,b,s=data(maps,n,4 if len(maps)**n<900 else 3); print(f'{name}: level {n}, N={N:5d}, min mu(child)/mu(parent)={c:.4f}, J_1 rho^2 in [{a:.4f},{b:8.1f}], J>0 for s<{s:.3f}',flush=True)
