"""R2 sanity check, refined (evidence only).
Psi_r = V_{-r} Phi_0 + eps U  (U = BNP weird function with parameters a, b).
  LBopt = optimized certified lower bound for dist(Psi_r, H^p) (weak duality, dual.py), initialized at the dual test
          functions of Prop. 2.4;
  UB    = ||Psi_r||_p;
  HL    = lower estimate of ||H_{Psi_r}|| (hankel.py; all restarts are reported via their spread).
If LBopt > HL then (assuming HL is the true norm, which the agreement of all restarts supports) Psi_r is weird.
usage: python3 check_R2b.py p a b eps1 [eps2 ...]
"""
import sys
import warnings
warnings.filterwarnings("ignore")
import numpy as np
from scipy.optimize import minimize
import bnp_weird as bw
from hankel import HankelProblem
from dual import DualProblem

p = float(sys.argv[1])
a_par, b_par = float(sys.argv[2]), float(sys.argv[3])
epss = [float(x) for x in sys.argv[4:]] or [1.0]
q = 2 * p / (p - 2)
pp = p / (p - 1)
M = 8192
d = bw.build_U(a=a_par, b=b_par, M=M, verbose=False)
zeta, U, G_U = d["zeta"], d["U"], d["G_U"]


def kpow(rho, z, s):
    return np.power(((1 - rho ** 2) / (1 - rho * z) ** 2).astype(complex), 1.0 / s)


def Lp_op(F, s):
    return np.mean(np.linalg.norm(F, ord=2, axis=(1, 2)) ** s) ** (1 / s)


NU = 96
hU, cU, valsU = HankelProblem(U, q, NU).maximize(restarts=8, seed=1)
print(f"p={p}, (a,b)=({a_par},{b_par}): ||H_U|| = {hU:.8f} (restart spread {valsU.max() - valsU.min():.1e}), dist(U)=1", flush=True)
for eps in epss:
    lim_d = (1 + eps ** p) ** (1 / p)
    lim_h = (1 + eps ** p * hU ** p) ** (1 / p)
    print(f" eps={eps}: predicted lim dist = {lim_d:.6f}, predicted limsup ||H|| <= {lim_h:.6f}, limit gap {lim_d - lim_h:.6f}")
    print("    r    |  LB2term    LBopt      UB      |  HL (spread)          | LBopt-HL  ")
    for r in [0.0, 0.5, 0.8, 0.9, 0.95, 0.97]:
        rho = -r
        w = (zeta - rho) / (1 - rho * zeta)
        Psi = np.zeros((M, 2, 2), dtype=complex)
        Psi[:, 0, 0] = np.conj(w) * kpow(rho, zeta, p)
        Psi = Psi + eps * U
        UB = Lp_op(Psi, p)
        K = int(min(1400, max(NU, 12 / (1 - r))))
        dp = DualProblem(Psi, p, K)
        G1 = np.zeros((M, 2, 2), dtype=complex)
        G1[:, 0, 0] = zeta * kpow(rho, zeta, pp)
        c1, cG = dp.analysis(G1), dp.analysis(G_U)
        best2 = max(((dp.value(np.cos(t) * c1 + np.sin(t) * np.exp(1j * s) * cG), t, s)
                     for t in np.linspace(0.01, 1.56, 80) for s in np.linspace(0, 2 * np.pi, 16, endpoint=False)))
        LB2, t0, s0 = best2
        init = np.cos(t0) * c1 + np.sin(t0) * np.exp(1j * s0) * cG
        LBopt, _ = dp.maximize([init], maxiter=20000)
        LBopt = max(LBopt, LB2)
        N = K
        hp = HankelProblem(Psi, q, N)
        s1 = np.zeros((M, 2), dtype=complex)
        s1[:, 0] = kpow(rho, zeta, q)
        c_s1 = hp.analysis(s1)
        c_U = np.zeros((N + 1, 2), dtype=complex)
        c_U[: NU + 1] = cU
        c_U /= np.mean(np.linalg.norm(hp.synth(c_U), axis=1) ** q) ** (1 / q)
        inits = [c_s1, c_U] + [c_s1 + t * np.exp(1j * ph) * c_U for t in [0.5, 1.0, 2.0] for ph in [0, np.pi / 2, np.pi, 3 * np.pi / 2]]
        HL, _, vals = hp.maximize(restarts=4, inits=inits, seed=2, maxiter=6000)
        print(f"   {r:4.2f}  |  {LB2:.6f}   {LBopt:.6f}   {UB:.6f} |  {HL:.6f} ({vals.max() - np.sort(vals)[-2]:.1e}) | {LBopt - HL:+.6f}", flush=True)
