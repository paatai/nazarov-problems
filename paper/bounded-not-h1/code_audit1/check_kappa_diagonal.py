# Curated by Paata Ivanisvili
# Paper audit 1 of paper/bounded-not-h1, Section 6 of the audit report, second experiment (variant with diagonal A).
# A = diag(q^-n Sigma), L_{nj} = (2m/pi) J/(j-n) for odd j-n, n, j < N.  Stable solutions y = sum c_i exp(-lam_i t) z_i,
# lam A z = (1-L) z, lam > 0.  Printed: the three smallest values of |kappa(y)|_{K_s} / [y]_s on the space of these solutions
# ([.]_s in closed form).  Two of them decay exponentially in N for s close to 1/2 and stay bounded below for larger s.
import sys
import mpmath as mp


def run(q, m, N, slist, dps):
    mp.mp.dps = dps
    q, m = mp.mpf(q), mp.mpf(m)
    d = 2 * N
    M = mp.eye(d)
    for n in range(N):
        for k in range(N):
            j = k - n
            if j % 2:
                h = 2 / (mp.pi * j)
                M[2 * n, 2 * k + 1] += m * h
                M[2 * n + 1, 2 * k] -= m * h
    a = [q ** (-(i // 2)) * (1 if i % 2 == 0 else -1) for i in range(d)]
    Ci = mp.cholesky(M) ** -1
    B = Ci * mp.diag(a) * Ci.T
    E, Q = mp.eigsy((B + B.T) / 2)
    Z = Ci.T * Q
    pos = [i for i in range(d) if E[i] > 0]
    lam = [1 / E[i] for i in pos]
    Zp = mp.matrix(d, len(pos))
    for c, i in enumerate(pos):
        for r in range(d):
            Zp[r, c] = Z[r, i]
    G, K = Zp.T * Zp, M * Zp
    n = len(pos)
    out = []
    for s in slist:
        s = mp.mpf(s)
        g = mp.gamma(-2 * s)
        H, R = mp.matrix(n, n), mp.matrix(n, n)
        for i in range(n):
            for j in range(n):
                S = lam[i] + lam[j]
                H[i, j] = 2 * G[i, j] / S * g * (S ** (2 * s) - lam[i] ** (2 * s) - lam[j] ** (2 * s))
                R[i, j] = mp.fsum(a[2 * k] ** (1 - 2 * s) * K[2 * k, i] * K[2 * k, j] for k in range(N))
        Ch = mp.cholesky((H + H.T) / 2) ** -1
        T = Ch * R * Ch.T
        ev = mp.eigsy((T + T.T) / 2, eigvals_only=True)
        out.append(sorted(mp.sqrt(abs(ev[i])) for i in range(n))[:3])
    return out


m = '0.99'
sl = ['0.51', '0.55', '0.6', '0.7']
z0 = mp.tanh(mp.pi ** 2 / (4 * mp.atanh(mp.mpf(m))))
for q in (10, 100):
    print("q = %d, m = %s, limit threshold s = %s" % (q, m, mp.nstr(mp.mpf(1) / 2 + mp.log(1 / z0) / mp.log(q), 5)))
    for N in (8, 14, 20):
        o = run(q, m, N, sl, 40 + int(N * mp.log10(q) * 1.2))
        print("  N=%2d  " % N + "   ".join("s=%s: %s" % (s, " ".join(mp.nstr(x, 3) for x in v)) for s, v in zip(sl, o)))
        sys.stdout.flush()
