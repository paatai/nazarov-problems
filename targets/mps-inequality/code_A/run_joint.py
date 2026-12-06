import numpy as np, time, sys, json
from multiprocessing import Pool
from core import *

def one(args):
    N, s, gmax, init = args
    rng = np.random.default_rng(1000+s)
    g0 = None
    if init == "int":
        g0 = rng.uniform(0, 0.05, N-1)
    elif init == "g17":
        g0 = 0.7 + rng.uniform(-0.1, 0.1, N-1)
    elif init == "rand":
        g0 = rng.uniform(0, gmax, N-1)
    lam, a, R = optimize_joint(N, g0=g0, gmax=gmax, seed=s, eps=1e-3, maxiter=1500)
    lam, a, R = optimize_joint(N, g0=np.diff(lam)-1, a0=a, gmax=gmax, seed=s, eps=1e-5, maxiter=3000)
    r_true = ratio(lam, a, M=int(16*lam[-1]+400))
    return r_true, lam.tolist(), a.real.tolist(), a.imag.tolist(), init

if __name__ == "__main__":
    N = int(sys.argv[1]); starts = int(sys.argv[2]); gmax = float(sys.argv[3])
    inits = sys.argv[4].split(",") if len(sys.argv) > 4 else ["rand"]
    jobs = [(N, s, gmax, inits[s % len(inits)]) for s in range(starts)]
    t0 = time.time()
    with Pool(8) as P:
        res = P.map(one, jobs)
    res.sort(key=lambda r: r[0])
    for r in res[:6]:
        print(round(r[0],5), r[4], "gaps-1:", np.round(np.diff(r[1])-1, 2))
    print("time", round(time.time()-t0,1))
    json.dump(res[:4], open(f"joint_N{N}_g{gmax}.json","w"))
