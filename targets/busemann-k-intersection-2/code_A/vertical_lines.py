# Curated by Paata Ivanisvili
# Second variation of log( ||T_z rho^{n-z}||_{n/s} / (|lambda_n(z)| ||rho^{n-s}||_{n/(n-s)}) ), z=s+i tau, at rho=1
# in the direction Y in H_{2j}: (1/2) D_j(tau) eps^2 ||Y||^2. Checks the closed form of D_j and its limit
# (n-2s) S_j (s+S_j)/s, S_j = sum_{i=1}^{j-1} (4i+n), and compares with a direct computation for a small eps.
import numpy as np
from scipy.special import loggamma, roots_jacobi
def D(n,s,j,tau):
    z=s+1j*tau;pp=n/s
    r=np.exp(loggamma(j+z/2)-loggamma(z/2)-loggamma(j+(n-z)/2)+loggamma((n-z)/2))*(-1)**j
    a=(n-z)*r
    return abs(a)**2+(pp-2)*a.real**2-(n-s)*s-tau**2
def direct(n,s,j,tau,eps=1e-3,M=300,J=60):
    a=(n-3)/2;x,w=roots_jacobi(M,a,-0.5);x=(1+x)/2;w=w/w.sum()
    P=np.zeros((J+1,M));P[0]=1;prev=np.zeros(M);cur=np.ones(M);b=0.0
    for k in range(J):
        al=(w*x*cur*cur).sum();nx=(x-al)*cur-b*prev
        nx-=P[:k+1].T@(P[:k+1]@(w*nx));nb=np.sqrt((w*nx*nx).sum());nx/=nb;prev,cur,b=cur,nx,nb;P[k+1]=cur
    z=s+1j*tau;rho=1+eps*P[j];rho/=((w*rho**n).sum())**(1/n)
    jj=np.arange(J+1)
    m=(-1.0)**jj*np.exp(loggamma(jj+z/2)-loggamma(z/2)-loggamma(jj+(n-z)/2)+loggamma((n-z)/2))
    u=P.T@(m*((P*w)@(rho.astype(complex)**(n-z))))
    return 2*s/n*np.log((w*np.abs(u)**(n/s)).sum())/eps**2
for n,m in [(5,4),(6,4),(7,6)]:
    s=n/m
    for j in [2,3]:
        S=sum(4*i+n for i in range(1,j))
        print("n=%d s=%.3f j=%d  D(3)=%.4f direct %.4f | D(1e4)=%.4f limit %.4f"%(n,s,j,D(n,s,j,3.0),direct(n,s,j,3.0),D(n,s,j,1e4),(n-2*s)*S*(s+S)/s))
