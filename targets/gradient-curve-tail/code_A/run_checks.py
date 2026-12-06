"""Checks for the spiral model (evidence only). Usage: python3 run_checks.py [gap rho_in rho_out v eta seed]."""
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np
from spiral import Spiral, Perturbation, rk4_path, rk4_flow

args = [float(a) for a in sys.argv[1:]]
gap, rho_in, rho_out, v, eta, seed = (args + [3.5, 6.0, 20.0, 0.05, 1e-5, 1.0][len(args):])[:6]
sp = Spiral(gap=gap, rho_in=rho_in, rho_out=rho_out, v=v)
L = sp.L
print(f"gap={gap} rho_in={rho_in} rho_out={rho_out} v={v} eta={eta}: crest length L={L:.1f}, diameter={2*rho_out:.0f}")


W = 0.5  # strip half-width around the crest line


def crest_scan(sp, ns=240, ny=25, margin=12.0):
    """Normal sections along the arm: crest offset, outward normal push at +-W, tangential drift range in the strip."""
    idx = np.linspace(np.searchsorted(sp.s, margin), np.searchsorted(sp.s, sp.L - margin), ns).astype(int)
    ys = np.linspace(-0.6, 0.6, ny)
    out = []
    for i in idx:
        t = sp.tang[i]
        n = 1j * t
        z0 = sp.p[i]
        Us = np.array([sp.U(z0 + y * n) for y in ys])
        j = int(np.argmax(Us))
        if 0 < j < ny - 1:
            a, b, c = Us[j - 1], Us[j], Us[j + 1]
            dy = ys[1] - ys[0]
            ystar = ys[j] + 0.5 * dy * (a - c) / (a - 2 * b + c)
        else:
            ystar = ys[j]
        zc = z0 + ystar * n
        q = W
        gp, _ = sp.grad(zc + q * n)
        gm, _ = sp.grad(zc - q * n)
        Np = np.real(-gp * np.conj(n))  # <-gradU, n> at +q: want >= 1
        Nm = -np.real(-gm * np.conj(n))  # <-gradU, -n> at -q: want >= 1
        tt = []
        nn = []
        for y in np.linspace(-q, q, 9):
            gy, _ = sp.grad(zc + y * n)
            tt.append(np.real(-gy * np.conj(t)))
            nn.append(abs(np.real(-gy * np.conj(n))))
        out.append((sp.s[i], ystar, Np, Nm, min(tt), max(tt), max(nn), sp.U(zc) + sp.v * sp.s[i]))
    return np.array(out)


def report_scan(tag, sc):
    print(f"[{tag}] crest scan over {len(sc)} sections, s in [{sc[0,0]:.1f},{sc[-1,0]:.1f}], strip |y-y*|<={W}:")
    print(f"   crest offset |y*|: max {np.max(np.abs(sc[:,1])):.3f}")
    print(f"   outward normal push at +-W: min {np.min(sc[:,2:4]):.3f} (want > 0)")
    print(f"   |normal component| inside strip: max {np.max(sc[:,6]):.3f}")
    print(f"   tangential drift inside strip: min {np.min(sc[:,4]):.4f}, max {np.max(sc[:,5]):.4f} (want in [{v/2:.4f},{2*v:.4f}])")
    print(f"   U(crest)+v*s - log sqrt(2 pi): range [{np.min(sc[:,7])-0.919:.3f},{np.max(sc[:,7])-0.919:.3f}]")
    bad = (sc[:, 2] <= 0) | (sc[:, 3] <= 0) | (sc[:, 4] < v / 2) | (sc[:, 5] > 2 * v)
    print(f"   sections violating the strip conditions: {int(bad.sum())}" + (f" at s = {np.round(sc[bad,0],1)[:12]}" if bad.any() else ""))


def path_report(tag, sp, res):
    pts, length, T = res
    diam = max(np.max(np.abs(pts - pts[0])), np.max(np.abs(pts - pts[-1])))
    d_arm = np.array([np.min(np.abs(sp.p - z)) for z in pts[:: max(1, len(pts) // 400)]])
    i0, i1 = np.argmin(np.abs(sp.p - pts[0])), np.argmin(np.abs(sp.p - pts[-1]))
    print(f"[{tag}] length {length:.1f} in time {T:.0f} (L_arm covered {abs(sp.s[i0]-sp.s[i1]):.1f}, s from "
          f"{sp.s[i0]:.1f} to {sp.s[i1]:.1f}), end-to-end {abs(pts[-1]-pts[0]):.1f}, diameter <= {2*sp.rho_out:.0f}, "
          f"max dist to arm {d_arm.max():.3f}")
    return length


sc = crest_scan(sp)
report_scan("unperturbed", sc)

# ascending curve from near the inner end: backward-stable, follows the crest outwards
z0 = sp.p[np.searchsorted(sp.s, sp.L - 8.0)]
Lup = path_report("ascending from inner end", sp, rk4_flow(sp, z0, sign=+1.0))
dn = rk4_path(sp, z0, sign=-1.0, h=0.02, nmax=4000, stop_grad=-1.0)
G_end = abs(sp.GG1(dn[-1])[0])
Ldn = np.abs(np.diff(dn)).sum()
print(f"[descending from same point] length {Ldn:.2f} to |g|e^(-|z|^2/2)={G_end:.2e} at z={dn[-1]:.2f}")

# Taylor coefficients: chirp picture |c_k| ~ (2.8/sqrt(gap)) e^{-D(sqrt k)}
K0 = int((rho_out + 3) ** 2)
c = sp.taylor_coeffs(K0 + 1)
ks = np.arange(K0 + 1)
D = sp.depth_at_radius(np.sqrt(ks))
sel = (np.sqrt(ks) > rho_in + 1) & (np.sqrt(ks) < rho_out - 1)
ratio = np.abs(c[sel]) * np.exp(D[sel]) * np.sqrt(gap) / (np.pi * np.sqrt(2) * (2 * np.pi) ** -0.25)
print(f"[taylor] |c_k| e^(D(sqrt k)) / (pi sqrt2 (2pi)^(-1/4)/sqrt(gap)) over arm range: "
      f"min {ratio.min():.3f} median {np.median(ratio):.3f} max {ratio.max():.3f}")

# pinning event: |xi_k - c_k| <= eps_k = eta e^{-D(sqrt k)}, k <= K0 ; cost of the event
eps = eta * np.exp(-D)
cost_pin = np.sum(2 * np.log(1 / eps) + (np.abs(c) + eps) ** 2)
cost_depth = np.sum(2 * D)
print(f"[cost] pinning event: -log P <= {cost_pin:.0f} (of which sum 2D_k = {cost_depth:.0f}); "
      f"tentacle 2L/v ~ {2*L/v:.0f}; heuristic (g/pi) v L^2 = {gap/np.pi*v*L*L:.0f}")

# worst-case perturbation margins along the crest (pinned part, |zeta_k| <= 1)
pert = Perturbation(eps, np.ones(K0 + 1))
worst = []
for row in sc[::6]:
    i = np.searchsorted(sp.s, row[0])
    n = 1j * sp.tang[i]
    for y in (-W, 0.0, W):
        z = sp.p[i] + (row[1] + y) * n
        G, G1 = sp.GG1(z)
        hb, h1b = pert.bound(z)
        dgrad = (h1b + hb * abs(G1 / G)) / (abs(G) - hb)
        worst.append((dgrad, hb / abs(G)))
worst = np.array(worst)
print(f"[worst case] over |zeta_k|<=1: max |delta gradU| <= {worst[:,0].max():.2e} (drift margin {v/2:.3f}), "
      f"max |h|/|g| <= {worst[:,1].max():.2e}")

# random perturbation: pinned part + free GEF tail beyond K0
rng = np.random.default_rng(int(seed))
K1 = int((rho_out + 10) ** 2)
zeta = np.concatenate([
    (rng.normal(size=K0 + 1) + 1j * rng.normal(size=K0 + 1)) / np.sqrt(2) * 0.5,
    (rng.normal(size=K1 - K0) + 1j * rng.normal(size=K1 - K0)) / np.sqrt(2),
])
epsall = np.concatenate([eps, np.ones(K1 - K0)])
sp.pert = Perturbation(epsall, zeta)
sc2 = crest_scan(sp, ns=120)
report_scan("perturbed (pinned + free GEF tail k>K0)", sc2)
path_report("perturbed ascending from inner end", sp, rk4_flow(sp, z0, sign=+1.0))
