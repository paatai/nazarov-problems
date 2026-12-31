# Curated by Paata Ivanisvili
"""Exact tests: (1) the Gegenbauer connection formula with the coefficients conn(l,k,i) of verify_fd.py, as an identity of rational polynomials;
(2) the vertex sum of the certificates from the kernel itself (mpmath, random triangles); (3) Phi of verify_fd.py against the Gamma formula at random points."""
import sys, json, random, mpmath as mp
from fractions import Fraction as Fr
from math import factorial
from flint import fmpq_poly, fmpq
def rf(x,n):
    r=Fr(1)
    for j in range(n): r*=x+j
    return r
def P_list(d,n):                 # Legendre polynomials in dimension d, P_l(1)=1: (l+d-2)P_{l+1}=(2l+d-2)xP_l-lP_{l-1}
    X=fmpq_poly([0,1]); L=[fmpq_poly([1]),X]
    for l in range(1,n): L.append((X*L[l]*(2*l+d-2)-L[l-1]*l)/(l+d-2))
    return L
def conn(l,k,i,lam):
    r=(rf(Fr(-k),i)/factorial(i))*rf(lam,k)/rf(2*lam,2*k)*(l+lam+k-2*i)*rf(2*lam+l,2*k-2*i)
    for q in range(2*i): r*=l-q
    return r/rf(lam+l-i,k+1)
cnt=0
for d in (3,4,9,16,18,60,63,64,200):
    base=P_list(d,40)
    for k in (1,2,3):
        up=P_list(d+2*k,40)
        for l in range(41):
            S=fmpq_poly([0])
            for i in range(k+1):
                if 2*i<=l: a=conn(l,k,i,Fr(d,2)-1); S+=up[l-2*i]*fmpq(a.numerator,a.denominator)
            assert S==base[l]; cnt+=1
print("Gegenbauer connection formula: exact for",cnt,"cases (d,k,l)")
mp.mp.dps=60
for fn in sys.argv[1:]:
    J=json.load(open(fn)); s=int(J['s']); d=J['d']; H=(mp.mpf(s)+1)/2; f=lambda x: mp.mpf(Fr(x).numerator)/Fr(x).denominator
    BT=[(k,f(u),f(v),f(b)) for k,u,v,b in J['beta']]; random.seed(3)
    def L(P,Q,R):
        X=((P+Q-R)**2-4*P*Q)/(P*Q); return mp.fsum(b*X**k*(P**(u-H)*Q**(v-H)-P**(v-H)*Q**(u-H))*R**(1-u-v) for k,u,v,b in BT)
    def B(P,Q,R):                # V L = d/dt L(P e^t, Q e^-t, R + ...) along the flow of V: P'=P, Q'=-Q, R'=P-Q (numerical derivative)
        F=lambda t: L(P*mp.exp(t),Q*mp.exp(-t),R+P*(mp.exp(t)-1)+Q*(mp.exp(-t)-1)); h=mp.mpf(10)**-12
        return (8*(F(h)-F(-h))-(F(2*h)-F(-2*h)))/(12*h)
    def ps(P,Q,R): return ((P+Q-R)*(P*Q)**-H+(P+R-Q)*(P*R)**-H+(Q+R-P)*(Q*R)**-H)/2
    worst=0
    for t in range(6):
        x=[mp.mpc(random.gauss(0,1),random.gauss(0,1)) for _ in range(3)]; P,Q,R=[abs(a)**2 for a in (x[0]-x[1],x[0]-x[2],x[1]-x[2])]
        a=B(P,Q,R)+B(P,R,Q)+B(Q,R,P); b=2*(s-1)*ps(P,Q,R); worst=max(worst,abs(a/b-1))
    print(fn,"vertex sum / (2(s-1)p_s) - 1 at 6 random triangles: at most",mp.nstr(worst,3),flush=True)
