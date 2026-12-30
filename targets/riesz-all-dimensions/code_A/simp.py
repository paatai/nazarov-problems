# Curated by Paata Ivanisvili
import numpy as np
rng=np.random.default_rng(0)
def deps(Y):
    # Y: (N,m+2,m) ; returns signed coefficients a_i (affine dependency) with |a_i| = volume (up to const) of the simplex without i
    N,k,m=Y.shape
    A=np.zeros((N,k))
    for i in range(k):
        idx=[j for j in range(k) if j!=i]
        M=np.concatenate([np.ones((N,1,k-1)),np.swapaxes(Y[:,idx],1,2)],axis=1)
        A[:,i]=(-1)**i*np.linalg.det(M)
    return A
def S(Y,s,p):
    a=deps(Y); k=Y.shape[1]
    h=np.sign(a)*np.abs(a)**(p-1)
    tot=0; ab=0
    for i in range(k):
        for j in range(i+1,k):
            r=np.linalg.norm(Y[:,i]-Y[:,j],axis=1)
            t=r**(-s-1)*(a[:,i]+a[:,j])*(h[:,i]+h[:,j]); tot=tot+t; ab=ab+np.abs(t)
    return tot,ab
for m in (1,2,3,4):
    for s in [0.3,0.6,0.9,1.0,1.3,1.6,1.9,2.0,2.5,2.9,3.0,3.5,4.0]:
        if s>m+0.6: continue
        p=1/m-s
        Y=rng.normal(size=(20000,m+2,m))*np.exp(rng.normal(size=(20000,m+2,1))*1.0)
        t,ab=S(Y,s,p); q=t/ab
        print('m=%d s=%.2f p=%.2f min ratio %.4f  frac neg %.4f'%(m,s,p,q.min(),(q<0).mean()))
