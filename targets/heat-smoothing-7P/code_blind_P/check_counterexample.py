# Curated by Paata Ivanisvili
# Independent check: f = x_1...x_m on {-1,1}^m, alpha = 1-2/p, u = indicator of two antipodal vertices.
# If M_f were convex, then M_f(s) <= -m s for all s (M_f(0)=0 and M_f(s) <= C - m s for large s).
import numpy as np, sympy as sp, mpmath as mp
from math import comb
y=sp.symbols('y')
def kappa(al,m):               # (cosh y)^al = sum kappa_j y^j/j!
    s=sp.series(sp.cosh(y)**al,y,0,m+1).removeO(); return [sp.nsimplify(s.coeff(y,j)*sp.factorial(j)) for j in range(m+1)]
# (a) exact limit of e^{m s} * E f (P_s u)^al P_s v / (|u|^al |v|), best v, s -> infinity
al=sp.Rational(1,2); k=kappa(al,8)
print("(a) kappa_0..8 for alpha=1/2:",k)
for m in range(2,11):
    kk=k if m<=8 else kappa(al,m)
    L2=sp.Integer(2)**(-(m-1)*al)*sum(kk[j]**2*comb(m,j) for j in range(m+1)); print("   m=%d  limit L_m = %.5f"%(m,float(sp.sqrt(L2))))
# (b) direct computation on all 2^m vertices, m=8, p=4, no symmetry used
m=8; X=np.array([[1-2*((i>>b)&1) for b in range(m)] for i in range(2**m)]); f=X.prod(1); size=np.array([bin(i).count('1') for i in range(2**m)])
def walsh(g):
    g=g.astype(np.longdouble).copy(); h=1
    while h<len(g):
        g=g.reshape(-1,2*h); a=g[:,:h].copy(); b=g[:,h:].copy(); g[:,:h]=a+b; g[:,h:]=a-b; g=g.reshape(-1); h*=2
    return g
P=lambda g,t: walsh(walsh(g)/len(g)*np.longdouble(t)**size)
u=np.zeros(2**m); u[0]=u[-1]=1; nu=np.sqrt((u**2).mean())
print("(b) m=8, p=4: e^{ms}*value for u = two antipodal vertices (a value > 1 contradicts convexity)")
for t in (0.9,0.7,0.5,0.4,0.3,0.2,0.1):
    r=P(f*np.maximum(P(u,t),0)**0.5,t); val=np.sqrt((r**2).mean())/nu**0.5
    print("   t=e^{-s}=%.1f  s=%.3f  M_f(s)+ms >= %.6f"%(t,-np.log(t),float(np.log(val)-m*np.log(t))))
# (c) the same with 60 digits through the symmetric reduction (Krawtchouk), for small t
mp.mp.dps=60
def g(m,al,t):
    t=mp.mpf(t); a=[((1+t)**(m-k)*(1-t)**k+(1-t)**(m-k)*(1+t)**k)/2**m for k in range(m+1)]
    G=[(-1)**k*a[k]**al for k in range(m+1)]
    kr=lambda j,k: sum((-1)**i*comb(k,i)*comb(m-k,j-i) for i in range(j+1))
    co=[sum(comb(m,k)*G[k]*kr(j,k) for k in range(m+1))/mp.mpf(2)**m/comb(m,j) for j in range(m+1)]
    n2=sum(comb(m,j)*co[j]**2*t**(2*j) for j in range(m+1)); nu=mp.sqrt(mp.mpf(2)/2**m)
    return mp.log(mp.sqrt(n2)/nu**al)-m*mp.log(t)
print("(c) 60 digits, m=8, p=4:",[(t,mp.nstr(g(8,mp.mpf(1)/2,t),12)) for t in ('0.5','0.2','0.1','0.01','0.0001')]," log L_8 =",mp.nstr(mp.log(mp.sqrt(2**mp.mpf(-3.5)*sum(mp.mpf(sp.Rational(k[j]).p)/sp.Rational(k[j]).q*mp.mpf(sp.Rational(k[j]).p)/sp.Rational(k[j]).q*comb(8,j) for j in range(9)))),12))
# (d) other p: smallest m with limit > 1 for this u
print("(d) smallest m with L_m > 1:")
for p in (2.1,2.5,3,4,6,10,50):
    al=mp.mpf(1)-2/mp.mpf(p); T=mp.taylor(lambda z: mp.cosh(z)**al,0,40); K=[T[j]*mp.factorial(j) for j in range(41)]
    for m in range(2,41):
        L=mp.sqrt(2**(-(m-1)*al)*sum(K[j]**2*comb(m,j) for j in range(m+1)))
        if L>1: print("   p=%g: m=%d, L_m=%s"%(p,m,mp.nstr(L,6))); break
    else: print("   p=%g: none up to 40"%p)
