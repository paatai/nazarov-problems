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
 (3) Phi is injective on the closed unit disk: |(Phi(z)-Phi(w))/(z-w)| > 0 for |z| = |w| = 1, by an adaptive covering of the
     torus with a Lipschitz bound (binary64; rounding errors are far below the margin 1e-6), and the argument principle.
Usage: python3 cert_bulb.py [data file]          (python-flint, numpy; about ten seconds)"""
import sys
from math import gcd, pi
import numpy as np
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

phi = np.array([complex(a, b)/D for a, b in coef])/np.arange(1, d+1)  # Phi/lambda
j = np.arange(1, d+1)
lip = float(np.sum(np.abs(phi)*j*(j-1)/2))*(1+1e-9)                  # Lipschitz constant in each angle


def quotient(z1, z2):
    """sum_j phi_j sum_{k<j} z1^k z2^(j-1-k), elementwise"""
    val, inner = np.zeros_like(z1), np.zeros_like(z1)
    a = phi[d-1]*np.ones_like(z1)
    cols = [a]
    for k in range(d-2, -1, -1):
        a = phi[k]+z2*a
        cols.append(a)
    for a in cols:                                                    # Horner in z1
        val = val*z1+a
    return val


h = pi/64
g = (np.arange(64)+.5)*2*h
T1, T2 = [x.ravel() for x in np.meshgrid(g, g)]
boxes, low, level = 0, 1e9, 0
while T1.size:
    v = np.empty(T1.size)
    for i in range(0, T1.size, 200000):
        v[i:i+200000] = np.abs(quotient(np.exp(1j*T1[i:i+200000]), np.exp(1j*T2[i:i+200000])))
    bad = v <= 2*h*lip+1e-6
    boxes += int((~bad).sum())
    if (~bad).any():
        low = min(low, float((v[~bad]-2*h*lip).min()))
    T1, T2 = T1[bad], T2[bad]
    h /= 2
    T1 = np.concatenate([T1-h, T1-h, T1+h, T1+h])
    T2 = np.concatenate([T2-h, T2+h, T2-h, T2+h])
    level += 1
    assert level < 14
print("(3) |(Phi(z)-Phi(w))/(z-w)| > 0 on the torus: %d boxes, %d levels; smallest certified lower bound %.2e (for Phi/lambda)" % (boxes, level, low))
print("RESULT: CERTIFIED")
