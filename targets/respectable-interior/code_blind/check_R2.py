"""Numerical sanity check of R2 (evidence only), with the BNP weird function U (bnp_weird.py).

Psi_r := V_{-r} Phi_0 + eps U  (by R1, Psi_r is weird iff Phi_0 + eps V_r U is weird).
For each r we report
  LB  = certified (up to quadrature) LOWER bound for dist(Psi_r, H^p): max_{a,b} |<Psi_r,G>| / ||G||_{p'},
        G = a V#_{-r} diag(z,0) + b e^{i psi} G_U   (the dual test functions of Prop. 2.4);
  UB  = ||Psi_r||_p  (upper bound for the distance, candidate Q = 0);
  HL  = LOWER estimate of ||H_{Psi_r}|| by maximization over polynomials f (not a certified upper bound!).
Predictions of the proof: dist -> (1+eps^p)^{1/p};  limsup ||H|| <= (1 + eps^p ||H_U||^p)^{1/p}.
"""
import sys
import numpy as np
from scipy.optimize import minimize_scalar, minimize
import bnp_weird as bw
from hankel import HankelProblem

p = float(sys.argv[1]) if len(sys.argv) > 1 else 4.0
q = 2 * p / (p - 2)
pp = p / (p - 1)
M = 4096
d = bw.build_U(M=M, verbose=True)
zeta, U, G_U = d["zeta"], d["U"], d["G_U"]


def kpow(rho, z, s):
    return np.power(((1 - rho ** 2) / (1 - rho * z) ** 2).astype(complex), 1.0 / s)


def Lp_op(F, s):
    return np.mean(np.linalg.norm(F, ord=2, axis=(1, 2)) ** s) ** (1 / s)


def Lp_S1(G, s):
    return np.mean(np.sum(np.linalg.svd(G, compute_uv=False), axis=1) ** s) ** (1 / s)


def pair(A, B):
    return np.mean(np.trace(A @ B, axis1=1, axis2=2))


# --- Hankel norm of U itself
NU = 64
hpU = HankelProblem(U, q, NU)
hU, cU, valsU = hpU.maximize(restarts=24, seed=1)
print(f"p={p}, q={q:.4f}:  ||H_U|| (best of 24 local maxima) = {hU:.8f};  dist(U,H^p) = ||U||_p = 1 (certified by G_U)")
print(f"   distinct local maxima found: {np.unique(np.round(valsU, 6))}")

rows = []
for eps in [1.0, 0.5]:
    lim_d = (1 + eps ** p) ** (1 / p)
    lim_h = (1 + eps ** p * hU ** p) ** (1 / p)
    print(f"\n eps = {eps}:  predicted lim dist = {lim_d:.6f};  predicted limsup ||H|| <= {lim_h:.6f}")
    print("    r    |  LB(dist)   UB(dist)  |  HL(||H||)  | LB - HL  | verdict")
    for r in [0.0, 0.5, 0.7, 0.8, 0.9, 0.95]:
        rho = -r
        w = (zeta - rho) / (1 - rho * zeta)                   # phi_{-r}(zeta)
        Phi_r = np.zeros((M, 2, 2), dtype=complex)
        Phi_r[:, 0, 0] = np.conj(w) * kpow(rho, zeta, p)      # V_{-r} Phi_0, Phi_0 = diag(conj z, 0)
        Psi = Phi_r + eps * U
        UB = Lp_op(Psi, p)
        G1 = np.zeros((M, 2, 2), dtype=complex)
        G1[:, 0, 0] = zeta * kpow(rho, zeta, pp)              # V#_{-r} diag(z, 0) = z V^{(p')}_{-r} diag(1, 0)
        a1, a2 = pair(Psi, G1), pair(Psi, G_U)

        def negLB(xx):
            th, ps = xx
            G = np.cos(th) * G1 + np.sin(th) * np.exp(1j * ps) * G_U
            return -abs(pair(Psi, G)) / Lp_S1(G, pp)
        best = min((minimize(negLB, [th0, ps0], method="Nelder-Mead", options={"xatol": 1e-10, "fatol": 1e-13})
                    for th0 in np.linspace(0.1, 1.4, 5) for ps0 in [0.0, 1.5, 3.0]), key=lambda r_: r_.fun)
        LB = -best.fun
        N = 96 if r <= 0.8 else (192 if r <= 0.9 else 384)
        hp = HankelProblem(Psi, q, N)
        # structured initializations: S_{-r} e_1 (maximizer for V_{-r}Phi_0) combined with the maximizer for U
        s1 = np.zeros((M, 2), dtype=complex)
        s1[:, 0] = kpow(rho, zeta, q)
        c_s1 = hp.analysis(s1)
        c_U = np.zeros((N + 1, 2), dtype=complex)
        c_U[: NU + 1] = cU
        c_U /= np.mean(np.linalg.norm(hp.synth(c_U), axis=1) ** q) ** (1 / q)
        inits = [c_s1, c_U] + [c_s1 + t * np.exp(1j * ph) * c_U for t in [0.3, 0.7, 1.0, 1.5] for ph in [0, np.pi / 2, np.pi, 3 * np.pi / 2]]
        HL, _, vals = hp.maximize(restarts=8, inits=inits, seed=2)
        verdict = "weird (if HL ~ ||H||)" if LB > HL + 1e-6 else "undecided"
        print(f"   {r:4.2f}  |  {LB:.6f}   {UB:.6f}  |  {HL:.6f}   | {LB - HL:+.6f} | {verdict}")
        rows.append((eps, r, LB, UB, HL))
np.savetxt(f"check_R2_p{p:g}.csv", np.array(rows), delimiter=",", header="eps,r,LB_dist,UB_dist,HL_hankel", fmt="%.8f")
