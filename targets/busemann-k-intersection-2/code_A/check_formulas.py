# Curated by Paata Ivanisvili
# Checks of the exact formulas used in NOTE.md (zonal functions, n=5 and n=3):
# (1) Psi''(s) = E_mu[(log U_s)''] + (n/s) Var_mu((log U_s)' - (log U_s)/s), mu ~ U_s^{n/s};
# (2) second order at the ball: Psi_K(s) = (eps^2/2) s(n-s)(P_j(s)^2-1)||Y||^2 + O(eps^3) for rho_K=1+eps Y, Y in H_{2j};
# (3) Psi'(n/2) = <g,Gamma g> - (1/n)[Ent(g^2)+Ent((Lambda g)^2)], g=rho_K^{n/2}, ||g||_2=1.
import numpy as np, sys
from scipy.special import roots_jacobi
class Z:
    def __init__(s,n,M=300,J=80):
        s.n=n;s.J=J;a=(n-3)/2
        x,w=roots_jacobi(M,a,-0.5);x=(1+x)/2;s.w=w/w.sum();s.t=np.sqrt(x)
        P=np.zeros((J+1,M));P[0]=1;prev=np.zeros(M);cur=np.ones(M);b=0.0
        for j in range(J):
            al=(s.w*x*cur*cur).sum();nx=(x-al)*cur-b*prev
            nx-=P[:j+1].T@(P[:j+1]@(s.w*nx));nb=np.sqrt((s.w*nx*nx).sum());nx/=nb
            prev,cur,b=cur,nx,nb;P[j+1]=cur
        s.P=P;s.Pw=P*s.w
    def mult(s,k):
        i=np.arange(s.J);return np.concatenate([[1.0],np.cumprod(-(i+k/2)/(i+(s.n-k)/2))])
    def U(s,rho,k): return s.P.T@(s.mult(k)*(s.Pw@rho**(s.n-k)))
    def Psi(s,rho,k):
        rho=rho/((s.w*rho**s.n).sum())**(1/s.n); u=s.U(rho,k)
        return k/s.n*np.log((s.w*np.abs(u)**(s.n/k)).sum())
rng=np.random.default_rng(0)
for n in [3,5]:
    z=Z(n)
    a=rng.normal(size=6)*(1+np.arange(6))**-1.0
    g=z.P[1:7].T@a;g=0.6*g/np.abs(g).max();rho=np.exp(g);rho/=((z.w*rho**n).sum())**(1/n)
    for k in [0.3*n,0.45*n]:
        h=1e-3
        W=lambda s:np.log(z.U(rho,s))
        W0,Wp,Wm=W(k),W(k+h),W(k-h);W1=(Wp-Wm)/(2*h);W2=(Wp-2*W0+Wm)/h**2
        mu=z.w*np.exp(n/k*W0);mu/=mu.sum()
        E=lambda f:(mu*f).sum()
        Y=W1-W0/k
        rhs=E(W2)+n/k*(E(Y**2)-E(Y)**2)
        num=(z.Psi(rho,k+h)-2*z.Psi(rho,k)+z.Psi(rho,k-h))/h**2
        print("n=%d k=%.2f formula(1): %.6f  numeric Psi'': %.6f"%(n,k,rhs,num))
    # (3)
    gg=rho**(n/2);gg/=np.sqrt((z.w*gg**2).sum());c=z.Pw@gg
    m=z.mult(n/2);i=np.arange(z.J);gam=np.concatenate([[0],np.cumsum(4/(4*i+n))])
    Lg=z.P.T@(m*c);ent=lambda f:(z.w*f*np.log(f)).sum()
    rhs=(gam*c**2).sum()-(ent(gg**2)+ent(Lg**2))/n
    h=1e-4;num=(z.Psi(rho,n/2)-z.Psi(rho,n/2-h))/h
    print("n=%d formula(3): %.6f numeric left derivative at n/2: %.6f"%(n,rhs,num))
    for j in [2,3,5]:
        eps=1e-3;Y=z.P[j];r=1+eps*Y
        for k in [0.2*n,0.4*n]:
            P=np.prod([(2*i+k)/(2*i+n-k) for i in range(1,j)])
            print("n=%d j=%d k=%.2f Psi/(eps^2/2): %.6f  s(n-s)(P^2-1): %.6f"%(n,j,k,z.Psi(r,k)/(eps**2/2),k*(n-k)*(P**2-1)))
