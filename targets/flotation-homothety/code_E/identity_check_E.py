"""Constructor E, numerical checks (evidence only, not part of any proof).

(1) Key identity:  Phi_lam' = (1/2) ell(theta, lam h) h' + (1/(4 lam)) [R(tau+) - R(tau-)],  R = h^2 + h'^2,
    tau-(theta) = beta_+(theta, lam h(theta)), tau+(theta) = beta_+(theta, -lam h(theta)).
    Compared with spectral differentiation of Phi_lam computed by quadrature (code_B/nb.py).
(2) Closed formula for Phi_lam''' (second derivative of the identity, using tau', tau'', B', B'' of section 2 of
    constructor_E.md) compared with spectral third derivatives of Phi_lam (moderate frequencies only).
"""
import sys
import os
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_B'))
from nb import Body  # noqa: E402

out = []


def say(s):
    print(s, flush=True)
    out.append(s)


def endpoint_data(B, theta, lam, eps):
    """tau = beta_+(theta, eps*lam*h(theta)) and its derivatives; returns dict."""
    h0, h1, h2, h3 = (B.h(theta, d) for d in range(4))
    u, u1, u2 = eps * lam * h0, eps * lam * h1, eps * lam * h2
    tau = B.beta_plus(theta, u)
    a = tau - theta
    C, S = np.cos(a), np.sin(a)
    f1, f2, f3 = B.h(tau, 1), B.h(tau, 2), B.h(tau, 3)       # h' = f' etc. at tau
    rho, rho1 = B.r(tau), B.r(tau, 1)
    Bv = B.h(tau) * S + f1 * C                                 # b(theta, u)
    n = f1 * C - f2 * S - u1
    d = rho * S
    T = n / d                                                  # tau' - 1
    taup = 1 + T
    n1 = f2 * C - f3 * taup * S - f1 * S * T - u2
    d1 = rho1 * taup * S + rho * C * T
    taupp = (n1 - T * d1) / d
    Bp = (f1 - u1 * C) / S
    Bpp = (f2 * taup - u2 * C + u1 * S * T) / S - (f1 - u1 * C) * C * T / S ** 2
    R = B.h(tau) ** 2 + f1 ** 2
    R1 = 2 * f1 * rho
    R2 = 2 * f2 * rho + 2 * f1 * rho1
    return dict(tau=tau, taup=taup, taupp=taupp, B=Bv, Bp=Bp, Bpp=Bpp, R=R, R1=R1, R2=R2,
                h0=h0, h1=h1, h2=h2, h3=h3)


def phi_derivs_formula(B, theta, lam):
    m = endpoint_data(B, theta, lam, +1)    # tau-
    p = endpoint_data(B, theta, lam, -1)    # tau+
    ell, ellp, ellpp = m['B'] + p['B'], m['Bp'] + p['Bp'], m['Bpp'] + p['Bpp']
    h1, h2, h3 = m['h1'], m['h2'], m['h3']
    phi1 = 0.5 * ell * h1 + (p['R'] - m['R']) / (4 * lam)
    phi3 = (0.5 * ellpp * h1 + ellp * h2 + 0.5 * ell * h3
            + (p['R2'] * p['taup'] ** 2 + p['R1'] * p['taupp'] - m['R2'] * m['taup'] ** 2 - m['R1'] * m['taupp']) / (4 * lam))
    return phi1, phi3


def spectral_deriv(vals, order):
    NG = len(vals)
    k = 2 * np.fft.fftfreq(NG, d=1.0 / NG)    # pi-periodic grid
    return np.fft.ifft(np.fft.fft(vals) * (1j * k) ** order).real


if __name__ == '__main__':
    NG = 512
    tt = np.arange(NG) * np.pi / NG
    rng = np.random.default_rng(7)
    say("check (1) identity for Phi' and (2) closed formula for Phi''' against spectral derivatives of quadrature Phi")
    say("  body                         lam     max|Phi'_formula - Phi'_spec|   max|Phi'''_formula - Phi'''_spec|   max|Phi'''|")
    for trial in range(6):
        K = [4, 6, 8, 10, 12, 14, 16, 18, 20][: 3 + trial]
        coef = {k: tuple(0.02 * rng.normal(size=2) / k ** 2.5) for k in K}
        B = Body(coef)
        for lam in [0.4, 0.1]:
            Phi = np.concatenate([B.Phi(lam, tt[i:i + 128]) for i in range(0, NG, 128)])
            s1, s3 = spectral_deriv(Phi, 1), spectral_deriv(Phi, 3)
            f1, f3 = phi_derivs_formula(B, tt, lam)
            say("  modes up to %-3d                %-5.2f   %.3e                       %.3e                          %.3e"
                % (K[-1], lam, np.max(np.abs(f1 - s1)), np.max(np.abs(f3 - s3)), np.max(np.abs(s3))))
    open(__file__.replace('.py', '_output.txt'), 'w').write("\n".join(out) + "\n")
