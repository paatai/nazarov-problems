# Hostile audit A: tests of Section 3 for real j (own code; evidence only). Base form: order s'=13 (all dimensions).
# (a) vertex sum of I_j B' (j>1) and of the continued kernel J_j (0<j<1, formula (3.6)) against the constant of (3.4);
# (b) the kernel at given triangles against the series B = sum_n C^n k_n with the multipliers of Remark 3.6 (valid for all real j>0);
# (c) multipliers of the new pairs (s,d) from Remark 3.6 and (2.8): sign for many (s,d,l,tau), also for pairs where the kernel of [I] fails.
import numpy as np, sys, time
from scipy.special import roots_jacobi, loggamma, gammaln
from aud2_numeric import FORMS, laurent, dR
from fractions import Fraction as Fr
LD=np.longdouble
beta,K=FORMS[(13,None)]; H1=7; B1=laurent(beta,H1); dB1=dR(B1)
CF={}
def ev(B,P,Q,R):
    """Laurent polynomial by tables of powers (long double)"""
    if id(B) not in CF: CF[id(B)]=[(k,LD(v.numerator)/LD(v.denominator)) for k,v in B.items()]
    T=CF[id(B)]; X=[np.asarray(q,LD) for q in (P,Q,R)]; W=[]
    for i,x in enumerate(X):
        es=sorted(set(k[i] for k,_ in T)); d={}
        for e in es: d[e]=x**int(e)
        W.append(d)
    by={}
    for (a,b,c),v in T: by.setdefault((a,b),[]).append((c,v))
    S=0
    for (a,b),L in by.items():
        r=0
        for c,v in L: r=r+v*W[2][c]
        S=S+W[0][a]*W[1][b]*r
    return S
x0,w0=np.polynomial.legendre.leggauss(14)
def panels(p): return np.concatenate([(a+b)/2+(b-a)/2*x0 for a,b in zip(p,p[1:])]),np.concatenate([(b-a)/2*w0 for a,b in zip(p,p[1:])])
def Ij(P,Q,R,j,nx=48):
    """(3.6) for every j>0 (equal to (3.2) for j>1). rho=u^(1/j) near 0 removes the singularity rho^(j-1)."""
    from math import gamma,pi
    xi,wx=roots_jacobi(nx,(j-1)/2,(j-1)/2)
    ug,wg=panels([0,.25,1.0]); r1=ug**(1/j); w1=wg/j                     # int_0^1 rho^(j-1) f = int_0^1 f(u^(1/j)) du/j
    rg,wr=panels([1,1.6,2.8,5,10,24]); w2=wr*rg**(j-1)
    r=np.concatenate([r1,rg]); w=np.concatenate([w1,w2]); s=0; a=r[:,None]**2; b=r[None,:]**2; rr=r[:,None]*r[None,:]; WW=w[:,None]*w[None,:]
    for xx,ww in zip(xi,wx):
        X=(P+a,Q+b,R+a+b-2*rr*xx)
        s+=ww*float(((ev(B1,*X)-2*xx/j*rr*ev(dB1,*X))*WW).sum())
    return 2**j*pi**(j-1)*j/gamma(j)*s
def ps(P,Q,R,s): H=(s+1)/2; return .5*((P+Q-R)*(P*Q)**-H+(P+R-Q)*(P*R)**-H+(Q+R-P)*(Q*R)**-H)
def test_vertex():
    from math import gamma,pi
    print('--- (a) vertex sum of the kernel of order s=13-j divided by c pi^j Gamma(H)^2/Gamma(H\')^2 p_s  (should be 1), c=24')
    for j in (0.3,0.5,0.8,1.0,1.7,2.5,4.0):
        s=13-j;H=(s+1)/2; row=[]
        for (P,Q,R) in ((1.0,1.3,0.8),(1.0,1.1,1.9)):
            v=Ij(P,Q,R,j)+Ij(P,R,Q,j)+Ij(Q,R,P,j); row.append(v/(24*pi**j*(gamma(H)/gamma(H1))**2*ps(P,Q,R,s)))
        print(f'  j={j}: '+' '.join(f'{x:.7f}' for x in row),flush=True)
# ---- multipliers m'_n of the base form from (2.7) and m_n from Remark 3.6
BE={k:float(v) for k,v in beta.items()}
def Pi13(x,e):
    from math import gamma
    S=0
    for (u,v),b in BE.items():
        if u+v<2: continue
        r=gamma(H1-1)/gamma(u+v-1); f=1
        for i in range(-K,v): f=f*((x+i)**2+e)
        re,im=1.0,0.0
        for i in range(v,u): re,im=re*(x+i)-e*im, re+im*(x+i)
        S=S+b*r*f*im
    return S
def log_m1(n,tau):                      # log of m'_n(tau) (positive), tau>0
    from math import gamma
    x=(n-1)/2; eta=tau/2; return np.log(tau*eta*Pi13(x,eta*eta)/gamma(H1-1))+2*np.real(loggamma(x-K+1j*eta))-gammaln(n+1)
def m_n(n,tau,j,N=4000):
    k=np.arange(N); s=13-j; nn=n+2*k
    lw=j*np.log(np.pi)+gammaln(nn+1)-gammaln(n+1)-gammaln(k+1)+gammaln(j/2+k)-gammaln(j/2)+2*np.real(loggamma((s+n-1j*tau)/2))-2*np.real(loggamma((13+nn-1j*tau)/2))
    lm=np.array([log_m1(int(q),tau) for q in nn]); t=np.exp(lw+lm); return t.sum(),t[-1]*N
def test_series():
    print('--- (b) the kernel at a triangle: quadrature (3.6) against sum_n C^n k_n, k_n = inverse transform of Remark 3.6')
    from math import log
    for j in (0.4,0.7,2.5):
        s=13-j
        for (P,Q,R) in ((1.0,1.3,1.9),(1.0,1.5,2.9)):
            C=P+Q-R; t=.5*log(P/Q); tg,tw=panels([1e-9,1,2,4,7,11,16,24,34]); S=0
            for n in range(0,26):
                m=np.array([m_n(n,ta,j,400)[0] for ta in tg]); S+=C**n*(P*Q)**(-(s+n)/2)*2*(m*np.cos(tg*t)*tw).sum()/(2*np.pi)
            a=Ij(P,Q,R,j); print(f'  j={j} (P,Q,R)=({P},{Q},{R}): {a:.8e} / {S:.8e}  relative difference {abs(a-S)/abs(a):.1e}',flush=True)
def bhat(l,tau,j,d,N=1500):
    """(2.8): sum_k A_{l,l+2k} m_{l+2k}"""
    S=0
    for k in range(0,60):
        n=l+2*k; A=np.log(2)+d/2*np.log(np.pi)+gammaln(n+1)-gammaln(k+1)-gammaln(l+k+d/2); S+=np.exp(A)*m_n(n,tau,j,N)[0]
    return S
def test_new_pairs():
    print('--- (c) multipliers of I_jB\' for new pairs (s,d), from Remark 3.6 and (2.8); minimum over l=0..4, tau=0.1,0.3,1,3,8 of bhat_l/tau^2; and the sign of b_0(0.1) for the kernel of [I]')
    from mpmath import gamma as G, mpc
    for s,d in ((6.0,12),(6.5,13),(7.5,15),(12.5,16),(12.5,40),(9.3,31),(3.7,60),(11.99,25)):
        v=[bhat(l,ta,13-s,d,1200)/ta**2 for l in range(5) for ta in (.1,.3,1.,3.,8.)]
        k=G((s+.1j)/2)*G((-1-.1j)/2)/(G((d-s-.1j)/2)*G((d+1+.1j)/2)); print(f'  (s,d)=({s},{d}): min {min(v):.3e} > 0: {min(v)>0};  kernel of [I]: b_0(0.1) {"negative" if k.imag<0 else "positive"}',flush=True)
if __name__=='__main__':
    t=time.time()
    if len(sys.argv)>1: test_new_pairs()
    else: test_vertex(); test_series()
    print(f'[{time.time()-t:.0f}s]')
