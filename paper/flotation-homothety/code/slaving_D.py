"""Evidence for the missing lemma (T2a') of constructor_D.md, section 8.3 (numerical only, not a proof).

N_lam(f) = Phi_lam(1+f) - Phi_lam(1) - L_lam f, and the conjectured tame bound is
    ||N_lam(f)'''|| <= C_N (d_3 + d_2/lam)(d_2 + d_1/lam),     d_j = ||f||_{C^j} (sum of sup norms).
For several families of f with d_3 = gamma we report, as lam -> 0,
  Rq  = ||Q'''|| / rhs, where Q = (1/2) D^2 Phi_lam(1)[f,f] is computed exactly from the bilinear symbol b(j,l)
        of Lemma D.10 (no round-off amplification), and
  Rnl = ||N'''|| / rhs from the nonlinear Phi (code_B/nb.py), with the spectrum of N truncated at |k| <= 4M
        (M = largest mode of f); 'noise' is the size of the third derivative of the spectrum in 4M < |k| <= 8M,
        where N has no content above round-off.  Rnl is shown only when noise < signal/10.
Round-off in Phi (~1e-16) is multiplied by k^3 in N''', which is why the exact quadratic part is needed for
high-frequency families.
"""
import sys
import os
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_B'))
from nb import Body, m_k  # noqa: E402

out = []


def say(s):
    print(s, flush=True)
    out.append(s)


NG = 2048
tt = np.arange(NG) * np.pi / NG
tf = np.linspace(0, np.pi, 16384, endpoint=False)


def bsym_vec(J, L, lam):
    b0 = np.arcsin(lam)
    c = np.cos(b0)
    K = J + L
    ip = lambda n: 1j ** (np.mod(n, 4))  # noqa: E731
    first = (ip(J) * np.cos(J * b0) + ip(L) * np.cos(L * b0) - ip(K) * np.cos(K * b0) - lam ** 2) / c
    Ks = np.where(K == 0, 1, K)
    sec = np.where(K == 0, (J * L + 1) * b0 / lam, ip(K) * (J * L + 1) * np.sin(K * b0) / (Ks * lam))
    return first + sec


def phi_chunked(B, lam, t, chunk=256):
    return np.concatenate([B.Phi(lam, t[i:i + chunk]) for i in range(0, len(t), chunk)])


def dnorms(B):
    s = [np.max(np.abs(B.h(tf, d) - (1.0 if d == 0 else 0.0))) for d in range(4)]
    return np.cumsum(s)


def spec_third(c, kcut_lo, kcut_hi):
    """sup of the third derivative of the part of a pi-periodic grid function with kcut_lo < |k| <= kcut_hi."""
    m = np.fft.fftfreq(NG, d=1.0 / NG)
    k = 2 * m
    mask = (np.abs(k) > kcut_lo) & (np.abs(k) <= kcut_hi)
    return np.max(np.abs(np.fft.ifft(np.where(mask, c * (1j * k) ** 3, 0)).real))


def quad_third(coef, lam):
    ks, fh = [], []
    for k, (a, b) in coef.items():
        ks += [k, -k]
        fh += [(a - 1j * b) / 2, (a + 1j * b) / 2]
    ks, fh = np.array(ks), np.array(fh)
    J, L = np.meshgrid(ks, ks, indexing='ij')
    W = 0.5 * bsym_vec(J, L, lam) * np.outer(fh, fh)
    Kmax = 2 * ks.max()
    Qk = np.zeros(2 * Kmax + 1, complex)
    np.add.at(Qk, (J + L).ravel() + Kmax, W.ravel())
    kk = np.arange(-Kmax, Kmax + 1)
    th = np.linspace(0, np.pi, 8192, endpoint=False)
    vals = np.zeros(len(th))
    nz = np.nonzero(np.abs(Qk) > 0)[0]
    for i in nz:
        vals += (((1j * kk[i]) ** 3) * Qk[i] * np.exp(1j * kk[i] * th)).real
    return np.max(np.abs(vals))


def run(coef, lam, gamma, nonlinear=True):
    d = dnorms(Body(coef))
    s = gamma / d[3]
    coef = {k: (a * s, b * s) for k, (a, b) in coef.items()}
    B = Body(coef)
    d = dnorms(B)
    rhs = (d[3] + d[2] / lam) * (d[2] + d[1] / lam)
    q3 = quad_third(coef, lam)
    res = dict(d=d, rhs=rhs, q3=q3, Rq=q3 / rhs)
    if nonlinear:
        M = max(coef)
        Phi = phi_chunked(B, lam, tt)
        Phi1 = (lam * np.cos(np.arcsin(lam)) + np.arcsin(lam)) / (2 * lam)
        L = np.zeros(NG)
        for k, (a, b) in coef.items():
            L += m_k(lam, k) * (a * np.cos(k * tt) + b * np.sin(k * tt))
        c = np.fft.fft(Phi - Phi1 - L)
        n3 = spec_third(c, 0, 4 * M)
        noise = spec_third(c, 4 * M, 8 * M)
        res.update(n3=n3, noise=noise)
    return res


rng = np.random.default_rng(20261209)
gamma = 0.01
lams = [0.2, 0.1, 0.05, 0.025, 0.0125]


def even(x):
    return int(2 * max(2, round(x / 2)))


families = [
    ('low (modes 4..12, random)', lambda lam: {k: tuple(rng.normal(size=2) / k ** 3) for k in range(4, 13, 2)}),
    ('low+high pair (4 and K = 1/lam)', lambda lam: {4: (1.0 / 64, 0.0), even(1 / lam): (1.0 / even(1 / lam) ** 3, 0.0)}),
    ('low+high pair (4 and K = pi/lam)', lambda lam: {4: (1.0 / 64, 0.0), even(np.pi / lam): (1.0 / even(np.pi / lam) ** 3, 0.0)}),
    ('high+high pair (K = 1/lam, K+6)', lambda lam: {even(1 / lam): (1.0, 0.0), even(1 / lam) + 6: (1.0, 0.0)}),
    ('high+high pair (K = 3/lam, K-6)', lambda lam: {even(3 / lam): (1.0, 0.0), even(3 / lam) - 6: (1.0, 0.0)}),
    ('high+high pair (K = 3/lam, 2K-6)', lambda lam: {even(3 / lam): (1.0, 0.0), 2 * even(3 / lam) - 6: (0.125, 0.0)}),
    ('broadband (modes 4..3/lam, ~k^-3.5)', lambda lam: {k: tuple(rng.normal(size=2) / k ** 3.5) for k in range(4, even(3 / lam) + 1, 2)}),
    ('broadband (modes 4..3/lam, ~k^-3)', lambda lam: {k: tuple(rng.normal(size=2) / k ** 3) for k in range(4, even(3 / lam) + 1, 2)}),
]

say("=" * 118)
say("(T2a') test, gamma = d_3 = %.3g.  rhs = (d3 + d2/lam)(d2 + d1/lam).  Rq = ||Q'''||/rhs (exact quadratic part, Lemma D.10);" % gamma)
say("Rnl = ||N'''||/rhs (nonlinear, spectrum cut at 4M), shown when noise < signal/10; rel = | ||N'''|| - ||Q'''|| | / ||Q'''||")
maxRq = 0.0
for name, mk in families:
    say("-" * 118)
    say("family: " + name)
    say("   lam      d1          d2          rhs         ||Q'''||    Rq         ||N'''||    noise       Rnl        rel")
    for lam in lams:
        coef = mk(lam)
        nonlin = max(coef) <= 512
        r = run(coef, lam, gamma, nonlinear=nonlin)
        maxRq = max(maxRq, r['Rq'])
        d = r['d']
        if nonlin and r['noise'] < 0.1 * r['n3']:
            tail = "%.4e  %.2e    %.4e   %.1e" % (r['n3'], r['noise'], r['n3'] / r['rhs'], abs(r['n3'] - r['q3']) / r['q3'])
        elif nonlin:
            tail = "%.4e  %.2e    (round-off dominated)" % (r['n3'], r['noise'])
        else:
            tail = "(not computed)"
        say("   %-7.4f  %.3e   %.3e   %.3e   %.3e   %.4e   %s" % (lam, d[1], d[2], r['rhs'], r['q3'], r['Rq'], tail))
say("=" * 118)
say("max Rq over all families and lam = %.4f.  (T2a') predicts that Rq and Rnl stay bounded as lam -> 0." % maxRq)
open(__file__.replace('.py', '_output.txt'), 'w').write("\n".join(out) + "\n")
