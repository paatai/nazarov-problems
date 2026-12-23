# Curated by Paata Ivanisvili
"""Which sets E of measure mu make lambda_min(T_E) smallest, for a fixed B_2-set Lambda?

T_E = P_Lambda 1_E P_Lambda has the matrix (hat 1_E(l - l')). For fixed f the best E of measure mu is the
sublevel set {|f|^2 <= c} (bathtub), and for fixed E the best f is the lowest eigenvector. Alternating both
steps never increases lambda_min, so it ends in a local minimum of (E, f) -> int_E |f|^2 / ||f||^2.
Starts: an arc, random unions of arcs, thick Cantor sets. Evidence only (double precision, grid 2^15).
"""
import math, sys
import numpy as np

M = 1 << 15
x = np.arange(M) / M
rng = np.random.default_rng(1)


def mian_chowla(k):
    a, sums = [1], {2}
    n = 1
    while len(a) < k:
        n += 1
        new = {n + b for b in a} | {2 * n}
        if not (new & sums):
            a.append(n); sums |= new
    return np.array(a)


def erdos_turan(p):
    return np.array([2 * p * k + (k * k) % p for k in range(p)])


def matrix(mask, L):
    # hat 1_E(r) for r = l - l' from the grid; E is a union of grid cells
    F = np.fft.fft(mask.astype(float)) / M          # F[r] = (1/M) sum e(-r x) mask
    sinc = np.ones(M)
    r = np.arange(M); r[r > M // 2] -= M
    nz = r != 0
    sinc[nz] = np.sin(np.pi * r[nz] / M) / (np.pi * r[nz] / M)
    F = F * np.exp(-1j * np.pi * r / M) * sinc       # exact transform of the union of cells [j/M,(j+1)/M)
    D = L[:, None] - L[None, :]
    return F[np.mod(D, M)]


def sublevel(v, mu):
    k = int(round(mu * M))
    idx = np.argpartition(v, k)[:k]
    m = np.zeros(M, bool); m[idx] = True
    return m


def components(mask):
    return int(np.sum(mask & ~np.roll(mask, 1)))


def descend(mask, L, mu, it=60):
    last = None
    for _ in range(it):
        w, V = np.linalg.eigh(matrix(mask, L))
        a = V[:, 0]
        f = np.exp(2j * np.pi * np.outer(x + 0.5 / M, L)) @ a
        new = sublevel(np.abs(f) ** 2, mu)
        if last is not None and w[0] > last * (1 - 1e-9):
            break
        last = w[0]; mask = new
    w = np.linalg.eigvalsh(matrix(mask, L))
    return max(w[0], 1e-300), mask


def arc(mu):
    m = np.zeros(M, bool); m[:int(round(mu * M))] = True
    return m


def random_arcs(mu, K):
    cuts = np.sort(rng.random(2 * K))
    len_ = rng.dirichlet(np.ones(K)) * mu
    m = np.zeros(M, bool)
    for c, l in zip(cuts[:K], len_):
        i = int(c * M); m[np.arange(i, i + max(1, int(l * M))) % M] = True
    return m


def cantor(mu, J, rho):
    hull = mu / (1 - rho) ** J
    m = np.zeros(M, bool); m[:int(hull * M)] = True
    pieces = [(0.0, hull)]
    for _ in range(J):
        nxt = []
        for a, b in pieces:
            g = rho * (b - a)
            c = a + (0.3 + 0.4 * rng.random()) * (b - a)   # random position of the hole
            m[int((c - g / 2) * M):int((c + g / 2) * M)] = False
            nxt += [(a, c - g / 2), (c + g / 2, b)]
        pieces = nxt
    return m


if __name__ == "__main__":
    mu = float(sys.argv[1]) if len(sys.argv) > 1 else 0.05
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    for name, L in (("Mian-Chowla 24", mian_chowla(24)), ("Erdos-Turan 23", erdos_turan(23))):
        w = np.linalg.eigvalsh(matrix(arc(mu), L))
        lam_arc = max(w[0], 1e-300)
        lam_arc_opt, m_opt = descend(arc(mu), L, mu)
        print(f"{name}: span {L.max()-L.min()}, mu={mu}: arc -log lam = {-math.log(lam_arc):.3f} "
              f"(mu*log C = {-mu*math.log(lam_arc):.3f}); descent from arc -> {-math.log(lam_arc_opt):.3f}, "
              f"{components(m_opt)} components", flush=True)
        res = []
        for tr in range(trials):
            if tr % 3 == 0:
                start = random_arcs(mu, int(rng.integers(2, 12)))
            elif tr % 3 == 1:
                start = cantor(mu, int(rng.integers(2, 6)), 0.1 + 0.2 * rng.random())
            else:
                start = rng.random(M) < mu
            lam0 = max(np.linalg.eigvalsh(matrix(start, L))[0], 1e-300)
            lam, m = descend(start, L, mu)
            res.append((-math.log(lam), components(m), -math.log(lam0), tr % 3))
        res.sort(reverse=True)
        print("   best local minima (-log lam, components, -log lam of the start, type):",
              [(round(a, 3), c, round(b, 2), t) for a, c, b, t in res[:6]], flush=True)
        # thick Cantor sets without descent, compared with arc of the same measure and with the hull
        for J, rho in ((3, 0.1), (5, 0.1), (5, 0.2)):
            m = cantor(mu, J, rho)
            hull = np.zeros(M, bool); hull[:int(mu / (1 - rho) ** J * M)] = True
            a = -math.log(max(np.linalg.eigvalsh(matrix(m, L))[0], 1e-300))
            b = -math.log(max(np.linalg.eigvalsh(matrix(hull, L))[0], 1e-300))
            print(f"   Cantor J={J} rho={rho}: -log lam = {a:.3f}; hull (measure {hull.mean():.4f}): {b:.3f}; "
                  f"arc of the same measure: {-math.log(lam_arc):.3f}", flush=True)
