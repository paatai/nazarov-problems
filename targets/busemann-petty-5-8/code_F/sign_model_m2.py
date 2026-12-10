"""Random search in the pure sign-count model, odd n (evidence only).

phi piecewise constant with J pieces and a prescribed sign pattern (m sign changes);
one coefficient is adjusted so that Psi(1) = 0, Psi = I^nu phi.
Reports configurations with S^-(Psi on (0,1)) = m, and whether the interlacing
{phi(1-t)>0} c {Psi(t)<0}, {Psi(t)>0} c {phi(1-t)<0} also holds.
Usage: python3 sign_model_m2.py nu m ntrials seed
"""
import sys
import numpy as np


def psi_pc(t, a, c, nu):
    out = np.zeros_like(t)
    for i, ci in enumerate(c):
        out += ci * (np.clip(t - a[i], 0, None) ** nu - np.clip(t - a[i + 1], 0, None) ** nu)
    return out


def phi_pc(t, a, c):
    idx = np.searchsorted(a, t, side="right") - 1
    idx = np.clip(idx, 0, len(c) - 1)
    return np.asarray(c)[idx]


def sc(v, tol):
    s = np.sign(v[np.abs(v) > tol])
    return int(np.sum(s[1:] != s[:-1]))


def run(nu, m, ntrials, seed, J=None):
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 1, 40001)[1:-1]
    hits, hits_inter = [], []
    for trial in range(ntrials):
        Jp = J or rng.integers(m + 1, m + 6)
        # sign pattern: m+1 blocks of constant sign, each block 1..3 pieces
        cuts = np.sort(rng.choice(np.arange(1, Jp), size=m, replace=False)) if Jp > m + 1 else np.arange(1, m + 1)
        a = np.concatenate([[0.0], np.sort(rng.uniform(0, 1, Jp - 1)), [1.0]])
        sgn = np.ones(Jp)
        blk = np.searchsorted(cuts, np.arange(Jp), side="right")
        sgn = (-1.0) ** blk
        mag = np.exp(rng.normal(0, 1.5, Jp))
        c = sgn * mag
        # adjust last coefficient magnitude so that Psi(1)=0 (keep its sign)
        base = c.copy(); base[-1] = 0
        A = psi_pc(np.array([1.0]), a, base, nu)[0]
        e = np.zeros(Jp); e[-1] = 1
        B = psi_pc(np.array([1.0]), a, e, nu)[0]
        clast = -A / B
        if np.sign(clast) != sgn[-1] or clast == 0:
            continue
        c[-1] = clast
        P = psi_pc(t, a, c, nu)
        scale = np.max(np.abs(P))
        mP = sc(P, 1e-9 * scale)
        if mP == m:
            ph_ref = phi_pc(1 - t, a, c)
            ok = not np.any((ph_ref > 0) & (P >= 0)) and not np.any((P > 0) & (ph_ref >= 0))
            hits.append((a, c))
            if ok:
                hits_inter.append((a, c))
    return hits, hits_inter


if __name__ == "__main__":
    nu = float(sys.argv[1]); m = int(sys.argv[2]); N = int(sys.argv[3]); seed = int(sys.argv[4])
    hits, hi = run(nu, m, N, seed)
    print(f"nu={nu} m={m} trials={N}: {len(hits)} hits with S^-(phi)=S^-(Psi)=m, Psi(1)=0; {len(hi)} also interlaced")
    for a, c in (hi[:3] if hi else hits[:3]):
        print("  breakpoints", np.round(a, 4).tolist())
        print("  values     ", np.round(c, 4).tolist())
