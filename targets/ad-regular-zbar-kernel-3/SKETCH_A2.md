Curated by Paata Ivanisvili

# N053, open case: uniformly non-flat nu, constant densities of all orders, gamma entire. Working notes for constructor_A2.md

## 0. Remarks on the four ideas of the task
(2) gamma is scale invariant: C and u are homogeneous of degree 0 in the scale, nu_{x,r} has the SAME gamma. So blow-ups do not simplify gamma (only rotations and multiplication of nu by constants act on it).
(1) growth: gamma = -G/P with P = int_Gamma e^{tC}dz, G = int_Gamma e^{tC}g'dz of exponential type; so gamma has exponential type. gamma polynomial or of type 0 is excluded at once by comparing singularities of Borel transforms, but exponential type > 0 is not.

## 1. MAIN IDEA: "pole at infinity" (all formal so far)
Phi_t: dPhi_t = lambda_t = e^{tC}d(zbar) - t(u-gamma(t))e^{tC}dz, single valued, entire in t on admissible curves.
 (a) dz ^ dPhi_t = e^{tC} dz ^ dzbar,  dzbar ^ dPhi_t = t(u-gamma(t)) e^{tC} dz ^ dzbar,
 (b) dPhi_s ^ dPhi_t = -((s-t)/(s+t)) dzbar ^ dPhi_{s+t} - kappa(s,t) dz ^ dPhi_{s+t},   kappa(s,t) = (s-t)gamma(s+t)+t gamma(t)-s gamma(s).
 Integrate (b) over U (small s,t: no contribution of E), continue analytically in s,t:
 (B) int_Gamma Phi_s dPhi_t + ((s-t)/(s+t)) int_Gamma zbar dPhi_{s+t} + kappa(s,t) int_Gamma z dPhi_{s+t} = 0 for all s,t, all cycles Gamma.
 If gamma(N) -> infinity along N = s+t, s fixed: dPhi_N ~ N gamma(N) e^{NC}dz, kappa ~ N gamma(N)(1-e^{bs}): the third term is of order gamma^2, the others of order gamma.
 => int_Gamma z e^{NC}dz = O(1/|gamma(N)|) x natural size. Same for int_Gamma e^{NC}dz (law itself), and (multilinear versions) for z^k.
 (c) natural size = e^{Re(N w)}, w = critical value of C which dominates Gamma (minimax). Dominating critical points q_1..q_k (same critical value): sum eps_i a_i f(q_i) = 0 for all polynomials f. Contradiction (separate the points).
 => gamma is bounded on every generic ray => gamma constant = 0 (Phragmen-Lindelof).
 (d) gamma = 0: positivity: sum_{C(p)=w} |C''(p)|^{-1}|u(p)|^2 = 0 => u(p) = 0 at all critical points => S = zbar + u/C' holomorphic, entire, affine => E in a line. Contradiction.
 CONSEQUENCE if everything can be made rigorous: no non-flat nu with all densities constant => T_K bounded => UR. Answer to N053: NO.

## 2. Algebra for the moments z^k (in progress)
Functionals (small parameters: true integrals over U; then analytic continuation, N large): A_N(F) = int_U F e^{NC} dz^dzbar, A_N(uF). z-bar = Phi_0.
Master relation (Stokes) for G = G(z, Phi_S), all t:
 (R) int_Gamma G dPhi_t = A_t(G_z) + sum_{s in S} [ (t-s) A_{s+t}(u G_{Phi_s}) + (s gamma(s) - t gamma(t)) A_{s+t}(G_{Phi_s}) ].
 Boundary terms are O(N gamma(N)) x nat.  A_N(z^m) = int_Gamma z^{m+1}/(m+1) dPhi_N ~ N gamma(N) x nat x l(z^{m+1}), l(f) = sum alpha_i f(q_i).
 GOAL: A_N(z^m) = o(N gamma(N)) nat for every m. Done: m = 0 (from G = Phi_s, two values of s), m = 1 (from G = zPhi_s and Phi_{s1}Phi_{s2}).
 On a fixed power of z the system is degenerate (solution A_{N-s}(Phi_s) = c e^{bs}); different powers of z must be combined.

## 3. Status of the moment algebra, and two ways to finish
Set psi(s) = s gamma(s). Relation for T = {s_i}, |T| = n+1, t = N - sum T, x_n(S) = A(z^{m-n}Phi_S), y_n(S) = A(u z^{m-n} Phi_S) (total exponent N):
   (m-n) x_{n+1}(T) + sum_{i in T} [ (t-s_i) y_n(T\i) + (psi(s_i)-psi(t)) x_n(T\i) ] = boundary term (size g(t) prod g(s_i) nat).
Leading order N -> infinity, s_i fixed, gamma(N-s) = gamma(N) r, r = e^{-bs}: product weights theta_i(ds_i) with moments int r^p dtheta_i = 0 (p < i), != 0 (p = i) annihilate all unknowns except X = A_N(z^m). So X = 0 at leading order for every m. (Checked by hand m = 1, 2.)
Problem: other unknowns are not bounded a priori (kernel of the leading order system for m = 2), so exact elimination is needed. Losses N^c, e^{eps N} are harmless if gamma grows exponentially.
Way I: exact elimination with s_i = sigma_i N, sigma_i > 0 generic (sizes e^{b sigma N} well separated).
Way II (monodromy): top level of int_Gamma e^{NC}dz vanishes to all orders => sum_i eps_i (z_{i,+}(w) - z_{i,-}(w)) = 0 for the local branches of C^{-1}; same for squares (m = 1). Such finite relations sum n_j z_j(w) = const persist under analytic continuation along all paths; since |z_j'(w)| ~ d(z_j), the two largest scales d(z_j) must be comparable along every path. k = 2 critical points: contradiction from m = 0, 1.

## 4. KEY SIMPLIFICATION: planar duality of loops (needs only the law (L), no multilinear identities)
Setting: nu uniformly non-flat, gamma entire. For a critical value w of C: q_1..q_K the zeros of C' over w, C = w - tau^2, z = q_i + alpha_i tau + ..., alpha_i != 0.
For a direction phi let L(phi) in Z^K be the group of the coefficient vectors eps = (eps_i) of closed cycles in {Re(e^{i phi}C) <= Re(e^{i phi}w)} which touch the level only at the q_i (eps_i = passages through q_i, orientation by e^{-i phi/2}alpha_i).
(D) DUALITY: loops for phi and for phi+pi have intersection number 0 = sum eps_i eps'_i, and rank L(phi) + rank L(phi+pi) = K. So L(phi+pi) = L(phi)^perp (for phi with no other critical value on the level of w). L is locally constant in such phi.
Law (L) + steepest descent: for eps in L(phi):  gamma(t) sum eps_i alpha_i - sum eps_i alpha_i u(q_i) = O((1+|gamma|)/|t|), t = r e^{i phi}.
 (i) phi with gamma unbounded:  alpha perp L(phi).
 (ii) phi with gamma -> b_0:    (alpha_i (u(q_i)-b_0)) perp L(phi).
 If gamma is unbounded for phi and for phi+pi: alpha perp everything: contradiction. If gamma is bounded for both: u(q_i) = b_0 for all i.
 => gamma bounded in all directions (gamma = 0): u = b_0 at all critical points, S = zbar + (u-b_0)/C' entire, contradiction.
 => otherwise the directions split into two half circles, right: unbounded, left: bounded; special directions +-pi/2 (after rotation: gamma ~ e^{bt}, b > 0).
 If w has no other critical value on its level at phi = pi/2, then L(pi/2-0) = L(pi/2+0) = L(-pi/2+0)^perp, so alpha perp everything: contradiction. HENCE every critical value w has a partner w' != w with Im w' = Im w, and at phi = pi/2 the critical points lie on closed curves on which Im C is constant ("perfect cells").
 Then (to be done): perfect cells at all points and scales contradict osc C = O(1) on good curves (P5).

## 5. How to finish (10:05 PT)
Growth: gamma = -G/P (one cycle) is entire of exponential type; indicator diagram I. By duality for opposite directions not both gamma(t), gamma(-t) unbounded => I lies on a ray from 0; type 0 => gamma const = 0. Else gamma is exponentially unbounded on an OPEN HALF CIRCLE |arg t| < pi/2 (after rotation; b > 0).
(alpha) Topological version: let w_1 be the RIGHTMOST critical value on its horizontal level {Im C = eta}. For phi = +-(pi/2 - delta) all other critical points of the level are strictly below w_1. So L_{w_1}(pi/2-delta) and L_{w_1}(-pi/2+delta) are the projections of L_eta(pi/2), L_eta(-pi/2) to the points over w_1; by duality at the level they span everything. gamma unbounded in both directions => alpha = 0 on w_1. CONTRADICTION. No perfect cells needed.
   Gap: infinitely many critical points on one level (accumulating at E): finite duality may fail at points x of E where Im V_k(x) stays bounded.
(beta) Analytic version (handles infinitely many points): Jacobian identity int phi dPhi_t ^ conj dPhi_s, t = ir, s = -ir', phi = cut-off at a level of Im C; stationary phase gives sum_p |alpha_p|^2 e^{i(r+r')Re C(p)} (u_p - gamma(ir)) conj(u_p - gamma(-ir')) = o(1)(...). E contributes nothing (cells of size e^{-Cr}, occupation time of a level by the martingale Im V_k is o(k)).
   Highest multiplicity class m_* over all blow-up limits => dominated convergence.
   gamma(ir) -> b_0 + c e^{ibr} with the same c, b_0 at both ends => sum |alpha_p|^2 |u_p - gamma_oo(r)|^2 = 0 for all r => gamma_oo constant => ... => contradiction.
Multiplicities: hermitian pairing alpha_phi(conj alpha_{phi+pi}) = const(m) sum |a_p|^2 over the class of highest multiplicity.

## 6. Positivity in arithmetic progressions (10:25 PT): replaces stationary phase sums and almost periodicity
Identity (J), region D = U cut at a level of Im C, t = ir, s = -ir:
   int_D e^{2ir Re C} [1 + r^2 (u - gamma(ir)) conj(u - gamma(-ir))] dA = small boundary term (E contributes nothing).
If gamma(+-ir) = b_0 + c e^{+-ibr} + o(1), c != 0:
   r in (2pi/b)Z:        (u-gamma(ir)) conj(u-gamma(-ir)) = |u - b_0 - c|^2,
   r in (2pi/b)(Z+1/2):  ... = |u - b_0 + c|^2.
 Summing over r against a positive definite weight gives a POSITIVE push-forward density in Re C, with a singularity at every critical point p unless u(p) = b_0 + c (first family) and u(p) = b_0 - c (second family). Contradiction. Only ONE critical point is needed for the lower bound; no control of the other ones.
If gamma = const = b_0 (all directions): density of |u-b_0|^2: S = zbar + (u-b_0)/C' has no poles => entire => E in a line. Contradiction.
If gamma(+-ir) ~ c(+-ir)^kappa e^{+-ibr}, kappa > 0: density of 1 alone: contradiction.
Needed: (a) upper bound of the boundary term, uniform over all scales; (b) asymptotics of gamma on the special axis (exclude intermediate frequencies 0 < lambda < b).

## 7. Gap (a) closed on paper: the boundary term
L = Re(e^{i phi}C), t = r e^{i phi}, s = -t + O(1), D_l = U cut {L < l}, l below min_J L. tau_* = min of the exponents (1/(m+1), m = multiplicity of a zero of C') over all blow-up limits.
 - Truncate at cells of size e^{-c r} (K = c r scales): there Phi_t is constant on J_Q up to e^{-r}; fill the crossing cells; one constant c_i for each component.
 - Boundary term = sum over level lines lambda of (c(lambda) - c_i) [conj Phi_s]_lambda + O(small).
   X(l) = sup |c(lambda)-c_i| <= sum over critical points q on a path, d(q) r^{1-tau} e^{-r(l-L_q)};  Y(l) = sum_lambda |[Phi_s]_lambda|, same with e^{-r(L_q-l)}.
   Mean over l in a fixed interval: E X, E Y <= C r^{-tau} Lambda_K, Lambda_K = sum_{k<=K} P_k, P_k = nu{x : |L(V_k(x)) - l| <= C}.
   Occupation time of a martingale with bounded increments and variance bounded below: Lambda_K <= C sqrt(K) ~ sqrt(r).
   Chebyshev: for most l both X, Y <= C r^{1/2-tau}; so |int_{D_l} dPhi_t ^ conj dPhi_s| <= C r^{1-2tau} = o(r^{2-2tau}). GOOD for every r, most l.

## 8. Gap (b): plan
 G = gamma - b. (i) Never |gamma(t_j)| and |gamma(-t_j)| -> infinity. (ii) if gamma(t_j) -> infinity, then gamma(-t_j + .) -> b, one constant b. (iii) On the special axis limits along good r_j: G_+(zeta) = C_1 e^{beta zeta}, conj G_-(conj omega) = C_2 e^{beta omega}, C_1 C_2 < 0 (positivity: sum |a_p|^2 |u_p-b|^2 e^{z x_p} = -C_1 C_2 e^{beta z} sum |a_p|^2 e^{z x_p}).
 (iv) zeros of G at t_j -> infinity in the right half plane force u_p = b; so G is zero free there and beta = type of gamma.
 (v) F(t) = G(t) conj(G(conj t)) e^{-2 beta t}: F >= 0 on the positive axis, F(+-ir) -> -q < 0, bounded in the right half plane: contradiction (Lindeloef).

## 9. What the analytic route gives, and its remaining gap (multiplicities)
- gamma = 0 is excluded EXACTLY and simply for every AD-regular nu: with Phi_s(z;zeta) = X_s(z) + zeta e^{sC(z)}, X_s' = s e^{sC}(g'+gamma(s)), all periods of Phi_{s1}...Phi_{sk} dPhi_t vanish (derivative in zeta reduces to lower degree; small cells give sigma^{k+1} e^{NV}; continuation in N). Then Wermer / Harvey-Lawson: |Phi_s| <= max over Gamma inside Gamma, so C is bounded there: contradiction.
- If all zeros of C' are simple for all blow-up limits: class P = all critical points; plan 8 closes (u_p = b at all p => S_b entire).
- With multiple zeros: scenario (S): u_p = b at all zeros of highest multiplicity, gamma - b ~ r^kappa (kappa < 0) on the special axis; a refined identity is needed, uniform near coalescing zeros. OPEN in this route.

## 10. Improved algebra for the "pole at infinity" route (one direction, one loop, finitely many critical points)
 D_2(s,t;zeta) := int_Gamma Phi_s dPhi_t = kappa(s,t) R(N;zeta), N = s+t, exact.
 D_3(s1,s2;t) = kappa(s1,t) rho(s2) + kappa(s2,t) rho(s1) + kappa_3 R_2(N), t = N-s1-s2, exact, ONE unknown function rho(s) = rho_N(s;zeta) and one number R_2.
   kappa_3 = t(gamma(t)-gamma(N)) - t s2/(s1+t) (gamma(s2)-gamma(N)) - t s1/(s2+t) (gamma(s1)-gamma(N)).
   rho(s) is determined by the diagonal s1 = s2 = s up to R_2.  dev(s1,s2) = kappa_3 - [diagonal corrections] = O(1/N), not 0.
 Leading order: with phi_s = Phi_s/(1-e^{bs}):  l(1) = 0, l(phi_s) = const, l(phi_{s1} phi_{s2}) = theta(s1)+theta(s2) + C_oo u_1(s1,s2), l(f) = sum alpha_i f(q_i).

## 11. RIGOROUS STEP found (10:50 PT): gamma entire => gamma of exponential type and NOT a polynomial (in particular gamma = 0 is impossible)
 B_Gamma(w) = int_Gamma dz/(w-C), B^g_Gamma(w) = int_Gamma g'dz/(w-C); for polynomial gamma: B^g = -gamma(-d/dw) B near infinity, a LOCAL relation, so it persists under analytic continuation along every path.
 Pinching: continue w to a critical value C(p). ISOLATION: one can choose the cycle Gamma = boundary of a small cell and the path such that exactly one branch z_+ at p comes from inside Gamma, all the other branches (at p and at the other critical points over C(p)) from outside. Reason: two different branches of C^{-1} cannot stay close to each other along all paths (else h(z) = z on E, h = id).
 Then B_Gamma = regular -+ 2 pi i z_+'(w), B^g = regular -+ 2 pi i g'(z_+) z_+'(w).
 deg gamma >= 1: the singularity of gamma(-d/dw) z_+' is too strong: contradiction.  gamma = 0: g(z_+(w)) is analytic at C(p), so S = -g'/C' is holomorphic at p, for every p; S = zbar + O(d), entire, affine: E in a line. Contradiction.
## 12. For transcendental gamma the relation B^g = -mu_gamma * B is nonlocal (carrier = indicator diagram [0,b]); isolation has to be done for a moving SEGMENT of length b. This is the remaining gap in a clean form.
 Moments: exact identities (Z) give sum alpha_i q_i^j = 0 for j = 0,1,2 on every loop in the directions of fast growth, so at least 4 critical points with exactly the same critical value on every minimal loop (at every cell and scale).

## 13. Checks and corrections (11:00 PT)
- WRONG: "isolation" in item 11 (exactly one branch inside Gamma) is not proved: if a critical value is totally ramified (all preimages critical, as for cos z at +-1) no path isolates one branch.
- WRONG: a tempting argument "sum over critical points, take a tiny cell at the landing point of one ascending ray, all other terms are small". Test: at t = 0 the same identity holds for EVERY measure (int_Gamma d zbar = 0), and it would give absurd conclusions. Error: descending rays from tiny critical points can travel back to large scales. So this argument is dead.
- RIGHT and complete: gamma = 0 is impossible.
  I_j(Gamma;zeta,t) = int_Gamma (g+zeta C)^j e^{tC}(g'+zeta C')dz.  d/dzeta I_j = j d/dt I_{j-1} - (j/t) I_{j-1};  I_0 = 0 (law, gamma = 0).  So I_j does not depend on zeta; on a cell of size sigma at x take zeta = conj x: g + conj(x) C has oscillation O(sigma). So I_j(cell) = O(sigma^{j+1} e^{|t||V|}), sum over cells -> 0 for small t, so I_j = 0 for all t.
  Hence int_Gamma C^i g^j dg = 0 for all i, j: the curve (C,g)(Gamma) in C^2 satisfies all moment conditions; Wermer: it bounds an analytic variety inside its polynomial hull; analytic continuation: C is bounded inside or outside Gamma. Contradiction.
  Generic injectivity of (C,g): S = -g'/C' = zbar + u/C' forces two points with the same (C,g) to be close; then the polynomial prod (Y - P') is entire and equals (Y-P)^N on E.

## 14. Late notes (12:00 PT)
- (Z2) with gamma(N-s)/gamma(N) -> rho_-(s), rho_-(x) -> 0 along the ray: the two unknowns int z^2 dPhi_N and R_2(N) have a non-degenerate 2x2 system, so j = 2 works for every gamma of positive type in the direction phi, not only for exact exponentials.
- Products Phi_{s1}Phi_{s2}: N dev = (1-kappa_0) gamma(N) u, u/((r1-1)(r2-1)) = (1/2)(sigma_1-sigma_2)(sigma_1-sigma_2+s1-s2), sigma = s/(r-1), r = e^{-bs} (found numerically, exact to 8 digits). So l(phi_1 phi_2) = theta_1 + theta_2 + C [T_1T_2 - s1 s2/4], T = (s/2) coth(bs/2): a rank two form is left undetermined.
- Counting argument (Euler formula, girth >= 8 in the bipartite graph) fails for infinite supports.

## 15. Sharper form of the plan (12:05 PT), for a next attempt. Nothing here is proved.
Set-up: special axis t = ir, G = gamma - b, v = u - b, n_0(y), n_2(y) = push-forwards under y = Re C of dA and |v|^2 dA (cut off at a level of Im C). Both are POSITIVE. Identity (J): the Fourier transforms satisfy  n_2^(2r) = -G(ir) conj(G(-ir)) n_0^(2r) + small, for all large r.
G(ir) conj(G(-ir)) = F(ir) e^{2i beta r}, F(t) = G(t) conj(G(conj t)) e^{-2 beta t}, F >= 0 on (0,oo), F analytic, slowly varying in the right half plane, |F(ir)| ~ r^{2 kappa}, -1 < kappa <= 0, arg F(ir) ~ pi kappa.
So n_2 = -(one-sided fractional integral of order 2|kappa| of n_0, shifted by beta) + smooth. The fractional integral has a POSITIVE kernel. n_0 has a singularity |y-y_p|^{2 tau_* - 1} at the zeros of highest multiplicity, tau_* = 1/(m_*+1).
 (1) If tau_* + |kappa| <= 1/2, the right side tends to -infinity somewhere, but n_2 >= 0: contradiction. No information on nearly coinciding zeros is needed.
 (2) Otherwise n_2^ is integrable, n_2 is bounded and continuous, so v(p) = 0 at every zero p of C' with (l+1)/(m+1) <= 1/2 (m multiplicity, l order of vanishing of g'+b at p). In particular u = b at ALL SIMPLE zeros of C'.
 So S_b = zbar + (u-b)/C' has poles only at multiple zeros of C'. If there are none: S_b is entire, contradiction.
 (3) A pole of S_b at a multiple zero cannot disappear in nearby blow-up limits (its residue would jump), so such a zero never splits into simple ones.
 Left: S_b with poles at multiple zeros only, of order < (m+1)/2, which may come close to each other. This is a much smaller gap than the one named in constructor_A2.md, 5.3.
 To be written first: (J) with its boundary term (items 7, 8 above), and the regularity of F.
