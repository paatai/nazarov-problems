"""Numerical check of Lemma N.5' (battery at the ground).

Pair member 1 is stuck at the wall a (eta_1 = 0), eta_2 = 1, nodes 3..N harmonic,
the exterior (atoms outside [a,b]) is grounded.  Optionally particle N is also
stuck at b (eta_N = 0).  Claim: 1 = eta_2 > eta_3 > ... > eta_{N'} > 0, where N'
is the last free node.
"""
import numpy as np

rng = np.random.default_rng(20261211)


def psi(z, beta):
    return beta * np.abs(z) ** (-1.0 - beta)


def trial(beta, N, stuck_right):
    a, b = 0.0, 1.0
    q = np.sort(rng.uniform(a, b, N - 1))
    while np.min(np.diff(q)) < 1e-6 or q[0] <= a + 1e-6 or q[-1] >= b - 1e-6:
        q = np.sort(rng.uniform(a, b, N - 1))
    q = np.concatenate([[a], q])
    if stuck_right:
        q[-1] = b
    c = 10.0 ** rng.uniform(-2.5, 2.5, N)
    nl, nr = rng.integers(0, 6), rng.integers(0, 6)
    if nl + nr == 0:
        nl = 1
    xs = np.concatenate([a - 10.0 ** rng.uniform(-4, 1, nl), b + 10.0 ** rng.uniform(-4, 1, nr)])
    ms = 10.0 ** rng.uniform(-3, 2, xs.size)
    w = np.array([np.sum(ms * psi(qs - xs, beta)) for qs in q])
    fixed = {0: 0.0, 1: 1.0}
    if stuck_right:
        fixed[N - 1] = 0.0
    free = [s for s in range(N) if s not in fixed]
    if not free:
        return None
    idx = {s: k for k, s in enumerate(free)}
    A = np.zeros((len(free), len(free)))
    rhs = np.zeros(len(free))
    for s in free:
        i = idx[s]
        A[i, i] += c[s] * w[s]
        for l in range(N):
            if l == s:
                continue
            C = c[s] * c[l] * psi(q[s] - q[l], beta)
            A[i, i] += C
            if l in fixed:
                rhs[i] += C * fixed[l]
            else:
                A[i, idx[l]] -= C
    eta = np.linalg.solve(A, rhs)
    chain = np.concatenate([[1.0], eta, [0.0]])
    return np.min(-np.diff(chain))


def main():
    lines = []
    worst = np.inf
    count = 0
    for beta in (0.2, 0.5, 0.8, 0.95):
        for stuck_right in (False, True):
            wb = np.inf
            for _ in range(1500):
                N = int(rng.integers(3, 40))
                m = trial(beta, N, stuck_right)
                if m is None:
                    continue
                count += 1
                wb = min(wb, m)
            worst = min(worst, wb)
            lines.append(f"beta={beta} stuck_right={stuck_right}: min consecutive decrease {wb:.3e}")
    lines.append(f"trials={count} overall min decrease={worst:.3e} (positive = N.5' holds)")
    out = "\n".join(lines)
    print(out)
    with open(__file__.replace(".py", ".txt"), "w") as f:
        f.write(out + "\n")


if __name__ == "__main__":
    main()
