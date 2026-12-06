"""Hostile audit B -- Theorem 4.3 (compact A = diag(e^{-n h0})), evidence only.
(a) psi_4 norms, true K_4, rigorous K_4 = pi^2/1728, Leibniz bounds B0,B1,B2 and M0,M1,M2 (vs claimed 9.05, 6.98, 44.4);
    sup over delta in (0,1/16] of the true ||Gt||,||Gt'||,||Gt''|| to confirm B_j are upper bounds.
(b) rigorous delta, h0 for gamma = 1, 0.25.
(c) sampling lemma | ||SF||^2 - ||F||^2 | <= 2 h0 ||F|| ||F'|| on random test functions.
(d) DIRECT sampled Lipschitz ratio ||g(t1)-g(t2)||_{l2} / ||x(t1)-x(t2)||_{l2} at the rigorous (delta, h0) and at coarser h0,
    over grid phases and lags h (incl. h = inf, i.e. t2 >= t'); also the sup-norm bound ||x(t)|| <= eps.
"""
import numpy as np
from scipy.integrate import quad

pi = np.pi
P = lambda w: np.where(np.abs(w) <= 1, np.cos(pi * w / 2)**4, 0.0)
P1 = lambda w: np.where(np.abs(w) <= 1, -2 * pi * np.cos(pi * w / 2)**3 * np.sin(pi * w / 2), 0.0)
P2 = lambda w: np.where(np.abs(w) <= 1, pi**2 * (3 * np.cos(pi * w / 2)**2 * np.sin(pi * w / 2)**2 - np.cos(pi * w / 2)**4), 0.0)
P3 = lambda w: np.where(np.abs(w) <= 1, pi**3 * (-3 * np.cos(pi * w / 2) * np.sin(pi * w / 2)**3 + 5 * np.cos(pi * w / 2)**3 * np.sin(pi * w / 2)), 0.0)

# derivative formulas check
ww = np.linspace(-0.999, 0.999, 200001)
hh = ww[1] - ww[0]
print("check psi4'' via FD:", np.max(np.abs(np.gradient(P1(ww), hh) - P2(ww))[5:-5]),
      " psi4''' via FD:", np.max(np.abs(np.gradient(P2(ww), hh) - P3(ww))[5:-5]))

nrm = lambda f: np.sqrt(quad(lambda w: f(w)**2, -1, 1, limit=400, epsabs=1e-14)[0])
n_psi, n_wpsi, n_d1, n_wd1, n_d2, n_wd2, n_d3 = [nrm(f) for f in
    [P, lambda w: w * P(w), P1, lambda w: w * P1(w), P2, lambda w: w * P2(w), P3]]
print(f"(a) ||psi4||^2={n_psi**2:.6f} (35/64={35/64:.6f}), ||psi4'||^2={n_d1**2:.6f} (5pi^2/16={5*pi**2/16:.6f})")
es = np.exp(1 / 16)
B0 = es * (n_wpsi + n_d1)
B1 = es * (n_psi + n_wd1 + n_d1 / 16 + n_d2)
B2 = es * (n_psi / 16 + 2 * n_d1 + n_wd2 + n_d2 / 8 + n_d3)
M0 = max(B1, 2 * B0)
M1 = max(n_d2, 2 * n_d1)
M2 = max(B2, 2 * B1)
print(f"    B0={B0:.4f} B1={B1:.4f} B2={B2:.4f} ; M0={M0:.4f} (claimed ~9.05)  M1={M1:.4f} (claimed ~6.98)  M2={M2:.4f} (claimed ~44.4)")


def Gt_all(w, d):
    E = np.exp(d * w)
    p = (1 - E) / d
    G = p * P(w) + E * P1(w)
    G1 = -E * P(w) + p * P1(w) + d * E * P1(w) + E * P2(w)
    G2 = -d * E * P(w) + (d * d - 2) * E * P1(w) + p * P2(w) + 2 * d * E * P2(w) + E * P3(w)
    return G, G1, G2


wg = np.linspace(-1, 1, 400001)
dwg = wg[1] - wg[0]
tr = lambda f: np.sqrt(np.trapezoid(f**2, dx=dwg))
mx = [0, 0, 0]
for d in np.linspace(1e-6, 1 / 16, 200):
    G, G1, G2 = Gt_all(wg, d)
    # check G1 is derivative of G, G2 derivative of G1
    mx = [max(mx[0], tr(G)), max(mx[1], tr(G1)), max(mx[2], tr(G2))]
G, G1, G2 = Gt_all(wg, 1 / 16)
print("    FD check Gt' and Gt'':", np.max(np.abs(np.gradient(G, dwg) - G1)[5:-5]), np.max(np.abs(np.gradient(G1, dwg) - G2)[5:-5]))
print(f"    true sup_delta ||Gt||={mx[0]:.4f} <= B0? {mx[0] <= B0};  ||Gt'||={mx[1]:.4f} <= B1? {mx[1] <= B1};  ||Gt''||={mx[2]:.4f} <= B2? {mx[2] <= B2}")

# true K_4 : inf_c rho(c)/min(c^2,1)
from numpy.fft import rfft, irfft
f = P(wg)
n = len(f)
F = rfft(f, 2 * n)
r = irfft(F * np.conj(F), 2 * n)[:n] * dwg
lags = np.arange(n) * dwg
m = lags > 1e-3
rho = 2 * (r[0] - r[m])
Ktrue = min(np.min(rho / np.minimum(lags[m]**2, 1)), 2 * r[0])
K4 = pi**2 / 1728
print(f"    true K_4 ~ {Ktrue:.4f}; rigorous K_4 = pi^2/1728 = {K4:.6f}; Lemma 4.4 bound holds numerically: {np.all(rho >= K4 * np.minimum(lags[m]**2, 1))}")
Kp = min(n_psi**2, K4)

# (b) rigorous parameters
for gam in [1.0, 0.25]:
    d = min(1 / 16, gam * np.sqrt(Kp) / (2 * M0))
    h0 = min(d * np.sqrt(Kp) / (4 * M1), gam * np.sqrt(Kp) / (4 * M2), 0.5)
    print(f"(b) gamma={gam}: delta={d:.5e}, h0={h0:.5e}, h0/delta={h0 / d:.4e}, modes per bump ~ {2 * d / h0:.0f}, t'={np.exp(-1) / d**2:.4e}")

# (c) sampling lemma on random smooth bumps supported in u <= -1
rng = np.random.default_rng(3)
worst = 0
for k in range(300):
    h0 = 10**rng.uniform(-3, -0.4)
    cen = -1 - rng.uniform(0.1, 3)
    wid = 10**rng.uniform(-2.5, 0)
    fr = rng.uniform(0, 30)
    Ff = lambda u: P((u - cen) / wid) * np.cos(fr * u)
    dF = lambda u: (P1((u - cen) / wid) / wid) * np.cos(fr * u) - P((u - cen) / wid) * fr * np.sin(fr * u)
    ns = np.arange(1, int((-cen + wid) / h0) + 3)
    SF2 = h0 * np.sum(Ff(-ns * h0)**2)
    nF2 = quad(lambda u: Ff(u)**2, cen - wid, cen + wid, limit=800)[0]
    ndF = np.sqrt(quad(lambda u: dF(u)**2, cen - wid, cen + wid, limit=800)[0])
    worst = max(worst, abs(SF2 - nF2) / (2 * h0 * np.sqrt(nF2) * ndF))
print(f"(c) sampling lemma: max |SF^2-F^2| / (2 h0 |F||F'|) over 300 random tests = {worst:.4f} (must be <= 1)")


# (d) direct sampled Lipschitz ratio
def sampled_ratio(gam, d, h0, nphase=24, hs=None):
    mu = d * d
    Psi = lambda v: P(v / d)
    Gam = lambda v: (1 - np.exp(v)) * P(v / d) + mu * np.exp(v) * P1(v / d) / d
    if hs is None:
        hs = np.concatenate([np.logspace(-5, np.log10(40 / d), 300), [np.inf]])
    worst = 0
    minden = np.inf
    for ph in np.linspace(0, h0, nphase, endpoint=False):
        for h in hs:
            c = 0.0 if not np.isfinite(h) else mu * h
            # sample points relative to centre l1: v_n = u_n - l1 ; grid phase ph
            nmax = int((d + c) / h0) + 3
            vv = ph + h0 * np.arange(-nmax - 2, nmax + 3)
            if np.isfinite(h):
                a = np.exp(-h)
                dX = Psi(vv) - a * Psi(vv + c)
                dG = Gam(vv) - a * Gam(vv + c)
                # normalise by continuous ||D Psi|| (Lemma 3.2) to check injectivity margin
                cont = np.sqrt((1 - a)**2 * d * n_psi**2 + a * d * 2 * (r[0] - np.interp(c / d, lags, r)))
            else:
                dX, dG = Psi(vv), Gam(vv)
                cont = np.sqrt(d) * n_psi
            nX = np.sqrt(h0 * np.sum(dX**2))
            minden = min(minden, nX / cont)
            worst = max(worst, np.sqrt(h0 * np.sum(dG**2)) / nX)
    return worst, minden


for gam in [1.0, 0.25]:
    d = min(1 / 16, gam * np.sqrt(Kp) / (2 * M0))
    h0r = min(d * np.sqrt(Kp) / (4 * M1), gam * np.sqrt(Kp) / (4 * M2), 0.5)
    for lab, h0 in [("rigorous", h0r), ("delta/4", d / 4), ("delta", d), ("2 delta", 2 * d)]:
        wr, md = sampled_ratio(gam, d, h0, nphase=(8 if lab == "rigorous" else 24))
        print(f"(d) gamma={gam} delta={d:.3e} h0={lab}({h0:.3e}): sup sampled Lip ratio = {wr:.5f} (= {wr / gam:.4f} gamma); "
              f"min ||S F_X|| / ||F_X|| = {md:.4f}")
    # sup-norm: ||x(t)||^2 = h0 sum b0^2 e^{-2tau} Psi(u_n - l)^2 ; ratio to eps^2 with b0 = eps/(sqrt(5/4) delta^{1/2} ||psi4||)
    worst = 0
    for ph in np.linspace(0, h0r, 50, endpoint=False):
        nmax = int(d / h0r) + 3
        vv = ph + h0r * np.arange(-nmax - 2, nmax + 3)
        S2 = h0r * np.sum(P(vv / d)**2)
        worst = max(worst, S2 / (1.25 * d * n_psi**2))
    print(f"    sup_t ||x(t)||^2/eps^2 at rigorous h0 = {worst:.6f} (must be <= 1)")
