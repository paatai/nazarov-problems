"""Numerical sanity checks for constructor_B (travelling wave in log-coordinates).

Profile psi(w) = cos^2(pi w/2) on [-1,1].
Gt(w) = ((1-e^{delta w})/delta) psi(w) + e^{delta w} psi'(w)   ("Gamma tilde").
Lipschitz ratio of the curve (exact reduction):
  ratio(h)^2 = delta^2 * [ (1-e^-h)^2 |Gt|^2 + e^-h |Gt - T_{c}Gt|^2 ]
                     / [ (1-e^-h)^2 |psi|^2 + e^-h |psi - T_c psi|^2 ],   c = delta*h.
"""
import numpy as np

def psi(w):
    return np.where(np.abs(w) <= 1, np.cos(np.pi * w / 2) ** 2, 0.0)

def dpsi(w):
    return np.where(np.abs(w) <= 1, -(np.pi / 2) * np.sin(np.pi * w), 0.0)

def ddpsi(w):
    return np.where(np.abs(w) < 1, -(np.pi ** 2 / 2) * np.cos(np.pi * w), 0.0)

def Gt(w, d):
    return ((1 - np.exp(d * w)) / d) * psi(w) + np.exp(d * w) * dpsi(w)

def dGt(w, d):
    e = np.exp(d * w)
    return -e * psi(w) + ((1 - e) / d) * dpsi(w) + d * e * dpsi(w) + e * ddpsi(w)

def autocorr(f, dw):
    n = len(f)
    F = np.fft.rfft(f, 2 * n)
    r = np.fft.irfft(F * np.conj(F), 2 * n)[:n] * dw
    return r  # r[k] = int f(w) f(w - k dw) dw, k >= 0

def rho_formula(c):
    c = np.asarray(c, dtype=float)
    R = 0.25 * ((2 - c) * (1 + 0.5 * np.cos(np.pi * c)) + 1.5 / np.pi * np.sin(np.pi * c))
    R = np.where(c >= 2, 0.0, R)
    return 2 * (0.75 - R)

N = 200001
w = np.linspace(-1, 1, N)
dw = w[1] - w[0]
# pad to allow lags up to 2
wp = np.arange(-1, 3 + dw / 2, dw)

# --- check 1: autocorrelation formula and rho >= min(c^2,1)/3
f = psi(w)
r = autocorr(f, dw)
lags = np.arange(len(r)) * dw
rho_num = 2 * (r[0] - r)
rho_f = rho_formula(lags)
print("psi norm^2 numeric", r[0], "exact 0.75")
print("max |rho_num - rho_formula| on lags<=2:", np.max(np.abs(rho_num - rho_f)))
cgrid = np.linspace(1e-6, 3, 300001)
rf = rho_formula(cgrid)
ratio = rf / np.minimum(cgrid ** 2, 1)
print("min rho(c)/min(c^2,1) over (0,3]:", ratio.min(), "at c =", cgrid[ratio.argmin()])
print("rho(1) =", rho_formula(1.0), " expected 5/4")

# --- check 2: norms of Gt and Gt'
for d in [1 / 16, 1 / 32, 1 / 64, 1e-3]:
    g = Gt(w, d)
    dg = dGt(w, d)
    nG = np.sqrt(np.sum(g ** 2) * dw)
    ndG = np.sqrt(np.sum(dg ** 2) * dw)
    print(f"delta={d:.5f}: |Gt|={nG:.4f}  |Gt'|={ndG:.4f}  M=max(|Gt'|,2|Gt|)={max(ndG, 2 * nG):.4f}")

print("|w psi|^2 =", np.sum((w * psi(w)) ** 2) * dw, " exact (2-15/pi^2)/8 =", (2 - 15 / np.pi ** 2) / 8)
print("|w psi'|^2 =", np.sum((w * dpsi(w)) ** 2) * dw, " exact pi^2/12-1/8 =", np.pi ** 2 / 12 - 1 / 8)

# --- check 3: global Lipschitz constant of the curve as sup over h
def lipschitz_sup(d, hmax_factor=60):
    mu = d * d
    g = Gt(w, d)
    rG = autocorr(g, dw)
    rP = autocorr(psi(w), dw)
    nG2, nP2 = rG[0], rP[0]
    # h grid: c = d*h; lags available up to 2 (beyond, autocorr = 0)
    hs = np.concatenate([np.logspace(-6, 1, 4000), np.linspace(10, hmax_factor / d, 20000)])
    cs = d * hs
    idx = np.minimum(np.round(cs / dw).astype(int), len(rG) - 1)
    RG = np.where(cs < 2, rG[idx], 0.0)
    RP = np.where(cs < 2, rP[idx], 0.0)
    a = np.exp(-hs)
    num = (1 - a) ** 2 * nG2 + a * (2 * nG2 - 2 * RG)
    den = (1 - a) ** 2 * nP2 + a * (2 * nP2 - 2 * RP)
    rat = d * np.sqrt(num / den)
    return rat.max(), hs[rat.argmax()], d * np.sqrt(nG2 / nP2)

for gamma in [1.0, 0.5, 0.25, 0.1, 0.01]:
    d = min(gamma, 1) / 16
    L, hstar, endpoint = lipschitz_sup(d)
    print(f"gamma={gamma}: delta={d:.5f} sup ratio={L:.5f} (at h={hstar:.3g}); endpoint ratio |Gamma|/|Psi|={endpoint:.5f}; ratio/gamma={L / gamma:.4f}")

# how large can delta be for Lip <= gamma? scan
print("--- largest delta with Lip<=gamma (scan)")
for gamma in [0.25, 0.5]:
    best = None
    for d in np.linspace(0.005, 0.5, 100):
        L, _, _ = lipschitz_sup(d)
        if L <= gamma:
            best = (d, L)
    print("gamma", gamma, "largest scanned delta", best)
