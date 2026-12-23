# Curated by Paata Ivanisvili
# Line: Theorem F for zeros of multiplicity 6 (also mixed with 2 and 4).  Data dj = L alpha + G_2(alpha), alpha = sum b_i j^(-s_i) cos(omega_i j) in l^6.
# Printed: increments per doubling of n of H_A(truncation of dj at n) (Fact 4: bounded iff Lambda_A(J) finite), of the sum of the squares of b_A(S)(dj-Q(dj)) and of
# the sum of the fourth powers of b_{>=2}(S)(dj-Q(dj)); Q is computed from the definition with an interpolation polynomial R of order M.  The frequencies are multiples
# of 2 pi/26 and the cut points multiples of 52, so the boundary terms have always the same phase.  Quotient of increments < 1: bounded; > 1: unbounded.  Evidence only.
import numpy as np
from lib3 import *
def Rpoly(om,M):
    """real polynomial R of degree < 2 K M with R(z) s = 1+O(|xi|^M) at e^{+-i omega}: Hermite interpolation of 1/(z^{-1}-z^{-3}) = z^3/(z^2-1)"""
    n=2*len(om)*M; Mx=[];rhs=[]
    for w in om:
        z=np.exp(1j*w); t=np.array([z**3/(z*z-1)]); K=64; r=.3*min(abs(z-1),abs(z+1)); u=r*np.exp(2j*np.pi*np.arange(K)/K); F=((z+u)**3/((z+u)**2-1))
        for k in range(M):
            ck=np.mean(F*np.exp(-2j*np.pi*k*np.arange(K)/K))/r**k; row=np.array([math.comb(i,k)*z**(i-k) if i>=k else 0 for i in range(n)]); Mx+=[row.real,row.imag]; rhs+=[ck.real,ck.imag]
    return np.linalg.solve(np.array(Mx),np.array(rhs))
def apply(pol,x): n=len(x)-len(pol)+1; return sum(p*x[k:k+n] for k,p in enumerate(pol))
def run(waves,mult,corr,N=52*2**11):
    """waves: (k,b,s), omega = 2 pi k/26; mult: the numbers m; corr = 1: dj = L alpha+G_2(alpha), 0: dj = L alpha, 2: G_2 without the interaction of different waves"""
    waves=[(2*np.pi*k/26,b,s) for k,b,s in waves]; A=np.array([1.])
    for (w,_,_),m in zip(waves,mult): A=P.polymul(A,P.polyfromroots([2*np.cos(w)]*(2*m)))
    A=A/P.polyval(np.linspace(-2,2,401),A).max(); j=np.arange(N+60); W=[b*np.maximum(j,1.)**(-s)*np.cos(w*j)*np.minimum(1,j/200)**4 for w,b,s in waves]
    al=sum(W); x=Lop(al)
    if corr==1: x=x+G2(al)
    if corr==2: x=x+sum(G2(a) for a in W)
    cuts=[N//2**i for i in range(6,-1,-1)]; h=np.array([HA(x[:n],A) for n in cuts])
    M=max(mult); R=Rpoly([w for w,_,_ in waves],M); u=apply(R,x); q=G2(u); y=x[:len(q)-4]-q[:len(q)-4]; bA=np.array([1.]); b2=np.array([1.])
    for (w,_,_),m in zip(waves,mult):
        for _ in range(m): bA=np.convolve(bA,[1,-2*np.cos(w),1])
        if m>=2:
            for _ in range(m): b2=np.convolve(b2,[1,-2*np.cos(w),1])
    if corr==1 and 1 in mult:      # energy (1/2)(1/2)W_A''(omega) sum |alpha_{+-omega}|^4 of the simple zeros (Proposition 3 and (6.2))
        c=WA(A); en=np.zeros(len(j))
        for (w,b,s),m in zip(waves,mult):
            if m==1: en+=.5*(Wval(c,w+1e-3)+Wval(c,w-1e-3)-2*Wval(c,w))/2e-6*2*(b/2*np.maximum(j,1.)**(-s)*np.minimum(1,j/200)**4)**4
        print('   predicted increments of the l^4 energy of the simple zero:',' '.join('%.2e'%t for t in np.diff([np.cumsum(en)[n] for n in cuts])),'(convergent series, terms j^(-4s))')
    y=y[:-30]; f=np.cumsum(apply(bA,y)**2); g=np.cumsum(apply(b2,y)**4); T=lambda v:' '.join('%.2e'%t for t in v)+'  (last quotient %.3f)'%(v[-1]/v[-2])
    print('   correction %d: H_A %s\n                 |b_A(S)(dj-Q)|_2^2 %s\n                 |b_{>=2}(S)(dj-Q)|_4^4 %s'%(corr,T(np.diff(h)),T(np.diff([f[n-60] for n in cuts])),T(np.diff([g[n-60] for n in cuts]))),flush=True)
print('identity H_A(G(alpha)) = H_{W_A}(alpha)/2, A = (x-0.7)^6:'); al=.4*(np.random.default_rng(5).random(12)-.5); A=P.polyfromroots([.7]*6); print('   %.12f  %.12f'%(HA(G(al),A),H(al,WA(A))/2))
print('one zero of multiplicity 6, omega = 12 pi/26, alpha = 0.6 j^-0.19 cos(omega j): expected quotients 2^(1-6s) = %.3f (bounded), 2^(1-4s) = %.3f (without correction)'%(2**(1-6*.19),2**(1-4*.19)))
for corr in (1,0): run([(6,.6,.19)],[3],corr)
print('multiplicities 6 and 2 at omega and pi-omega, omega = 10 pi/26, alpha = 0.5 j^-0.19 cos(omega j)+0.5 j^-0.27 cos((pi-omega) j)')
for corr in (1,2,0): run([(5,.5,.19),(8,.5,.27)],[3,1],corr)
print('multiplicities 6 and 4, omega_1 = 10 pi/26, omega_2 = 14 pi/26, both waves 0.5 j^-0.19')
for corr in (1,2,0): run([(5,.5,.19),(7,.5,.19)],[3,2],corr)
