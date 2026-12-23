# Curated by Paata Ivanisvili
"""Floating-point check (mpmath, 150 digits), not part of the proof: for the certificates of certificates_strip.json the polynomial
form (2.10) of constructor_A.md is compared with the Gamma-function formula of the multipliers at several (l, tau)."""
import json, mpmath as mp
from fractions import Fraction as Fr
mp.mp.dps=150
def chk(rec,l,tau):
    s,d=rec['s'],rec['d']; H=(s+1)//2; D=mp.mpf(d)/2+1; x=mp.mpf(l-1)/2; eta=mp.mpf(tau)/2; e=eta**2; X=mp.mpf((l-1)*(l+d-1))/4
    beta={(H,0):mp.mpf(1),(1,0):mp.mpf(-1)}
    for t,k in rec['kappa'].items():
        p,q,r=map(int,t.split(',')); k=mp.mpf(Fr(k).numerator)/Fr(k).denominator
        for pr,sg in (((q,p),1),((r,q),1),((r,p),-1)): beta[pr]=beta.get(pr,mp.mpf(0))+sg*k
    G=lambda u: mp.gamma(x+u+1j*eta)/mp.gamma(x+D-u-1j*eta); c=lambda n: mp.gamma(D-n)/mp.gamma(n-1)
    lhs=sum(b*c(u+v)*mp.im(mp.conj(G(v))*G(u)) for (u,v),b in beta.items() if u+v>=2)
    h=mp.mpf(d)/2; a=[X+e+j*(h-j)+1j*eta*(h-2*j) for j in range(H)]
    pre=[mp.mpf(1)]
    for j in range(H): pre.append(pre[-1]*abs(a[j])**2)
    r=lambda n: mp.fprod((h-i)*(i-1) for i in range(n,H))
    P=mp.mpf(0)
    for (u,v),b in beta.items():
        if u+v<2: continue
        z=mp.mpc(1)
        for j in range(v,u): z*=a[j]
        P+=b*r(u+v)*pre[v]*mp.im(z)/eta
    rhs=c(H)*eta*abs(G(0))**2*P; return lhs,rhs
for rec in json.load(open('certificates_strip.json')):
    for l,tau in ((0,0.5),(1,0.3),(1,8.0),(3,25.0),(12,90.0),(60,300.0)):
        a,b=chk(rec,l,tau); print("s=%d d=%d l=%d tau=%.1f multiplier/const %s  polynomial form %s rel.diff %s"%(rec['s'],rec['d'],l,tau,mp.nstr(a,8),mp.nstr(b,8),mp.nstr(abs(a-b)/abs(b),3)))
