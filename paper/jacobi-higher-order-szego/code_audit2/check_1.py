# Curated by Paata Ivanisvili
"""Independent checks for the audit of paper/jacobi-higher-order-szego (own code, written from the printed formulas)."""
import numpy as np, sympy as sp, itertools, sys
from fractions import Fraction as Fr
rng=np.random.default_rng(11)
# ---------- 1. KdV certificate (Lemma 4.3): exact
t=sp.symbols('t'); S=sp.Rational(1,10)*(-11+18*t+19*t**2-5*t**3); G=(1-t**2)*S; Gp=sp.diff(G,t)
gp=(7*G-2*t*Gp)/(3+t**2); gu=Gp+2*t*gp; u=t; p=1-t**2
f0=sp.Rational(5,4)*u**4-5*u*p**2+gu*p-gp**2/4
R=sp.Poly(sp.expand(sp.cancel(400*(3+t**2)**2*f0)),t)
Rp=sp.Poly(-25*t**10+90*t**9+1449*t**8-1866*t**7+4711*t**6-4150*t**5-2774*t**4+3618*t**3+360*t**2-1020*t+551,t)
print("R(tau) as printed:",sp.expand(R.as_expr()-Rp.as_expr())==0)
def bern(P,a,b):
    x=sp.symbols('x'); Q=sp.Poly(sp.expand(P.as_expr().subs(t,a+(b-a)*x)),x); n=10; c=[Q.coeff_monomial(x**k) for k in range(n+1)]
    return [sum(sp.binomial(i,k)/sp.binomial(n,k)*c[k] for k in range(i+1)) for i in range(n+1)]
B=bern(Rp,-1,0)+bern(Rp,0,1); print("Bernstein minimum:",min(B),float(min(B)),"all positive",all(q>0 for q in B))
# ---------- 2. sum rule: Phi, c_A, energy formula (2.7) for random periodic matrices
def catalan_moments(k): return 0 if k%2 else 2*sp.binomial(k,k//2)/(k//2+1)       # (1/pi) int t^k sqrt(4-t^2)
def phi_poly(Ac):          # Ac coefficients low->high ; returns Phi coefficients low->high, c_A
    m=len(Ac)-1; z=sp.symbols('z'); A=sum(Ac[k]*z**k for k in range(m+1)); d=z*A
    for k in range(1,m+1): d-=Ac[k]*sum(catalan_moments(i)*z**(k-1-i) for i in range(k))
    P=sp.Poly(sp.integrate(sp.expand(d),z),z); return [float(P.coeff_monomial(z**i)) for i in range(m+3)],float(sum(Ac[k]*catalan_moments(k) for k in range(m+1)))
def Apoly(roots,extra=(1,)):
    P=np.array([1.])
    for r,mu in roots:
        for _ in range(mu): P=np.convolve(P,[-r,1.])
    return np.convolve(P,extra)
def energy(p,q,Ac):        # mean over a period of <(Phi(J)-Phi(J0))e_n,e_n> - c/2 log(p_n p_{n+1})
    N=len(p); Phi,c=phi_poly([sp.nsimplify(a,rational=False) if False else a for a in Ac]); L=len(Phi); R=2*L+4; tot=0.
    M=R*2+N+2; idx=np.arange(-R-1,N+R+1); P=p[idx%N]; Q=q[idx%N]; J=np.diag(Q)+np.diag(P[1:],-1)+np.diag(P[1:],1); J0=np.diag(np.ones(len(idx)-1),1)+np.diag(np.ones(len(idx)-1),-1)
    def app(M_): 
        X=np.zeros_like(M_); 
        for a in Phi[::-1]: X=X@M_+a*np.eye(len(M_))
        return np.diag(X)
    d=app(J)-app(J0); return sum(d[R+1+n] for n in range(N))/N-c*np.log(p).sum()/N
def disc(p,q,y):
    N=len(p); T=np.eye(2)
    for n in range(N): T=np.array([[(y-q[n])/p[(n+1)%N],-p[n]/p[(n+1)%N]],[1,0]])@T
    return np.trace(T)
def spectral_energy(p,q,Ac):
    from numpy.polynomial.legendre import leggauss
    N=len(p); A=np.polynomial.polynomial.Polynomial(Ac)
    th=(np.arange(200000)+.5)*np.pi/200000; y=2*np.cos(th); T=np.array([disc(p,q,yy) for yy in []]) if False else None
    D=np.ones_like(y); a11=np.ones_like(y);a12=np.zeros_like(y);a21=np.zeros_like(y);a22=np.ones_like(y)
    def Dfun(y):
        a11=np.ones_like(y);a12=np.zeros_like(y);a21=np.zeros_like(y);a22=np.ones_like(y)
        for n in range(N):
            pn=p[(n+1)%N]; b11=((y-q[n])*a11-p[n]*a21)/pn; b12=((y-q[n])*a12-p[n]*a22)/pn; a21,a22,a11,a12=a11,a12,b11,b12
        return a11+a22
    D=np.abs(Dfun(y))/2; g=np.arccosh(np.maximum(D,1.))/N; I=(g*A(y)*4*np.sin(th)**2).sum()*(np.pi/200000)/np.pi
    H=[np.diag(q)+0j for _ in range(1)]; ks=(np.arange(4000)+.5)*2*np.pi/4000/1.; out=0.
    def FA(y):
        y=abs(y) if y>0 else y; s=1 if y>0 else -1; Y=abs(y); x,w=leggauss(40); tt=np.arccosh(Y/2)*(x+1)/2; return (A(s*2*np.cosh(tt))*4*np.sinh(tt)**2*w).sum()*np.arccosh(Y/2)/2
    for k in ks:
        M=np.diag(q).astype(complex)
        for n in range(N): M[n,(n+1)%N]+=p[(n+1)%N]*(np.exp(1j*k) if n==N-1 else 1); M[(n+1)%N,n]+=p[(n+1)%N]*(np.exp(-1j*k) if n==N-1 else 1)
        if N==1: M=np.array([[q[0]+2*p[0]*np.cos(k)]])
        for e in np.linalg.eigvalsh(M): out+=FA(e) if abs(e)>2 else 0.
    return I+out/len(ks)/N
Ac=Apoly([(1.,2),(-.4,4)],(1.5,.0,1.)); worst=0
for N in (3,4,5):
    p=1+.25*rng.uniform(-1,1,N); q=.4*rng.uniform(-1,1,N); a=energy(p,q,Ac); b=spectral_energy(p,q,Ac); worst=max(worst,abs(a-b)/abs(a)); print("energy (2.7) N=%d: local terms %.8f spectral %.8f"%(N,a,b))
# ---------- 3. Lemma 2.4: J(v), J(-v) same discriminant, Delta = tr M_v
def ger(v):
    N=len(v)//2; P=2*N; g=lambda n: v[n%P]; p=np.array([np.sqrt((1-g(2*m-3))*(1-g(2*m-2)**2)*(1+g(2*m-1))) for m in range(N)]); q=np.array([(1-g(2*m-1))*g(2*m)-(1+g(2*m-1))*g(2*m-2) for m in range(N)]); return p,q
def Mv(v,th):
    z=np.exp(1j*th); M=np.eye(2,dtype=complex)
    for x in v: M=np.array([[z,-x],[-x*z,1]])/np.sqrt(1-x*x)@M
    return M*z**(-(len(v)//2))
w=0
for N in (2,3,5):
    v=.5*rng.uniform(-1,1,2*N); th=rng.uniform(0,np.pi)
    d1=disc(*ger(v),2*np.cos(th)); d2=disc(*ger(-v),2*np.cos(th)); w=max(w,abs(d1-d2),abs(d1-np.trace(Mv(v,th)).real))
print("Lemma 2.4 discriminants: max error %.1e"%w)
