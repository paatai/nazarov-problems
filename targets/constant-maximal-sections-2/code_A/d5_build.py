# Curated by Paata Ivanisvili
# Reduced problem in R^5 = Sym_0(3,R) for SO(3)-invariant odd functions phi = sum_{j odd} c_j P_j(X), X = sqrt6 tr(theta^3).
# V_phi(u) = int_{C_u} (d_u phi)^2 - (1/2pi^2)(int_{C_u} d_u phi)^2, u = diag of angle beta, C_u = S^3.
# Output: B[k,i,j] = coefficient of P_k(X_u) (k even, 0..2J-2) in the bilinear form; mu[j] = P'_{3j}(0) (Gegenbauer, d=5).
import numpy as np, sys
from numpy.polynomial import legendre as Lg
def build(J,verbose=False):
    js=np.arange(1,J+1,2); n=len(js)
    nb=2*J+4
    xb,wb=np.polynomial.legendre.leggauss(nb)          # nodes in X_u=cos 3beta ; use only half by evenness
    keep=xb>-1e-12; xb=xb[keep]; wb=wb[keep]*np.where(np.abs(xb)<1e-12,1,2)
    deg=2*(3*J-1)
    n0=deg//2+2; 
    # x0 = cos chi, measure sin^2 chi dchi : Gauss-Chebyshev 2nd kind
    k=np.arange(1,n0+1); x0=np.cos(k*np.pi/(n0+1)); w0=np.pi/(n0+1)*np.sin(k*np.pi/(n0+1))**2
    n1=deg//2+2; z,wz=np.polynomial.legendre.leggauss(n1)
    z=z[z>0]; wz=wz[len(wz)-len(z):]*2                 # symmetry z->-z combined with one more flip
    n2=deg+2; n2=4*((n2+3)//4)
    ph=(np.arange(n2)+0.5)*2*np.pi/n2; wp=np.full(n2,2*np.pi/n2)
    # sign symmetries: (x1,x2)->(-x1,-x2): phi->phi+pi
    ph=ph[:n2//2]; wp=wp[:n2//2]*2
    B=np.zeros((len(xb),n,n)); m=np.zeros((len(xb),n))
    s0=np.sqrt(1-x0**2); sz=np.sqrt(1-z**2)
    Dcoef=[Lg.legder(np.eye(J+1)[j]) for j in js]
    for ib,X in enumerate(xb):
        beta=np.arccos(np.clip(X,-1,1))/3
        ang=lambda b: np.sqrt(2/3)*np.cos(b-2*np.pi*np.arange(3)/3)
        u=ang(beta); v=ang(beta+np.pi/2)
        G=np.zeros((n,n)); M=np.zeros(n)
        for a in range(n0):
            r=s0[a]
            x3=r*z[:,None]*np.ones(len(ph)); x1=r*sz[:,None]*np.cos(ph); x2=r*sz[:,None]*np.sin(ph)
            t3=x0[a]**3*np.sum(v**3)-1.5*x0[a]*(v[0]*x1**2+v[1]*x2**2+v[2]*x3**2)+3/np.sqrt(2)*x1*x2*x3
            t2u=x0[a]**2*np.sum(v*v*u)+0.5*(u[0]*(x2**2+x3**2)+u[1]*(x1**2+x3**2)+u[2]*(x1**2+x2**2))
            Xt=np.sqrt(6)*t3; dX=3*np.sqrt(6)*t2u
            W=(w0[a]*wz[:,None]*wp[None,:]).ravel(); Xt=Xt.ravel(); dX=dX.ravel()
            # Legendre derivatives by recurrence
            P=np.empty((J+1,len(Xt))); D=np.zeros((J+1,len(Xt))); P[0]=1; P[1]=Xt; D[1]=1
            for l in range(1,J):
                P[l+1]=((2*l+1)*Xt*P[l]-l*P[l-1])/(l+1); D[l+1]=D[l-1]+(2*l+1)*P[l]
            F=D[js]*dX
            G+=(F*W) @ F.T; M+=F @ W
        B[ib]=G-np.outer(M,M)/(2*np.pi**2); m[ib]=M/(2*np.pi**2)
        if verbose: print(ib,X,flush=True)
    ks=np.arange(0,2*J+1,2)
    Pk=np.array([Lg.legval(xb,np.eye(2*J+1)[k]) for k in ks])
    Bk=np.einsum('kb,b,bij->kij',Pk,wb,B)*((2*ks+1)/2)[:,None,None]
    # check m = mu_j P_j(X_u)
    mu=np.array([m[-1,i]/Lg.legval(xb[-1],np.eye(J+1)[j]) for i,j in enumerate(js)])
    err=max(np.abs(m[:,i]-mu[i]*Lg.legval(xb,np.eye(J+1)[j])).max() for i,j in enumerate(js))
    return js,ks,Bk,mu,err
if __name__=="__main__":
    J=int(sys.argv[1])
    js,ks,Bk,mu,err=build(J)
    print("mu",mu[:6],"err",err)
    np.savez(f"/tmp/n110/d5_J{J}.npz",js=js,ks=ks,Bk=Bk,mu=mu)
