"""Paper audit 2: numerical spot checks B (Swiss cheese, Bernstein-Walsh, constants, Prop 7.1(b)).
Evidence only.  Run single-threaded:  OMP_NUM_THREADS=1 python3 checks_b.py
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import math
from fractions import Fraction as Fr
import numpy as np

rng = np.random.default_rng(7)
PI, E = math.pi, math.e


# ---------------------------------------------------------------- Swiss cheese on a grid
def swiss(N1, M, Q, L, rhoQ):
    """Grid model with unit u = d_{L+1}; returns dict of boolean arrays on Z/(N1 Q^L) Z."""
    G = N1 * Q ** L
    assert M <= N1, "Definition 5.1 requires M d_1 <= 1"
    x = np.arange(G)
    d = {j: Q ** (L + 1 - j) for j in range(1, L + 2)}  # d_j in units
    lo = (Q - rhoQ) // 2
    assert (Q - rhoQ) % 2 == 0
    P = {}
    for j in range(1, L + 1):
        cell = (x // d[j + 1]) % Q  # index of the d_{j+1}-cell inside the d_j-cell
        P[j] = ~((cell >= lo) & (cell < lo + rhoQ))
    I = x < M * d[1]
    W = {0: I.copy()}
    for j in range(1, L + 1):
        W[j] = W[j - 1] & P[j]
    Pgt = {L: np.ones(G, bool)}
    for j in range(L - 1, -1, -1):
        Pgt[j] = Pgt[j + 1] & P[j + 1]
    Esc = W[L].copy()
    return dict(G=G, d=d, P=P, I=I, W=W, Pgt=Pgt, E=Esc, x=x)


def shift_inter(Eb, t, n):
    out = Eb.copy()
    for k in range(1, n + 1):
        out &= np.roll(Eb, -k * t)  # x + k t in E
    return out


print("== Lemma 5.4 (lattice shifts): mu(E_t) >= 0.572 mu for t in d_{j+1}Z, 0 < t <= d_j/(4n)")
for (N1, M, Q, L, rhoQ) in [(8, 4, 36, 2, 4), (6, 3, 20, 2, 2), (10, 5, 18, 2, 2), (3, 3, 18, 3, 2)]:
    S = swiss(N1, M, Q, L, rhoQ)
    rho = rhoQ / Q
    mu = S["E"].mean()
    d1 = S["d"][1] / S["G"]
    assert rho <= 1 / 9 + 1e-12 and Q >= 16 and d1 < mu / 2, (rho, Q, d1, mu)
    assert abs(mu - M * d1 * (1 - rho) ** L) < 1e-12
    worst = 1.0
    for n in [1, 2, 3, 5, 8]:
        for j in range(1, L + 1):
            step = S["d"][j + 1]
            tmax = S["d"][j] / (4 * n)
            t = step
            while t <= tmax:
                r = shift_inter(S["E"], t, n).mean() / mu
                worst = min(worst, r)
                t += step
    print(f"   N1={N1} M={M} Q={Q} L={L} rho={rho:.4f}: min mu(E_t)/mu = {worst:.4f}")
    assert worst >= 0.572

print("== Prop 5.3 (obstruction): rho = 1/(n+1), t* = d_L/(n+1): intersection empty")
for (n, s, L, N1, M) in [(3, 1, 2, 4, 2), (5, 1, 2, 3, 2), (4, 2, 2, 2, 1)]:
    Q = 4 * (n + 1) * s
    S = swiss(N1, M, Q, L, Q // (n + 1))
    tstar = S["d"][L] // (n + 1)
    inter = shift_inter(S["E"], tstar, n)
    print(f"   n={n} Q={Q} L={L}: |intersection| = {inter.sum()} (must be 0), mu(E)={S['E'].mean():.4f}")
    assert inter.sum() == 0

print("== Theorem 5.8: Claim 1 (A_j contains J_j cap P_{>j}) and Claim 2 (H^(j)+mT_j in A_{j-1})")
for (n, s, L, N1, M) in [(3, 1, 2, 6, 5), (8, 1, 2, 3, 3), (5, 2, 2, 2, 2), (3, 1, 3, 4, 3), (8, 1, 3, 3, 3)]:
    Q = 4 * (n + 1) * s
    rhoQ = Q // (n + 1)
    S = swiss(N1, M, Q, L, rhoQ)
    G, d, P, Pgt, x = S["G"], S["d"], S["P"], S["Pgt"], S["x"]
    A = {0: S["E"].copy()}
    alpha, beta = 0, M * d[1]
    J = {0: (x >= alpha) & (x < beta)}
    ok1 = ok2 = True
    for j in range(1, L + 1):
        alpha += d[j]
        beta -= d[j]
        J[j] = (x >= alpha) & (x < beta)
        H = J[j] & ~P[j] & Pgt[j]
        A[j] = A[j - 1] | H
        ok1 &= bool(np.all(A[j][J[j] & Pgt[j]]))
        T = rhoQ * d[j + 1]
        for m in range(-n, n + 1):
            if m == 0:
                continue
            idx = (x[H] + m * T)
            ok2 &= bool(np.all((idx >= 0) & (idx < G))) and bool(np.all(A[j - 1][idx % G]))
    CL = J[L]
    print(f"   n={n} Q={Q} L={L} M={M}: Claim1 {ok1}, Claim2 {ok2}, C_L subset A_L: {bool(np.all(A[L][CL]))},"
          f" |C_L| >= M d1 - 72/35 d1: {CL.sum() >= M*d[1] - 72/35*d[1]}")
    assert ok1 and ok2 and np.all(A[L][CL])
    if Q >= 36:
        assert CL.sum() >= M * d[1] - 72 / 35 * d[1]

print("== Lemma 5.6(b): residues N0+js avoid the block for 0<|j|<=n when rho<=1/(n+1), rhoQ<=s<=(1-rho)Q/n")
bad = 0
for n in range(1, 9):
    for Q in range(2, 80):
        for rhoQ in range(1, Q):
            if Fr(rhoQ, Q) > Fr(1, n + 1):
                continue
            for s in range(rhoQ, Q):
                if Fr(s) > Fr(Q - rhoQ, n):
                    break
                for b in [0, 3, Q // 2]:
                    blk = {(b + i) % Q for i in range(rhoQ)}
                    for N0 in blk:
                        for j in list(range(-n, 0)) + list(range(1, n + 1)):
                            if (N0 + j * s) % Q in blk or abs(j * s) >= Q:
                                bad += 1
print(f"   violations: {bad}")

# ---------------------------------------------------------------- Bernstein-Walsh / Green function (Remark 3.3)
print("== Remark 3.3: max over T of the Green function of C minus arc F equals log cot(pi l/4) at z=-1")


def green_arc(z, ell):
    a = math.tan(PI * ell / 2)
    def J_inv(zeta):
        w = zeta + np.sqrt(zeta - 1) * np.sqrt(zeta + 1)
        w2 = zeta - np.sqrt(zeta - 1) * np.sqrt(zeta + 1)
        return np.where(np.abs(w) >= np.abs(w2), w, w2)
    s = -1j * (z - 1) / (z + 1)
    w = J_inv(s / a)
    w0 = J_inv(np.array(-1j / a))
    v0 = 1 / w0
    return np.log(np.abs((w - np.conj(v0)) / (1 - v0 * w)))


for ell in [0.01, 0.05, 0.2, 0.5, 0.9]:
    th = np.linspace(ell / 2 + 1e-6, 1 - ell / 2 - 1e-6, 200001)  # normalized angle, F = {|theta| <= ell/2}
    z = np.exp(2j * PI * th)
    g = green_arc(z, ell)
    gm, at = g.max(), th[np.argmax(g)]
    print(f"   ell={ell}: max g = {gm:.10f} at theta={at:.6f}; log cot(pi ell/4) = {math.log(1/math.tan(PI*ell/4)):.10f}")
    assert abs(gm - math.log(1 / math.tan(PI * ell / 4))) < 1e-6

print("   Bernstein-Walsh test: sup_T|q| <= sup_F|q| cot(pi ell/4)^d for random q")
worst = 0
for _ in range(2000):
    dgr = int(rng.integers(1, 9))
    ell = float(rng.uniform(0.005, 0.6))
    c = rng.normal(size=dgr + 1) + 1j * rng.normal(size=dgr + 1)
    thF = np.linspace(-ell / 2, ell / 2, 4001)
    thT = np.linspace(0, 1, 8001)
    qF = np.abs(np.polyval(c, np.exp(2j * PI * thF))).max()
    qT = np.abs(np.polyval(c, np.exp(2j * PI * thT))).max()
    worst = max(worst, qT / (qF * (1 / math.tan(PI * ell / 4)) ** dgr))
print(f"   max ratio = {worst:.4f} (must be <= 1)")
for n in [1, 2, 5, 10, 50]:
    dl = 1 / (8 * n * (n + 1))
    ell = 4 / PI * math.atan(dl / (4 * E))
    print(f"   n={n}: (4/pi) arctan(delta/4e) / delta = {ell/dl:.4f} (< 1);  Theorem 1.4 route gives 4/pi = {4/PI:.4f}")

# ---------------------------------------------------------------- constants
print("== constants")
print("   1941504 e =", 1941504 * E, "< 5.28e6:", 1941504 * E < 5.28e6)
print("   2*632*6pi*8*(16e/pi)*2 =", 2 * 632 * 6 * PI * 8 * (16 * E / PI) * 2, "vs 1941504 e")
print("   384 e/pi =", 384 * E / PI)
ok = all(8 * (n + 1) ** 2 * (4 * n + 5) <= 632 * 4 ** n for n in range(1, 3000))
print("   8(n+1)^2(4n+5)/632 <= 4^n for 1<=n<3000:", ok)
print("   (4n+5)^(1/2) <= 3^n for 1<=n<3000:", all(math.sqrt(4 * n + 5) <= 3 ** min(n, 600) for n in range(1, 3000)))
print("   (11/8)^5 =", (11 / 8) ** 5, " 121/64 =", 121 / 64, " 1-72/280 =", 1 - 72 / 280, " 8/11 =", 8 / 11)
print("   1/2 + 9/8*128/119 =", 0.5 + 9 / 8 * 128 / 119, " 1.711/4 =", 1.711 / 4)
print("   192*64 =", 192 * 64, " A1 =", 1024 * 5.3e6, " 5 A1 >= 12288:", 5 * 1024 * 5.3e6 >= 12288)
print("   72/35 from Q>=36:", 2 * 36 / 35, " ; with Q>=16 one only gets", 2 * 16 / 15)
print("   8e =", 8 * E, " < 22")
print("   96 pi e =", 96 * PI * E)
for R in [1, 2, 5]:
    for mu in [0.5, 0.1, 0.01]:
        n = int(8 * R / mu)
        assert 1 + 4 * (n + 1) / mu <= 37 * R / mu ** 2
print("   (37) checked on samples")

# ---------------------------------------------------------------- Prop 7.1(b) recursion
print("== Prop 7.1(b): sum_{k<K} w_A(m_k) <= 2^{2+a} A R^{1+a}/(c(1+a)) mu^{-1-a} log(AR/mu)")
worst = 0
for _ in range(3000):
    R = int(rng.integers(1, 6))
    A = float(rng.uniform(1, 20))
    c = float(rng.uniform(0.01, 1))
    al = float(rng.uniform(0, 2))
    mustar = 4 * R / (4 * R + 1)
    mu = float(10 ** rng.uniform(-3, math.log10(mustar) - 1e-9))
    m = mu
    tot = 0.0
    it = 0
    while m < mustar and it < 10 ** 6:
        tot += A * R / m * math.log(A * R / m)
        m = m + c * m * (m / R) ** al
        it += 1
    bound = 2 ** (2 + al) * A * R ** (1 + al) / (c * (1 + al)) * mu ** (-1 - al) * math.log(A * R / mu)
    worst = max(worst, tot / bound)
print(f"   max ratio = {worst:.4f} (must be <= 1)")
