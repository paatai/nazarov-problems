"""Evidence (not proof) for claim T1 of blind_T1_statements.md.

Builds the compact set K and the sequence of T1(b) with the explicit parameters of blind_T1.md:
    T      = prod_{j=1}^{L-2} (1 - 3^{-jN}),   sigma = 1 - tau/T,
    theta  = min(3^{-4 L^2 N}, sigma/(12 L N)),
    eps_m  = theta^{L-2+m}  (2 <= m <= L),     eta = 3^{1-L} theta^{2L},
and evaluates, for every k >= 1, the ratio
    rho_k = prod_{j<k}|x_k - x_j| / max_{z in K} prod_{j<k}|z - x_j|,
which must be >= tau.  The maximum over each closed disc is taken on its boundary circle (maximum principle):
M equally spaced samples (offset so that no sample hits a node), followed by golden-section refinement around the
best sample of the best few discs.  This gives a lower bound for the true maximum up to the refinement error, so the
printed rho_k are (slight) over-estimates: evidence only.

Usage: nice -n 10 python3 check_T1.py N L tau [theta_override]
"""
import math
import sys
import time

import mpmath as mp


def theta_bits(k, p):
    """theta_k = sum_l eps_l 2^{-l-1} for k = sum_l eps_l 2^l (bit reversal), as an exact fraction j/2^p."""
    rev = 0
    for _ in range(p):
        rev = (rev << 1) | (k & 1)
        k >>= 1
    return rev  # theta_k = rev / 2^p


def setup(N, L, tau, theta_override=None, extra_digits=60):
    p = N.bit_length() - 1
    assert 2 ** p == N and p >= 1 and L >= 2
    T_float = 1.0
    for j in range(1, L - 1):
        T_float *= 1.0 - 3.0 ** (-j * N)
    sigma_float = 1.0 - tau / T_float
    if theta_override is None:
        assert sigma_float > 0, "need tau < T"
        log10_theta = min(-4 * L * L * N * math.log10(3), math.log10(sigma_float / (12 * L * N)))
    else:
        log10_theta = math.log10(theta_override)
    log10_eta = (1 - L) * math.log10(3) + 2 * L * log10_theta
    mp.mp.dps = int(-log10_eta) + extra_digits
    T = mp.mpf(1)
    for j in range(1, L - 1):
        T *= 1 - mp.mpf(3) ** (-j * N)
    sigma = 1 - mp.mpf(tau) / T
    if theta_override is None:
        theta = min(mp.mpf(3) ** (-4 * L * L * N), sigma / (12 * L * N))
    else:
        theta = mp.mpf(theta_override)
    eps = {m: theta ** (L - 2 + m) for m in range(2, L + 1)}
    eta = mp.mpf(3) ** (1 - L) * theta ** (2 * L)
    r = {m: mp.mpf(3) ** (m - L) for m in range(1, L + 1)}
    a = {m: r[m] * (1 + eps[m]) for m in range(2, L + 1)}
    v = [mp.expjpi(mp.mpf(2 * theta_bits(t, p)) / N) for t in range(N)]
    discs = [("D0", mp.mpc(0), eta)]
    discs += [("D1,%d" % t, r[1] * v[t], eta) for t in range(N)]
    for m in range(2, L + 1):
        discs += [("B%d,%d" % (m, t), r[m] * (1 + eps[m] / 2) * v[t], r[m] * eps[m] / 2) for t in range(N)]
    seq, lab = [], []
    for m in range(L, 1, -1):
        for t in range(N):
            seq.append(a[m] * v[t]); lab.append("a%d v%d" % (m, t))
    seq.append(mp.mpc(0)); lab.append("0")
    for s in range(1, L + 1):
        for t in range(N):
            if s == L and t == N - 1:
                break
            seq.append(r[s] * v[t]); lab.append("r%d v%d" % (s, t))
    xlast = r[L] * v[N - 1]
    return dict(N=N, L=L, p=p, tau=mp.mpf(tau), T=T, sigma=sigma, theta=theta, eps=eps, eta=eta, r=r, a=a, v=v,
                discs=discs, seq=seq, lab=lab, xlast=xlast)


def prod2(z, pts, k):
    """prod_{j<k} |z - pts[j]|^2."""
    P = mp.mpf(1)
    for j in range(k):
        d = z - pts[j]
        P *= d.real * d.real + d.imag * d.imag
    return P


def golden_max(f, lo, hi, iters=60):
    g = (mp.sqrt(5) - 1) / 2
    x1 = hi - g * (hi - lo); x2 = lo + g * (hi - lo)
    f1 = f(x1); f2 = f(x2)
    for _ in range(iters):
        if f1 < f2:
            lo = x1; x1 = x2; f1 = f2; x2 = lo + g * (hi - lo); f2 = f(x2)
        else:
            hi = x2; x2 = x1; f2 = f1; x1 = hi - g * (hi - lo); f1 = f(x1)
    return (x1, f1) if f1 >= f2 else (x2, f2)


def circle_max(c, rad, pts, k, alpha0, h, golden_iters=40, newton_iters=60):
    """Maximize prod_{j<k}|z-x_j|^2 over z = c + rad e^{i alpha}: golden section, then Newton on the derivative of
    log|P|^2 in alpha, d/dalpha = 2 Re( i rad e^{i alpha} sum_j 1/(z - x_j) ), with a numerical second derivative."""
    f = lambda al: prod2(c + rad * mp.expj(al), pts, k)

    def dlog(al):
        e = mp.expj(al); z = c + rad * e
        s = mp.mpc(0)
        for j in range(k):
            s += 1 / (z - pts[j])
        return 2 * (mp.mpc(0, 1) * rad * e * s).real

    al, fv = golden_max(f, alpha0 - h, alpha0 + h, golden_iters)
    best_al, best_f = al, fv
    step = mp.mpf(10) ** (-mp.mp.dps // 3)
    for _ in range(newton_iters):
        d0 = dlog(al)
        d2 = (dlog(al + step) - dlog(al - step)) / (2 * step)
        if d2 >= 0:
            break
        new = al - d0 / d2
        if abs(new - al) > h:
            break
        al = new
        fv = f(al)
        if fv > best_f:
            best_al, best_f = al, fv
        if abs(d0) < mp.mpf(10) ** (-mp.mp.dps + 20):
            break
    return best_f


def run(N, L, tau, theta_override=None, M=128, refine_top=3, verbose=True):
    t0 = time.time()
    S = setup(N, L, tau, theta_override)
    seq, discs = S["seq"], S["discs"]
    n = len(seq)
    # running maxima over samples, for every k, of prod_{j<k}|z-x_j|^2 ; keep the top discs per k
    best = [dict() for _ in range(n)]  # best[k][disc index] = (value, alpha)
    two_pi = 2 * mp.pi
    for di, (name, c, rad) in enumerate(discs):
        for i in range(M):
            alpha = two_pi * (i + mp.mpf("0.5")) / M + mp.mpf("1e-3")
            z = c + rad * mp.expj(alpha)
            P = mp.mpf(1)
            for k in range(n):
                if k >= 1:
                    cur = best[k].get(di)
                    if cur is None or P > cur[0]:
                        best[k][di] = (P, alpha)
                d = z - seq[k]
                P *= d.real * d.real + d.imag * d.imag
    rows = []
    for k in range(1, n):
        val_x = prod2(seq[k], seq, k)
        cand = sorted(best[k].items(), key=lambda kv: kv[1][0], reverse=True)[:refine_top]
        mx, arg = val_x, "x_k itself"
        for di, (P, alpha) in cand:
            name, c, rad = discs[di]
            Pref = max(P, circle_max(c, rad, seq, k, alpha, two_pi / M))
            if Pref > mx:
                mx, arg = Pref, name
        rho = mp.sqrt(val_x / mx)
        rows.append((k, S["lab"][k], rho, arg))
    rmin = min(rows, key=lambda r: r[2])
    if verbose:
        print("N=%d L=%d tau=%s  T=%s  sigma=%s" % (N, L, mp.nstr(S["tau"], 8), mp.nstr(S["T"], 15),
                                                     mp.nstr(S["sigma"], 6)))
        print("  theta=%s  eps_2=%s  eps_L=%s  eta=%s  dps=%d" % (mp.nstr(S["theta"], 4), mp.nstr(S["eps"][2], 4),
                                                                 mp.nstr(S["eps"][L], 4), mp.nstr(S["eta"], 4),
                                                                 mp.mp.dps))
        print("  n=%d points, %d discs, M=%d samples per circle" % (n, len(discs), M))
        print("  min_k rho_k = %s at k=%d (x_k=%s, max on %s);  min_k rho_k >= tau: %s" %
              (mp.nstr(rmin[2], 15), rmin[0], rmin[1], rmin[3], rmin[2] >= S["tau"]))
        # first points of the outer blocks m = L-1..2 and the predicted value
        for m in range(L - 1, 1, -1):
            k = (L - m) * N
            pred = mp.mpf(1)
            for mm in range(m + 1, L + 1):
                pred *= (S["a"][mm] ** N - S["a"][m] ** N) / (S["a"][mm] ** N + S["eta"] ** N)
            rho = rows[k - 1][2]
            Tm = mp.mpf(1)
            for d in range(1, L - m + 1):
                Tm *= 1 - mp.mpf(3) ** (-d * N)
            print("  k=%d (a_%d v_0): rho=%s  predicted prod (a_m'^N-a_m^N)/(a_m'^N+eta^N)=%s  max on %s" %
                  (k, m, mp.nstr(rho, 15), mp.nstr(pred, 15), rows[k - 1][3]))
            print("      rho-pred=%s ;  prod_{d<=L-m}(1-3^{-dN}) - rho = %s (>0: threshold not reached)" %
                  (mp.nstr(rho - pred, 4), mp.nstr(Tm - rho, 4)))
        # phase-2 summary: minimum over each level
        for s in range(1, L + 1):
            sub = [row for row in rows if row[1].startswith("r%d " % s)]
            if sub:
                q = min(sub, key=lambda r: r[2])
                print("  level s=%d (inner points): min rho=%s, 1-rho=%s at %s (max on %s)" %
                      (s, mp.nstr(q[2], 12), mp.nstr(1 - q[2], 4), q[1], q[3]))
        k0 = (L - 1) * N
        print("  k=%d (x_k=0): rho=%s, 1-rho=%s (max on %s)" % (k0, mp.nstr(rows[k0 - 1][2], 15),
                                                              mp.nstr(1 - rows[k0 - 1][2], 4), rows[k0 - 1][3]))
        sub = [row for row in rows if row[1].startswith("a%d " % L)]
        if sub:
            q = min(sub, key=lambda r: r[2])
            print("  outermost block a_L: min rho=%s at %s" % (mp.nstr(q[2], 15), q[1]))
        print("  ratio_min/T = %s" % mp.nstr(rmin[2] / S["T"], 15))
        print("  time %.1fs" % (time.time() - t0))
    return S, rows


if __name__ == "__main__":
    N = int(sys.argv[1]); L = int(sys.argv[2]); tau = float(sys.argv[3])
    th = float(sys.argv[4]) if len(sys.argv) > 4 else None
    run(N, L, tau, th)
