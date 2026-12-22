# Curated by Paata Ivanisvili
# Paper audit 2, own test of the statement of Theorem 1 (evidence only; written from the statement, no script of the paper or of the target was used).
# K1=K(a): sqrt(rho^2+a^2)+sqrt(z^2/9+a^2)<=a+sqrt(1+a^2). Linearization of per=int E(Gamma,Gamma_t)dt, E=sqrt(y^2+p^2)/y^2, without the weight omega.
import numpy as np, sys
from scipy.special import gammaln
H=3.
def gauge(rho,z,a):               # value and partial derivatives of the gauge function (implicit equation, Newton for s=1/lambda^2)
    C=a+np.sqrt(1+a*a); R=rho**2; Z=(z/H)**2; s=1/(R+Z+1e-300)*.9
    for _ in range(80):
        A=np.sqrt(s*R+a*a); B=np.sqrt(s*Z+a*a); f=A+B-C; d=R/(2*A)+Z/(2*B); st=f/d; s=np.maximum(s-st,s*.05)
        if np.max(abs(st)/s)<1e-15: break
    A=np.sqrt(s*R+a*a); B=np.sqrt(s*Z+a*a); lam=1/np.sqrt(s); d=(s*R/A+s*Z/B)/lam; return lam,s*rho/A/d,s*z/(H*H*B)/d
def leg(L,m,z):                   # orthonormal associated Legendre P_l^m(z), l=m..L, and derivatives; returns even l-m
    P=np.zeros((L-m+1,)+z.shape); w=np.sqrt(np.maximum(1-z*z,0)); c=np.exp(.5*(gammaln(2*m+2)-np.log(2.)-2*gammaln(m+1)-2*m*np.log(2.))) if m else np.sqrt(.5)
    P[0]=c*w**m
    if L>m: P[1]=np.sqrt(2*m+3.)*z*P[0]
    for l in range(m+2,L+1):
        a=np.sqrt((4.*l*l-1)/(l*l-m*m)); b=np.sqrt(((l-1.)**2-m*m)/(4.*(l-1)**2-1)); P[l-m]=a*(z*P[l-m-1]-b*P[l-m-2])
    D=np.zeros_like(P); w2=np.maximum(1-z*z,1e-300)
    for l in range(m,L+1): D[l-m]=(-l*z*P[l-m]+(np.sqrt((2*l+1.)/(2*l-1)*(l*l-m*m))*P[l-m-1] if l>m else 0))/w2
    return P[::2],D[::2]
def circle(u3,beta,nt):           # points of S^2 cap u^perp, half circle (even integrands), midpoint grid
    t=np.pi*(np.arange(nt)+.5)/nt; s=np.sqrt(1-u3**2); e1=np.array([-np.sin(beta),np.cos(beta),0*beta]); e2=np.array([-u3*np.cos(beta),-u3*np.sin(beta),s])
    th=np.cos(t)[None,:,None]*e1.T[:,None,:]+np.sin(t)[None,:,None]*e2.T[:,None,:]; et=-np.sin(t)[None,:,None]*e1.T[:,None,:]+np.cos(t)[None,:,None]*e2.T[:,None,:]; return th,et,2*np.pi/nt
class Disc:
    def __init__(s,modes,L,u3,beta,nt):
        th,et,s.w=circle(u3,beta,nt); s.z=th[...,2]; s.rho=np.hypot(th[...,0],th[...,1]); s.zt=et[...,2]; s.rt=(th[...,0]*et[...,0]+th[...,1]*et[...,1])/s.rho
        ch=np.arctan2(th[...,1],th[...,0]); ct=(th[...,0]*et[...,1]-th[...,1]*et[...,0])/s.rho**2; Y=[];Yt=[]; s.idx=[]
        for m in modes:
            P,D=leg(L,m,s.z); Y.append(P*np.cos(m*ch)); Yt.append(D*s.zt*np.cos(m*ch)-m*P*np.sin(m*ch)*ct); s.idx+=[(m,l) for l in range(m,L+1,2)]
        s.Y=np.concatenate(Y); s.Yt=np.concatenate(Yt)
    def base(s,a): l,lr,lz=gauge(s.rho,s.z,a); return l,lr*s.rt+lz*s.zt
    def per(s,y,p): return (np.sqrt(y*y+p*p)/y**2).sum(1)*s.w
    def lin(s,y,p): S=np.sqrt(y*y+p*p); Ey=-(y*y+2*p*p)/(y**3*S); Ep=p/(y*y*S); return s.w*(np.einsum('kij,ij->ik',s.Y,Ey)+np.einsum('kij,ij->ik',s.Yt,Ep))
def nodes(n): x,_=np.polynomial.legendre.leggauss(2*n); return x[n:]
def block_det(L,m,avals,nt=700):
    n=(L-m)//2+1; u3=nodes(n); d=Disc([m],L,u3,np.zeros(n),nt); out=[]
    for a in avals: M=-d.lin(*d.base(a)); sg,ld=np.linalg.slogdet(M); sv=np.linalg.svd(M/np.linalg.norm(M,axis=1)[:,None],compute_uv=False); out.append((a,sg,sv[-1],sv[-2]))
    return out
if __name__=="__main__":
    print("A. block of the mode 4 at K(a): sign of the collocation determinant, two smallest singular values")
    for L in (60,80,100):
        r=block_det(L,4,[.12,.14,.15,.155,.156,.16,.18,.22]); print("  L=%d:"%L," ".join("a=%.3f:%+d(%.1e)"%(x[0],x[1],x[2]) for x in r))
        lo,hi=.15,.16
        if r[2][1]*r[5][1]<0:
            s0=r[2][1]
            for _ in range(22): c=(lo+hi)/2; lo,hi=(c,hi) if block_det(L,4,[c])[0][1]==s0 else (lo,c)
            q=block_det(L,4,[lo])[0]; print("     change of sign at a*=%.7f ; second singular value there %.2e"%(lo,q[3]))
    for m in (8,12,16): print("  mode %d, L=80: signs"%m,[int(x[1]) for x in block_det(80,m,np.linspace(.12,.22,6))])
