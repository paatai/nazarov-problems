"""Hostile audit B -- numerics for Theorem 1 (evidence only).
(a) constants of Lemma 3.5: sup over delta in (0,1/16] of ||Gt||, ||Gt'||   (Gt = Gamma-tilde)
(b) (P1),(P2) directly: sup_b delta*||Gt - T_b Gt|| / ||psi - T_b psi||  and delta*||Gt||/||psi||, compared with gamma
(c) DIRECT Lipschitz ratios ||g(t1)-g(t2)|| / ||x(t1)-x(t2)|| in the ORIGINAL variables s in (0,1) by mpmath quadrature,
    random pairs incl. far pairs and t2 >= t' ; compared with the one-parameter formula of Lemma 3.3.
"""
import numpy as np
import mpmath as mp

# ---------------- (a) constants ----------------
N = 400001
w = np.linspace(-1, 1, N)
dw = w[1] - w[0]
psi = np.cos(np.pi * w / 2)**2
dpsi = -(np.pi / 2) * np.sin(np.pi * w)
ddpsi = -(np.pi**2 / 2) * np.cos(np.pi * w)
trap = lambda f: np.trapezoid(f, dx=dw)


def Gt(d):
    e = np.exp(d * w)
    p = (1 - e) / d
    G = p * psi + e * dpsi
    G1 = -e * psi + p * dpsi + d * e * dpsi + e * ddpsi
    return G, G1


best0 = best1 = 0
for d in np.concatenate([np.linspace(1e-6, 1 / 16, 400)]):
    G, G1 = Gt(d)
    best0 = max(best0, np.sqrt(trap(G**2)))
    best1 = max(best1, np.sqrt(trap(G1**2)))
print(f"(a) sup_delta ||Gt|| = {best0:.5f} (claimed bound 1.94);  sup_delta ||Gt'|| = {best1:.5f} (claimed bound 7.17)")
e16 = np.exp(1 / 16)
B0 = e16 * (np.sqrt((2 - 15 / np.pi**2) / 8) + np.pi / 2)
B1 = e16 * (np.sqrt(0.75) + np.sqrt(np.pi**2 / 12 - 1 / 8) + (np.pi / 2) / 16 + np.pi**2 / 2)
print(f"    rigorous Leibniz values: e^(1/16)(||w psi||+||psi'||) = {B0:.5f};  e^(1/16)(...) = {B1:.5f}")
print(f"    delta*M with delta=gamma/16, M=max(B1,2B0)={max(B1, 2 * B0):.4f}: delta*M/gamma = {max(B1, 2 * B0) / 16:.4f} vs 1/sqrt3 = {1 / np.sqrt(3):.4f}")

# ---------------- (b) (P1),(P2) directly ----------------
def autocorr(f):
    n = len(f)
    F = np.fft.rfft(f, 2 * n)
    return np.fft.irfft(F * np.conj(F), 2 * n)[:n] * dw  # r[k] = int f(w) f(w - k dw) dw


rp = autocorr(psi)
lags = np.arange(len(rp)) * dw
for gam in [1.0, 0.5, 0.25, 0.1, 0.01]:
    d = gam / 16
    G, _ = Gt(d)
    rg = autocorr(G)
    m = lags > 2e-4
    rhoP = 2 * (rp[0] - rp[m])
    rhoG = 2 * (rg[0] - rg[m])
    P2 = d * np.sqrt(np.max(rhoG / rhoP))
    # beyond lag 2 both are 2||f||^2
    P2 = max(P2, d * np.sqrt(rg[0] / rp[0]))
    P1 = d * np.sqrt(rg[0] / rp[0])
    print(f"(b) gamma={gam}: (P1) ratio ||Gamma||/||Psi|| = {P1:.5f} = {P1 / gam:.4f} gamma ; (P2) sup_c ratio = {P2:.5f} = {P2 / gam:.4f} gamma")

# ---------------- (c) direct Lipschitz ratios in original variables ----------------
mp.mp.dps = 30


def make(gam, eps):
    d = mp.mpf(gam) / 16
    mu = d**2
    lam0 = mp.e**-1
    tp = lam0 / mu
    b0 = eps / mp.sqrt(d)

    def ps(W):
        return mp.cos(mp.pi * W / 2)**2 if abs(W) <= 1 else mp.mpf(0)

    def dps(W):
        return -(mp.pi / 2) * mp.sin(mp.pi * W) if abs(W) <= 1 else mp.mpf(0)

    def xg(t, sv):
        if t >= tp:
            return mp.mpf(0), mp.mpf(0), None
        lam = lam0 * (1 - t / tp)
        W = mp.log(sv / lam) / d
        A = b0 * sv**-0.5 * (1 - t / tp)**(1 / mu)
        return A * ps(W), A * ((1 - sv / lam) * ps(W) + d * (sv / lam) * dps(W)), lam

    def supp(t):
        if t >= tp:
            return []
        lam = lam0 * (1 - t / tp)
        return [lam * mp.e**-d, lam * mp.e**d]

    return d, mu, tp, b0, xg, supp


def direct_ratio(gam, t1, t2, xg, supp):
    pts = sorted(set(supp(t1) + supp(t2)))
    fx = lambda sv: (xg(t1, sv)[0] - xg(t2, sv)[0])**2
    fg = lambda sv: (xg(t1, sv)[1] - xg(t2, sv)[1])**2
    # split at support endpoints and refine each piece
    nodes = []
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]
        nodes += list(mp.linspace(a, b, 9))[:-1]
    nodes.append(pts[-1])
    Ix = mp.quad(fx, nodes)
    Ig = mp.quad(fg, nodes)
    return mp.sqrt(Ig / Ix)


def lemma33_ratio(gam, h):
    """one-parameter formula of Lemma 3.3 computed by mpmath quadrature in the scaled variable"""
    d = mp.mpf(gam) / 16
    mu = d**2
    ps = lambda W: mp.cos(mp.pi * W / 2)**2 if abs(W) <= 1 else mp.mpf(0)
    dps = lambda W: -(mp.pi / 2) * mp.sin(mp.pi * W) if abs(W) <= 1 else mp.mpf(0)
    Psi = lambda V: ps(V / d)
    Gam = lambda V: (1 - mp.e**V) * ps(V / d) + mu * mp.e**V * dps(V / d) / d
    if h == mp.inf:
        nx = mp.quad(lambda V: Psi(V)**2, [-d, 0, d])
        ng = mp.quad(lambda V: Gam(V)**2, [-d, 0, d])
        return mp.sqrt(ng / nx)
    a = mp.e**-h
    c = mu * h
    pts = sorted(set([-d, d, -d - c, d - c, 0, -c]))
    nx = mp.quad(lambda V: (Psi(V) - a * Psi(V + c))**2, pts)
    ng = mp.quad(lambda V: (Gam(V) - a * Gam(V + c))**2, pts)
    return mp.sqrt(ng / nx)


rng = np.random.default_rng(7)
for gam in [1.0, 0.25]:
    d, mu, tp, b0, xg, supp = make(gam, mp.mpf('0.1'))
    worst = 0
    maxdev = 0
    for k in range(120):
        tau1 = mp.mpf(rng.uniform(0, 4000 if gam == 1 else 40000))
        if k % 6 == 0:
            h = mp.inf
        else:
            h = mp.mpf(10)**mp.mpf(rng.uniform(-4, 3.5))
        t1 = tp * (1 - mp.e**(-mu * tau1))
        t2 = tp * (1 + mp.mpf(rng.uniform(0, 1))) if h == mp.inf else tp * (1 - mp.e**(-mu * (tau1 + h)))
        r = direct_ratio(gam, t1, t2, xg, supp)
        rl = lemma33_ratio(gam, h)
        worst = max(worst, r)
        maxdev = max(maxdev, abs(r - rl) / rl)
    print(f"(c) gamma={gam}: max direct ratio over 120 random pairs = {mp.nstr(worst, 6)} (= {mp.nstr(worst / gam, 4)} gamma); "
          f"max rel. deviation from Lemma 3.3 one-parameter formula = {mp.nstr(maxdev, 3)}")
    # the sup over h of the one-parameter formula
    hs = [mp.mpf(10)**e for e in np.linspace(-6, 4, 81)] + [mp.inf]
    vals = [lemma33_ratio(gam, h) for h in hs]
    i = int(np.argmax([float(v) for v in vals]))
    print(f"    sup_h Lemma-3.3 ratio = {mp.nstr(vals[i], 6)} at h = {mp.nstr(hs[i], 3)}; ratio at h=inf: {mp.nstr(vals[-1], 6)}")
