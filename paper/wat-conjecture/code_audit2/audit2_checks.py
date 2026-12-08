"""Paper auditor 2: independent numerical spot checks (evidence only, never proof).

Run (single-threaded):  OMP_NUM_THREADS=1 python3 audit2_checks.py > audit2_checks_out.txt

Checks
 A. S_w(z) = exp(-w(1+z)/(1-z)):  c_n = [z^n] S_w^n = e^{-nw} L_n^{(-1)}(2nw) (Laguerre recurrence, mpmath at 60 and
    120 digits) against the values quoted in the appendix, and against an FFT Cauchy integral at n = 400.
 B. Table rows: sqrt(n)|c_n| for the automorphism (z-1/2)/(1-z/2) and for S_1, n in {250,...,4000}.
 C. Remark 5.5(i): sqrt(eps) * (average density of psi_*(m|O_>) over the window of length eps ending at psi(e^{i theta_+}))
    for the automorphism a = 1/2, and the predicted limit 2/sqrt(2 kappa).
 D. Lemmas 5.1-5.3 on an explicit lens for S_1 at zeta_0 = e^{i pi/3} (beta = 2): J > c on the lens (sampled),
    |S_1(z)| < |z| there, the conformal map of Lemma 5.2 built from its explicit formula (checks Lambda(D) in G,
    boundary arc mapped onto L), and the constant M(L')(1+|g(0)|)/(1-|g(0)|) of Lemma 5.3 compared with the true
    maximal density 1/(min_{L'} beta - 1) of psi_*(m|L').
 E. Proposition 8.1(b): coefficients of 1/(1 - Theta) versus c_n for phi = M_{0.6}(z^2 M_{0.3}(z)); max |Theta| on |w|=0.95.
 F. Proposition 7.1 for S_3 (beta >= 3/2 on T): sampled lower bound c of J on an annulus, the bound q^n, and |c_n|.
 G. Appendix A: max of |G| on |z| = 0.8 for G = M_{3/4}(z^4) M_{8/9}(z^8) M_{15/16}(z^16), and |G(z)| < |z| on the annulus.
FFT aliasing: with N > j sample points on |z| = r, the computed [z^j] differs from the true one by at most
r^N/(1-r^N) because all Taylor coefficients of a self-map power have modulus <= 1.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np
import mpmath as mp


def coeff_fft(f_pow, j, r, N):
    """[z^j] of the function z -> f_pow(z) via an N-point Cauchy integral on |z| = r."""
    z = r * np.exp(2j * np.pi * np.arange(N) / N)
    vals = f_pow(z)
    a = np.fft.fft(vals) / N
    return a[j] * r ** (-j)


def S_pow(w, n):
    return lambda z: np.exp(-n * w * (1 + z) / (1 - z))


def laguerre_m1(n, x):
    """L_n^{(-1)}(x) by the three-term recurrence (alpha = -1)."""
    if n == 0:
        return mp.mpf(1)
    Lm, L = mp.mpf(1), -x
    for k in range(1, n):
        Lm, L = L, ((2 * k - x) * L - (k - 1) * Lm) / (k + 1)
    return L


def check_A():
    print("== A. S_w diagonal via Laguerre polynomials")
    quoted = {1: "0.077, 0.054, 0.0092, 0.027", 1.9: "0.127, 0.071, 0.043, 0.019", 2: "0.121, 0.096, 0.076, 0.061",
              2.1: "0.019, 0.0031, 1.2e-4, 2.4e-7", 3: "4.9e-20, ..., 1.1e-146"}
    for w in [1, 1.9, 2, 2.1, 3]:
        out = []
        for n in [100, 200, 400, 800]:
            vals = []
            for dps in (60, 120):
                mp.mp.dps = dps
                ww = mp.mpf(w) if w != 1.9 and w != 2.1 else mp.mpf(str(w))
                vals.append(mp.e ** (-n * ww) * laguerre_m1(n, 2 * n * ww))
            rel = abs(vals[0] - vals[1]) / max(abs(vals[1]), mp.mpf(10) ** (-300))
            out.append((n, vals[1], rel))
        print(f" w={w}: " + ", ".join(f"n={n}: {mp.nstr(abs(v), 3)}" for n, v, _ in out)
              + f"   (60 vs 120 digits max rel diff {mp.nstr(max(r for *_, r in out), 2)})")
        print(f"        quoted: {quoted[w]}")
        if w == 2:
            print("        n^(1/3)|c_n| =", ", ".join(mp.nstr(abs(v) * mp.mpf(n) ** (mp.mpf(1) / 3), 3) for n, v, _ in out))
        mp.mp.dps = 60
        n = 400
        exact = complex(mp.e ** (-n * mp.mpf(str(w))) * laguerre_m1(n, 2 * n * mp.mpf(str(w))))
        N = 1 << 15
        r = 1 - 1.0e-3
        approx = coeff_fft(S_pow(w, n), n, r, N)
        print(f"        FFT at n=400 (N={N}, r={r}, alias bound {r**N/(1-r**N):.1e}): |FFT - Laguerre| = {abs(approx-exact):.1e}")


def check_B():
    print("== B. sqrt(n)|c_n| for two table rows (FFT; N = 16 n, r = 1 - 2/n, alias bound e^-32)")
    rows = {"automorphism a=1/2": lambda n: (lambda z: ((z - 0.5) / (1 - 0.5 * z)) ** n),
            "S_1": lambda n: S_pow(1.0, n)}
    for name, fp in rows.items():
        vals = []
        for n in [250, 500, 1000, 2000, 4000]:
            N = 16 * n
            r = 1 - 2.0 / n
            vals.append(np.sqrt(n) * abs(coeff_fft(fp(n), n, r, N)))
        print(f" {name}: " + ", ".join(f"{v:.3f}" for v in vals) + f"   range {min(vals):.3f} to {max(vals):.3f}")
    print(" quoted ranges: automorphism 0.19 to 0.72; S_1 0.026 to 0.73")


def check_C():
    print("== C. Remark 5.5(i) square-root window averages, automorphism a = 1/2")
    a = 0.5
    th_plus = np.arccos(a)

    def Theta_psi(th):
        # arg phi(e^{i th}) - th, continuous; phi(e^{i th}) = e^{i Theta(th)}, Theta' = beta.
        # closed form of the integral of beta: Theta(th) = 2 arctan(((1+a)/(1-a)) tan(th/2)) for |th| < pi.
        return 2 * np.arctan((1 + a) / (1 - a) * np.tan(th / 2)) - th

    top = Theta_psi(th_plus)
    from scipy.optimize import brentq
    for eps in [1e-1, 1e-2, 1e-3, 1e-4]:
        th_eps = brentq(lambda t: Theta_psi(t) - (top - eps), -th_plus, th_plus, xtol=1e-15)
        avg_density = (th_plus - th_eps) / eps  # m-measure (th_plus - th_eps)/(2 pi) over target m-measure eps/(2 pi)
        print(f" eps={eps:.0e}: sqrt(eps)*average density = {np.sqrt(eps)*avg_density:.4f}")
    kappa = 2 * a * (1 - a * a) * np.sin(th_plus) / (1 - 2 * a * np.cos(th_plus) + a * a) ** 2
    print(f" kappa = |d beta/d theta|(theta_+) = {kappa:.5f}; predicted limit 2/sqrt(2 kappa) = {2/np.sqrt(2*kappa):.4f}")
    print(" quoted: 1.177, 1.268, 1.301, 1.311; limit 1.316")


def check_D():
    print("== D. Explicit lens for S_1 at zeta_0 = e^{i pi/3} (Lemmas 5.1-5.3)")
    S1 = lambda z: np.exp(-(1 + z) / (1 - z))
    z0 = np.exp(1j * np.pi / 3)
    beta = lambda zeta: 2 / np.abs(1 - zeta) ** 2
    print(f" beta(zeta_0) = {beta(z0):.6f}")
    delta, c = 0.1, 1.5
    # sample J on the lens G = D cap D(z0, delta), including points very close to the unit circle
    rng = np.random.default_rng(1)
    rad = delta * np.sqrt(rng.random(400000))
    ang = 2 * np.pi * rng.random(400000)
    z = z0 + rad * np.exp(1j * ang)
    z = z[np.abs(z) < 1]
    extra = []
    for s in [1e-3, 1e-5, 1e-7]:
        for t in np.linspace(-0.11, 0.11, 2001):
            zz = (1 - s) * z0 * np.exp(1j * t)
            if abs(zz - z0) < delta:
                extra.append(zz)
    z = np.concatenate([z, np.array(extra)])
    J = (1 - np.abs(S1(z))) / (1 - np.abs(z))
    ratio_gap = (np.abs(z) - np.abs(S1(z))) / (1 - np.abs(z))
    print(f" sampled {len(z)} points of G: min J = {J.min():.4f} (need > c = {c}); "
          f"min (|z| - |S_1(z)|)/(1 - |z|) = {ratio_gap.min():.4f} (> 0 means |S_1(z)| < |z|)")
    # (F2) at an analytic boundary point: phi'(zeta) / (conj(zeta) phi(zeta)) must equal beta(zeta) (real, positive)
    dS1 = lambda zz: S1(zz) * (-2) / (1 - zz) ** 2
    for zeta in [z0, np.exp(0.3j), np.exp(2.5j)]:
        val = dS1(zeta) / (np.conj(zeta) * S1(zeta))
        print(f"   zeta = e^{{{np.angle(zeta):.3f} i}}: phi'/(conj(zeta) phi) = {val.real:.6f}{val.imag:+.1e}i, beta = {beta(zeta):.6f}")
    # unrestricted lower limit: sample J on shrinking discs around zeta_0
    for rad0 in [1e-2, 1e-3, 1e-4]:
        zz = z0 + rad0 * np.sqrt(rng.random(200000)) * np.exp(2j * np.pi * rng.random(200000))
        zz = zz[np.abs(zz) < 1]
        print(f"   inf of J over D cap D(zeta_0, {rad0:.0e}) (sampled) = {np.min((1-np.abs(S1(zz)))/(1-np.abs(zz))):.5f}")
    # conformal map of Lemma 5.2
    tt = 2 * np.arcsin(delta / 2)
    p, q = z0 * np.exp(1j * tt), z0 * np.exp(-1j * tt)
    T = lambda zz, p=p, q=q: (zz - p) / (zz - q)
    th1 = np.angle(T(z0))
    rel = np.mod(np.angle(T(z[:2000])) - th1, 2 * np.pi)
    if rel.max() > np.pi:  # orientation: interchange p and q
        p, q = q, p
        T = lambda zz, p=p, q=q: (zz - p) / (zz - q)
        th1 = np.angle(T(z0))
        rel = np.mod(np.angle(T(z[:2000])) - th1, 2 * np.pi)
    # opening angle alpha of the sector T(G): angle of T(boundary arc of D(z0,delta) inside D)
    arc_pt = z0 + delta * np.exp(1j * (np.angle(-z0)))  # innermost point of the small circle, lies on dG
    alpha = np.mod(np.angle(T(arc_pt)) - th1, 2 * np.pi)
    print(f" sector: theta_1 = {th1:.4f}, alpha = {alpha:.4f}; sampled interior args lie in (0, alpha): "
          f"{bool(rel.max() < alpha + 1e-9 and rel.min() > -1e-12)}")
    Tinv = lambda y: (p - q * y) / (1 - y)

    def Lam(s):
        u = 1j * (1 + s) / (1 - s)                  # inverse Cayley map: D -> upper half-plane
        return Tinv(np.exp(1j * th1) * u ** (alpha / np.pi))  # principal power: arg in (0, alpha)

    def h(zz):
        v = (np.exp(-1j * th1) * T(zz)) ** (np.pi / alpha)
        return (v - 1j) / (v + 1j)

    s = 0.999 * np.exp(2j * np.pi * np.arange(4000) / 4000) * np.sqrt(np.linspace(0, 1, 4000))
    Ls = Lam(s)
    print(f" Lambda(D) inside G (sampled): {bool(np.all(np.abs(Ls) < 1) and np.all(np.abs(Ls - z0) < delta))}; "
          f"round trip |h(Lambda(s)) - s| max = {np.max(np.abs(h(Ls) - s)):.1e}")
    # L' = T cap closed D(z0, delta/2); |tilde Lambda'(t)| = 1/|h'(zeta)|, |dzeta/dtheta| = 1
    tL = 2 * np.arcsin(delta / 4)
    th = np.pi / 3 + np.linspace(-tL, tL, 20001)
    hz = h(np.exp(1j * th))
    print(f" h maps L' into the unit circle: max ||h|-1| = {np.max(np.abs(np.abs(hz) - 1)):.1e}")
    dh = np.abs(np.gradient(hz, th))
    M = np.max(1 / dh)
    g0 = S1(Lam(0.0)) / Lam(0.0)
    C = M * (1 + abs(g0)) / (1 - abs(g0))
    dens_max = 1 / (beta(np.exp(1j * th)).min() - 1)
    print(f" Lambda(0) = {Lam(0.0):.5f}, |g(0)| = {abs(g0):.5f}, M(L') = {M:.4f}")
    print(f" Lemma 5.3 constant C = {C:.3f} >= true max density of psi_*(m|L') = {dens_max:.4f}: {C >= dens_max}")


def check_E():
    print("== E. Proposition 8.1(b) for phi = M_0.6(z^2 M_0.3(z))")
    M = lambda s, u: (s - u) / (1 - s * u)
    dM = lambda s, u: (s * s - 1) / (1 - s * u) ** 2
    phi = lambda z: M(0.6, z * z * M(0.3, z))
    dphi = lambda z: dM(0.6, z * z * M(0.3, z)) * (2 * z * M(0.3, z) + z * z * dM(0.3, z))
    Nw, rho = 1024, 0.9
    w = rho * np.exp(2j * np.pi * np.arange(Nw) / Nw)
    zw = np.zeros_like(w)
    for _ in range(3000):               # Denjoy-Wolff: iterates of z -> w phi(z) converge to the fixed point
        zw = w * phi(zw)
    resid = np.max(np.abs(zw - w * phi(zw)))
    Th = w * dphi(zw)
    a = np.fft.fft(1 / (1 - Th)) / Nw * rho ** (-np.arange(Nw))
    cn = np.array([coeff_fft(lambda z, n=n: phi(z) ** n, n, 0.95, 4096) for n in range(81)])
    print(f" fixed-point residual {resid:.1e}; max_(n<=80) |[w^n] 1/(1-Theta) - c_n| = {np.max(np.abs(a[:81]-cn)):.1e}")
    w95 = 0.95 * np.exp(2j * np.pi * np.arange(4096) / 4096)
    z95 = np.zeros_like(w95)
    for _ in range(3000):
        z95 = w95 * phi(z95)
    print(f" max_(|w|=0.95) |Theta| = {np.max(np.abs(w95 * dphi(z95))):.4f} (quoted 0.757); phi(0) = {phi(0.0)}")


def check_F():
    print("== F. Proposition 7.1 for S_3")
    S3 = lambda z: np.exp(-3 * (1 + z) / (1 - z))
    r0 = 0.9
    rr = 1 - np.geomspace(1e-9, 1 - r0, 400)
    th = np.linspace(-np.pi, np.pi, 20001)
    Z = rr[:, None] * np.exp(1j * th[None, :])
    J = (1 - np.abs(S3(Z))) / (1 - np.abs(Z))
    c = J.min()
    print(f" sampled min of J on {r0} <= |z| < 1: {c:.4f} (beta >= 1.5 on T)")
    c_use = 1.4
    for r in [0.95, 0.99]:
        q = (1 - c_use * (1 - r)) / r
        for n in [50, 200, 800]:
            cn = abs(coeff_fft(lambda z, n=n: S3(z) ** n, n, 1 - 1.0 / n, 32 * n))
            print(f"  r={r}, c={c_use}: n={n}: |c_n| = {cn:.2e} <= q^n = {q**n:.2e}: {cn <= q**n}")


def check_G():
    print("== G. Appendix A: G = M_{3/4}(z^4) M_{8/9}(z^8) M_{15/16}(z^16) on the annulus 0.8 <= |z| < 1")
    M = lambda s, u: (s - u) / (1 - s * u)
    G = lambda z: M(3 / 4, z**4) * M(8 / 9, z**8) * M(15 / 16, z**16)
    th = np.linspace(-np.pi, np.pi, 2**20, endpoint=False)
    print(f" max over |z|=0.8 of |G|: {np.abs(G(0.8 * np.exp(1j * th))).max():.4f}")
    worst = max(np.abs(G(r * np.exp(1j * th)) / r).max() for r in np.linspace(0.8, 0.999, 200))
    print(f" sampled max of |G(z)|/|z| on 0.8 <= |z| <= 0.999: {worst:.4f} (< 1 required)")
    print(f" G(0) = s_2 s_3 s_4 = {G(0.0):.4f} (nonzero, so G/z has a pole at 0; only the annulus is used)")


if __name__ == "__main__":
    check_A()
    check_B()
    check_C()
    check_D()
    check_E()
    check_F()
    check_G()
