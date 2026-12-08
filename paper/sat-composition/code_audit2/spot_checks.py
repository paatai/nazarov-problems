"""Numerical spot checks for main.tex (evidence only, not proof). Single-threaded, small memory.

1. Example 8.11: closed form g(x) against quadrature; the antiderivative identity symbolically; g < pi; min g = g(pi/2).
2. Example 8.11: beta = |phi_w'| on V from the Herglotz integral against (w/2pi) g; the threshold w* where max_T |phi_w'| = 1,
   and where the maximum is attained.
3. Table 2 "predicted limit" m{zeta in V : beta > 1} for w = 3, 4, 5, 10.
4. Table 1 predictions for the degree-2 Blaschke products; Example 8.9(b) closed form; automorphism values.
5. Corollary 8.6(c) on random finite Blaschke products: m{|phi'| > 1} >= arccos|phi(0)|/pi.
"""
import math
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import mpmath as mp
import numpy as np
import sympy as sp

mp.mp.dps = 30


def g_closed(x):
    return 4 * mp.sin(x) + mp.pi * mp.cos(2 * x) + 2 * mp.sin(2 * x) * mp.log(mp.tan(x / 2))


def g_quad(x):
    # the pole tau = x + pi/2 of the integrand lies outside [-pi/2, pi/2] for 0 < x < pi
    f = lambda t: mp.cos(t) ** 2 / (1 - mp.sin(t - x))
    return mp.quad(f, [-mp.pi / 2, 0, mp.pi / 2])


def check_g():
    print("== 1. Example 8.11 closed form")
    worst = 0
    for x in [0.01, 0.1, 0.3, 0.7, 1.0, 1.3, mp.pi / 2, 2.0, 2.5, 3.0, 3.13]:
        x = mp.mpf(x)
        a, b = g_closed(x), g_quad(x)
        worst = max(worst, abs(a - b))
        print(f"   x={float(x):.4f}  g_closed={float(a):.12f}  quad={float(b):.12f}  diff={float(a-b):.2e}")
    print("   max |closed - quad| =", float(worst))
    th, x = sp.symbols("theta x", real=True)
    integrand = sp.cos(th + x) ** 2 / (1 - sp.sin(th))
    split = (1 + sp.sin(th)) * sp.cos(2 * x) + sp.sin(x) ** 2 / (1 - sp.sin(th)) - sp.sin(2 * x) * sp.sin(th) * sp.cos(th) / (1 - sp.sin(th))
    anti = sp.cos(2 * x) * (th - sp.cos(th)) + sp.sin(x) ** 2 * sp.cos(th) / (1 - sp.sin(th)) + sp.sin(2 * x) * (sp.sin(th) + sp.log(1 - sp.sin(th)))
    rng = np.random.default_rng(1)
    e1 = e2 = 0.0
    for _ in range(200):
        tv, xv = rng.uniform(-1.4, 1.4), rng.uniform(0.05, 3.0)
        e1 = max(e1, abs(float((integrand - split).subs({th: tv, x: xv}))))
        e2 = max(e2, abs(float((sp.diff(anti, th) - integrand).subs({th: tv, x: xv}))))
    print(f"   decomposition identity max error {e1:.1e}; d/dtheta(antiderivative) - integrand max error {e2:.1e}")
    xs = np.linspace(1e-6, math.pi - 1e-6, 200001)
    gv = 4 * np.sin(xs) + math.pi * np.cos(2 * xs) + 2 * np.sin(2 * xs) * np.log(np.tan(xs / 2))
    i = int(np.argmin(gv))
    print(f"   max g on grid = {gv.max():.10f} (pi = {math.pi:.10f});  min g = {gv[i]:.10f} at x = {xs[i]:.6f};  4-pi = {4-math.pi:.10f}")
    return xs, gv


def herglotz_beta(w, x):
    """beta at zeta = e^{i(pi/2+x)} computed directly as 2w * int chi(xi)/|xi-zeta|^2 dm(xi)."""
    zeta = mp.e ** (1j * (mp.pi / 2 + x))
    f = lambda t: mp.cos(t) ** 2 / abs(mp.e ** (1j * t) - zeta) ** 2
    return 2 * w * mp.quad(f, [-mp.pi / 2, mp.pi / 2]) / (2 * mp.pi)


def chi_hat(k):
    """Exact Fourier coefficients of chi(e^{it}) = cos^2 t on |t| < pi/2, 0 elsewhere (real, even in k)."""
    k = np.asarray(k, dtype=float)
    def s(m):
        out = np.empty_like(m)
        z = np.abs(m) < 1e-12
        out[z] = math.pi
        out[~z] = 2 * np.sin(m[~z] * math.pi / 2) / m[~z]
        return out
    return (0.5 * s(k) + 0.25 * (s(2 - k) + s(-2 - k))) / (2 * math.pi)


_HCACHE = {}


def H_and_Hprime(ts, K=200_000, block=2000):
    """H(e^{it}) = chi_hat(0) + 2 sum_k chi_hat(k) e^{ikt}, H'(e^{it}) = 2 sum_k k chi_hat(k) e^{i(k-1)t}; truncation
    error of H' is about 1.3/K since k chi_hat(k) = O(k^-2)."""
    key = (len(ts), float(ts[0]), K)
    if key in _HCACHE:
        return _HCACHE[key]
    H = np.full(len(ts), chi_hat([0.0])[0], dtype=complex)
    Hp = np.zeros(len(ts), dtype=complex)
    for k0 in range(1, K, block):
        k = np.arange(k0, min(K, k0 + block), dtype=float)
        ck = chi_hat(k)
        E = np.exp(1j * np.outer(ts, k))
        H += 2 * E @ ck
        Hp += 2 * E @ (k * ck)
    Hp *= np.exp(-1j * ts)
    _HCACHE[key] = (H, Hp)
    return H, Hp


def phi_prime_abs_on_T(w, ts):
    """|phi_w'(e^{it})| = w |H'| e^{-w Re H} on the circle."""
    H, Hp = H_and_Hprime(ts)
    return w * np.abs(Hp) * np.exp(-w * H.real)


def check_outer(xs, gv):
    print("== 2. beta = |phi_w'| on V, threshold w*")
    for w, x in [(1.0, 0.3), (2.0, 1.0), (4.0, 2.2)]:
        b1 = herglotz_beta(w, mp.mpf(x))
        b2 = w / (2 * mp.pi) * g_closed(mp.mpf(x))
        print(f"   w={w} x={x}: Herglotz {float(b1):.12f}  (w/2pi)g {float(b2):.12f}")
    ts = np.linspace(-math.pi, math.pi, 1441, endpoint=False)
    def mx(w):
        a = phi_prime_abs_on_T(w, ts)
        j = int(np.argmax(a))
        return a[j], ts[j]
    lo, hi = 1.0, 2.0
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if mx(mid)[0] > 1:
            hi = mid
        else:
            lo = mid
    val, at = mx(hi)
    print(f"   w* ~ {hi:.4f}; at w*: max|phi'| = {val:.6f} attained at t = {at:.4f} (|t|<pi/2 means off E_0)")
    for w in [1.0, 1.418, 2.0]:
        a = phi_prime_abs_on_T(w, ts)
        onE = np.abs(ts) >= math.pi / 2
        print(f"   w={w}: max over T {a.max():.6f}, max over E_0 {a[onE].max():.6f}, w/2 = {w/2}")


def check_table2(xs, gv):
    print("== 3. Table 2 predictions m{zeta in V: beta>1}")
    for w, pred in [(3, 0.04569), (4, 0.10652), (5, 0.17620), (10, 0.5)]:
        frac = np.mean(w / (2 * math.pi) * gv > 1) * math.pi / (2 * math.pi)
        print(f"   w={w}: computed {frac:.5f}  paper {pred}")
    print(f"   2pi/(4-pi) = {2*math.pi/(4-math.pi):.4f}")


def blaschke_meas(zeros, N=2_000_000):
    t = np.linspace(0, 2 * math.pi, N, endpoint=False)
    z = np.exp(1j * t)
    s = np.zeros_like(t)
    for a in zeros:
        s += (1 - abs(a) ** 2) / np.abs(z - a) ** 2
    return np.mean(s > 1)


def check_inner():
    print("== 4. Table 1 / Example 8.9(b)")
    print(f"   zeros 0.7,0.6: {blaschke_meas([0.7, 0.6]):.6f} (paper 0.433826)")
    print(f"   zeros 0.9,0.3i: {blaschke_meas([0.9, 0.3j]):.6f} (paper 0.583891)")
    print(f"   zeros +-0.5: {blaschke_meas([0.5, -0.5]):.6f} (paper 1)")
    for a in [0.2, 0.5, 0.8]:
        print(f"   automorphism |a|={a}: arccos/pi = {math.acos(a)/math.pi:.6f}")
    for c in [0.7, 1.5]:
        print(f"   S_c c={c}: arccos(1-c)/pi = {math.acos(1-c)/math.pi:.6f}")
    for r in [0.2, 0.5, 0.8]:
        num = blaschke_meas([r, r])
        cf = math.acos(max(-1.0, (3 * r * r - 1) / (2 * r))) / math.pi
        print(f"   b_r^2, r={r}: grid {num:.6f}  closed form {cf:.6f}  bound arccos(r^2)/pi {math.acos(r*r)/math.pi:.6f}")


def check_random():
    print("== 5. Corollary 8.6(c) on random Blaschke products")
    rng = np.random.default_rng(7)
    worst = 1.0
    for _ in range(300):
        d = int(rng.integers(1, 6))
        zs = np.sqrt(rng.uniform(0, 1, d)) * np.exp(1j * rng.uniform(0, 2 * math.pi, d)) * 0.98
        lam = np.exp(1j * rng.uniform(0, 2 * math.pi))
        a0 = abs(lam * np.prod(-zs))
        if d == 1 and abs(zs[0]) < 1e-3:
            continue
        meas = blaschke_meas(list(zs), N=200_000)
        bound = math.acos(a0) / math.pi
        worst = min(worst, meas - bound)
    print(f"   min over samples of m(O_>) - arccos|phi(0)|/pi = {worst:.2e} (should be >= -grid error 1e-5)")


if __name__ == "__main__":
    xs, gv = check_g()
    check_outer(xs, gv)
    check_table2(xs, gv)
    check_inner()
    check_random()
