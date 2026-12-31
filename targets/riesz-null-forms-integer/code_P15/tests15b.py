# Curated by Paata Ivanisvili
"""Independent tests (mpmath only, not part of the proof). T1: vertex sum at random triangles from the kernel itself. T2: the kernel -> coefficient of C^n by a contour integral -> Fourier integral, compared with the Gamma formula.
T3: size bound for thin triangles. T4: minimum of the normalized multipliers at random points (own evaluation of the Gamma formula)."""
import mpmath as mp, random, json, sys
from fractions import Fraction as Fr
mp.mp.dps=40; H=8
beta=[(k,Fr(u),Fr(v),Fr(b)) for k,u,v,b in json.load(open('form15.json'))]
f=lambda x: mp.mpf(x.numerator)/x.denominator
BT=[(k,f(u),f(v),f(b)) for k,u,v,b in beta]
def L(P,Q,R):
    D=P*P+Q*Q+R*R-2*P*Q-2*Q*R-2*R*P; X=D/(P*Q)
    return sum(b*X**k*(P**(u-H)*Q**(v-H)-P**(v-H)*Q**(u-H))*R**(1-u-v) for k,u,v,b in BT)
def B(P,Q,R):        # B=VL by differentiation along P->e^t P, Q->e^-t Q, C fixed
    C=P+Q-R; g=lambda t: L(P*mp.exp(t),Q*mp.exp(-t),P*mp.exp(t)+Q*mp.exp(-t)-C)
    return mp.diff(g,0,h=mp.mpf(10)**(-12))
def p15(P,Q,R): return ((P+Q-R)*(P*Q)**(-H)+(P+R-Q)*(P*R)**(-H)+(Q+R-P)*(Q*R)**(-H))/2
def m_formula(n,tau):
    eta=mp.mpf(tau)/2; z=mp.mpf(n-1)/2+1j*eta; tot=mp.mpf(0)
    for k,u,v,b in BT:
        rg=mp.rgamma(u+v-1)
        if rg==0: continue
        for i in range(k+1):
            if 2*i<=n: tot+=b*mp.binomial(k,i)*mp.mpf(-4)**(k-i)/mp.factorial(n-2*i)*mp.im(mp.gamma(z-i+u)*mp.conj(mp.gamma(z-i+v)))*rg
    return tau*tot
def coef(n,t,rad=mp.mpf('1.2'),N=64):
    # coefficient of C^n of beta(t,C)=B(e^t,e^-t,2cosh t-C), contour |C|=rad
    s=mp.mpc(0); P,Q=mp.exp(t),mp.exp(-t)
    def bt(C): 
        g=lambda q: L(P*mp.exp(q),Q*mp.exp(-q),P*mp.exp(q)+Q*mp.exp(-q)-C); return mp.diff(g,0,h=mp.mpf(10)**(-14))
    for j in range(N):
        C=rad*mp.expjpi(2*mp.mpf(j)/N); s+=bt(C)*mp.expjpi(-2*mp.mpf(j)*n/N)
    return mp.re(s/N)/rad**n

mp.mp.dps=36
for n,tau in ((6,4.0),(1,0.7),(2,3.0)):
    val=mp.mpf(0)
    for j in range(0,300):
        t=mp.mpf(j)*mp.mpf('0.1'); val+=(1 if j==0 else 2)*coef(n,t)*mp.cos(tau*t)*mp.mpf('0.1')
    f0=m_formula(n,mp.mpf(tau)); print("T2 (|t|<30): n=%d tau=%g quadrature %s formula %s relative difference %s"%(n,tau,mp.nstr(val,14),mp.nstr(f0,14),mp.nstr(abs(val/f0-1),3)),flush=True)
