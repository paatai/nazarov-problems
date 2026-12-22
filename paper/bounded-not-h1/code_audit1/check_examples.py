# Curated by Paata Ivanisvili
# Paper audit 1 of paper/bounded-not-h1.
# (C) Proposition 1.2 (Section 7.2): boundedness, size of eps_n, energies of x_n near t = 0, 2||B|| sup|x|.
# (D) Section 8.4: bounds (8.7) for spectral measures that are not point masses, and the size of c_n;
#     Remark 8.3(a): c_n sqrt(n) for the explicit diagonal example.
import numpy as np
from scipy.integrate import quad
from scipy.special import logsumexp

rng = np.random.default_rng(3)

print("(C) Section 7.2")
for R, delta in ((1.02, 0.02), (1.2, 0.1), (2.0, 1.0), (4.0, 1.0)):
    Phi = lambda t: t - R * (1 - np.exp(-t))
    lo, hi = np.log(R), 50.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if Phi(mid) < 0 else (lo, mid)
    t1 = 0.5 * (lo + hi)
    I = quad(lambda t: R * R * np.exp(-2 * t), 0, t1)[0]
    # x_n on a fine grid by backward exact integration of x_n' = 2^n((1-x0)x_n - eps x0^2)
    ns = np.arange(1, 23)
    base = np.unique(np.concatenate([np.linspace(0, 40, 20001)] + [np.linspace(0, 30 * 2.0 ** -n, 1201) for n in ns]))
    tot = R ** 2 * np.exp(-2 * base)
    eps = []
    low = []
    en = []
    for n in ns:
        lam = 2.0 ** n
        P = Phi(base)
        dt = np.diff(base)
        # J(t) = lam int_t^inf exp(-lam (Phi(s)-Phi(t))) x0^2 ds; the logarithm of J is used (J(0) is huge for large n):
        # J_i = exp(-lam dPhi) J_{i+1} + local integral
        nodes, w = np.polynomial.legendre.leggauss(6)
        s = base[:-1, None] + 0.5 * dt[:, None] * (nodes + 1)
        lloc = logsumexp(-lam * (Phi(s) - P[:-1, None]), axis=1, b=0.5 * dt[:, None] * w * lam * (R * np.exp(-s)) ** 2)
        LJ = np.empty(len(base))
        x0T = R * np.exp(-base[-1])
        LJ[-1] = np.log(x0T ** 2 / (1 - x0T))
        ldec = -lam * np.diff(P)
        for i in range(len(dt) - 1, -1, -1):
            LJ[i] = np.logaddexp(ldec[i] + LJ[i + 1], lloc[i])
        e = delta * 2.0 ** (-n / 2) * np.exp(-LJ[0])
        x = delta * 2.0 ** (-n / 2) * np.exp(LJ - LJ[0])
        eps.append(e)
        tot = tot + x ** 2
        x0 = R * np.exp(-base)
        xp = lam * ((1 - x0) * x - e * x0 ** 2)
        m1 = base <= 1
        en.append(np.sum(0.5 * (xp[m1][1:] ** 2 + xp[m1][:-1] ** 2) * np.diff(base[m1])))
        m2 = base <= 2.0 ** -n
        low.append(np.sum(0.5 * (xp[m2][1:] ** 2 + xp[m2][:-1] ** 2) * np.diff(base[m2])))
    eps = np.array(eps)
    nB = 0.5 + np.sqrt(np.sum(eps ** 2))
    print("  R=%.2f delta=%.2f  t1=%.3f  max eps_n 2^{3n/2}/delta = %.3f (<= 1/int_0^{t1}x0^2 = %.3f)" %
          (R, delta, t1, np.max(eps * 2.0 ** (1.5 * ns)) / delta, 1 / I))
    print("     sup|x| = %.5f, 2(1/2+|eps|) sup|x| = %.5f;  int_0^1|x_n'|^2/delta^2, n=1,8,15,22: %s; on (0,2^-n): %s" %
          (np.sqrt(tot.max()), 2 * nB * np.sqrt(tot.max()),
           np.round(np.array(en)[[0, 7, 14, 21]] / delta ** 2, 4), np.round(np.array(low)[[0, 7, 14, 21]] / delta ** 2, 4)))

print("(D) Section 8.4")
viol = 0
mn_lo = 9
mx_hi = 0
for trial in range(3000):
    K = 7
    seq = [0.9 * rng.uniform(0.5, 1)]
    for _ in range(2 * K):
        seq.append(seq[-1] / 16 * rng.uniform(0.6, 1))
    a0, rest = seq[0], seq[1:]
    ak = rest[0::2]
    bn = rest[1::2]

    def measure(c, m=4):
        x = c * 2 ** rng.uniform(-1, 1, m)
        w = rng.random(m)
        return x, w / w.sum()

    E0 = measure(a0)
    Ek = [measure(c) for c in ak]
    Fn = [measure(c) for c in bn]
    for n in range(1, K + 1):
        for k in range(1, K + 1):
            if n == k:
                continue
            u, wu = Fn[n - 1]
            p, wp = E0
            q, wq = Ek[k - 1]
            Q = np.einsum("i,j,l,ijl->", wu, wp, wq,
                          1 / (1 + u[:, None, None] / p[None, :, None] + u[:, None, None] / q[None, None, :]))
            if k < n:
                mn_lo = min(mn_lo, Q)
                viol += Q < 0.5
            else:
                mx_hi = max(mx_hi, Q * 2.0 ** (k - n))
                viol += Q > 2.0 ** (-(k - n))
print("  violations of (8.7): %d; min q_nk (k<n) = %.4f (>= 2/3), max q_nk 2^(k-n) (k>n) = %.4f (<= 1)" % (viol, mn_lo, mx_hi))

N = 4000
k = np.arange(1, N + 60)
eta = 1 / (np.sqrt(k) * np.log(k + 1))
c = np.zeros(N + 1)
for n in range(1, N + 1):
    d = (k - n).astype(float)
    q = 1 / (1 + np.exp2(np.minimum(d, 1000)) + np.exp2(-float(n)))
    j = k != n
    c[n] = np.sum(eta[j] * q[j] / (-d[j]))
n = np.arange(16, N + 1)
print("  Remark 8.3(a): min over 16 <= n <= %d of c_n sqrt(n) = %.4f (>= 1/8); c_n < 0 only for n in %s" %
      (N, np.min(c[16:] * np.sqrt(n)), [i for i in range(1, 16) if c[i] < 0]))
print("  partial sums of c_n^2 at n = 100, 1000, 4000: %.3f %.3f %.3f" %
      tuple(np.sum(c[1:m + 1] ** 2) for m in (100, 1000, 4000)))
m = 400
i = np.arange(m)
D = i[:, None] - i[None, :]
Hil = np.where(D != 0, 1 / np.where(D == 0, 1, D), 0.0)
print("  norm of (1/(n-k)), %d x %d section: %.4f (<= pi); of its lower triangular part: %.4f" %
      (m, m, np.linalg.norm(Hil, 2), np.linalg.norm(np.tril(Hil), 2)))
