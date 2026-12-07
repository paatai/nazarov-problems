"""Diagnostics of the optimized block dual diag(G1, g2) for Psi_r = diag(eps U, s_r): is G1 proportional to G_U, where is the
L^{p'} mass of ||G1||_{S_1} + |g2|, and what does s2/s1 of G1 look like inside / outside the spike arc."""
import sys
import numpy as np
from check_R2_block_dual import setup

p, a, b, eps = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
pp = p / (p - 1)
for r in [float(x) for x in sys.argv[5:]]:
    bd, zeta, U, GU, s, cU, cS, K, M = setup(p, a, b, eps, r)
    grid = [(np.cos(th) * cU, np.sin(th) * cS) for th in np.linspace(0.05, 1.52, 60)]
    vals = [bd.value(*c) for c in grid]
    LB, (c1, c2) = bd.maximize([grid[int(np.argmax(vals))]], maxiter=8000)
    G1, g2 = bd.syn(c1, (2, 2)), bd.syn(c2, ())
    cfit = np.vdot(cU.ravel(), c1.ravel()) / np.vdot(cU.ravel(), cU.ravel())
    rel = np.linalg.norm(c1 - cfit * cU) / np.linalg.norm(c1)
    sv = np.linalg.svd(G1, compute_uv=False)
    tn = sv.sum(1) + np.abs(g2)
    w = tn ** pp / np.sum(tn ** pp)
    spike = np.abs(zeta + 1) <= 10 * (1 - r)
    ratio = sv[:, 1] / np.maximum(sv[:, 0], 1e-300)
    print(f"p={p} r={r}: LB={LB:.6f}  ||c1 - c*cU||/||c1|| = {rel:.3e} (c={cfit:.4f})  "
          f"L^p' share of spike arc = {w[spike].sum():.3f};  s2/s1 of G1: mean off-spike {ratio[~spike].mean():.4f}, "
          f"on spike {ratio[spike].mean():.4f}, at zeta=-1 {ratio[M // 2]:.4f};  |g2| off-spike max {np.abs(g2[~spike]).max():.3e}",
          flush=True)
    wt = tn ** (pp - 1)
    print(f"     sigma_2 share: int s2 / int(s1+s2) = {sv[:, 1].sum() / sv.sum():.3e};  weighted by tn^(p'-1): "
          f"{np.sum(wt * sv[:, 1]) / np.sum(wt * sv.sum(1)):.3e};  max s2 = {sv[:, 1].max():.3e} vs max s1 = {sv[:, 0].max():.3e};  "
          f"||G1(-1)||_S1 = {sv[M // 2].sum():.3e}, median ||G1||_S1 = {np.median(sv.sum(1)):.3e}", flush=True)
