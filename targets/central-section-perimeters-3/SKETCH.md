Curated by Paata Ivanisvili

# Sketch: constant perimeters of central sections, bodies that are only Hausdorff-close to the ball (N114)

Constructor A. Started 22 December 2026, 05:46 PT. Main problem: N114 (the local question of Alfonseca, Nazarov, Ryabogin, Yaskin).

**Notation.** rho = 1+f radial function, f even, F(theta,tau) = sqrt(rho^2 + rho_tau^2), per(u) = int over the great circle C_u of F = 2 pi.
I = X-ray transform on the unit tangent bundle, R = Funk transform, C = cosine transform. e = F-1, G = F-1-f = f_tau^2/(F+1+f).

**Exact consequences of per = 2 pi.**
(1) R f = - I[G], so ||f||_{L^2} <= C || |grad f|^2 ||_{L^2} (I gains 1/2 derivative on functions that are smooth in the fibre; verified Lemma X).
(2) e = (F^2-1)/2 - e^2/2 and F^2 - 1 = T(tau,tau) with the tensor T = (2f+f^2) g_0 + df x df. So for every even test function w
    int (2f+f^2)(Delta+2)w + int w|grad f|^2 + int cof(Hess w)(grad f, grad f) = int over SS^2 of e^2 (C^{-1}w)(theta x tau).
    The left side is the weak form of 2(Delta f - det Hess f) + lower order. The right side is quadratic in e = O(|f|+|grad f|^2).

**Main idea (03 lines).** By convexity f is semiconcave (Hess f <= 1+o(1)), so |grad f|^2 <= C M f (M = maximal function). This is critical: it does not close (1).
Improvement: for every eta there is eps_0 with |grad f|^2 <= eta M_p f if ||f||_infty <= eps_0. Proof by blow-up at the scale lambda = |grad f(x)|: the limit is an entire
convex solution of det D^2 psi = 1 that stays at bounded mean distance from |y|^2/2, so psi - |y|^2/2 is constant (Joergens-Calabi-Pogorelov), but its gradient at 0 has length 1.
Then (1) gives ||f||_2 <= C eta ||f||_2, so f = 0. No Campanato iteration and no C^2 theorem is needed.

**Points to check.** (a) right side of (2) at the scale lambda: kernel of C^{-1} is c |<x,u>|^{-4} (finite part), decay (lambda/r)^4 away from the point, because e^2 is smooth in tau;
(b) means of e^2 over B(x,r) are <= C_eta eps lambda^2 for all r (maximal function bound at x).

**Other directions.** Same method with a smooth body K_1 close to the ball in place of the ball (uniqueness, N115, one body smooth). Regularity of solutions far from the ball: the principal part is
"Gauss curvature = known function"; the sign of the known function is the problem. Global question: open.

**Attempt in the opposite direction.** Non-convex examples exist (Theorem C of the first target); they are blow-down copies of solutions of phi + Op_0(|grad phi|^2) = 0 at small scales. Convexity excludes exactly
these scales. A convex counterexample near the ball is impossible if (a), (b) are right.
