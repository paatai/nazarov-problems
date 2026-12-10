"""Counting + interlacing + end signs as a linear feasibility problem (n = 5, nu = 3/2; evidence only).

Fix m, s = sign(phi near 0), breakpoints 0<a_1<...<a_m<1 of phi and 0<t_1<...<t_m<1 of Psi.  phi = s(-1)^j x_i on the
cells of block j (x_i >= 1: strict signs, no zero gaps), Psi = I^{3/2} phi.  Constraints (all linear in x):
  Psi(1) = 0;  s(-1)^j Psi >= 1 on block j of Psi shrunk by eta;
  interlacing: Psi <= -1 on {phi(1-t) > 0}, and the target positive blocks of Psi must lie in {phi(1-t) < 0}
  (a condition on (a, t) only, checked before solving).
If feasible, the solution is re-checked on a fine grid: S^-(phi) = S^-(Psi) = m, Psi(1) = 0, interlacing, and the
same-angle lemma D1 (|S^-_U(Psi) - S^-_U(phi(1-.))| <= 2 on every interval U; also used to screen (a, t)).
For m odd the end signs of Prop. F3 are automatic from the block signs.
Usage: python3 lp_feasibility.py m s ntrials seed
"""
import sys
import numpy as np
from scipy.optimize import linprog

NC = 120
cells = np.linspace(0, 1, NC + 1)
G = np.linspace(0, 1, 1501)[1:-1]


def basis(t):
    t = np.asarray(t)[:, None]
    return np.clip(t - cells[None, :-1], 0, None) ** 1.5 - np.clip(t - cells[None, 1:], 0, None) ** 1.5


BG = basis(G)
B1 = basis(np.array([1.0]))[0]
mid = 0.5 * (cells[:-1] + cells[1:])


def block_sign(x, br, s):
    j = np.searchsorted(br, x, side="right")
    return s * (-1.0) ** j


def d1_ok(ch_psi, ch_phit):
    """Same-angle lemma D1: |S^-_U(Psi) - S^-_U(phi(1-.))| <= 2 for every interval U (checked on all gap-to-gap U)."""
    pts = np.sort(np.r_[ch_psi, ch_phit])
    cuts = np.r_[0.0, 0.5 * (pts[1:] + pts[:-1]), 1.0]
    for i in range(len(cuts)):
        for j in range(i + 1, len(cuts)):
            lo, hi = cuts[i], cuts[j]
            d = np.sum((ch_psi > lo) & (ch_psi < hi)) - np.sum((ch_phit > lo) & (ch_phit < hi))
            if abs(d) > 2:
                return False
    return True


USE_D1 = True


ANTI = False   # exact sign anti-alignment: sign Psi(t) = -sign phi(1-t), i.e. t_j = 1 - a_{m+1-j}


def attempt(m, s, rng, eta=0.004):
    a = np.sort(rng.uniform(0.02, 0.98, m))
    tt = np.sort(1 - a) if ANTI else np.sort(rng.uniform(0.02, 0.98, m))
    if np.min(np.diff(np.r_[0, a, 1])) < 0.02 or np.min(np.diff(np.r_[0, tt, 1])) < 0.02:
        return None
    if USE_D1 and not d1_ok(tt, 1 - a):
        return "d1"
    sig_cell = block_sign(mid, a, s)
    phit = block_sign(1 - G, a, s)          # sign of phi(1-t) on the grid (strict, no gaps)
    psit = block_sign(G, tt, s)             # target sign of Psi
    if np.any((psit > 0) & (phit >= 0)):    # positive blocks of Psi must sit in {phi(1-t) < 0}
        return "comb"
    near = np.min(np.abs(G[:, None] - tt[None, :]), axis=1) < eta
    A_ub, b_ub = [], []
    M = BG * sig_cell[None, :]
    for g in range(len(G)):
        if phit[g] > 0:
            A_ub.append(M[g]); b_ub.append(-1.0)
        elif not near[g]:
            A_ub.append(-psit[g] * M[g]); b_ub.append(-1.0)
    res = linprog(np.ones(NC), A_ub=np.array(A_ub), b_ub=np.array(b_ub), A_eq=(B1 * sig_cell)[None, :], b_eq=[0.0],
                  bounds=[(1.0, None)] * NC, method="highs")
    if res.status != 0:
        return "infeasible"
    x = res.x
    tf = np.linspace(0, 1, 20001)[1:-1]
    P = basis(tf) @ (x * sig_cell)
    sc = np.sign(P[np.abs(P) > 1e-9 * np.abs(P).max()])
    mP = int(np.sum(sc[1:] != sc[:-1]))
    phs = block_sign(1 - tf, a, s)
    inter = not np.any((phs > 0) & (P >= 0)) and not np.any((P > 0) & (phs >= 0))
    nz = np.abs(P) > 1e-9 * np.abs(P).max()
    tz, sz = tf[nz], np.sign(P[nz])
    ch = 0.5 * (tz[1:] + tz[:-1])[sz[1:] != sz[:-1]]
    inter = inter and d1_ok(ch, 1 - a)
    return ("feasible", mP, inter, a, tt, float(basis(np.array([1.0]))[0] @ (x * sig_cell)))


if __name__ == "__main__":
    m, s, N, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    ANTI = len(sys.argv) > 5 and sys.argv[5] == "anti"
    if ANTI:
        print("[exact sign anti-alignment mode]")
    rng = np.random.default_rng(seed)
    cnt = {"d1": 0, "comb": 0, "infeasible": 0, "feasible": 0, "verified": 0}
    ex = None
    for _ in range(N):
        r = attempt(m, s, rng)
        if r is None:
            continue
        if isinstance(r, str):
            cnt[r] += 1
            continue
        cnt["feasible"] += 1
        if r[1] == m and r[2]:
            cnt["verified"] += 1
            ex = ex or r
    print(f"m={m}, s={s:+.0f}, trials={N}: {cnt}")
    if ex:
        print(f"  verified example: a={np.round(ex[3], 4).tolist()}, t={np.round(ex[4], 4).tolist()}, S^-(Psi)={ex[1]}, Psi(1)={ex[5]:.2e}")
