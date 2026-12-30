# Curated by Paata Ivanisvili
import numpy as np, cvxpy as cp, sys, time
s=sys.argv[1]; z=np.load('/tmp/w/four_%s.npz'%s); M=z['M']; Q=z['Q']; nu=M.shape[0]; K=M.shape[1]-1
# precondition the coefficients: orthonormalise with respect to block 0 (Frobenius)
G=M.reshape(nu,-1); g=np.linalg.svd(G,full_matrices=False); T=g[0]/g[1][None,:]; keep=g[1]>1e-9*g[1][0]; T=T[:,keep]
MN=np.tensordot(T.T,M,1); QN=T.T @ Q.T; QN=QN.T
print('nu',nu,'kept',keep.sum(),'cond',g[1][0]/g[1][keep][-1])
tr=np.array([[np.trace(MN[j,k]) for k in range(K+1)] for j in range(MN.shape[0])])
# reference: flux of single basis functions with trace 1
one=np.array([np.linalg.norm(Q[:,j])/np.trace(M[j,0]) for j in range(nu)]); print('flux/trace of single functions: min %.3g median %.3g'%(one.min(),np.median(one)))
x=cp.Variable(MN.shape[0]); cons=[tr[:,0] @ x==1]
for k in range(K+1):
    G=MN[:,k]; r=G.shape[1]; ex=cp.reshape(G.reshape(G.shape[0],-1).T @ x,(r,r),order='F'); cons.append((ex+ex.T)/2>>0)
sc=one.min(); pr=cp.Problem(cp.Minimize(cp.norm(QN @ x/sc,2)),cons); t=time.time()
try: pr.solve(solver=cp.CLARABEL)
except Exception as e:
    print('clarabel failed',e); pr.solve(solver=cp.SCS,eps=1e-7,max_iters=40000)
print('min flux/(best single) =',pr.value,pr.status,'time',round(time.time()-t))
xs=x.value
for k in range(K+1): ev=np.linalg.eigvalsh(np.tensordot(xs,MN[:,k],1)); print(k,'eig min %.2e max %.2e'%(ev[0],ev[-1]))
