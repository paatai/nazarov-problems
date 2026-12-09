#!/usr/bin/env python3
"""Hostile audit C: Theorem C6 identity for a NON-atomic self-similar cell.
Paper numbering (version 3): Theorem S (C6) and the energy identity in its proof, Section 10.  Evidence only.

nu = t^{kappa-1} (1 + a cos(2 pi log t / eps)) dt on (0,inf), eps = log lam, |a|<1: lam-self-similar of exponent kappa,
rho = (1 + a cos(2 pi y/eps)) dy on T = R/eps Z.  The proof of Theorem C6 predicts, for t = e^x,
  E(t) = W(lam t) - W(t) = e^{(kappa-beta)x} (lam^{kappa-beta}-1) [ H(kappa) + a Re( H(kappa + 2 pi i/eps) e^{2 pi i x/eps} ) ].
We compute E(t) by direct quadrature of int [k(lam t - tau) - k(t - tau)] dnu(tau) (tau = e^y) and compare.
Also: Q = int_{[1,lam)} t^{beta-2kappa} E dnu = (lam^{kappa-beta}-1)[eps H(kappa) + a^2 (eps/2) Re H(kappa+2 pi i/eps)].
"""
import mpmath as mp

mp.mp.dps = 30


def k(x, b):
    if x == 0:
        return mp.mpf(0)
    return mp.sign(x) * abs(x) ** (-b)


def H(b, z):
    cb = 2 * mp.cos(mp.pi * b / 2) * mp.gamma(1 - b)
    return cb * mp.gamma(z) * mp.gamma(b - z) * mp.rgamma(b / 2 - z) * mp.rgamma(1 + z - b / 2)


def kdiff(b, lam, t, tau):
    """k(lam t - tau) - k(t - tau), cancellation-free for tau > lam t."""
    if tau > lam * t:
        return -(tau - t) ** (-b) * mp.expm1(-b * mp.log1p(-(lam - 1) * t / (tau - t)))
    return k(lam * t - tau, b) - k(t - tau, b)


def E_direct(b, lam, kap, a, t):
    eps = mp.log(lam)
    om = 2 * mp.pi / eps
    f = lambda y: kdiff(b, lam, t, mp.e ** y) * mp.e ** (kap * y) * (1 + a * mp.cos(om * y))
    y0, y1 = mp.log(t), mp.log(lam * t)
    W = 32
    ylo, yhi = y0 - W, y1 + W
    pts = [ylo]
    y = ylo
    while y < y0 - 1:
        y += eps / 2
        pts.append(min(y, y0 - 1))
    pts += [y0 - mp.mpf('0.1'), y0, (y0 + y1) / 2, y1, y1 + mp.mpf('0.1'), y1 + 1]
    y = y1 + 1
    while y < yhi:
        y = min(y + eps / 2, yhi)
        pts.append(y)
    pts = sorted(set(pts))
    val = mp.quad(f, pts)
    # analytic tails (relative error O(e^-W)): tau << t: kdiff ~ (lam t)^-b - t^-b ; tau >> lam t: kdiff ~ -b(lam-1) t tau^{-b-1}
    A = (lam * t) ** (-b) - t ** (-b)
    lo = A * (mp.e ** (kap * ylo) / kap + a * mp.re(mp.e ** ((kap + 1j * om) * ylo) / (kap + 1j * om)))
    c = kap - b - 1
    Bc = -b * (lam - 1) * t
    hi = Bc * (-mp.e ** (c * yhi) / c - a * mp.re(mp.e ** ((c + 1j * om) * yhi) / (c + 1j * om)))
    return val + lo + hi


def E_pred(b, lam, kap, a, t):
    eps = mp.log(lam)
    x = mp.log(t)
    return mp.e ** ((kap - b) * x) * (lam ** (kap - b) - 1) * (H(b, mp.mpf(kap)) + a * mp.re(H(b, mp.mpc(kap, 2 * mp.pi / eps)) * mp.e ** (2j * mp.pi * x / eps)))


if __name__ == "__main__":
    out = ["# selfsim_direct.py (hostile audit C), mp.dps=30, cancellation-free kernel difference, analytic tails beyond 32 log-units"]
    b = mp.mpf('0.5')
    for lam, kap, a in [(2, '0.9', '0.6'), (3, '1.25', '0.6'), (2, '1.25', '0'), (2, '1.4', '-0.5')]:
        lam, kap, a = mp.mpf(lam), mp.mpf(kap), mp.mpf(a)
        for t in ['1', '1.3', '1.7']:
            t = mp.mpf(t) if lam == 2 else mp.mpf(t) * 1.5
            ed, ep = E_direct(b, lam, kap, a, t), E_pred(b, lam, kap, a, t)
            out.append(f"beta={b} lam={lam} kappa={kap} a={a} t={mp.nstr(t,4)}: E direct={mp.nstr(ed,14)} predicted={mp.nstr(ep,14)} diff={mp.nstr(ed-ep,3)}")
    # sign of Q for kappa in (beta,1+beta/2]
    for lam in [mp.mpf(2), mp.mpf(5)]:
        eps = mp.log(lam)
        for kap in [mp.mpf('0.6'), mp.mpf('1.0'), mp.mpf('1.25')]:
            Q = (lam ** (kap - b) - 1) * (eps * H(b, kap) + mp.mpf('0.36') * eps / 2 * mp.re(H(b, mp.mpc(kap, 2 * mp.pi / eps))))
            out.append(f"Q(a=0.6) lam={lam} kappa={kap}: {mp.nstr(Q,10)} (>0 predicted)")
    print("\n".join(out))
