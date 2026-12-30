# Curated by Paata Ivanisvili
# Third certificate for the two sides of the threshold p_* (integrator; independent of the programs of the constructor, the auditor and the blind reader).
# Let (phi,u) solve phi' = u^(q-1), u' = x u - lam phi^(p-1), phi(0) = 0, u(0) = 1 (Theorem 5).  As long as u > 0, s = phi/phi' solves the scalar equation
#     s' = 1 + (lam s^p - x s)/(p-1),   s(0) = 0,                                                                                       (*)
# and u has a zero if and only if s blows up at a finite x.  By Theorem 5: no blow-up <=> lam <= Lam(p);  blow-up <=> lam > Lam(p).
# (P) If 1 + (lam s_1^p - x_1 s_1)/(p-1) <= 0 at a point x_1, s_1 = s(x_1), then the constant s_1 is an upper barrier for x >= x_1: no blow-up, lam <= Lam(p).
# (Z) Let d = lam s^(p-1) - x.  Then s' = 1 + s d/(p-1), and (for lam = 1) d' = (p-1)s^(p-2) + s^(p-1) d - 1.  If s^(p-1) d > 1 at a point x_1, then s and d increase from there on,
#     s grows at least exponentially, and then s' >= c s^p: blow-up, lam > Lam(p).
# (*) is integrated in ball arithmetic: Taylor polynomial of order N, remainder from the coefficient of order N+1 over an a priori enclosure (Picard).
# The radius is propagated by the mean value theorem (scalar equation), so that it grows only like exp(int f_s).
# Start: for 0 < x <= x0 = 2^-60 and lam = 1 we have x(1-x) <= s(x) <= x(1+x), because |s^p - x s| <= (2x)^p and (2x)^p/(p-1) <= x there.
import sys
from fractions import Fraction as Fr
from flint import arb, fmpq, ctx
ctx.prec=256; N=26
def coeffs(x,y,P,K):                       # Taylor coefficients y_0..y_K of the solution at x with value y; also used with balls for the remainder
    Y=[y]; W=[(P*y.log()).exp()]; e=P-1
    for k in range(K):
        xy=x*Y[k]+(Y[k-1] if k else 0); Y.append(((1 if k==0 else 0)+(W[k]-xy)/e)/(k+1)); m=k+1; t=arb(0)
        for i in range(1,m+1): t+=(P*i-(m-i))*Y[i]*W[m-i]
        W.append(t/(y*m))
    return Y
def hull(a,b): return a.union(b)
def run(p):
    P=arb(fmpq(p.numerator,p.denominator)); e=P-1; x=Fr(1,2**60); X=arb(fmpq(x.numerator,x.denominator)); s=hull(X*(1-X),X*(1+X)); n=0
    assert ((2*X).log()*P).exp()/e<=X
    while x<8:
        h=min(x/16,Fr(1,256)); h=Fr(int(h*2**80),2**80); H=arb(fmpq(h.numerator,h.denominator)); X=arb(fmpq(x.numerator,x.denominator)); I=hull(X,X+H); f=lambda S: 1+((P*S.log()).exp()-I*S)/e
        S=hull(s,s+2*H*f(s))                                   # a priori enclosure
        for _ in range(60):
            T=hull(s,s+H*f(S))
            if S.contains(T): break
            S=hull(S,T); S=S+arb(0,float(S.rad())*0.1+1e-70)
        else: return 'enclosure failed',x,s,n
        m=s.mid(); c=coeffs(X,m,P,N); r=coeffs(I,S,P,N+1)[N+1]; v=arb(0)          # flow of the midpoint, remainder over the whole enclosure
        for k in range(N,-1,-1): v=v*H+c[k]
        D=(H*(P*(e*S.log()).exp()-I)/e).exp()                                      # derivative of the flow in the initial value: exp(int f_s), f_s = (p s^(p-1)-x)/(p-1)
        s=v+r*H**(N+1)+(s-m)*arb(D.upper()); x+=h; n+=1; X=arb(fmpq(x.numerator,x.denominator)); sp=(e*s.log()).exp()
        if 1+s*(sp-X)/e<=0: return 'P: no blow-up, so Lam(p) >= 1',x,s,n
        if x>1 and sp*(sp-X)>1: return 'Z: blow-up, so Lam(p) < 1',x,s,n
    return 'not decided',x,s,n
if __name__=='__main__':
    for a in (sys.argv[1:] or ['1.09','1.1','1.1155','1.115575','1.115577','1.1155773','1.11558','1.1156','1.12','1.15','1.2','1.5','1.9']):
        r,x,s,n=run(Fr(a)); print('p = %-10s %-34s at x_1 = %.4f, s(x_1) in [%s +- %.1e], %d steps'%(a,r,float(x),s.mid().str(12,radius=False),float(s.rad()),n),flush=True)
