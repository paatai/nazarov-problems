"""Evidence for Theorem B.3 / Lemma B.4 of constructor_B.md (single-threaded; numerics are evidence only).

Discrete model (as in code_audit/pipeline_lambda.py): M-point grid, analytic = frequencies 0..M/2, anti-analytic = -(M/2-1)..-1,
discrete dual norms by convex programming (CLARABEL).  Functional Phi_{alpha,s}: phi'' = (1 + r^2/s^2)^(-alpha).
For each system and every sign pattern: k = argmin I(f_eps + k) + lam/2 ||k||^2 (L-BFGS), g = f + k, G = grad Phi(g),
F = G + lam k.  At the maximizing pattern, for every j, we check
  (a) Euler-Lagrange residual, (b) splitting identity (paper Lemma 4.3), (c) Bang inequality 2a|<F,psi>| >= Br,
  (d) Lemma B.4 with the discrete-analytic test function tau = P_an(nu_j O_Y):  Br >= (t^2/2)|<tau,psi>|^2/int|tau|^2 w^-1,
  (e) the conclusion  eps_j Re<G,psi_j> >= a_j b_j^2/(1 + 2 sigma/s^2)   (theta -> 0 form),
  (f) Corollary B.2:  int Psi(|g|/s) <= sigma/s^2  (no cutoff),
and the constant actually produced by the method on this system,  C_meth = max|G| / min_j (|<G,psi_j>|/a_j),
compared with 1/beta and 1/beta^2 (beta = min_j b_j).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import itertools
import sys
import numpy as np
from scipy.optimize import minimize
import cvxpy as cp

M = int(os.environ.get("MGRID", 512))
os.environ["MGRID"] = str(M)
import apriori_B as AB   # same grid conventions (reads MGRID)

assert AB.M == M
FREQ, AN, ANTI, NA, ZETA = AB.FREQ, AB.AN, AB.ANTI, AB.NA, AB.ZETA
vals, coefs, P, nrm = AB.vals, AB.coefs, AB.P, AB.nrm

ALPHA = 0.75
SIGMA = 13.337543            # sigma_{3/4} from constants_B.py


def ip(u, v):
    return np.mean(u * np.conj(v))


def dual_norm(psiv):
    idx = np.where(AN)[0]
    E = np.exp(2j * np.pi * np.outer(np.arange(M), FREQ[idx]) / M)
    c = cp.Variable(len(idx), complex=True)
    tau = E @ c
    obj = cp.real(cp.sum(cp.multiply(tau, np.conj(psiv)))) / M
    prob = cp.Problem(cp.Maximize(obj), [cp.abs(tau) <= 1])
    prob.solve(solver=cp.CLARABEL)
    tv = E @ c.value
    tv = tv / max(1.0, np.abs(tv).max())
    return float(np.real(ip(tv, psiv))), tv


def outer(logmod):
    c = coefs(logmod.astype(complex))
    sg = np.sign(FREQ).astype(float)
    sg[M // 2] = 0.0
    conj = vals(-1j * sg * c)
    return np.exp(logmod + 1j * np.real(conj))


def make_system(kind, n, rng):
    if kind == "random":
        deg = 12
        C = rng.normal(size=(n, deg)) + 1j * rng.normal(size=(n, deg))
        psic = np.zeros((n, M), complex)
        psic[:, :deg] = C
        psi = np.array([vals(p) for p in psic])
    elif kind == "kernels":
        psi = []
        for j in range(n):
            lamj = 0.93 * np.exp(1j * (0.3 * j + 0.05 * rng.normal()))
            psi.append(np.exp(2j * np.pi * rng.random()) * np.sqrt(1 - abs(lamj) ** 2) / (1 - np.conj(lamj) * ZETA))
        psi = np.array(psi)
    elif kind == "spikes":
        psi = []
        for j in range(n):
            u = np.zeros(M)
            start = rng.integers(0, M)
            w = rng.integers(2, 6)
            u[(start + np.arange(w)) % M] = 1.0
            u += 0.3 * rng.normal(size=M) * (rng.random(M) < 0.05)
            psi.append(P(u.astype(complex), AN))
        psi = np.array(psi)
    elif kind == "nazarov":     # transferred two-dimensional example: (2/n)^{1/2}(cos a_j + z sin a_j)
        al = np.pi * np.arange(1, n + 1) / n
        psi = np.array([np.sqrt(2 / n) * (np.cos(a) + ZETA * np.sin(a)) for a in al])
    elif kind == "clustered":   # nearly parallel P_+ spikes at one point (small dual norms, large overlaps)
        psi = []
        for j in range(n):
            u = np.zeros(M)
            w = 2 + j
            u[:w] = 1.0 / np.sqrt(w / M)
            psi.append(P(u.astype(complex), AN) * np.exp(1j * rng.uniform(0, 0.3)))
        psi = np.array(psi)
    else:
        raise ValueError(kind)
    Rm = np.concatenate([psi.real, psi.imag], axis=1) / np.sqrt(M)
    s = np.linalg.norm(Rm, 2)
    return psi / s


def run(kind, seed, n, lam, s):
    rng = np.random.default_rng(seed)
    fun = AB.Functional("pow", ALPHA, s)
    psi = make_system(kind, n, rng)
    if kind == "nazarov":
        a = np.ones(n) / np.sqrt(n)
    else:
        a = rng.uniform(0.05, 1.0, size=n)
        a = a / np.linalg.norm(a)
    b, nus = [], []
    for j in range(n):
        bj, tv = dual_norm(psi[j])
        b.append(bj)
        nus.append(tv)
    b = np.array(b)
    store, best = {}, None
    for eps in itertools.product([1, -1], repeat=n):
        e = np.array(eps)
        fv = (e * a) @ psi
        g, kv, res = AB.partial_min(fv, fun, lam)
        val = fun.phi(g).mean() + 0.5 * lam * np.mean(np.abs(kv) ** 2)
        store[eps] = (val, g, kv, fv)
        if best is None or val > best[0]:
            best = (val, eps)
    val, eps = best
    _, g, kv, fv = store[eps]
    G = fun.grad(g)
    F = G + lam * kv
    el = np.linalg.norm(coefs(G)[ANTI] + lam * coefs(kv)[ANTI]) / np.linalg.norm(coefs(G))
    v = np.abs(g) / s
    mom = np.mean((1 + v * v) ** ALPHA - 1)
    worst = dict(id=0.0, bang=np.inf, b4=np.inf, concl=np.inf, mom=mom * s * s / SIGMA)
    ratios = []
    for j in range(n):
        e2 = list(eps)
        e2[j] = -e2[j]
        val2, g2, kv2, fv2 = store[tuple(e2)]
        Br = np.mean(fun.phi(g2) - fun.phi(g) - np.real(G * np.conj(g2 - g)))
        rhs = np.real(ip(F, fv - fv2)) - Br - 0.5 * lam * np.mean(np.abs(kv2 - kv) ** 2)
        worst["id"] = max(worst["id"], abs((val - val2) - rhs))
        coefF = eps[j] * np.real(ip(F, psi[j]))
        worst["bang"] = min(worst["bang"], 2 * a[j] * coefF / Br if Br > 0 else np.inf)
        V = np.sqrt(np.abs(g) ** 2 + np.abs(g2) ** 2)
        Y = max(np.sqrt(2) * s, 3.0 * V.max() / 4)       # an outer cutoff that is active on the grid
        O = outer(-np.log(np.maximum(1.0, V / Y)))
        tau = P(nus[j] * O, AN)
        t = 2 * a[j]
        b4 = 0.5 * t * t * abs(ip(tau, psi[j])) ** 2 / np.mean(np.abs(tau) ** 2 * (1 + V * V / (s * s)) ** ALPHA)
        worst["b4"] = min(worst["b4"], Br / b4)
        coefG = eps[j] * np.real(ip(G, psi[j]))
        worst["concl"] = min(worst["concl"], coefG / (a[j] * b[j] ** 2 / (1 + 2 * SIGMA / s ** 2)))
        ratios.append(abs(ip(G, psi[j])) / a[j])
    Cmeth = np.abs(G).max() / min(ratios)
    beta = b.min()
    print(f"[{kind:9s} seed={seed} n={n} s={s:.3f} lam={lam:g}] beta={beta:.3f} max|G|={np.abs(G).max():.3f} "
          f"(bound {fun.Mphi:.2f}) max|g|={np.abs(g).max():.2f} EL={el:.1e} id-err={worst['id']:.1e}")
    print(f"     min 2a eps Re<F,psi>/Br={worst['bang']:.3f}  min Br/(B.4 rhs)={worst['b4']:.3f}  "
          f"min eps Re<G,psi>/(a b^2/(1+2sig/s^2))={worst['concl']:.2f}  mom/(sig/s^2)={worst['mom']:.3f}  "
          f"C_meth={Cmeth:.2f}  C_meth*beta={Cmeth*beta:.3f}  C_meth*beta^2={Cmeth*beta**2:.3f}")
    sys.stdout.flush()
    return worst


if __name__ == "__main__":
    kinds = sys.argv[1:] or ["random", "kernels", "spikes", "nazarov", "clustered"]
    for kind in kinds:
        for s in [1.0, 5.165]:
            for seed in [0, 1]:
                if kind == "nazarov" and seed == 1:
                    continue
                run(kind, seed, 6, 1e-4, s)
