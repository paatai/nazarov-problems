"""Audit of claim 16 (constructor §17.2): sign of the even-degree real covariance for the toric family, in high precision.

X = CP^1, L = O(1), h = exp(-phi), phi(z) = log(1+|z|^2) + b|z|^2/(1+|z|^2), |b| < 1.  dv = omega, whose density in
t = |z|^2 is proportional to q(t) = ((1+b) + (1-b)t)/(1+t)^3.  m_k = int_0^oo t^k e^{-d Psi(t)} q(t) dt (Psi = phi as a
function of t), w_k = 1/m_k.  For even d and real points with affine coordinates x, y (h-unit real frames), the real
covariance is a positive factor times P(xy), P(t) = sum_k w_k t^k.  So the covariance takes a negative value somewhere
iff P < 0 somewhere on t < 0.  For b = 0, P(t) = const (1+t)^d.

The double-precision scan of the constructor cannot see the sign where |P| / sum_k w_k |t|^k is below 1e-16.  Here the
moments are computed with mpmath at 60 digits and P is evaluated on t = -e^s, s in [-8, 8], step 1/400, at 60 digits;
the ratio r(t) = P(t) / sum_k w_k |t|^k is reported at its minimum, together with the real negative roots of P.
Run: nice -n 10 python3 sign_highprec.py   (single thread)
"""
import os
import mpmath as mp

mp.mp.dps = 60


def moments(d, b):
    b = mp.mpf(b)

    def integrand(k):
        def f(t):
            return t**k * mp.exp(-d * (mp.log1p(t) + b * t / (1 + t))) * ((1 + b) + (1 - b) * t) / (1 + t) ** 3
        return f

    out = []
    for k in range(d + 1):
        tpk = mp.mpf(k) / max(d - k, 1)
        pts = [0, tpk / 4, tpk, 4 * tpk + 1, mp.inf] if k > 0 else [0, 1, mp.inf]
        out.append(mp.quad(integrand(k), pts))
    return out


def scan(d, b):
    m = moments(d, b)
    w = [1 / mk for mk in m]
    best = None
    sgn_prev = None
    roots = []
    s_prev = None
    n = 6400
    for i in range(n + 1):
        s = mp.mpf(-8) + mp.mpf(16) * i / n
        t = -mp.exp(s)
        terms = [wk * t**k for k, wk in enumerate(w)]
        P = mp.fsum(terms)
        A = mp.fsum(abs(x) for x in terms)
        r = P / A
        if best is None or r < best[0]:
            best = (r, t)
        sg = mp.sign(P)
        if sgn_prev is not None and sg != sgn_prev:
            roots.append((float(-mp.exp(s_prev)), float(t)))
        sgn_prev, s_prev = sg, s
    return best, roots


def main():
    lines = ["b d  min_{t<0} P(t)/sum|terms|  at t  sign-change brackets of P on t<0 (60-digit arithmetic)"]
    for b in (0.0, 0.5, 0.9, -0.9, -0.6):
        for d in (8, 16, 32, 64):
            (r, t), roots = scan(d, b)
            br = "; ".join("[%.5f,%.5f]" % rt for rt in roots) if roots else "none"
            lines.append("%5.2f %3d  %s  %.6f  %s" % (b, d, mp.nstr(r, 6), float(t), br))
            print(lines[-1], flush=True)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sign_highprec_out.txt"), "w") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
