# Curated by Paata Ivanisvili
# test of Theorem 1.2(a) for f=1 in d=3,4,5: E Lambda_d = sum_{n=3}^{d} I_n, I_n=(n-1)E log|X1^X2| - E log|a1.X1|
import numpy as np
rng=np.random.default_rng(1)
def run(d,M=2000000):
    X=rng.normal(size=(M,d,d)); X/=np.linalg.norm(X,axis=2,keepdims=True)
    det=np.abs(np.linalg.det(X)); w=det/det.sum()
    inv=np.linalg.inv(X)           # columns of inv = dual basis
    A=np.transpose(inv,(0,2,1)); na=np.linalg.norm(A,axis=2)
    A=A/na[:,:,None]
    aX=1/na                        # |a_i.x_i|
    deta=np.abs(np.linalg.det(A))
    dot=np.einsum('ij,ij->i',X[:,0],X[:,1]); wed=np.sqrt(1-dot**2)
    ELam=np.sum(w*(np.log(det)-np.log(deta)))
    I=(d-1)*np.sum(w*np.log(wed))-np.sum(w*np.log(aX[:,0]))
    return ELam,I
s=0
for d in (3,4,5):
    E,I=run(d); s+=I
    print(d,'E Lambda=%.5f'%E,' I_d=%.5f'%I,' sum I_n=%.5f'%s)
