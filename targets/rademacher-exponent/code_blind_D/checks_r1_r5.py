"""Randomized sanity checks of the elementary steps of the blind proofs (finite models; evidence only).

C1 (R1(c)): threshold sets {F<H}, {F<=H} on finite atom spaces: c* = inf{c : P(F<=c) >= nu/2} gives
    P(F<=c*) >= nu/2 and m(H>c*) >= nu/2 (strict) / m(H>=c*) >= nu/2 (non-strict).
C3 (R3): sections = unions of <= s arcs on a discrete circle Z_M: some shift t of an arc I with |I|/M >= nu/(4s)
    has P{I+t subset E_omega} > nu/2.
C4 (R4): N consecutive frequencies; sublevel sets of |p_omega|^2 have <= N-1 arcs; bathtub inequality.
C5 (R5(a)): |d/dt K(omega,t)| <= L_N = (2 pi/sqrt 3) N sqrt(N^2-1).
C2 (R2): Bound 1: int_E |f|^2 >= delta * nu, delta = mass outside the top-s coefficients (exact cell integrals),
    and the full claim min spec(T_E on span) >= (1/10)(nu/A)^{2s+2} with A = 2 (the strongest admissible value).
"""
import numpy as np, itertools, math
rng = np.random.default_rng(20261209)
out = []

def log(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True); out.append(s)

# ---------------- C1 ----------------
viol = 0; trials = 0; worst = 9
for _ in range(20000):
    nw, nt = rng.integers(1, 8), rng.integers(1, 8)
    pw = rng.dirichlet(np.ones(nw)); pt = rng.dirichlet(np.ones(nt))
    vals = np.array([-np.inf, -1., 0., 1., 2., np.inf])
    F = rng.choice(vals, nw); H = rng.choice(vals, nt)
    for strict in (True, False):
        Emat = (F[:, None] < H[None, :]) if strict else (F[:, None] <= H[None, :])
        nu = float(pw @ Emat @ pt)
        if nu <= 0: continue
        trials += 1
        cands = sorted(set(F.tolist()) | {-np.inf, np.inf})
        cstar = min(c for c in cands if pw[F <= c].sum() >= nu / 2 - 1e-15)
        Pp = pw[F <= cstar].sum()
        g = pt[H > cstar].sum() if strict else pt[H >= cstar].sum()
        worst = min(worst, Pp / nu, g / nu)
        if Pp < nu / 2 - 1e-12 or g < nu / 2 - 1e-12: viol += 1
log('C1 threshold: trials', trials, 'violations', viol, 'min(P/nu, m/nu) =', round(worst, 6), '(claim >= 0.5)')

# ---------------- C3 ----------------
viol = 0; trials = 0; worst = 9
for _ in range(3000):
    M = int(rng.integers(20, 200)); s = int(rng.integers(1, 5)); nw = int(rng.integers(1, 12))
    pw = rng.dirichlet(np.ones(nw))
    sec = np.zeros((nw, M), bool)
    for w in range(nw):
        for _ in range(int(rng.integers(0, s + 1))):
            a = int(rng.integers(0, M)); L = int(rng.integers(0, M // 2 + 1))
            sec[w, (a + np.arange(L)) % M] = True
    nu = float(pw @ sec.mean(1))
    if nu <= 0: continue
    trials += 1
    ell = max(1, math.ceil(M * nu / (4 * s)))
    best = 0
    for t in range(M):
        idx = (t + np.arange(ell)) % M
        best = max(best, float(pw[sec[:, idx].all(1)].sum()))
    worst = min(worst, best / nu)
    if not best > nu / 2: viol += 1
log('C3 few arcs: trials', trials, 'violations', viol, 'min best P(X)/nu =', round(worst, 4), '(claim > 0.5, |I| >= nu/(4s))')

# ---------------- C4 ----------------
G = 4096; th = (np.arange(G) + 0.5) / G
viol_arcs = 0; viol_bath = 0; tot = 0; maxarcs_ratio = 0
for _ in range(300):
    N = int(rng.integers(2, 9)); k0 = int(rng.integers(-5, 6))
    a = rng.normal(size=N) + 1j * rng.normal(size=N)
    for _ in range(4):
        eps = rng.choice([-1, 1], N)
        p = (a * eps) @ np.exp(2j * np.pi * np.outer(np.arange(k0, k0 + N), th))
        q = np.abs(p) ** 2
        Ew = rng.random(G) < rng.random()
        mE = Ew.mean()
        if mE == 0 or mE == 1: continue
        tot += 1
        order = np.argsort(q); Fw = np.zeros(G, bool); Fw[order[:Ew.sum()]] = True
        if q[Fw].sum() > q[Ew].sum() + 1e-9: viol_bath += 1
        # count arcs (cyclic runs) of Fw
        arcs = int(np.sum(Fw & ~np.roll(Fw, 1)))
        maxarcs_ratio = max(maxarcs_ratio, arcs / (N - 1))
        if arcs > N - 1: viol_arcs += 1
log('C4 sublevel sets: cases', tot, 'arc-count violations', viol_arcs, 'max arcs/(N-1) =', maxarcs_ratio,
    'bathtub violations', viol_bath)

# ---------------- C5 ----------------
worst = 0
for _ in range(400):
    N = int(rng.integers(2, 30)); d = int(rng.integers(1, N + 1))
    Z = rng.normal(size=(N, d)) + 1j * rng.normal(size=(N, d))
    Qm, _ = np.linalg.qr(Z); U = Qm.T  # d x N orthonormal rows
    eps = rng.choice([-1, 1], N); ks = np.arange(N)
    tt = np.linspace(0, 1, 2001)
    E = np.exp(2j * np.pi * np.outer(ks, tt))  # N x T
    P = (U * eps) @ E
    dP = (U * eps * (2j * np.pi * ks)) @ E
    Kp = 2 * np.real(np.sum(np.conj(P) * dP, 0))
    LN = 2 * math.pi / math.sqrt(3) * N * math.sqrt(N * N - 1)
    worst = max(worst, np.abs(Kp).max() / LN)
log('C5 Lipschitz: max |dK/dt| / L_N =', round(float(worst), 4), '(claim <= 1)')

# ---------------- C2 ----------------
def cell_int(k, Gc):
    # int over cells [c/Gc,(c+1)/Gc) of e(k theta), vector over c
    c = np.arange(Gc)
    if k == 0: return np.full(Gc, 1.0 / Gc, complex)
    return (np.exp(2j * np.pi * k * (c + 1) / Gc) - np.exp(2j * np.pi * k * c / Gc)) / (2j * np.pi * k)

viol1 = 0; violA = 0; trials = 0; worstA = 1e9
m = 6; omegas = np.array(list(itertools.product([1, -1], repeat=m)))  # 64 atoms, uniform
Gc = 48
CI = {k: cell_int(k, Gc) for k in range(-m + 1, m)}
for _ in range(400):
    s = int(rng.integers(1, 4))
    # E^theta for each cell: union of atoms of sigma(xi_J), |J| <= s, J random per cell
    Emask = np.zeros((len(omegas), Gc), bool)
    for c in range(Gc):
        J = rng.choice(m, size=int(rng.integers(0, s + 1)), replace=False)
        pats = list(itertools.product([1, -1], repeat=len(J)))
        keep = [pt for pt in pats if rng.random() < rng.random()]
        for pt in keep:
            sel = np.ones(len(omegas), bool)
            for jj, v in zip(J, pt): sel &= omegas[:, jj] == v
            Emask[sel, c] = True
    nu = Emask.mean()
    if nu == 0: continue
    trials += 1
    # T_E on span(phi_0..phi_{m-1}): entries sum_c sum_omega P xi_l xi_k int_cell e((l-k)theta)
    T = np.zeros((m, m), complex)
    for k in range(m):
        for l in range(m):
            w = (omegas[:, k] * omegas[:, l])[:, None] * Emask  # atoms x cells
            T[k, l] = (w.mean(0) * CI[l - k]).sum()
    T = (T + T.conj().T) / 2
    lam = np.linalg.eigvalsh(T)[0]
    rhs = 0.1 * (nu / 2) ** (2 * s + 2)
    worstA = min(worstA, lam / rhs)
    if lam < rhs: violA += 1
    for _ in range(5):
        a = rng.normal(size=m) * rng.random(m) ** 3 + 1j * rng.normal(size=m) * rng.random(m) ** 3
        a /= np.linalg.norm(a)
        val = float(np.real(a.conj() @ T.T @ a))  # int_E |f|^2 with f = sum a_k phi_k: <T a, a> in basis order
        val = float(np.real(np.conj(a) @ (T @ a)))
        top = np.sort(np.abs(a) ** 2)[::-1]
        delta = 1 - top[:s].sum()
        if val < delta * nu - 1e-12: viol1 += 1
log('C2 R2: trials', trials, 'Bound-1 violations', viol1, '; full claim with A=2: violations', violA,
    'min lambda_min / ((1/10)(nu/2)^{2s+2}) =', round(float(worstA), 3))

open(__file__.replace('.py', '.txt'), 'w').write('\n'.join(out) + '\n')
