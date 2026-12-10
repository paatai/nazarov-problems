"""Search for a ROBUST n = 5 counting example (evidence only), then verify a smoothed version exactly.

Three point masses at tau_1<tau_2<tau_3 with signs (+,-,+), kernel (t-tau)_+^{1/2}, Psi(1) = 0.
Psi has the sign of d1/d3 - Q(t) (see q_monotone.py).  We maximise the relative non-monotonicity
    rel = (max_{t<1} Q - Q(1-)) / Q(1-)
over a grid of triples, choose d1/d3 in the middle of the window, and then replace each point mass
by a uniform density of width w; c_3 is re-solved so that Psi(1) = 0 and sign changes are counted
in 50-digit arithmetic.
"""
import itertools
import numpy as np
import mpmath as mp


def Qcurve(tau, beta, t):
    r = np.clip((t - tau[:, None]) / (1 - tau[:, None]), 0, None) ** beta
    return (r[1] - r[2]) / (r[0] - r[1])


def best_triple(beta=0.5):
    t = np.linspace(0, 1, 200001)[1:-1]
    best = None
    grid1 = np.linspace(0.02, 0.6, 30)
    grid3 = np.linspace(0.5, 0.995, 34)
    for t1, t2, t3 in itertools.product(grid1, grid1, grid3):
        if not (t1 + 0.02 < t2 < t3 - 0.02):
            continue
        tau = np.array([t1, t2, t3])
        mask = t > t1 + 1e-12
        q = Qcurve(tau, beta, t[mask])
        q1 = q[-1]
        qmax = q.max()
        if not (q1 > 1e-3 and qmax < 1e6):
            continue
        rel = (qmax - q1) / qmax
        if best is None or rel > best[0]:
            best = (rel, tau, qmax, q1, t[mask][q.argmax()])
    return best


def verify(tau, ratio, w, beta=mp.mpf(1) / 2):
    mp.mp.dps = 50
    tau = [mp.mpf(x) for x in tau]
    w = mp.mpf(w)
    d1, d3 = mp.mpf(ratio), mp.mpf(1)
    d2 = -(d1 + d3)
    c = [d1 / (1 - tau[0]) ** beta, d2 / (1 - tau[1]) ** beta, d3 / (1 - tau[2]) ** beta]
    pos = lambda x: x if x > 0 else mp.mpf(0)
    G = lambda t, a, b: pos(t - a) ** (beta + 1) - pos(t - b) ** (beta + 1)
    A = sum(c[j] / w * G(mp.mpf(1), tau[j], tau[j] + w) for j in range(2))
    c[2] = -A / (G(mp.mpf(1), tau[2], tau[2] + w) / w)
    P = lambda t: sum(c[j] / w * G(t, tau[j], tau[j] + w) for j in range(3))
    N = 40000
    ts = [mp.mpf(i) / N for i in range(1, N)]
    vals = [P(t) for t in ts]
    s = [(ts[i], mp.sign(v)) for i, v in enumerate(vals) if v != 0]
    ch = [(s[i - 1][0], s[i][0]) for i in range(1, len(s)) if s[i][1] != s[i - 1][1]]
    roots = [mp.findroot(P, ab, solver="bisect") for ab in ch]
    return c, roots, P(mp.mpf(1)), min(vals), max(vals)


if __name__ == "__main__":
    rel, tau, qmax, q1, tq = best_triple()
    print(f"best triple tau = {tau.tolist()}  rel. non-monotonicity = {rel:.4f}  (Q max {qmax:.6f} at t={tq:.5f}, Q(1-) = {q1:.6f})")
    ratio = 0.5 * (qmax + q1)
    print(f"d1/d3 = {ratio:.8f}")
    for w in ["0", "1e-3", "1e-2"]:
        if w == "0":
            continue
        c, roots, p1, vmin, vmax = verify(tau, ratio, w)
        print(f"w={w}: phi = c_j/w on [tau_j, tau_j+w), c = {[mp.nstr(x, 10) for x in c]}; "
              f"S^-(Psi|(0,1)) = {len(roots)}; sign changes at {[mp.nstr(r, 8) for r in roots]}; Psi(1) = {mp.nstr(p1, 3)}; "
              f"range of Gamma(5/2)Psi: [{mp.nstr(vmin, 4)}, {mp.nstr(vmax, 4)}]")
