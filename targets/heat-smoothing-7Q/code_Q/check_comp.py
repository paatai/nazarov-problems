# Curated by Paata Ivanisvili
# N213, Line Q: check of the identities (★) and (★★★) on the cube, random data, inner family h_s=(P_s g)^r
import numpy as np
def run(n,r,c,rho,s,rng):
    N=1<<n; X=np.arange(N); G=np.zeros((N,N))
    for j in range(n): G[X,X^(1<<j)]+=.5; G[X,X]-=.5
    w,V=np.linalg.eigh(G); P=lambda t:(V*np.exp(t*w)) @ V.T
    g=P(s) @ np.exp(rng.normal(size=N)*1.5); g1=G @ g; g2=G @ g1; h=g**r; h1=r*g**(r-1)*g1; h2=r*(r-1)*g**(r-2)*g1**2+r*g**(r-1)*g2
    PR=P(rho*s); K=PR @ h; Ks=PR @ h1; Kss=PR @ h2; K1=Ks+rho*G @ K; K2=Kss+2*rho*G @ Ks+rho**2*G @ (G @ K); W=K**(1+c); W/=W.sum(); E=lambda f:(W*f).sum()
    k=K1/K; b2=E((1+c)*c*k*k+(1+c)*K2/K)-E((1+c)*k)**2
    a=G @ K/K; ac=G @ (K**c)/K**c; m=a-ac; Y=c*a+ac; L=Ks/K; z=(1+c)*L+rho*Y; var=lambda f:E(f*f)-E(f)**2
    s1=var(z)+rho**2*E(m*Y)+(1+c)*E(Kss/K-L*L)
    KD=Ks-G @ K; KDD=Kss-2*G @ Ks+G @ (G @ K); s2=var(z-m)+(rho+1)**2*E(m*Y)+(1+c)*E(KDD/K-(KD/K)**2)
    return b2,s1,s2
rng=np.random.default_rng(1)
for p in [(3,1.5,.5,4,.1),(4,1.3,.8,1,.3),(5,1.9,.3,10,.05),(4,2.7,1.6,2,.2)]: print(p,'direct %.10f  (*) %.10f  (***) %.10f'%run(*p,rng))
