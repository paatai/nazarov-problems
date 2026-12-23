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

## Nonlinear step: a proof scheme that seems complete (saved during the work)
Mismatch of fluxes. h L-bi-Lipschitz, U o h = u, v, V conjugates, v~ = V o h; on the boundary (x = conformal coordinate) n(x) = d(v~ - v)/dx,
  F = 2(u o phi)_z,  p FF o bh = F + i n,  p = bh'.  |n| <= C_L |F|.
Strategies = periodic pairs (b, g): phi' = e^b (sup 2y|b'| < 1/2), F = F_0 e^g.  N(F_0) = inf over strategies of the sup over all responses h
  of the asymptotic mean of n. 0 <= N <= C_L |F_0|, homogeneous of degree 1.
* Composition at a much smaller scale (compactness) => N is subharmonic in F_0, so N(re^{i t}) = r N(t), N'' + N >= 0, twice differentiable a.e.
* One step: F_1 = F_0 + kappa G, b_1 = Lambda c G, |G| <= 1, Bloch norm of G <= c_0/Lambda. Extremality forces n = N(F_0) + kappa Re(conj(l) G) + O_{L^1}(kappa^2),
  l = grad N(F_0). Two exact identities, phat = p/mean:
  (E2) mean(phat log phat) <= mean(phat log(|F+in|/|mean(F+in)|))      (E1) mean(phat Re b_1) >= - C_L.
  (E2) => ||q - kappa Re Y||_2 <= kappa ||Im Y||_2, Y = (G + i Re(conj(l)G))/(F_0 + i N(F_0)), phat = 1+q; Cauchy-Schwarz =>
  mean(q Re(c_3 G)) >= (kappa/2) Re(c_2 conj c_3) mean|G|^2, c_3 = 1/FF_0 + i Re(1/FF_0) conj l, c_2 = -i conj(l)/conj(FF_0). For F_0 near i
  Re(c_2 conj c_3) > 0 if N(i) > 0. Taking b_1 = -Lambda c_3 G/|c_3| contradicts (E1) as Lambda -> infinity. Hence N(i) = 0.
* So for every eps there are boundary structures that force the flux ratio of U o h and u to be 1 + O(eps). Two such boundary pieces at places with
  different values of phi^2 contradict the conservation of flux: flux(phi^2 grad u) is conserved, flux(grad U) is conserved.
* G = S - S(0), S = exp(-Herglotz(Riesz product)).

## Corrections to the scheme (saved during the work)
* The Cauchy-Schwarz ("ball") trick gives only N(i) = 0 (normal outflow). For the final contradiction use the TOTAL flux: int over the whole
  boundary of n dx = - int Lap u > 0 (choose the sign of u), while n <= eps everywhere. This needs N(F_0) = 0 for ALL directions F_0.
* For all directions one needs the true first order: phat = 1 + kappa Re(c_2 G) + o(kappa), c_2 = -i conj(l)/conj(F_0 + iN) != 0. This follows
  from (H): G o bh^{-1} is almost holomorphic in the second half plane. Proof of (H): scales N_1 << N_2 << ... of the Riesz product, entropy chain
  rule  sum_k (conditional entropy of p at scale k) <= Ent(p) <= C kappa^{1+d}, Pinsker at each scale, bilinear form of the conjugation,
  off-diagonal terms summed with Gamma_{k-1} bounded.
* Errors e(x) (n below its upper bound) are O(kappa^2) in L^1(dx), and O(kappa^{1+d}) in L^1(p dx) by A_{2-d}(Helson-Szego: |arg FF| <= pi/2 - c).
* Large scales: near-extremal responses converge after rescaling to affine maps, FF = const.

## Final shape of the nonlinear theorem (saved during the work)
Theorem 2: q smooth, phi > 0 a FIXED nonconstant solution of Lap phi + q phi = 0. For every L there is F such that no h that is L-bi-Lipschitz on
(1/2)D satisfies F = phi (U o h), U harmonic. (phi chosen before F; phi depending on F is not covered: the structure has to be built for phi,
tolerance problem.)
(H) details: D_k = S_k - S_{k-1}, coarse intervals 2 pi m/N_k, fine 2 pi/(m N_k), m = M/a, n = 40/a^2; errors: M sqrt(Ent) + M^{-1/2}.
Re FF > 0 and |arg FF| <= arctan(slope): W(H) is the domain above a Lipschitz graph, invariant under translations in a cone (Denjoy-Wolff at infinity).
