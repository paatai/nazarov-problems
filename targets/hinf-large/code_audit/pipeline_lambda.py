"""Hostile audit, hinf-large (evidence only; single-threaded). Independent re-implementation of the proof of Theorem 3.1
of constructor_A.md with lambda > 0 (the constructor ran lambda = 0 only), in a discrete model that differs from code_A:
M-point grid, "analytic" = frequencies 0..M/2 (Nyquist included), "anti-analytic" K = frequencies -(M/2-1)..-1.

For every sign pattern eps: k = argmin_K I(f_eps + k) + (lam/2)||k||^2 (strongly convex, L-BFGS), g = f + k, G = grad phi(g),
F_lam = G + lam*k. At the maximizing pattern we check, for every j:
  (a) Euler-Lagrange: P_K G + lam k = 0 (relative residual);  (b) ||P_K G|| <= sqrt(lam);  (c) max|G| < pi/2;
  (d) the exact splitting identity (Lemma 3.3) for the pair (f, f'_j);
  (e) the Bang inequality 2 a_j |<F_lam, psi_j>| >= D_I(g'_j, g)  (Lemma 3.4);
  (f) Lemma 3.5 with the analytic test function tau = P_an(phi_psi * O), O = discrete outer function with |O| = min(1, R/V),
      R = 16 sqrt2 c2 /(e beta_j^2)  (tau is analytic in the discrete sense, so (f) is an exact discrete statement);
  (g) the conclusion |<G, psi_j>| >= a_j beta_j^4 / K0, beta_j = discrete dual norm (convex program);
  (h) I(g) <= 1/2 and A(|g|) <= c2.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import itertools
import sys
import numpy as np
from scipy.optimize import minimize
import cvxpy as cp

M = 256
FREQ = np.fft.fftfreq(M, d=1.0 / M).astype(int)        # 0,1,...,M/2-1,-M/2,...,-1
FREQ[M // 2] = M // 2                                      # put the Nyquist frequency on the analytic side
AN = FREQ >= 0
ANTI = ~AN
NA = int(ANTI.sum())
ZETA = np.exp(2j * np.pi * np.arange(M) / M)
c1 = np.pi / 4 - 0.5 * np.log(2)
c2 = 1 / (2 * c1)
K0 = 4 * (1 + 32 * np.sqrt(2) * c2 ** 2 / np.e)


def vals(c):
    return np.fft.ifft(c) * M


def coefs(v):
    return np.fft.fft(v) / M


def P(v, mask):
    c = coefs(v)
    c[~mask] = 0
    return vals(c)


def ip(u, v):
    return np.mean(u * np.conj(v))


def phi(z):
    r = np.abs(z)
    return r * np.arctan(r) - 0.5 * np.log1p(r * r)


def gphi(z):
    r = np.abs(z)
    out = np.zeros_like(z)
    nz = r > 0
    out[nz] = np.arctan(r[nz]) * z[nz] / r[nz]
    return out


def partial_min(fv, lam, x0=None):
    def obj(x):
        kc = np.zeros(M, complex)
        kc[ANTI] = x[:NA] + 1j * x[NA:]
        kv = vals(kc)
        g = fv + kv
        val = phi(g).mean() + 0.5 * lam * np.mean(np.abs(kv) ** 2)
        # gradient w.r.t. Re and Im of the coefficients: d/dRe c_n mean phi(g) = Re coefs(grad phi(g))[n]; mean|k|^2 = sum|c_n|^2
        gc = coefs(gphi(g))[ANTI] + lam * kc[ANTI]
        return val, np.concatenate([gc.real, gc.imag])
    if x0 is None:
        x0 = np.zeros(2 * NA)
    res = minimize(obj, x0, jac=True, method="L-BFGS-B",
                   options={"maxiter": 20000, "gtol": 1e-13, "ftol": 1e-16, "maxcor": 30})
    kc = np.zeros(M, complex)
    kc[ANTI] = res.x[:NA] + 1j * res.x[NA:]
    kv = vals(kc)
    return res.fun, fv + kv, kv, res.x


def dual_norm(psiv):
    """max Re<tau, psi> over discrete-analytic tau with |tau| <= 1 on the grid; returns (value, tau values)."""
    idx = np.where(AN)[0]
    E = np.exp(2j * np.pi * np.outer(np.arange(M), FREQ[idx]) / M)
    c = cp.Variable(len(idx), complex=True)
    tau = E @ c
    obj = cp.real(cp.sum(cp.multiply(tau, np.conj(psiv)))) / M
    prob = cp.Problem(cp.Maximize(obj), [cp.abs(tau) <= 1])
    prob.solve(solver=cp.CLARABEL)
    tv = E @ c.value
    tv = tv / max(1.0, np.abs(tv).max())          # enforce feasibility exactly
    return float(np.real(ip(tv, psiv))), tv


def outer(logmod):
    """discrete outer function exp(h + i h~) with h = logmod (h~ = conjugate function via FFT)."""
    c = coefs(logmod.astype(complex))
    s = np.sign(FREQ).astype(float)
    s[M // 2] = 0.0
    conj = vals(-1j * s * c)
    return np.exp(logmod + 1j * np.real(conj))


def make_system(kind, n, rng):
    if kind == "random":
        deg = 12
        C = rng.normal(size=(n, deg)) + 1j * rng.normal(size=(n, deg))
        psic = np.zeros((n, M), complex)
        psic[:, :deg] = C
        psi = np.array([vals(p) for p in psic])
    elif kind == "kernels":          # normalized Szego kernels near the boundary, random phases
        psi = []
        for j in range(n):
            lamj = 0.93 * np.exp(1j * (0.3 * j + 0.05 * rng.normal()))
            psi.append(np.exp(2j * np.pi * rng.random()) * np.sqrt(1 - abs(lamj) ** 2) / (1 - np.conj(lamj) * ZETA))
        psi = np.array(psi)
    elif kind == "spikes":           # P_+ of real spikes: small dual norm compared with the L^2 norm
        psi = []
        for j in range(n):
            u = np.zeros(M)
            start = rng.integers(0, M)
            w = rng.integers(2, 6)
            u[(start + np.arange(w)) % M] = 1.0
            u += 0.3 * rng.normal(size=M) * (rng.random(M) < 0.05)
            psi.append(P(u.astype(complex), AN))
        psi = np.array(psi)
    else:
        raise ValueError(kind)
    # normalize the synthesis operator (real coefficients) to norm 1:  ||sum c_j psi_j|| <= ||c||  for real c
    R = np.concatenate([psi.real, psi.imag], axis=1) / np.sqrt(M)     # rows: real vectors with <.,.> = mean
    s = np.linalg.norm(R, 2)
    return psi / s


def run(kind, seed, n, lam):
    rng = np.random.default_rng(seed)
    psi = make_system(kind, n, rng)
    a = rng.uniform(0.05, 1.0, size=n)
    a = a / np.linalg.norm(a)
    betas, norming = [], []
    for j in range(n):
        b, tv = dual_norm(psi[j])
        betas.append(b)
        norming.append(tv)
    betas = np.array(betas)
    store = {}
    best = None
    for eps in itertools.product([1, -1], repeat=n):
        e = np.array(eps)
        fv = (e * a) @ psi
        val, g, kv, x = partial_min(fv, lam)
        store[eps] = (val, g, kv, fv)
        if best is None or val > best[0]:
            best = (val, eps)
    val, eps = best
    _, g, kv, fv = store[eps]
    G = gphi(g)
    F = G + lam * kv
    el = np.linalg.norm(coefs(G)[ANTI] + lam * coefs(kv)[ANTI]) / np.linalg.norm(coefs(G))
    pkg = np.sqrt(np.mean(np.abs(P(G, ANTI)) ** 2))
    Ig = phi(g).mean()
    Ag = np.mean(np.where(np.abs(g) < 1, np.abs(g) ** 2, np.abs(g)))
    worst = {"id": 0.0, "bang": np.inf, "l35": np.inf, "concl": np.inf}
    rows = []
    for j in range(n):
        e2 = list(eps)
        e2[j] = -e2[j]
        val2, g2, kv2, fv2 = store[tuple(e2)]
        DI = np.mean(phi(g2) - phi(g) - np.real(G * np.conj(g2 - g)))
        lhs = val - val2
        rhs = np.real(ip(F, fv - fv2)) - DI - 0.5 * lam * np.mean(np.abs(kv2 - kv) ** 2)
        worst["id"] = max(worst["id"], abs(lhs - rhs))
        coef = abs(ip(F, psi[j]))
        coefG = abs(ip(G, psi[j]))
        bang = 2 * a[j] * coef / DI if DI > 0 else np.inf
        worst["bang"] = min(worst["bang"], bang)
        # Lemma 3.5 with the outer test function of Lemma 3.6
        V = np.sqrt(np.abs(g) ** 2 + np.abs(g2) ** 2)
        R = 16 * np.sqrt(2) * c2 / (np.e * betas[j] ** 2)
        O = outer(-np.log(np.maximum(1.0, V / R)))
        tau = P(norming[j] * O, AN)
        t = 2 * a[j]
        l35_rhs = 0.5 * t ** 2 * abs(ip(tau, psi[j])) ** 2 / np.mean(np.abs(tau) ** 2 * (1 + V ** 2))
        worst["l35"] = min(worst["l35"], DI / l35_rhs)
        concl = coefG / (a[j] * betas[j] ** 4 / K0)
        worst["concl"] = min(worst["concl"], concl)
        rows.append((j, a[j], betas[j], coefG, coefG / (a[j] * betas[j] ** 4), coefG / (a[j] * betas[j] ** 2),
                     abs(ip(tau, psi[j])) / betas[j], np.abs(O - 1).mean()))
    print(f"[{kind} seed={seed} n={n} lam={lam:g}] max|G|={np.abs(G).max():.4f}  EL-res={el:.1e}  "
          f"||P_K G||={pkg:.2e} (sqrt lam={np.sqrt(lam):.2e})  I(g)={Ig:.3f}  A(|g|)={Ag:.3f}  max|g|={np.abs(g).max():.2f}")
    print(f"     identity err={worst['id']:.1e}  min 2a|<F,psi>|/D_I={worst['bang']:.3f}  "
          f"min D_I/(Lemma3.5 rhs)={worst['l35']:.3f}  min |<G,psi>|/(a b^4/K0)={worst['concl']:.1f}")
    for r_ in rows:
        print("      j=%d a=%.3f beta=%.3f |<G,psi>|=%.4f  /(a b^4)=%.2f  /(a b^2)=%.3f  |<tau,psi>|/beta=%.3f  mean|O-1|=%.1e" % r_)
    return worst


if __name__ == "__main__":
    kinds = sys.argv[1:] or ["random", "kernels", "spikes"]
    for kind in kinds:
        for seed in [0, 1]:
            for lam in [1e-1, 1e-2, 1e-3]:
                run(kind, seed, 6, lam)
