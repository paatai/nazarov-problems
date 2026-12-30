# Curated by Paata Ivanisvili
# R' in the limit of n separated Gaussian atoms: direct evaluation vs. the per-vertex formula 2*sum m_i t_i ; and the lower bound used in the proof
import numpy as np
rng=np.random.default_rng(4)
def data(n):
    X=rng.normal(size=(n,3)); w=np.linalg.norm(X,axis=1); X/=w[:,None]; w=w*np.exp(rng.normal(size=n)); return X,w
def Rp(X,w,Ss,M=200000,vertex=False):
    n=len(w); C=np.cross(X[:,None,:],X[None,:,:]); s=np.linalg.norm(C,axis=2); D=np.abs(np.einsum('ijk,lk->ijl',C,X)); P=D*w[:,None,None]*w[None,:,None]*w[None,None,:]; P/=P.sum(); m=P.sum((1,2)); mp=P.sum(2)
    hh=np.einsum('ijk,j,k->i',D,w,w); K=np.abs(np.einsum('ijk,lk->ijl',C,X)) @ w; tot=0; T=[]; low=[]
    for i in range(n):
        js=[j for j in range(n) if j!=i]; e=np.linalg.svd(X[i][None])[2][1:]; nn=np.array([e @ (C[i,j]/s[i,j]) for j in js]); S=Ss[i]; xi=rng.multivariate_normal([0,0],S,M)
        lmu=-.5*np.einsum('ai,ij,aj->a',xi,np.linalg.inv(S),xi)-np.log(2*np.pi)-.5*np.log(np.linalg.det(S)); sg2=np.einsum('ij,jk,ik->i',nn,S,nn); t=xi @ nn.T; lm1=-.5*t**2/sg2-.5*np.log(2*np.pi*sg2)
        rho=np.array([w[j]*s[i,j] for j in js]); cr=np.abs(np.cross(nn[:,None,:],nn[None,:,:])) if False else np.abs(nn[:,None,0]*nn[None,:,1]-nn[:,None,1]*nn[None,:,0])
        det=.5*np.einsum('aj,al,jl->a',np.exp(lm1)*rho,np.exp(lm1)*rho,cr**2)
        # direct: 2 log f + 4 log h - log f2  ;  minus the line terms: each line ij shared, mu_i part counted at i
        A=2*(np.log(w[i])+lmu)+4*np.log(hh[i])-np.log(w[i]**2*det)
        pb=mp[i][js]/m[i]                                    # pbar_i(j) = P(side ij | vertex i)/... sums to 1
        kh=K[i][js]/s[i][js]
        L=np.sum(pb*(np.log(w[i]*w[js]*s[i][js]**2)+4*np.log(kh)))+2*np.sum(pb*np.mean(lm1,0))
        tot+=m[i]*(np.mean(A)-L)
        H=lambda p:-np.sum(p*np.log(p)); Hmu=1+np.log(2*np.pi)+.5*np.log(np.linalg.det(S)); H1=.5*np.log(2*np.pi*np.e*sg2)
        ti=2*H(pb)+np.sum(pb*np.log(rho))+np.sum(pb*H1)-Hmu-.5*np.mean(np.log(det))-2*np.log(2); T.append(m[i]*ti)
        lam=cr*rho[:,None]*rho[None,:]; lam/=lam.sum(); l=lam[lam>0]; low.append(m[i]*(2*H(pb)+.5*np.log(2)-.5*H(l)-2*np.log(2)))
    return tot,2*sum(T),2*sum(low)
c0=Rp(np.eye(3),np.ones(3),[np.eye(2)]*3)[0]
print('cube constant',c0)
for n in (3,4,5,7,10):
    X,w=data(n); Ss=[]
    for i in range(n): A=rng.normal(size=(2,2)); Ss.append(A @ A.T+.05*np.eye(2))
    a,b,lo=Rp(X,w,Ss); print('n=%d  direct %.4f   per-vertex formula %.4f   proved lower bound %.4f'%(n,a-c0,b,lo))
