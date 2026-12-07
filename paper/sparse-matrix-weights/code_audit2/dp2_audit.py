"""Paper audit 2: independent checks for Definition 5.1, Lemma 5.2 and Theorem 5.3 (Steps 1-3).

Builds the 2x2 weight of Definition 5.1 on the 4^N cells of length 4^-N, for several choices of the
biases a_k in [0,1/4] (functions of the address), and checks:
  - [W] over ALL dyadic intervals (brute force) against 160N, and the intermediate bounds of the proof
    (trace on active intervals < 39.1N, on halves < 157N, p_I<1/p>_I <= N/2, q_I<1/q>_I <= 2N/3, |u| <= 4.35 sqrt(N)/d_I);
  - (5.1): p_I = (2s)^j, q_I = (2s)^j Theta_I;
  - Step 2: on every final interval, L(pb) - b L(p) = -sqrt(N) sum_i gamma_i X_{K_i} omega_{i+1}, 1 <= gamma_i <= 3;
  - Step 3: int_F q (L(pb) - b Lp)^2 = s^N N E_P[Theta_N Y^2] and ||L f||_W^2 >= that, ||f||_W = 1;
  - the exact norm ||L_I||_W from the Gram formula (Proposition 3.1), for comparison.
Single-threaded numpy. Usage: python3 dp2_audit.py [Nmax]
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import itertools
import numpy as np


def build(N, bias):
    """bias(k, omegas_tuple) -> a_k in [0,1/4]. Returns cell arrays and the active tree."""
    s = 1.0 - 1.0 / N
    ncell = 4 ** N
    p = np.zeros(ncell); q = np.zeros(ncell); b = np.zeros(ncell)
    active = []  # (j, start_cell, ncells, pmass, qmass, B, omegas, a)
    finals = []  # (start, omegas)
    # stack of (j, start, length_cells, pmass, qmass, B, omegas)
    stack = [(0, 0, ncell, 1.0, 1.0, 0.0, ())]
    while stack:
        j, st, L, pm, qm, B, om = stack.pop()
        if j == N:
            p[st:st + L] = pm / (L / ncell)
            q[st:st + L] = qm / (L / ncell)
            b[st:st + L] = B
            finals.append((st, om))
            continue
        a = bias(j, om)
        assert 0.0 <= a <= 0.25
        pI = pm / (L / ncell); qI = qm / (L / ncell); dI = np.sqrt(pI * qI)
        active.append((j, st, L, pm, qm, B, om, a, pI, qI, dI))
        Lq = L // 4
        for w, (ex, co) in ((-1, (st, st + Lq)), (+1, (st + 2 * Lq, st + 3 * Lq))):
            pex = (1 - s) / 2 * pm; qex = (1 - s) * (1 + w * a) / 2 * qm
            pco = s / 2 * pm; qco = s * (1 + w * a) / 2 * qm
            Bn = B + w * np.sqrt(N) / dI
            p[ex:ex + Lq] = pex / (Lq / ncell)
            q[ex:ex + Lq] = qex / (Lq / ncell)
            b[ex:ex + Lq] = Bn
            stack.append((j + 1, co, Lq, pco, qco, Bn, om + (w,)))
    return s, p, q, b, active, finals


def wv(p, q, b):
    W = np.stack([1 / p + q * b * b, -q * b, q], axis=1)          # (W11, W12, W22)
    V = np.stack([p, p * b, 1 / q + p * b * b], axis=1)            # (V11, V12, V22)
    return W, V


def lam_max(Wa, Va):
    # largest eigenvalue of W_J V_J for 2x2 symmetric PD (rows: 11,12,22)
    t = Wa[:, 0] * Va[:, 0] + 2 * Wa[:, 1] * Va[:, 1] + Wa[:, 2] * Va[:, 2]
    dW = Wa[:, 0] * Wa[:, 2] - Wa[:, 1] ** 2
    dV = Va[:, 0] * Va[:, 2] - Va[:, 1] ** 2
    disc = np.maximum(t * t - 4 * dW * dV, 0)
    return (t + np.sqrt(disc)) / 2, t


def check(N, bias, name):
    s, p, q, b, active, finals = build(N, bias)
    ncell = 4 ** N
    W, V = wv(p, q, b)
    cW = np.vstack([np.zeros(3), np.cumsum(W, axis=0)])
    cV = np.vstack([np.zeros(3), np.cumsum(V, axis=0)])
    worst = 0.0; worst_at = None
    for m in range(0, 2 * N + 1):
        L = ncell >> m
        st = np.arange(0, ncell, L)
        Wa = (cW[st + L] - cW[st]) / L
        Va = (cV[st + L] - cV[st]) / L
        lm, _ = lam_max(Wa, Va)
        k = int(np.argmax(lm))
        if lm[k] > worst:
            worst = lm[k]; worst_at = (m, k)
    # proof quantities on active intervals and halves
    max_tr_act = 0.0; max_tr_half = 0.0; max_pp = 0.0; max_qq = 0.0; max_u = 0.0; err51 = 0.0
    for (j, st, L, pm, qm, B, om, a, pI, qI, dI) in active:
        sl = slice(st, st + L)
        Wa = W[sl].mean(axis=0)[None, :]; Va = V[sl].mean(axis=0)[None, :]
        _, t = lam_max(Wa, Va)
        max_tr_act = max(max_tr_act, t[0] / N)
        for h in (slice(st, st + L // 2), slice(st + L // 2, st + L)):
            _, th = lam_max(W[h].mean(axis=0)[None, :], V[h].mean(axis=0)[None, :])
            max_tr_half = max(max_tr_half, th[0] / N)
        max_pp = max(max_pp, pI * np.mean(1 / p[sl]) / N)
        max_qq = max(max_qq, qI * np.mean(1 / q[sl]) / N)
        max_u = max(max_u, np.max(np.abs(b[sl] - B)) * dI / np.sqrt(N))
        Theta = np.prod([1 + om[k] * bias(k, om[:k]) for k in range(j)]) if j > 0 else 1.0
        err51 = max(err51, abs(pI - (2 * s) ** j) / (2 * s) ** j, abs(qI - (2 * s) ** j * Theta) / ((2 * s) ** j * Theta))
    # L_I f with f = V e1 = (p, pb)
    Lp = np.zeros(ncell); Lpb = np.zeros(ncell)
    for (j, st, L, pm, qm, B, om, a, pI, qI, dI) in active:
        sl = slice(st, st + L)
        Lp[sl] += p[sl].mean(); Lpb[sl] += (p[sl] * b[sl]).mean()
    normf2 = np.mean(p)
    Lf2 = np.mean(Lp ** 2 / p + q * (Lpb - b * Lp) ** 2)
    # Step 2 and Step 3 on finals
    act_by_om = {om: (pI, dI) for (j, st, L, pm, qm, B, om, a, pI, qI, dI) in active}
    err_step2 = 0.0; intF = 0.0; EThetaY2 = 0.0
    for (st, om) in finals:
        lhs = Lpb[st] - b[st] * Lp[st]
        Y = 0.0; Theta = 1.0
        for i in range(N):
            pK, dK = act_by_om[om[:i]]
            gam = sum((2 * s) ** (k - i) for k in range(i + 1))
            assert 1 - 1e-12 <= gam <= 3 + 1e-12
            Xi = pK / dK
            Y += gam * Xi * om[i]
        for k in range(N):
            Theta *= 1 + om[k] * bias(k, om[:k])
        rhs = -np.sqrt(N) * Y
        err_step2 = max(err_step2, abs(lhs - rhs) / max(1.0, abs(rhs)))
        intF += q[st] * lhs ** 2 / ncell
        EThetaY2 += 2.0 ** (-N) * Theta * Y ** 2
    step3 = s ** N * N * EThetaY2
    # exact norm via Gram formula (Proposition 3.1)
    n = len(active)
    GW = np.zeros((2 * n, 2 * n)); GV = np.zeros((2 * n, 2 * n))
    avW = []; avV = []; ivs = []
    for (j, st, L, *_rest) in active:
        avW.append(W[st:st + L].mean(axis=0)); avV.append(V[st:st + L].mean(axis=0)); ivs.append((st, L))
    for x in range(n):
        for y in range(n):
            sx, Lx = ivs[x]; sy, Ly = ivs[y]
            lo = max(sx, sy); hi = min(sx + Lx, sy + Ly)
            if hi <= lo:
                continue
            k = x if Lx <= Ly else y
            fac = (min(Lx, Ly) / ncell) / np.sqrt((Lx / ncell) * (Ly / ncell))
            w = avW[k]; v = avV[k]
            GW[2 * x:2 * x + 2, 2 * y:2 * y + 2] = fac * np.array([[w[0], w[1]], [w[1], w[2]]])
            GV[2 * x:2 * x + 2, 2 * y:2 * y + 2] = fac * np.array([[v[0], v[1]], [v[1], v[2]]])
    C = np.linalg.cholesky(GV)
    norm2 = np.linalg.eigvalsh(C.T @ GW @ C).max()
    print(f"N={N} {name:>9}: [W]={worst:9.4f} [W]/N={worst / N:6.3f} (at level {worst_at[0]}) <= 160 | "
          f"max tr act/N={max_tr_act:6.3f} (<39.1) half/N={max_tr_half:6.3f} (<157) p<1/p>/N={max_pp:.3f} (<=.5) "
          f"q<1/q>/N={max_qq:.3f} (<=.667) |u|d/sqrtN={max_u:.3f} (<=4.35) | (5.1) err={err51:.1e}")
    print(f"      ||f||^2={normf2:.12f}  Step2 err={err_step2:.1e}  int_F={intF:.10f}  s^N N E[Theta Y^2]={step3:.10f}  "
          f"||Lf||^2={Lf2:.6f} >= {step3:.6f}: {Lf2 >= step3 - 1e-9}  ||L_I||_W={np.sqrt(norm2):.6f} "
          f"||L_I||/[W]={np.sqrt(norm2) / worst:.4f}  N^2logN={N * N * np.log(N):.2f}")
    return worst


def main():
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    rng = np.random.default_rng(20261207)
    table = {}

    def rand_bias(k, om):
        key = om
        if key not in table:
            table[key] = rng.uniform(0, 0.25)
        return table[key]

    biases = {
        "a=0": lambda k, om: 0.0,
        "a=1/4": lambda k, om: 0.25,
        "random": rand_bias,
        "alt": lambda k, om: 0.25 if (sum(om) > 0) else 0.0,
        "updown": lambda k, om: 0.25 if (len(om) == 0 or om[-1] < 0) else 0.0,
    }
    for N in range(4, Nmax + 1):
        table.clear()
        for name, bf in biases.items():
            check(N, bf, name)


if __name__ == "__main__":
    main()
