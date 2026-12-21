"""Hostile audit A, target bang-degree: window lemma, Lemma 4.7 (evidence only, not a proof).

Claim: if A(j)/j -> infinity, q > 0, c in (0,1], then for every non-decreasing A' with M'_j >= c q^j M_j (j >= 1)
and all integers N > L >= 0,
    S_{A'}(L,N) <= S_A(L,N)/q + R(L,N),
    R(L,N) = q^{-1}[ (N + w(A(N)) + l + v(A(N)))/A(N) + (l + w(alpha) + v(alpha))/alpha + L/alpha ],
with v(t) = #{j: A(j) <= t}, w(t) = sum_{i <= v(t)} log(t/A(i)), l = log(1/c), alpha = A'(L+1)/q.

Test families of A' (only A' on (L, N] matters for S_{A'}; A'(i) = a' := A'(L+1) for i <= L maximizes the slack):
  * greedy: A'(i) = a' (i <= L+1), then A'(j) = max(A'(j-1), smallest value keeping M'_j >= c q^j M_j); scan a'.
  * random: A'(j) = max(A'(j-1), q A(j) u_j), u_j log-uniform in [1/4, 4], raised where needed to stay admissible.
Reports: violations of the inequality (must be 0), and sup_{A', N} [S_{A'} - S_A/q] as L grows (should tend to 0 when
A(j)/j -> infinity, and stay of order 1 for A(j) = j, cf. the Remark after Lemma 4.7).
"""
import math
import sys

import numpy as np

rng = np.random.default_rng(4707)
out = []


def p(s=""):
    print(s)
    out.append(s)
    sys.stdout.flush()


class Base:
    def __init__(self, A_fun, J):
        self.J = J
        j = np.arange(1, J + 1, dtype=np.float64)
        self.A = A_fun(j)  # A[k] = A(k+1)
        if np.any(np.diff(self.A) < 0):
            raise ValueError("A must be non-decreasing")
        self.logA = np.log(self.A)
        self.cumlogA = np.concatenate([[0.0], np.cumsum(self.logA)])  # log M_n
        self.cuminvA = np.concatenate([[0.0], np.cumsum(1.0 / self.A)])

    def nu(self, t):
        return np.searchsorted(self.A, t, side="right")

    def omega(self, t):
        n = self.nu(t)
        if np.any(n >= self.J):
            raise ValueError("J too small")
        return n * np.log(t) - self.cumlogA[n]

    def S(self, L, Ns):
        return self.cuminvA[Ns] - self.cuminvA[L]


def R_LN(B, q, c, L, Ns, alpha):
    l = math.log(1 / c)
    AN = B.A[Ns - 1]
    t1 = (Ns + B.omega(AN) + l + B.nu(AN)) / AN
    t2 = (l + B.omega(alpha) + B.nu(alpha)) / alpha + L / alpha
    return (t1 + t2) / q


def run_family(B, q, c, L, Nmax, Aprime_window):
    """Aprime_window: array of A'(j) for j = L+1..Nmax (non-decreasing); returns (violations, max defect)."""
    Ns = np.arange(L + 1, Nmax + 1)
    SAp = np.cumsum(1.0 / Aprime_window)
    SA = B.S(L, Ns)
    alpha = Aprime_window[0] / q
    R = R_LN(B, q, c, L, Ns, alpha)
    defect = SAp - SA / q
    viol = int(np.sum(defect > R + 1e-12))
    return viol, float(defect.max())


def greedy_window(B, q, c, L, Nmax, aprime):
    logc = math.log(c)
    js = np.arange(L + 1, Nmax + 1)
    cj = logc + js * math.log(q) + B.cumlogA[js]  # log(c q^j M_j)
    b = np.empty(len(js))
    P = (L + 1) * math.log(aprime)
    if P < cj[0] - 1e-12:
        return None
    b[0] = aprime
    for k in range(1, len(js)):
        need = math.exp(min(cj[k] - P, 700.0))
        b[k] = max(b[k - 1], need)
        P += math.log(b[k])
    return b


def random_window(B, q, c, L, Nmax, aprime):
    logc = math.log(c)
    js = np.arange(L + 1, Nmax + 1)
    cj = logc + js * math.log(q) + B.cumlogA[js]
    u = np.exp(rng.uniform(math.log(0.25), math.log(4.0), len(js)))
    b = np.empty(len(js))
    P = (L + 1) * math.log(aprime)
    if P < cj[0] - 1e-12:
        return None
    b[0] = aprime
    for k in range(1, len(js)):
        cand = max(b[k - 1], q * B.A[js[k] - 1] * u[k])
        need = math.exp(min(cj[k] - P, 700.0))
        b[k] = max(cand, need)
        P += math.log(b[k])
    return b


def scan(name, A_fun, q, c, Ls, mult=40, n_aprime=120, n_random=40):
    Jmax = int(max(Ls) * mult * 4) + 10
    B = Base(A_fun, Jmax)
    p(f"-- A = {name}, q = {q}, c = {c} --")
    for L in Ls:
        Nmax = int(L * mult) + 5
        amin = math.exp((math.log(c) + (L + 1) * math.log(q) + B.cumlogA[L + 1]) / (L + 1))
        amax = q * B.A[Nmax - 1] * 2
        viol_tot, best, best_a = 0, -1e9, None
        for a in np.exp(np.linspace(math.log(amin), math.log(amax), n_aprime)):
            b = greedy_window(B, q, c, L, Nmax, a)
            if b is None:
                continue
            v, dmax = run_family(B, q, c, L, Nmax, b)
            viol_tot += v
            if dmax > best:
                best, best_a = dmax, a
        rbest = -1e9
        for _ in range(n_random):
            a = math.exp(rng.uniform(math.log(amin), math.log(amax)))
            b = random_window(B, q, c, L, Nmax, a)
            if b is None:
                continue
            v, dmax = run_family(B, q, c, L, Nmax, b)
            viol_tot += v
            rbest = max(rbest, dmax)
        Ns = np.arange(L + 1, Nmax + 1)
        Rmin = float(np.max(R_LN(B, q, c, L, Ns, best_a / q))) if best_a else float("nan")
        p(f"L={L:6d}: violations={viol_tot}; sup defect (greedy family)={best:9.5f} at a'/(q A(L+1))="
          f"{best_a / (q * B.A[L]):7.4f}; sup defect (random)={rbest:9.5f}; max_N R(L,N) at that a' = {Rmin:9.4f}")


if __name__ == "__main__":
    E = math.e
    Ls = [10, 30, 100, 300, 1000, 3000]
    scan("j log(j+e)", lambda j: j * np.log(j + E), 1.5, 1.0, Ls)
    scan("j log(j+e)", lambda j: j * np.log(j + E), 1.2, 0.05, Ls)
    scan("j log^2(j+e)", lambda j: j * np.log(j + E) ** 2, 1.5, 0.3, Ls)
    scan("j^1.5", lambda j: j ** 1.5, 2.0, 0.3, Ls)
    p("Control (Remark after Lemma 4.7): A(j) = j, where A(j)/j does not tend to infinity")
    scan("j", lambda j: j * 1.0, 1.5, 1.0, Ls[:5])
    with open(__file__.replace(".py", "_out.txt"), "w") as fh:
        fh.write("\n".join(out) + "\n")
