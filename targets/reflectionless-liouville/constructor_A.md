Curated by Paata Ivanisvili

# A Liouville theorem for reflectionless measures: AD-regular reflectionless measures near a plane are flat

Problems N052 (Question 1.2 of Jaye-Nazarov: classification of reflectionless measures for the s-Riesz transform) and N051 (Tolsa's Question 4.10, AD-regular case). Folder
`targets/reflectionless-liouville/`, constructor A, seventeenth pass (area C).
Times (PT, Monday 21 December 2026): started 15:43, target chosen about 16:02 (after 20 minutes on a possible positive answer to N053, abandoned: see Section 7), first complete version 16:08; last edit: see the end of the file.

## Claims (statements-only brief can be copied from this box)

**Setting.** 0 < s < d, K(x) = x/|x|^{s+1} on R^d. A locally finite Borel measure mu on R^d is *s-AD-regular* if there are 0 < c_0 <= C_0 < infinity with

  c_0 r^s <= mu(B(x,r)) <= C_0 r^s  for all x in supp mu and all 0 < r < infinity.                              (AD)

For f in Lip_0(R^d) (Lipschitz, compact support) with int f dmu = 0 put, for e in R^d, e-component of the Jaye-Nazarov pairing (their Section 2.3; psi in Lip_0 equals 1 near supp f),

  P_e(f) = int int <K(x-y),e> (1/2)[f(y)psi(x) - psi(y)f(x)] dmu(x)dmu(y) + int [ int <K(x-y),e> f(y) dmu(y) ] (1 - psi(x)) dmu(x).

mu is *reflectionless in direction e* if P_e(f) = 0 for all such f, and *reflectionless* if this holds for every e (this is the definition of Jaye-Nazarov, JEMS 21 (2019), Section 2.3).

**Theorem A (slabs).** Let mu be s-AD-regular and reflectionless in direction e, |e| = 1. If <x,e> is bounded on supp mu, then <x,e> is constant on supp mu.

**Theorem B (flatness near an n-plane, any codimension).** Let 1 <= n <= d-1 be an integer and let mu be n-AD-regular and reflectionless for the n-Riesz transform (s = n). Suppose there is an affine n-plane L with
sup_{x in supp mu} dist(x,L) < infinity and such that the orthogonal projection of supp mu onto L is all of L (for example supp mu = {(y,u(y)) : y in R^n} with u : R^n -> R^{d-n} bounded and continuous, L = R^n x {0}).
Then mu = c H^n|_{L'} for an n-plane L' parallel to L and a constant c > 0.

**Theorem C (non-integer s).** Let s in (1,d-1) be non-integer and k = floor(s)+1. There is no s-AD-regular reflectionless measure mu for the s-Riesz transform whose support lies within bounded distance of an affine k-plane.

Status: A, B, C [proved], using the cited theorems C1-C3 of Section 3 (the elliptic Hoelder regularity theorem of Chen, Kumagai and Wang for jump processes, Chen's equivalence of the analytic and probabilistic notions of harmonicity, and for C
Jaye-Nazarov's non-existence theorem for s in (k-1,k) in R^k) and, for B, standard facts about the Hardy space H^1(R^n).
Not claimed: anything without AD-regularity (in particular for measures that are only s-nice), for supports in a half-space, or for supports at sublinear distance from a plane; the case in B where the projection onto L is not onto; the case of B
with n = 1 is known (Jaye-Nazarov; see Tolsa's ICM 2026 survey, Question 4.10).

## 1. Idea

The e-component of the reflectionless condition is a *linear* equation for the function v(x) = <x,e> restricted to supp mu: because <K(x-y),e> = (v(x) - v(y))/|x-y|^{s+1}, it says, for every f with mean zero,

  int int (v(x) - v(y)) (f(x) - f(y)) |x-y|^{-s-1} dmu(x) dmu(y) = 0.

So each coordinate function is harmonic, up to a constant, for the jump Dirichlet form of order alpha = 1 (a stable-like process on the s-set supp mu). This is the nonlocal analogue of the fact that coordinate functions on a minimal surface are
harmonic for its Laplace-Beltrami operator. On AD-regular sets harmonic functions of stable-like processes of order alpha < 2 are Hoelder continuous with scale-invariant constants (Chen-Kumagai; Chen-Kumagai-Wang), so bounded ones are constant: a coordinate
that is bounded on the support is constant on it. The constant hidden in "mean zero" is shown to be 0 by a Caccioppoli estimate.

## 2. Notation and elementary facts

(Notation: E alone is the support; E(f,g), with two arguments, is the bilinear form defined below, and (E,F) in Section 4 denotes this form with its domain F.) E = supp mu, x_0 in E fixed, B_R = B(x_0,R), J(x,y) = |x-y|^{-s-1} for x != y, v(x) = <x,e>, M = sup_E |v| < infinity. C denotes constants depending on s, c_0, C_0 (and on nothing else unless indicated). From (AD), for x in E and R > 0,

  int_{|x-y|<R} |x-y|^{1-s} dmu(y) <= C R,   int_{|x-y|>=R} |x-y|^{-s-1} dmu(y) <= C/R.                       (2.1)

Hence for f in Lip_0(R^d) (or f Lipschitz with compact support on E) the double integral

  E(v,f) = (1/2) int int_{E x E} (v(x) - v(y))(f(x) - f(y)) J(x,y) dmu(x) dmu(y)

converges absolutely: near the diagonal use |v(x)-v(y)||f(x)-f(y)| <= C_f |x-y|^2, elsewhere |v(x) - v(y)| <= 2M and one of f(x), f(y) is non-zero.

**(2.2) Pairing = -Dirichlet form.** For f in Lip_0 with mean zero, P_e(f) = -E(v,f). Proof: the first integral defining P_e(f) is int int J(x,y)(v(x)-v(y))(1/2)[f(y)psi(x) - psi(y)f(x)]; the second, absolutely convergent since v is bounded on E and f(y)(1-psi(x)) vanishes
near the diagonal, equals (exchange x and y and use the antisymmetry of v(x)-v(y)) int int J(x,y)(v(x)-v(y))(1/2)[f(y)(1-psi(x)) - f(x)(1-psi(y))]. The sum is int int J (v(x)-v(y))(1/2)[f(y) - f(x)] = -E(v,f). QED

## 3. Cited theorems

(C1) Z.-Q. Chen, T. Kumagai, J. Wang, *Stability of parabolic Harnack inequalities for symmetric non-local Dirichlet forms*, J. Eur. Math. Soc. 22 (2020), 3747-3803 (read as arXiv:1609.07594), Theorem 1.20, (7) => (6), with Remark 1.7. *Let (M,dist) be a locally compact separable metric space in which balls are
relatively compact, m a Radon measure on M with full support and m(M) = infinity, satisfying volume doubling and reverse volume doubling, and let phi be continuous and strictly increasing with phi(0) = 0, phi(1) = 1 and c_1(R/r)^{beta_1} <= phi(R)/phi(r) <= c_2(R/r)^{beta_2} for 0 < r <= R, with beta_1 > 0 and beta_2 < 2. Let (E,F) be a regular
Dirichlet form of pure jump type, E(f,g) = int int (f(x)-f(y))(g(x)-g(y))J(x,y) dm dm for f, g in F. If J(x,y) <= C/(V(x,dist(x,y)) phi(dist(x,y))), if J(x,y) <= C J(z,y) whenever dist(x,z) <= dist(x,y)/2, and if the Poincare inequality*

  int_B (f - f_B)^2 dm <= C phi(r) int int_{B x B} (f(x)-f(y))^2 J(x,y) dm dm  (all balls B of radius r, f in F bounded)            (3.1)

*holds, then the elliptic Hoelder regularity (EHR) holds*: there are c, theta > 0, eps in (0,1) such that for x_0 in M, r > 0 and every bounded u that is harmonic in B(x_0,r) there is a set N_u with m(N_u) = 0 and

  |u(x) - u(y)| <= c (dist(x,y)/r)^theta ess sup_M |u|  for x, y in B(x_0,eps r) \ N_u.                         (3.2)

(In the notation of that paper: the conditions PI(phi), J_{phi,<=}, UJS and CSJ(phi); by Remark 1.7 the cut-off condition CSJ(phi) holds automatically when beta_2 < 2. Alternatively, the two-sided bound on J and Remark 1.7 give the heat kernel estimates by the companion paper, arXiv:1604.04035,
Theorem 1.13, and these imply (EHR) by Corollary 1.21 and Theorem 1.20.)
(C2) Z.-Q. Chen, *On notions of harmonicity*, Proc. Amer. Math. Soc. 137 (2009), 3497-3510, Theorem 2.11 and Lemma 2.3, as quoted in (C1)'s paper, Theorem 2.2: *a bounded function u is harmonic in an open set D (in the probabilistic sense used in (3.2)) if and only if u is locally in F_D and E(u,g) = 0 for every
g in F n C_c(D)*. (We saw this theorem only through that quotation.)
(C3) B. Jaye, F. Nazarov, JEMS 21 (2019), 549-583 (arXiv:1507.08329), Proposition 3.3: *if s in (m-1,m), the only measure mu on R^m with mu(B(x,r)) <= C r^s for all balls that is reflectionless for the s-Riesz transform in R^m is mu = 0.* (Used for m >= 2.)
(C4) Standard facts on the real Hardy space H^1(R^n) (Stein, *Harmonic Analysis*, 1993, Chapter III): the Riesz transforms R_i (multipliers -i xi_i/|xi|) map H^1 boundedly to H^1 and to L^1; functions in L^2 with mean zero supported in a ball B lie in H^1 with norm <= C|B|^{1/2}||.||_2; every element of H^1 is a sum of such
functions converging in H^1.

## 4. Proof of Theorem A

**Step 1 (constant c).** By (2.2) and the hypothesis, E(v,f) = 0 for all f in Lip_0(R^d) with mean zero. Fix f_0 in Lip_0 with int f_0 dmu = 1 and put c = E(v,f_0). Then E(v,f) = c int f dmu for all f in Lip_0(R^d).      (4.1)

**Step 2 (Caccioppoli).** Let theta_R be Lipschitz with theta_R = 1 on B_R, theta_R = 0 outside B_{2R}, |theta_R(x)-theta_R(y)| <= |x-y|/R. Then

  int int_{B_R x B_R} (v(x)-v(y))^2 J(x,y) dmu dmu <= C M^2 R^{s-1}  for all R > 0.                             (4.2)

*Proof.* Write theta = theta_R, k = int v theta^2 dmu / int theta^2 dmu, u = v - k; so |u| <= 2M on E. The function f = u theta^2 (with v linear on R^d) is in Lip_0(R^d) and has mean zero, so E(v,f) = 0. As v(x)-v(y) = u(x)-u(y) and
(u(x)-u(y))(u(x)theta(x)^2 - u(y)theta(y)^2) = (u(x)theta(x) - u(y)theta(y))^2 - u(x)u(y)(theta(x)-theta(y))^2, we get

  int int (u theta(x) - u theta(y))^2 J <= 4M^2 int int (theta(x)-theta(y))^2 J dmu dmu.

For x in B_{4R}, (2.1) gives int (theta(x)-theta(y))^2 J(x,y) dmu(y) <= int_{|x-y|<R} |x-y|^{1-s} R^{-2} dmu(y) + int_{|x-y|>=R} |x-y|^{-s-1} dmu(y) <= C/R; for x not in B_{4R}, theta(x) = 0 and only y in B_{2R} matter, so the integral is at most
C R^s |x-x_0|^{-s-1}. Integrating over x, the right-hand side is at most C M^2 (R^s/R + R^s/R) = C M^2 R^{s-1}. On B_R x B_R, theta = 1. QED

**Step 3 (c = 0).** By (4.1), c int theta_R dmu = E(v,theta_R). The pairs (x,y) with theta_R(x) != theta_R(y) either lie in B_{4R} x B_{4R}, and their contribution is at most

  ( int int_{B_{4R}^2} (v(x)-v(y))^2 J )^{1/2} ( int int (theta_R(x)-theta_R(y))^2 J )^{1/2} <= C M R^{(s-1)/2} R^{(s-1)/2} = C M R^{s-1}

by (4.2) (with 4R) and the computation in Step 2; or one point is in B_{2R} and the other outside B_{4R}, and their contribution is at most 2M mu(B_{2R}) sup_{x in B_{2R}} int_{|y-x_0|>4R} J(x,y) dmu(y) <= C M R^{s-1}. Since int theta_R dmu >= mu(B_R) >= c_0 R^s, |c| <= C M / R for every R > 0. So
c = 0, and E(v,f) = 0 for every Lipschitz f with compact support.                                                                                                                  (4.3)

**Step 4 (the Dirichlet form).** Let E(f,g) = (1/2) int int_{E x E}(f(x)-f(y))(g(x)-g(y)) J dmu dmu for f, g in Lip_c(E), the Lipschitz functions on E with compact support. E(f,f) < infinity by (2.1), and the form is closable on L^2(E,mu) (if f_j -> 0 in L^2 and f_j is E-Cauchy, then along a
subsequence f_j -> 0 mu-a.e. and Fatou's lemma gives E(f_j,f_j) <= liminf_k E(f_j - f_k,f_j - f_k), which tends to 0). Let (E,F) be the closure; for f in F the same double-integral formula holds (if Lipschitz f_j -> f in the norm of F, then along a subsequence f_j(x)-f_j(y) -> f(x)-f(y) for mu x mu-a.e. (x,y), and the f_j(x)-f_j(y) are Cauchy in L^2(J dmu dmu)); it is a Markovian form, and it is regular because Lip_c(E) is dense in C_c(E) in the supremum norm (Stone-Weierstrass). E is closed in R^d, so (E,|.|) is a locally compact
separable metric space, mu has full support on E, mu(E) = infinity, and by (AD) V(x,r) = mu(B(x,r)) is comparable to r^s for all x in E and r > 0: volume doubling and reverse volume doubling hold. With phi(r) = r (beta_1 = beta_2 = 1 < 2), J(x,y) = |x-y|^{-s-1} is comparable to
1/(V(x,|x-y|) phi(|x-y|)), and J(x,y) <= (3/2)^{s+1} J(z,y) if |x-z| <= |x-y|/2, since then |z-y| <= (3/2)|x-y|. The Poincare inequality (3.1) holds because J >= (2r)^{-s-1} on B x B:
int_B (f-f_B)^2 dmu = (2 mu(B))^{-1} int int_{B x B}(f(x)-f(y))^2 dmu dmu <= C r^{-s} r^{s+1} int int_{B x B}(f(x)-f(y))^2 J dmu dmu. Balls in E are relatively compact because E is closed. So (C1) applies, and (3.2) holds for bounded functions harmonic in balls of E.

**Step 5 (v is harmonic in every ball).** Let D = B(x_0,r) n E. v is bounded on E, and v is locally in F_D: for a relatively compact open U in D take theta in Lip_c(D) (so supp theta is a compact subset of D), 0 <= theta <= 1, with theta = 1 on U; then v theta in Lip_c(E) and v theta = v on U. It remains to see that E(v,g) = 0 for g in F n C_c(D), for which we may split g = g^+ - g^- (the integral
converges absolutely, see below). Let S be the support of g, S_1 a compact neighbourhood of S in E, and chi in Lip_c(E) with chi = 1 on S and support in S_1.
(a) *E(v,.) is continuous on functions h in F supported in S_1, for the norm ||h||_{E_1}^2 = E(h,h) + ||h||_2^2.* Choose theta in Lip_c(E), 0 <= theta <= 1, with theta = 1 on the 1-neighbourhood of S_1. Then E(v,h) = E(v theta,h) + E(v(1-theta),h); the first term is at most E(v theta,v theta)^{1/2} E(h,h)^{1/2}, and in the
second the product (h(x)-h(y))((v(1-theta))(x) - (v(1-theta))(y)) is non-zero only if one of x, y lies in S_1 and the other at distance >= 1, so it is at most 4M int_{S_1} |h(x)| int_{|x-y|>=1} J(x,y) dmu(y) dmu(x) <= C ||h||_1 <= C(S_1) ||h||_2.
(b) *Multiplication by chi is bounded on F for ||.||_{E_1}*: E(chi h,chi h) <= 2 ||chi||_infinity^2 E(h,h) + 2 int h(x)^2 int (chi(x)-chi(y))^2 J(x,y) dmu(y) dmu(x) <= C_chi ||h||_{E_1}^2 by (2.1).
Choose f_j in Lip_c(E) with f_j -> g in the norm of F. Then chi f_j in Lip_c(E), chi f_j -> chi g = g in F by (b), and all chi f_j, g are supported in S_1. Hence E(v,g) = lim E(v,chi f_j) = 0 by (4.3) (a function in Lip_c(E) extends to a function in Lip_0(R^d) by McShane's theorem and a cut-off).
So v is locally in F_D and E(v,g) = 0 for all g in F n C_c(D); by (C2) v is harmonic in D in the sense of (3.2).

**Step 6 (conclusion).** Let N be the union over j = 1, 2, ... of the exceptional sets of (3.2) for u = v and the balls B(x_0,j); mu(N) = 0. For x, y in E \ N and all large j, |v(x) - v(y)| <= c (|x-y|/j)^theta M, hence v(x) = v(y). So v is constant mu-a.e., and because v is continuous and E = supp mu,
v is constant on E. QED

## 5. Proofs of Theorems B and C

**Theorem B.** Let L = b + V, V an n-dimensional linear subspace, and let e_{n+1},...,e_d be an orthonormal basis of V^perp. Each <x,e_i> is bounded on supp mu, so by Theorem A it is constant there: supp mu is contained in L' = b' + V. The orthogonal projection onto L maps L' bijectively onto L, and by assumption it
maps supp mu onto L; so supp mu = L'. By (AD), mu(B(x,r)) <= C_0 r^n for x in L', so mu = h H^n|_{L'} with 0 <= h <= C, and h >= c_0/omega_n > 0 a.e. (omega_n the volume of the unit ball) because mu(B(x,r)) >= c_0 r^n for all x in L' (Lebesgue differentiation). Identify L' with R^n; for x, y in L' the components of
K(x-y) in directions of V^perp vanish and those in V are K_i(x-y) = (x_i-y_i)/|x-y|^{n+1}, i = 1,...,n, which are c_n times the kernels of the Riesz transforms R_i of R^n.
*Claim: int h R_i phi dx = 0 for all phi in H^1(R^n) and i = 1,...,n.* Let f in Lip_0(R^d) with int f dmu = 0 (every Lipschitz function on L' with compact support extends to such a function) and phi = fh, a bounded function with compact support and mean zero. Truncating the kernel at |x-y| > delta, using antisymmetry and letting delta -> 0 (dominated convergence with majorant C|x-y|^{1-n} on a compact set for the first term, L^2 convergence of truncated
Riesz transforms), the first term of the pairing P_{e_i}(f) equals c_n int psi h R_i phi dx, and the second equals c_n int (1-psi) h R_i phi dx; so P_{e_i}(f) = c_n int h R_i phi dx, where R_i phi in L^1 (it is in L^2, and O(|x|^{-n-1}) at infinity because phi has mean zero). Hence int h R_i phi dx = 0 for phi = fh, f in Lip_0,
int phi dx = 0. Let a be in L^2, supported in a ball B, with mean zero. Since h >= c, a/h is in L^2, and there are f_j in Lip_0 supported in 2B with f_j -> a/h in L^2; subtracting (int f_j h dx) g_0 with a fixed g_0 in Lip_0 supported in 2B, int g_0 h dx = 1, we may assume int f_j h dx = 0. Then f_j h -> a in L^2, all supported in 2B with mean zero,
so f_j h -> a in H^1 and R_i(f_j h) -> R_i a in L^1. As h is bounded, int h R_i a dx = 0. The functional phi -> int h R_i phi dx is continuous on H^1 (h in L^infinity, R_i : H^1 -> L^1), so by (C4) it vanishes on H^1; this is the claim.
Now let eta in H^1 and phi = R_i eta in H^1. Summing over i, sum_i R_i R_i eta = -eta (an identity on H^1, by density of H^1 n L^2), so int h eta dx = 0 for every eta in H^1, in particular for every eta in L^2 with compact support and mean zero. So h is constant a.e. QED

**Theorem C.** Let supp mu lie within bounded distance of an affine k-plane, k = floor(s) + 1 <= d-1. As in Theorem B, Theorem A shows that supp mu is contained in an affine k-plane L', which we identify with R^k. The pairing for the s-Riesz transform of R^d restricted to measures on L' is the one of R^k (the
components orthogonal to L' vanish). So mu is a measure on R^k with mu(B(x,r)) <= C r^s that is reflectionless for the s-Riesz transform of R^k, and s in (k-1,k), k >= 2. By (C3) mu = 0, which contradicts (AD). QED

## 6. How this bears on the sheets; literature; novelty

* N052(b)/N051 (and Tolsa's Question 4.10 in the AD-regular case) asks whether every n-AD-regular reflectionless measure is flat. Theorem B gives a positive answer for all n and all codimensions for measures that stay within bounded distance of an n-plane and project onto it, for example measures on graphs of bounded continuous
  functions. In codimension 1 our verified result (sheet N052, item (1)) needs a support that bounds a UR domain, but no closeness to a plane; the two are complementary. (Theorem B could also be finished by applying that result to a half-space of R^{n+1}; the H^1 argument in Section 5 avoids it.)
* N052(a) (non-integer s): Theorem C excludes AD-regular reflectionless measures near (floor(s)+1)-planes.
* Compared with Chen-Liu-Liu (arXiv:2609.32179, September 2026, unrefereed): they prove flatness of reflectionless measures with a large-scale lower mass bound if the "orthogonal energy" int int |Pi_{V^perp}(x-y)|^2 |x-y|^{-n-1} dmu dmu is finite (their Theorem 1.1), for Lipschitz graphs with finite H^{1/2} energy and L^2 density deviation, and
  for measures that are flat outside a compact set. For a bounded graph that energy is typically infinite; our hypothesis is a sup bound instead, at the price of AD-regularity. Their test functions, like ours in Step 2, are truncated coordinates, as in Jaye-Nazarov, Section 10.
* *Read:* Chen-Liu-Liu (introduction and theorem statements), Jaye-Nazarov II (Sections 2.3, 3, 9.1), Chen-Kumagai-Wang (arXiv:1609.07594, Sections 1 and 2; arXiv:1604.04035, Section 1, partly), sheets N051, N052. *Searched (21 December 2026):* arXiv queries for reflectionless measures with Dirichlet forms, stable-like
  processes, flatness and the Riesz transform; the works listed on the sheets. *Verdict:* Theorems A, B, C NEW AS FAR AS WE CAN TELL; the reduction to a Dirichlet form is elementary, the regularity theory is due to Chen, Kumagai and Wang (for alpha < 2 already Chen-Kumagai, Stochastic Process. Appl. 108 (2003), 27-62).

*What remains:* (i) measures not within bounded distance of a plane (sublinear distance would need a Hoelder estimate with tails, a half-space version a Harnack inequality with tails: the tail int |v(y)||y|^{-s-1} dmu(y) diverges logarithmically when v grows linearly); (ii) in Theorem B, supports that do not
project onto L; (iii) measures that are not AD-regular; (iv) the general classification.

## 7. Other targets considered in this pass

* N053 (an AD-regular purely unrectifiable measure with bounded operator for conj(z)/z^2): exact balanced clusters exist (centre plus rings), but a Cantor set of clusters must have children small compared with their spacing, hence many children, and in the many-children limit the linearized balance equation on a disc D cannot be
  solved for a dense set of external fields: K * (conj(z)^k 1_D) = 0 on D for every k >= 0, so fields g with int_D conj(z)^k g dA != 0 for some k >= 1 cannot be compensated. Missing lemma: a positive AD-regular structure that absorbs such fields.
* N058: the direct implication (iii) => (ii) needs regularity of the localized Riesz averages relative to their L^2 norm, which is known only through the flatness estimates.
* Extension of N054 to complex measures: reduces to the question whether the d-bar derivative (a measure) of a continuous function can charge its zero set; no proof found within the time.

## 8. Weak points for an auditor

1. Step 3: that c = 0 (uses only (4.2) and mu(B_R) >= c_0 R^s); if the constant were not zero, v would only be harmonic up to a constant source.
2. Step 5: the passage from Lipschitz test functions to F n C_c(D) and the use of (C2) for a function v that is bounded on E but not in L^2(mu).
3. (C1): its conditions are global (all r > 0), as is (AD). Check that the closure of Lip_c(E) is a Dirichlet form of the type covered there, that CSJ(phi) holds automatically for beta_2 < 2 (Remark 1.7), and that the constant in (3.2) does not depend on the radius.
4. Theorem B: the identification of the pairing with c_n int h R_i phi dx, and the density argument in H^1.
5. (2.2): the sign and the renormalization term in the definition of the pairing.

## 9. Proposed sheet text (LaTeX), for N052 (and a pointer from N051)

```latex
\emph{Liouville theorem (seventeenth pass) --- claimed, audit pending.} Let $\mu$ be $s$-AD-regular on $\R^d$ ($c_0r^s\le\mu(B(x,r))\le C_0r^s$
for $x\in\operatorname{supp}\mu$ and all $r>0$), $0<s<d$, and reflectionless for the $s$-Riesz transform.
\begin{itemize}
\item[(a)] If a linear function $x\mapsto\langle x,e\rangle$ is bounded on $\operatorname{supp}\mu$, it is constant there; a reflectionless
AD-regular measure in a slab lies in a hyperplane.
\item[(b)] If $s=n$ is an integer, $\operatorname{supp}\mu$ lies within bounded distance of an affine $n$-plane $L$ and projects onto $L$
(for example, a graph of a bounded continuous function $\R^n\to\R^{d-n}$), then $\mu=c\,\mathcal H^n|_{L'}$ for an $n$-plane $L'$ parallel to $L$.
\item[(c)] If $s\in(1,d-1)$ is not an integer, $\operatorname{supp}\mu$ is not within bounded distance of any affine plane of dimension
$\lfloor s\rfloor+1$.
\end{itemize}
\emph{Proof in brief.} With $v(x)=\langle x,e\rangle$, the $e$-component of the reflectionless condition reads
$\iint(v(x)-v(y))(f(x)-f(y))|x-y|^{-s-1}\,d\mu\,d\mu=0$ for all Lipschitz $f$ with $\int f\,d\mu=0$: the coordinates are harmonic, up to a
constant, for the jump Dirichlet form of order $1$ on $(\operatorname{supp}\mu,\mu)$. A Caccioppoli estimate with truncated coordinates (as in
\cite[\S10]{JN19}) shows that the constant is $0$. On AD-regular sets, bounded harmonic functions of stable-like processes of order
$\alpha<2$ satisfy a scale-invariant H\"older estimate \cite{CKW20}, so bounded ones are constant. This gives (a). For (b), (a) puts
$\operatorname{supp}\mu$ into a parallel $n$-plane, which it fills; then $\mu=h\,\mathcal H^n$ with $h$ bounded above and below, and $h$ is
constant because the Riesz transforms of $h$ on $L'\cong\R^n$ are constant (tested against the Hardy space $H^1$). For (c), (a) reduces the problem to $\R^{\lfloor s\rfloor+1}$, where
\cite[Proposition~3.3]{JN19} gives $\mu=0$.

\emph{Novelty.} New as far as we can tell. Chen, Liu and Liu \cite{CLL26} prove flatness under finite orthogonal energy and for measures flat
outside a compact set, without a lower bound at small scales; here the hypothesis is a sup bound on the distance to a plane. Not covered:
supports that do not project onto $L$, supports at unbounded distance from every plane, and measures that are not AD-regular.

\bibitem{CKW20} Z.-Q.~Chen, T.~Kumagai, J.~Wang, \emph{Stability of parabolic Harnack inequalities for symmetric non-local Dirichlet
forms}, J.\ Eur.\ Math.\ Soc.\ \textbf{22} (2020), no.~11, 3747--3803; arXiv:1609.07594.
```

Last edit: 16:17 PT, Monday 21 December 2026. (Two internal checks: the first read the Claims and Sections 2-5 of the first version and found no fatal error; it proposed the Hardy-space proof of Theorem B and the Poincare route to (C1). The second read those rewritten passages
and found no error; its clarifications are incorporated. This does not replace the hostile audit and the blind reconstruction.)
