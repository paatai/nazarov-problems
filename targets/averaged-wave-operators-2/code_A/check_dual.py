# Curated by Paata Ivanisvili
"""Checks for supplement_A3.md (evidence only, not a proof).

Part 1: random discrete measures mu on the circle; nu = dual measure.  Exact identities of Lemmas 1-3:
Phi is unitary, G_mu G_nu = 1 (Poisson product <= 1), kernel of U^n, formula (R1.3), rank 3, formula for Im(D_N(X)1,1).
Part 2: local operators.  mu = pairs of atoms at distance about s in the cells of a grid with step 4s, the masses of
different pairs differ by many powers of ten.  For every pair J with the Poisson bound (R2.1) we take the best pair of
atoms w,z of nu close to J, with int alpha_J^2 dnu = int beta_J^2 dnu = |w-z|, and print the smallest value of
(2/N) Pi_N(alpha_J,beta_J) / mu(J).  Lemma 5 says that it is bounded from below.
Then the whole one-scale operator: its norm and -Im(D_N(X)1,1) divided by the mass of the arcs that were used."""
import numpy as np

def dual(x, m):
    n = len(x); phi = np.sqrt(m)
    V = (np.eye(n) - 2 * np.outer(phi, phi)) @ np.diag(np.exp(1j * x))
    w = np.sort(np.angle(np.linalg.eigvals(V)))
    # polish the zeros of  sum m_j cot((x_j-w)/2)  by bisection between neighbouring atoms
    f = lambda t: (m / np.tan((x - t) / 2)).sum()
    out = []
    xs = np.concatenate([x, [x[0] + 2 * np.pi]])
    for a, b in zip(xs[:-1], xs[1:]):
        lo, hi = a, b
        for _ in range(200):
            mid = 0.5 * (lo + hi)
            if mid == lo or mid == hi: break
            if f(mid) < 0: lo = mid
            else: hi = mid
        out.append(0.5 * (lo + hi))
    w = np.array(out)
    nu = 1 / (m[None, :] / np.sin((x[None, :] - w[:, None]) / 2) ** 2).sum(1)
    return w, nu

def Cn(n, x, m, w):
    d = x[None, :] - w[:, None]
    return ((np.exp(1j * n * x)[None, :] - np.exp(1j * n * w)[:, None]) / np.tan(d / 2) * m[None, :]).sum(1)

def P2(n, x, m, w):
    c = Cn(n, x, m, w); s = np.sin((w[:, None] - w[None, :]) / 2); np.fill_diagonal(s, 1)
    p = np.abs((c[:, None] - c[None, :]) / (4 * s)) ** 2
    np.fill_diagonal(p, 0)
    return p

def part1(rng):
    n = 16
    x = np.sort(rng.uniform(-3, 3, n)); m = np.exp(rng.normal(0, 2, n)); m /= m.sum()
    w, nu = dual(x, m)
    Phi = 2 / (1 - np.exp(1j * (x[:, None] - w[None, :]))) * np.sqrt(m)[:, None] * np.sqrt(nu)[None, :]
    U = np.diag(np.exp(1j * x))
    e1 = np.abs(Phi.conj().T @ Phi - np.eye(n)).max()
    z = (1 - 10 ** rng.uniform(-3, -0.3, 200)) * np.exp(1j * rng.uniform(-3, 3, 200))
    G = lambda t, q: ((np.exp(1j * t)[None, :] + z[:, None]) / (np.exp(1j * t)[None, :] - z[:, None]) * q[None, :]).sum(1)
    e2 = np.abs(G(x, m) * G(w, nu) - 1).max()
    col = rng.permutation(np.arange(n) % 2)
    al = rng.uniform(0, 1, n) * (col == 0); be = rng.uniform(0, 1, n) * (col == 1)
    with np.errstate(all='ignore'):
        k = 1j / (1 - np.exp(1j * (w[:, None] - w[None, :])))
    np.fill_diagonal(k, 0)
    T = (be * np.sqrt(nu))[:, None] * k * (al * np.sqrt(nu))[None, :]
    X = Phi @ T @ Phi.conj().T
    sv = np.linalg.svd(X @ U - U @ X)[1]
    one = np.sqrt(m); e3 = 0
    Pi = lambda n_: ((be * nu)[None, :] * (al * nu)[:, None] * P2(n_, x, m, w)).sum()
    for N in (1, 3, 10, 40):
        D = 0
        for j in range(1, N + 1):
            a = np.exp(-1j * j * x) * one; b = np.exp(1j * j * x) * one
            D += a.conj() @ X @ a - b.conj() @ X @ b
        e3 = max(e3, abs(-(D / N).imag - 2 / N * (Pi(N) + Pi(N + 1) - Pi(1))))
    f = np.exp(np.sin(w)); H = Phi @ np.diag(f) @ Phi.conj().T; e4 = 0
    for N in (1, 7):
        Un = np.diag(np.exp(1j * N * x))
        lhs = 16 * (P2(N, x, m, w) * (f[:, None] - f[None, :]) ** 2 * nu[:, None] * nu[None, :]).sum()
        e4 = max(e4, abs(lhs - np.linalg.norm(Un @ H - H @ Un) ** 2))
    print(f"unitary {e1:.1e}  G_mu G_nu-1 {e2:.1e}  4th singular value/1st {sv[3]/sv[0]:.1e}  Im D_N formula {e3:.1e}  (R1.3) {e4:.1e}")

def part2(rng, npairs, spread, dens, extra):
    s = 1.0 / (4 * npairs)                       # grid step 4s, total length 1
    cen = (np.arange(npairs) - npairs / 2) * 4 * s + rng.uniform(-s, s, npairs)
    gap = s * rng.uniform(0.3, 1, npairs)
    M = 10 ** (spread * rng.uniform(0, 1, npairs))
    q = rng.uniform(0.2, 0.8, npairs)
    x = np.concatenate([cen - gap / 2, cen + gap / 2]); m = np.concatenate([q * M, (1 - q) * M])
    if extra:                                    # dust: light atoms everywhere
        y = rng.uniform(-0.5, 0.5, extra); x = np.concatenate([x, y]); m = np.concatenate([m, 10 ** (-1.0) * rng.uniform(0, 1, extra)])
    o = np.argsort(x); x = x[o]; m = m[o]; tot = m.sum(); m = m / tot; M = M / tot
    w, nu = dual(x, m)
    N = int(1 / s); P = P2(N, x, m, w)
    poi = np.array([(s * s / (s * s + (x - c) ** 2) * m).sum() for c in cen])
    good = poi <= 10 * M
    dw = np.abs(w[:, None] - w[None, :])
    val = 2 / N * dw * np.sqrt(nu[:, None] * nu[None, :]) * P
    best = []; sel = []
    for J in range(npairs):
        if not good[J]: continue
        near = np.abs(w - cen[J]) <= 3 * s
        v = np.where(near[:, None], val, 0)
        k, l = np.unravel_index(np.argmax(v), v.shape)
        best.append(v[k, l] / M[J]); sel.append((J, k, l, dw[k, l]))
    best = np.array(best)
    # Vitali selection and the norm of the one-scale operator
    sel.sort(key=lambda t: -t[3]); used = []
    for J, k, l, r in sel:
        if all(abs(cen[J] - cen[J2]) > 3 * (r + r2 + s) for J2, _, _, r2 in used): used.append((J, k, l, r))
    al = np.zeros(len(w)); be = np.zeros(len(w))
    for J, k, l, r in used:
        al[k] = np.sqrt(r / nu[k]); be[l] = np.sqrt(r / nu[l])
    with np.errstate(all='ignore'):
        ker = 1j / (1 - np.exp(1j * (w[:, None] - w[None, :])))
    np.fill_diagonal(ker, 0)
    T = (be * np.sqrt(nu))[:, None] * ker * (al * np.sqrt(nu))[None, :]
    Pi = lambda n_: ((be * nu)[None, :] * (al * nu)[:, None] * P2(n_, x, m, w)).sum()
    mass = sum(M[J] for J, _, _, _ in used)
    lower = 2 / N * (Pi(N) + Pi(N + 1) - Pi(1))
    print(f"pairs {npairs} spread 10^{spread} dust {extra}: good arcs {good.sum()} (mass {M[good].sum():.2f}), "
          f"min (2/N)Pi_N/mu(J) = {best.min():.3f}, median {np.median(best):.3f}; used mass {mass:.2f}, "
          f"norm T = {np.linalg.norm(T, 2):.2f}, -Im D_N/used mass = {lower/mass:.3f}")

if __name__ == "__main__":
    rng = np.random.default_rng(7)
    for _ in range(3): part1(rng)
    for np_, sp, ex in ((40, 0, 0), (40, 3, 0), (40, 6, 0), (100, 3, 0), (100, 6, 0), (40, 3, 60), (100, 6, 100), (200, 8, 0)):
        for rep in range(2): part2(rng, np_, sp, None, ex)
