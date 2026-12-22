# Curated by Paata Ivanisvili
# Numerical check of Theorem O1: for a rigid motif sigma (Thue-Morse of order s) and Y ~ Bin(N,1/2),
# g1(h) = E sigma(h-Y), g2(h,D) = E[sigma(h-Y)chi(h+D-Y) + chi(h-Y)sigma(h+D-Y)].
# Expect max|g1| ~ N^{-(s+1)/2} and max_{D>=1}|g2| ~ N^{-1} (odd s, M0 = 0) or N^{-1/2} (even s).
from math import lgamma, exp, log
def binom_pmf(N):
    return [exp(lgamma(N+1)-lgamma(k+1)-lgamma(N-k+1)-N*log(2)) for k in range(N+1)]
def tm(s):
    c=[1]
    for v in range(s):
        k=2**v; new=[0]*(len(c)+k)
        for i,x in enumerate(c): new[i]+=x; new[i+k]-=x
        c=new
    return c
for s in (2,3,4):
    sg=tm(s); L=len(sg)
    sig=lambda z: sg[z] if 0<=z<L else 0
    chi=lambda z: 1 if 0<=z<L and sg[z]!=0 else 0
    print('s=%d L=%d' % (s,L))
    for N in (400,1600,6400):
        phi=binom_pmf(N)
        hs=range(0,N+L)
        g1=max(abs(sum(phi[y]*sig(h-y) for y in range(max(0,h-L+1),min(N,h)+1))) for h in hs)
        g2=0.0
        for D in range(1,L):
            for h in hs:
                v=sum(phi[y]*(sig(h-y)*chi(h+D-y)+chi(h-y)*sig(h+D-y)) for y in range(max(0,h-L+1),min(N,h)+1))
                if abs(v)>g2: g2=abs(v)
        print('  N=%5d  max|g1|=%.3e (x N^{(s+1)/2}: %.3f)   max|g2|=%.3e (x N: %.3f, x N^0.5: %.3f)' % (N,g1,g1*N**((s+1)/2),g2,g2*N,g2*N**0.5))
