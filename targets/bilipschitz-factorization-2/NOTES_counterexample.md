Curated by Paata Ivanisvili

# Working notes: (1) and (LIN) are FALSE with a uniform constant (counterexample). 22 December 2026.

## Counterexample to (1) (checked once by hand, to be re-checked)
* mu = mu_n = prod_{j<=n} (1 + a cos N_j t) Riesz product (a small, N_j very lacunary), H = Herglotz integral of mu (Re H = P[mu] > 0, H(0) = 1),
  S = exp(-H), |S| < 1, S(0) = 1/e. Relative bound (1-|z|)|H'| <= C a P[mu], so (1-|z|^2)|S'| <= C a.  (S -> singular inner function as n -> infinity.)
* Lambda = c_0/a. Conformal map phi of the disc with log phi' = -Lambda int_0^z w S'(w) dw. Bloch norm <= c_0, so phi is univalent (Becker) and
  |phi| <= 2. Omega = phi(D).
* f = (S/phi') o phi^{-1} on Omega, i.e. F := (f o phi) phi' = S. Extend/approximate f by polynomials (Runge).
* Theta = Green function of Omega with pole phi(0), smoothed at the pole, = 0 outside Omega. Cost: total mass of Lap Theta and of
  Theta_zz on the boundary = O(1) (harmonic measure).
* psi = Lambda P[mu] o phi^{-1} = -Lambda log|S|, cut off at the boundary. In the disc: with Xi = Theta o phi = log 1/|z|, b = log phi',
     F psi_z - (Xi_zz - b' Xi_z) = -(Lambda/2) S' - Xi_zz - b'/(2z) = -Xi_zz    (exact cancellation, because b' = -Lambda z S'),
  and int |Xi_zz| = O(1).
* Cost of the cut-off of psi: int_{bdry} |f||psi| ds = int |S||psi| dt = Lambda int mu_n exp(-mu_n) dt -> 0 as n -> infinity (mu_n -> 0 a.e.).
* Left side of (1): int |f||psi| dA >= c Lambda. Right side O(1). So the constant in (1) is >= c Lambda = c/a. 
* Same for the special right-hand side rho = grad(eta).grad(u) with a fixed smooth eta, grad eta(z_0) != 0: put a small fixed copy of Omega at z_0.

So the linearized question has a NEGATIVE answer. Next: nonlinear duality, to exclude all admissible h.
