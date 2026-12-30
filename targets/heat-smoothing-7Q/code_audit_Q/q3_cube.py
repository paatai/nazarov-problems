# Curated by Paata Ivanisvili
# own checks: (A) Theorem Q3 on random symmetric Markov semigroups; (B) sign of E_Pi MY on the cube and elsewhere; (C) Prop. 1 on the cube
import numpy as np, itertools
from scipy.linalg import expm
rng=np.random.default_rng(5)
c2=np.array([1/90,-3/20,3/2,-49/18,3/2,-3/20,1/90])
def d2(fun,s,h): return (c2 @ np.array([fun(s+k*h) for k in range(-3,4)]))/h**2
# (A)
worst=0
for tr in range(20):
    N=rng.integers(3,8); W=rng.random((N,N)); W=(W+W.T)/2; np.fill_diagonal(W,0)
    pi=rng.random(N); pi/=pi.sum()             # reversible measure, not uniform
    Q=W/pi[:,None]; Lg=Q-np.diag(Q.sum(1))      # generator symmetric in L2(pi)
    a0,a1,a2=rng.normal(size=(3,N))*0.7
    h=lambda s:np.exp(a0+a1*s+a2*np.sin(s)); hs=lambda s:h(s)*(a1+a2*np.cos(s)); hss=lambda s:h(s)*((a1+a2*np.cos(s))**2-a2*np.sin(s))
    c,rho,kap=rng.normal(size=3)*1.3; R0=1.0; s0=0.2
    F=lambda s:pi @ (expm((R0+rho*s)*Lg) @ h(s))**(1+c)
    R=R0+rho*s0; P=expm(R*Lg); K=P @ h(s0)
    K1=P @ hs(s0); K2=P @ hss(s0); A=Lg @ K/K; Ac=Lg @ (K**c)/K**c; M=A-Ac; Y=c*A+Ac; ze=(1+c)*K1/K+rho*Y
    Pi=pi*K**(1+c)/F(s0); E=lambda v:Pi @ v
    Dk=(K2-2*kap*Lg @ K1+kap**2*Lg @ (Lg @ K))/K-(K1/K-kap*A)**2
    rhs=E((ze-kap*M)**2)-E(ze-kap*M)**2+(rho+kap)**2*E(M*Y)+(1+c)*E(Dk)
    lhs=d2(lambda s:np.log(F(s)),s0,0.01); worst=max(worst,abs(lhs-rhs)/(1+abs(rhs)))
print("(A) Q3 identity, 20 random reversible chains (non-uniform measure): max relative error %.2e"%worst)
# (B)
def cube(n):
    X=np.array(list(itertools.product([1,-1],repeat=n))); idx={tuple(x):i for i,x in enumerate(X)}
    S=[np.array([idx[tuple(np.where(np.arange(n)==i,-x,x))] for x in X]) for i in range(n)]
    return X,S
def EMY(g,c,S):
    L=lambda v:sum(0.5*(v[s]-v) for s in S); A=L(g)/g; Ac=L(g**c)/g**c; w=g**(1+c); w=w/w.sum(); return w @ ((A-Ac)*(c*A+Ac)), w @ ((A)**2)
mn={}
for c in (0.0,0.2,0.5,0.8,1.0,1.2,2.0):
    m=1e9
    for tr in range(4000):
        n=rng.integers(2,5); X,S=cube(n); g=np.exp(rng.normal(size=2**n)*rng.choice([0.3,1,3])); v,z=EMY(g,c,S); m=min(m,v/(z+1e-300))
    mn[c]=m
print("(B) min over random g>0 on cubes n=2..4 of E MY / E A^2:",{k:float('%.3g'%v) for k,v in mn.items()})
# (B') general reversible chains with 0<=c<=1
bad=0
for tr in range(20000):
    N=3; W=np.zeros((3,3)); W[0,1]=W[1,0]=rng.random(); W[1,2]=W[2,1]=rng.random(); W[0,2]=W[2,0]=rng.random()*rng.integers(0,2)
    pi=rng.random(N); pi/=pi.sum(); Q=W/pi[:,None]; Lg=Q-np.diag(Q.sum(1)); g=np.exp(rng.normal(size=3)*2); c=rng.random()
    A=Lg @ g/g; Ac=Lg @ g**c/g**c; w=pi*g**(1+c); w/=w.sum()
    if w @ ((A-Ac)*(c*A+Ac))< -1e-9*(w @ A**2): bad+=1
print("(B') three-point reversible chains, 0<c<1: number of negative values of E MY among 20000:",bad)
