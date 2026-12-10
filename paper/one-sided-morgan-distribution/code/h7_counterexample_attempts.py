"""Hostile audit A, script h7: counterexample attempts (p = 2) and the claims of Remark 4.4 / end of Example 3.3.

(a) Critical functions other than the centered Gaussian (refutes "only the centered Gaussian reaches sqrt(BB') = pi"
    in Remark 4.4): f = gamma(x - y) e^{2 pi i X x} with y, X >= 0, and the two-atom f = gamma(x) + gamma(x-3) e^{4 pi i x}.
    fhat is computed by quadrature and compared with the closed form; then sup_{x<0}|f|/gamma and sup_{xi<0}|fhat|/gamma.
(b) Spread-out exceptional sets for Theorem M: fhat = gamma + 0.3 sum_j gamma(. + X_j), X_j = 12, 50, 200 (time side
    pointwise Gaussian, B = pi).  Effective distributional constant B'_eff(t) and the log-integral slope that the proof of
    Theorem M actually uses.  Expected: no contradiction (B'_eff < pi at every finite level; slope -> 1 = threshold).
(c) Infinitely many temporarily far bumps: fhat = gamma + sum_j gamma(X_j/2) gamma(. + X_j), X_j = 2^j.  At every level the
    exceptional set has measure O(t) (a Gaussian distribution majorant holds), yet its far end escapes like -c t and the
    escaping components are infinitely many; this is compatible with K-localization, so the last paragraph of Example 3.3
    ("unbounded lambda_k means ... exactly the failure of (LOC)") is not right as stated.
"""
import numpy as np
from scipy import integrate
from scipy.special import logsumexp

PI = np.pi
g = lambda x: np.exp(-PI * x * x)


def ft(f, xi):
    re = integrate.quad(lambda x: (f(x) * np.exp(-2j * PI * x * xi)).real, -12, 15, limit=400)[0]
    im = integrate.quad(lambda x: (f(x) * np.exp(-2j * PI * x * xi)).imag, -12, 15, limit=400)[0]
    return re + 1j * im


print("(a) critical examples (B = B' = pi pointwise on R_-, hence also in distribution):")
cases = {
    "y=0.5,X=0": (lambda x: g(x - 0.5), lambda s: np.exp(-2j * PI * s * 0.5) * g(s), 1.0),
    "y=0,X=1.3": (lambda x: g(x) * np.exp(2j * PI * 1.3 * x), lambda s: g(s - 1.3), 1.0),
    "y=2,X=3": (lambda x: g(x - 2) * np.exp(6j * PI * x), lambda s: np.exp(-2j * PI * (s - 3) * 2) * g(s - 3), 1.0),
    "two atoms": (lambda x: g(x) + g(x - 3) * np.exp(4j * PI * x),
                  lambda s: g(s) + np.exp(-2j * PI * (s - 2) * 3) * g(s - 2), 2.0),
}
for name, (f, fh, C) in cases.items():
    xs = np.array([-1.7, -0.4, 0.0, 0.9, 2.6])
    err = max(abs(ft(f, s) - fh(s)) for s in xs)
    x = np.linspace(-6, 0, 6001)
    rt = np.max(np.abs(f(x)) / g(x))
    rf = np.max(np.abs(fh(x)) / g(x))
    print(f"   {name:10s}: |fhat(quadrature) - closed form| <= {err:.1e}; sup_(x<0)|f|/gamma = {rt:.4f},"
          f" sup_(xi<0)|fhat|/gamma = {rf:.4f} (<= {C:.0f})")

print("(b) spread-out frequency bumps, X_j = 12, 50, 200, delta = 0.3:")
Xs = np.array([12.0, 50.0, 200.0])
la_b = lambda xi: logsumexp(np.concatenate([[-PI * xi * xi], np.log(0.3) - PI * (xi + Xs) ** 2]))


def B_eff(la_vec, t, left):
    xi = np.linspace(left, 0, 400001)
    lv = la_vec(xi)
    h = xi[1] - xi[0]
    lo, hi = -PI * t * t * 1.01, 0.0
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        if h * np.count_nonzero(lv > mid) > t:
            lo = mid
        else:
            hi = mid
    return -0.5 * (lo + hi) / t ** 2


la_b_vec = lambda xi: np.logaddexp.reduce(np.stack([-PI * xi * xi] + [np.log(0.3) - PI * (xi + X) ** 2 for X in Xs]), axis=0)
print("   B'_eff(t) at t = 4, 20, 80, 400, 3000:",
      [round(B_eff(la_b_vec, t, -Xs.max() - t - 5), 4) for t in [4.0, 20.0, 80.0, 400.0, 3000.0]],
      f"(pi/49 = {PI/49:.4f} while all three bumps are outside; -> pi = {PI:.4f})")


def kU(u, U):
    return (1 / PI) * (1 / (1 + u * u) - U * U / (U ** 4 + u * u))


vals = []
Us = [1e2, 1e4, 1e6, 1e8, 1e10]
for U in Us:
    pts = sorted(set([-p for p in np.geomspace(1e-3, U, 80)[:-1]] + [-(X * X) for X in Xs if X * X < U]))
    vals.append(integrate.quad(lambda u: max(-la_b(-np.sqrt(-u)), 0.0) * kU(u, U), -U, 0, points=pts, limit=4000)[0])
gauss = [integrate.quad(lambda u: PI * (-u) * kU(u, U), -U, 0, points=[-p for p in np.geomspace(1e-3, U, 80)[:-1]],
                        limit=4000)[0] for U in Us]
sl = [float((vals[i + 1] - vals[i]) / np.log(100.0)) for i in range(len(Us) - 1)]
print(f"   log-integral L(U) for U = 1e2..1e10: {[round(v, 3) for v in vals]}; slopes {[round(s, 4) for s in sl]} (-> 1);"
      f" deficit vs Gaussian {[round(gg - v, 3) for gg, v in zip(gauss, vals)]} (bounded: between the single-bump"
      f" value 4 and 3 x 4)")
print("   Theorem M needs B B' > pi^2 with (H2) at a fixed B': here B = pi and every admissible B' is < pi -> not applicable;"
      " the log-integral sits exactly at the threshold slope 1 -> no contradiction.")

print("(c) infinitely many temporarily far bumps: amplitudes gamma(X_j/2) at -X_j, X_j = 2^j:")
Xc = 2.0 ** np.arange(1, 40)
la_c_vec = lambda xi: np.logaddexp.reduce(np.stack([-PI * xi * xi] + [-PI * (X / 2) ** 2 - PI * (xi + X) ** 2 for X in Xc[Xc < 4e3]]), axis=0)
ratios, ends, nfar = [], [], []
for T in np.geomspace(4, 1000, 60):
    xi = np.linspace(-3 * T, 0, 600001)
    inside = la_c_vec(xi) > -PI * T * T
    m = (xi[1] - xi[0]) * np.count_nonzero(inside)
    ratios.append(m / T)
    ends.append(-xi[inside].min() / T)
    edges = np.flatnonzero(np.diff(inside.astype(int)) != 0)
    nfar.append(max(0, (len(edges) - 1) // 2))
print(f"   over levels T in [4, 1000] (exceptional set at level exp(-pi T^2)): max measure/T = {max(ratios):.3f},"
      f" far end/T in [{min(ends):.3f}, {max(ends):.3f}], number of separate far components per level <= {max(nfar)}")
print(f"   => Gaussian distribution majorant with B' about pi/{max(ratios)**2:.2f}; bumps escape to -infinity (X_j = 2^j),"
      f" one at a time, always within {max(ends):.2f} T of the origin, i.e. K-localized with K about {max(ends):.2f}.")

print("(d) a fixed far time atom is absorbed: f = gamma(x) + gamma(x + 10), fhat = gamma(xi)(1 + e^{20 pi i xi}):")
la_d = lambda x: np.logaddexp(-PI * x * x, -PI * (x + 10.0) ** 2)
print(f"   sup_(x<0) |f|/gamma = {np.exp(la_d(-15.0) + PI * 225):.3e} (no pointwise Gaussian bound with B = pi);"
      f" sup_(xi<0)|fhat|/gamma = 2 (pointwise B' = pi)")
print("   time-side B_eff(t) at t = 4, 20, 80, 400, 3000:",
      [round(B_eff(la_d, t, -10.0 - t - 5), 4) for t in [4.0, 20.0, 80.0, 400.0, 3000.0]],
      "-> pi: (H2)-type majorant on the time side with every B < pi, so sqrt(B B') can be any number < pi although")
print("   the configuration has a far atom (Remark 4.4 claims sqrt(BB') <= pi/2 for this); exceptional sets lie in [-t, 0]"
      " for large t (K = 1 localized), consistent with (LOC).")
