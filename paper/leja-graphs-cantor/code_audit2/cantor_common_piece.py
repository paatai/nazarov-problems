# Curated by Paata Ivanisvili
# J_1 rho^2 of Lemma 4.5 (four corners, ratio 0.3), split by the level of the smallest common piece: saturation of the constants.
import sys; sys.path.insert(0,'/cursor/stores/bc-1e1b46d6-99db-5083-8790-16a4527f3ca5/exchange/n162_AUDIT_paper_gc_2_code')
import numpy as np, io, contextlib, time
with contextlib.redirect_stdout(io.StringIO()): import cantor_powers as C
def table(maps,n,M):
    z=np.array([0j]); r=np.array([1.0]); path=np.zeros((1,0),int)
    for l in range(n):
        path=np.vstack([np.hstack([np.full((len(path),1),k),path]) for k in range(len(maps))]); z=np.concatenate([a*z+b for a,b in maps]); r=np.concatenate([a*r for a,b in maps])
    N=len(z); G,_=C.green(z,.5*r,M); Gi=np.linalg.inv(G); m=Gi.sum(1); mu=m/m.sum(); J1=-(np.ones((N,N))-np.diag(1/mu)) @ Gi/mu[None,:]
    same=np.ones((N,N),bool); out=[]
    for l in range(n):
        nxt=same&(path[:,None,l]==path[None,:,l]); pm=(same*mu[None,:]).sum(1); sel=same&~nxt; q=np.where(sel,J1*pm[:,None]**2,np.nan)
        i,j=np.unravel_index(np.nanargmax(q),q.shape); out.append((np.nanmin(q),np.nanmax(q),''.join(map(str,path[i])),''.join(map(str,path[j])))); same=nxt
    return out
sq=lambda t:(0,t,1j*t,t*(1+1j))
for a in (.3,):
    for n in (2,3,4,5):
        t0=time.time(); T=table([(a,b) for b in sq(1-a)],n,4 if n<5 else 3); print('ratio',a,'level',n,' '.join(f'| common level {l}: [{x:.3f},{y:.0f}] {p},{q}' for l,(x,y,p,q) in enumerate(T)),'%.0fs'%(time.time()-t0),flush=True)
