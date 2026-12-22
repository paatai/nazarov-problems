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

## Nonlinear step (plan; heuristics only) -- saved during the work
* Disc picture: phi: D -> Omega, phi_1: D -> Omega' = h(Omega), boundary map bh = phi_1^{-1} o h o phi, p = bh' = d omega'/d omega (harmonic measures).
  u o phi = U o phi_1 o bh.  F = (f o phi) phi' = 2 (u o phi)_z,  FF = 2 (U o phi_1)_z.  L-bi-Lipschitz gives on the boundary
    log|phi_1'| o bh = log|phi'| - log p + O(log L),   log|FF| o bh = log|F| - log p + O(log L).
* (E1) integrate the first against p: int p log|phi'| d omega = log|phi'(0)| + Ent(p) + O(log L), Ent(p) = int p log p >= 0.
  Take log|phi'| = Lambda (H - H(0)), H = harmonic measure of a set E of the circle with Bloch norm <= c_0/Lambda. Then
    omega'(E) >= omega(E) - O(log L)/Lambda:  h must preserve the harmonic measure of E (one-sided; other sign of Lambda: other side).
* Contradiction wanted: |F| <= lambda'' on E (closed gate), F in a cone of opening eps around the imaginary axis (u nearly constant on the
  boundary); the source rho = grad(eta).grad(u) forces |FF| >= c lambda' on bh(E), if omega'(E) ~ omega(E) at all scales.
* Diffusion heuristics: state n = p Im FF - Im F, dn = -Im(conj(F+in) dM), d log p = Re dM; under the measure conditioned on E, n is
  almost a martingale (drift <= C eps^{1/2}...), n_0 = lambda', but |n| <= C(L) lambda'' at the end. Contradiction for eps << 1.
