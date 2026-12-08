"""Audit B, test 1: Prop 1 (gradient formula), Prop 2 (conjugacy), Prop 2' (potential in w), visual-metric factor,
Lemma 4.1 (critical <=> c on gamma_w; |R'| = h0#(w) e^{2tau}), Key Lemma 4.2. Evidence only."""
import numpy as np
from alib import *

rng = np.random.default_rng(20261207)


def h_map(z, al):
    """relaxed Newton map z - N p/p' for chart roots al."""
    N = len(al)
    p = np.poly(al)
    if not np.isfinite(abs(z)):
        return np.sum(al) / N
    v, dv = np.polyval(p, z), np.polyval(np.polyder(p), z)
    return z - N * v / dv if dv != 0 else np.inf


def arc_dir(x, y):
    """unit initial tangent of the shorter great-circle arc x -> y."""
    v = y - x * (x @ y)
    return v / np.linalg.norm(v)


# --- Prop 1
worst = 0.0
for N in (3, 4, 5, 7):
    for _ in range(300):
        A = unif_sphere(rng, N)
        al = np.array([isig(a) for a in A])
        x = unif_sphere(rng, 1)[0]
        z = isig(x)
        hz = h_map(z, al)
        y = sig(hz)
        d = np.arccos(np.clip(x @ y, -1, 1))
        pred = (N / 2) / np.tan(d / 2) * arc_dir(x, y)
        act = X_field(x, A)
        worst = max(worst, np.linalg.norm(pred - act) / np.linalg.norm(act))
print("Prop 1: max relative error of X = (N/2)cot(d/2) e(x->h(x)) over N=3,4,5,7 (1200 trials): %.2e" % worst)

# --- Prop 2: h o phi = phi o h0 ;  Prop 2': U(phi(w)) - [log|w^3-1| - 1.5 log Q_c(w)] constant
worst2, worst3, worst4 = 0.0, 0.0, 0.0
for _ in range(500):
    A = unif_sphere(rng, 3)
    al = np.array([isig(a) for a in A])
    M = mob_matrix(al, ZW)
    X = hyperboloid_from_M(M)
    xb = ball_from_X(X)
    vals = []
    for _ in range(20):
        w = complex(*rng.standard_normal(2)) * np.exp(rng.standard_normal())
        lhs = sig(h_map(mob(M, w), al))
        rhs_ = sig(mob(M, 1 / w ** 2))
        worst2 = max(worst2, np.linalg.norm(lhs - rhs_))
        x = sig(mob(M, w))
        U = np.sum(np.log(np.linalg.norm(x - A, axis=1)))
        n = np.array([1 + abs(w) ** 2, 2 * w.real, 2 * w.imag, abs(w) ** 2 - 1])
        Qc = X[0] * n[0] - X[1:] @ n[1:]
        vals.append(U - (np.log(abs(w ** 3 - 1)) - 1.5 * np.log(Qc)))
        # spherical derivative of phi at w vs (1-|c|^2)/|P-c|^2
        h = 1e-7
        Mp = 1.0 / (M[1, 0] * w + M[1, 1]) ** 2
        sd = abs(Mp) * (1 + abs(w) ** 2) / (1 + abs(mob(M, w)) ** 2)
        P = sig(w)
        lam = (1 - xb @ xb) / np.linalg.norm(P - xb) ** 2
        worst4 = max(worst4, abs(sd / lam - 1))
    worst3 = max(worst3, np.ptp(vals))
print("Prop 2: max chordal |h(phi(w)) - phi(1/w^2)| over 500 configs x 20 points: %.2e" % worst2)
print("Prop 2': max spread of U(phi(w)) - [log|w^3-1| - 1.5 log Q_c(w)] within a config: %.2e" % worst3)
print("visual metric: max |phi^#(w) / ((1-|c|^2)/|P-c|^2) - 1|: %.2e" % worst4)

# --- Lemma 4.1 and Key Lemma 4.2
def gamma_point(w, tau):
    P = sig(w); Q = sig(1 / w ** 2)
    p = np.concatenate([[1.0], P]); q = np.concatenate([[1.0], Q])
    ip = -p[0] * q[0] + p[1:] @ q[1:]
    Xh = (np.exp(-tau) * p + np.exp(tau) * q) / np.sqrt(-2 * ip)
    return Xh


def h0sharp(w):
    r = abs(w)
    return 2 * r * (1 + r * r) / (1 + r ** 4)


mism, worstR, worstcrit, ndeg = 0, 0.0, 0.0, 0
for _ in range(3000):
    w = complex(*rng.uniform(-3, 3, 2))
    if min(abs(w - ZW)) < 1e-2 or abs(w) < 1e-3:
        continue
    tau_s = -0.5 * np.log(h0sharp(w))
    for tau in (tau_s, tau_s + rng.normal()):
        Xh = gamma_point(w, tau)
        xb = ball_from_X(Xh)
        A, M = config_from_ball(xb)
        x = sig(mob(M, w))
        gnorm = np.linalg.norm(grad_U(x, A))
        worstcrit = max(worstcrit, gnorm)
        al = np.array([isig(a) for a in A])
        p = np.poly(al); P = np.polyder(p); Qd = np.polysub(3 * p, np.polymul([1, 0], P))
        z = mob(M, w)
        a_, b_ = np.polyval(P, z), np.polyval(Qd, z)
        Rp = (np.polyval(np.polyder(P), z) * b_ - a_ * np.polyval(np.polyder(Qd), z)) / b_ ** 2
        worstR = max(worstR, abs(abs(Rp) / (h0sharp(w) * np.exp(2 * tau)) - 1))
    xb = ball_from_X(gamma_point(w, tau_s))
    pred = (abs(w) < 1) and (0 < np.angle(w) < np.pi / 3)
    if in_Ch0(xb) != pred:
        mism += 1
    ndeg += 1
print("Lemma 4.1(a): max |grad U| at phi(w) for c on gamma_w: %.2e" % worstcrit)
print("Lemma 4.1(b): max relative error of |R'| = h0#(w) e^{2tau}: %.2e" % worstR)
print("Key Lemma 4.2: %d random w, mismatches of [c*(w) in Ch0] vs [w in S_0^in]: %d" % (ndeg, mism))

# --- converse of Lemma 4.1(a): every critical point w of a random c satisfies h0(w) = J_c(w)
worstJ = 0.0
for _ in range(300):
    A = unif_sphere(rng, 3)
    al = np.array([isig(a) for a in A])
    M = mob_matrix(al, ZW)
    for x, rp in crit_points(A, rng):
        z = isig(x)
        w = mob(np.linalg.inv(M), z)
        # J_c(w) = phi^{-1}(antipode(phi(w)))
        Jw = mob(np.linalg.inv(M), isig(-x))
        worstJ = max(worstJ, np.linalg.norm(sig(1 / w ** 2) - sig(Jw)))
print("Lemma 4.1(a) converse: max chordal |h0(w) - J_c(w)| at computed critical points (300 configs): %.2e" % worstJ)
