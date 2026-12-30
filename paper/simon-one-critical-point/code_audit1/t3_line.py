# Curated by Paata Ivanisvili
# Audit check 3: (i) Lemma 8.1/(8.4): H_A(x^t)/t^(4m+3) converges for A=(4-y^2)^(2m), x_j=t^2(u_+(tj)+(-1)^j u_-(tj)); m=1 against the KdV density;
# (ii) Lemma 10.1: H_A(x^t)/t^(2k+1) and N_b(x^t)/t^(2k+1) for A=(y(4-y^2))^(2k), k=1,2, against the scattering side.
import numpy as np
from numpy.polynomial import polynomial as P
from scipy.linalg import eigh_tridiagonal
def quadv(f,a,b,n=60,m=40):
    x,w=np.polynomial.legendre.leggauss(m); tot=0.0; ed=np.linspace(0,1,n+1)
    for l,r in zip(ed[:-1],ed[1:]):
        s=l+(r-l)*(x+1)/2; u=s**4*(35-84*s+70*s**2-20*s**3); du=140*s**3*(1-s)**3
        tot+=np.sum(w*(r-l)/2*f(a+(b-a)*u)*(b-a)*du)
    return tot
def a_abs2(p,q,th):
    # p[i],q[i], i=0..K-1: sites 0..K-1, p[i] couples i-1 and i; p[K]=1. |a|^2 at z=e^{i th} via the solution u_n=z^n on the right
    K=len(q); z=np.exp(1j*th); E=2*np.cos(th)
    up=z**(1.0)*np.ones_like(z); u=np.ones_like(z)          # u_{K}=z, u_{K-1}=1 (normalised by z^{K-1})
    pn=np.concatenate([p,[1.0]])
    for n in range(K-1,-1,-1):
        um=((E-q[n])*u-pn[n+1]*up)/pn[n]; up,u=u,um          # now u=u_{n-1}, up=u_n
    # free region to the left: u_{-1}=u, u_0=up ; u_n=a' z^n+b' z^-n
    a=(up*z**(1)-u*1.0)/(z-1/z)*1.0
    # solve: up=a'+b'; u=a'/z+b' z => a'=(up*z-u)/(z-1/z)
    return abs(a)**2
def HA(p,q,A,npan=200):
    W=lambda t:4*np.sin(t)**2*P.polyval(2*np.cos(t),A)
    I=quadv(lambda t:W(t)*np.log(a_abs2(p,q,t)),0,np.pi,npan)/np.pi/2
    K=len(q); R=max(4000,8*K); d=np.zeros(K+2*R); d[R:R+K]=q; e=np.ones(K+2*R-1); e[R-1:R-1+K]=p
    lo=eigh_tridiagonal(d,e,eigvals_only=True,select='v',select_range=(-10,-2)); hi=eigh_tridiagonal(d,e,eigvals_only=True,select='v',select_range=(2,10))
    s=0
    for E in np.concatenate([lo,hi]):
        s+=abs(quadv(lambda y:P.polyval(y,A)*np.sqrt(np.maximum(y*y-4,0)),2*np.sign(E),E,4))
    return I+s,I,s
bump=lambda y: np.where(abs(y)<1,np.exp(1-1/np.maximum(1-y*y,1e-12)),0.0)
print("(i) A=(4-y^2)^(2m): H_A(x^t)/t^(4m+3)")
up=lambda X:3.0*bump(X/1.5)*np.sin(2*X+.4); um=lambda X:-2.0*bump((X-.2)/1.2)
for m in [1,2]:
    A=P.polypow([4,0,-1],2*m)
    for t in [1/10,1/20,1/40]:
        J=np.arange(-int(1.6/t)//2*2,int(1.6/t)//2*2+2); x=t*t*(up(t*J)+(-1.0)**J*um(t*J))
        p=1+0.5*x[0::2]; q=x[1::2]
        h,I,s=HA(p,q,A); print(f"  m={m} t=1/{round(1/t)}: {h/t**(4*m+3):.5f}  (continuous part {I/t**(4*m+3):.5f}, eigenvalues {s/t**(4*m+3):.5f})")
    if m==1:
        X=np.linspace(-1.7,1.7,200001); h0=X[1]-X[0]; tot=0
        for u in [up,um]:
            V=-u(X)/2; V1=np.gradient(V,h0); V2=np.gradient(V1,h0); tot+=np.sum(V2**2+10*V*V1**2+5*V**4)*h0
        print("  sum_pm int V''^2+10VV'^2+5V^4 =",round(tot,5)," times 32 =",round(32*tot,5), "(quadratic part: (1/2)4^2 int |u''|^2 = 32 int |V''|^2)")
print("(ii) A=(y(4-y^2))^(2k), p=1, q_n=t(f(tn)+(-1)^n g(tn))")
g=lambda X:1.5*bump(X/0.8); chi=lambda X:np.where(abs(X)<0.9,1.0,np.where(abs(X)<1.6,np.cos((abs(X)-0.9)/0.7*np.pi/2)**2,0))
def scatt(q,X,k,epsmax=60,ne=6001):
    # log|a(eps;q)|^2 for b'=-q e^{i eps x}a, a'=-conj(q)e^{-i eps x}b by exact exponentials on small cells
    ep=np.linspace(-epsmax,epsmax,ne); a=np.ones(ne,complex); b=np.zeros(ne,complex); h=X[1]-X[0]
    for x,c in zip(X[::-1],q[::-1]):
        r=abs(c)*h
        if r==0: continue
        ch,sh=np.cosh(r),np.sinh(r)/abs(c)
        ph=np.exp(1j*ep*x); a,b=ch*a+sh*np.conj(c)/ph*b, ch*b+sh*c*ph*a
    return np.sum(ep**(2*k)*np.log(abs(a)**2))*(ep[1]-ep[0])
for k in [1,2]:
    A=P.polypow([0,4,0,-1],2*k)
    for mu in [0,6,12]:
        f=(lambda X:0*X) if mu==0 else (lambda X:chi(X)*np.cos(mu*X))
        X=(np.arange(-1.6,1.6,1/2000)+1/4000); F=np.cumsum(f(X))/2000; qs=0.5j*g(X)*np.exp(-1j*F)
        rhs=4**(2*k)/np.pi*scatt(qs,X,k)
        for t in [1/40,1/80]:
            n=np.arange(-int(1.6/t),int(1.6/t)+1); q=t*(f(t*n)+(-1.0)**n*g(t*n)); p=np.ones(len(n))
            h,I,s=HA(p,q,A,400)
            qq=np.concatenate([np.zeros(6*k+4),q,np.zeros(6*k+4)]); w=qq.copy()
            for _ in range(k): w=w[1:]+w[:-1]
            for _ in range(2*k): w=w[1:]-w[:-1]
            Nb=np.sum(w**2)+np.sum(abs(q)**(2*k+2))
            print(f"  k={k} mu={mu:2d} t=1/{round(1/t)}: H_A/t^{2*k+1}={h/t**(2*k+1):.4f}  scattering side near y=0: {rhs:.4f}  N_b/t^{2*k+1}={Nb/t**(2*k+1):.4f}  H_A/N_b={h/Nb:.3f}")
