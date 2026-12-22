# Curated by Paata Ivanisvili
# Independent test of Theorem B and Corollary D of constructor_A2.md on a concrete commensurable, non-homogeneous pair:
#   Phi = {x/4, x/8+7/8},  Psi = {y/4, y/16+15/16}   (all ratios are powers of 1/2; strongly separated).
# (D): u1=122, u2=212 (ratio 2^-8), v1=112, v2=121 (ratio 2^-8).
# (a) exact: the stopping set S (first meeting with ratio <= 2^-8), its tilted mass, the merged sum at tau+tau' for q=2;
# (b) floating point: slopes of log C_nu(r) at lambda_* and at generic lambda.
from fractions import Fraction as F
import numpy as np, math
from collections import defaultdict

PHI = [(F(1, 4), F(0), 2), (F(1, 8), F(7, 8), 3)]
PSI = [(F(1, 4), F(0), 2), (F(1, 16), F(15, 16), 4)]


def word(S, w):
    l, t = F(1), F(0)
    for c in w: t += l * S[c][1]; l *= S[c][0]
    return l, t


u1, u2, v1, v2 = (0, 1, 1), (1, 0, 1), (0, 0, 1), (0, 1, 0)
lam = (word(PHI, u1)[1] - word(PHI, u2)[1]) / (word(PSI, v2)[1] - word(PSI, v1)[1])
if lam < 0: v1, v2 = v2, v1; lam = -lam
print("lambda_* =", lam, " ratios", word(PHI, u1)[0], word(PSI, v1)[0])


def root(f, lo, hi):
    for _ in range(200):
        m = (lo + hi) / 2
        if f(m) < 0: lo = m
        else: hi = m
    return hi


def run(p, pp, amax, label):
    q = 2
    tau = root(lambda t: sum(x ** q * float(s[0]) ** -t for x, s in zip(p, PHI)) - 1, -5, 5)
    taup = root(lambda t: sum(x ** q * float(s[0]) ** -t for x, s in zip(pp, PSI)) - 1, -5, 5)
    P = [x ** q * float(s[0]) ** -tau for x, s in zip(p, PHI)]
    Pp = [x ** q * float(s[0]) ** -taup for x, s in zip(pp, PSI)]
    # synchronized enumeration of all pairs up to the first meeting with exponent >= 8, exponent <= amax
    maps = defaultdict(float); mass = 0.0
    st = [((0, F(1), F(0), 1.0, 1.0), (0, F(1), F(0), 1.0, 1.0), True)]
    while st:
        A, B, start = st.pop()
        if A[0] == B[0] and not start and A[0] >= 8:
            mass += A[4] * B[4]; maps[(A[1], A[2] + lam * B[2])] += A[3] * B[3]; continue
        if max(A[0], B[0]) >= amax: continue
        adv = lambda X, S, pr, Pr, c: (X[0] + S[c][2], X[1] * S[c][0], X[2] + X[1] * S[c][1], X[3] * pr[c], X[4] * Pr[c])
        if A[0] == B[0]:
            for c in (0, 1):
                for d in (0, 1): st.append((adv(A, PHI, p, P, c), adv(B, PSI, pp, Pp, d), False))
        elif A[0] < B[0]:
            for c in (0, 1): st.append((adv(A, PHI, p, P, c), B, False))
        else:
            for d in (0, 1): st.append((A, adv(B, PSI, pp, Pp, d), False))
    tot = lambda T: sum(w ** q * float(h[0]) ** -T for h, w in maps.items())
    T = root(lambda t: tot(t) - 1, 0, 3)
    print(f"{label}: D(mu)+D(mu') = {tau+taup:.5f}; tilted mass of S up to 2^-{amax}: {mass:.5f}; merged sum at tau+tau': {tot(tau+taup):.5f}; certified bound T = {T:.5f}  drop: {T < tau + taup}")
    return tau + taup


s = root(lambda t: 1 - 4.0 ** -t - 8.0 ** -t, .1, 1); sp = root(lambda t: 1 - 4.0 ** -t - 16.0 ** -t, .1, 1)
nat = ([4.0 ** -s, 8.0 ** -s], [4.0 ** -sp, 16.0 ** -sp])
run(nat[0], nat[1], 26, "natural weights ")
run([.5, .5], [.5, .5], 26, "weights 1/2, 1/2")
run([.8, .2], [.3, .7], 26, "weights .8/.2, .3/.7")


def tail_dp(p, pp, label, q=2):
    """dynamic programming on the exponents only: tilted mass of S beyond level amax, against the gain G"""
    tau = root(lambda t: sum(x ** q * float(s_[0]) ** -t for x, s_ in zip(p, PHI)) - 1, -5, 5)
    taup = root(lambda t: sum(x ** q * float(s_[0]) ** -t for x, s_ in zip(pp, PSI)) - 1, -5, 5)
    P = [x ** q * float(s_[0]) ** -tau for x, s_ in zip(p, PHI)]; Pp = [x ** q * float(s_[0]) ** -taup for x, s_ in zip(pp, PSI)]
    w = [p[0] * p[1] ** 2 * pp[0] ** 2 * pp[1]] * 2
    G = ((w[0] + w[1]) ** q - w[0] ** q - w[1] ** q) * float(F(1, 256)) ** -(tau + taup)
    st = {(0, 0, True): 1.0}; done = 0.0; res = []
    for amax in (26, 50, 100, 200, 300):
        frontier = {}
        while st:
            ns = defaultdict(float)
            for (a, b, start), m in st.items():
                if a == b and not start and a >= 8: done += m; continue
                if max(a, b) >= amax: frontier[(a, b, start)] = frontier.get((a, b, start), 0) + m; continue
                if a == b:
                    for c in (0, 1):
                        for d in (0, 1): ns[(a + PHI[c][2], b + PSI[d][2], False)] += m * P[c] * Pp[d]
                elif a < b:
                    for c in (0, 1): ns[(a + PHI[c][2], b, False)] += m * P[c]
                else:
                    for d in (0, 1): ns[(a, b + PSI[d][2], False)] += m * Pp[d]
            st = ns
        res.append((amax, 1 - done)); st = frontier
    print(f"{label}: gain G = {G:.3e}; tilted mass of S beyond 2^-a: " + ", ".join(f"a={a}: {t:.2e}" for a, t in res) + f"; tail < G at some level: {any(t < G for _, t in res)}")


tail_dp(nat[0], nat[1], "natural weights ")
tail_dp([.5, .5], [.5, .5], "weights 1/2, 1/2")
tail_dp([.8, .2], [.3, .7], "weights .8/.2, .3/.7")
tail_dp([.02, .98], [.98, .02], "weights .02/.98, .98/.02")


def atoms(S, p, N):
    x, a, w = np.zeros(1), np.zeros(1, int), np.ones(1); X, W = [], []
    while x.size:
        l = 2.0 ** -a
        nx = np.concatenate([x + l * float(t) for _, t, _ in S]); na = np.concatenate([a + e for *_, e in S]); nw = np.concatenate([w * q for q in p])
        d = na >= N; X.append(nx[d]); W.append(nw[d]); x, a, w = nx[~d], na[~d], nw[~d]
    return np.concatenate(X), np.concatenate(W)


N = 26
X, W = atoms(PHI, nat[0], N); Y, V = atoms(PSI, nat[1], N)
for t in (float(lam), 1.0, float(lam) * math.sqrt(2), 1.2345):
    z = (X[:, None] + t * Y[None, :]).ravel(); w = (W[:, None] * V[None, :]).ravel(); o = np.argsort(z); z, w = z[o], w[o]
    cum = np.concatenate([[0], np.cumsum(w)]); out = []
    ks = range(2, 23, 2)
    for k in ks:
        r = 2.0 ** -k * 1.0000001
        out.append(math.log(np.dot(w, cum[np.searchsorted(z, z + r, 'right')] - cum[np.searchsorted(z, z - r, 'left')]), 2))
    print(f" lambda={t:.4f}: slopes over 2^8: " + " ".join(f"{(out[i]-out[i+4])/8:.3f}" for i in range(len(out) - 4)))
