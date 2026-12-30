# Curated by Paata Ivanisvili
# Step 2 (orders): the symbol P of H^{(r)} itself.  We insert plane waves with NILPOTENT amplitudes c_a (c_a^2=0),
# x_j = sum_a c_a zeta_a^j, and read off the coefficient of c_1...c_r of the local density; on the resonance set
# (product of the zeta_a = +1, or = -1 for the line, where only invariance under S^2 holds) this is the symbol.
# At every tuple of critical frequencies we measure the order of vanishing along random directions:
# slope = log(P(s1)/P(s2))/log(s1/s2), eta = s*random, s=1e-6 and 1e-7.  Claim: slope >= w - kappa r.
from common_A import *
import itertools, random, sys

mp.dps = 120
random.seed(7)


# ---------------- nilpotent algebra: list of length 2^r
def nmul(A, B, r):
    C = [mpf(0)] * (1 << r)
    for S in range(1 << r):
        a = A[S]
        if a == 0:
            continue
        rest = ((1 << r) - 1) ^ S
        T = rest
        while True:
            b = B[T]
            if b != 0:
                C[S | T] += a * b
            if T == 0:
                break
            T = (T - 1) & rest
    return C


def lin_apply(coefs, V, r):
    """(sum_a c_a coefs[a]) * V"""
    C = [mpf(0)] * (1 << r)
    for S in range(1 << r):
        v = V[S]
        if v == 0:
            continue
        for a in range(r):
            if not (S >> a) & 1 and coefs[a] != 0:
                C[S | (1 << a)] += coefs[a] * v
    return C


# ---------------- line
def symbol_line(Acoef, zetas):
    """coefficient of c_1..c_r in <Phi(J)e_0,e_0> - c_A/2 log(p_0 p_1), Phi' = zA - (1/pi) int (A(t)-A(z))/(t-z) sqrt(4-t^2)"""
    r = len(zetas)
    deg = len(Acoef) - 1
    mom = lambda k: mpf(0) if k % 2 else mpm.binomial(k, k // 2) / (k // 2 + 1) * 2  # (1/pi) int t^k sqrt(4-t^2) dt = 2*Catalan
    dPhi = [mpf(0)] * (deg + 2)
    for k, a in enumerate(Acoef):
        dPhi[k + 1] += a
        for i in range(k):  # (t^k - z^k)/(t-z) = sum_i t^i z^{k-1-i}
            dPhi[k - 1 - i] -= a * mom(i)
    Phi = [mpf(0)] + [dPhi[k] / (k + 1) for k in range(deg + 2)]
    cA = mpm.fsum(a * mom(k) for k, a in enumerate(Acoef))
    L = len(Phi) - 1
    half = (L + 1) // 2
    one = [mpf(0)] * (1 << r)
    one[0] = mpf(1)
    size = half + 1
    zp = {}
    for j in range(-2 * size - 2, 2 * size + 4):
        zp[j] = [z ** j for z in zetas]
    vecs = [{0: one}]
    for k in range(half):
        v = vecs[-1]
        w = {}
        for n, V in v.items():
            # (Jv)_{n}: q_n v_n ; J e_n = p_n e_{n-1} + q_n e_n + p_{n+1} e_{n+1}
            for (tgt, jj, isp) in ((n - 1, 2 * n, True), (n, 2 * n + 1, False), (n + 1, 2 * n + 2, True)):
                add = lin_apply(zp[jj], V, r)
                if isp:
                    add = [V[S] + add[S] / 2 for S in range(1 << r)]
                if tgt in w:
                    w[tgt] = [w[tgt][S] + add[S] for S in range(1 << r)]
                else:
                    w[tgt] = add
        vecs.append(w)
    full = (1 << r) - 1
    tot = mpf(0)
    for k in range(1, L + 1):
        if Phi[k] == 0:
            continue
        k1 = k // 2
        k2 = k - k1
        s = mpf(0)
        for n, V in vecs[k1].items():
            U = vecs[k2].get(n)
            if U is None:
                continue
            for S in range(1 << r):
                if V[S] != 0:
                    s += V[S] * U[full ^ S]
        tot += Phi[k] * s
    # log p_n = log(1+X/2), X = x_{2n}: coefficient of c_1..c_r is (-1)^{r-1}(r-1)! 2^{-r} prod zeta_a^{2n}
    pr = mpf(1)
    for z in zetas:
        pr *= z
    lg = mpf((-1) ** (r - 1)) * mpm.factorial(r - 1) / mpf(2) ** r
    tot -= cA / 2 * lg * (1 + pr ** 2)
    return tot


# ---------------- circle (alpha and conj(alpha) independent)
def window_H(W, M, r, A, B, sites):
    """multilinear coefficient of H_W on the window 'sites', alpha_n = sum c_a A[a]^n, conj alpha_n = sum c_a B[a]^n"""
    zero = [mpf(0)] * (1 << r)
    tot = mpf(0)
    for (al, bl, sg) in ((A, B, -1), (B, A, 1)):
        a = [zero[:] for _ in range(M + 1)]
        b = [zero[:] for _ in range(M + 1)]
        a[0][0] = mpf(1)
        for n in reversed(sites):
            ca = [z ** n if z is not None else mpf(0) for z in al]
            cb = [z ** n if z is not None else mpf(0) for z in bl]
            nb = [None] * (M + 1)
            na = [None] * (M + 1)
            for j in range(M + 1):
                t = lin_apply(ca, a[j], r)
                nb[j] = [t[S] + (b[j - 1][S] if j else 0) for S in range(1 << r)]
                if j:
                    t = lin_apply(cb, b[j - 1], r)
                    na[j] = [a[j][S] + t[S] for S in range(1 << r)]
                else:
                    na[j] = a[j][:]
            a, b = na, nb
        # c_j of log a :  k c_k = k a_k - sum i c_i a_{k-i}
        c = [zero[:] for _ in range(M + 1)]
        for k in range(1, M + 1):
            s = [k * v for v in a[k]]
            for i in range(1, k):
                pr = nmul(c[i], a[k - i], r)
                s = [s[S] - i * pr[S] for S in range(1 << r)]
            c[k] = [v / k for v in s]
        full = (1 << r) - 1
        tot += mpm.fsum(W.get(sg * j, 0) * c[j][full] for j in range(1, M + 1))
    # -W_0 log(1 - alpha conj(alpha)): degree r=2k part (1/k)(alpha conj alpha)^k -> (k!)^2/k * product
    k = r // 2
    pr = [mpf(1)] * 1
    s = mpf(0)
    for n in sites:
        p = mpf(1)
        for a in range(r):
            z = A[a] if A[a] is not None else B[a]
            p *= z ** n
        s += p
    tot += W[0] * mpm.factorial(k) ** 2 / k * s
    return tot


def symbol_circle(W, ph, phb):
    """ph: frequencies of the alpha-factors (alpha_n ~ e^{-i phi n}), phb: of the conj(alpha)-factors"""
    M = max(abs(j) for j in W)
    k = len(ph)
    A = [mpm.expj(-p) for p in ph] + [None] * k
    B = [None] * k + [mpm.expj(p) for p in phb]
    return window_H(W, M, 2 * k, A, B, range(0, M + 1)) - window_H(W, M, 2 * k, A, B, range(1, M + 1))


def slope(f, r, signs):
    out = []
    for _ in range(2):
        eta = [mpf(random.uniform(-1, 1)) for _ in range(r)]
        eta[0] = -signs[0] * mpm.fsum(signs[a] * eta[a] for a in range(1, r))
        v = [f([s * e for e in eta]) for s in (mpf(10) ** -6, mpf(10) ** -7)]
        # below 1e-95 the value is rounding noise of an identically vanishing symbol (e.g. degree 2, sector pi)
        out.append(mpm.inf if abs(v[0]) < mpf(10) ** -95 else mpm.log10(abs(v[0] / v[1])))
    return min(out)


def line_case(m, Acoef, om=(0, 1), label=None, rs=None, need=None):
    print("LINE", label or "A=(4-y^2)^%d, m=%d" % (2 * m, m), flush=True)
    for r in rs or range(2, 2 * m + 2):
        res = []
        for tup in itertools.combinations_with_replacement(om, r):
            f = lambda eta: symbol_line(Acoef, [mpm.expj(mpm.pi * mpf(t) + e) for t, e in zip(tup, eta)])
            res.append((tup, slope(f, r, [1] * r)))
        q = need(r) if need else 4 * m + 4 - 2 * r
        ok = all(s > q - mpf("0.01") for _, s in res)
        print("  r=%d required order %d, measured at the resonant tuples: %s  -> %s" % (r, q, ", ".join("%s:%s" % ("".join("0" if t == 0 else "p" for t in tp), mpm.nstr(s, 5)) for tp, s in res), "OK" if ok else "FAILS"), flush=True)


def circle_case(Omega, m, label, rs):
    W = weight_circle([(o, m) for o in Omega])
    K = len(Omega)
    print("CIRCLE", label, "m=%d" % m, flush=True)
    for r in rs:
        k = r // 2
        res = []
        for t1 in itertools.combinations_with_replacement(range(K), k):
            for t2 in itertools.combinations_with_replacement(range(K), k):
                d = mpm.fsum(Omega[i] for i in t1) - mpm.fsum(Omega[i] for i in t2)
                if abs(mpm.expj(d) - 1) > mpf(10) ** -20:
                    continue
                if (t1, t2) > (t2, t1):
                    continue
                f = lambda eta: symbol_circle(W, [Omega[i] + e for i, e in zip(t1, eta[:k])], [Omega[i] + e for i, e in zip(t2, eta[k:])])
                res.append(((t1, t2), slope(f, r, [1] * k + [-1] * k)))
        q = 2 * m + 2 - r
        ok = all(s > q - mpf("0.01") for _, s in res)
        mn = min(s for _, s in res)
        bad = [tp for tp, s in res if s < q - mpf("0.01")]
        print("  r=%d required order %d, %d resonant tuples, smallest measured order %s -> %s %s" % (r, q, len(res), mpm.nstr(mn, 5), "OK" if ok else "FAILS at", bad if bad else ""), flush=True)


if __name__ == "__main__":
    which = sys.argv[1]
    if which == "circle":
        P2 = 2 * mpm.pi
        circle_case([mpf(0)], 2, "N=1", (2, 4))
        circle_case([mpf(0)], 3, "N=1", (2, 4, 6))
        circle_case([mpf(0), mpm.pi], 2, "N=2", (2, 4))
        circle_case([mpf(0), mpm.pi], 3, "N=2", (2, 4, 6))
        circle_case([mpf(0), P2 / 3, 2 * P2 / 3], 2, "N=3", (2, 4))
        circle_case([mpf(0), P2 / 3, 2 * P2 / 3], 3, "N=3", (2, 4, 6))
        circle_case([mpf(0), mpm.pi / 2], 3, "Omega={0,pi/2} (not a polygon)", (2, 4, 6))
        circle_case([mpf(0), P2 / 3], 3, "Omega={0,2pi/3} (not a polygon)", (2, 4, 6))
    else:
        line_case(1, poly_from_roots_pow([4, 0, -1], 2))
        line_case(2, poly_from_roots_pow([4, 0, -1], 4))
        line_case(3, poly_from_roots_pow([4, 0, -1], 6))
