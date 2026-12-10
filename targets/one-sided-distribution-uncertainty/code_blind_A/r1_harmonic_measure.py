"""Checks for the R1 proof (blind reconstruction A).

1. Harmonic measure of the half-disc D_R = {|z|<R, Im z>0} at z0:
     diameter density  P_R(z0,t) = (y0/pi) * [ 1/|t-z0|^2 - R^2/|R^2 - t z0|^2 ],   t in (-R,R)
     arc density (d psi) Q_R(z0,psi) = (R^2-|z0|^2)/(2 pi) * [1/|R e^{i psi}-z0|^2 - 1/|R e^{i psi}-conj(z0)|^2]
   We check total mass 1 and reproduction of harmonic polynomials.
2. The weight on R_- in the original variable xi = -s, t = s^q:  W_R(s) = q s^{q-1} P_R(i y0, s^q).
   Check: W_R is non-increasing on [s1, R^{1/q}], s1 = ((q-1)/(q+1))^{1/(2q)} y0^{1/q}, once R^2 > (q+1)/(q-1) y0^2,
   and W_R >= V_R := (q y0/pi) s^{q-1} [1/(s^{2q}+y0^2) - 1/R^2].
3. Asymptotics of the rearranged lower bound  L(R) = int_{t0}^{R^{1/q}-s1} lambda(t) V_R^+(s1+t) dt,
   lambda(t) = B' t^q - log C0, against (y0 B'/pi) log R; and of the upper piece
   U(R) = int_0^R A sin^q(pi/q) t * y0/(pi (t^2+y0^2)) dt against (y0 A sin^q(pi/q)/pi) log R.
"""
import numpy as np
from scipy import integrate


def P_diam(z0, t, R):
    y0 = z0.imag
    return (y0 / np.pi) * (1.0 / np.abs(t - z0) ** 2 - R ** 2 / np.abs(R ** 2 - t * z0) ** 2)


def Q_arc(z0, psi, R):
    w = R * np.exp(1j * psi)
    return (R ** 2 - abs(z0) ** 2) / (2 * np.pi) * (1.0 / np.abs(w - z0) ** 2 - 1.0 / np.abs(w - np.conj(z0)) ** 2)


def hm_integral(u, z0, R):
    """Integral of u over the boundary of D_R against harmonic measure at z0."""
    a, _ = integrate.quad(lambda t: u(t + 0j) * P_diam(z0, t, R), -R, R, limit=400, points=[z0.real])
    b, _ = integrate.quad(lambda ps: u(R * np.exp(1j * ps)) * Q_arc(z0, ps, R), 0, np.pi, limit=400)
    return a + b


def check_harmonic_measure():
    print("== 1. half-disc harmonic measure ==")
    rng = np.random.default_rng(1)
    tests = {
        "1": lambda z: 1.0,
        "Re z^2": lambda z: (z ** 2).real,
        "Im z^3": lambda z: (z ** 3).real * 0 + (z ** 3).imag,
        "Re exp(z/R)": None,
    }
    worst = 0.0
    for _ in range(6):
        R = rng.uniform(2, 20)
        r = rng.uniform(0.05, 0.9) * R
        th = rng.uniform(0.05, np.pi - 0.05)
        z0 = r * np.exp(1j * th)
        for name, u in tests.items():
            if u is None:
                u = (lambda RR: (lambda z: np.exp(z / RR).real))(R)
                exact = np.exp(z0 / R).real
            else:
                exact = u(z0)
            val = hm_integral(u, z0, R)
            worst = max(worst, abs(val - exact))
    print(f"max |Poisson integral - exact| over random tests: {worst:.2e}")


def check_pullback():
    """(A.1) equals the pull-back of the half-plane Poisson kernel under Lambda(z) = ((R+z)/(R-z))^2."""
    print("== 1b. explicit kernels = pull-back of the upper half-plane Poisson kernel under ((R+z)/(R-z))^2 ==")
    rng = np.random.default_rng(5)
    worst = 0.0
    for _ in range(20):
        R = rng.uniform(1, 30)
        z0 = rng.uniform(0.05, 0.95) * R * np.exp(1j * rng.uniform(0.05, np.pi - 0.05))
        Lam = lambda z: ((R + z) / (R - z)) ** 2
        dLam = lambda z: 2 * (R + z) / (R - z) * 2 * R / (R - z) ** 2
        w0 = Lam(z0)
        pull = lambda zeta: (w0.imag / np.pi) / np.abs(Lam(zeta) - w0) ** 2 * np.abs(dLam(zeta))
        for t in rng.uniform(-R * 0.999, R * 0.999, 20):
            worst = max(worst, abs(pull(t + 0j) - P_diam(z0, t, R)) / P_diam(z0, t, R))
        for ps in rng.uniform(0.001, np.pi - 0.001, 20):
            zeta = R * np.exp(1j * ps)
            worst = max(worst, abs(pull(zeta) * R - Q_arc(z0, ps, R)) / Q_arc(z0, ps, R))
    print(f"   max relative difference over random points: {worst:.2e}")


def W_R(s, q, y0, R):
    t = s ** q
    return q * s ** (q - 1) * (y0 / np.pi) * (1.0 / (t ** 2 + y0 ** 2) - R ** 2 / (R ** 4 + y0 ** 2 * t ** 2))


def V_R(s, q, y0, R):
    return (q * y0 / np.pi) * s ** (q - 1) * (1.0 / (s ** (2 * q) + y0 ** 2) - 1.0 / R ** 2)


def check_monotone():
    print("== 2. monotonicity of W_R on [s1, R^(1/q)] and W_R >= V_R ==")
    for q in [1.05, 1.25, 1.5, 2.0, 3.0, 6.0]:
        for y0 in [0.3, 1.0, 4.0]:
            for R in [10.0, 1e3, 1e6]:
                if R ** 2 <= (q + 1) / (q - 1) * y0 ** 2:
                    continue
                s1 = ((q - 1) / (q + 1)) ** (1 / (2 * q)) * y0 ** (1 / q)
                s = np.linspace(s1, R ** (1 / q), 200001)
                w = W_R(s, q, y0, R)
                v = V_R(s, q, y0, R)
                inc = np.max(np.diff(w))
                gap = np.min(w - v)
                ok = (inc <= 1e-15 * np.max(w)) and (gap >= -1e-15)
                if not ok:
                    print(f"  FAIL q={q} y0={y0} R={R}: max increment {inc:.3e}, min(W-V) {gap:.3e}")
    print("  all (q, y0, R) tested: W_R non-increasing on [s1, R^(1/q)] and W_R >= V_R  (no FAIL lines above)")


def check_asymptotics():
    print("== 3. log R asymptotics of the two competing terms ==")
    for q in [1.25, 1.5, 2.0, 3.0]:
        y0, Bp, C0, t0 = 1.0, 1.7, 3.0, 2.0
        s1 = ((q - 1) / (q + 1)) ** (1 / (2 * q)) * y0 ** (1 / q)
        rows = []
        for R in [1e2, 1e4, 1e6, 1e8]:
            b = R ** (1 / q) - s1
            f = lambda t: (Bp * t ** q - np.log(C0)) * max(V_R(s1 + t, q, y0, R), 0.0)
            # integrate on a log grid for accuracy
            edges = np.unique(np.concatenate([[t0], np.geomspace(t0, b, 60)]))
            L = sum(integrate.quad(f, edges[i], edges[i + 1], limit=200)[0] for i in range(len(edges) - 1))
            rows.append((R, L, L - (y0 * Bp / np.pi) * np.log(R)))
        print(f"  q={q}: L(R) - (y0 B'/pi) log R =", ", ".join(f"{d:+.4f} (R={R:.0e})" for R, _, d in rows))
    q, y0, A = 1.5, 1.0, 2.3
    k = A * np.sin(np.pi / q) ** q
    for R in [1e2, 1e4, 1e6, 1e8]:
        U = (y0 * k / np.pi) * 0.5 * np.log(1 + R ** 2 / y0 ** 2)
        print(f"  U(R) - (y0 A sin^q/pi) log R = {U - (y0 * k / np.pi) * np.log(R):+.6f}  (R={R:.0e})")


if __name__ == "__main__":
    check_harmonic_measure()
    check_pullback()
    check_monotone()
    check_asymptotics()
