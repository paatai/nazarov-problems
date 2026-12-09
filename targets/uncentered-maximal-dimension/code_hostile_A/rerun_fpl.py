"""Hostile audit: rerun a few of constructor A's FPL LP/MILP cases with constructor A's own functions (imported read-only)."""
import os, sys, time, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "code_A"))
import fpl_lp_nd as F   # noqa: E402
import fpl_lp_2d as F2  # noqa: E402

out = []


def run(name, U, integral=True, mod=F):
    t0 = time.time()
    if mod is F:
        r = F.tau(U, integral=integral)
    else:
        r = F2.tau(U, integral=integral)
        r["excess"] = r["tau_lp"] / r["area"] - 1
    r["name"] = name
    r["sec"] = round(time.time() - t0, 2)
    out.append(r)
    print(json.dumps(r), flush=True)


if __name__ == "__main__":
    N = 24
    y, x = np.mgrid[0:N, 0:N]
    run("2d24:disc_R10.5 (fpl_lp_2d.tau)", F2.disc(N, 10.5), mod=F2)
    run("2d24:triangle (fpl_lp_2d.tau)", x + y <= N - 1, mod=F2)
    run("2d24:plus (fpl_lp_2d.tau)", (np.abs(x - 11.5) <= 4) | (np.abs(y - 11.5) <= 4), mod=F2)
    run("2d48:disc_R23.4 (fpl_lp_nd.tau)", F.ball(48, 23.4, 2), integral=False)
    run("3d10:ball_R4.6", F.ball(10, 4.6, 3))
    run("3d10:shell_4.6_2.2", F.ball(10, 4.6, 3, hole=2.2))
    rng = np.random.default_rng(7)
    for i in range(3):
        run(f"3d7:random_{i}", F.blob(rng, 7, 3, rng.uniform(0.5, 1.5), rng.uniform(0.2, 0.7)))
    json.dump(out, open(os.path.join(HERE, "rerun_fpl.json"), "w"), indent=1)
