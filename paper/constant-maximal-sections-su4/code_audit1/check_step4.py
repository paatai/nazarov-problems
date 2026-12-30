# Curated by Paata Ivanisvili
# Own exact check of two identities used in constructor_A16.md (Steps 2 and 4), at random rational points x of the chamber:
#   l_0(u -> f_0^(u)(x)) = 24 sqrt2 (3a+4b+3c)   and   l_0(u -> f_0^(u)(x) - f_{tau s}^(u)(x)) = sqrt2 Psi_tau(x).
# f_t^(u)(x) = int_G |<x,g.u> - t| dg by Harish-Chandra's formula; Taylor expansion at q in rational arithmetic with u' = sqrt2 u.
import itertools, random, sympy as sp
s,y,tau,e=sp.symbols('s y tau e'); R=sp.Rational; random.seed(7)
def trunc(p,n):                                   # total degree <= n in (s,y)
    p=sp.Poly(sp.expand(p),s,y); return sum(c*s**i*y**j for (i,j),c in p.terms() if i+j<=n)
m=2*s**2+y**2; rho=1-m/2-m**2/8                   # rho' = (1-2s'^2-y'^2)^(1/2) up to order 5
u=[rho+s,-s+y,-s-y,-rho+s]
piu=1
for i,j in itertools.combinations(range(4),2): piu=trunc(piu*(u[i]-u[j]),6)
den=trunc(sp.expand(piu/y),4)
inv=0; d0=den.subs({s:0,y:0}); z=1-sp.expand(den/d0); pw=1
for k in range(5): inv+=pw; pw=trunc(pw*z,4)
inv=trunc(inv,4)/d0
def sign(p): return sp.combinatorics.Permutation(p).signature()
def l0(F):
    c=lambda i,j:sp.Poly(F,s,y).coeff_monomial(s**i*y**j)
    return R(1425,2)*c(0,0)-51*2*c(2,0)-57*2*c(0,2)+3*4*c(4,0)-3*4*c(2,2)+15*4*c(0,4)
def f(x,t):                                       # sqrt2 * f_t^(u)(x), t = tau*s
    pix=sp.prod(x[i]-x[j] for i,j in itertools.combinations(range(4),2)); N=0
    for p in itertools.permutations(range(4)):
        A=x[p[0]]-x[p[3]]; L=trunc(sum(x[p[i]]*u[i] for i in range(4))-t,5); P=1
        for k in range(7): P=trunc(P*L,5)
        N+=sign(list(p))*sp.sign(A)*P
    N=sp.expand(N); assert sp.expand(N.subs(y,0))==0
    return trunc(trunc(sp.expand(N/y),4)*inv,4)*12/(5040*pix)
for trial in range(4):
    a,b,c=[R(random.randint(1,40),random.randint(1,12)) for _ in range(3)]
    x=[0,-a,-a-b,-a-b-c]; mean=sum(x)/4; x=[v-mean for v in x]; D=(a+b)*(b+c)*(a+b+c)
    f0=f(x,0); ft=f(x,tau*s); v0=l0(f0); Psi=(24*tau*(a-c)*(2*a*b+a*c+2*b**2+2*b*c)+12*tau**2*(a**2+c**2+3*a*c+6*b*(a+b+c))+12*tau**3*(a-c)+3*tau**4)/D
    print('a, b, c =',a,b,c,'| l_0(f_0)/(sqrt2 F_0) =',v0/2/(3*a+4*b+3*c),'| l_0(f_0-f_tau)-sqrt2 Psi_tau:',sp.expand(l0(sp.expand(f0-ft))/2-Psi))
