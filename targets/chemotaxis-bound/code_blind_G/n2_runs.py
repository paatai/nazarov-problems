"""Driver for N2: main table, a time-step refinement check, and a strong-reaction variant (eps = gamma)."""
import numpy as np
import n2_halftime as m

print("main table (eps=1, theta=1, chi=gamma, M0=20 gamma)")
print("    L  gamma   tau_C      tau_C*gamma/L^2   log(gamma)")
for L in (8.0, 16.0):
    for g in (64, 256, 1024, 4096):
        tau, n, dt = m.run(g, L)
        print(f"{L:5.0f}  {g:5d}  {tau:.5f}   {tau*g/L**2:.4f}           {np.log(g):.3f}", flush=True)

print("refinement check (L=8): nsteps_est 6000 vs 24000")
for g in (256, 4096):
    t1 = m.run(g, 8.0, nsteps_est=6000)[0]
    t2 = m.run(g, 8.0, nsteps_est=24000)[0]
    print(f"gamma={g}: {t1:.5f} {t2:.5f}  rel.diff {abs(t1-t2)/t2:.2e}", flush=True)

print("strong reaction variant: eps = gamma (chi*gamma/eps = gamma)")
orig = m.run
def run_eps(g, L, B=20.0, nsteps_est=6000):
    # same as m.run with eps = gamma: patch by rescaling time inside a copy
    import types
    src = open('n2_halftime.py').read().replace("theta, chi, eps = 1.0, float(g), 1.0",
                                                "theta, chi, eps = 1.0, float(g), float(g)")
    mod = types.ModuleType('n2v'); exec(compile(src, 'n2v', 'exec'), mod.__dict__)
    return mod.run(g, L, B=B, nsteps_est=nsteps_est)
for g in (64, 256, 1024):
    tau, n, dt = run_eps(g, 8.0, B=20.0/ g)   # M0 = 20 (so eps*M0/gamma = 20, M0/theta = 20)
    print(f"L=8 gamma={g}: tau_C={tau:.5f}  tau_C*gamma/L^2={tau*g/64:.4f}", flush=True)
