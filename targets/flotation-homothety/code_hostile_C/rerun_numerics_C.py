"""Constructor C: numerical evidence (not used in proofs).

 N1  Lemma I:  q (q o psi)(1+e1) = F^4  and  (q o psi)(g^2+2g'^2-gg'') = g^6  on a non-Radon body.
 N2  Prop C' scaling: for fixed small v, R(lam) = ||M^{-1} P_low N|| / ||v||  behaves like 1/lam^2
     (bound K_l d2/lam^2), not like the 1/lam^3 of the earlier remainder bound (d2 + d1/lam)/lam^2.
 N3  Where C^3 fails: exact linear multipliers of R_lam = Phi_lam - Phi_0 and of
     E_lam = R_lam - lam^2 Psi_2 at the disc give sup_k ||R_lam''||/(lam^2 d3) ~ 1/lam and
     sup_k osc E_lam/(lam^4 d3) ~ 1/lam, while the C^4 ratios stay bounded; plus one nonlinear check.
"""
import sys, os
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_B'))
from nb import Body  # noqa: E402

out = []


def say(s):
    print(s)
    out.append(s)


def mk(lam, k):
    b0 = np.arcsin(lam)
    return np.cos(b0) + np.cos(k * np.pi / 2) * np.sin(k * b0) / (k * np.sin(b0))


def spec_d(f, n):
    N = len(f)
    k = np.fft.fftfreq(N, 1.0 / N)
    return np.real(np.fft.ifft((1j * k) ** n * np.fft.fft(f)))


# ---------------------------------------------------------------- N1
body = Body({4: (0.012, 0.004), 6: (-0.006, 0.004), 8: (0.003, 0.0)})
Nn = 2048
th = 2 * np.pi * np.arange(Nn) / Nn
h, h1, r = body.h(th), body.h(th, 1), body.r(th)
assert r.min() > 0.2
ps = body.psi(th)
X = lambda b: np.stack([body.h(b) * np.cos(b) - body.h(b, 1) * np.sin(b),
                        body.h(b) * np.sin(b) + body.h(b, 1) * np.cos(b)])
y = X(ps)
g = np.hypot(y[0], y[1])                  # rho(theta + pi/2)
F = h * g
F1, F2 = spec_d(F, 1), spec_d(F, 2)
g1, g2 = spec_d(g, 1), spec_d(g, 2)
q = r * h ** 3
qpsi = body.r(ps) * body.h(ps) ** 3
e1 = (2 * h * F1 ** 2 - h * F * F2 - 2 * h1 * F * F1) / (F ** 2 * r)
res1 = np.max(np.abs(q * qpsi * (1 + e1) - F ** 4))
res2 = np.max(np.abs(qpsi * (g ** 2 + 2 * g1 ** 2 - g * g2) - g ** 6))
say("N1 Lemma I on h = 1 + .012cos4t+.004sin4t-.006cos6t+.004sin6t+.003cos8t (min r = %.3f; not Radon: osc F = %.3e):"
    % (r.min(), np.ptp(F)))
say("   max|q q(psi)(1+e1) - F^4| = %.2e ;  max|q(psi)(g^2+2g'^2-gg'') - g^6| = %.2e ;  max|e1| = %.3e"
    % (res1, res2, np.max(np.abs(e1))))

# ---------------------------------------------------------------- N2
A = 1e-3
coef = {6: (A, 0.0), 8: (0.2 * A, 0.0), 10: (0.5 * A, 0.0), 14: (0.0, 0.3 * A)}
bv = Body(coef)
Ng = 256
tg = 2 * np.pi * np.arange(Ng) / Ng
v = bv.h(tg) - 1
d1 = np.max(np.abs(v)) + np.max(np.abs(bv.h(tg, 1)))
d2 = d1 + np.max(np.abs(bv.h(tg, 2)))
vhat = np.fft.fft(v) / Ng
kk = np.fft.fftfreq(Ng, 1.0 / Ng).astype(int)
vL2 = np.sqrt(np.sum(np.abs(vhat) ** 2))
say("N2 Prop C' scaling, v = A(cos6t + .2cos8t + .5cos10t + .3sin14t), A=1e-3: d1=%.3e d2=%.3e ||v||_L2=%.3e"
    % (d1, d2, vL2))
say("   lam     |S_low|   R(lam)=||M^-1 P_low N||/||v||   R*lam^2    R*lam^3   bound K_l d2/lam^2   old (d2+d1/lam)/lam^2")
for lam in (0.3, 0.2, 0.1, 0.05, 0.025):
    b0 = np.arcsin(lam)
    PhiL = bv.Phi(lam, tg)
    Phi1 = 0.5 * (np.arcsin(lam) / lam + np.sqrt(1 - lam ** 2))     # (1/2) int_0^1 2 sqrt(1-lam^2 s^2) ds
    mult = np.array([mk(lam, k) if (k % 2 == 0 and k != 0) else 0.0 for k in kk])
    Lv = np.real(np.fft.ifft(mult * vhat * Ng))
    Nf = PhiL - Phi1 - Lv
    Nhat = np.fft.fft(Nf) / Ng
    low = [(i, k) for i, k in enumerate(kk) if k % 4 == 2 and k % 2 == 0 and 6 <= abs(k) <= np.pi / b0]
    R = np.sqrt(sum(abs(Nhat[i] / mult[i]) ** 2 for i, k in low)) / vL2
    say("   %.3f   %4d      %.4e                    %.4e  %.4e   %.3e            %.3e"
        % (lam, len(low), R, R * lam ** 2, R * lam ** 3, 17.22 * d2 / lam ** 2, (d2 + d1 / lam) / lam ** 2))

# ---------------------------------------------------------------- N3
say("N3 C^3 failure of the expansion estimates (exact linear multipliers at the disc, v = A cos kt):")
say("   lam     sup_k ||R''||/(lam^2 d3)  [argmax k]   sup_k ||R''||/(lam^2 d4)   sup_k oscE/(lam^4 d3) [argmax k]   sup_k oscE/(lam^4 d4)")
for lam in (0.2, 0.1, 0.05, 0.025, 0.0125):
    ks = np.arange(4, int(40 / lam), 2)
    ik = np.cos(ks * np.pi / 2)
    m = mk(lam, ks)
    Rk = ks ** 2 * np.abs(m - 1 - ik)
    Ek = 2 * np.abs(m - 1 - ik + (lam ** 2 / 6) * (3 + ik * (ks ** 2 - 1)))
    d3 = 1 + ks + ks ** 2 + ks ** 3
    d4 = d3 + ks ** 4
    a = Rk / (lam ** 2 * d3)
    b = Rk / (lam ** 2 * d4)
    c = Ek / (lam ** 4 * d3)
    dd = Ek / (lam ** 4 * d4)
    say("   %.4f   %9.3f  [k=%4d]             %7.3f                 %9.3f  [k=%4d]             %7.3f"
        % (lam, a.max(), ks[a.argmax()], b.max(), c.max(), ks[c.argmax()], dd.max()))

# nonlinear confirmation: R_lam'' for h = 1 + A cos(k t), small A
lam, k, A3 = 0.05, 18, 1e-6
bk = Body({k: (A3, 0.0)})
Rf = bk.Phi(lam, tg) - bk.Phi0(tg)
R2 = np.max(np.abs(spec_d(Rf, 2)))
lin = A3 * k ** 2 * abs(mk(lam, k) - 1 - np.cos(k * np.pi / 2))
say("   nonlinear check lam=%.2f k=%d A=%.0e: ||R''|| = %.6e vs linear prediction %.6e" % (lam, k, A3, R2, lin))

open(__file__.replace('.py', '.txt'), 'w').write("\n".join(out) + "\n")
