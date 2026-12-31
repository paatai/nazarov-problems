# Curated by Paata Ivanisvili
"""Direct numerical test of the final inequality (Theorem 1 of blind_reconstruction_A.md).

For frequencies lam (Im >= 0) and R > 1 let K2(lam, R) = sup |p(R)| / ||p||_{L^2(-1,1)} over the span of
exp(i lam_j t).  Then sup |p(R)| / sup_{[-1,1]} |p| <= sqrt(2) K2, and K2^2 = v^T G^{-1} conj(v) with the
Gram matrix G and v_j = exp(i R lam_j).  We compute K2 with high-precision linear algebra and compare
sqrt(2) K2 with rho^{n-1}, rho = R + sqrt(R^2-1), for random frequencies on many scales and for the output
of a local maximization.  The theorem predicts a polynomial bound in n for the ratio, uniformly in R and lam.
Nothing in the proof depends on this file.
"""
import sys
import numpy as np
from flint import acb, acb_mat, arb, ctx
from scipy.optimize import minimize

ctx.prec = 900


def logratio(lam, R):
    """log( sqrt(2) K2 / rho^{n-1} )"""
    n = len(lam)
    L = [acb(arb(float(l.real)), arb(float(l.imag))) for l in lam]
    Lc = [acb(arb(float(l.real)), arb(float(-l.imag))) for l in lam]
    I = acb(0, 1)
    rows = []
    for j in range(n):
        row = []
        for k in range(n):
            w = L[k] - Lc[j]
            row.append(acb(2) if (w.real == 0 and w.imag == 0) else 2 * w.sin() / w)
        rows.append(row)
    G = acb_mat(rows)
    R_ = arb(float(R))
    v = [(I * R_ * l).exp() for l in L]
    vb = acb_mat([[acb(x.real, -x.imag)] for x in v])
    try:
        sol = G.solve(vb)
    except ZeroDivisionError:  # Gram matrix not certified invertible at this precision
        return None
    val = acb(0)
    for j in range(n):
        val += v[j] * sol[j, 0]
    q = val.real
    if not (q > 0) or float((q.rad() / q.mid()).mid()) > 1e-6:
        return None
    lr = (q.log() / 2 + arb(2).log() / 2) - (n - 1) * (R_ + (R_ * R_ - 1).sqrt()).log()
    return float(lr.mid())


def legendre_poly_logratio(n, R):
    """same quantity for algebraic polynomials of degree n-1 (all frequencies equal)"""
    R_ = arb(float(R))
    P0, P1 = arb(1), R_
    s = P0 * P0 / 2
    for k in range(1, n):
        s += arb(2 * k + 1) / 2 * P1 * P1
        P0, P1 = P1, ((2 * k + 1) * R_ * P1 - k * P0) / (k + 1)
    lr = (s.log() / 2 + arb(2).log() / 2) - (n - 1) * (R_ + (R_ * R_ - 1).sqrt()).log()
    return float(lr.mid())


def main():
    rng = np.random.default_rng(3)
    Rs = [1.0001, 1.02, 1.3, 2.0, 5.0, 100.0, 1e8]
    print("ratio = sqrt(2) K2 / rho^(n-1);  'poly' = all frequencies equal; 'max' = maximum over random configurations")
    print("%3s %10s %10s %12s %12s   %s" % ("n", "R", "poly", "max real", "max complex", "scale of the maximizer (real case)"))
    for n in [2, 3, 5, 8, 12, 16]:
        for R in Rs:
            best = [-1e9, -1e9]
            arg = None
            for trial in range(60):
                scale = 10 ** rng.uniform(-1.5, 2.0)
                kind = trial % 3
                if kind == 0:
                    lam = scale * rng.uniform(-1, 1, n)
                elif kind == 1:
                    lam = scale * rng.standard_normal(n)
                else:  # two clusters
                    lam = scale * np.where(rng.uniform(size=n) < 0.5, -1, 1) + 0.05 * rng.standard_normal(n)
                a = logratio(lam.astype(complex), R)
                if a is not None and a > best[0]:
                    best[0], arg = a, scale
                lamc = lam + 1j * rng.exponential(10 ** rng.uniform(-1.5, 1.5), n)
                b = logratio(lamc, R)
                if b is not None and b > best[1]:
                    best[1] = b
            print("%3d %10g %10.4f %12.4f %12.4f   %.3g" % (
                n, R, np.exp(legendre_poly_logratio(n, R)), np.exp(best[0]), np.exp(best[1]), arg))
            sys.stdout.flush()
    print("local maximization over real frequencies (Nelder-Mead from random starts)")
    for n in [3, 4, 5, 6]:
        for R in [1.02, 1.3, 2.0, 10.0]:
            top = -1e9
            for st in range(6):
                x0 = 10 ** rng.uniform(-0.5, 1.2) * rng.uniform(-1, 1, n)
                f = lambda x: -(logratio(x.astype(complex), R) or -50.0)
                r = minimize(f, x0, method="Nelder-Mead", options=dict(maxiter=250, xatol=1e-3, fatol=1e-6))
                if -r.fun > top:
                    top, xb = -r.fun, r.x
            print("   n = %d R = %-5g  poly %.4f   best found %.4f   at spread %.3g" % (
                n, R, np.exp(legendre_poly_logratio(n, R)), np.exp(top), xb.max() - xb.min()))
            sys.stdout.flush()


if __name__ == "__main__":
    main()
