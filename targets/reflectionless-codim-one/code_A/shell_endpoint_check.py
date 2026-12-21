"""Numerical sanity check for the endpoint s = d-1 of Claim 1b (evidence only, not proof).

constructor_A.md, Lemma C.2' / Theorem C(ii): for s = d-1 Newton's shell theorem gives, for r != rho,

    J(r, rho) = E[(x - y) . y |x - y|^{-d}] = -rho^{2-d} * 1{rho > r}

(x uniform on S_r, y uniform on S_rho), and on the diagonal the antisymmetrized shell integrand equals
-|x - y|^{2-d}, whose mean D(rho) = E[|x - y|^{2-d}] over S_rho x S_rho is finite and positive.
The script evaluates J off the diagonal by the same one-dimensional angular integral as
shell_lemma_check.py and compares with the closed form; it also evaluates D(rho).
"""
import math

from scipy import integrate

from shell_lemma_check import QUAD, J_direct, angular_density_norm


def D_diag(rho, d, cd):
    g = lambda t: (4.0 * rho * rho * math.sin(t / 2.0) ** 2) ** ((2 - d) / 2.0) * math.sin(t) ** (d - 2)
    return cd * integrate.quad(g, 0.0, math.pi, **QUAD)[0]


def main():
    worst = 0.0
    for d in (3, 4, 5):
        s = d - 1.0
        cd = angular_density_norm(d)
        for rho in (1.0, 2.0):
            for r in (0.2, 0.7, 0.95, 1.05, 1.5, 1.9, 2.1, 3.0, 6.0):
                if abs(r - rho) < 1e-12:
                    continue
                jd = J_direct(r, rho, d, s, cd)
                exact = -(rho ** (2 - d)) if rho > r else 0.0
                worst = max(worst, abs(jd - exact))
                print(f"d={d} rho={rho} r={r}: J direct {jd:+.10f}  closed form {exact:+.10f}")
            print(f"d={d} rho={rho}: D(rho) = E|x-y|^(2-d) on S_rho x S_rho = {D_diag(rho, d, cd):.10f}")
    print(f"max |J direct - closed form| = {worst:.2e}")


if __name__ == "__main__":
    main()
