# Curated by Paata Ivanisvili
"""energy per site of 2N-periodic x; pure waves."""
import mpmath as mp, numpy as np
from hA import *
def energy(xper, A):
    """xper: list of length 2N (mpf), returns sum over a period of t_k divided by N"""
    phi,cA=phi_poly(A) if isinstance(A[0],Fraction) else phi_poly_mp(A)
    deg=len(phi)-1
    N=len(xper)//2
    pad=deg+2
    n=N+2*pad
    p=np.array([1+xper[(2*(i-pad))%(2*N)]/2 for i in range(n)],dtype=object)
    q=np.array([xper[(2*(i-pad)+1)%(2*N)] for i in range(n)],dtype=object)
    p0=np.array([mp.mpf(1)]*n,dtype=object); q0=np.array([mp.mpf(0)]*n,dtype=object)
    D={0:p0.copy()}; D0={0:p0.copy()}
    tot=mp.mpf(0)
    for k in range(1,len(phi)):
        D=bandmul(D,p,q,n); D0=bandmul(D0,p0,q0,n)
        c=tomp(phi[k]) if isinstance(phi[k],Fraction) else phi[k]
        z=np.array([mp.mpf(0)]*n,dtype=object)
        tot+=c*mp.fsum((D.get(0,z)-D0.get(0,z))[pad:pad+N])
    cc=tomp(cA) if isinstance(cA,Fraction) else cA
    tot-=cc*mp.fsum(mp.log(v) for v in p[pad:pad+N])
    return tot/N
def polymul_mp(a,b):
    r=[mp.mpf(0)]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b): r[i+j]+=u*v
    return r
def phi_poly_mp(A):
    d=len(A)-1; dphi=[mp.mpf(0)]*(d+2)
    for i,a in enumerate(A): dphi[i+1]+=a
    for i,a in enumerate(A):
        for l in range(i): dphi[i-1-l]-=a*mom(l)
    phi=[mp.mpf(0)]+[c/(i+1) for i,c in enumerate(dphi)]
    return phi, mp.fsum(a*mom(i) for i,a in enumerate(A))
if __name__=='__main__':
    for (l,N) in [(5,17),(13,40),(1,3),(1,2),(2,7)]:
        th=mp.pi*l/N; x0=2*mp.cos(th); y1=2*mp.cos(2*th)
        P=[mp.mpf(1)]
        for r,m in [(x0,4),(mp.mpf(2),2),(mp.mpf(-2),2),(y1,2),(-y1,2)]:
            for _ in range(m): P=polymul_mp(P,[-r,mp.mpf(1)])
        P2=[mp.mpf(1)]
        for r,m in [(x0,4),(mp.mpf(2),2),(y1,2),(-y1,2)]:
            for _ in range(m): P2=polymul_mp(P2,[-r,mp.mpf(1)])
        for lam in ['0.04','0.02','0.01']:
            L=mp.mpf(lam)
            x=[L*mp.cos(th*j+mp.mpf('0.3')) for j in range(2*N)]
            e=energy(x,P); e2=energy(x,P2)
            print(l,N,lam,'all zeros: e/lam^6=',mp.nstr(e/L**6,8),'  without zero at -2: e/lam^4=',mp.nstr(e2/L**4,8))
