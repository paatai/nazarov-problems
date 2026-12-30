# Curated by Paata Ivanisvili
# N213, Line Q: check of (Q13) on the cube (two-level functional with t-move), random real f
import numpy as np
def run(n,r,c,L1,rho,t,T,R,rng):
    N=1<<n; X=np.arange(N); a=r-1; G=np.zeros((N,N)); fl=[X^(1<<j) for j in range(n)]
    for f in fl: G[X,f]+=.5; G[X,X]-=.5
    w,V=np.linalg.eigh(G); P=lambda s:(V*np.exp(s*w)) @ V.T
    f0=rng.normal(size=N); l=1+L1
    def b(s): u=P(t+s) @ f0; g=P(T+L1*s) @ (u*u); K=P(R+rho*s) @ g**r; return np.log(np.mean(K**(1+c)))
    h=2e-4; num=(-b(2*h)+16*b(h)-30*b(0)+16*b(-h)-b(-2*h))/(12*h*h)
    u=P(t) @ f0; Gam=lambda v:sum(((v-v[f])/2)**2 for f in fl); D=lambda v,f:(v-v[f])/2
    G2=Gam(u)+sum(D(D(u,fl[i]),fl[j])**2 for i in range(n) for j in range(n) if i!=j)
    g=P(T) @ (u*u); NN=P(T) @ Gam(u); N2=P(T) @ G2; th=NN/g; PR=P(R); hh=g**r; K=PR @ hh; W=K**(1+c); W/=W.sum(); mu=PR*hh[None]/K[:,None]; E=lambda f:(W*f).sum(); Em=lambda f:(mu*f).sum(1)
    nu=np.broadcast_to((G @ g/g)[None],(N,N)); H=(K**c)[:,None]*(g**a)[None]; J=np.zeros((N,N))
    for f in fl: J+=.5*(H[np.ix_(f,f)]-H)
    chi=J/H; eta=nu-chi; YJ=a*nu+chi; d=Em(eta); al=G @ K/K; ac=G @ (K**c)/K**c; m=al-ac; Y=c*al+ac; thm=np.broadcast_to(th[None],(N,N)); L=Em(r*l*nu-2*r*thm); z=(1+c)*L+rho*Y; var=lambda f:E(f*f)-E(f)**2
    q=l*YJ-2*r*thm; rt=rho/l; Rr=rt**2*E(m*Y)+2*rt*E(d*Y)+c*E(d*d)+(1+c)*E(Em(eta*YJ))
    return num, var(z-l*d)+(1+c)*E(Em(q*q)-Em(q)**2)+l*l*Rr+4*r*(1+c)*E(Em(np.broadcast_to((N2/g-th**2)[None],(N,N))))
rng=np.random.default_rng(4)
for p in [(3,1.5,.5,3.,12.,.1,.2,.3),(4,1.3,.8,1.,5.,.05,.1,.2),(4,1.8,.6,2.,2.,.2,.3,.1)]: print(p,'finite diff %.7f  formula %.7f'%run(*p,rng))
