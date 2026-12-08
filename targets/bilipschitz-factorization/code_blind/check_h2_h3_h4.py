"""Sanity checks (evidence only) for the blind reconstruction of H2, H3, H4.

Run:  OMP_NUM_THREADS=2 nice -n 10 python3 check_h2_h3_h4.py
"""
import numpy as np

rng = np.random.default_rng(0)


def wirtinger(f, z, eps=1e-6):
    fx = (f(z + eps) - f(z - eps)) / (2 * eps)
    fy = (f(z + 1j * eps) - f(z - 1j * eps)) / (2 * eps)
    return 0.5 * (fx - 1j * fy), 0.5 * (fx + 1j * fy)


def check_h2():
    print("H2: h(z) = z (1 + b (zbar/z)^n)^(1/n), n = k+1")
    worst = 0.0
    for b in [0.3, -0.7 + 0.2j, 0.9j, 0.95]:
        L = (1 + abs(b)) / (1 - abs(b))
        for n in [1, 2, 3, 7, 20]:
            k = n - 1
            h = lambda z: z * (1 + b * (np.conj(z) / z) ** n) ** (1.0 / n)
            z = (rng.uniform(0.2, 3, 400)) * np.exp(1j * rng.uniform(0, 2 * np.pi, 400))
            hz, hzb = wirtinger(h, z)
            mu = hzb / hz
            err = np.max(np.abs(mu - b * (np.conj(z) / z) ** k))
            worst = max(worst, err)
            normD = np.max(np.abs(hz) + np.abs(hzb))
            ellD = np.min(np.abs(hz) - np.abs(hzb))
            # angular monotonicity of arg h on a circle
            t = np.linspace(0, 2 * np.pi, 20001)
            w = h(np.exp(1j * t))
            darg = np.diff(np.unwrap(np.angle(w)))
            total = np.unwrap(np.angle(w))[-1] - np.unwrap(np.angle(w))[0]
            print(f"  b={b!s:>12} n={n:2d}: |mu - b(zb/z)^k|max={err:.1e}  max|Dh|={normD:.4f} <= L={L:.4f}: "
                  f"{normD <= L + 1e-9}   min l(Dh)={ellD:.4f} >= 1/L={1/L:.4f}: {ellD >= 1/L - 1e-9}   "
                  f"arg increasing: {np.all(darg > 0)}  winding={total/(2*np.pi):.6f}")
    print("  worst mu error", worst)


def check_h3():
    print("H3: h(z) = z + (1/lam) Log(1 + b (lam/conj(lam)) e^{-2i Im(lam z)})")
    for lam in [0.3, 2 - 1j, 17j, 0.01 + 0.02j]:
        for b in [0.5, -0.3 + 0.6j]:
            L = (1 + abs(b)) / (1 - abs(b))
            bp = b * lam / np.conj(lam)
            h = lambda z: z + np.log(1 + bp * np.exp(-2j * np.imag(lam * z))) / lam
            z = rng.uniform(-5, 5, 400) + 1j * rng.uniform(-5, 5, 400)
            hz, hzb = wirtinger(h, z, eps=1e-6 / max(1, abs(lam)))
            mu = hzb / hz
            err = np.max(np.abs(mu - b * np.exp(-2j * np.imag(lam * z))))
            normD = np.max(np.abs(hz) + np.abs(hzb))
            ellD = np.min(np.abs(hz) - np.abs(hzb))
            print(f"  lam={lam!s:>12} b={b!s:>10}: mu err={err:.1e}  max|Dh|={normD:.4f}<=L={L:.4f}: {normD <= L+1e-6}"
                  f"  min l(Dh)={ellD:.4f}>=1/L={1/L:.4f}: {ellD >= 1/L-1e-6}")


def nu_N(w, N):
    G = (w ** N - 1) / (w - 1)
    return np.conj(G) / G


def B_quad(N, z0, c, R, nt=8192, nr=600):
    """-(1/pi) p.v. int_{D(c,R)} nu_N(w) (w-z0)^{-2} dA, polar coordinates about z0."""
    d = z0 - c
    rho0 = R - abs(d)
    assert rho0 > 0
    t = np.arange(nt) * 2 * np.pi / nt
    e = np.exp(1j * t)
    xg, wg = np.polynomial.legendre.leggauss(nr)
    # part 1: full circles rho < rho0 ; integrand (1/rho) * int nu e^{-2it} dt
    # split [0, rho0] into pieces to resolve the unit-circle crossings
    edges = np.linspace(0, rho0, 41)
    tot1 = 0.0
    for a, bb in zip(edges[:-1], edges[1:]):
        rho = 0.5 * (bb - a) * xg + 0.5 * (bb + a)
        wr = 0.5 * (bb - a) * wg
        W = z0 + rho[:, None] * e[None, :]
        I = (nu_N(W, N) * np.conj(e)[None, :] ** 2).mean(axis=1) * 2 * np.pi
        tot1 += np.sum(wr * I / rho)
    # part 2: rho0 <= rho <= rhomax(t)
    p = np.real(np.conj(d) * e)
    rhomax = -p + np.sqrt(p ** 2 + R ** 2 - abs(d) ** 2)
    tot2 = 0.0
    for j in range(nt):
        a, bb = rho0, rhomax[j]
        if bb - a < 1e-14:
            continue
        rho = 0.5 * (bb - a) * xg + 0.5 * (bb + a)
        wr = 0.5 * (bb - a) * wg
        vals = nu_N(z0 + rho * e[j], N) / rho
        tot2 += np.sum(wr * vals) * np.conj(e[j]) ** 2
    tot2 *= 2 * np.pi / nt
    return -(tot1 + tot2) / np.pi


def B_residue(N, z0):
    """Residue formula  sum_p conj(calG(p)) Res_p R,  R = 1/(G (w-z0)^2), calG' = G, calG(z0)=0."""
    zeta = np.exp(2j * np.pi * np.arange(1, N) / N)
    m = np.arange(1, N + 1)

    def calG(w):
        return np.sum(w ** m / m) - np.sum(z0 ** m / m)

    def G(w):
        return np.sum(w ** (m - 1))

    def dG(w):
        return np.sum((m[1:] - 1) * w ** (m[1:] - 2))

    tot = 0.0
    for zj in zeta:
        res = 1.0 / (dG(zj) * (zj - z0) ** 2)  # simple zero of G
        tot += np.conj(calG(zj)) * res
    return tot


def check_h4():
    print("H4: B_E nu_N(z0) by quadrature (two discs E) vs residue formula vs claimed closed form")
    for N in [2, 3, 5, 8]:
        HN = np.sum(1.0 / np.arange(1, N + 1))
        for z0, claim, discs in [(1.0, 1 - HN, [(1.0, 2.5), (0.2 + 0.3j, 2.0)]),
                                 (0.0, 1.0 / N - 1.0 / (N - 1), [(0.0, 2.0), (0.5 - 0.4j, 2.0)])]:
            q = [B_quad(N, z0, c, R) for (c, R) in discs]
            r = B_residue(N, z0)
            print(f"  N={N} z0={z0}: quad E1={q[0]:.5f} quad E2={q[1]:.5f} residue={r:.8f} claim={claim:.8f}")
    print("  residue formula vs closed form for larger N:")
    for N in [10, 50, 200]:
        HN = np.sum(1.0 / np.arange(1, N + 1))
        print(f"   N={N}: B(1) res={B_residue(N, 1.0):.10f} claim={1-HN:.10f} ; "
              f"B(0) res={B_residue(N, 0.0):.3e} claim={1.0/N-1.0/(N-1):.3e}")


if __name__ == "__main__":
    check_h2()
    check_h3()
    check_h4()
