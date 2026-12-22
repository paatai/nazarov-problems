# Curated by Paata Ivanisvili
"""Hostile audit A, check 5 (optional file constructor_A2.md, Proposition N).

Independent implementation, from the definitions in I.2-I.4, as Taylor series in ball arithmetic at real centres:
  e = sum chi_k beta_k vhat_k,  f,  M = sum p_k chi_k,  psi = M^{-1} sum p_k phi_{k,d_k}/beta_k,  R = f (x) psi.
Checked at many real times in several blocks:
  (1) f - [(A e)' + (I - cS) e] = 0 and <e,psi> = 1, with all derivatives up to the order used;
  (2) log ||R(t)|| / Gamma_j < 0;
  (3) (N2): rho_m = ( ||R^{(m)}(t)|| / (m! max_t||R||) )^{1/m} * T_j stays bounded in m (then the radius of analyticity
      is at least a fixed multiple of T_j).
Usage: python3 check_A2_analytic.py [d] [K] [order]
"""
import sys, math
from flint import arb, arb_series, ctx, fmpq

d0 = int(sys.argv[1]) if len(sys.argv) > 1 else 10
K = arb(int(sys.argv[2])) if len(sys.argv) > 2 else arb(1500)
order = int(sys.argv[3]) if len(sys.argv) > 3 else 14
ctx.prec = 600
ctx.cap = order + 1
c = arb(1) / 8
q = 1 + c / 8
nb = 9
ks = list(range(nb))
Gam = {k: 64 * d0 / c * (1 + arb(k) / 150) for k in ks}          # slowly increasing, ratio in [1,q]
mu = {k: q ** k for k in ks}
T = {k: Gam[k] / mu[k] for k in ks}
for k in ks[:-1]:
    assert T[k + 1] <= T[k] and T[k] <= q * T[k + 1]
d = {k: int((c * Gam[k] / 64).ceil().unique_fmpz()) for k in ks}
tau, sig, th = {0: arb(0)}, {-1: -arb(3) / 8 * T[0]}, {}
for k in ks[:-1]:
    tau[k + 1] = tau[k] + arb(3) / 8 * (T[k] + T[k + 1])
for k in ks:
    sig[k] = tau[k] + arb(3) / 8 * T[k]
    th[k] = (T[k + 1] if k + 1 in T else T[k] / q) / 8
sqpi = arb.pi().sqrt()


def ser(t0):
    return arb_series([t0, 1])


def erfs(S):
    return S.erf()


def Lam(S):
    out = arb_series([0])
    for k in ks:
        out = out + mu[k] * T[k] * sqpi / 2 * ((S - tau[k]) / T[k]).erf()
    return out


def LamN(x):
    return sum((mu[k] * T[k] * sqpi / 2 * ((x - tau[k]) / T[k]).erf() for k in ks), arb(0))


cent = {(k, b): sig[k] + b * th[k] / 2 for k in ks for b in (-1, 0, 1)}
LC = {key: LamN(x) for key, x in cent.items()}


def step(k, b, S, LS):
    """E(w) and E(-w) as series, w = sqrt(K/Gamma_k)(Lambda_k(z)-Lambda_k(sigma_k^b)); small one computed by erfc"""
    w = (K / Gam[k]).sqrt() * (mu[k] * (S - cent[(k, b)]) + LS - LC[(k, b)])
    return (-w).erfc() / 2, w.erfc() / 2


def tanhs(Y):
    E2 = (2 * Y).exp()
    return (E2 - 1) / (E2 + 1)


def logcosh(Y):
    # log cosh Y = |Y| + log((1+exp(-2|Y|))/2), sign fixed by the centre
    sg = 1 if Y[0] >= 0 else -1
    return sg * Y + (((-2 * sg * Y).exp() + 1) / 2).log()


def logell(k, S):
    return -mu[k] * (S - tau[k]) - mu[k] * c * T[k] / 6 * logcosh(3 * (S - tau[k]) / T[k])


def logellN(k, x):
    S = arb_series([x])
    return logell(k, S)[0]


loga = {0: arb(0)}
for k in ks[:-1]:
    loga[k + 1] = loga[k] + logellN(k, sig[k]) - logellN(k + 1, sig[k])


def ghat(k, S):
    """(c mu)^{-i} g^{(i)}/g by the recursion  G_{i+1} = (c mu)^{-1} G_i' + (g'/(c mu g)) G_i,  g'/g = -(c mu/2) tanh.
    A derivative costs one order, so the series are started with extra length."""
    old = ctx.cap
    ctx.cap = order + 1 + d[k] + 1
    Sx = arb_series([S[0], 1])
    r = -tanhs(3 * (Sx - tau[k]) / T[k]) / 2
    G = arb_series([1])
    out = [G]
    for i in range(d[k]):
        G = G.derivative() / (c * mu[k]) + r * G
        out.append(G)
    ctx.cap = old
    return [arb_series([x[m] for m in range(old)]) for x in out]


def pieces(t0, j):
    S = ser(t0)
    LS = Lam(S)
    ref = loga[j] + logellN(j, t0)
    st = {(k, b): step(k, b, S, LS) for k in ks for b in (-1, 0, 1)}
    e, f, psi = {}, {}, {}
    M = arb_series([0])
    for k in ks:
        on, onc = (st[(k - 1, -1)] if k > 0 else (arb_series([1]), arb_series([0])))
        offc = st[(k, 1)][1]                       # 1 - E_k^+
        chi = on * offc
        lb = loga[k] + logell(k, S) - ref
        beta = lb.exp()
        gh = ghat(k, S)
        cb = chi * beta
        dchi_b = chi.derivative() * beta / mu[k]
        e[k] = [cb * gh[d[k] - i] for i in range(1, d[k] + 1)]
        f[k] = [dchi_b * gh[d[k] - i] for i in range(1, d[k] + 1)]
        f[k][0] = f[k][0] + c * cb * gh[d[k]]
        # p_k = E_{k-1}^0 - E_k^0, computed from the small tails
        if k == 0:
            p = st[(0, 0)][1]
        elif t0 >= sig[k]:
            p = st[(k, 0)][1] - st[(k - 1, 0)][1]
        else:
            p = st[(k - 1, 0)][0] - st[(k, 0)][0]
        psi[k] = p * (-lb).exp()
        M = M + p * chi
    return e, f, {k: v / M for k, v in psi.items()}, M


def nrm(series, m):
    tot = arb(0)
    for S in series:
        u = S[m].abs_upper()
        tot += u * u
    return float(tot.abs_upper().sqrt().log()) if tot > 0 else float("-inf")


worst_res = -1e9
worst_R = -1e9
rates = [0.0] * order
print("d=%d..%d Gamma=%.0f..%.0f K=%.0f" % (d[0], d[nb - 1], float(Gam[0]), float(Gam[nb - 1]), float(K)))
for j in range(2, 6):
    pts = []
    for u in ("0.001", "0.06", "0.12", "0.2", "0.35", "0.5", "0.65", "0.8", "0.88", "0.94", "0.999"):
        pts.append(sig[j - 1] + (sig[j] - sig[j - 1]) * arb(u))
    pts += [sig[j] - th[j] * arb(u) for u in ("1.0", "0.75", "0.5", "0.3", "0.25", "0.2", "0.1")]
    pts += [sig[j - 1] + th[j - 1] * arb(u) for u in ("1.0", "0.75", "0.5", "0.3", "0.25", "0.2", "0.1")]
    maxlogR, data = -1e9, []
    for t0 in pts:
        e, f, psi, M = pieces(t0, j)
        # (1) identity
        res = []
        for k in ks:
            for i in range(d[k]):
                r = e[k][i].derivative() / mu[k] + e[k][i] - f[k][i]
                if i > 0:
                    r = r - c * e[k][i - 1]
                res.append(r)
        alle = [x for v in e.values() for x in v]
        allf = [x for v in f.values() for x in v]
        for m in range(order - 1):
            worst_res = max(worst_res, nrm(res, m) - max(nrm(alle, m), nrm(allf, m)))
        one = arb_series([0])
        for k in ks:
            one = one + e[k][-1] * psi[k]
        assert abs(one[0] - 1) < arb(10) ** (-60) and all(abs(one[m]) < arb(10) ** (-50) for m in range(1, order - 1)), one
        # (2),(3): Taylor coefficients of R = f (x) psi, Frobenius norm bounded by the convolution of norms;
        # we use the exact double sum  ||coefficient||_F^2 = sum_{a,b} | sum_l f_a[l] psi_b[m-l] |^2
        lr = []
        for m in range(order - 1):
            tot = arb(0)
            for fa in allf:
                for pb in psi.values():
                    s = arb(0)
                    for l in range(m + 1):
                        s += fa[l] * pb[m - l]
                    u = s.abs_upper()
                    tot += u * u
            lr.append(float(tot.sqrt().log()) if tot > 0 else -1e9)
        data.append(lr)
        maxlogR = max(maxlogR, lr[0])
    worst_R = max(worst_R, maxlogR / float(Gam[j]))
    for lr in data:
        for m in range(1, order - 1):
            rates[m] = max(rates[m], math.exp((lr[m] - maxlogR) / m) * float(T[j]))
    print("  block j=%d: max log||R(t)|| = %.2f = %.5f Gamma_j" % (j, maxlogR, maxlogR / float(Gam[j])))
print("worst log(relative residual) of (Ae)'+(I-cS)e = f, all derivatives of order < %d: %.1f" % (order - 1, worst_res))
print("max over blocks of log||R||/Gamma_j: %.5f (must be negative)" % worst_R)
print("(N2): T_j (||R^(m)||/(m! max||R||))^{1/m}, m=1..: " + " ".join("%.0f" % x for x in rates[1:order - 1]))
