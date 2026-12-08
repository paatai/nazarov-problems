"""Audit B: spot check of the identity behind a uniform L^2 bound for partial minimizers (evidence only; single-threaded).

For g = f + k_lambda(f), G = grad Phi(g), F = G + lam k in H^2:  R := |g| phi'(|g|) + lam |k|^2 = f conj(G) + k conj(F), and
k conj(F) has only negative frequencies, so  ||R||^2 + (mean R)^2 = 2 ||P_+(f conj G)||^2 <= 2 Mphi^2 ||f||^2.
On the periodic grid the product k conj(F) aliases, so the two sides agree only up to discretization error.
"""
import numpy as np
from tails_auditB import AN, PowFun, partial_min, inputs, proj, nrm


def main():
    rng = np.random.default_rng(7)
    lam = 1e-6
    for fun in (PowFun(0.75, 1.0), PowFun(0.75, 5.16479299)):
        print(f"alpha={fun.a} s={fun.s} Mphi={fun.Mphi:.4f} lam={lam:g}")
        for name, fv in inputs(rng):
            g, kv, G, el = partial_min(fv, fun, lam)
            ag = np.abs(g)
            R = ag * fun.dphi(ag) + lam * np.abs(kv) ** 2
            lhs = nrm(R) ** 2 + np.mean(R) ** 2
            rhs = 2 * nrm(proj(fv * np.conj(G), AN)) ** 2
            bound = 2 * fun.Mphi ** 2 * nrm(fv) ** 2
            print(f"  {name:22s} ||g||^2={nrm(g)**2:6.3f} (3||f||^2={3*nrm(fv)**2:.2f}) | ||R||^2+(mean R)^2={lhs:.6f}  "
                  f"2||P+(f conj G)||^2={rhs:.6f}  rel.diff={abs(lhs-rhs)/rhs:.1e}  bound 2Mphi^2||f||^2={bound:.3f}")
        print()


if __name__ == "__main__":
    main()
