# Curated by Paata Ivanisvili
# Hostile audit A of N233: explicit chain of the parameters in 6.7 (all quantities as natural logarithms where huge).
# Every constant is written with the numbers that the proofs really give; each parameter uses only earlier ones.
from math import *
def chain(p,C,delta):
    q=min(3,1+1/p); qs=q/(q-2); gam=(q-2)/4; Cp=10/(1-p)
    Cstar=2*C**2/(1-2**-(0.5-1/q))**2
    d0=delta**2/(40*(1+Cstar))
    # Lemma 9 summed over l and k, terms without M
    def SK(K):
        a=24*(1+log(K))/K+12/K
        pw=2*2**(q/2-1)
        a+=pw*(3*2**(q/2)*C**q)*K**(-q/4)*(K**(1-q/4)/(1-q/4))
        a+=pw*(3*2**(q/2)*(C**q+1))*(1+1/(q-2))/K
        return a+2*(1+log(K))/K       # last term from (6.3)
    K=2.0
    while SK(K)>=d0: K*=2
    LK=2*(1+log(K))
    i0=1
    far=lambda i: LK*2**(-i/2)*sqrt(Cp)*sqrt(800)
    near1=lambda i: LK*sqrt(100)*(i+1)*sqrt(4*Cp*2**-i)
    while far(i0)+near1(i0)>=d0/2: i0+=1
    kap=0.5
    while LK*10*(i0+1)*sqrt(32*Cp*kap*(i0+1))>=d0/2: kap/=2
    d1=1.0
    while LK*2*(i0+1)*2*sqrt(d1/kap)>=d0/2: d1/=2
    ld1=log(d1); lm0=log(8/(1-p))-ld1            # m0 = ceil(8/((1-p)d1)), up to rounding
    lN=log(4)+3*lm0-ld1; leps=min(ld1-lN,log(d0/5)); eps=exp(leps) if leps>-700 else 0.0
    C7=4*(2+16*C**2)
    logM=log(8/delta)
    def MT(lM):
        ltau=log(84*(i0+1)**2)-2*log(kap)-lM
        t=LK*2*(i0+1)*sqrt(C7)*exp(ltau/(2*qs)) if ltau<=0 else float('inf')
        return 408*exp(-lM)+t+LK*exp(0.5*(log(128)+lm0+i0*log(2)-log(kap)-lM))
    while MT(logM)>=d0: logM+=1
    total=SK(K)+far(i0)+near1(i0)+LK*10*(i0+1)*sqrt(32*Cp*kap*(i0+1))+LK*4*(i0+1)*sqrt(d1/kap)+2*eps+MT(logM)
    return dict(q=round(q,4),qstar=round(qs,3),Cstar=round(Cstar,1),delta0="%.2e"%d0,K="%.2e"%K,i0=i0,kappa="%.2e"%kap,delta1="%.2e"%d1,log10m0=round(lm0/log(10),1),log10eps=round(leps/log(10),1),log10M=round(logM/log(10),1),ratio=round(total/(5*d0),3))
for p,C,delta in [(0.5,2,0.1),(0.55,2,0.1),(0.75,3,0.01),(0.9,5,0.001),(0.99,10,1e-3)]:
    print(p,C,delta,chain(p,C,delta))
