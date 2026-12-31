# Curated by Paata Ivanisvili
"""Random test (python-flint balls, Gamma functions evaluated directly, not the polynomials of verify_fd.py): sign and size of the multipliers of the certificates.
Phi~=b_l/(2 pi^{d/2} tau eta |Gamma(w)/Gamma(y)|^2), w=z-2, y=conj(z)+d/2+3; normalized by the largest single term."""
import sys, json, random
from fractions import Fraction as Fr
from math import factorial
from flint import arb, acb, fmpq, ctx
from multiprocessing import Pool
ctx.prec=700
def rf(x,n):
    r=Fr(1)
    for j in range(n): r*=x+j
    return r
q=lambda x: arb(fmpq(Fr(x).numerator,Fr(x).denominator))
def conn(l,k,i,lam):
    r=(rf(Fr(-k),i)/factorial(i))*rf(lam,k)/rf(2*lam,2*k)*(l+lam+k-2*i)*rf(2*lam+l,2*k-2*i)
    for j in range(2*i): r*=l-j
    return r/rf(lam+l-i,k+1)
def run(fn):
    J=json.load(open(fn)); s=int(J['s']); d=J['d']; BT=[(k,Fr(u),Fr(v),Fr(b)) for k,u,v,b in J['beta']]; De=Fr(d,2)+1; lam=Fr(d,2)-1; random.seed(11); mn=None; mx=0
    CO=[(k,u,v,q(b)*arb(-4)**k*q(rf(Fr(d-1,2),k))*q(De+k-u-v).gamma()*q(u+v-1).rgamma()) for k,u,v,b in BT if not ((u+v).denominator==1 and u+v<=1)]
    for t in range(250):
        r=10**random.uniform(-0.3,4.5); l=int(2*r*random.random()**2)+random.choice([0,0,1]); x=Fr(l-1,2); eta=arb(random.choice([r*random.random(),random.uniform(0.01,6),(r*r-float(x)**2)**.5 if r>float(x) else 1.0]))
        z=acb(q(x),eta); lg0=(z-2).lgamma(); lg1=(acb(q(x),-eta)+acb(q(De+2))).lgamma(); G={}
        def g(k,i,u):
            if (k-i,i,u) not in G: G[(k-i,i,u)]=((z+acb(q(u-i))).lgamma()-(acb(q(x),-eta)+acb(q(De+k-i-u))).lgamma()-lg0+lg1).exp()
            return G[(k-i,i,u)]
        S=arb(0); big=arb(0)
        for k,u,v,c in CO:
            for i in range(k+1):
                if 2*i<=l:
                    T=c*q(conn(l,k,i,lam))*(g(k,i,v).conjugate()*g(k,i,u)).imag; S+=T; big=big.max(abs(T))
        assert S>0,(fn,l,eta,S); v=float((S/big).mid()); mn=v if mn is None else min(mn,v)
    return f"{fn}: 250 random multipliers (|z| up to 3*10^4) all positive; smallest value / largest single term {mn:.1e}"
if __name__=='__main__':
    with Pool(6) as p:
        for o in p.imap(run,sys.argv[1:]): print(o,flush=True)
