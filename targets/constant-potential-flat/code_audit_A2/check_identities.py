# Audit of constructor_A2.md: independent numerical checks of Sections 5, 6, 7.
import numpy as np
rng=np.random.default_rng(1)
def kern(n):
    g=lambda z: -np.linalg.norm(z,axis=-1)**(1-n)/(n-1)
    K=lambda z: z/np.linalg.norm(z,axis=-1,keepdims=True)**(n+1)
    def A(x,z):
        r=np.linalg.norm(x-z,axis=-1); p=np.linalg.norm(x,axis=-1); q=np.linalg.norm(z,axis=-1)
        return p**(-n-1)*(r**(1-n)-q**(1-n))+(n-1)*np.sum(K(x)*K(x-z),-1)
    return g,K,A
print('1. trace of the Hessian of g on random (n+1)-planes versus (n+1)|z^perp|^2|z|^{-n-3}')
for n,d in ((1,3),(2,4),(3,5),(2,5),(4,7)):
    z=rng.normal(size=d); E=np.linalg.qr(rng.normal(size=(d,n+1)))[0]; r=np.linalg.norm(z)
    G=lambda z:(-np.linalg.norm(z)**(1-n)/(n-1) if n>1 else np.log(np.linalg.norm(z)))
    h=1e-4; tr=sum((G(z+h*E[:,i])-2*G(z)+G(z-h*E[:,i]))/h**2 for i in range(n+1)); perp=z-E@(E.T@z)
    print(f'   n={n} d={d}: {tr:.6f}  {(n+1)*perp@perp*r**(-n-3):.6f}')
print('2. algebra of Lemma 6.1 for discrete measures: lhs - rhs')
for n,d in ((2,4),(3,5),(4,6),(5,8)):
    g,K,A=kern(n); m=40; x=rng.normal(size=(m,d))*np.exp(rng.normal(size=(m,1))*.7); w=rng.uniform(.1,1,m)
    F=lambda t: np.maximum(0,1-np.abs(t-.1)/.9); f=F(np.log(np.linalg.norm(x,axis=1)))
    X=f[:,None]*K(x); i,j=np.where(~np.eye(m,dtype=bool)); W=w[i]*w[j]
    a=A(x[i],x[j]); at=A(x[j],x[i]); B=a+at; b=a-at; p=np.linalg.norm(x[i],axis=1)
    lhs=np.sum(f[i]*B*W)
    rhs=-2*(n-1)*np.sum(f[i]*p**(-n-1)*(g(x[i]-x[j])-g(x[j]))*W)+(n-1)*np.sum(np.sum((X[i]-X[j])*K(x[i]-x[j]),-1)*W)+.5*np.sum((f[j]-f[i])*b*W)
    print(f'   n={n} d={d}: lhs {lhs:.8f}  diff {lhs-rhs:.1e}')
