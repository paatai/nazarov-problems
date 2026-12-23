"""Curated by Paata Ivanisvili.

Numerical illustration of C1 (evidence only): lower bounds for K_p, found by local
maximization of int log^s(1+1/|f|) over the unit sphere of L^2_Lambda, for one block F
and for the union of J sparse copies m_j + n_j F.

Run:  OMP_NUM_THREADS=2 nice -n 10 python3 gluing_test.py
"""
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(7)
NPTS = 2 ** 15
X = (np.arange(NPTS) + 0.5) / NPTS * 2 * np.pi
EPS = 1e-7


def functional(freqs, s):
    E = np.exp(1j * np.outer(X, freqs))

    def fun(v):
        d = len(freqs)
        c = v[:d] + 1j * v[d:]
        nrm = np.sqrt(np.sum(np.abs(c) ** 2))
        c = c / nrm
        u = E @ c
        a = np.sqrt(np.abs(u) ** 2 + EPS ** 2)
        lg = np.log1p(1 / a)
        val = np.mean(lg ** s)
        # d/da log(1+1/a) = -1/(a(a+1));  da/dc_k = Re(conj(u) E_k)/a
        w = s * lg ** (s - 1) * (-1 / (a * (a + 1))) / a
        g = (E.T @ (w * np.conj(u))) / NPTS
        gr = np.concatenate([g.real, -g.imag])
        cv = np.concatenate([c.real, c.imag])
        gr = (gr - cv * np.dot(cv, gr)) / nrm
        return -val, -gr

    return fun


def best(freqs, s, starts, extra=()):
    f = functional(freqs, s)
    top = 0.0
    inits = [rng.normal(size=2 * len(freqs)) for _ in range(starts)] + list(extra)
    for v0 in inits:
        top = max(top, -f(np.asarray(v0, float))[0])
        r = minimize(f, v0, jac=True, method="L-BFGS-B", options={"maxiter": 150})
        top = max(top, -r.fun)
    return top


def vanish(freqs):
    k = np.array(freqs, float)
    k = (k - k.mean()) / max(1.0, np.max(np.abs(k - k.mean())))
    V = np.vander(k, len(k), increasing=True).T[:-1]
    v = np.linalg.svd(V)[2][-1]
    return np.concatenate([v, np.zeros_like(v)])


if __name__ == "__main__":
    F = np.array([0, 1, 2])
    layouts = {
        "J=2 sparse": [(1, 0), (31, 1000)],
        "J=3 sparse": [(1, 0), (11, 200), (97, 3000)],
        "J=2 crowded": [(1, 0), (1, 3)],
        "J=3 crowded": [(1, 0), (1, 3), (1, 6)],
    }
    for s in (0.5, 1.0, 2.0, 3.0):
        base = best(F, s, 6, [vanish(F)])
        line = [f"s={s}: K(F) >= {base:.3f}"]
        for name, lay in layouts.items():
            fr = np.concatenate([m + n * F for n, m in lay])
            ext = [vanish(fr)]
            for j in range(len(lay)):
                e = np.zeros(2 * len(fr))
                e[3 * j: 3 * j + 3] = vanish(F)[:3]
                ext.append(e + 1e-3 * rng.normal(size=e.size))
            line.append(f"{name}: {best(fr, s, 6, ext):.3f}")
        print(";  ".join(line), flush=True)
