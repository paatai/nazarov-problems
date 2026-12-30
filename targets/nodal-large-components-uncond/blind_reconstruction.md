Curated by Paata Ivanisvili

# N091 (unconditional part): blind reconstruction from the statements only

Started: Tue Dec 29 11:24:19 PM PST 2026
Level 1. Input: blind_inputs/n091_uncond_blind_statements.md (md5 5d4ab0fd…). None of the excluded files, folders or sheets was opened; no git history was read.

## Status table (updated after every step)
| Statement | Verdict |
|---|---|
| Theorem A (c) | PROVED (level 1), for all even n >= 4, all ρ > 0, with 2/((n-1)(n+2)) |
| Theorem A (a) | PROVED (level 1), C_2 = 2/c_2 |
| Theorem A (b) | PROVED (level 1), even and odd n |
| Theorem B (b) | PROVED (level 1), with the quoted fact on π₄ <= C_1R^{-a} as input (used in 8.1) |
| Theorem B (a) | PROVED (level 1), with the quoted fact as input (used in 8.1) |
| Corollary | PROVED (level 1), with the quoted fact as input |

## Step 0: tests and plan (heuristic; proofs below)
- A_ρ(x) is the four-arm event at the saddle x: if one sector does not reach ∂B(x,ρ) inside its sign, the two sectors of the other sign are joined around it.
- (c), order of magnitude: in f_θ = cos θ f+sin θ g (g an independent copy), 0 <= θ <= π, the mean number of zero saddles on X is exactly (n-1)(n+2) (computed below). For even n the field lives on the projective plane; exactly one nodal domain is
  one-sided there, its sign must change between f and -f, so at least one antipodal pair of saddles is pivotal. So π₄ >= 2/((n-1)(n+2)) > n^{-2}: true, with a factor of almost 2 to spare. For odd n the argument does not exist.
- (a) from (c): take ρ = m^{c_2}, m even, so m^{-2} = ρ^{-2/c_2}. Danger: f_m and F are only m^{-2+O(c_2)}-close on B(ρ), and the probability that some critical point has |value| < m^{-2+O(c_2)} is of the same order as the signal m^{-2}: an additive
  comparison fails. Way out: only configurations with TWO nearly zero critical values are harmful (probability m^{-4+O(c_2)}); one alone is repaired by a rotation argument in Gauss space.
- (b): from (a) by an additive comparison, since now the signal ρ^{-C_2} is a small power of n.
- Theorem B: at a zero saddle with four arms up to R but not up to R^{C} (here the quoted upper bound is needed) a small shift of the value creates a component with diameter in [R,2R^C]. The multiplicity is at most a power of R.

## Step 1: Theorem A (c) — PROVED, in the stronger form: for every even n >= 4 and every ρ > 0, π₄^{(n)}(ρ) >= 2/((n-1)(n+2)) (> n^{-2})
**1.1 Counting.** Let f, g be independent copies, f_θ = cos θ f+sin θ g, g_θ = ∂_θf_θ = -sin θ f+cos θ g; (f_θ,g_θ) has the law of (f,g). Let 𝒮 be the set of (x,θ) in X×[0,π) with f_θ(x) = 0, ∇f_θ(x) = 0. The map (x,θ) -> (f_θ(x),∇f_θ(x)) has at a zero
the Jacobian g_θ(x)det∇²f_θ(x). By Bulinskaya's lemma all zeros are non-degenerate a.s., so 𝒮 is finite and consists of saddles. Kac-Rice with marks (the fields form a finite-dimensional Gaussian family, so it is the area formula): for
events A(x) that depend on f_θ only,
E#{(x,θ) in 𝒮 : A(x)} = π √(2/π) p₀ ∫_X E[1_{A(x)}|det∇²f(x)| | f(x) = 0,∇f(x) = 0]dx, since g_θ(x) is independent of f_θ, E|g_θ(x)| = √(2/π). So E#{(x,θ) in 𝒮 : A_ρ(x)} = K π₄^{(n)}(ρ), K = E#𝒮.
**K = (n-1)(n+2).** Let λ = n(n+1)/N², κ = 1/N². E|∇f|² = λ, p₀ = (2π)^{-3/2}·2/λ. In an orthonormal frame let a = (f_11-f_22)/2, b = f_12; by isotropy (a,b) is independent of (f,∇f). |∇²f|² = ½(Δf)²+2(a²+b²), and Bochner's formula gives E|∇²f|² = λ²-κλ.
So E(a²+b²) = λ(λ-2κ)/4; for f(x) = 0 the trace is 0 and |det∇²f| = a²+b². K = π·√(2/π)·(2π)^{-3/2}(2/λ)·(λ(λ-2κ)/4)·4πN² = N²(λ-2κ) = n(n+1)-2.
**1.2 One pair at a time.** For n >= 3 and x != ±y the vector (f(x),∇f(x),f(y),∇f(y)) is non-degenerate: put x at the pole; a linear relation between the functionals gives, for the Fourier modes 2 <= |k| <= n in the longitude,
α p_{nk}(τ)+v p_{nk}'(τ)+ikw p_{nk}(τ)/sin τ = 0, τ in (0,π) the colatitude of y, p_{nk} the associated Legendre functions; ±k gives w = 0 for k = n (p_{nn} = c sin^nτ), then k = n: α+vn cot τ = 0, and k = n-1 (p = c cos τ sin^{n-1}τ): -v/sin τ = 0.
So α = v = w = 0, and then also the coefficients at x vanish. Hence (5 parameters, 6 equations) a.s. for no θ two saddles (x,θ), (y,θ) in 𝒮 with x != ±y exist. For even n, (x,θ) in 𝒮 implies (-x,θ) in 𝒮.
**1.3 The symmetric domain.** Let n be even, h of degree n with 0 a regular value. *Exactly one nodal domain U of h on X satisfies U = -U.* The nodal domains and the nodal circles are the vertices and edges of a finite tree T (X is a sphere); x -> -x acts on
T and preserves the sign of h. An automorphism of a finite tree fixes a vertex or inverts an edge; an inverted edge would exchange two domains of different signs. So a fixed vertex exists. If there were two, the edges between them would be fixed, so some circle
c = -c would have both sides invariant; but then x -> -x maps a closed disc into itself without a fixed point, against Brouwer. Let s(h) be the sign of h on U. Then s(-h) = -s(h).
**1.4 A pivotal pair.** n even, n >= 4. Let θ run from 0 to π; f_π = -f_0. Let θ_1 < ... < θ_r be the times in (0,π) that occur in 𝒮 (a.s. finitely many, one pair ±x for each, none at 0).
*s(f_θ) is constant between these times:* if U = -U is the symmetric domain of f_θ, y in U, take a path in U from y to -y; together with its antipodal image it is a compact connected symmetric set 𝒞 in U; for θ' near θ, f_{θ'} has the same sign on 𝒞, so the
nodal domain of f_{θ'} that contains 𝒞 is symmetric. As s(f_π) = -s(f_0), s changes at some θ_* = θ_j. Let ±x be the pair of saddles, h = f_{θ_*}.
*Claim: at x no two of the four sectors are joined in X (for h).* Suppose the two positive sectors at x are joined by a path δ in {h > 0}; then -δ joins those at -x. Take θ on the side of θ_* where s(f_θ) = +, very close to θ_*, and a path σ in {f_θ > 0} from some y to
-y. Let B± be small closed discs about ±x in which h is a standard saddle, containing no point of ±δ other than initial and final arcs in the sectors. Off B± 0 is a regular value of h (also on ∂B±), so for θ close to θ_* the sets {f_θ > 0}, {h > 0} off B±
correspond to each other under a homeomorphism close to the identity that commutes with x -> -x. So the parts of σ off B± can be moved into {h > 0}; a part of σ inside B+ joins points of the two sector arcs of ∂B+ (or of one of them) and is replaced by an arc in
one sector or by δ; the same in B- with -δ. We get a path in {h > 0} from some y' to -y'. With its antipodal image it is a compact connected symmetric set in {h > 0}, so s(f_θ') = + for all θ' near θ_* on both sides: contradiction. If the negative sectors are
joined, use the side where s = -.
So A_ρ(x) and A_ρ(-x) hold for f_{θ_*} and every ρ > 0. Hence #{(x,θ) in 𝒮 : A_ρ(x) for all ρ} >= 2 a.s., and by 1.1 (n-1)(n+2)π₄^{(n)}(ρ) >= 2.  **QED (c)**
As (n-1)(n+2) <= 2n² for all n, this is >= n^{-2}. The estimate needs no crossing or arm estimate. It uses that n is even in 1.3 and 1.4.

## Step 2: one probability space for F and f_n (preparation for (a), (b))
**2.1 Polar expansions.** Let c_k (k in ℤ) be standard Gaussians, c_0 real, c_k complex with E|c_k|² = 1 for k >= 1, independent, c_{-k} = conj c_k. In polar coordinates (r,φ), with P_n^k the associated Legendre function (positive for small τ > 0),
F = Σ_k c_k J_{|k|}(r)e^{ikφ},  f_n = Σ_{|k|<=n} c_k Q_{|k|}(r)e^{ikφ},  Q_k(r) = ((n-k)!/(n+k)!)^{1/2}P_n^k(cos(r/N)),
have the right covariances (addition theorems for J_0 and P_n); r is the geodesic distance from a point o of X. Q_0(0) = J_0(0) = 1, Q_k and J_k vanish at 0 to the order k. So "g(o) = 0, ∇g(o) = 0" means c_0 = c_1 = 0 for both fields. As
J_2 = r²/8+…, Q_2 = q_2r²/8+… with a constant q_2 = q_2(n) > 0, det∇²g(o) = -const(g)|c_2|² under this condition, and the Palm weight is |c_2|² (E|c_2|² = 1) for both fields. With c = (c_k)_{|k|>=2}, F_c = Σ_{|k|>=2}c_kJ_{|k|}e^{ikφ},
f_c = Σ_{2<=|k|<=n}c_kQ_{|k|}e^{ikφ}:
(2.1) π₄^F(ρ) = E[|c_2|²; A_ρ(o) for F_c],  π₄^{(n)}(ρ) = E[|c_2|²; A_ρ(o) for f_c]  (0 < ρ < πN).
**2.2 Lemma (closeness).** Let n >= n_0, 1 <= ρ <= n^{1/20}, L = (log n)². Outside an event of probability <= n^{-20}, ||F_c-f_c||_{C^6(B(o,ρ+2))} <= ε := n^{-2}(ρL)^{C}, and the C^6-norms of F_c, f_c there are <= L; C is absolute (C^6 in normal coordinates).
*Proof.* Laplace's integrals: J_k(r) = (i^{-k}/2π)∫_{-π}^{π}e^{ir cos ψ}e^{ikψ}dψ, Q_k(r) = w_{n,k}(i^{-k}/2π)∫_{-π}^{π}(cos τ+i sin τ cos ψ)^n e^{ikψ}dψ, τ = r/N, w_{n,k} = ((n-k)!(n+k)!)^{1/2}/n!.
For r <= 2ρ: n log(cos τ+i sin τ cos ψ) = ir cos ψ+A/n+O(ρ⁴/n²), A = -½r²sin²ψ-½ir cos ψ (use r = (n+½)τ). Two integrations by parts give ∫e^{ir cos ψ}A e^{ikψ}dψ = -(k²/2)∫e^{ir cos ψ}e^{ikψ}dψ, and log w_{n,k} = k²/(2n)+O((1+k)³/n²) for k <= n^{1/4}. The terms of
order 1/n cancel: |Q_k(r)-J_k(r)| <= C(1+k+ρ)^4 n^{-2} for k <= n^{1/4}, r <= 2ρ. For large k shift ψ -> ψ+i: |J_k(r)| <= e^{2r-k}, |Q_k(r)| <= Cw_{n,k}e^{6r-k} <= Ce^{6r-0.3k} (w_{n,k} <= Ce^{0.7k²/n}). With |c_k| <= log n+k outside an event of
probability n^{-20} and the sum split at k = 40ρ+L this bounds sup|F_c-f_c|. For derivatives: D = f_c-F_c solves ΔD+D = (Δ-Δ_X)f_c+(1-n(n+1)/N²)f_c in normal coordinates, the right side is O(ρ²n^{-2}) times norms of f_c; interior elliptic estimates.  QED
- Numerical check of 2.1/2.2 (n091_uncond_blind_code/closeness_check.py): n² max_{r<=10}|Q_k-J_k| is constant (2 to 9) for n = 50,...,800, k = 0,1,2,3,5,8; addition theorem for n = 60 (terms k <= 25) correct to 1e-13.

## Step 3: blow-up at o, uniform non-degeneracy
**3.1 The event field.** Let h be smooth on B(o,S), h(o) = 0, ∇h(o) = 0, y = (s,ϑ) polar coordinates. *Region I* (0 <= s <= 2): 𝒰_h(q) = (∂_sh/s, ∂_ϑh/s², (h-½s∂_sh)/s³), q = (s,ϑ) in [0,2]×S¹. *Region II* (s >= 1): 𝒰_h(q) = (∇h(y), h(y)), q = y.
In region I 𝒰_h is smooth up to s = 0 (the s²-term of h cancels in the third entry), and ||𝒰_h||_{C^m} <= C_m||h||_{C^{m+4}}. For s > 0: 𝒰_h(q) = 0 iff y is a zero critical point of h. Put ŝ = min(s,1).
**3.2 Lemma.** There are c > 0, C, n_0 such that for h = F_c (all q) and h = f_c with n >= n_0 (|y| <= n^{1/20}, and provided the lower bounds in (ii), (iii) are >= n^{-1}):
(i) Cov 𝒰_h(q) >= c; Var h(y) >= cŝ⁴; given 𝒰_h(q), the variable Z(q) has variance >= c, where Z = ∂_s(second entry of 𝒰_h) in region I and Z = the mixed (radial, angular) entry H_12 of ∇²h(y) in region II (in region I: H_12 = ∂_s(∂_ϑh/s) = s·Z+second entry of 𝒰_h);
(ii) Cov(𝒰_h(q_1),𝒰_h(q_2)) >= c·min(1,s_1,|q_1-q_2|)^C;
(iii) Cov of (h,|y|^{-1}∂_ϑh) at y_1 and y_2 is >= c·min(1,| |y_1|-|y_2| |)^C for |y_1|,|y_2| >= 1.
*Proof for F_c.* Up to conditioning on the 1-jet at o these are statements on finitely many functionals of F. A linear functional Σ_j p_j(∂)δ_{y_j} (y_0 = o,y_1,y_2 different, p_j polynomials) vanishes on F a.s. iff Σ_j p_j(iω)e^{i⟨ω,y_j⟩} = 0 on S¹,
hence for all complex ω with ω_1²+ω_2² = 1; taking ω -> ∞ on this curve in suitable directions the exponentials separate, so every p_j(iω) = 0 on the curve, i.e. p_j is a multiple of |ω|²-1. The functionals above involve at o derivatives of order <= 1 and, for s = 0,
the harmonic parts of order 2 and 3 (c_2 and c_3: ∂_sh/s = 2H_2, ∂_ϑh/s² = H_2', third entry -½H_3 with H_j = const·Re(c_je^{ijϑ})), at y_1, y_2 of order <= 1 (<= 2 traceless in (i)); so they are independent if y_1 != y_2, y_i != o, also for s_2 = 0 < s_1, and in (i)
also for s = 0 (there Z = H_3', and H_2, H_2', H_3, H_3' are independent functionals of c_2, c_3). In (ii) independence fails only for q_1 = q_2 or s_1 = 0. On compact sets of configurations the determinants are real-analytic; Łojasiewicz's
inequality gives the powers in (ii), (iii). For unbounded configurations the points split into groups with distances -> ∞, the covariance between groups is O(distance^{-1/2}), and each group is a compact case (translation invariance): the bounds stay uniform.
*For f_c:* by 2.2 (its proof bounds the covariance kernels as well) the covariances of f_c and F_c, with derivatives, differ by at most n^{-2}n^{C/20}-type errors in the L²-sense on |y| <= n^{1/20}; so the bounds persist as long as they are >= n^{-1} (decrease the
exponent 1/20 if necessary).  QED

## Step 4: stability (deterministic)
**4.1 Lemma.** Let h_u, u in [0,1], be a C¹ path of C^6-functions near the closed disc B(o,S), h_u(o) = 0, ∇h_u(o) = 0, det∇²h_u(o) < 0, and let R_1 < S. Suppose that for no u there is a zero critical point y != o of h_u in B(o,S), and that for all u the circle
∂B(o,R_1) is transversal to {h_u = 0} (no y on it with h_u(y) = 0 = ∂_ϑh_u(y)). Then A_{R_1}(o) holds for h_0 iff it holds for h_1. *Proof.* {h_u = 0}∩B(o,R_1) is, off o, a family of one-dimensional manifolds, transversal to the boundary, and at o two
transversal branches: the pairs (B(o,R_1),{h_u > 0}) are isotopic, with sectors going to sectors.  QED
**4.2 Good radii.** For a function h and ϵ > 0 let T_ϵ(h) = {r in [ρ,2ρ] : some y, |y| = r, has |h(y)| <= ϵ and |y|^{-1}|∂_ϑh(y)| <= ϵ}. If ||h_u-h_0||_{C¹} <= ϵ for all u and |T_ϵ(h_0)| < ρ, there is R_1 in [ρ,2ρ] with the transversality of 4.1. If moreover no
zero critical point y != o of any h_u lies in B(o,2ρ+1), then
(4.1) A_{2ρ}(o) for h_0 implies A_ρ(o) for h_1  (A_{2ρ} ⊂ A_{R_1} ⊂ A_ρ, and 4.1 for R_1).
So the boundary of the disc needs no separate treatment; the price is the factor 2 in the radius.
**4.3 Implicit functions.** Let h_τ depend smoothly on a further parameter τ, J(q,τ) = det ∂𝒰_{h_τ}(q)/∂(q,τ), all norms of order <= 2 of (q,τ) -> 𝒰 be <= L_1. If |𝒰_{h_τ}(q)| <= δ, |J(q,τ)| >= κ and δL_1^{10} <= κ²: there is exactly one (q*,τ*) within distance
d_0 := κL_1^{-10} of (q,τ) with 𝒰_{h_{τ*}}(q*) = 0, and its distance from (q,τ) is <= δL_1^{10}/κ. (Newton's method.) At a zero, |J| = s^{-4}|∂_τh_τ(y)||det∇²h_τ(y)| in region I (dy = s ds dϑ, and (∇h,h) -> 𝒰 has determinant s^{-5}) and |∂_τh_τ(y)||det∇²h_τ(y)| in region II: the 3×3 matrix is triangular
because ∇h = 0; if only |𝒰| <= δ, this holds up to O(δL_1^{10}).

## Step 5: comparison of f_n and F at a zero saddle
Write p_n(ρ) = π₄^{(n)}(ρ), p_F(ρ) = π₄^F(ρ).
**5.1 Proposition.** There are absolute a_0 > 0, c_2 > 0, C, n_1 such that for n >= n_1 (even or odd) and 1 <= ρ <= n^{c_2}:
(5.1) p_n(2ρ) <= p_F(ρ)+C n^{-a_0}p_n(ρ)+C n^{-2-a_0}.
**Rotation.** Let c' be an independent copy of c, c(τ) = cos τ c+sin τ c', f_τ = f_{c(τ)}, F_τ = F_{c(τ)}, W(τ) = |c_2(τ)|². For fixed τ, (f_τ,∂_τf_τ) is a pair of independent copies of f_c. By (2.1), 2πp_n(ρ) = E∫_0^{2π}W(τ)1{A_ρ(o) for f_τ}dτ, the same for p_F.
**Parameters.** Let 𝒟 = (ρL)^{C'} with L = (log n)² and C' absolute, large enough for all polynomial losses below; for a_0 > 0 (fixed at the end of 5.2) choose c_2 so small that 𝒟 <= n^{a_0}. Put
ε_2 = n^{-2+a_0}, κ = n^{-12a_0}, r_0 = n^{-3a_0}, ϖ = n^{-2+14a_0}, w = n^{-2+15a_0}. By 2.2: |𝒰_{F_τ}-𝒰_{f_τ}| <= ε_2/2 and ||F_τ-f_τ||_{C¹} <= ε_2 on B(o,2ρ+1) (off a small event).
**5.2 Bad times.** For fixed τ let 𝓑(τ) be the union of: (b0) a C^6-norm on B(o,2ρ+2) of f_τ, ∂_τf_τ, F_τ, ∂_τF_τ, or |c_2(τ)|, |∂_τc_2(τ)|, exceeds L, or 2.2 fails for c(τ); (b1) some q, |y| <= 2ρ+1, has |𝒰_{f_τ}(q)| <= ε_2, |J(q,τ)| <= κ;
(b2) some q with s <= 2r_0 has |𝒰_{f_τ}(q)| <= ε_2; (b3) some q_1, q_2 with s_1 >= r_0, |q_1-q_2| >= d_0/2, d_0 = κL^{-10}, have |𝒰_{f_τ}(q_i)| <= wL², i = 1,2; (b4) |T_{wL²}(f_τ)| >= ρ. *Claim: E∫W 1_{𝓑(τ)}dτ <= C n^{-2-a_0}.*
W <= L² off (b0), P(b0) <= n^{-19}. Use nets of mesh δ/L for the level δ and 3.2; all factors (ρL)^C are put into 𝒟 <= n^{a_0}.
(b1): the net has <= Cρ²L²/ε_2² points; at such a point |𝒰| <= 2ε_2 has probability <= Cε_2³. Given 𝒰 = u small, the trace of the Hessian at y is O(ε_2L^C) (Δh = -h, resp. the equation on X), so -det∇²h >= H_12²-O(ε_2L^C); H_12/ŝ = Z+O(ε_2/r_0), Z has conditional variance >= c,
∂_τh(y) is independent of h with variance >= cŝ⁴; |J| = (|∂_τh|/ŝ²)(|det∇²h|/ŝ²)+O(ε_2L^C) up to a factor in [2^{-4},1] (s >= 2r_0, else (b2)). So P(|J| <= 2κ | 𝒰 = u) <= Cκ^{1/4}, and P(b1) <= 𝒟ε_2κ^{1/4} <= n^{-2-a_0}. (b2): 𝒟r_0ε_2 <= n^{-2-a_0}.
(b3): (ρ²L^C/w²)²·C(wL²)^6 min(r_0,d_0)^{-C} <= 𝒟w²n^{13Ca_0} <= n^{-2-a_0} for a_0 small. (b4): P(|T| >= ρ) <= ρ^{-2}E|T|² = ρ^{-2}∬P(r_1,r_2 in T)dr_1dr_2; P(r in T) <= 𝒟w; for |r_1-r_2| >= d := n^{-17a_0}, P(r_1,r_2 in T) <= 𝒟w²d^{-C} by 3.2(iii). So
E|T|² <= 𝒟(dw+w²d^{-C}) <= Cn^{-2-a_0} for a_0 small. This fixes a_0 (only the absolute constants C of 3.2, 4.3 enter), then c_2.
**5.3 Good times.** Let τ be not in 𝓑 and let A_{2ρ}(o) hold for f_τ. *Case 1: |𝒰_{f_τ}(q)| > ε_2 for all q, |y| <= 2ρ+1.* On the path f_τ+u(F_τ-f_τ) no zero critical point y != o occurs in B(o,2ρ+1), and (b4) fails; by (4.1) A_ρ(o) holds for F_τ.
*Case 2: |𝒰_{f_τ}(q_1)| <= ε_2 for some q_1.* Then s_1 > 2r_0, |J(q_1,τ)| > κ; by 4.3 there is an event (q*,τ*), 𝒰_{f_{τ*}}(q*) = 0, with |τ*-τ| <= ϖ. If (q_2,τ_2) is any event with |τ_2-τ| <= w/2, then |𝒰_{f_τ}(q_2)| <= wL², so |q_2-q_1| < d_0/2 (not (b3)), and by the
uniqueness in 4.3 (q_2,τ_2) = (q*,τ*). So on the interval I of length w/2 that starts at τ and leads away from τ* there is no event, and by (4.1) for the path f_{τ'}, τ' in I (norm distance <= wL²), A_ρ(o) holds for all f_{τ'}, τ' in I.
Different numbers τ* that arise in this way are at distance >= w/4 (same argument). Each has at most 2ϖ of times τ of Case 2 near it and an interval I of length w/2 within distance w. Hence |{τ in Case 2}| <= (40ϖ/w)|{τ : A_ρ(o) for f_τ}|; with the weight: W(τ) <= 2W(τ')+8L²w² for
|τ-τ'| <= w. So E∫_{Case 2}W <= C(ϖ/w)·2πp_n(ρ)+Cn^{-3}, ϖ/w = n^{-a_0}. Together with 5.2 and Case 1 this is (5.1).  QED
**5.4 The simple direction.** For n >= n_1 and 1 <= ρ <= n^{c_2}: (5.2) p_F(2ρ) <= p_n(ρ)+C n^{-2+2a_0}. Indeed A_{2ρ} for F_c implies A_ρ for f_c unless some |𝒰_{F_c}(q)| <= ε_2 (probability <= 𝒟ε_2) or |T_{ε_2}(F_c)| >= ρ (probability <= 𝒟ε_2) or (b0).

## Step 6: Theorem A (a) and (b) — PROVED
**(a).** Let k_0 = ⌈3/a_0⌉ and let n >= n_1 be even with ρ_0 := n^{c_2} >= 2^{k_0}. Apply (5.1) with ρ = 2^{-j}ρ_0, j = 0,...,k_0-1, one after the other (p_n(2^{-j}ρ_0) on the right is estimated by the next inequality):
p_n(2ρ_0) <= Σ_{j<k_0}(Cn^{-a_0})^j p_F(2^{-j}ρ_0)+C'n^{-2-a_0}+(Cn^{-a_0})^{k_0} <= 2p_F(2^{-k_0}ρ_0)+C''n^{-2-a_0},
since p_F is non-increasing and n^{-a_0k_0} <= n^{-3}. By Step 1, p_n(2ρ_0) >= 2/((n-1)(n+2)). So p_F(2^{-k_0}n^{c_2}) >= ½n^{-2} for all large even n. Given ρ >= 1 take the least even n >= n_2 with 2^{-k_0}n^{c_2} >= ρ; n <= Cρ^{1/c_2}. By monotonicity
π₄^F(ρ) >= cρ^{-C_2} with C_2 = 2/c_2.  QED (a)
**(b).** By (5.2) and (a), for all n >= n_1, even or odd, and 1 <= ρ <= n^{c_2}: π₄^{(n)}(ρ) >= π₄^F(2ρ)-Cn^{-2+2a_0} >= c(2ρ)^{-C_2}-Cn^{-2+2a_0}. For ρ <= n^{c'} with c' <= c_2 and C_2c' <= 1 the last term is at most half of the first for large n.
So (b) holds with c' in the role of c_2.  QED (b)
*Remarks.* (1) The order of the constants: C of 3.2, 4.3 -> a_0 -> c_2 -> C_2 = 2/c_2 -> c' <= min(c_2,1/C_2). The constant c_2 of the statement is this c'. (2) No crossing estimate, no positive association and no quasi-multiplicativity is used. The quoted fact on
π₄ <= C_1R^{-a} is not used for Theorem A. (3) A purely additive comparison (5.2) would not give (a) from (c): its error n^{-2+2a_0} is larger than the signal 2n^{-2}. The multiplicative form (5.1) is essential.

## Step 7: from a four-arm saddle to a component (deterministic)
Let h be F_c or f_c (zero saddle at o), K the covariance function with the pole o (J₀(|y|), resp. P_n(cos(|y|/N))), h_v = h+vK, |v| <= η; h_v has the critical point o with the value v.
**7.1 Lemma.** Let 1 <= R, 8R <= R'. Suppose: (α) A_{4R}(o) holds and A_{R'}(o) fails for h; (β) for some r_1 in (0,1/2) and all |v| <= η: h_v has no critical point y with 0 < |y| <= r_1, ∂B(o,r_1) is transversal to {h_v = 0}, and there is no y, r_1 <= |y| <= 2R'+1, with
h_v(y) = 0, ∇h_v(y) = 0; (γ) there are R_1 in [2R,4R], R_2 in [R',2R'] such that ∂B(o,R_1), ∂B(o,R_2) are transversal to {h_v = 0} for all |v| <= η. Then there is a sign ς such that for all v with 0 < ςv <= η the function h_v has a nodal component Γ ⊂ B(o,2R') with
R <= diam Γ <= 4R'.
*Proof.* (1) *Under A_{R_1} each of the four zero arcs that start at o reaches ∂B(o,R_1).* Otherwise an arc returns to o inside B(o,R_1) (there is no other zero critical point). One side of it is positive, the other negative, all along. It starts between two sectors P, M (P positive, M
negative) and ends between P', M' with (P',M') != (P,M); so P is joined to P' != P, or M to M' != M, in B(o,R_1): excluded by A_{4R} ⊂ A_{R_1}.
(2) As A_{R'} fails, two sectors of one sign, say the positive ones P_1, P_2, are joined in B(o,R'), hence in B(o,R_2), for h. Take ς = + and 0 < v <= η. By (β) and (γ) the sets {h_v > 0}, {h_v < 0} in B(o,R_2) minus B(o,r_1) are isotopic to those of h, with ∂B(o,r_1), ∂B(o,R_1), ∂B(o,R_2) preserved. In B(o,r_1)
{h_v > 0} is connected and {h_v < 0} has two parts M_1', M_2' near M_1, M_2. So there is a Jordan curve ℓ in {h_v > 0}∩B(o,R_2) that meets B(o,r_1) in one crosscut between M_1' and M_2'. These lie on different sides of ℓ; let M_1' be on the side inside B(o,R_2). The component 𝒞 of {h_v < 0}
that contains M_1' lies inside ℓ. By (1) and isotopy 𝒞 contains points next to a zero arc from ∂B(o,r_1) to ∂B(o,R_1), so diam 𝒞 >= R_1-2r_1 >= R. Let Γ be the outer boundary curve of 𝒞: a nodal component, inside ℓ, that surrounds 𝒞; so R <= diam 𝒞 <= diam Γ <= 4R'. For joined
negative sectors take ς = -.  QED

## Step 8: Theorem B — PROVED, with the quoted fact as input
Let g = F, or g = f_n on X; K(x,y) its covariance. Let R >= R_0, D = ⌈(C_2+2)/a⌉+3, R' = R^D; for g = f_n let in addition R'^2 <= n^{1/50} and 4R <= n^{c_2} (c_2 of Theorem A (b)). L := (log R)^2 for F, L := (log n)^2 for f_n; "poly" means a factor (R'L)^C.
**8.1 Good saddles have Palm probability >= c'R^{-C_2}.** Theorem A gives Palm(A_{4R}) >= c(4R)^{-C_2}. *Here the quoted fact is used:* Palm(A_{R'}) <= 2C_1R'^{-a} <= 2C_1R^{-C_2-2}. So Palm(A_{4R} minus A_{R'}) >= 2c'R^{-C_2} for R >= R_0.
Let η = R^{-C_5}, μ_1 = R^{-C_2}, r_1 = μ_1L^{-2}. Let ℬ be the event (for h = F_c or f_c) that one of the following holds: a C^6-norm on B(o,2R'+2) or |c_2| exceeds L; |c_2| <= μ_1; some y, r_1 <= |y| <= 2R'+1, has |h(y)|, |∇h(y)| <= 2η; the set T_{2η}(h) (4.2) for the
interval [2R,4R] or [R',2R'] has full measure. Off ℬ, (β) and (γ) of 7.1 hold: for |y| <= r_1, |∇h_v(y)| >= (c|c_2|-Cη-CLr_1)|y| > 0. Palm(ℬ) <= R^{-10C_2}+μ_1^4+poly·r_1^{-C}η <= c'R^{-C_2} if C_5 is large (nets and 3.2 (i)); for f_n the first term is n^{-19} <= R^{-10C_2} for small β.
**8.2 Near-zero saddles.** For a critical point y of g put v = g(y), h^{(y)} = g-vK(·,y); it has a zero critical point at y. Let 𝒢 be the set of the critical points y of g with 0 < |v| <= η for which (with y as pole) A_{4R} minus A_{R'} holds for h^{(y)}, ℬ fails, and v has the sign ς of 7.1.
Given g(y) = v, ∇g(y) = 0, h^{(y)} has the law of h under g(y) = 0, ∇g(y) = 0, and |det∇²g(y)| = |det∇²h^{(y)}(y)|-O(v²) >= ½|det∇²h^{(y)}(y)| off ℬ. Kac-Rice for ∇g = 0: for a disc S of radius 1,
E#(𝒢∩S) >= c∫_0^η dv·(Palm(A_{4R} minus A_{R'})-Palm(ℬ)) >= c''ηR^{-C_2}.
**8.3 No multiplicity problem.** Off ℬ, no critical point of g other than y lies within r_1 of y in 𝒢; so #(𝒢∩S) <= Cr_1^{-2} always, and P(𝒢∩S != ∅) >= E#(𝒢∩S)·c r_1² >= R^{-C_6}. If y in 𝒢∩S, 7.1 (g = h^{(y)}+vK(·,y)) gives a nodal component Γ_y of g with
Γ_y ⊂ B(y,2R'), R <= diam Γ_y <= 4R'. Take discs S_j of radius 1 with centres at mutual distances >= 8R': components from different S_j are different. We count at most one component for each S_j; so the number of saddles that lead to the same component is irrelevant.
**(b)** In a disc of radius T there are >= cT²/R'^2 such S_j with B(centre,2R'+1) inside. So the mean number per unit area of components with diameter in [R,4R'] is >= cR'^{-2}R^{-C_6} >= R^{-C_*}, 4R' <= R^{C_*}, for C_* large.  QED (b)
**(a)** Let g = f_n, R = 2n^β, 0 < β <= β_0, β_0 so small that 2Dβ_0 <= 1/60, β_0 < c_2/2. All conditions hold for n >= n_0(β) (R >= R_0, constants and logarithms against powers of n^β). X contains >= cn²/R'^2 discs S_j. So E#{components with diameter in [R,4R'] on X} >= cn²R'^{-2}R^{-C_6}
>= n^{2-C_*β}. On the unit sphere the diameters lie in [2n^β/N,4R'/N] ⊂ [n^{-1+β},n^{-1+C_*β}]. The constants a, C_1, C_2 enter only through D, C_5, C_6, so C_*, β_0 are absolute; n_0 depends on β.  QED (a)

## Step 9: Corollary — PROVED (from Theorem B (a), so also with the quoted fact)
Let β = 1-α <= β_0. The components counted in Theorem B (a) have diameter >= n^{-1+β} = n^{-α}; their mean number is >= n^{2-C_*(1-α)} for n >= n_0(β). It tends to infinity if C_*(1-α) < 2, i.e. for α > 1-min(β_0,2/C_*).  QED

## Step 10: second reading, answers to the points to be attacked
- *Crossing or arm estimates without hypothesis:* none is used in Theorem A. The lower bound comes from topology (1.3, 1.4) and is carried to F by (5.1). In Theorem B exactly one arm estimate is used, the quoted upper bound, in 8.1: it guarantees that two sectors are joined
  in B(o,R'). Without it this proof gives no closed component at all, because the four sectors could stay separated up to every radius under consideration.
- *Boundary of the disc:* handled by the choice of radii in [ρ,2ρ] (4.2). *Neighbourhood of the saddle o:* handled by the blow-up field 𝒰 (3.1), which is non-degenerate up to s = 0. *Nearly degenerate second saddles:* (b1), (b2). *Two nearly zero critical values:* (b3), probability n^{-4+O(a_0)}.
- *Quantifiers:* absolute constants C (3.2, 4.3) -> a_0 -> c_2 -> C_2 -> D -> C_5, C_6 -> C_*, β_0; then β -> n_0(β). In Theorem A the constants c_2, C_2, n_0 are absolute.
- *Scaling limit to finite n:* no limit theorem is used; F and f_n live on one probability space with ||F-f_n||_{C^6} <= n^{-2+small} on discs of radius n^{small} (2.2).
- *Multiplicity of large components:* at most one component is counted per disc S_j (8.3).
- *Sharper form of (c):* π₄^{(n)}(ρ) >= 2/((n-1)(n+2)) for all even n >= 4 and all ρ > 0. Monte Carlo test of K = (n-1)(n+2) (saddle_count.py): n = 3, 4, 6: 10.40±0.41, 18.20±0.48, 41.2±1.3; claimed 10, 18, 40.
- *Not claimed / not checked:* the quoted fact itself; values of the constants; novelty.

Finished: Tue Dec 29 11:44:44 PM PST 2026.
