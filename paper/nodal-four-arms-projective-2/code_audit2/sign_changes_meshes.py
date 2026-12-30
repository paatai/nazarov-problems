# Curated by Paata Ivanisvili
# n = 8: the same random functions on three triangulations; run it inside this folder
import os; os.environ['OMP_NUM_THREADS']='1'
import numpy as np,sys
src=open('sign_changes_steps.py').read()
src=src[:src.index('def main(')]
exec(src)
def setup(n,k):
    X,F=icosphere(k); B=basis(n,X); nv=len(X); key={tuple(np.round(x,7)+0.0):i for i,x in enumerate(X)}
    anti=np.array([key[tuple(np.round(-x,7)+0.0)] for x in X])
    E=np.unique(np.sort(np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1),axis=0); I,J=E.T
    def T(g):
        s=g>0; keep=s[I]==s[J]
        _,lab=connected_components(coo_matrix((np.ones(keep.sum(),dtype=np.int8),(I[keep],J[keep])),shape=(nv,nv)),directed=False)
        w=np.nonzero(lab==lab[anti])[0]; return 1 if s[w[0]] else -1
    return B,T
n=8; A=[setup(n,k) for k in (3,4,5)]; rng=np.random.default_rng(5); ts=np.linspace(0,np.pi,401); R=[]
import time; t0=time.time()
while time.time()-t0<100:
    a,b=rng.standard_normal(2*n+1),rng.standard_normal(2*n+1); r=[]
    for B,T in A:
        f,g=a @ B,b @ B; v=[T(np.cos(t)*f+np.sin(t)*g) for t in ts]; r.append(sum(x!=y for x,y in zip(v,v[1:])))
    R.append(r)
R=np.array(R); print(len(R),'samples; meshes 642, 2562, 10242 vertices:',R.mean(0),'+-',R.std(0)/len(R)**.5,'; mean differences to the finest:',(R-R[:,[2]]).mean(0),'+-',(R-R[:,[2]]).std(0)/len(R)**.5)
