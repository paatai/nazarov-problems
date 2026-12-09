"""Hostile audit D: (1) actual head-domination tails T_i of the dual vectors (Lemma H) for m = 2, 3, 4 in the below
regime (L = 1.24, Lam <= 0.7254(n+1)), compared with the proved bounds (m=2: 1.788, 4.205; m=3: 21.98, 91.91, 96.47);
(2) the above regime for m = 2 (L = 3, Lam > 1.755(n+1)): ||X||^2 versus the Sonine bound at the actual (v, eps) and
versus 0.7383, and sup_{|t|<=1/3}|r_l| (l = 0, 1) versus 4.282.  mpmath; evidence only."""
import os
import mpmath as mp

out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "dual_gram.txt"), "w")


def say(s=""):
    print(s, flush=True)
    out.write(s + "\n")


IP = [1, 1j, -1, -1j]


def J_list(Lam, smax):
    """J_s(Lam), 0 <= s <= smax, Miller backward recurrence normalised by J_0 + 2 sum J_2k = 1."""
    S = smax + 60 + int(2 * float(Lam)) + 30
    y = [mp.mpf(0)] * (S + 2)
    y[S] = mp.mpf("1e-300")
    for k in range(S, 0, -1):
        y[k - 1] = (2 * k / Lam) * y[k] - y[k + 1]
    norm = y[0] + 2 * mp.fsum(y[2 * k] for k in range(1, S // 2))
    return [y[s] / norm for s in range(smax + 1)]


def X_matrix(Lam, kmin, kmax, m):
    J = J_list(Lam, kmax + m + 3)
    c = lambda s: IP[abs(s) % 4] * J[abs(s)]
    return {(k, l): c(k - l) - c(k + l + 2) for k in range(kmin, kmax + 1) for l in range(m)}


bounds = {2: [mp.mpf("1.788172"), mp.mpf("4.204938")], 3: [mp.mpf("21.97511"), mp.mpf("91.91230"), mp.mpf("96.47168")]}
mp.mp.dps = 80
say("(1) below regime, L = 1.24: actual dual-vector tails T_i = sum_{k>=n+m} |v^(i)_k| (head = e_i)")
for m in (2, 3, 4):
    worst = [mp.mpf(0)] * m
    where = [None] * m
    for n in (2, 3, 4, 5, 8, 16, 64, 256, 1024):
        if n < 2:
            continue
        for frac in ("0.02", "0.3", "0.6", "0.9", "1"):
            Lam = mp.mpf("0.7254") * (n + 1) * mp.mpf(frac)
            K = n + m + 140
            X = X_matrix(Lam, n, K, m)
            H = mp.matrix([[X[(n + i, l)] for l in range(m)] for i in range(m)])
            Hi = H ** -1
            for i in range(m):
                t = mp.fsum(abs(mp.fsum(X[(k, l)] * Hi[l, i] for l in range(m))) for k in range(n + m, K + 1))
                if t > worst[i]:
                    worst[i], where[i] = t, (n, frac)
    bl = bounds.get(m)
    say(f"  m={m}: max T_i = " + ", ".join(f"{mp.nstr(worst[i], 6)} at {where[i]}" for i in range(m)) +
        (f"; proved bounds {', '.join(mp.nstr(b, 6) for b in bl)}" if bl else "; (HD_m: finite, not explicit)"))

say("(2) above regime, L = 3, m = 2: ||X||^2 (k < n, l < 2) and sup |r_l| on |t| <= 1/3")
mp.mp.dps = 40
worstX, worstratio, worstr = mp.mpf(0), mp.mpf(0), mp.mpf(0)
argX = argr = argratio = None
for n in (2, 3, 4, 5, 6, 8, 12, 16, 32, 64, 128, 256):
    for f in ("1.0001", "1.05", "1.2", "1.5", "2", "3", "6", "20"):
        Lam = mp.mpf("1.755") * (n + 1) * mp.mpf(f)
        X = X_matrix(Lam, 0, n - 1, 2)
        a, b, cc = (mp.fsum(abs(X[(k, 0)]) ** 2 for k in range(n)), mp.fsum(abs(X[(k, 1)]) ** 2 for k in range(n)),
                    mp.fsum(mp.conj(X[(k, 0)]) * X[(k, 1)] for k in range(n)))
        lmaxX = (a + b) / 2 + mp.sqrt(((a - b) / 2) ** 2 + abs(cc) ** 2)
        v = mp.mpf(n + 1) / Lam
        eps = 3 / Lam
        Q = 1 - v ** 2
        M11, M12, M22 = 1 / Q, eps / Q, eps ** 2 / Q + 4
        lM = (M11 + M22) / 2 + mp.sqrt(((M22 - M11) / 2) ** 2 + M12 ** 2)
        bnd = 8 / (3 * mp.pi) * v ** 3 * lM
        if lmaxX > worstX:
            worstX, argX = lmaxX, (n, f)
        if lmaxX / bnd > worstratio:
            worstratio, argratio = lmaxX / bnd, (n, f)
        # remainders r_l(t) = e^{i Lam t} U_l(t) - sum_{k<n} X_{kl} U_k(t), |t| <= 1/3
        for tt in [mp.mpf(i) / 300 - mp.mpf(1) / 3 for i in range(0, 201)]:
            ph = mp.acos(tt)
            U = [mp.sin((k + 1) * ph) / mp.sin(ph) for k in range(n)]
            E = mp.expj(Lam * tt)
            for l in (0, 1):
                Ul = mp.sin((l + 1) * ph) / mp.sin(ph)
                val = abs(E * Ul - mp.fsum(X[(k, l)] * U[k] for k in range(n)))
                if val > worstr:
                    worstr, argr = val, (n, f, l, mp.nstr(tt, 4))
say(f"  max ||X||^2 = {mp.nstr(worstX, 6)} at {argX} (proved <= 0.738329); max ratio to Sonine bound at actual (v,eps) = "
    f"{mp.nstr(worstratio, 4)} at {argratio}")
say(f"  max sup_(|t|<=1/3) |r_l| = {mp.nstr(worstr, 6)} at {argr} (proved <= 4.281983)")
out.close()
