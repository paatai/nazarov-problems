# Curated by Paata Ivanisvili
# Symmetry s -> d-s for the kernel of order 15: B_j = box^j B, s_j=15+2j, N=30+2j. Theorem 8(a) of [A4] with I_{2j}B_j=pi^{2j}B says
#   bhat_l[B_j](tau) = prod_{i<j} |(15+l)/2+i+i.eta|^2 * bhat_l[B](tau)   in dimension N.                                         (D)
# (b) series bhat_l = sum_k A_{l,l+2k} m_{l+2k} with m_n from the monomials of B_j;  (a) direct quadrature of B_1 over R x S^{31} (N=32).
import mpmath as mp
from kernel import *
beta=load(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','code_P15','form15.json')); B=V(L_of(beta,16))
def box(f):
    h=defaultdict(Fr)
    for (a,b,c),x in f.items():
        h[a-2,b-2,c]+=x*Fr(a*b,4); h[a,b-2,c-2]+=x*Fr(b*c,4); h[a-2,b,c-2]+=x*Fr(a*c,4)
    return {m:x for m,x in h.items() if x}
def nm(Bm,s,n,eta):                              # n! m_n(tau) by (*)
    h=mp.mpf(n+s)/2; ga={}; gb={}; S=mp.mpf(0)
    for a,b,c,x in Bm:
        if a not in ga: ga[a]=mp.gamma(mp.mpc(h+mp.mpf(a)/2,-eta))
        S+=(x*ga[a]*mp.conj(ga[b]) if b in ga else x*ga[a]*mp.conj(ga.setdefault(b,mp.gamma(mp.mpc(h+mp.mpf(b)/2,-eta))))).real
    return S/2
def prep(f): 
    out=[]
    for (a,b,c),x in f.items():
        r=mp.rgamma(-mp.mpf(c)/2)
        if r: out.append((a,b,c,mp.mpf(x.numerator)/x.denominator*r))
    return out
def bhat(Bm,s,N,l,eta,K):
    return 2*mp.pi**(mp.mpf(N)/2)*mp.fsum(nm(Bm,s,l+2*k,eta)*mp.rgamma(k+1)*mp.rgamma(l+k+mp.mpf(N)/2) for k in range(K))
if __name__=='__main__':
    print('Curated by Paata Ivanisvili'); mp.mp.dps=60; G=B; Bm0=prep(B); js=(1,2,5,15); mx=0; store={}
    for j in range(1,16):
        G=box(G)
        if j not in js: continue
        N=30+2*j; Bmj=prep(G); s=15+2*j
        vs=add(vertex_sum(G)); c=Fr(28)
        for i in range(j): c*=(8+i)**2
        ok=not add(vs,scal(-c,p_s(16+2*j)))
        for l,tau in ((0,1),(1,'0.4'),(2,6),(5,3)):
            eta=mp.mpf(tau)/2; K=260 if j<15 else 330; x=bhat(Bmj,s,N,l,eta,K); y=bhat(Bm0,15,N,l,eta,K)
            for i in range(j): y*=abs(mp.mpc(mp.mpf(15+l)/2+i,eta))**2
            print('j=%2d (s,d)=(%d,%d) vertex sum of B_j exact: %s; l=%d tau=%s: bhat[B_j] = %s, rel. deviation from (D) %s'%(j,s,N,ok,l,tau,mp.nstr(x,10),mp.nstr(abs(x/y-1),3)),flush=True); store[j,l]=x
    # direct quadrature, j=1, N=32, l=2, tau=6 : int dt int_{S^31} B_1(e^t,e^-t,2cosh t-2c)P_2(c)
    mp.mp.dps=15
    import numpy as np
    from numpy.polynomial.legendre import leggauss
    mp.mp.dps=50; G1=box(B); byc=defaultdict(list)
    for (a,b,c),x in G1.items(): byc[c].append((a-b,mp.mpf(x.numerator)/x.denominator))
    def inner(t,l,N):                            # Gauss-Legendre in theta, c=cos(theta), graded at theta=0
        E=mp.exp(t/2); co={c:mp.fsum(x*E**d for d,x in v) for c,v in byc.items()}; T=2*mp.cosh(t); tot=mp.mpf(0); xg,wg=leggauss(40)
        for a0,b0 in ((0,.25),(.25,.6),(.6,1.2),(1.2,2.2),(2.2,float(mp.pi))):
            for u,w in zip(xg,wg):
                th=mp.mpf((a0+b0)/2+(b0-a0)/2*u); c=mp.cos(th); rr=mp.sqrt(T-2*c); Pl={0:1,2:(N*c*c-1)/(N-1)}[l]
                tot+=mp.mpf(w*(b0-a0)/2)*mp.fsum(y*rr**k for k,y in co.items())*Pl*mp.sin(th)**(N-2)
        return tot*2*mp.pi**(mp.mpf(N-1)/2)/mp.gamma(mp.mpf(N-1)/2)
    N,l,tau=32,2,6; tot=mp.mpf(0); xg,wg=leggauss(24)
    for a0,b0 in ((.0,.15),(.15,.4),(.4,.8),(.8,1.5),(1.5,2.5),(2.5,4),(4,6)):
        for u,w in zip(xg,wg): t=(a0+b0)/2+(b0-a0)/2*u; mp.mp.dps=30+int(12*t); tot+=2*w*(b0-a0)/2*inner(mp.mpf(t),l,N)*mp.cos(tau*t)
    mp.mp.dps=20; print('direct quadrature over R x S^31, l=2, tau=6: %s ; relative deviation from the series %s'%(mp.nstr(tot,10),mp.nstr(abs(tot/store[1,2]-1),3)))
