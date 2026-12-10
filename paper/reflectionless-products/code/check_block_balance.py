#!/usr/bin/env python3
"""
Evidence only (blind reconstruction F2, statement R1).  Single thread, runs in about a minute.

Configurations (all k-reflectionless and discrete, so (H1) holds and every atom is isolated):
  * Theorem C of the paper:  nu = sum_m ( a delta_{3m} + b delta_{3m+1+dl} + b delta_{3m+2-dl} ),  a = -A_2(dl), b = A_1(dl);
  * the same measures translated by t0 (the field then changes by a nonzero constant, so c != 0);
  * a 3-periodic configuration with three distinct weights (1, 1.1, 0.95) near the lattice (as in Theorem D),
    solved here with the equations of Corollary cor:periodic.

For every atom p (each class in turn), window U = [p-D, p+D], blocks B = (p, p+r] and B' = [p-r, p), r <= D/2:
 (1) the field W_nu of eq:field takes the same value c at all atoms; computed (i) directly from eq:field by truncated
     lattice sums with an Euler-Maclaurin tail and (ii) with the periodic kernel Phi_P (Hurwitz zeta, Lemma lem:periodic);
 (2) the block force-balance identity used in the proof of R1,
         X(r) = w * sum_{q in B} w_q (q-p)^{-beta} + L(r) + sum_{q in B} w_q (F(q) - c),
     X(r) = sum_{q in B, tau in (p+r,p+D]} w_q w_tau (tau-q)^{-beta},  L(r) = sum_{q in B, tau in [p-D,p)} w_q w_tau (q-tau)^{-beta},
     F(q) = far field of the atoms outside U plus the renormalisation constant of eq:field;
 (3) the cut inequality R(r) >= w r^{-beta} - C1 at every cut r in (0, D/2] with nu(B) > 0,
     R(r) = sum_{tau in (p+r,p+D]} w_tau (tau-p-r)^{-beta},  C1 = sup_{|q-p|<=D/2} |F(q) - c|  (sup over a fine grid);
 (4) the averaged inequality of the proof for s in a grid of (s0, D/4], s0 = distance from p to the next atom on the right:
         w (2^{1-beta}-1)/(1-beta) <= C1 s^beta + 2^{1-beta}/(1-beta) nu((p+s,p+3s]) + 3^beta sum_{tau in (p+3s,p+D]} w_tau (s/(tau-p))^beta;
 (5) the mirrored statements for B' = [p-r, p).
In these exact configurations the atoms are isolated, so (3)-(5) are consistency checks of signs and constants only.
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 30
M_TRUNC = 20000          # lattice periods kept on each side in the direct sums
D = 6.5                  # half-width of the window U


def kk(t, beta):
    t = np.asarray(t, dtype=float)
    out = np.zeros_like(t)
    nz = t != 0
    out[nz] = np.sign(t[nz]) * np.abs(t[nz]) ** (-beta)
    return out


def Phi(y, P, beta):
    """Periodic kernel of Lemma lem:periodic(i), Hurwitz zeta form."""
    y0 = mp.mpf(y) % P
    if y0 == 0:
        return mp.mpf(0)
    return mp.mpf(P) ** (-beta) * (mp.zeta(beta, y0 / P) - mp.zeta(beta, 1 - y0 / P))


def theorem_C(beta, dl, t0=0.0):
    A1 = Phi(1 + dl, 3, beta)
    A2 = Phi(2 + 2 * dl, 3, beta)
    a, b = -A2, A1
    return 3.0, [t0, t0 + 1.0 + dl, t0 + 2.0 - dl], [float(a), float(b), float(b)], f"Theorem C, a/b = {float(a/b):.10f}"


def three_weights(beta, wts=(1.0, 1.1, 0.95)):
    """Solve E(q_0) = E(q_1) = E(q_2), E(q) = sum_s c_s Phi_3(q - q_s), q_0 = 0 (Corollary cor:periodic)."""
    def eqs(x1, x2):
        q = [mp.mpf(0), 1 + x1, 2 + x2]
        E = [sum(wts[s] * Phi(q[r] - q[s], 3, beta) for s in range(3)) for r in range(3)]
        return [E[1] - E[0], E[2] - E[0]]
    x1, x2 = mp.findroot(eqs, (mp.mpf('0.01'), mp.mpf('-0.01')))
    q = [0.0, float(1 + x1), float(2 + x2)]
    gaps = [q[1] - q[0], q[2] - q[1], 3 + q[0] - q[2]]
    return 3.0, q, list(wts), "three weights " + str(wts) + ", gaps " + ", ".join("%.6f" % g for g in gaps)


def W_direct(q, P, pos, wts, beta, M=M_TRUNC):
    """eq:field at q: truncated sums over |m| <= M plus Euler-Maclaurin tails (midpoint rule + first correction)."""
    m = np.arange(-M, M + 1, dtype=float)
    total = 0.0
    for qs, cs in zip(pos, wts):
        tau = qs + P * m
        ren = np.where(np.abs(tau) > 1.0, kk(-tau, beta), 0.0)
        total += cs * np.sum(kk(q - tau, beta) - ren)
        T = qs + P * (M + 0.5)                       # positive tail, f(tau) = k(q-tau) - k(-tau)
        int_pos = ((T - q) ** (1 - beta) - T ** (1 - beta)) / (1 - beta)
        fp = beta * abs(q - T) ** (-1 - beta) - beta * abs(T) ** (-1 - beta)
        tail_pos = int_pos / P + P * fp / 24.0
        U0 = -(qs - P * (M + 0.5))                   # negative tail
        int_neg = -((q + U0) ** (1 - beta) - U0 ** (1 - beta)) / (1 - beta)
        fn = beta * abs(q + U0) ** (-1 - beta) - beta * abs(U0) ** (-1 - beta)
        tail_neg = int_neg / P - P * fn / 24.0
        total += cs * (tail_pos + tail_neg)
    return total


def W_hurwitz(q, P, pos, wts, beta):
    """eq:field via Phi_P:  W(q) = sum_s c_s [Phi(q-q_s) - Phi(-q_s) + sum_{|q_s+Pm|<=1} k(-q_s-Pm)]."""
    tot = mp.mpf(0)
    for qs, cs in zip(pos, wts):
        tot += cs * (Phi(q - qs, P, beta) - Phi(-qs, P, beta))
        for mm in range(-3, 4):
            t = qs + P * mm
            if abs(t) <= 1 and t != 0:
                tot += cs * float(kk(-t, beta))
    return float(tot)


def atoms_in(lo, hi, P, pos, wts, include_lo=False, include_hi=True):
    out = []
    for m in range(-12, 13):
        for qs, cs in zip(pos, wts):
            t = qs + P * m
            if ((t >= lo) if include_lo else (t > lo)) and ((t <= hi) if include_hi else (t < hi)):
                out.append((t, cs))
    out.sort()
    return out


def run(beta, P, pos, wts, label):
    print(f"\n=== beta = {beta}: {label}")
    print("    positions mod P:", ["%.6f" % x for x in pos], " weights:", ["%.6f" % x for x in wts])
    Wd = [W_direct(q, P, pos, wts, beta) for q in pos]
    Wh = [W_hurwitz(q, P, pos, wts, beta) for q in pos]
    c = float(np.mean(Wh))
    print(f"  (1) spread of W at the atoms: direct {max(Wd)-min(Wd):.2e}, Hurwitz {max(Wh)-min(Wh):.2e};"
          f" max |direct - Hurwitz| {max(abs(x-y) for x, y in zip(Wd, Wh)):.2e};  c = {c:.12f}")
    for ip, (p, w) in enumerate(zip(pos, wts)):
        near = atoms_in(p - D, p + D, P, pos, wts, include_lo=True, include_hi=True)

        def F(q):
            return W_direct(q, P, pos, wts, beta) - sum(cs * float(kk(q - t, beta)) for t, cs in near)
        grid = np.linspace(p - D / 2, p + D / 2, 261)
        C1 = float(np.max(np.abs(np.array([F(q) for q in grid]) - c)))
        right = atoms_in(p, p + D, P, pos, wts)
        left = atoms_in(p - D, p, P, pos, wts, include_lo=True, include_hi=False)
        Fc = {}

        def Fq(q):
            if q not in Fc:
                Fc[q] = F(q)
            return Fc[q]
        cuts = np.linspace(1e-3, D / 2, 2001)
        res_r = res_l = 0.0
        mar_r = mar_l = np.inf
        for r in cuts:
            B = [(t, cs) for t, cs in right if t <= p + r]
            if B:
                E = [(t, cs) for t, cs in right if t > p + r]
                X = sum(cq * ct * (t - q) ** (-beta) for q, cq in B for t, ct in E)
                A = w * sum(cq * (q - p) ** (-beta) for q, cq in B)
                L = sum(cq * ct * (q - t) ** (-beta) for q, cq in B for t, ct in left)
                Fs = sum(cq * (Fq(q) - c) for q, cq in B)
                res_r = max(res_r, abs(X - (A + L + Fs)) / max(1.0, abs(X)))
                R = sum(ct * (t - p - r) ** (-beta) for t, ct in E)
                mar_r = min(mar_r, R - (w * r ** (-beta) - C1))
            Bl = [(t, cs) for t, cs in left if t >= p - r]
            if Bl:
                El = [(t, cs) for t, cs in left if t < p - r]
                X = sum(cq * ct * (q - t) ** (-beta) for q, cq in Bl for t, ct in El)
                A = w * sum(cq * (p - q) ** (-beta) for q, cq in Bl)
                L = sum(cq * ct * (t - q) ** (-beta) for q, cq in Bl for t, ct in right)
                Fs = sum(cq * (Fq(q) - c) for q, cq in Bl)
                res_l = max(res_l, abs(X - (A + L - Fs)) / max(1.0, abs(X)))
                R = sum(ct * (p - r - t) ** (-beta) for t, ct in El)
                mar_l = min(mar_l, R - (w * r ** (-beta) - C1))
        lhs = w * (2 ** (1 - beta) - 1) / (1 - beta)
        s0 = right[0][0] - p
        worst = np.inf
        for s in np.linspace(s0 * 1.0001, D / 4, 200):
            if s0 * 1.0001 > D / 4:
                break
            mass = sum(cs for t, cs in right if p + s < t <= p + 3 * s)
            far = sum(cs * (s / (t - p)) ** beta for t, cs in right if p + 3 * s < t <= p + D)
            worst = min(worst, C1 * s ** beta + 2 ** (1 - beta) / (1 - beta) * mass + 3 ** beta * far - lhs)
        print(f"  atom p = {p:+.6f} (w = {w:.6f}): C1 = {C1:.5f};  identity residual right {res_r:.1e}, left {res_l:.1e};"
              f"  min[R - (w r^-b - C1)] right {mar_r:.4f}, left {mar_l:.4f};  min averaged margin {worst:.4f}")


if __name__ == "__main__":
    cases = []
    for beta, dl in [(0.3, 0.25), (0.5, -0.1), (0.7, 0.4), (0.8, 0.25)]:
        cases.append((beta,) + theorem_C(beta, dl))
    for beta, dl, t0 in [(0.5, 0.25, 0.37), (0.8, -0.2, -0.61)]:
        P, pos, wts, lab = theorem_C(beta, dl, t0)
        cases.append((beta, P, pos, wts, lab + f", translated by {t0}"))
    for beta in [0.3, 0.7]:
        cases.append((beta,) + three_weights(beta))
    for beta, P, pos, wts, lab in cases:
        run(beta, P, pos, wts, lab)
