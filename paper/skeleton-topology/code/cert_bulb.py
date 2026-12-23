"""Certificate for the remark "a bulb with exactly one zero" (Section 5 of the paper).

Data (bulb_one_zero.txt): the first line contains integers D and Y, line k + 2 contains integers A_k, B_k (0 <= k < d).
With c_k = (A_k + i B_k)/D let Phi(zeta) = lambda * sum_{k<d} c_k zeta^(k+1)/(k+1), where lambda > 0 is determined by
sum_j j |phi_j|^2 = 3/2, and let beta = i Y/D.  In the notation of the paper
    q(theta) = cot(theta/2)/2 + Im (1 + conj(beta) z)/(1 - conj(beta) z) - 2 Im sum_{m=1}^{d-1} C_m z^m,   z = exp(i theta),
    C_m = sum_{b=1}^{d-m} b phi_{b+m} conj(phi_b) = lambda^2 sum_l c_{l+m} conj(c_l)/(l+m+1).
Verified:
 (1) in the variable t = cot(theta/2), z = (t+i)/(t-i), we have q = N(t)/M(t) with M > 0 on the real line and a polynomial N with
     rational coefficients, odd degree and positive leading coefficient, which has exactly one real zero t0; the real zeros are
     counted twice, by the rigorous root isolation of FLINT and by a Sturm sequence in exact arithmetic;
 (2) q'(sigma) + 2 |Phi'(exp(i sigma))|^2 < 0 at the zero sigma, in ball arithmetic;
 (3) Phi' has no zero on the closed unit disk, and the continuous function psi(theta) = theta + arg Phi'(exp(i theta)) satisfies
     psi(theta1) - psi(theta2) < 0.8 pi for theta1 < theta2, in ball arithmetic.  By Kaplan's criterion Phi is close-to-convex and
     hence injective on a neighbourhood of the closed unit disk.
Usage: python3 cert_bulb.py [data file]          (python-flint; a few seconds)"""
import sys
from math import gcd
from flint import acb, arb, ctx, fmpq, fmpq_poly, fmpz_poly

ctx.prec = 256
rows = [tuple(int(v) for v in line.split()) for line in open(sys.argv[1] if len(sys.argv) > 1 else 'bulb_one_zero.txt') if line.strip()]
(D, Y), coef = rows[0], rows[1:]
d = len(coef)
c = [(fmpq(a, D), fmpq(b, D)) for a, b in coef]
y = fmpq(Y, D)
lam2 = fmpq(3, 2)/sum((a*a+b*b)/(k+1) for k, (a, b) in enumerate(c))
print("degree of Phi: %d, beta = %d/%d i, lambda^2 = %s" % (d, Y, D, (arb(lam2.p)/arb(lam2.q)).str(12)))
assert 0 < y < 1

# C_m = R_m + i I_m
C = [None]
for m in range(1, d):
    R = I = fmpq(0)
    for l in range(d-m):
        (a, b), (u, v) = c[l+m], c[l]
        R += (a*u+b*v)/(l+m+1)
        I += (b*u-a*v)/(l+m+1)
    C.append((R*lam2, I*lam2))

# z^m = (P_m + i Q_m)/w^m with w = t^2+1 and (t+i)^(2m) = P_m + i Q_m
t, one = fmpq_poly([0, 1]), fmpq_poly([1])
w = t*t+1
P, Q, W = [one], [fmpq_poly([0])], [one]
for m in range(1, d):
    p, r = P[-1], Q[-1]
    P.append(p*(t*t-1)-r*(2*t))
    Q.append(p*(2*t)+r*(t*t-1))
    W.append(W[-1]*w)
# conj(beta) = -i y:  Im (1 - i y z)/(1 + i y z) = -2 y Re z/(1 + y^2 - 2 y Im z) = -2 y (t^2-1)/den
den = (1+y*y)*w-4*y*t
S = fmpq_poly([0])
for m in range(1, d):
    S += (C[m][0]*Q[m]+C[m][1]*P[m])*W[d-1-m]                       # w^(d-1) Im sum C_m z^m
# q = t/2 - 2 S/w^(d-1) - 2 y (t^2-1)/den = N/(2 w^(d-1) den)
N = (t*W[d-1]-4*S)*den-4*y*(t*t-1)*W[d-1]
assert (1+y*y)**2-4*y*y > 0                                          # den has no real zero: discriminant 16y^2-4(1+y^2)^2 < 0
n = N.degree()
assert n % 2 == 1 and N[n] > 0
mult = 1
for i in range(n+1):
    mult = mult*int(N[i].q)//gcd(mult, int(N[i].q))
Z = fmpz_poly([int(N[i].p)*(mult//int(N[i].q)) for i in range(n+1)])
real = [r.real for r, k in Z.complex_roots() if r.imag == 0]
unclear = [r for r, k in Z.complex_roots() if r.imag != 0 and r.imag.contains(0)]
assert not unclear


def sturm_count(p):
    """number of distinct real zeros of p (exact arithmetic)"""
    seq = [p, p.derivative()]
    while seq[-1].degree() > 0:
        r = -(seq[-2] % seq[-1])
        if r.degree() < 0:
            break
        lc = r[r.degree()]
        seq.append(r*(1/lc if lc > 0 else -1/lc))                    # positive multiple of the remainder
    changes = []
    for s in (-1, 1):
        signs = [(1 if p[p.degree()] > 0 else -1)*(s if p.degree() % 2 else 1) for p in seq]
        changes.append(sum(a != b for a, b in zip(signs, signs[1:])))
    return changes[0]-changes[1]


count = sturm_count(N)
print("(1) deg N = %d, positive leading coefficient; real zeros: %d (root isolation), %d (Sturm sequence)" % (n, len(real), count))
assert len(real) == 1 and count == 1
t0 = real[0]
print("    zero at t0 =", t0.str(20))

f = lambda x: arb(x.p)/arb(x.q)
z = acb(t0, 1)/acb(t0, -1)
dphi, zz = acb(0), acb(1)
for a, b in c:
    dphi += acb(f(a), f(b))*zz
    zz *= z
dphi2 = f(lam2)*(dphi.real**2+dphi.imag**2)                          # |Phi'(exp(i sigma))|^2
dq, zz = -(1+t0*t0)/4, z                                             # derivative of cot(theta/2)/2
for m in range(1, d):
    dq -= 2*m*(acb(f(C[m][0]), f(C[m][1]))*zz).real                  # d/dtheta Im(C z^m) = m Re(C z^m)
    zz *= z
bz = acb(0, -f(y))*z
dq += (2*bz/(1-bz)**2).real                                          # d/dtheta Im (1+u)/(1-u) = Re 2u/(1-u)^2, u = conj(beta) z
total = dq+2*dphi2
print("(2) q'(sigma) = %s, 2|Phi'|^2 = %s, sum = %s" % (dq.str(10), (2*dphi2).str(10), total.str(10)))
assert total < 0

# p(theta) = Phi'(exp(i theta))/lambda at theta_j = 2 pi j/num; |p(theta) - p_j| <= step*lip for theta in [theta_j, theta_(j+1)]
ctx.prec = 100
num = 2**16
cc = [acb(f(a), f(b)) for a, b in c]
step = 2*arb.pi()/num
lip = sum((k*abs(x) for k, x in enumerate(cc)), arb(0))
psi, err, low, turn, last = [], [], arb(10), arb(0), None
for j in range(num+1):
    x = acb(arb(2*j)/num).exp_pi_i()
    p = acb(0)
    for y in reversed(cc):
        p = p*x+y
    low = low.min(abs(p))
    e = step*lip/abs(p)                                              # < 1, so |arg p(theta) - arg p_j| <= asin(e) on the interval
    assert e < 1
    if last is not None:
        quot = p/last
        assert quot.real > 0
        turn += quot.arg()
    last = p
    psi.append(j*step+turn)
    err.append(e.asin())
assert abs(turn) < 1                                                 # winding number 0: Phi' has no zero in the disk
drop, top = arb(0), None
for r in range(2):                                                   # two periods: psi(theta + 2 pi) = psi(theta) + 2 pi
    for j in range(num):
        up = psi[j]+err[j]+step+2*arb.pi()*r
        top = up if top is None else top.max(up)
        drop = drop.max(top-(psi[j]-err[j]+2*arb.pi()*r))
print("(3) |Phi'| > %s*lambda on the circle, winding number of Phi' = 0; psi drops by less than %s*pi" % (
    (low-step*lip).lower().str(3, radius=False), (drop/arb.pi()).upper().str(4, radius=False)))
assert drop < 4*arb.pi()/5
print("RESULT: CERTIFIED")
