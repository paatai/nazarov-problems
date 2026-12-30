# Curated by Paata Ivanisvili
# Reduced problem for the isoparametric families with g=3, multiplicity m (d=3m+2): phi = sum_{j odd} c_j G_j(X), G_j orthonormal Gegenbauer C_j^{(m/2)} w.r.t. (1-X^2)^{(m-1)/2} dX.
# v_phi = Rhat (Delta+n)^{-1} D[phi] - (M phi)^2 ( = V_phi/|S^{d-2}| ), D = <grad phi, grad Delta phi> + (Delta phi)^2 + (1/2) Delta|grad phi|^2 + |grad phi|^2.
import numpy as np
from scipy.special import roots_gegenbauer, gammaln
def polys(m,K,x):
    # orthonormal polynomials for weight (1-x^2)^{(m-1)/2} and derivatives, by three-term recurrence
    lam=m/2.0; b0=np.exp(0.5*np.log(np.pi)+gammaln(lam+0.5)-gammaln(lam+1.0))   # int (1-x^2)^{lam-1/2}
    P=np.zeros((K+1,len(x))); D=np.zeros((K+1,len(x))); P[0]=1/np.sqrt(b0)
    def be(k): # recurrence x p_{k-1} = be_k p_k + be_{k-1} p_{k-2}
        return np.sqrt(k*(k+2*lam-1)/(4*(k+lam)*(k+lam-1))) if (k>1 or lam!=0) else np.sqrt(0.5)
    if K>=1:
        P[1]=x*P[0]/be(1); D[1]=P[0]/be(1)
    for k in range(2,K+1):
        P[k]=(x*P[k-1]-be(k-1)*P[k-2])/be(k); D[k]=(P[k-1]+x*D[k-1]-be(k-1)*D[k-2])/be(k)
    return P,D
def mult(m,K):
    d=3*m+2; n=d-1
    lgp=lambda a,k: gammaln(a+k)-gammaln(a)
    R=np.zeros(K+1); mu=np.zeros(K+1)
    for k in range(K+1):
        l=3*k
        if k%2==0: R[k]=(-1)**(l//2)*np.exp(lgp(0.5,l//2)-lgp((d-1)/2,l//2))
        else: mu[k]=l*(l+d-2)/(d-1)*(-1)**((l-1)//2)*np.exp(lgp(0.5,(l-1)//2)-lgp((d+1)/2,(l-1)//2))
    return R,mu
def build(m,J):
    d=3*m+2; n=d-1; K=2*J
    x,w=roots_gegenbauer(2*J+6,m/2.0); P,D=polys(m,K,x); R,mu=mult(m,K)
    js=np.arange(1,J+1,2); ks=np.arange(0,2*J+1,2); lam=lambda k: 9.0*k*(k+m)
    W=1-x**2; G=P[js]; dG=D[js]; Pk=P[ks]
    T1=np.einsum('kq,iq,jq,q->kij',Pk,dG,dG,9*W*w,optimize=True); T0=np.einsum('kq,iq,jq,q->kij',Pk,G,G,w,optimize=True)
    li=lam(js); lk=lam(ks)
    DD=T1*(1-0.5*lk[:,None,None]-0.5*(li[None,:,None]+li[None,None,:]))+T0*(li[None,:,None]*li[None,None,:])
    B=DD*(R[ks]/(n-lk))[:,None,None]-T0*(mu[js][None,:,None]*mu[js][None,None,:])
    return js,ks,B,mu[js],R[ks]
if __name__=="__main__":
    # check with d5_build
    z=np.load("/tmp/n110/d5_J9.npz"); js,ks,B,mu,R=build(1,9)
    nj=np.sqrt((2*js+1)/2.0); nk=np.sqrt((2*z['ks']+1)/2.0)      # Legendre: orthonormal p_j = nj P_j
    B2=B[:len(z['ks'])]/(nj[None,:,None]*nj[None,None,:])*nk[:,None,None]*2*np.pi**2
    print("max diff to direct quadrature (d=5):",np.abs(B2-z['Bk']).max(),"size",np.abs(z['Bk']).max(), "top row", np.abs(B[-1]).max())
