"""Explicit constants of the blind reconstruction C (mps-inequality, third pass).

Formulas (see blind_reconstruction_C.md, Sections 2-4):
  kM      = 2 + sqrt(2)                      (MPS factor of Lemma 6.4(ii))
  A       = 2**(pi*kappa/2)                  (L^2 factor of a twisted dyadic piece)
  E_eta   = 1/(1 - exp(-eta))
  beta    = A*kM*eta + eps/sqrt(2)
  L_eps   = log(1 + eps**-2)
  S(eps)  = 2 + 3 log 2 + pi^2/12 + (1+eps^2)(1+L_eps) + L_eps^2/2        (0 < eps <= 1/2)
  rho0    = 4*A*beta + kappa*S(eps)
  R1:  c_G  >= (1 - rho0)/E_eta
  R2:  C_H  <= (E_eta + 2*L_up + 2*L_down)/(1 - rho0),
       L_up  = (1/pi)(eps^-2 + 2 log(1/eps) + 2.47),  L_down = 0.8420 + 2*kM*beta.
The optimisation is done in floating point; the reported constants are then recomputed
with mpmath (40 digits) at the rounded parameters and rounded in the safe direction.
"""
import math

import mpmath as mp
from scipy.optimize import minimize

mp.mp.dps = 40
KM = 2 + math.sqrt(2)


def parts(kappa, eta, eps, lib=math):
    A = lib.exp(lib.pi * kappa * lib.log(2) / 2)
    E = 1 / (1 - lib.exp(-eta))
    beta = A * KM * eta + eps / lib.sqrt(2)
    Le = lib.log(1 + eps ** -2)
    S = 2 + 3 * lib.log(2) + lib.pi ** 2 / 12 + (1 + eps ** 2) * (1 + Le) + Le ** 2 / 2
    rho0 = 4 * A * beta + kappa * S
    Lup = (eps ** -2 + 2 * lib.log(1 / eps) + 2.47) / lib.pi
    Ldown = 0.8420 + 2 * KM * beta
    return dict(A=A, E=E, beta=beta, S=S, rho0=rho0, Lup=Lup, Ldown=Ldown)


def cG(kappa, eta, eps, lib=math):
    p = parts(kappa, eta, eps, lib)
    return (1 - p["rho0"]) / p["E"]


def CH(kappa, eta, eps, lib=math):
    p = parts(kappa, eta, eps, lib)
    if p["rho0"] >= 1:
        return float("inf")
    return (p["E"] + 2 * p["Lup"] + 2 * p["Ldown"]) / (1 - p["rho0"])


def opt_R1(kappa):
    best = None
    for e0 in [0.005, 0.01, 0.02, 0.04, 0.08, 0.15]:
        for h0 in [0.01, 0.02, 0.03, 0.04]:
            f = lambda v: -cG(kappa, v[0], v[1]) if (1e-7 < v[0] <= 1 and 1e-7 < v[1] <= 0.5) else 1e9
            r = minimize(f, [h0, e0], method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-14, maxiter=20000))
            if best is None or r.fun < best.fun:
                best = r
    return best.x, -best.fun


def opt_R2(kappa):
    best = None
    for e0 in [0.08, 0.1, 0.12, 0.15, 0.2]:
        for h0 in [0.01, 0.015, 0.02, 0.03]:
            f = lambda v: CH(kappa, v[0], v[1]) if (1e-7 < v[0] <= 1 and 1e-7 < v[1] <= 0.5) else 1e9
            r = minimize(f, [h0, e0], method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-12, maxiter=20000))
            if best is None or r.fun < best.fun:
                best = r
    return best.x, best.fun


def kappa0():
    # largest kappa with inf_eps (2 sqrt2 A eps + kappa S(eps)) < 1 (the eta -> 0 limit of rho0 < 1)
    def g(kappa):
        A = math.exp(math.pi * kappa * math.log(2) / 2)
        best = min(4 * A * e / math.sqrt(2) + kappa * parts(kappa, 1e-12, e)["S"]
                   for e in [i / 20000 for i in range(1, 10001)])
        return best
    lo, hi = 0.0, 0.2
    for _ in range(60):
        mid = (lo + hi) / 2
        if g(mid) < 1:
            lo = mid
        else:
            hi = mid
    return lo


def report(out):
    def pr(s=""):
        print(s)
        out.write(s + "\n")

    pr("Constants of blind reconstruction C (natural logarithm in the hypothesis)")
    pr("=" * 78)
    pr("R1: c_G(kappa) >= (1-rho0)/E_eta ;  R2/R3: C_H(kappa) <= (E_eta+2Lup+2Ldown)/(1-rho0)")
    pr("")
    # Headline values with rounded parameters, recomputed in mpmath.
    head = []
    for kappa_s in ["0.001", "0.005"]:
        kappa = float(kappa_s)
        (eta, eps), val = opt_R1(kappa)
        eta_r, eps_r = round(eta, 4), round(eps, 4)
        km = mp.mpf(kappa_s)
        v = cG(km, mp.mpf(str(eta_r)), mp.mpf(str(eps_r)), lib=mp)
        p = parts(km, mp.mpf(str(eta_r)), mp.mpf(str(eps_r)), lib=mp)
        inv = 1 / v
        pr(f"R1, kappa={kappa_s}: float optimum eta={eta:.6f} eps={eps:.6f} -> 1/c = {1/val:.4f}")
        pr(f"   rounded eta={eta_r}, eps={eps_r}: A={mp.nstr(p['A'],10)} E_eta={mp.nstr(p['E'],10)} "
           f"beta={mp.nstr(p['beta'],10)} S={mp.nstr(p['S'],10)}")
        pr(f"   rho0 = 4A*beta + kappa*S = {mp.nstr(4*p['A']*p['beta'],10)} + {mp.nstr(km*p['S'],10)} "
           f"= {mp.nstr(p['rho0'],10)}")
        pr(f"   c_G >= 1/{mp.nstr(inv, 12)}  (stated: 1/{math.ceil(float(inv)*10)/10})")
        head.append(("R1", kappa_s, eta_r, eps_r, inv))
    for kappa_s in ["0.001", "0.005"]:
        kappa = float(kappa_s)
        (eta, eps), val = opt_R2(kappa)
        eta_r, eps_r = round(eta, 4), round(eps, 4)
        km = mp.mpf(kappa_s)
        e_, h_ = mp.mpf(str(eps_r)), mp.mpf(str(eta_r))
        v = CH(km, h_, e_, lib=mp)
        p = parts(km, h_, e_, lib=mp)
        pr(f"R2, kappa={kappa_s}: float optimum eta={eta:.6f} eps={eps:.6f} -> C = {val:.4f}")
        pr(f"   rounded eta={eta_r}, eps={eps_r}: A={mp.nstr(p['A'],10)} E_eta={mp.nstr(p['E'],10)} "
           f"beta={mp.nstr(p['beta'],10)} S={mp.nstr(p['S'],10)}")
        pr(f"   rho0={mp.nstr(p['rho0'],10)}  Lup={mp.nstr(p['Lup'],10)}  Ldown={mp.nstr(p['Ldown'],10)}")
        pr(f"   C_H <= {mp.nstr(v, 12)}  (stated: {math.ceil(float(v)*10)/10})")
        head.append(("R2", kappa_s, eta_r, eps_r, v))
    pr("")
    pr("Theorem D check (kappa=0, eta=0.0167, eps=0.1201): C = %.4f (paper: 260.068...)" % CH(0.0, 0.0167, 0.1201))
    pr("Lattice MPS check (kappa=0, no cutoff needed, eps->0): 1/c = %.4f" % (1 / max(cG(0.0, h / 10000, 1e-12) for h in range(100, 800))))
    pr("")
    pr("Table (optimised in floating point; not rounded):")
    pr(f"{'kappa':>10} {'1/c_G (R1)':>14} {'eta':>8} {'eps':>8} {'C_H (R2)':>12} {'eta':>8} {'eps':>8}")
    for kappa in [0.0, 1e-4, 5e-4, 1e-3, 2e-3, 3e-3, 5e-3, 1e-2, 1.5e-2, 2e-2, 2.5e-2]:
        (h1, e1), v1 = opt_R1(kappa)
        (h2, e2), v2 = opt_R2(kappa)
        s1 = f"{1/v1:14.3f}" if v1 > 0 else f"{'---':>14}"
        s2 = f"{v2:12.3f}" if v2 < 1e8 else f"{'---':>12}"
        pr(f"{kappa:10.4g} {s1} {h1:8.4f} {e1:8.4f} {s2} {h2:8.4f} {e2:8.4f}")
    pr("")
    k0 = kappa0()
    pr(f"Range of the method: rho0 < 1 is possible iff kappa < kappa_0 = {k0:.5f} (eta -> 0, eps <= 1/2).")
    return head


if __name__ == "__main__":
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "constants_blind_C.txt"), "w") as out:
        report(out)
