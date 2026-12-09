"""Evidence (not proof) for S3: growth of E|S_n|^2 for the symbolic truncations
S_n(x) = sum_{k<n} Lambda_{x|k} f(sigma^k x),  f(y) = int_{E \\ S_{y_1}E} K(y-z) dmu(z),
which agree with T_eps 1(x), eps ~ r_{x|n}, up to O(1) (CM Lemma 2.4).  Linear growth of E|S_n|^2 in n
means ||T_eps 1||_{L^2(mu)}^2 ~ c log(1/eps) with c > 0, i.e. unboundedness; bounded E|S_n|^2 is the
(twisted) coboundary case.
"""
import numpy as np
from phi_fixed import apply, fixed_point, cylinders, K


def make_rot_ifs(alpha, n=3, rad=1.0, r=None):
    r = 1.0 / n if r is None else r
    return [(r, alpha, False, rad * np.exp(2j * np.pi * j / n)) for j in range(n)]


def field_tables(maps, depth):
    zE = fixed_point(maps, [0])
    tabs = []
    for i in range(len(maps)):
        P, W = [], []
        for j in range(len(maps)):
            if j != i:
                p, w = cylinders(maps, [maps[j]], depth, zE)
                P.append(p)
                W.append(w)
        tabs.append((np.concatenate(P), np.concatenate(W)))
    return tabs


def twist(maps, word_letters):
    """Lambda for one letter: K(L z) = Lambda(K(z)); here rotations only -> multiplier e^{-3 i theta}."""
    return np.array([np.exp(-3j * maps[a][1]) for a in range(len(maps))])[word_letters]


def run(maps, nmax=40, nsamp=3000, depth=6, tail=30, seed=1):
    rng = np.random.default_rng(seed)
    m = len(maps)
    probs = np.array([mp[0] for mp in maps])
    probs = probs / probs.sum()
    M = nmax + tail
    addr = rng.choice(m, size=(nsamp, M), p=probs)
    zE = fixed_point(maps, [0])
    ys = np.empty((nsamp, M + 1), dtype=complex)
    ys[:, M] = zE
    for k in range(M - 1, -1, -1):
        col = ys[:, k + 1]
        out = np.empty_like(col)
        for a in range(m):
            sel = addr[:, k] == a
            out[sel] = apply(maps[a], col[sel])
        ys[:, k] = out
    tabs = field_tables(maps, depth)
    fvals = np.empty((nsamp, nmax), dtype=complex)
    for k in range(nmax):
        for a in range(m):
            sel = np.where(addr[:, k] == a)[0]
            if sel.size == 0:
                continue
            P, W = tabs[a]
            y = ys[sel, k][:, None]
            fvals[sel, k] = (W[None, :] * K(y - P[None, :])).sum(axis=1)
    lam = twist(maps, addr[:, :nmax])
    cum = np.cumprod(np.concatenate([np.ones((nsamp, 1)), lam[:, :-1]], axis=1), axis=1)
    S = np.cumsum(cum * fvals, axis=1)
    out = []
    for n in (5, 10, 20, 30, nmax):
        v = np.mean(np.abs(S[:, n - 1]) ** 2)
        se = np.std(np.abs(S[:, n - 1]) ** 2) / np.sqrt(nsamp)
        out.append((n, v, se))
    return out


if __name__ == "__main__":
    cases = {
        "rot alpha=1 rad (irrational), 3 maps r=1/3": make_rot_ifs(1.0),
        "rot alpha=sqrt2 rad, 3 maps r=1/3": make_rot_ifs(np.sqrt(2.0)),
        "rotation-free triangle 3 maps r=1/3": make_rot_ifs(0.0),
        "rot alpha=2pi/3 (K-invariant), 3 maps": make_rot_ifs(2 * np.pi / 3),
    }
    for name, maps in cases.items():
        res = run(maps)
        print("==", name)
        for n, v, se in res:
            print(f"   n={n:3d}  E|S_n|^2 = {v:9.4f} +- {se:.4f}   ratio/n = {v / n:.4f}")
