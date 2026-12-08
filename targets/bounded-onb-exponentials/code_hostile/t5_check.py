"""Hostile, independent checks of constructor_A Theorem 5.1 (Lemmas 5.2-5.5).

(1) Verblunsky coefficients extracted from the CLAIMED density w_a by the monic Szego recursion on a discretised
    measure (alpha_n = -conj(Phi_{n+1}(0))); claim: alpha_n = -a for all n, total mass 1.
(2) Explicit formula of Lemma 5.3 vs Szego recursion, in mpmath (50 digits), random points of the open arc.
(3) Lemma 5.4: max over n < NMAX and the closed middle third of |phi_n|, vs (7/3)^{1/2}; pointwise 1+P^2+Q^2 bound.
(4) Lemma 5.5: min_I W, max_{3I} W over a fine delta grid vs 4 sqrt3/(3 pi^2), 4/(3 pi).
(5) End-to-end: Arnoldi orthonormalisation of e^{i delta k x}, k < N, in L^2(W dx) on [-1,2] (x variable, no use of
    the recursion or of Lemma 5.3), sup over a grid of I, and the final constant of Lemma 1.2.
"""
import numpy as np
import mpmath as mp

def wa(theta, a):
    s = np.sin(theta / 2)
    return np.sqrt(np.maximum(s * s - a * a, 0.0)) / ((1 - a) * s)

def arc_nodes(beta, m):
    g, gw = np.polynomial.legendre.leggauss(m)
    ph = (g + 1) * np.pi / 2
    dph = gw * np.pi / 2
    th = np.pi + beta * np.cos(ph)
    dth = beta * np.sin(ph) * dph
    return th, dth

out = []
def pr(*s):
    line = " ".join(str(x) for x in s)
    print(line, flush=True)
    out.append(line)

pr("(1) Verblunsky coefficients of the claimed density (monic Szego recursion on Gauss nodes, m=6000)")
for delta in [1e-4, 1e-3, 0.01, 0.1, 0.5, 1.0, 1.5, 2.0, 2.09, 2.094]:
    beta = 1.5 * delta
    a = np.cos(beta / 2)
    th, dth = arc_nodes(beta, 6000)
    mu = wa(th, a) * dth / (2 * np.pi)
    z = np.exp(1j * th)
    mass = mu.sum()
    mu = mu / mass
    Phi = np.ones_like(z)
    Phis = np.ones_like(z)
    errs = []
    for n in range(150):
        # alpha_n-bar = <z Phi_n, 1> / ||Phi_n||^2 ; Phi_{n+1} = z Phi_n - conj(alpha_n) Phi_n^*
        nrm2 = np.sum(np.abs(Phi) ** 2 * mu)
        abar = np.sum(z * Phi * mu) / nrm2
        alpha = np.conj(abar)
        errs.append(abs(alpha + a))
        Phi, Phis = z * Phi - abar * Phis, Phis - alpha * z * Phi
    pr(f"  delta={delta:<7g} a={a:.12f} mass-1={mass-1:+.2e}  max_n<150 |alpha_n + a| = {max(errs):.2e}")

pr("(2) Lemma 5.3 explicit formula vs Szego recursion, mpmath 50 digits, n <= 300")
mp.mp.dps = 50
rng = np.random.default_rng(1)
worst = mp.mpf(0)
for delta in [mp.mpf("1e-5"), mp.mpf("0.01"), mp.mpf("0.3"), mp.mpf(1), mp.mpf("1.9"), mp.mpf("2.0943")]:
    beta = 3 * delta / 2
    a = mp.cos(beta / 2)
    rho = mp.sin(beta / 2)
    for _ in range(6):
        th = mp.pi + beta * mp.mpf(rng.uniform(-0.9999, 0.9999))
        z = mp.expj(th)
        p, ps = mp.mpf(1), mp.mpf(1)
        kap = mp.acos(mp.cos(th / 2) / rho)
        for n in range(301):
            F = mp.expj(n * th / 2) * (mp.cos(n * kap) + a * mp.cot(kap) * mp.sin(n * kap)
                                      + 1j * (1 - a) * mp.sin(th / 2) / (rho * mp.sin(kap)) * mp.sin(n * kap))
            worst = max(worst, abs(F - p) / max(1, abs(p)))
            p, ps = (z * p + a * ps) / rho, (ps + a * z * p) / rho
pr(f"  max relative |formula - recursion| = {mp.nstr(worst, 5)}")

pr("(3) Lemma 5.4: max |phi_n| on the closed middle third |theta-pi|<=delta/2, n < 20000 (double precision)")
glob = 0.0
for delta in [1e-6, 1e-4, 1e-3, 0.01, 0.05, 0.1, 0.3, 0.6, 1.0, 1.4, 1.8, 2.0, 2.09, 2.0943]:
    beta = 1.5 * delta
    a = np.cos(beta / 2)
    rho = np.sin(beta / 2)
    th = np.pi + np.linspace(-delta / 2, delta / 2, 801)
    z = np.exp(1j * th)
    p = np.ones_like(z)
    ps = np.ones_like(z)
    mx = 0.0
    for n in range(20000):
        mx = max(mx, np.abs(p).max())
        p, ps = (z * p + a * ps) / rho, (ps + a * z * p) / rho
    kap = np.arccos(np.cos(th / 2) / rho)
    P2 = (a / np.tan(kap)) ** 2
    Q2 = ((1 - a) * np.sin(th / 2) / (rho * np.sin(kap))) ** 2
    pw = np.sqrt(1 + P2 + Q2).max()
    h = 1 + a * a / 3 + (4 / 3) * (1 - a) / (1 + a)
    glob = max(glob, mx)
    pr(f"  delta={delta:<7g} max|phi_n|={mx:.5f}  max sqrt(1+P^2+Q^2)={pw:.5f}  sqrt(h(a))={np.sqrt(h):.5f}  "
       f"max|cos kappa|={np.abs(np.cos(th/2)/rho).max():.4f}")
pr(f"  global max |phi_n| on middle thirds = {glob:.5f}; claimed bound (7/3)^(1/2) = {np.sqrt(7/3):.5f}")

pr("(4) Lemma 5.5: weight bounds over delta in (0, 2pi/3)")
mlo = 4 * np.sqrt(3) / (3 * np.pi ** 2)
Mhi = 4 / (3 * np.pi)
minI, max3I = 9.0, 0.0
for delta in np.concatenate([np.geomspace(1e-7, 1.0, 400), np.linspace(1.0, 2 * np.pi / 3 - 1e-9, 400)]):
    beta = 1.5 * delta
    a = np.cos(beta / 2)
    xI = np.linspace(0, 1, 401)
    x3 = np.linspace(-1, 2, 3001)[1:-1]
    WI = delta / (2 * np.pi) * wa(np.pi + delta * (xI - 0.5), a)
    W3 = delta / (2 * np.pi) * wa(np.pi + delta * (x3 - 0.5), a)
    minI = min(minI, WI.min())
    max3I = max(max3I, W3.max())
pr(f"  min_I W = {minI:.6f} (claimed lower bound {mlo:.6f});  max W = {max3I:.6f} (claimed upper bound {Mhi:.6f})")

pr("(5) End-to-end Arnoldi in x on [-1,2], weight W (no recursion, no formula); sup over 401-point grid of I")
def arnoldi_sup(delta, N, m=5000):
    beta = 1.5 * delta
    a = np.cos(beta / 2)
    g, gw = np.polynomial.legendre.leggauss(m)
    ph = (g + 1) * np.pi / 2
    dph = gw * np.pi / 2
    x = 0.5 + 1.5 * np.cos(ph)
    dx = 1.5 * np.sin(ph) * dph
    wq = delta / (2 * np.pi) * wa(np.pi + delta * (x - 0.5), a) * dx
    xI = np.linspace(0, 1, 401)
    X = np.concatenate([x, xI])
    wt = np.concatenate([wq, np.zeros_like(xI)])
    mult = np.exp(1j * delta * X)
    V = []
    v = np.ones_like(X, dtype=complex)
    v /= np.sqrt(np.sum(np.abs(v) ** 2 * wt))
    V.append(v)
    sup = np.abs(v[len(x):]).max()
    maxorth = 0.0
    for n in range(1, N):
        v = mult * V[-1]
        for _ in range(2):
            for u in V:
                v = v - np.sum(v * np.conj(u) * wt) * u
        v /= np.sqrt(np.sum(np.abs(v) ** 2 * wt))
        V.append(v)
        sup = max(sup, np.abs(v[len(x):]).max())
    return sup, wq.sum()

for delta in [0.001, 0.01, 0.1, 0.5, 1.0, 1.5, 2.0, 2.09]:
    for N in [10, 50, 200]:
        beta = 1.5 * delta
        a = np.cos(beta / 2)
        s, mass = arnoldi_sup(delta, N)
        xI = np.linspace(0, 1, 401)
        x3 = np.linspace(-1, 2, 3001)[1:-1]
        m_d = (delta / (2 * np.pi) * wa(np.pi + delta * (xI - 0.5), a)).min()
        M_d = (delta / (2 * np.pi) * wa(np.pi + delta * (x3 - 0.5), a)).max()
        C_d = max(np.sqrt(M_d / m_d), s * (m_d * M_d) ** 0.25)
        pr(f"  delta={delta:<6g} N={N:<4d} mass={mass:.10f} max_n sup_I|u_n|={s:.4f}  C_delta={C_d:.4f} "
           f"(claimed C={(np.pi/np.sqrt(3))**0.5:.4f})")

with open(__file__.replace(".py", ".txt"), "w") as f:
    f.write("\n".join(out) + "\n")
