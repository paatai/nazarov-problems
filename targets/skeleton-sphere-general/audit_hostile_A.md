Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (target `skeleton-sphere-general`, problem N069: skeletons for N points on the sphere, general N)

Audited version: md5 28ba8b93590145c048b225b4c5ef2ce2 (statements: `blind_statements_A.md`, md5 42db7c7ec6da0e1d3b58cf04301b6bfb).
22 December 2026: started 02:30 PT, preliminary note 02:43 PT, final version 03:23 PT.

*Read:* the complete file; the statements file; `paper/sphere-skeletons` (version 2.1, and the list of theorems of the draft of version 3); `AUDIT.md` of `skeleton-topology-2` and `skeleton-configurations` for the planar inputs (P1), (P2); `skeleton-sphere-pendant/audit_hostile_A.md` (supplements S1–S3); the sheet.
*Not opened before this report was final:* `blind_reconstruction_A.md`. *Disclosure:* at 03:13 PT the task for the record told me that the blind reconstruction calls all theorems valid, wants the rule for attaching the edges in the statement of Theorem 1, and gets N_0 = 13 in Theorem 5(b). At that time all verdicts below, the finding F1 and Section 6 were already on file in my notes; nothing below was changed because of it.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (clusters with prescribed trees) | **VALID** |
| Theorem 2 (one maximum: exactly the duals of all plane trees; bounds for \|T_N\|) | **VALID** |
| Theorem 3 (two maxima) | **VALID** |
| Theorem 4 (doubled edge and vertex of degree two for every N ≥ 4; zero graph always simple iff N ≤ 3) | **VALID** |
| Theorem 5(a) (loop saddles, odd N ≥ 13) | **VALID** |
| Theorem 5(b), Theorem 6 (large N) | **VALID**, given the planar results (P1), (P2), which are verified targets |
| (C1)–(C3), also with "no isthmus", not sufficient | **VALID for N = 3** (this is all that is proved) |
| Result box, "Conclusion" and proposed text for the sheet | **VALID WITH FIXES** F1–F6 (wording only) |

No proof has to be changed. The one real overclaim is F1: that skeletons in T_N may have isthmuses for large N is *not* proved in the file. Section 7 contains a proof of this (supplement S1, mine, not checked by anybody else).

## 2. Required fixes (text only)

- **F1.** Result box, last paragraph: "'no isthmus' [is] not necessary for large N". T_N is defined with Morse–Smale configurations, and Theorem 5 does not give any; §8.3 and §10 say so correctly. Replace by: "for every N ≥ 13 there are open sets of configurations with a loop saddle; if one of them contains a Morse–Smale configuration, then T_N contains a map with an isthmus". (Or use S1 below, after a second check.)
- **F2.** Theorem 6 in the result box says "subgraph of the skeleton". For the configurations of Theorem 6 it is not known that they are Morse–Smale, so K_A is not defined. Use the wording of the statements file: nondegenerate maxima and saddles whose ascending separatrices form the graph Γ.
- **F3.** "no list of T_N by these local conditions is possible" and "not sufficient" are proved for N = 3 only. Say "for N = 3".
- **F4.** "Question 10.3" is a number of version 2.1 of `paper/sphere-skeletons`; the draft of version 3 has other questions. On the sheet do not use the number.
- **F5.** Credits inside the project. Supplement S2 of `skeleton-sphere-pendant/audit_hostile_A.md` has a weaker form of Theorem 4 (a vertex of degree two for every N ≥ 4 on open sets, Morse–Smale property not claimed). Supplement S3 there is stronger than Theorem 5(a),(b): loop saddles for *every* N ≥ 13, also even. I derived S3 again: it is correct. (Circle |z| = 1 invariant, with 1+ς² = N/(n+½) and the possible extra point at ∞; the critical point −1 is a saddle iff (n+1)(n+2)/8 > (2n+1)(1−(2n+1)/(2N)); for N = 2n+2 the difference is (n+1)(n−6)/8+1/(4(n+1)) > 0 for n ≥ 6.) The sheet should say "every N ≥ 13".
- **F6.** Literature: add B. Fiedler, *Real-time blow-up and connection graphs of rational vector fields on the Riemann sphere*, Japan J. Indust. Appl. Math. 42 (2025), no. 4, 1499–1561, DOI 10.1007/s13160-025-00749-8, arXiv:2504.20503, Theorem 2.3 (every finite connected multigraph on S² occurs for the flows ẇ = P/Q, that is, for point sources and sinks of free strength), next to Jongen–Jonker–Twilt. See Section 8.

## 3. Proof check

Every step was derived again. "ok" means: correct as written.

| Step | Result |
|---|---|
| §3: (3.1), (3.2), (S1), (S2), flux (3.3), 3.5 | ok. In (3.2) the right side is analytic up to r = 0 because (h_θ/r) is; so exactly one trajectory per direction. In (3.3) the outward flux through the arc of angle α is +nα and ΔU = −n/2, sign ok |
| Lemma 4.1 | ok. (a) uses only that the arguments of the critical values differ; (c) the flux identity for the harmonic function log\|q\| excludes cycles; (d) the corners at one zero have total arc length 2π/n |
| 4.2, Lemma 4.2 | ok. In the annulus \|z\|∂U ≥ n_j − n_j/4 − n_j/4; in \|z\| ≤ Rt the rescaled field is O(t)-close in C¹ to that of log\|q_j\| |
| Lemma 4.3 | ok: \|dθ/dr\| ≤ (2C/n_j)(t/r²+1), integral ≤ C'(1/R'+r_1), independent of t |
| 4.3 (i)–(iv) | ok. Order of the choices: arcs I, I' and δ, δ' first, then R' large, r_1 small, last t. δ in (ii) does not depend on r_1 because the angle at radius r_1 differs from the arrival direction by O(r_1). Every separatrix of A_t is of one of the four kinds, and all ascending ones come from maxima, so there is no saddle connection |
| Lemma 5.1, Theorem 2, number of types | ok. The glueing gives a proper map of degree n from a surface with one end and genus 0, so a polynomial. Converse: M = 1 gives S = N−1, a connected graph with N−1 edges. Catalan and Tutte bounds ok |
| §6 | ok. ρ_0 = r^{k/(k−2)} needs k ≥ 3; x(r) is continuous, tends to 0 and 1; α+2πL/m = 2πx; the arguments of all edges are different for generic lengths, also when both edges of Z lie in one corner |
| §7.1–7.2 | ok. f(κ_0^{−1/2}) < 0; ρ_3 → 4/(n−4) > 8/n iff n < 8; off the axes cos φ > 1; (7.2); Re(zp'/p) = 2 on \|z\| = κ_0^{−1/4} |
| §7.3, Lemmas 7.2, 7.3 | ok. Cone conditions, count of the critical points, uniqueness of W^{ss}; (7.5); the invariance of W^{ss} gives −4εx³ = −6n g_3x³, so g_3 = 2ε/(3n) > 0 |
| Lemmas 7.4, 7.5 | ok. Order: ε fixed first, then η → 0. The passage of δ_ε by s_ε and of σ_ε by the degenerate point 0 is proved by comparison with the invariant curves; I checked the signs independently (all four crossings of the axis) |
| §7.6 | ok. Δ_± are analytic near the base because s_±, t_± are nondegenerate there although 0 is not; not ≡ 0 by moving the fifth point; 𝒪 is open and not empty; the only separatrices that can end at a saddle are the inner ones of t_± |
| §7.7 | ok. A leaf has an arc of length 2π/k, both arrival directions differ by less than π/k; area of D' too small for a point; no new saddle inside because its two descending separatrices would end at the same point; the face is bounded by two edges |
| §8 | ok. Λ = (n+1)(n+2)/2 > 4n+2 iff n ≥ 6; (8.2); U_rr(−1) = −N/2+F'(1)/(4F(1)) > 0 |
| §9 | ok, given (P1), (P2). The Taylor polynomial approximates g, the far points give e → 0 in C² |
| §10–§13 | ok except F1–F4 |

## 4. The points of attack named in the task

1. *Persistence of all connections under the replacement, weights.* The base has weights n_j, the clusters have total weight n_j and the scale t tends to 0 with fixed q_j. All separatrices are followed, see the row 4.3 (i)–(iv). The only genericity condition is (4.1): no arrival direction may hit one of the 2(n_j−1) directions of the ascending separatrices of log|q_j|. It excludes finitely many φ_j.
2. *Critical points inside clusters.* Exactly n_j−1, all saddles (log|q_j| is harmonic, its critical points are the simple critical points of q_j); none in the annulus. The number of maxima does not change. Numerically confirmed for all examples of Section 5.
3. *Positive probability with equal weights.* A_t consists of N different points of weight 1, and Morse–Smale configurations form an open set on which the type is constant (Proposition 1.6 of the paper). So every type constructed has positive probability for i.i.d. uniform points.
4. *"Duals of all plane trees".* Correct for every N ≥ 2: "plane tree" up to homeomorphisms of the sphere; every tree occurs, and nothing else if M = 1.
5. *Orientation.* Lemma 5.1 gives the prescribed cyclic orders, and the chart at a_j preserves the orientation; so each oriented plane tree occurs, not only one of the two mirror images. (Also T_N is invariant under reflections.) The results therefore hold for the convention of the sheet, homeomorphisms that preserve the orientation.
6. *N = 4 in (4).* Explicit configuration with two of my own programs, see Section 5.
7. *Odd N in (5).* The construction uses the reflection z ↦ 1/z̄ with exactly one point on the circle, hence N odd; for even N see F5.
8. *Trivial or degenerate cases.* k = 1 with one point of weight N (Theorem 2) is allowed: U_0 has one nondegenerate maximum. N = 5 (k = 1, w = 1), N = 6, 7 (k = 1, weight 2, 3 at a_5) and N divisible by 4 (∞ is a maximum) were checked separately.

## 5. Numerical checks (floating point, evidence only; programs written by me)

- *One explicit configuration for Theorem 4, N = 4:* a_1 = 0.6644069049−0.4297964097i, a_2 = −a_1, a_3 = 0.6508126892+0.2854272901i, a_4 = −a_3 (zeros of 1−2(1−η)z²+κz⁴ with κ = 3+i, η = 0.002). Critical points: maxima 0 and ∞; saddles ±(0.0000157, 0.0315952) with descending ends a_3 and a_4 (both), ascending ends 0 and ∞; saddles ±(0.6886349, −0.0670190) with descending ends a_3, a_1 and a_4, a_2, ascending ends ∞, ∞. So the zero graph is the path a_1a_3a_4a_2 with doubled middle edge, and the vertex 0 of the skeleton has degree two, the vertex ∞ degree six. Two independent programs, relative tolerances 10⁻⁹ and 10⁻¹², same result.
- *Theorem 4 with clusters and equal weights:* N = 6, 8, 9, 10, 12, 13: doubled edge and a vertex of degree two in all cases.
- *Theorem 1 and 2:* 195 random polynomials of degree 4 to 8 with property (T): one maximum and the tree T(q) in all cases, 40 different trees. *Theorem 3:* (k,L,R) = (3,1,0), (3,0,1), (3,1,1), (4,1,1), (3,2,0) confirmed.
- *Candidates for N = 4 (own enumeration):* 115 maps with (C1)–(C3), by number of vertices 2, 9, 28, 76; without isthmus 62 = 2+7+16+37. Same numbers as in the file.
- *Sampling for N = 4:* 2.70 million configurations in two runs (near the degenerate family of §7 and random walks started from rare types; tolerance 10⁻⁷, rare types confirmed with 10⁻¹¹): 13 types, all of them in the table of §11, and no loop saddle. Not found: the triple edge with pendant edges on different sides (degrees 2,4,4), which the file saw 16 times in 2.4 million; the double edge with pendant edges on different sides (degrees 4,4) appeared once. So the table is confirmed except for one rare type. Evidence only.
- *Splitting and arrival angle (Lemma A below):* the sign of the splitting was predicted correctly for 60 of 60 random points b (weights 3·10⁻⁴ and 10⁻³); the formula for the derivative of the arrival direction agrees with difference quotients in 8 random examples (relative deviation below 1 percent).
- *Loop saddles:* for N = 13 (three configurations), 15, 18, 21, 22 equal points: all critical points nondegenerate, no saddle connection, one loop saddle, M = 2, S = N. So Morse–Smale configurations with a loop saddle seem to exist already for N = 13.

## 6. Remark on the bound N ≥ 13

In configurations with an invariant circle that contains exactly one point, of weight m, and J points of weight 1 on each side, the condition for a loop saddle reads sup F'(1)/F(1) > 2(m+2J), where the supremum is (k+1)(2k+m) for J = 2k and (k+1)(2k+m+2) for J = 2k+1. It is satisfied exactly for J ≥ 4 and N = m+2J ≥ 13. So 13 is the limit of this symmetric construction also with weights (or clusters) at the point on the circle. Nothing follows for general configurations.

## 7. Supplement S1: Morse–Smale configurations with isthmuses and with arbitrary subgraphs (large N)

*Mine; complete proof; not checked by a second person.*

> **S1.** (a) For all sufficiently large N there is a Morse–Smale configuration of N points with a saddle both of whose descending separatrices end at the same point. So T_N contains a map with an isthmus.
> (b) For every finite plane multigraph Γ and every m there is N_0 such that for every N ≥ N_0 some K ∈ T_N contains Γ as a subgraph, with at least m faces of K in every face of Γ.

We use weighted configurations with real weights ω_j > 0. If all critical points are nondegenerate, every descending trajectory ends at a point of the configuration or converges to a saddle. We call a saddle *good* if both its descending separatrices end at points. So MS means: all critical points are nondegenerate and all saddles are good.

**Lemma A (first variation).** Let all critical points of U be nondegenerate, and let γ be a descending separatrix of a saddle t which ends (i) at a saddle s, or (ii) at a point a_1 of weight ω_1. Let b ∉ γ̄ and U_δ = U+δ log|x−b|. In case (i) let d(δ) be the signed distance, on a transversal of γ, between this separatrix of t_δ and the ascending separatrix of s_δ near γ; in case (ii) let d(δ) be the direction in which the separatrix of t_δ arrives at a_1. Then d is real-analytic near 0 and

d'(0) = M_γ(b) = c ∫_γ w ∂_ν log|x−b| |dx| + c',

where ν is a unit normal field of γ and w, c, c' do not depend on b, c ≠ 0, w is positive, real-analytic and not constant on γ, and ∫_γ w|dx| < ∞. Hence M_γ is harmonic outside γ̄, and at every x_0 ∈ γ its two one-sided limits differ by ±2πc w(x_0) ≠ 0.

*Proof.* We work in a chart with ∞ ∉ γ̄. Let f = −∇U, κ = −ΔU = div f > 0, h = −∇W, W = log|x−b|−½log(1+|x|²). Let τ be the time on γ and η the δ-derivative of the perturbed separatrix. Then E = f∧η satisfies E' = κE + f∧h, and (f∧h)dτ = ±∂_νW|dx|. *Case (ii):* the separatrix starts at t_δ, so E(τ) = ∫_{−∞}^τ exp(∫_{τ'}^τκ)(f∧h)dτ'. Near a_1, f = −(ω_1/r)e_r+O(1) and η = rθ'e_θ+…, where θ' is the derivative of the direction, so E → −ω_1θ'. This gives the formula with c = ±1/ω_1 and w(x) = exp(∫_x^{a_1}κdτ); the time from x to a_1 is finite, w → 1 at a_1 and w → ∞ at t. *Case (i):* the same formula for the separatrix of t_δ on (−∞,0] and for that of s_δ on [0,∞) gives for the difference ∫_{−∞}^∞ w(f∧h)dτ with w(x(τ)) = exp(−∫_0^τκ), which tends to ∞ at t and to 0 at s. *Integrability:* let −λ < 0 < μ be the eigenvalues of the Hessian of U at t; then κ(t) = λ−μ > 0, and w ~ |x−t|^{−(1−μ/λ)} with 0 < 1−μ/λ < 1. Analyticity in δ: the field is analytic near γ̄, since b ∉ γ̄, and at a_1 one uses (3.2) in the coordinates (r,θ). For fixed x the function ∂_{ν(x)}log|x−b| is harmonic in b ≠ x; the last statement is the jump relation of the double layer potential. ∎

**Lemma B (points of small weight).** Let all critical points of U be nondegenerate. There is a closed nowhere dense set E ⊂ S² such that for b ∉ E and 0 < δ < δ_0(b): the critical points of U_δ are nondegenerate; they are one near each critical point of U, of the same type, and one more saddle near b, which is good; good saddles of U stay good, with the same end points of their separatrices; ascending separatrices that come from a maximum still come from this maximum; and if U is not MS, then U_δ has fewer saddles that are not good than U.

*Proof.* Let E be the union of the points, the critical points, all separatrices, and the zeros of the functions M_γ for all descending separatrices γ that end at a good saddle. M_γ is harmonic on the connected set S²∖γ̄ and not ≡ 0 because of the jump; so E is closed and nowhere dense. *Near b:* let g = ∇U(b) ≠ 0 and y = (δ/|g|)u in a chart centred at b. Then U_δ = const+δ(⟨e,u⟩+log|u|)+O(δ²(1+|u|²)), e = g/|g|, with the corresponding estimates for two derivatives, for |u| ≤ R; the model has exactly one critical point, u = −e, a nondegenerate saddle; one of its descending separatrices ends at u = 0, the other one tends to −∞·e. For Rδ/|g| ≤ |y| ≤ r_0 we have |∇U_δ−g| ≤ |g|/R+C(r_0+δ) < |g|/2 if R is large and r_0 small. So near b there is exactly one critical point, a saddle s_b; one of its descending separatrices ends at b. The other one leaves |u| ≤ R near b, and since the integral of δ/|y| over Rδ/|g| ≤ |y| ≤ r_0 tends to 0 with δ, it leaves the disc |y| < r_0 close to the trajectory of U through b, which ends at a point because b ∉ E. So s_b is good. *Elsewhere* U_δ → U in C² (near the points a_j: the regularised fields converge in C¹), and b is not on a separatrix; so (S1), (S2) give the statements on critical points, good saddles and ascending separatrices. *Decrease:* let t be a saddle that is not good, with the smallest value of U among these. A descending separatrix of t ends at a point, and this persists, or at a lower saddle s, which is good. In the second case d(δ) = δM_γ(b)+O(δ²) ≠ 0 for small δ > 0; so the separatrix of t_δ passes s_δ on one side and leaves its neighbourhood close to a descending separatrix of s, which ends at a point. So t_δ is good. ∎

By Lemma B, after adding finitely many points of small weight a configuration with nondegenerate critical points becomes MS.

*Proof of (b).* By Theorem 6 there is, for some N_1, a nonempty open set of configurations of N_1 points for which nondegenerate maxima and saddles with their ascending separatrices form Γ, with at least m points in every face. By Proposition 1.5 of the paper it contains a configuration all of whose critical points are nondegenerate. Lemma B gives an MS configuration B with real weights ω_j in which this copy of Γ persists. MS is an open condition also with respect to the weights, and a common factor does not matter. So for all large N there are positive integers n_j with Σn_j = N for which the points of B with the weights n_j form an MS configuration with the same skeleton. Theorem 1 replaces the points by clusters; the old maxima, the old saddles and their ascending separatrices persist (4.3 (ii), (iii)). ∎

*Proof of (a).* *Step 1.* By Theorem 5(a) with N = 13 and Proposition 1.5 there is a configuration with nondegenerate critical points and a saddle s whose descending separatrices γ_1, γ_2 both end at a_1. This saddle is good, so by Lemma B there is an MS configuration B with real weights ω_1,…,ω_k and such a saddle. Let J = γ̄_1∪γ̄_2, let D be one side of J, and let 2πx be the angle of D at a_1. Different trajectories arrive in different directions, so 0 < x < 1. x is a real-analytic function of the weights near ω, homogeneous of degree 0.

*Step 2 (one more point).* For b ∉ J let 2πX(b) be the derivative of 2πx at δ = 0 when the weight δ is added at b. By Lemma A, X = ±(M_{γ_1}−M_{γ_2})/(2π) is harmonic outside J, and its jump across γ_1 at x_0 is proportional to w(x_0), which is not constant on γ_1. So X is not constant on at least one of the two components of S²∖J. Hence there is b ∉ E∪J with ω_1(X(b)−∂x/∂ω_2) ∉ ℤ. We add b with a weight ω_{k+1} = δ so small that the configuration is MS, s is still a loop saddle at a_1, and Y := ω_1(∂x/∂ω_{k+1}−∂x/∂ω_2) ∉ ℤ at (ω_1,…,ω_{k+1}).

*Step 3 (integer weights).* For large N choose positive integer vectors n = n(N) with sum N and n/N → ω/Σω_j, and put n' = n+e_{k+1}−e_2. For large N both weights give MS configurations with the loop at a_1. Since x is homogeneous of degree 0, n_1(x(n')−x(n)) → Y ∉ ℤ. So n_1x(n) and n_1x(n') are not both integers. Replace n by n' if necessary; then n_1x(n) ∉ ℤ.

*Step 4 (the cluster at a_1).* Let L = ⌊n_1x⌋ and R = n_1−1−L; then L, R ≥ 0. Let T_1 be a path with n_1 vertices and v its vertex with L vertices on one side and R on the other. If L, R ≥ 1, choose q_1 by Lemma 5.1 with T(q_1) = T_1 and such that the arguments of the two edges at v differ by π; then v has two arcs of length π/n_1 on the circle at infinity, separated by the arcs of the L vertices (total length 2πL/n_1) on one side. Let σ = 2π(x−L/n_1) ∈ (0,2π/n_1), and let y, y' be the points of the two arcs at distance σ/2 < π/n_1 from the arcs of the L vertices. The distance between y and y' on this side is 2πx. If L = 0 or R = 0, then v is a leaf with one arc of length 2π/n_1, and 2πx < 2π/n_1 respectively 2π(1−x) < 2π/n_1; so there are such points y, y' in this arc as well. So for some φ_1 the rotation by φ_1 maps y, y' to the arrival directions of γ_1, γ_2, with the L vertices on the side of D. As y, y' are interior points of arcs of v, this can be changed to an open interval of values φ_1 for which both directions stay in the arcs of v, and (4.1) can be satisfied. At the other points take any polynomials with (T). By Theorem 1 we get an MS configuration of N points, and by 4.3 (iv) both descending separatrices of the saddle near s end at the point of the cluster that belongs to v. The corresponding edge of the skeleton is an isthmus (Theorem 1.4 of the paper). ∎

If S1 is confirmed by a second reader, then "no isthmus" is not necessary for all large N, and F2 can be replaced by the stronger statement (b).

## 8. Match with the question; novelty; literature

*Question 12.6* (describe all skeletons with positive probability) is **not** answered by these results for N ≥ 4; they are partial. For general N they give: all skeletons with one vertex; a family with two vertices; vertices of degree two and doubled edges of the zero graph for every N ≥ 4; loop saddles on open sets for every N ≥ 13; all finite plane multigraphs as parts, on open sets, for large N. *Open:* the set T_N for every N ≥ 4; whether almost every configuration of N ≥ 4 points is Morse–Smale; whether T_N contains maps with isthmuses (S1: yes for large N, one check); loop saddles for 4 ≤ N ≤ 12; for which N the bound M = 2N−4 is attained.

*Novelty: new as far as we can tell.* Theorem 2 combines a known fact with a perturbation: that every plane tree is the graph of the Newton flow of a polynomial is due to Marin (1987) and Shub–Tischler–Williams (SIAM J. Math. Anal. 19 (1988), 246–256, DOI 10.1137/0519018); see also A'Campo, EMS Surv. Math. Sci. 9 (2022), no. 2, 389–414, DOI 10.4171/emss/62. For rational functions the graphs are known (Jongen–Jonker–Twilt 1991; Fiedler 2025); there the sources are finitely many points of given or free strength, here the source is the uniform measure. Searches on 22 December 2026 (arXiv, 17 queries; web; Crossref): Holden–Peres–Zhai address the number of the maxima only; nothing on the realisable graphs for logarithmic potentials of equal points on the sphere.

## 9. Text accepted for the sheet

```latex
\textbf{Every $N$: which skeletons occur.} Let $T_N$ be the set of the skeletons of the Morse--Smale configurations of $N$ points; each
of them is realized with positive probability. The \emph{zero graph} is the graph dual to the skeleton: its vertices are the points $a_i$, its edges
are formed by the saddles and their descending separatrices.
(1) A skeleton in $T_N$ with exactly one vertex is the dual of a plane tree with $N$ vertices, and every plane tree with $N$ vertices occurs.
(2) If in a Morse--Smale configuration with positive integer weights every point of weight $n\ge2$ is replaced by a small cluster of $n$ points, suitably
rotated, one obtains a Morse--Smale configuration of points of weight one with the same number of maxima; the zero graph of each cluster is a plane tree with $n$ vertices,
and this tree can be prescribed.
(3) Let $k\ge3$, and let $G$ be a connected plane graph with exactly one cycle, of length $k$, such that at every vertex of the cycle $L$ further vertices hang
inside and $R$ outside. Then the dual of $G$ belongs to $T_N$, $N=k(L+R+1)$.
(4) For every $N\ge4$ some skeleton in $T_N$ has a vertex of degree exactly two, and two edges of its zero graph join the same two points. So the zero graph is simple for all
Morse--Smale configurations of $N$ points if and only if $N\le3$.
(5) For every $N\ge13$ there is an open set of configurations for which both descending separatrices of a nondegenerate saddle end at the same $a_i$. (It is not claimed
that some of these configurations are Morse--Smale; for those the skeleton would have an isthmus.)
(6) For every finite plane multigraph $\Gamma$ and all large $N$ there is an open set of configurations for which local maxima and ascending separatrices of saddles form a
graph equivalent to $\Gamma$.
(7) For $N=3$ the known necessary conditions ($N$ faces, at most $2N-4$ vertices, all degrees at least two, no isthmus) are not sufficient.
\emph{Still open} for $N\ge4$: the list $T_N$, and whether almost every configuration is Morse--Smale.
```

## 10. Addendum (03:39 PT, after the blind reconstruction had been opened)

*Correction of a numerical statement in Section 5 ("Sampling for N = 4").* My program read the arrival angles at up to 2 percent of the distance to the next critical point, which can interchange two edges that arrive at almost the same angle. With angles read much closer to the points, the single configuration of the type "double edge, pendant edges on different sides" (degrees 4,4) is of the type "on the same side" (degrees 2,6), and so is the example for this type in the constructor's output. The other 12 types were reclassified with accurate angles: unchanged. So **12 types are confirmed for N = 4, not 14**; the two rare types of §11 (degrees 4,4 with a double edge; degrees 2,4,4) are most likely artefacts. No verdict and no proof is concerned. (Report of 03:23 PT without this addendum: md5 50de0a2d240be0bb1e57555a0f9b0ae7.)
