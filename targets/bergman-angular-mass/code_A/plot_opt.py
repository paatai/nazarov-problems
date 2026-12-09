"""Plot image curves p(r e^{it}) and the argument of p over D for a stored optimiser (PNG, small)."""
import sys, json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fn = sys.argv[1]
d = json.load(open(fn))
eps = np.radians(d["eps_deg"])
c = np.array(d["best_coeffs_re"]) + 1j * np.array(d["best_coeffs_im"])
n = len(c)
coeffs = np.concatenate([[0.0], c])[::-1]
fig, ax = plt.subplots(1, 2, figsize=(11, 5.2))
t = np.linspace(0, 2 * np.pi, 4000)
for r, col in zip([0.5, 0.7, 0.8, 0.9, 0.95], ["C0", "C1", "C2", "C3", "C4"]):
    v = np.polyval(coeffs, r * np.exp(1j * t))
    ax[0].plot(v.real, v.imag, col, lw=0.8, label=f"r={r}")
R = np.abs(np.polyval(coeffs, 0.95 * np.exp(1j * t))).max() * 1.05
for s in [1, -1]:
    ax[0].plot([0, R * np.cos(eps)], [0, s * R * np.sin(eps)], "k--", lw=0.8)
ax[0].set_aspect("equal"); ax[0].legend(fontsize=7); ax[0].set_title(f"image curves, eps={d['eps_deg']} deg, n={n}")
x = np.linspace(-1, 1, 500)
X, Y = np.meshgrid(x, x)
Z = X + 1j * Y
V = np.polyval(coeffs, Z)
A = np.where(np.abs(Z) < 1, np.angle(V), np.nan)
M = np.where(np.abs(Z) < 1, np.abs(V), np.nan)
im = ax[1].imshow(np.where(np.abs(A) < eps, 1.0, 0.0) * 0 + A, extent=[-1, 1, -1, 1], origin="lower", cmap="twilight")
ax[1].contour(X, Y, np.where(np.abs(Z) < 1, (np.abs(A) < eps).astype(float), np.nan), levels=[0.5], colors="k", linewidths=0.6)
ax[1].contour(X, Y, M, levels=np.nanmax(M) * np.array([0.1, 0.3, 0.6]), colors="w", linewidths=0.5)
crit = np.roots(np.polyder(coeffs)); crit = crit[np.abs(crit) < 1]
ax[1].plot(crit.real, crit.imag, "r.", ms=4)
ax[1].set_title("arg p (black: boundary of p^{-1}(Sigma_eps); red: critical pts)")
plt.tight_layout(); plt.savefig(fn.replace(".json", ".png"), dpi=80)
