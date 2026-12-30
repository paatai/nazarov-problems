Curated by Paata Ivanisvili

# Blind reconstruction A (target turan-exact-l2): early notes, kept for the record (the proofs are in ../blind_reconstruction_A.md)

Started: Tuesday 29 December 2026, 2:34 PM PT. Level of information: 1 (statements only).

## Skeleton / first ideas (saved early; see the final sections for the proofs)

* Reverse the time: s = b - t, F(s) = p(b - s) = sum of e^{-mu_j s}, mu_j = i lambda_j, Re mu_j >= 0. Then Theorem 2 asks for a polynomial Q of
  degree <= n-1 with Q(b) = F(b) and int_0^c |Q|^2 <= int_0^c |F|^2 for all 0 < c <= b ("causal contraction").
* Feynman parameters: 1/prod(w + mu_j) = average over the simplex of 1/(w + mu_x)^n, mu_x = sum x_j mu_j. So F = E_x e^{-mu_x s} q_x(s) with q_x polynomials.
  Candidate: Q(s) = E_x e^{-mu_x b} q_x(s). (To be tested.)
* General nondecreasing weights in Theorem 1 + minimax would also give Theorem 2.

## Progress note 1 (written 3:12 PM PT)

* Operator form of the candidate (original time t >= 0, h(t) = E_x e^{-mu_x t} = (n-1)! u(t)/t^{n-1}, u = fundamental solution of prod(d/dt + mu_j)):
  T = (-d/dt)^{-n} h(t) prod_j (mu_j - d/dt), anticausal; T p is a polynomial of degree <= n-1 for p in H_Lambda and (Tp)(0) = p(0).
  Theorem 2 follows for all p, b, a at once if ||T|| <= 1 on L^2(0,infinity).
* Adjoint form: ||T|| <= 1 iff for all r in C_c^infty(0,infinity): int |prod(d/dt + mu_j)(u r)|^2 <= int |(d/dt)^n (t^{n-1} r/(n-1)!)|^2.
* n = 2, real frequencies, delta = lambda_1 - lambda_2: the left side equals int 2|r'|^2 + |u|^2 |r''|^2, u = 2 sin(delta t/2)/delta (up to a phase),
  the right side is int 2|r'|^2 + t^2 |r''|^2. So the case n = 2 is proved (|u| <= t).
* Numerically (random spectra) the inequality also holds for n = 3.

## Progress note 2 (KEY IDEA FOUND, written 3:21 PM PT)

Transform side. Let z_j-variables zeta_j = z + mu_j (Re z > 0, Re mu_j >= 0) and for x in the standard simplex Delta let m_x(z) = 1/(sum_j x_j/(z+mu_j)) (harmonic mean).
* m_x maps the right half plane into itself, m_x(z) = z + O(1) at infinity, so F -> F o m_x is a contraction on H^2 of the half plane (for real frequencies an
  isometry: Boole's measure preserving maps), and it is causal because Re m_x(z) >= Re z.
* Projective change of variables y_j = (x_j/zeta_j)/sum_k(x_k/zeta_k) on the simplex, dy = prod(1/zeta_j) (sum x_k/zeta_k)^{-n} dx, sum y_j zeta_j = m_x:
      int_Delta m_x^n W(m_x) dx = prod_j (z+mu_j) * int_Delta W(z + mu_y) dy.
* If g_0 in L^2(a,b) represents q -> q(0) on polynomials of degree < n, then hat g_0(z) = 1 + z^n W_0(z), and
      hat g(z) := int_Delta hat g_0(m_x(z)) dx = 1 + prod_j (z+mu_j) * int_Delta W_0(z+mu_y) dy,
  so g represents p -> p(0) on H_Lambda, is supported in [a,b], and ||g|| <= ||g_0||. This is Theorem 1; causality gives Theorem 2.
* Discrete version (Theorem 5): 1 - phi_x(z) = harmonic mean of 1 - z/z_j, phi_x(0) = 0, |phi_x| <= 1, Littlewood subordination.
