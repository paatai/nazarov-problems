# Curated by Paata Ivanisvili
# Proposition 10.4: t_i >= 0 for Gaussian shapes mu_i (random covariances), random points and weights.
# The integral of mu log D is computed twice: with 20000 random points, as in the first version of this program,
# and with a 120 x 120 Gauss-Hermite rule. For n = 3 the rule is exact, because log D is then a quadratic polynomial.
import numpy as np
rng=np.random.default_rng(11)
gx,gw=np.polynomial.hermite_e.hermegauss(120); gw=gw/gw.sum()
Z=np.stack(np.meshgrid(gx,gx,indexing='ij'),-1).reshape(-1,2); ZW=np.outer(gw,gw).ravel()
def H(p): p=p[p>0]; return -(p*np.log(p)).sum()
res=[]
for trial in range(300):
    n=rng.integers(3,7); x=rng.normal(size=(n,3)); x/=np.linalg.norm(x,axis=1,keepdims=True); w=np.exp(rng.normal(size=n)*1.5)
    i=0; J=range(1,n)
    u=np.cross(x[i],[0.3,0.5,0.8]); u/=np.linalg.norm(u); v=np.cross(x[i],u)
    nn=[];rho=[]
    for j in J:
        c=np.cross(x[i],x[j]); s=np.linalg.norm(c); nn.append([np.dot(c,u)/s,np.dot(c,v)/s]); rho.append(w[j]*s)
    nn=np.array(nn);rho=np.array(rho)
    X=np.abs(nn[:,None,0]*nn[None,:,1]-nn[:,None,1]*nn[None,:,0])
    W=rho[:,None]*rho[None,:]*X; p=W.sum(1)/W.sum()
    L=rng.normal(size=(2,2))*np.exp(rng.normal(size=(2,1))); C=np.dot(L,L.T)+1e-3*np.eye(2)
    Hmu=1+np.log(2*np.pi)+.5*np.log(np.linalg.det(C)); var=np.einsum('ja,ab,jb->j',nn,C,nn); Hj=.5*np.log(2*np.pi*np.e*var)
    M=np.log(rho[:,None]*rho[None,:]*X**2+1e-300)-np.log(2)
    def logD(xi):
        lg=-np.dot(xi,nn.T)**2/2/var-.5*np.log(2*np.pi*var)
        E=lg[:,:,None]+lg[:,None,:]+M[None]; E=E.reshape(len(xi),-1); m=E.max(1); return m+np.log(np.exp(E-m[:,None]).sum(1))
    base=2*H(p)+(p*np.log(rho)).sum()+(p*Hj).sum()-Hmu-2*np.log(2)
    mc=logD(rng.multivariate_normal([0,0],C,size=20000)); S=np.linalg.cholesky(C)
    res.append((base-.5*(ZW*logD(np.dot(Z,S.T))).sum(),base-.5*mc.mean(),.5*mc.std()/np.sqrt(len(mc)),n))
r=np.array(res); k=r[:,1].argmin()
print('quadrature: min t = %.3e; by number of points n:'%r[:,0].min(),{int(m):float('%.3e'%r[r[:,3]==m,0].min()) for m in np.unique(r[:,3])})
print('Monte Carlo: min t = %.4f (standard error %.4f); the quadrature gives %.6f for this case, n = %d'%(r[k,1],r[k,2],r[k,0],r[k,3]))
