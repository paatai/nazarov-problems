import numpy as np, sys, time
from configs import config
from vt_greedy import greedy
from pt_lp import pt_lp
seed, trial = int(sys.argv[1]), int(sys.argv[2])
mu, B, delta, kappa, info = config(seed, trial)
r = greedy(mu, B, delta, kappa, N=8000)
print("greedy VT:", {k: round(float(r[k]),5) for k in ['s','obj','target','muA','Etau']})
for (Nx, Nt, Ny) in [(150, 41, 300), (300, 81, 600), (500, 101, 1000)]:
    t0 = time.time()
    q = pt_lp(mu, B, delta, kappa, Nx=Nx, Nt=Nt, Ny=Ny)
    print(f"PT LP Nx={Nx} Nt={Nt} Ny={Ny}: lp={q['lp']:.5f} target={q['target']:.5f} muA={q['muA']:.5f} status={q['status']} ({time.time()-t0:.1f}s)")
