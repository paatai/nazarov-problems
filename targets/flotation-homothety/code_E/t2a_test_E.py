"""Constructor E: numerical test of the tame bound for N_lam(f)''' (evidence only).

N''' is computed from the closed formula of Lemma E.2 (section 2 of constructor_E.md):
  N''' = (I) + (II) + (III),
  (I)   = (1/2) ell'' f' + ell' f'' + (1/2)(ell - 2 cos b0) f''',
  (II)  = (1/(2 lam)) sum_{+-} +-[ f''(tau) tau'^2 + f'(tau) tau'' - f''(tau0) ],
  (III) = (1/(4 lam)) sum_{+-} +-[ q''(tau) tau'^2 + q'(tau) tau'' ],   q = f^2 + f'^2,
with tau = tau^{+-}(theta), tau0 = theta + pi/2 +- b0.  No spectral differentiation of Phi is used, so there is no
round-off amplification.  For moderate frequencies the formula is also compared with spectral derivatives of
Phi_lam(1+f) - Phi_lam(1) - L_lam f (code_B/nb.py quadrature).
Reported ratios:
  RD = ||N'''|| / [(d3 + d2/lam)(d2 + d1/lam)]          (constructor D's (T2a'))
  RE = ||N'''|| / [(d1 d3 + d2^2)/lam]                   (the form proved here, up to lower-order terms)
"""
import sys
import os
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_B'))
from nb import Body, m_k  # noqa: E402
from identity_check_E import endpoint_data  # noqa: E402

out = []


def say(s):
    print(s, flush=True)
    out.append(s)


def N3_formula(B, theta, lam):
    b0 = np.arcsin(lam)
    m = endpoint_data(B, theta, lam, +1)    # tau-
    p = endpoint_data(B, theta, lam, -1)    # tau+
    ell, ellp, ellpp = m['B'] + p['B'], m['Bp'] + p['Bp'], m['Bpp'] + p['Bpp']
    f1, f2, f3 = m['h1'], m['h2'], m['h3']
    I = 0.5 * ellpp * f1 + ellp * f2 + 0.5 * (ell - 2 * np.cos(b0)) * f3
    II = 0.0
    III = 0.0
    for d, sgn, t0 in ((p, +1, theta + np.pi / 2 + b0), (m, -1, theta + np.pi / 2 - b0)):
        tau = d['tau']
        g0, g1, g2, g3 = (B.h(tau, k) - (1.0 if k == 0 else 0.0) for k in range(4))
        II = II + sgn * (g2 * d['taup'] ** 2 + g1 * d['taupp'] - B.h(t0, 2))
        q1 = 2 * g1 * (g0 + g2)
        q2 = 2 * g2 * (g0 + g2) + 2 * g1 * (g1 + g3)
        III = III + sgn * (q2 * d['taup'] ** 2 + q1 * d['taupp'])
    return I + II / (2 * lam) + III / (4 * lam), I, II / (2 * lam), III / (4 * lam)


tf = np.linspace(0, np.pi, 16384, endpoint=False)


def dnorms(B):
    s = [np.max(np.abs(B.h(tf, d) - (1.0 if d == 0 else 0.0))) for d in range(4)]
    return np.cumsum(s)


def spectral_N3(B, coef, lam, NG):
    tt = np.arange(NG) * np.pi / NG
    Phi = np.concatenate([B.Phi(lam, tt[i:i + 128]) for i in range(0, NG, 128)])
    Phi1 = (lam * np.cos(np.arcsin(lam)) + np.arcsin(lam)) / (2 * lam)
    L = np.zeros(NG)
    for k, (a, b) in coef.items():
        L += m_k(lam, k) * (a * np.cos(k * tt) + b * np.sin(k * tt))
    k = 2 * np.fft.fftfreq(NG, d=1.0 / NG)
    return tt, np.fft.ifft(np.fft.fft(Phi - Phi1 - L) * (1j * k) ** 3).real


rng = np.random.default_rng(20261210)


def even(x):
    return int(2 * max(2, round(x / 2)))


families = [
    ('low (modes 4..12, random)', lambda lam: {k: tuple(rng.normal(size=2) / k ** 3) for k in range(4, 13, 2)}),
    ('low+high (4 and K = 1/lam)', lambda lam: {4: (1.0 / 64, 0.0), even(1 / lam): (1.0 / even(1 / lam) ** 3, 0.0)}),
    ('low+high (4 and K = pi/lam)', lambda lam: {4: (1.0 / 64, 0.0), even(np.pi / lam): (1.0 / even(np.pi / lam) ** 3, 0.0)}),
    ('high+high (K = 1/lam, K+6)', lambda lam: {even(1 / lam): (1.0, 0.0), even(1 / lam) + 6: (1.0, 0.0)}),
    ('high+high (K = 3/lam, K-6)', lambda lam: {even(3 / lam): (1.0, 0.0), even(3 / lam) - 6: (1.0, 0.0)}),
    ('high+high (K = 3/lam, 2K-6)', lambda lam: {even(3 / lam): (1.0, 0.0), 2 * even(3 / lam) - 6: (0.125, 0.0)}),
    ('broadband 4..3/lam, ~k^-3.5', lambda lam: {k: tuple(rng.normal(size=2) / k ** 3.5) for k in range(4, even(3 / lam) + 1, 2)}),
    ('broadband 4..3/lam, ~k^-3', lambda lam: {k: tuple(rng.normal(size=2) / k ** 3) for k in range(4, even(3 / lam) + 1, 2)}),
    ('low+high (2 and K = 1/lam)', lambda lam: {2: (0.25, 0.0), even(1 / lam): (1.0 / even(1 / lam) ** 3, 0.0)}),
    ('single high (K = 1/lam)', lambda lam: {even(1 / lam): (1.0, 0.0)}),
]

if __name__ == '__main__':
    gamma = 0.01
    lams = [0.2, 0.1, 0.05, 0.025, 0.0125, 0.00625]
    say("N''' from the closed formula; d3 = gamma = %.3g. RD = ||N'''||/[(d3+d2/lam)(d2+d1/lam)], RE = ||N'''||/[(d1 d3 + d2^2)/lam]" % gamma)
    say("check = max|N'''_formula - N'''_spectral| / ||N'''|| (moderate frequencies only)")
    maxRD, maxRE = 0.0, 0.0
    for name, mk in families:
        say("-" * 110)
        say("family: " + name)
        say("   lam       d1          d2          ||N'''||    ||(I)||     ||(II)||    ||(III)||   RD        RE        check")
        for lam in lams:
            coef = mk(lam)
            d = dnorms(Body(coef))
            s = gamma / d[3]
            coef = {k: (a * s, b * s) for k, (a, b) in coef.items()}
            B = Body(coef)
            d = dnorms(B)
            M = max(coef)
            NG = max(4096, 64 * M)
            th = np.arange(NG) * np.pi / NG
            N3, I, II, III = N3_formula(B, th, lam)
            n3 = np.max(np.abs(N3))
            RD = n3 / ((d[3] + d[2] / lam) * (d[2] + d[1] / lam))
            RE = n3 / ((d[1] * d[3] + d[2] ** 2) / lam)
            maxRD, maxRE = max(maxRD, RD), max(maxRE, RE)
            chk = ''
            if M <= 40:
                tt, N3s = spectral_N3(B, coef, lam, 1024)
                N3f = N3_formula(B, tt, lam)[0]
                chk = '%.1e' % (np.max(np.abs(N3f - N3s)) / n3)
            say("   %-8.5f  %.3e   %.3e   %.3e   %.3e   %.3e   %.3e   %.4f    %.4f    %s"
                % (lam, d[1], d[2], n3, np.max(np.abs(I)), np.max(np.abs(II)), np.max(np.abs(III)), RD, RE, chk))
    say("=" * 110)
    say("max RD = %.4f, max RE = %.4f over all families and lam" % (maxRD, maxRE))
    open(__file__.replace('.py', '_output.txt'), 'w').write("\n".join(out) + "\n")
