"""Damped least-squares search for fixed points of the normalised Pi-map among strictly convex zonoids of
revolution (diffuse generating measures only; A = B = 0).  Unknowns: log-masses of the N polar cells, total mass
normalised to 1 (removes the scaling).  Residual R(x) = log F(m) - log m, F = normalised Pi step + mass
normalisation.  A zero of R is a fixed point of Pi modulo diag(a,a,b).  Evidence only: the binned pushforward has
a discretisation error ~1e-3 per cell, so 'converged' means residual at that floor."""
import numpy as np, json, time
from scipy.optimize import least_squares
from rev_zonoid import RevGrid, ball_measure
G = RevGrid(N=60, Nphi=320, sub=1)
_, _, mball = ball_measure(G)
def F(m):
    A, B, m2, ab = G.normalised_step(0.0, 0.0, m)
    return m2 / m2.sum()
mb = mball / mball.sum()
for _ in range(80): mb = F(mb)
def R(x):
    x = np.clip(x, -60, 60); m = np.exp(x - x.max()); m /= m.sum()
    return np.log(np.maximum(F(m), 1e-300)) - np.log(m)
print("residual at discrete ball:", np.max(np.abs(R(np.log(mb)))))
rng = np.random.default_rng(7)
out = []
for trial in range(6):
    t0 = time.time()
    pert = rng.normal(size=G.N).cumsum(); pert -= pert.mean(); pert /= np.max(np.abs(pert))
    amp = [0.5, 1.0, 2.0, 3.0, 1.5, 2.5][trial]
    x0 = np.log(mb) + amp * pert
    sol = least_squares(R, x0, method='trf', xtol=1e-12, ftol=1e-12, gtol=1e-12, max_nfev=40 * G.N, diff_step=1e-6)
    m = np.exp(sol.x - sol.x.max()); m /= m.sum()
    res = float(np.max(np.abs(R(sol.x))))
    dist = float(np.max(np.abs(np.log(m) - np.log(mb))))
    out.append(dict(trial=trial, start_amp_log=amp, residual_inf=res, dist_to_discrete_ball_log=dist, nfev=int(sol.nfev)))
    print(trial, f"amp {amp}  residual {res:.1e}  dist to ball (log) {dist:.2e}  nfev {sol.nfev}  {time.time()-t0:.0f}s", flush=True)
json.dump(out, open("rev_newton.json", "w"), indent=1)
