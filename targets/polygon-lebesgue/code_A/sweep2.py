"""Log-grid sweep of I_lambda(alpha) for alpha given by a list of partial quotients (or random digits).
Prints I, I/log^2, and the prediction (2/pi^3)[log^2 lam - (log^+(lam/q_n))^2] (q_n <= lam < q_{n+1}),
which is the main term of the proof (Section 4 of constructor_A.md) without the Y' cut-off."""
import sys
import numpy as np
import mpmath as mp
from ilam import l1_norm

mp.mp.dps = 60
C0 = 2 / np.pi ** 3


def from_cf(a):
    x = mp.mpf(0)
    for ai in reversed(a):
        x = 1 / (ai + x)
    return x


def denominators(a):
    q0, q1 = 1, a[0]
    out = [1, q1]
    for ai in a[1:]:
        q0, q1 = q1, ai * q1 + q0
        out.append(q1)
    return out


def frac_parts(alpha, lam):
    # exact enough: alpha as mp, use splitting into float hi/lo
    a_hi = float(alpha)
    a_lo = float(alpha - mp.mpf(a_hi))
    v = np.arange(lam + 1, dtype=np.float64)
    x = v * a_hi
    x -= np.floor(x)
    x += v * a_lo
    return x - np.floor(x)


if __name__ == "__main__":
    kind = sys.argv[1]
    lam_max = int(float(sys.argv[2]))
    rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 0)
    if kind == "random":
        # Gauss-measure-like random partial quotients: a = floor(1/U) with U uniform (heavy tail like Gauss measure)
        a = [int(1 / rng.random()) for _ in range(60)]
        a = [max(1, x) for x in a]
    elif kind.startswith("const"):
        c = int(kind[5:])
        a = [c] * 60
    elif kind == "liouville":
        # moderate partial quotients, then a huge one at position 9
        a = [1, 2, 1, 3, 1, 2, 1, 1, 2, 5000, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1] + [1] * 40
    else:
        raise SystemExit("kind?")
    alpha = from_cf(a)
    qs = denominators(a)
    print("# kind", kind, "pq", a[:20])
    print("# denominators", [q for q in qs if q < 10 * lam_max][:30])
    lams = np.unique(np.round(np.exp(np.linspace(np.log(200), np.log(lam_max), 40))).astype(int))
    print("#     lam        I        I/log^2   pred/log^2   I-pred")
    for lam in lams:
        I = l1_norm(frac_parts(alpha, lam), 8)
        L = np.log(lam)
        qn = max(q for q in qs if q <= lam)
        pred = C0 * (L ** 2 - max(0.0, np.log(lam / qn)) ** 2)
        print("%9d  %9.4f  %9.5f  %9.5f  %8.4f" % (lam, I, I / L ** 2, pred / L ** 2, I - pred))
        sys.stdout.flush()
