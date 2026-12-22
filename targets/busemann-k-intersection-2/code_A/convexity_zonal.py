# Curated by Paata Ivanisvili
# Zonal bodies in R^n: convexity of Psi_K on [0.05n, 0.5n], sign of (H), and convexity in s of
# log int Lambda_s[rho_K^{n-s}] rho_L^{n-s} for L = I_{k0}K (k0 fixed). All exponentials in log-space.
import numpy as np
from scipy.special import roots_jacobi
class Z:
    def __init__(s,n,M=360,J=140):
        s.n=n;s.J=J;a=(n-3)/2
        x,w=roots_jacobi(M,a,-0.5);x=(1+x)/2;s.w=w/w.sum()
        P=np.zeros((J+1,M));P[0]=1;prev=np.zeros(M);cur=np.ones(M);b=0.0
        for j in range(J):
            al=(s.w*x*cur*cur).sum();nx=(x-al)*cur-b*prev
            nx-=P[:j+1].T@(P[:j+1]@(s.w*nx));nx-=P[:j+1].T@(P[:j+1]@(s.w*nx))
            nb=np.sqrt((s.w*nx*nx).sum());nx/=nb;prev,cur,b=cur,nx,nb;P[j+1]=cur
        s.P=P;s.Pw=P*s.w
    def mult(s,k):
        i=np.arange(s.J);return np.concatenate([[1.0],np.cumprod(-(i+k/2)/(i+(s.n-k)/2))])
    def U(s,lr,k):          # lr = log rho normalized int rho^n = 1; returns U_k
        return s.P.T@(s.mult(k)*(s.Pw@np.exp((s.n-k)*lr)))
    def dU(s,lr,k):         # exact U_k, U_k', U_k'' (derivatives in k)
        i=np.arange(s.J);n=s.n
        c=np.concatenate([[0.0],np.cumsum(1/(2*i+k)+1/(2*i+n-k))])
        c1=np.concatenate([[0.0],np.cumsum(-1/(2*i+k)**2+1/(2*i+n-k)**2)])
        m=s.mult(k);e=np.exp((n-k)*lr)
        a0=s.Pw@e;a1=-(s.Pw@(e*lr));a2=s.Pw@(e*lr**2)
        return s.P.T@(m*a0),s.P.T@(m*(c*a0+a1)),s.P.T@(m*((c**2+c1)*a0+2*c*a1+a2))
    def lse(s,g):           # log int e^g dsigma
        m=g.max();return m+np.log((s.w*np.exp(g-m)).sum())
    def Psi(s,lr,k):
        q=s.n/k;return s.lse(q*np.log(np.abs(s.U(lr,k))+1e-300))/q
rng=np.random.default_rng(2024)
for n in [3,4,5,6,8,11]:
    z=Z(n);ss=np.linspace(0.05*n,0.5*n,19);h=ss[1]-ss[0]
    cnt=0;neg=0;wP=1e9;mP=-1e9;wH=1e9;wHn=1e9;wB=1e9
    while cnt<80:
        m=rng.integers(2,10);dec=rng.uniform(0.3,2)
        g=z.P[1:m+1].T@(rng.normal(size=m)*(1+np.arange(m))**(-dec))
        lr=g/np.abs(g).max()*rng.uniform(0.05,1.5)/max(1,n/5)
        lr=lr-z.lse(n*lr)/n
        c=np.abs(z.Pw@np.exp(n*lr))
        if c[-6:].max()/c.max()>1e-11: continue
        cnt+=1
        v=np.array([z.Psi(lr,s) for s in ss]);wP=min(wP,np.diff(v,2).min()/h**2);mP=max(mP,v[:-1].max())
        for s in [0.15*n,0.3*n,0.45*n]:
            U0,U1,U2=z.dU(lr,s);q=n/s
            lU=q*np.log(np.abs(U0)+1e-300);mm=lU.max();W=z.w*np.exp(lU-mm)
            H=(W*(U0*U2-U1**2)/(U0**2+1e-300)).sum()/W.sum()
            if U0.min()<=0: neg+=1;wHn=min(wHn,H)
            else: wH=min(wH,H)
        k0=rng.uniform(0.05,0.49)*n;U0=z.U(lr,k0)
        if U0.min()>0:
            lL=np.log(U0)/k0
            b=np.array([np.log((z.w*z.U(lr,s)*np.exp((n-s)*lL)).sum()) for s in ss])
            wB=min(wB,np.diff(b,2).min()/h**2)
    print("n=%2d bodies %d: min Psi'' %.2e, max Psi on [0.05n,0.475n] %.1e, min (H) for U_s>0: %.2e, for U_s changing sign (%d cases): %.2e, dual pair min second derivative %.2e"
          %(n,cnt,wP,mP,wH,neg,wHn,wB),flush=True)
