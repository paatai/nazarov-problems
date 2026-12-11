"""Adversarial test of L.9_win: heavy merging pair, light other particles, exterior mass concentrated on one side.
Small-weight analysis predicts eta_r ~ -w_{r+1}/(w_r+w_{r+1}), and far light particles on the heavy-exterior side
with eta of the wrong sign, i.e. a non-monotone eta and gaps that SHRINK under merging."""
import numpy as np
from window_eq import Exterior, solve

out = []
for beta in (0.3, 0.5, 0.8):
    for eps in (1e-2, 1e-3):
        for (dL, dR, aR) in ((0.05, 3.0, 2.0), (0.05, 1.0, 5.0), (0.05, 10.0, 20.0), (0.2, 0.2, 0.0)):
            atoms = [(4.0, -0.005), (4.0, 1.005)] + ([(aR, 1.15)] if aR > 0 else [])
            ext = Exterior(beta, dL=dL, dR=dR, atoms=atoms)
            nl, nr = 20, 20
            w = np.concatenate([np.full(nl, eps), [1.0, 1.0], np.full(nr, eps)])
            r = nl
            try:
                q, res, _ = solve(w, ext, cf=0.0, tol=1e-12)
                wm = np.concatenate([w[:r], [2.0], w[r + 2:]])
                q0 = np.concatenate([q[:r], [(q[r] + q[r + 1]) / 2], q[r + 2:]])
                qm, resm, _ = solve(wm, ext, cf=0.0, q0=q0, tol=1e-12)
            except RuntimeError as e:
                out.append(f"beta={beta} eps={eps} ext=({dL},{dR},{aR}): solver failed ({e})")
                print(out[-1], flush=True)
                continue
            g, gm = np.diff(q), np.diff(qm)
            right_b, right_a = g[r + 2:], gm[r + 1:]
            left_b, left_a = g[: r - 1], gm[: r - 1]
            relR = (right_a - right_b) / right_b
            relL = (left_a - left_b) / left_b
            out.append(f"beta={beta} eps={eps} ext=(dL={dL},dR={dR},atomR={aR}): res {max(res,resm):.0e}; pair at "
                       f"({q[r]:.3f},{q[r+1]:.3f})->{qm[r]:.3f}; light-light gaps rel. change: right min {relR.min():+.2e} "
                       f"max {relR.max():+.2e}, left min {relL.min():+.2e} max {relL.max():+.2e}")
            print(out[-1], flush=True)
with open("exp_adversarial.txt", "w") as f:
    f.write("\n".join(out) + "\n")
