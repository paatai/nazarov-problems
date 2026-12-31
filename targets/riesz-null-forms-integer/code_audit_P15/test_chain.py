# Curated by Paata Ivanisvili
# The chain of Section 5 for non-integer s, on the level of multipliers (numerical test, 60 digits).
# Integration over fibres I_j : order s' -> s=s'-j:  n! m_n[I_jG] = pi^j |Gamma((s+n)/2+i.eta)|^2 sum_k ((j/2)_k/k!) M_{n+2k}[G]/|Gamma((s'+n)/2+k+i.eta)|^2,  M_n=n! m_n
# ([A], Remark 3.6; tested here for j=2, 4 against I_{2j}box^jB=pi^{2j}B).
import mpmath as mp
from test_duality import *
mp.mp.dps=60; B1=box(B); B2_=box(B1); P0,P1,P2=prep(B),prep(B1),prep(B2_)
from functools import lru_cache
@lru_cache(None)
def M(j,n,eta): return nm({0:P0,1:P1,2:P2}[j],15+2*j,n,mp.mpf(eta))
def fibre(jj,G,n,eta,K=170):                     # n! m_n[I_jj B_G]
    e=mp.mpf(eta); sp=15+2*G; s=sp-jj; S=mp.mpf(0); c=mp.mpf(1)
    for k in range(K):
        S+=c*M(G,n+2*k,eta)/abs(mp.gamma(mp.mpc(mp.mpf(sp+n)/2+k,e)))**2; c*=(mp.mpf(jj)/2+k)/(k+1)
    return mp.pi**jj*abs(mp.gamma(mp.mpc((s+n)/mp.mpf(2),e)))**2*S
if __name__=='__main__':
    print('Curated by Paata Ivanisvili'); E=('0.05','0.7','3','9')
    d=max(abs(fibre(2,1,n,e)/(mp.pi**2*M(0,n,e))-1) for n in (0,1,4,9) for e in E); print('I_2 box B = pi^2 B, multipliers n=0,1,4,9, eta in',E,': largest relative deviation',mp.nstr(d,3))
    d=max(abs(fibre(4,2,n,e)/(mp.pi**4*M(0,n,e))-1) for n in (0,1,4,9) for e in E); print('I_4 box^2 B = pi^4 B: largest relative deviation',mp.nstr(d,3))
    J=mp.mpf('2.5')                              # (s,d)=(16.5,31): N=34, kernel I_{2.5}B_2 ; (14.5,d): kernel I_{2.5}B_1
    neg=[(n,e) for n in range(0,26) for e in E if fibre(J,2,n,e)<=0]; print('s=16.5: multipliers m_n[I_{2.5}B_2] that are negative (n<26):',len(neg),neg[:6])
    for l in (0,1,2,3,6):
        for e in ('0.05','1','6'):
            S=mp.fsum(fibre(J,2,l+2*k,e,130)*mp.rgamma(k+1)*mp.rgamma(l+k+mp.mpf(31)/2) for k in range(60)); assert S>0
        print('(s,d)=(16.5,31), l=%d: bhat_l > 0 for eta=.05,1,6 ; value at eta=6: %s'%(l,mp.nstr(S*2*mp.pi**mp.mpf('15.5'),6)),flush=True)
    pos=all(fibre(J,1,n,e)>0 for n in list(range(0,30))+[45,80] for e in E); print('s=14.5: all multipliers m_n[I_{2.5}B_1] > 0 (n<30, 45, 80):',pos,'-> (14.5,d) positive for every d in this test')
