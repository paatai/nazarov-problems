r"""Hostile audit C: finite-model test of Theorem C (product sets, random constants) in constructor_C.md.

Model: Omega = {+-1}^m (m = 10, uniform), f = sum_{k<m} a_k xi_k e(k theta), ||a|| = 1, E = Omega_1 x G with G a finite
union of arcs (all integrals exact), b = kappa b', |b'| <= 1, kappa = 1/20, b' an arbitrary complex function of the m signs
(the optimal b for a given f depends only on these signs).  Frequencies outside the window have independent signs, so
S = S_w (+) pI and S~ = S~_w (+) pI there, and the spectral subspaces live in the window (+) C.

For many pairs (f, b) -- all iterates of an alternating minimisation of int_E |f-b|^2 over (a, b'), several starts --
we check every step of the proof of Theorem C:
  (1) dim V~ <= d + 1, where d = dim 1_[0,p/2)(S), V~ = 1_[0,p/2)(S~)               (min-max step)
  (2) (3.1) pointwise on a theta grid: (p/2)F <= <S~x,x> <= (p/2)(1+kappa^2) + 2F
  (3) int_T F >= 0.2 p                                                                (averaging step)
  (4) int_G F >= tau_{dim V~ + 1}(G) int_T F                                          (Lemma C1, A-free form)
  (5) int_E |f-b|^2 >= 0.1 p^2 tau_{d+2}(G)                                           (Theorem C, A-free form)
where tau_k(G) = min over k-subsets S of {0..m-1} of min_{p with frequencies in S} int_G|p|^2 / int_T|p|^2.
We also report the smallest value found with b and with b = 0, and A_eff = g / (10 value / p^2)^{1/(2d+3)}.
Run: OMP_NUM_THREADS=2 nice -n 10 timeout 600 python3 check_thmC.py > check_thmC_out.txt
"""
import itertools
import numpy as np

rng = np.random.default_rng(2026)
TPI = 2j * np.pi
m = 10
kappa = 1 / 20
signs = np.array(list(itertools.product([1.0, -1.0], repeat=m)))  # 1024 x m


def cG(nu, arcs):
    nu = np.asarray(nu, dtype=float)
    out = np.zeros(nu.shape, dtype=complex)
    small = np.abs(nu) < 1e-12
    for a, b in arcs:
        with np.errstate(divide="ignore", invalid="ignore"):
            val = (np.exp(TPI * nu * b) - np.exp(TPI * nu * a)) / (TPI * nu)
        out += np.where(small, b - a, val)
    return out


def cells_to_arcs(mask):
    M = len(mask)
    arcs, i = [], 0
    while i < M:
        if mask[i]:
            j = i
            while j < M and mask[j]:
                j += 1
            arcs.append((i / M, j / M))
            i = j
        else:
            i += 1
    return arcs


def tau(k, arcs):
    lam = np.arange(m, dtype=float)
    best = np.inf
    for S in itertools.combinations(range(m), k):
        mu = lam[list(S)]
        AG = cG(mu[:, None] - mu[None, :], arcs)
        best = min(best, np.linalg.eigvalsh(AG)[0])  # A_T = I for integer frequencies
    return best


def S_tilde(mask, bp):
    """(m+1)x(m+1) matrix with z^* S~ z = E[1_{Omega_1} |sum_j X_j z_j|^2], X_k = xi_k, X_* = -b'."""
    X = np.concatenate([signs, -bp[:, None]], axis=1)[mask]  # rows omega in Omega_1
    return (X.conj().T @ X) / len(signs)


def trs(P, q):
    """argmin over ||a|| = 1 of a^*Pa + 2Re(a^*q)."""
    w, U = np.linalg.eigh(P)
    qt = U.conj().T @ q
    nq = np.linalg.norm(q)
    if nq < 1e-15:
        return U[:, 0]
    phi = lambda s: np.sum(np.abs(qt) ** 2 / (w - s) ** 2) - 1.0
    if abs(qt[0]) < 1e-13 * nq:
        rest = np.sum(np.abs(qt[1:]) ** 2 / (w[1:] - w[0]) ** 2)
        if rest <= 1.0:
            a = -U[:, 1:] @ (qt[1:] / (w[1:] - w[0]))
            return a + np.sqrt(max(0.0, 1.0 - rest)) * U[:, 0]
    lo, hi = w[0] - nq - 1.0, w[0] - 1e-300
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if phi(mid) > 0:
            hi = mid
        else:
            lo = mid
    a = -U @ (qt / (w - lo))
    return a / np.linalg.norm(a)


def run_case(mask, arcs, n_starts=6, iters=120):
    p = mask.mean()
    g = sum(b - a for a, b in arcs)
    lamz = np.concatenate([np.arange(m, dtype=float), [0.0]])
    CG = cG(lamz[None, :] - lamz[:, None], arcs)  # CG[i,j] = c_G(lam_j - lam_i)
    Sw = S_tilde(mask, np.zeros(len(signs)))[:m, :m]
    d = int(np.sum(np.linalg.eigvalsh(Sw) < p / 2))
    taus = {k: tau(k, arcs) for k in range(1, min(m, d + 2) + 1)}
    cG_k = cG(np.arange(m, dtype=float), arcs)
    th = np.linspace(0, 1, 801)[:-1]
    E_th = np.exp(TPI * np.outer(th, lamz))
    stats = dict(n=0, v1=0, v2=0, v3=0, v4=0, v5=0, max_dt=-1)
    best_b, best_0 = np.inf, None

    def check(a, bp):
        St = S_tilde(mask, bp)
        H = St * CG
        z = np.concatenate([a, [kappa]])
        val = np.real(z.conj() @ H @ z)
        w, U = np.linalg.eigh(St)
        Vt = U[:, w < p / 2]
        dt = Vt.shape[1]
        stats["n"] += 1
        stats["max_dt"] = max(stats["max_dt"], dt - d)
        if dt > d + 1:
            stats["v1"] += 1
        X = z[None, :] * E_th  # rows x(theta)
        PX = X @ Vt.conj()
        F = np.sum(np.abs(X) ** 2, 1) - np.sum(np.abs(PX) ** 2, 1)
        quad = np.real(np.einsum("ti,ij,tj->t", X.conj(), St, X))
        if np.any(p / 2 * F > quad * (1 + 1e-9) + 1e-14) or np.any(quad > (p / 2 * (1 + kappa ** 2) + 2 * F) * (1 + 1e-9) + 1e-14):
            stats["v2"] += 1
        SigT = np.outer(z, z.conj()) * (np.abs(lamz[:, None] - lamz[None, :]) < 1e-12)
        SigG = np.outer(z, z.conj()) * CG.T  # int_G x_i conj(x_j) = z_i conj(z_j) c_G(lam_i - lam_j)
        intT = np.real(np.trace(SigT) - np.trace(Vt.conj().T @ SigT @ Vt))
        intG = np.real(np.trace(SigG) - np.trace(Vt.conj().T @ SigG @ Vt))
        if intT < 0.2 * p * (1 - 1e-9):
            stats["v3"] += 1
        if intG < taus.get(dt + 1, taus[max(taus)]) * intT * (1 - 1e-7) - 1e-15:
            stats["v4"] += 1
        if val < 0.1 * p ** 2 * taus[min(d + 2, m)] * (1 - 1e-7) - 1e-15:
            stats["v5"] += 1
        return val

    # b = 0: bottom eigenvalue of T_E on the window
    H0 = Sw * CG[:m, :m]
    w0, U0 = np.linalg.eigh(H0)
    best_0 = w0[0]
    check(U0[:, 0], np.zeros(len(signs), dtype=complex))
    for start in range(n_starts):
        if start == 0:
            a = U0[:, 0].astype(complex)
        else:
            a = rng.normal(size=m) + 1j * rng.normal(size=m)
            a /= np.linalg.norm(a)
        for it in range(iters):
            Gf = (signs * a[None, :]) @ cG_k  # int_G f(omega, theta) dtheta, per atom
            bp = Gf / (kappa * g)
            r = np.abs(bp)
            bp = np.where(r > 1, bp / np.maximum(r, 1e-300), bp)
            bp = np.where(mask, bp, 0)
            H = S_tilde(mask, bp) * CG
            a = trs(H[:m, :m], kappa * H[:m, m])
            val = check(a, bp)
            best_b = min(best_b, val)
    return p, g, d, taus[min(d + 2, m)], best_0, best_b, stats


def quadrature_check():
    mask = rng.random(len(signs)) < 0.2
    arcs = [(0.1, 0.27), (0.5, 0.56), (0.8, 0.95)]
    a = rng.normal(size=m) + 1j * rng.normal(size=m)
    a /= np.linalg.norm(a)
    bp = (rng.normal(size=len(signs)) + 1j * rng.normal(size=len(signs))) * 0.5
    lamz = np.concatenate([np.arange(m, dtype=float), [0.0]])
    H = S_tilde(mask, bp) * cG(lamz[None, :] - lamz[:, None], arcs)
    z = np.concatenate([a, [kappa]])
    val = np.real(z.conj() @ H @ z)
    tot = 0.0
    for lo, hi in arcs:
        n = 4000
        th = lo + (np.arange(n) + 0.5) * (hi - lo) / n
        fvals = (signs[mask] * a[None, :]) @ np.exp(TPI * np.outer(np.arange(m), th))
        tot += np.sum(np.abs(fvals - kappa * bp[mask][:, None]) ** 2) * (hi - lo) / n / len(signs)
    print(f"quadrature check of int_E|f-b|^2 = z^*(S~ o C_G)z: matrix {val:.10f}, midpoint rule {tot:.10f}\n")


if __name__ == "__main__":
    quadrature_check()
    events = {}
    events["atom, 3 fixed signs"] = np.all(signs[:, :3] == 1, axis=1)
    events["atom, 5 fixed signs"] = np.all(signs[:, :5] == 1, axis=1)
    events["NNS-type xi_2j=xi_2j+1, j<3"] = np.all(signs[:, 0:6:2] == signs[:, 1:6:2], axis=1)
    ev = np.zeros(len(signs), dtype=bool); ev[rng.choice(len(signs), 128, replace=False)] = True
    events["random, p=1/8"] = ev
    ev = np.zeros(len(signs), dtype=bool); ev[rng.choice(len(signs), 32, replace=False)] = True
    events["random, p=1/32"] = ev
    events["majority, sum >= 4"] = signs.sum(1) >= 4
    events["balanced, sum = 0"] = signs.sum(1) == 0
    M = 64
    j = np.arange(M)
    cantor = ((j * 4 // M) % 1 == 0) & (((j * 4) % M) >= M // 2) & (((j * 16) % M) >= M // 2)
    sets = {
        "arc 0.3": [(0.35, 0.65)],
        "arc 0.1": [(0.45, 0.55)],
        "arc 0.05": [(0.475, 0.525)],
        "3 arcs, total 0.1": [(0.05, 0.08), (0.4, 0.43), (0.7, 0.74)],
        "2-level Cantor (1/4)": cells_to_arcs(cantor),
    }
    print(" event                         set                    p       g      d  tau_{d+2}     min b=0     min with b   "
          "A_eff(b)  dimV~-d  checks  viol(1)(2)(3)(4)(5)")
    total = np.zeros(5, dtype=int)
    ntot = 0
    for en, mask in events.items():
        for sn, arcs in sets.items():
            p, g, d, t, b0, bb, st = run_case(mask, arcs)
            Ae = g / (10 * bb / p ** 2) ** (1 / (2 * d + 3))
            v = [st["v1"], st["v2"], st["v3"], st["v4"], st["v5"]]
            total += v
            ntot += st["n"]
            print(f" {en:29s} {sn:20s} {p:7.4f} {g:6.3f}  {d:2d}  {t:.3e}   {b0:.3e}   {bb:.3e}   {Ae:6.3f}    {st['max_dt']:+d}    {st['n']:5d}   {v}")
    print(f"\n total (f, b) pairs checked: {ntot}; violations of (1)-(5): {list(total)}")
