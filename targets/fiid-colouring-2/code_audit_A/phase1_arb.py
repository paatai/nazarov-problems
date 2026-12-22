# Curated by Paata Ivanisvili
"""Audit A, program 1: rigorous enclosures of the numbers of phase 1, written from the text (formulas (2.1)-(2.3), (3.1)-(3.4) at y = 1).
Ball arithmetic (Arb through python-flint).  Usage: phase1_arb.py d q bits < thresholds (100 integers 1000 c_n)  > parameter file.
Output (all bounds are doubles, printed as hexadecimal floats, lower bound first):
  line 1: d q J;  then for n = 1..J: b-class flag (0 if beta_n = 0 exactly), then lo hi of alpha beta gamma delta sigma phi 1-phi P_{n-1} P_n, then lo hi of pi_n(i), 1-pi_n(i), i = 1..d."""
import sys, math
from fractions import Fraction
from flint import arb, ctx, fmpq
d, q, bits = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); ctx.prec = bits
c = [Fraction(int(s), 1000) for s in sys.stdin.read().split()]; J = len(c); assert J == 100, J
def A(f): return arb(fmpq(f.numerator, f.denominator))
def lohi(x):
    """doubles lo <= x <= hi"""
    lo, hi = float(x.mid()), float(x.mid())
    while not arb(lo) <= x: lo = math.nextafter(lo, -math.inf)
    while not arb(hi) >= x: hi = math.nextafter(hi, math.inf)
    return max(lo, 0.0), hi
C = math.comb; one = arb(1)
pi = [[min(Fraction(1), max(Fraction(0), cn-i)) for i in range(d+1)] for cn in c]
p = [[arb(0)]*(d+1)]; p[0] = [arb(0)]*d+[one]; P = [one]; al, be, ga, de, si, flag = [], [], [], [], [], []
for n in range(J):
    pp, pr = p[n], pi[n]; l = [x/P[n] for x in pp]
    a = sum((l[i]*A(pr[i]) for i in range(1, d+1)), arb(0)); g = sum((l[i]*A(pr[i])*(1-a)**(i-1) for i in range(1, d+1)), arb(0))
    # beta = sum l pi (1-(1-a)^(i-1)): exactly 0 iff pi_n(i) = 0 for all i >= 2 (l_n(i) > 0 or not), i.e. c_n <= 2
    f = any(pr[i] > 0 for i in range(2, d+1)); b = sum((l[i]*A(pr[i])*(1-(1-a)**(i-1)) for i in range(2, d+1)), arb(0)) if f else arb(0)
    s = sum((l[i]*A(1-pr[i])*(1-g)**(i-1) for i in range(1, d+1)), arb(0)); de_ = sum((l[i]*A(1-pr[i])*(1-(1-g)**(i-1)) for i in range(1, d+1)), arb(0))
    assert (a-b-g).contains(0) and (1-a-s-de_).contains(0) and s > 0 and a > 0 and de_ > 0 and (b > 0 or not f), n
    new = [arb(0)]+[sum((pp[i]*A(1-pr[i])*C(i-1, k-1)*s**(k-1)*(b+de_)**(i-k) for i in range(k, d+1)), arb(0)) for k in range(1, d+1)]
    p.append(new); P.append(sum(new[1:], arb(0))); assert (P[n+1]-P[n]*s).contains(0) and P[n+1] > 0
    al.append(a); be.append(b); ga.append(g); de.append(de_); si.append(s); flag.append(f)
# B_n(i) at y = 1, then phi_n = sum_i p_n(i) B_n(i-1)/P_n
B = [None]*(J+1); B[J] = [one]*(d+1)
for n in range(J-1, -1, -1):
    pr = pi[n]; a, b, g, dd, s = al[n], be[n], ga[n], de[n], si[n]
    B[n] = [A(min(Fraction(1), max(Fraction(0), c[n]-i)))*(1-(1-a)**i)+A(1-min(Fraction(1), max(Fraction(0), c[n]-i)))*(1-(1-g)**i+sum((C(i, k)*s**k*(b+dd)**(i-k)*B[n+1][k] for k in range(i+1)), arb(0))) for i in range(d+1)]
phi = [sum((p[n][i]*B[n][i-1] for i in range(1, d+1)), arb(0))/P[n] for n in range(1, J+1)]
# the same number with 1-phi = P(v joins I later) computed separately: q_n(i) = P(v in I | i available neighbours after round n)
Q = [None]*(J+1); Q[J] = [arb(0)]*(d+1)
for n in range(J-1, -1, -1):
    a, b, g, dd, s = al[n], be[n], ga[n], de[n], si[n]; Q[n] = []
    for i in range(d+1):
        pr = min(Fraction(1), max(Fraction(0), c[n]-i)); Q[n].append(A(pr)*(1-a)**i+A(1-pr)*sum((C(i, k)*s**k*(b+dd)**(i-k)*Q[n+1][k] for k in range(i+1)), arb(0)))
psi = [sum((p[n][i]*Q[n][i-1] for i in range(1, d+1)), arb(0))/P[n] for n in range(1, J+1)]
assert all((phi[n]+psi[n]-1).contains(0) for n in range(J)) and all(phi[n] > 0 for n in range(J))
rad = max((x.rad().str(2, radius=False) if x.rad() != 0 else '0', x) for x in [P[J]])[0]      # absolute radius of P_J (a string; it is below the range of doubles)
dens = Q[0][d]      # density of I: v with d available neighbours at the start
sys.stderr.write("d=%d q=%d J=%d: bits %d, radius of P_J %s, b-classes %d, classes %d, P_J = %s, density of I = %s\n" % (d, q, J, bits, rad, sum(flag), 3*J+sum(flag)+1, P[J].str(8), dens.str(10)))
print(d, q, J)
for n in range(J):
    out = [str(int(flag[n]))]
    for x in (al[n], be[n], ga[n], de[n], si[n], phi[n], psi[n], P[n], P[n+1]): out += [v.hex() for v in (lohi(x) if not (x is be[n] and not flag[n]) else (0.0, 0.0))]
    for i in range(1, d+1):
        for f in (pi[n][i], 1-pi[n][i]):
            v = float(f); lo = v if Fraction(v) <= f else math.nextafter(v, -math.inf); hi = v if Fraction(v) >= f else math.nextafter(v, math.inf); assert Fraction(lo) <= f <= Fraction(hi) and lo >= 0; out += [lo.hex(), hi.hex()]
    print(" ".join(out))
