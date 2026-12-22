# Lemma 2.3: two-point density of the zeros of f^sharp (critical points of U) and the bound r^2 E S^4 * C r^-2.
# F=f'-zbar f, dF=f''-zbar f', dbarF=-f. K(r)=E[|J(z)J(w)| | F(z)=F(w)=0] / (pi^2 (1-(1-r^2)^2 e^{-r^2})) (with the weights e^{-|z|^2/2}).
import numpy as np
rng=np.random.default_rng(3)
def cov_block(z,w):
    # E[X_a(z) conj X_b(w)] for X=(f,f',f'') from K=e^{z wbar}
    e=np.exp(z*np.conj(w)); zb=np.conj(w)
    # d^a_z d^b_{wbar} e^{z wbar}
    M=np.zeros((3,3),complex)
    M[0,0]=e; M[0,1]=z*e; M[0,2]=z*z*e
    M[1,0]=zb*e; M[1,1]=(1+z*zb)*e; M[1,2]=(2*z+z*z*zb)*e
    M[2,0]=zb*zb*e; M[2,1]=(2*zb+z*zb*zb)*e; M[2,2]=(2+4*z*zb+z*z*zb*zb)*e
    return M
def K(r,n=400000):
    z,w=0j,r+0j
    A=lambda p: np.array([[-np.conj(p),1,0],[0,-np.conj(p),1],[-1,0,0]])*np.exp(-abs(p)**2/2) # (F,dF,dbarF)*weight
    B=np.zeros((6,6),complex)
    for i,p in enumerate((z,w)):
        for j,q in enumerate((z,w)): B[3*i:3*i+3,3*j:3*j+3]=A(p)@cov_block(p,q)@np.conj(A(q)).T
    I=[0,3]; J=[1,2,4,5]
    S11=B[np.ix_(I,I)]; S=B[np.ix_(J,J)]-B[np.ix_(J,I)]@np.linalg.solve(S11,B[np.ix_(I,J)])
    S=(S+np.conj(S).T)/2; ev,V=np.linalg.eigh(S); L=V*np.sqrt(np.maximum(ev,0))
    g=(rng.standard_normal((n,4))+1j*rng.standard_normal((n,4)))/np.sqrt(2); X=g@L.T
    J1=abs(X[:,0])**2-abs(X[:,1])**2; J2=abs(X[:,2])**2-abs(X[:,3])**2
    d=1-(1-r*r)**2*np.exp(-r*r); return np.mean(abs(J1*J2))/(np.pi**2*d), abs(np.linalg.det(S11)-d)
for r in (0.02,0.05,0.1,0.2,0.4,0.7,1.0,1.4,3.0,5.0): 
    k,e=K(r); print(f"r={r}: K={k:.5f}  K/(5/(3pi))^2={k/(5/(3*np.pi))**2:.4f}  |det-formula|={e:.1e}  (1-(1-r^2)^2e^(-r^2))/r^2={(1-(1-r*r)**2*np.exp(-r*r))/r**2:.3f}")
