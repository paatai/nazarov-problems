"""Model of the iteration with the first order formula: a bump at q_i with int g_k phi_k = m A rho_k^4 tau changes g_k by
   - m A tau rho_k^4 / (2 pi |x-q_i|^3).
To make the effect visible the strength m, the distance of the bumps and Lambda are not those of the proof (m=12, distance 2, Lambda=6, K=12).
Curves are followed for a window of the initial line {x_1=0}; Gamma_k is computed as a normal graph over Gamma_{k-1}.
Printed: the factor length(Gamma_{k+1})/length(Gamma_k) - 1, divided by tau^2, for each step.  Lemma 5.1 predicts a positive constant that
does not depend on k and tau (up to errors O(1/K), O(tau)), although the bumps of different steps are disjoint."""
import numpy as np
K,Lam,m=12,6,12.
def run(tau,steps):
    Q=np.zeros((0,2)); W=np.zeros(0); out=[]; rho=1.
    n=4000; L=60.; s=np.linspace(-L,L,n); G=np.c_[0*s,s]
    def g_and_grad(X):
        g=X[:,0].copy(); d=np.zeros_like(X); d[:,0]=1
        for a in range(0,len(Q),400):
            D=X[:,None]-Q[None,a:a+400]; r2=(D**2).sum(-1); k=W[a:a+400]/(2*np.pi)*r2**-1.5; g-=k.sum(1); d+=(3*(k/r2)[:,:,None]*D).sum(1)
        return g,d
    for k in range(steps):
        # resample the curve with step rho/12, in a window that shrinks with k
        keep=abs(G[:,1])<L; G=G[keep]; t=np.r_[0,np.cumsum(np.hypot(*np.diff(G,axis=0).T))]; N=int(t[-1]/(rho/12)); u=np.linspace(0,t[-1],N)
        G=np.c_[np.interp(u,t,G[:,0]),np.interp(u,t,G[:,1])]
        for _ in range(3):
            g,d=g_and_grad(G); G=G-(g/(d**2).sum(1))[:,None]*d                      # Newton steps to the zero set of g_k
        g,d=g_and_grad(G); A=np.hypot(*d.T); nn=d/A[:,None]; t=np.r_[0,np.cumsum(np.hypot(*np.diff(G,axis=0).T))]
        idx=np.searchsorted(t,np.arange(0,t[-1],Lam*rho)); idx=idx[idx<len(G)]
        inner=(abs(G[:,1])<L-30*rho); l0=np.hypot(*np.diff(G,axis=0).T)[inner[:-1]&inner[1:]].sum()
        Q=np.r_[Q,G[idx]+2*rho*nn[idx]]; W=np.r_[W,m*A[idx]*tau*rho**4]
        psi=np.zeros(len(G))
        for _ in range(4):
            X=G+psi[:,None]*nn; g,d=g_and_grad(X); psi-=g/(d*nn).sum(1)
        X=G+psi[:,None]*nn; l1=np.hypot(*np.diff(X,axis=0).T)[inner[:-1]&inner[1:]].sum()
        ang=np.unwrap(np.arctan2(nn[inner][:,1],nn[inner][:,0])); out.append(((l1/l0-1)/tau**2,abs(psi).max()/(tau*rho),ang.min(),ang.max(),A[inner].min(),A[inner].max()))
        G=X; L=(L-30*rho)*.5 if k==0 else (L-30*rho)*.35; rho/=K
    return out
for tau,steps in ((.3,3),(.15,3),(.3,4)):
    for k,(a,b,c0,c1,A0,A1) in enumerate(run(tau,steps)):
        print("tau=%.2f step %d: (length factor - 1)/tau^2 = %.4f   max psi/(tau rho_k)=%.3f   angle of the normal in [%.3f,%.3f]   A_k in [%.2f,%.2f]"%(tau,k,a,b,c0,c1,A0,A1),flush=True)
