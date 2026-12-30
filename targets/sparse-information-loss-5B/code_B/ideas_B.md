Curated by Paata Ivanisvili

# Working notes of constructor B (not a report; heuristics unless marked)

Symmetric notation: p_{m+1} = p', sigma_{m+1} = v, beta_i = 1-1/p_i, sum 1/p_i = 1, sum beta_i = m,
prod sigma_i^{beta_i} = 1, K = sup_Q prod <sigma_i>_Q^{beta_i}, [w] = K^p. X_i = L^{p_i}(sigma_i^{1-p_i}), dual L^{p_i'}(sigma_i).
x_R = prod <sigma_i>_R^{beta_i}.

## Chain examples (a core for the indices in I, peaks for the indices in I^c, L levels, core mass 1, annuli mass 1/L)
x = L^{sum_I beta_j} prod_{I^c} theta_i ; sparse norm = x L^{kappa}, kappa = sum_I 1/p_j ; so sparse = L^{|I|} prod_{I^c} theta_i.
N >= sparse/theta_i (one peak function on the background), N >= sparse/L (one core function on the annuli).
(F1), core hidden in the direction e_2: loss = min(L, theta_i); K = loss^{m + sum_{I^c} 1/p_i}; best I^c = {i} with the largest p_i:
    1/gamma_sigma = m + min_i 1/p_i.
(F2), Cantor core, peaks at zeros: N >= x L^{(kappa-1/2)_+}; loss = L^{min(kappa,1/2)};
    1/gamma_sigma = min_I [ m+1-|I| + (|I|-kappa_I)/min(kappa_I,1/2) ].
    If some p_j <= 2 (j <= m+1; for example p >= 2, j = m+1): I = {j}, 1/gamma_sigma = m+2-2/p_j.
    p >= 2: gamma = 1/(mp+2) in terms of [w]; for equal weights w = Cantor core, sigma = peaks: [w]^{1/(mp+2)}; m = 2, p = 2: 1/6 (> 1/8).

## Facts that need no weights
* (HM) int |T(sigma_1,...,sigma_m)|^{1/m} dx <= N^{1/m} prod sigma_i(Q)^{1/m} (Hoelder and prod sigma_i^{beta_i} = 1).
* Packing (P): sum_{R in Q} prod_{j ne i} sigma_j(R)^{theta_j} <= C K^{1/(m-beta_i)} prod sigma_j(Q)^{theta_j} (Hoelder on E_R).
* Lemma (T): sum_{R in F} x_R prod_j sigma_j(R)^{1/p_j} <= C max x_R prod_j sigma_j(F)^{1/p_j} (geometric decay in generations, by log-convexity).
* heat formula: R_j^{(i)}(f)(x) = -c int_0^infty d_j u_i prod_{k ne i} u_k dtau/sqrt(tau), u_i = heat extension of f_i.

## Upper bound for (F1), m >= 2 (proof scheme, found 29 Dec, about 15:00 PT)
Principal cubes for all g_j (f_j = g_j sigma_j); i = index whose principal cube is the smallest at R. Pigeonhole x_R ~ x, t_l(R) = sigma_l(E(R))/sigma_l(R),
<g_j>_R ~ 2^{-r_j} gamma_j(R). Lemma (T) (geometric decay) => only maximal cubes for each principal cube count: "i-principal family".
lambda_R = |R| prod <f_j>_R. S_i(R) = slab orthogonal to e_1 around the heavy part of sigma_i in R.
Random signs on two functions (one is i):
 (1_k) sum t_k lambda_R <= C N, k ne i, ALL cubes (E(R) = R minus slab minus smaller cubes is visible from the heavy part of sigma_i).
 (3_k) sum t_k^{1/2} lambda_R <= C N if sigma_k has a fixed part outside the slab (coefficients t_k(R)^{1/2} are a Carleson sequence for sigma_k).
 two principal indices i,k: sum t_i^{beta_i} lambda_R <= C N, sum t_k^{beta_k} lambda_R <= C N.
 (4) all f_j in the slab: |T_i(f_j, j ne i)| >= c prod_{j ne i} <f_j>_R on F(R) (one of the two sides of the slab; tails by bad cubes): sum t_i^{beta_i} lambda_R <= C N.
 (H) prod t_l^{beta_l} x_R >= c.
Hidden: loss^{m+1/p_i} <= C x_R. Two principal indices: loss^{m+1/p_i+1/p_k} <= C x_R. All visible: loss^{2(m-beta_i)} <= C x_R.
Mixed (sigma_k outside, sigma_j inside the slab): strict Hoelder => decay => a second principal index.
Power of the norm: product of the l^{p_k'} versions of (1_k), (4): sum lambda <= C N^{1+1/m}.
(F2): the same with small cubes in place of slabs; every cube has a visible pair; missing: (4) for visible cubes = F. and M. Riesz theorem for T_i(nu,...,nu).

## Final scheme for (F1) without pigeonholing losses (29 Dec, 15:20 PT)
(0) one-third trick: Lambda_S <= C sum |P| prod <f_l 1_{P^o}>_P, P^o = (8/9)P. Absorb non-central cubes and bad_i cubes (prod_{l ne i}<f_l>_{2^kR} > K_0 2^{k/2} prod_{l ne i}<f_l>_R).
(1) two-sided principal cubes (up or down by 2): <g>_R ~ <g>_{pi(R)}; square function and l^p packing by Burkholder / uniform convexity.
(2) classes x_R ~ 2^nu, i = index of the smallest principal cube; Lemma D => only maximal cubes per principal cube.
(3) (A_k): sum_R (prod_{l ne k}<f_l>_R)^{p_k'} sigma_k(H_R) <= (CN)^{p_k'} for k ne i by signs. If also (A_i): sum lambda <= C N min(2^{nu/(m+1/p_i)}, N^{1/m}).
(4) unbalanced cubes (two of the 2m distributions of f_l, sigma_l, l ne i, on a fixed grid differ): strict Hoelder => geometric decay in generations => second principal index => (A_i).
(5) balanced visible: sum t_k^{1/2} lambda <= C N for all k ne i => loss 2^{nu/(2(m-beta_i))}.
(6) balanced hidden: field lemma, two distances delta_1, delta_2 (idea as in constructor_A.md, Lemma 6) => (A_i).
(7) K <= C N^{(m+1)/m}.

## (F2), notes of 29 Dec 15:05 PT
Upper bound by signs (I = spread indices, L = I^c, all cubes may be assumed to split): |I| >= 2: loss^{|I|+2 sum_L beta_l (+ (1-2kappa_L)_+ (min_L p_l - 1))} <= x ;
|I| = 1: loss^{2(m-beta_i)} <= x. Examples: loss^{min_L psi(L)} = x, 1 <= |L| <= m.
If min_{j<=M} p_j <= 2 (e.g. p >= 2): min psi = m+2 beta_min, L = {j_0}. Exact for m >= 3 (m >= 2(beta_min+beta_max)). m = 2: gap, needs (4) for one spread index.
Rigidity n = 1, m = 2 (F. and M. Riesz type): kernel (z-y_1)/((z-y_1)^2+(z-y_2)^2)^{3/2} has branch points z_0 = (y+y')/2 +- i|y-y'|/2, in the coordinates
s = x+eta, t = x-eta: z_0 = (max, min). Let T(nu_1,nu_2)+V = const on two gaps g_2 < g_1 of the supports in an interval R, V = contributions of pairs with a point off R:
V is analytic in the square R x R. Continue from both gaps to the cell g_1 x g_2; the two continuations differ exactly by the sign of the pairs with both points between the gaps.
So the double integral over these pairs vanishes on the cell, hence (continuation to the real axis to the right) = 0, but it is > 0. Contradiction. So no limit configuration.

## Missing lemma for (F2) with ONE spread index (needed for m = 2; also for equal weights and p < 2)
(P2) sum_{R in S, R in Q} sigma(R) <= C N_2^{1/m} sigma(Q) if all core functions are proportional to sigma. By (HM): int |T(sigma 1_Q,...)|^{1/m} dx <= N^{1/m} sigma(Q).
So one needs a converse: |T(f,...,f)| >= c <f>_R^m on a fixed part of E_R for typical R (L log L type inequality for f -> |T(f,...,f)|^{1/m}).
Facts: G(x) = int (sum |x-y_k|^2)^{-(mn-1)/2} dnu^m = c int_0^infty u^m dtau/sqrt(tau), grad G = - c sum_i R^{(i)}(nu,...,nu), and OFF supp nu
  Laplace G = (1/2) int u^m tau^{-3/2} dtau + m(m-1) int u^{m-2} |grad u|^2 dtau/sqrt(tau) > 0.
So the field cannot vanish on an open set off the support (rigidity is trivial for closed null supports), and if the density of nu drops fast near a point
(contrast at one scale), the field is large on a fixed part of a ball. Slowly decreasing densities are not covered.
With P(x,t) = int (t^2+sum|x-y_k|^2)^{-(mn-1)/2} dnu^m: (d_t^2+Laplace_x) P >= 0, -d_t P -> c f^m, grad_x P -> field. Is |grad P|^q subharmonic for some q < 1/m?

## (F2), m = 2, one spread index: is (A_i) true? (29 Dec, ~16:30 PT)
State of a cascade at a point and scale: density u, field V, h = V/u^m. Condition (C): |V| <= kappa u^m at all points and scales. For m = 1 (C) forces A_infty (analytic function in a sector),
so no singular measure has field 0 a.e. For m = 2 one step of a scale-separated cascade with profile f >= 0, mean 1, changes h into h'(x) = (h+F[f](x))/f(x)^2,
F[f] = i sum_{k,l} (k+l)/sqrt(k^2+l^2) fhat_k fhat_l e^{2 pi i (k+l)x} (n = 1). At h = kappa one needs F[f] <= kappa (f^2-1) for all x. For m = 1 the average over x gives Hf = kappa (f-1), impossible.
For m = 2 there is room: the average of the right side is kappa E(f-1)^2 > 0. If such profiles exist, singular measures nu with T(nu,nu) = 0 a.e. may exist, and (A_i) fails.
Facts: off the support Laplace G > 0; so (C) gives u(x,r)^m >= c (r/r_0) u(x,r_0)^m.

## Notes 16:20 PT (after the profile runs)
* Correction: "Delta G > 0 off supp nu" is true for equal functions nu (heat representation: Delta G = int [2|grad u|^2 + u^2/(2 tau)] dtau/sqrt(tau)), not for each pair of points and not for different functions.
* Reduction of (A_i): only cubes R that are BALANCED (all f_l, l != i, have nearly the same distribution, even on the children of R: otherwise a second function is spread) and SPLIT (the common distribution P has two parts of mass >= theta' at distance >= c l(R)) are open. If P is concentrated (1-theta') in a small cube, the two-distance argument of Lemma 10 gives a large field beside that cube, so (A_i) holds for these R.
* So one may take equal measures nu in one block. Question (Q1): is there, for every eps, a finite sum of point masses nu, |nu| = 1 on the circle, with |{|V(nu,...,nu)| > eps}| < eps? For m = 1 no (Boole). If yes for the fields that belong to i, a tree of such blocks is a counterexample to (A_i) (the state h = V/P^m is reset to 0 at the children).
* Small steps: s = P^m, V: generator (m^2 s^2/2)[B_ss + B_VV + ((m-1)/(m s)) B_s]; for m = 2 the even homogeneous solution of degree q < 1/2 is s^q 2F1(-q/2, 1/4-q/2; 1/2; -h^2), h = V/s; it is a candidate for a Bellman function: test E B(f^2, h+F[f]) >= B(1,h) for LARGE profiles f.
