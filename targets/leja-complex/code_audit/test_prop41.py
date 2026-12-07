"""Replay of the proof of Prop 4.1(a),(b) step by step on random and adversarial circle configurations,
checking every intermediate inequality; plus a sanity check of the real Key Lemma constant of [AN].
Evidence only.  Single-threaded."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from core import log_I_dp

rng = np.random.default_rng(7)
lam = 0.24565978
kappa = lambda tau: 9 / 8 + 2 / lam * np.log(1 / tau)


def cayley(y, c, r, p):
    w = (y - c) / (p - c)
    t = 1j * (1 + w) / (1 - w)
    return t.real


def choose_pole(th, eta, r, Delta):
    """Step 1 of the proof: p in J (half-width eta around the antipode of y_0) at angular distance >= beta
    from all y_i.  th = angles of y_0..y_q.  Returns angle of p, beta, N."""
    a0 = th[0] + np.pi
    N = 4 * eta * r / Delta + 2
    beta = eta / (2 * N)
    # scan J finely; pick the point maximising the min angular distance
    grid = a0 + np.linspace(-eta, eta, 20001)
    dist = np.min(np.abs(np.angle(np.exp(1j * (grid[:, None] - th[None, :])))), axis=1)
    k = int(np.argmax(dist))
    return grid[k], beta, N, dist[k]


def replay(th, r, tau, check_b=True):
    q = len(th) - 1
    y = r * np.exp(1j * th)
    sep = [abs(y[i] - y[j]) for i in range(q) for j in range(i + 1, q)]
    Delta = min(sep) if sep else None
    if q < 2:
        return None
    D = np.max(np.abs(y[1:] - y[0]))
    k = kappa(tau)
    lI = log_I_dp(y, tau)
    out = {}
    eta = 0.5 if q <= 9 else q ** -0.5
    ap, beta, N, mind = choose_pole(th, eta, r, Delta)
    p = r * np.exp(1j * ap)
    rho = np.min(np.abs(y - p))
    out["step1_rho_ok"] = rho >= r * eta / (np.pi * N) * (1 - 1e-9)
    out["step1_angdist_ok"] = mind >= beta * (1 - 1e-9)
    t = cayley(y, 0, r, p)
    lt = log_I_dp(t + 0j, tau)
    out["step2_ok"] = lI <= lt - (q - 1) * np.log(np.cos(eta / 2)) + 1e-9
    d = np.abs(t[1:] - t[0])
    B = None
    # (2.2) normalisation: |B| for the Cayley map with w=(z-c)/(p-c): phi(z) = -i + 2i/(1-w) = A + B/(z-p), B = -2i(p-c)
    Bm = 2 * r
    Dpp = Bm / (rho * np.cos(eta / 2))
    Dlp = Bm * Delta / (4 * r * r)
    out["step3_upper_ok"] = np.all(d <= Dpp * (1 + 1e-9))
    out["step3_lower_ok"] = np.all(d[:-1] >= Dlp * (1 - 1e-9))
    # real Key Lemma on t with the actual hypotheses' D, Delta
    Dt, Dlt = d.max(), d[:-1].min()
    out["KL_R_ok"] = lt <= np.log(2 / tau ** 2) + k * np.log(Dt / Dlt) + 1e-9
    bound_a = np.log(2.6 / tau ** 2) + k * np.log(50 * np.pi * r * r / Delta ** 2)
    bound_b = np.log(2.6 / tau ** 2) + k * np.log(17 * np.pi * D * D / Delta ** 2)
    out["final_a_ok"] = lI <= bound_a
    out["final_b_ok"] = lI <= bound_b
    out["slack_a"] = bound_a - lI
    out["slack_b"] = bound_b - lI
    # (b) first case: antipodal pole when D <= sqrt(3) r
    if check_b and D <= np.sqrt(3) * r:
        pa = -y[0]
        t2 = cayley(y, 0, r, pa)
        d2 = np.abs(t2[1:] - t2[0])
        out["b_ratio_ok"] = d2.max() / d2[:-1].min() <= 2 * D / Delta * (1 + 1e-9)
    return out


def sample(kind, q):
    if kind == "uniform":
        th = np.sort(rng.uniform(-np.pi, np.pi, q + 1))
        rng.shuffle(th)
    elif kind == "anticluster":
        # y_0 at 0, many points packed as densely as allowed near the antipode, y_q right at the antipode
        th0 = 0.0
        s = rng.uniform(0.01, 0.2)
        pts = np.pi + s * (np.arange(q - 1) - (q - 2) / 2)
        rng.shuffle(pts)
        th = np.concatenate([[th0], pts, [np.pi + rng.uniform(-s / 2, s / 2)]])
    elif kind == "lattice":
        M = int(rng.integers(q + 1, 4 * q + 2))
        idx = rng.choice(M, size=q + 1, replace=False)
        th = 2 * np.pi * idx / M + rng.normal(scale=1e-3)
    else:  # near-AN-extremal: geometric approach to y_0 on both sides
        L = 1 + 1 / rng.uniform(0.3, 1)
        x = np.array([0.0] + [(-L) ** (j - 1) for j in range(1, q + 1)])
        x = x / np.max(np.abs(x)) * rng.uniform(0.2, 3)
        th = 2 * np.arctan(x)  # inverse Cayley image of real points: angles relative to y_0 at theta=0
    return th


fails = {}
minslack_a, minslack_b = np.inf, np.inf
ntest = 0
for kind in ["uniform", "anticluster", "lattice", "anextremal"]:
    for trial in range(250):
        q = int(rng.integers(2, 40))
        tau = float(rng.choice([1.0, 0.8, 0.5]))
        th = sample(kind, q)
        if len(set(np.round(np.angle(np.exp(1j * th)), 12))) < len(th):
            continue
        r = float(rng.uniform(0.3, 3))
        out = replay(th, r, tau)
        if out is None:
            continue
        ntest += 1
        for key, v in out.items():
            if key.startswith("slack"):
                continue
            if not v:
                fails[(kind, key)] = fails.get((kind, key), 0) + 1
        minslack_a = min(minslack_a, out["slack_a"])
        minslack_b = min(minslack_b, out["slack_b"])
print("Prop 4.1 replay: %d configurations; failures of intermediate steps: %s" % (ntest, fails if fails else "none"))
print("min slack log(bound_a) - log I = %.3f ; min slack log(bound_b) - log I = %.3f" % (minslack_a, minslack_b))

# real Key Lemma of [AN], adversarial real configurations
worst = -np.inf
for trial in range(3000):
    q = int(rng.integers(1, 60))
    tau = float(rng.choice([1.0, 0.9, 0.5, 0.2]))
    if trial % 3 == 0:
        L = 1 + 1 / tau
        x = np.array([0.0] + [(-L) ** (j - 1) for j in range(1, q + 1)])
    elif trial % 3 == 1:
        x = np.concatenate([[0.0], rng.choice([-1, 1], q) * np.exp(rng.uniform(0, 5, q))])
    else:
        x = np.concatenate([[0.0], rng.normal(size=q)])
    if q >= 2:
        d = np.abs(x[1:])
        D, Dl = d.max(), d[:-1].min()
    else:
        D = Dl = abs(x[1])
    if len(np.unique(x)) < len(x):
        continue
    v = log_I_dp(x + 0j, tau) - (np.log(2 / tau ** 2) + kappa(tau) * np.log(D / Dl))
    worst = max(worst, v)
print("real Key Lemma [AN]: max[log I - log((2/tau^2)(D/Delta)^kappa)] = %.3f (must be <= 0)" % worst)

# q = 1 edge case of Prop 4.1 as literally stated (Delta unconstrained when q = 1)
for tau in (1.0, 0.5):
    k = kappa(tau)
    r, D, Delta = 1.0, 0.5, 30.0
    print("q=1, tau=%.1f, r=1, D=0.5, Delta=30: I=1/tau=%.2f vs bound(a)=%.3g, bound(b)=%.3g"
          % (tau, 1 / tau, 2.6 / tau ** 2 * (50 * np.pi * r * r / Delta ** 2) ** k, 2.6 / tau ** 2 * (17 * np.pi * D * D / Delta ** 2) ** k))
