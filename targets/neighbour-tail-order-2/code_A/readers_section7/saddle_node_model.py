# Curated by Paata Ivanisvili
"""Counterexample to 'x(v) <= 3 x(r) for r <= v <= t' (proof of Lemma 23(a), line 'By (7.3) and the proof of Lemma 14(iii)').

Local model: f = exp(P), P'(z) = z - x_m - (k/2) z^2, so X = z - conj(P'(z)) = x_m + (k/2) conj(z)^2 + 2i Im z,
F = P'' = 1 - k z.  Critical points of U: x_m + k a^2/2 = 0 has no real solution: the two critical points have just
annihilated ("ghost" of a saddle-node at z = 0).  gamma comes from a < 0, passes z = 0 with the speed x_m,
and turns (stop) at a = a_t > 0, where the speed is  ~ k a_t^2/2 >> x_m.
"""
import numpy as np
from scipy.integrate import solve_ivp

k = 1.0


def run(xm, a0, b0):
    def X(z):
        return xm + 0.5 * k * np.conj(z) ** 2 + 2j * z.imag

    def rhs(t, v):
        w = X(v[0] + 1j * v[1])
        return [w.real, w.imag]

    def cR(z):
        w = X(z)
        return ((1 - k * z) * (w / abs(w)) ** 2)

    def ev(t, v):
        return cR(v[0] + 1j * v[1]).real
    ev.terminal = True
    ev.direction = -1
    sol = solve_ivp(rhs, (0, 1e7), [a0, b0], method="DOP853", rtol=1e-12, atol=1e-300, events=ev, max_step=5.0)
    z = sol.y[0] + 1j * sol.y[1]
    x = np.abs(X(z))
    c = cR(z)
    F = 1 - k * z
    i = np.argmin(x)
    # Lemma 14(i): 1 - |F| <= 3 K^{3/2} x^{1/2}; here |F'| = k plays the role of K^3
    ratio = np.max((1 - np.abs(F)) / (np.sqrt(k) * np.sqrt(x)))
    # integral of (1-c_R)
    I = np.trapezoid(1 - c.real[i:], sol.t[i:])
    q = z[-1]
    ang = np.angle(1 - k * q)
    ea = np.exp(-0.5j * ang)
    if (np.conj(ea) * X(q)).real < 0:
        ea = -ea
    A = ((q - z) * np.conj(ea)).real
    B = (q - z) * np.conj(ea)
    Xa = (X(z) * np.conj(ea)).real
    lamp = abs(1 - k * q) - 1
    err = np.max(np.abs(Xa - Xa[-1] - lamp * A)[i:] / (k * (A + 1e-300) ** 2 + 1e-300)[i:]) if i < len(z) - 1 else 0
    return dict(a_stop=q.real, b_stop=q.imag, x_stop=x[-1], x_min=x[i], ratio=x[-1] / x[i], time_from_min=sol.t[-1] - sol.t[i],
                int_1mcR=I, lemma14i=ratio, err_over_kA2=err)


if __name__ == "__main__":
    print("k =", k)
    for xm in (1e-6, 1e-8, 1e-10):
        # choose b0 so that the stop comes at a ~ several times sqrt(xm)
        T_half = np.pi / 2 / np.sqrt(xm * k / 2)
        a0 = -30 * np.sqrt(2 * xm / k)
        for frac in (1.05, 1.5, 1.8, 1.9):
            # time from a0 to the wanted stop ~ frac*T_half
            b0 = xm * np.exp(-2.0 * frac * T_half) if 2.0 * frac * T_half < 680 else None
            if b0 is None or b0 == 0:
                # shift start closer: start at a = 0 (ghost) with small b
                b0 = xm * np.exp(-min(2.0 * (frac - 1) * T_half, 690))
                r = run(xm, 0.0, b0)
                st = "start at ghost"
            else:
                r = run(xm, a0, b0)
                st = "start at a0   "
            print(f"x_m={xm:.0e} {st} a_t={r['a_stop']:.3e} x(t)={r['x_stop']:.3e} min x={r['x_min']:.3e}  x(t)/min x={r['ratio']:.2f}  "
                  f"int(1-c_R)={r['int_1mcR']:.2f}  sup(1-|F|)/(k x)^(1/2)={r['lemma14i']:.2f}  |X_a-formula err|/(k A^2)={r['err_over_kA2']:.2f}")
