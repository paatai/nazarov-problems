"""Three point masses, kernel (t - tau)_+^beta, endpoint zero at t = 1 (evidence + exact check).

With d_j = c_j (1 - tau_j)^beta, sum d_j = 0 and signs (+,-,+), Psi(t) has the sign of
d_1/d_3 - Q(t),  Q(t) = (r_2 - r_3)/(r_1 - r_2),  r_j = ((t - tau_j)/(1 - tau_j))_+^beta.
If Q is not monotone on (tau_1, 1) one gets S^-(phi) = S^-(Psi|(0,1)) = 2 with Psi(1) = 0.
This script scans random triples and then verifies one example on a fine grid (mpmath).
"""
import sys
import numpy as np
import mpmath as mp


def Q(t, tau, beta):
    r = np.clip((t - tau[:, None]) / (1 - tau[:, None]), 0, None) ** beta
    return (r[1] - r[2]) / (r[0] - r[1])


def scan(beta, N, rng):
    t = np.linspace(0, 1, 20001)[1:-1]
    best = None
    for _ in range(N):
        tau = np.sort(rng.uniform(0, 1, 3))
        mask = t > tau[0] + 1e-9
        q = Q(t[mask], tau, beta)
        qmax = np.max(q)
        q1 = q[-1]
        excess = qmax - q1
        if best is None or excess > best[0]:
            best = (excess, tau, qmax, q1, t[mask][np.argmax(q)])
    return best


def verify(beta, tau, ratio):
    """Build phi = d_j/(1-tau_j)^beta at tau_j with d1/d3 = ratio, d2 = -(d1+d3); count sign changes."""
    mp.mp.dps = 30
    d3 = mp.mpf(1); d1 = mp.mpf(ratio); d2 = -(d1 + d3)
    d = [d1, d2, d3]
    tau = [mp.mpf(x) for x in tau]
    c = [d[j] / (1 - tau[j]) ** beta for j in range(3)]

    def Psi(t):
        return sum(c[j] * (t - tau[j]) ** beta for j in range(3) if t > tau[j])
    ts = [mp.mpf(i) / 20000 for i in range(1, 20000)]
    vals = [Psi(t) for t in ts]
    s = [mp.sign(v) for v in vals if v != 0]
    nsc = sum(1 for i in range(1, len(s)) if s[i] != s[i - 1])
    zeros = [float(ts[i]) for i in range(1, len(vals)) if mp.sign(vals[i]) != mp.sign(vals[i - 1])]
    return [float(x) for x in c], nsc, zeros, float(Psi(mp.mpf(1)))


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    for beta in (0.5, 1.5, 1.0):
        ex, tau, qmax, q1, tmax = scan(beta, 4000, rng)
        print(f"beta={beta}: max over triples of [max Q - Q(1-)] = {ex:.4e} at tau={np.round(tau,4).tolist()} "
              f"(Q max {qmax:.5f} at t={tmax:.4f}, Q(1-)={q1:.5f})")
        if ex > 1e-6:
            ratio = 0.5 * (qmax + q1)
            c, nsc, zeros, p1 = verify(beta, tau, ratio)
            print(f"   example: point masses c={np.round(c,5).tolist()} at tau above; "
                  f"S^-(Psi on (0,1)) = {nsc}, sign changes near {np.round(zeros,4).tolist()}, Psi(1) = {p1:.2e}")
