"""Curated by Paata Ivanisvili
Tests of Lemma 3, of condition (C) and of inequality (5.1) of constructor_A2.md on random parameters and grids (floating point)."""
import numpy as np
rng=np.random.default_rng(1)
cn={2:2*np.log(2),3:1.5,4:2/3*(1+2*np.log(2)),5:5/3}
def g(n,Q,al): q=Q**(-1/n); return Q*al+(2-al)**(n+1)/(2-q*al)**n
def Phi(n,Q,a,x):
    q=Q**(-1/n); b=2-a; k=a/b; t=1+k*k*x
    W=1+(n+1)/n*k*x-.5*a*q*(1+(n+1)/n*x)
    return Q*(2-b*t**(-n/2))+(b**(n+1)*t**((n+2)/2)/(2*W)**n if W>0 else np.inf)
def M(n,eta,k): Q=(1-eta)**(-n); m=1/(1+eta*k); return (Q-m**n)/((1+k)*m**(n+1)*eta)
def f(n,eta,k,ka): Mn=M(n,eta,k); return (Mn-n)*k*(1+ka)/ka+Mn*ka*(1+ka)+2*(n+1)/n*k*ka
# 1. implication
bad=0; tot=0; mn=9
for _ in range(400000):
    n=rng.integers(2,7); eta=rng.uniform(0,.95); k=rng.uniform(0.001,1); ka=rng.uniform(k,1)
    if f(n,eta,k,ka)>=2*(n+1)/n:
        al=2*k/(1+k); a=2*ka/(1+ka); x=(a/al)**(2/n)-1; Q=(1-eta)**(-n)
        d=Phi(n,Q,a,x)-g(n,Q,al); tot+=1; mn=min(mn,d/Q)
        if d<-1e-9*Q: bad+=1
print("implication: cases",tot,"violations",bad,"min diff/Q",mn)
# 2. condition for k>=kappa_0(eta)
for n in (2,3,4,5):
    w=(9,)
    for eta in np.linspace(.001,n/(n+1),400):
        D=np.exp(-n*cn[n]*eta); k0=D/(2-D)
        ka=np.linspace(k0,1,4000); v=(f(n,eta,k0,ka)).min()-2*(n+1)/n
        if v<w[0]: w=(v,eta,k0)
    print("n",n,"min of f-2(n+1)/n over eta:",w)
# 3. final inequality: W_n(eta)=(1+n eta)[(1-eta)^-n-1-n eta]/eta^2 against n exp(n c_n eta)
for n in (2,3,4,5):
    e=np.linspace(.001,.999,5000); r=(1+n*e)*((1-e)**(-n)-1-n*e)/e**2/(n*np.exp(n*cn[n]*e)); print("n",n,"min ratio",r.min(),"at",e[r.argmin()])
