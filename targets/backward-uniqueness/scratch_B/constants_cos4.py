"""Constants for the compact-A (sampled) theorem with psi = cos^4(pi w/2) on [-1,1].
K   = inf_c |psi - T_c psi|^2 / min(c^2,1)
M0  = sup_{delta<=1/16} max(|Gt'|, 2|Gt|),  M1 = max(|psi''|, 2|psi'|),  M2 = sup max(|Gt''|, 2|Gt'|)
plus the rigorous Leibniz upper bounds used in the write-up.
"""
import numpy as np

N = 400001
w = np.linspace(-1, 1, N)
dw = w[1] - w[0]
C = np.cos(np.pi * w / 2)
S = np.sin(np.pi * w / 2)
psi = C ** 4
d1 = -2 * np.pi * C ** 3 * S
d2 = np.gradient(d1, dw)
d3 = np.gradient(d2, dw)
nrm = lambda f: np.sqrt(np.sum(f ** 2) * dw)

# exact-ish derivative formulas for accuracy
d2 = (np.pi ** 2) * (3 * C ** 2 * S ** 2 - C ** 4)            # psi''
d3 = (np.pi ** 3) * (-3 * C * S ** 3 + 5 * C ** 3 * S)        # psi''' (check numerically below)
print("check psi'' vs gradient:", np.max(np.abs(d2 - np.gradient(d1, dw))[10:-10]))
print("check psi''' vs gradient:", np.max(np.abs(d3 - np.gradient(d2, dw))[10:-10]))

def Gt_parts(d):
    E = np.exp(d * w)
    p = (1 - E) / d
    G = p * psi + E * d1
    G1 = -E * psi + p * d1 + d * E * d1 + E * d2
    G2 = -d * E * psi + (d * d - 2) * E * d1 + p * d2 + 2 * d * E * d2 + E * d3
    return G, G1, G2

M0 = M2 = 0
for d in [1 / 16, 1 / 32, 1 / 100, 1e-3, 1e-5]:
    G, G1, G2 = Gt_parts(d)
    M0 = max(M0, max(nrm(G1), 2 * nrm(G)))
    M2 = max(M2, max(nrm(G2), 2 * nrm(G1)))
M1 = max(nrm(d2), 2 * nrm(d1))
# K via autocorrelation
n = len(psi)
F = np.fft.rfft(psi, 2 * n)
r = np.fft.irfft(F * np.conj(F), 2 * n)[:n] * dw
lags = np.arange(n) * dw
rho = 2 * (r[0] - r)
mask = lags > 1e-3
K = min(np.min(rho[mask] / np.minimum(lags[mask] ** 2, 1)), 2 * r[0])
print(f"|psi|^2 = {r[0]:.6f} (exact 35/64 = {35 / 64:.6f})")
print(f"K (numerical) = {K:.4f}; rigorous lower bound pi^2/1728 = {np.pi ** 2 / 1728:.5f}")
print(f"M0 = {M0:.4f}, M1 = {M1:.4f}, M2 = {M2:.4f}")
e = np.exp(1 / 16)
print("norms: |psi|,|w psi|,|psi'|,|w psi'|,|psi''|,|w psi''|,|psi'''| =",
      [round(nrm(f), 4) for f in [psi, w * psi, d1, w * d1, d2, w * d2, d3]])
ub_G = e * (nrm(w * psi) + nrm(d1))
ub_G1 = e * (nrm(psi) + nrm(w * d1) + nrm(d1) / 16 + nrm(d2))
ub_G2 = e * (nrm(psi) / 16 + 2 * nrm(d1) + nrm(w * d2) + nrm(d2) / 8 + nrm(d3))
print(f"Leibniz upper bounds: |Gt|<={ub_G:.4f}, |Gt'|<={ub_G1:.4f}, |Gt''|<={ub_G2:.4f}")
Kp = min(r[0], np.pi ** 2 / 1728)
M0u = max(ub_G1, 2 * ub_G)
M2u = max(ub_G2, 2 * ub_G1)
for gamma in [0.25, 1.0]:
    delta = min(1 / 16, gamma * np.sqrt(Kp) / (2 * M0u))
    h0 = min(delta * np.sqrt(Kp) / (4 * M1), gamma * np.sqrt(Kp) / (4 * M2u), 0.5)
    print(f"gamma={gamma}: rigorous delta={delta:.3e}, h0={h0:.3e}, h0/delta={h0 / delta:.3e}")
