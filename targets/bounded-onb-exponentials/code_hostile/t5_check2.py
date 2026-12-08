"""Follow-up to t5_check.py.

(1') Verblunsky coefficients of the claimed density, extracted in mpmath (dps 400) by the monic Szego recursion on a
     Gauss-Legendre discretisation in phi (theta = pi + beta cos phi); the double-precision extraction in t5_check.py is
     unstable (cancellation of order rho^n).  Also: Gram matrix of recursion polynomials, n < 300, double precision.
(4') Weight bounds of Lemma 5.5 with cancellation-free formulas:
     1 - a = 2 sin^2(3 delta/8),  s^2 - a^2 = sin((beta+psi)/2) sin((beta-psi)/2).
(5') Arnoldi basis in x (t5_check.py (5)) vs recursion basis: max_n || |u_n| - |phi_n(z(x))| ||_inf on a grid of I.
"""
import numpy as np
import mpmath as mp

out = []
def pr(*s):
    line = " ".join(str(x) for x in s)
    print(line, flush=True)
    out.append(line)

pr("(1') mpmath extraction of alpha_n, dps=400, Gauss-Legendre m=400 in phi")
mp.mp.dps = 400
xs, ws = None, None
def gl(m):
    # Gauss-Legendre nodes on [-1,1] via mpmath
    import mpmath
    nodes = []
    for k in range(1, m + 1):
        x = mp.cos(mp.pi * (k - mp.mpf(1) / 4) / (m + mp.mpf(1) / 2))
        for _ in range(100):
            p0, p1 = mp.mpf(1), x
            for j in range(2, m + 1):
                p0, p1 = p1, ((2 * j - 1) * x * p1 - (j - 1) * p0) / j
            dp = m * (x * p1 - p0) / (x * x - 1)
            dx = p1 / dp
            x -= dx
            if abs(dx) < mp.mpf(10) ** (-mp.mp.dps + 20):
                break
        p0, p1 = mp.mpf(1), x
        for j in range(2, m + 1):
            p0, p1 = p1, ((2 * j - 1) * x * p1 - (j - 1) * p0) / j
        dp = m * (x * p1 - p0) / (x * x - 1)
        nodes.append((x, 2 / ((1 - x * x) * dp * dp)))
    return nodes

M_NODES = 400
nodes = gl(M_NODES)
for delta in [mp.mpf("1e-3"), mp.mpf("0.01"), mp.mpf("0.1"), mp.mpf("0.5"), mp.mpf(1), mp.mpf("1.5")]:
    beta = 3 * delta / 2
    a = mp.cos(beta / 2)
    one_minus_a = 2 * mp.sin(beta / 4) ** 2
    zs, mus = [], []
    for (g, w) in nodes:
        ph = (g + 1) * mp.pi / 2
        th = mp.pi + beta * mp.cos(ph)
        psi = th - mp.pi
        s = mp.cos(psi / 2)
        num = mp.sqrt(mp.sin((beta + psi) / 2) * mp.sin((beta - psi) / 2))
        wt = num / (one_minus_a * s)
        dth = beta * mp.sin(ph) * w * mp.pi / 2
        zs.append(mp.expj(th))
        mus.append(wt * dth / (2 * mp.pi))
    mass = mp.fsum(mus)
    Phi = [mp.mpc(1)] * M_NODES
    Phis = [mp.mpc(1)] * M_NODES
    errs = []
    NA = 40
    for n in range(NA):
        nrm2 = mp.fsum(abs(p) ** 2 * m for p, m in zip(Phi, mus))
        abar = mp.fsum(z * p * m for z, p, m in zip(zs, Phi, mus)) / nrm2
        alpha = mp.conj(abar)
        errs.append(abs(alpha + a))
        Phi, Phis = [z * p - abar * q for z, p, q in zip(zs, Phi, Phis)], [q - alpha * z * p for z, p, q in zip(zs, Phi, Phis)]
    pr(f"  delta={mp.nstr(delta,3):<6} mass-1={mp.nstr(mass-1,3):<10} max_n<{NA} |alpha_n + a| = {mp.nstr(max(errs),3)}")

pr("(1'') Gram matrix of recursion polynomials phi_n (alpha = -a), n < 300, double precision, m = 8000 nodes")
mp.mp.dps = 30
for delta in [1e-4, 1e-3, 0.01, 0.1, 0.5, 1.0, 1.5, 2.0, 2.09]:
    beta = 1.5 * delta
    a = np.cos(beta / 2)
    rho = np.sin(beta / 2)
    one_minus_a = 2 * np.sin(beta / 4) ** 2
    g, gw = np.polynomial.legendre.leggauss(8000)
    ph = (g + 1) * np.pi / 2
    psi = beta * np.cos(ph)
    th = np.pi + psi
    wt = np.sqrt(np.sin((beta + psi) / 2) * np.sin((beta - psi) / 2)) / (one_minus_a * np.cos(psi / 2))
    mu = wt * beta * np.sin(ph) * gw * np.pi / 2 / (2 * np.pi)
    z = np.exp(1j * th)
    n = 300
    P = np.empty((n, z.size), dtype=complex)
    p = np.ones_like(z)
    ps = np.ones_like(z)
    for k in range(n):
        P[k] = p
        p, ps = (z * p + a * ps) / rho, (ps + a * z * p) / rho
    G = (P * mu) @ P.conj().T
    pr(f"  delta={delta:<7g} mass-1={mu.sum()-1:+.1e}  max|G - I| (n<300) = {np.abs(G - np.eye(n)).max():.2e}")

pr("(4') Lemma 5.5 weight bounds, cancellation-free formulas")
mlo = 4 * np.sqrt(3) / (3 * np.pi ** 2)
Mhi = 4 / (3 * np.pi)
def Wx(x, delta):
    beta = 1.5 * delta
    psi = delta * (x - 0.5)
    one_minus_a = 2 * np.sin(beta / 4) ** 2
    num = np.sqrt(np.maximum(np.sin((beta + psi) / 2) * np.sin((beta - psi) / 2), 0))
    return delta / (2 * np.pi) * num / (one_minus_a * np.cos(psi / 2))
minI, max3I, argmax = 9.0, 0.0, None
minI_at = None
for delta in np.concatenate([np.geomspace(1e-7, 1.0, 600), np.linspace(1.0, 2 * np.pi / 3 - 1e-12, 600)]):
    xI = np.linspace(0, 1, 401)
    x3 = np.linspace(-1, 2, 3001)
    WI = Wx(xI, delta)
    W3 = Wx(x3, delta)
    if WI.min() < minI:
        minI, minI_at = WI.min(), delta
    if W3.max() > max3I:
        max3I, argmax = W3.max(), delta
pr(f"  min_I W = {minI:.6f} at delta={minI_at:.4g} (claimed lower bound {mlo:.6f})")
pr(f"  max W   = {max3I:.7f} at delta={argmax:.3g} (claimed upper bound 4/(3pi) = {Mhi:.7f})")
# sup over delta of (delta/2pi) cot(3 delta/8)
d = np.geomspace(1e-8, 2 * np.pi / 3, 20001)
pr(f"  sup_delta (delta/2pi) cot(3delta/8) = {np.max(d/(2*np.pi)/np.tan(3*d/8)):.7f}")

pr("(5') Arnoldi (x variable) basis vs recursion basis on a grid of I: max_n max_x ||u_n| - |phi_n||")
def compare(delta, N, m=5000):
    beta = 1.5 * delta
    a = np.cos(beta / 2)
    rho = np.sin(beta / 2)
    g, gw = np.polynomial.legendre.leggauss(m)
    ph = (g + 1) * np.pi / 2
    x = 0.5 + 1.5 * np.cos(ph)
    dx = 1.5 * np.sin(ph) * gw * np.pi / 2
    wq = Wx(x, delta) * dx
    xI = np.linspace(0, 1, 201)
    X = np.concatenate([x, xI])
    wt = np.concatenate([wq, np.zeros_like(xI)])
    mult = np.exp(1j * delta * X)
    V = [np.ones_like(X, dtype=complex) / np.sqrt(wq.sum())]
    for n in range(1, N):
        v = mult * V[-1]
        for _ in range(2):
            for u in V:
                v = v - np.sum(v * np.conj(u) * wt) * u
        v /= np.sqrt(np.sum(np.abs(v) ** 2 * wt))
        V.append(v)
    zI = -np.exp(1j * delta * (xI - 0.5))
    p = np.ones_like(zI)
    ps = np.ones_like(zI)
    worst = 0.0
    for n in range(N):
        worst = max(worst, np.max(np.abs(np.abs(V[n][len(x):]) - np.abs(p))))
        p, ps = (zI * p + a * ps) / rho, (ps + a * zI * p) / rho
    return worst
for delta in [0.01, 0.3, 1.0, 2.0]:
    pr(f"  delta={delta:<5g} N=120: {compare(delta, 120):.2e}")

with open(__file__.replace(".py", ".txt"), "w") as f:
    f.write("\n".join(out) + "\n")
