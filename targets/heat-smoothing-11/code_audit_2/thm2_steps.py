# Curated by Paata Ivanisvili
# P4 Theorem 2: (i) ||Ng||_p <= (b^2/3+33/Y0)||g||_p <= b^2||g||_p for the printed g; (ii) "No killing": extra state of mass Pi, convergence of the spectral projection and of the quotient; (iii) limit of k/d for fixed b (binary tree)
import numpy as np
from thm2_chain import closed, spec
rng=np.random.default_rng(3); worst=0
for b in (1,.8,.6,.5,.4,.3,.2,.1):
    for p in (2.05,2.5,3,4,8,30,1000):
        Y0=int(np.ceil(100/b**2)); M=Y0+3; y=np.arange(0,M+2); a=b*(.5-1/p); al=2*np.cosh(b/2); G=np.where(y<=Y0,np.sin(np.pi*y/Y0),0.); G[Y0]=0
        v=al*G[1:-1]-np.exp(a)*G[2:]-np.exp(-a)*G[:-2]; q=(abs(v)**p).sum()**(1/p)/(abs(G)**p).sum()**(1/p); worst=max(worst,q/b**2); assert q<=b*b/3+33/Y0
print("(i) max of ||Ng||_p/(b^2||g||_p) = %.4f (needed <= 1)"%worst)
b,M,R,p=1.0,14,28,4.0; W,pi,k=closed(b,M,R,1.); h=np.exp(b*np.minimum(np.arange(1,R+1),M)/2); S=np.diag(np.full(R,2*np.cosh(b/2)))-np.diag(np.ones(R-1),1)-np.diag(np.ones(R-1),-1); mu,V=np.linalg.eigh(S); T=np.pi*np.arange(1,R+1)/(R+1)>=2*np.pi/3; c=rng.normal(size=T.sum()); u=V[:,T] @ c; f=u/h; Nf=(V[:,T] @ (mu[T]*c))/h; q0=(h*h*np.sign(f)*abs(f)**(p-1)*Nf).sum()/(h*h*abs(f)**p).sum(); print("(ii) eigenvalues of E_low in [3,alpha+1):",int(((mu>=3)&~T).sum()),"; smallest eigenvalue on T %.4f, alpha+1 = %.4f"%(mu[T].min(),2*np.cosh(b/2)+1),"; quotient with killing %.6f"%q0)
for Pi in (1e2,1e4,1e6,1e8,1e10):
    W,pi,k=closed(b,M,R,Pi*np.exp(b*M)); lam,U,N=spec(W,pi); idx=np.arange(R+1)>=R+1-T.sum(); fe=np.append(f,0.); co=U[:,idx].T @ (pi*fe); fP=U[:,idx] @ co; NfP=U[:,idx] @ (lam[idx]*co); q=(pi*np.sign(fP)*abs(fP)**(p-1)*NfP).sum()/(pi*abs(fP)**p).sum(); print("   Pi/h(M)^2 = %.0e: smallest eigenvalue used %.5f, quotient %.6f, sqrt(Pi)|f(extra)|/||f||_2 = %.1e"%(Pi,lam[idx].min(),q,np.sqrt(pi[-1])*abs(fP[-1])/np.sqrt((pi*fe**2).sum())))
print("(iii) binary tree, p = 4: (3-2^(1/4)-2^(3/4))/(3+2 sqrt 2) = %.4f"%((3-2**.25-2**.75)/(3+2*2**.5)))
