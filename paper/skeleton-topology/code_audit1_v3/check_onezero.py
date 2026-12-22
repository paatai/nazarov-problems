"""Audit 1 of version 3: independent check of Remark 5.8 (a bulb with exactly one zero).
It reads only the data file of the paper and shares no code with cert_bulb.py.
 A. floating point: boundary conditions of U = log|g o Phi| - |Phi|^2/2 computed from the definition of g;
 B. interval arithmetic (mpmath.iv) for Q itself, not for a polynomial: Q > 0 on (0, pi-e], Q < 0 on [pi+e, 2 pi), Q' < 0 on
    [pi-e, pi+e]; hence exactly one zero, with the right change of sign; and Q' + 2|Phi'|^2 < 0 at this zero;
 C. injectivity of Phi on the closed disk without Kaplan's theorem: (Phi(z)-Phi(w))/(z-w) != 0 for |z| = |w| = 1 on a grid with a
    Lipschitz bound (double precision, margin far above rounding), so Phi is injective on the circle and, by the argument
    principle, on the closed disk; and the winding number of Phi' is 0."""
import sys
import numpy as np
from fractions import Fraction as Fr
from mpmath import iv, mpf, mp
rows = [tuple(map(int, l.split())) for l in open(sys.argv[1] if len(sys.argv) > 1 else '../code/bulb_one_zero.txt') if l.strip()]
(D, Y), co = rows[0], rows[1:]; d = len(co)
# phi_j = lam * (A_{j-1} + i B_{j-1})/(D j); S = sum_j j|phi_j|^2/lam^2 ; lam^2 = (3/2)/S
S = sum(Fr(a*a+b*b, D*D*(k+1)) for k, (a, b) in enumerate(co)); lam2 = Fr(3, 2)/S
print("d = %d, beta = %s i, lambda^2 = %.12f" % (d, Fr(Y, D), float(lam2)))
C = [None]
for m in range(1, d):
    re = im = Fr(0)
    for b in range(1, d-m+1):                       # b * phi_{b+m} * conj(phi_b)
        a1, b1 = co[b+m-1]; a0, b0 = co[b-1]
        re += Fr(a1*a0+b1*b0, (b+m)); im += Fr(b1*a0-a1*b0, (b+m))
    C.append((re*lam2/D/D, im*lam2/D/D))

# A -------------------------------------------------------------------------------------------------------------
lam = float(lam2)**.5; phi = np.array([lam*complex(a, b)/D/(k+1) for k, (a, b) in enumerate(co)]); j = np.arange(1, d+1); be = 1j*Y/D
Phi = lambda z: np.sum(phi*z**j); dPhi = lambda z: np.sum(j*phi*z**(j-1))
T = np.array([sum((2*b+m)*phi[b+m-1]*np.conj(phi[b-1]) for b in range(1, d-m+1)) for m in range(1, d)])
U = lambda z: np.log(abs((z-1)*(z-be)*(1-np.conj(be)*z)))+np.sum(T*z**np.arange(1, d)/np.arange(1, d)).real-abs(Phi(z))**2/2
cf = np.array([complex(float(x), float(y)) for x, y in C[1:]])
def Q(t):
    z = np.exp(1j*t); return .5/np.tan(t/2)+((1+np.conj(be)*z)/(1-np.conj(be)*z)).imag-2*np.sum(cf*z**np.arange(1, d)).imag
h = 1e-5; e1 = e2 = 0
for t in np.linspace(.05, 2*np.pi-.05, 400):
    z = np.exp(1j*t); e1 = max(e1, abs(U(z*(1+h))-U(z*(1-h)))/2/h); e2 = max(e2, abs((U(z*np.exp(1j*h))-U(z*np.exp(-1j*h)))/2/h-Q(t)))
print("A. radial derivative of U on the circle: max %.1e;  angular derivative minus Q: max %.1e" % (e1, e2))

# B -------------------------------------------------------------------------------------------------------------
iv.dps = 25
def I(fr): return iv.mpf(fr.numerator)/iv.mpf(fr.denominator)
CI = [None]+[(I(x), I(y)) for x, y in C[1:]]; y = I(Fr(Y, D)); lam2I = I(lam2)
def cs(m, t): return iv.cos(m*t), iv.sin(m*t)
absC = [None]+[iv.sqrt(a*a+b*b) for a, b in CI[1:]]
L1 = sum((2*m*absC[m] for m in range(1, d)), iv.mpf(0)); L2 = sum((2*m*m*absC[m] for m in range(1, d)), iv.mpf(0))
def smooth(t):                                        # Q - cot/2 at a point t (thin interval)
    s = iv.mpf(0)
    for m in range(1, d):
        c, sn = cs(m, t); s -= 2*(CI[m][0]*sn+CI[m][1]*c)
    c, sn = cs(1, t); return s-2*y*c/(1+y*y-2*y*sn)     # Im (1-iyz)/(1+iyz) = -2y cos/(1+y^2-2y sin)
def dsmooth(t):
    s = iv.mpf(0)
    for m in range(1, d):
        c, sn = cs(m, t); s -= 2*m*(CI[m][0]*c-CI[m][1]*sn)
    c, sn = cs(1, t); den = 1+y*y-2*y*sn
    return s+2*y*sn/den-4*y*y*c*c/(den*den)
# |d/dt of the beta-term| <= 2y/(1-y)^2, |second derivative| <= 2y(1+y)/(1-y)^3   (Im 2iu/(1-u)^2, u = conj(beta) z)
B1 = 2*y/(1-y)**2; B2 = 2*y*(1+y)/(1-y)**3
def Q_int(a, b):                                      # enclosure on [a, b]: Taylor formula of order 2 at the midpoint
    mid = iv.mpf((a+b)/2); r = iv.mpf((b-a)/2); X = iv.mpf([a, b]); R = iv.mpf([-r.b, r.b])
    # cot(t/2)/2 is decreasing: its values on [a, b] are enclosed through its derivative -1/(4 sin^2(t/2)) on [a, b]
    c0 = iv.cos(mid/2)/iv.sin(mid/2)/2; c1 = -1/(4*iv.sin(mid/2)**2); c2 = iv.cos(X/2)/(4*iv.sin(X/2)**3)
    return c0+smooth(mid)+R*(c1+dsmooth(mid))+R*R*c2/2+R*R.b*(L2+B2)/2
def sweep(a, b, sign):
    todo = [(a, b)]; n = 0
    while todo:
        u, v = todo.pop(); q = Q_int(u, v); n += 1
        if (q.a > 0 if sign > 0 else q.b < 0): continue
        assert v-u > 1e-9, (u, v); m = (u+v)/2; todo += [(u, m), (m, v)]
        if n > 20000: raise RuntimeError("too many intervals")
    return n
mp.dps = 25; pi = mp.pi; e = mpf('0.000008'); t1 = mpf('0.001')
sup = sum((2*absC[m] for m in range(1, d)), iv.mpf(0))+2*y/(1-y)            # |Q - cot/2| <= sup
c1 = iv.cos(iv.mpf(t1)/2)/iv.sin(iv.mpf(t1)/2)/2; assert c1.a > sup.b
print("B. near 0 and 2 pi: cot(t/2)/2 >= %.1f > %.1f >= |Q - cot(t/2)/2| for 0 < t <= 0.001" % (float(c1.a), float(sup.b)))
n1 = sweep(t1, pi-e, 1); n2 = sweep(pi+e, 2*pi-t1, -1)
print("   Q > 0 on (0, pi-e]: %d intervals;  Q < 0 on [pi+e, 2 pi): %d intervals;  e = %s" % (n1, n2, e))
lip = sum((k*iv.sqrt(iv.mpf(a*a+b*b))/D for k, (a, b) in enumerate(co)), iv.mpf(0))
def dQ_tot(a, b):                                    # enclosures of Q' and of Q' + 2|Phi'|^2 on [a, b]
    mid = iv.mpf((a+b)/2); r = iv.mpf((b-a)/2)+iv.mpf(mpf(10)**-20); r = iv.mpf([-r.b, r.b]); X = mid+r
    dq = -1/(4*iv.sin(X/2)**2)+dsmooth(mid)+r*(L2+B2); re = im = iv.mpf(0)
    for k, (A, B) in enumerate(co):                  # Phi'(z)/lam at the midpoint
        c, sn = cs(k, mid); re += (A*c-B*sn)/D; im += (A*sn+B*c)/D
    mod = iv.sqrt(re*re+im*im)+r*lip
    return dq, dq+2*lam2I*mod*mod
dq, _ = dQ_tot(pi-e, pi+e); assert dq.b < 0
print("   Q' in [%.5f, %.5f] on [pi-e, pi+e]: exactly one zero in (0, 2 pi), and Q changes its sign from + to - there" % (float(dq.a), float(dq.b)))
a, b = pi-mpf('3.94e-6'), pi-mpf('3.91e-6')
assert (iv.cos(iv.mpf(a)/2)/iv.sin(iv.mpf(a)/2)/2+smooth(iv.mpf(a))).a > 0 > (iv.cos(iv.mpf(b)/2)/iv.sin(iv.mpf(b)/2)/2+smooth(iv.mpf(b))).b
dq, tot = dQ_tot(a, b); assert tot.b < 0
print("   the zero lies in (pi-3.94e-6, pi-3.91e-6); there Q' in [%.6f, %.6f] and Q' + 2|Phi'|^2 in [%.6f, %.6f]" % tuple(float(v) for v in (dq.a, dq.b, tot.a, tot.b)))

# C -------------------------------------------------------------------------------------------------------------
c = np.array([complex(a, b)/D for a, b in co])/j      # Phi/lam
# F(z, w) = (Phi(z)-Phi(w))/(z-w) = sum_j c_j sum_{k<j} z^k w^(j-1-k);  z = e^{i(s+t)}, w = e^{i(s-t)}:
# F = sum_j c_j e^{i(j-1)s} sin(jt)/sin t;   |dF/ds| <= sum (j-1) j |c_j|, |dF/dt| <= sum j(j-1)|c_j| (sum of e^{i(2k-j+1)t})
Ls = float(np.sum(j*(j-1)*abs(c)))               # adaptive covering of s in [0, 2 pi], t in [0, pi/2] (t -> pi - t is s -> s + pi)
hs, ht = np.pi/256, np.pi/1024; S0, T0 = np.meshgrid(hs*(2*np.arange(256)+1), ht*(2*np.arange(256)+1), indexing='ij')
S0, T0 = S0.ravel(), T0.ravel(); total = 0; low = 9e9; level = 0
while len(S0):
    keepS, keepT = [], []
    for i in range(0, len(S0), 20000):
        s1, t1_ = S0[i:i+20000], T0[i:i+20000]
        F = np.abs(np.sum(np.exp(1j*np.outer(s1, j-1))*c*np.sin(np.outer(t1_, j))/np.sin(t1_)[:, None], axis=1))
        total += len(s1); low = min(low, F.min()); bad = F <= Ls*(hs+ht)*(1+1e-9)+1e-9
        keepS.append(s1[bad]); keepT.append(t1_[bad])
    S0, T0 = np.concatenate(keepS), np.concatenate(keepT); hs /= 2; ht /= 2; level += 1
    S0, T0 = np.concatenate([S0-hs, S0-hs, S0+hs, S0+hs]), np.concatenate([T0-ht, T0+ht, T0-ht, T0+ht]); assert level < 12
print("C. (Phi(z)-Phi(w))/(z-w) != 0 for |z| = |w| = 1: covered by %d cells, %d levels; smallest |value|/lambda at a centre %.5f" % (total, level, low))
z = np.exp(2j*np.pi*np.arange(65536)/65536); dP = np.polyval((c*j)[::-1], z)
print("   winding number of Phi': %.6f, min |Phi'|/lambda = %.5f" % (np.sum(np.angle(np.roll(dP, -1)/dP))/2/np.pi, abs(dP).min()))
ps = np.unwrap(np.angle(dP)); ps = np.concatenate([ps, ps])+2*np.pi*np.arange(131072)/65536
print("   largest drop of psi (floating point): %.4f pi" % ((np.maximum.accumulate(ps)-ps).max()/np.pi))
