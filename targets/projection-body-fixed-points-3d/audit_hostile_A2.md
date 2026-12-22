Curated by Paata Ivanisvili

# Hostile audit A2 of `constructor_A2.md` (target `projection-body-fixed-points-3d`, problem N108, additions)

Audited file: `constructor_A2.md`, md5 b80a6ba7149e64e5901569279de4a7ab (checked before and after). Also read: `blind_statements_A2.md`, `constructor_A.md`, `LITERATURE.md`. Not opened: `blind_reconstruction_A2.md`, which appeared in the folder during the audit. Own programs: `code_audit_A2/`. Audit of 22 December 2026, 03:16–03:57 PT.

## 1. Verdict
| Claim | Verdict |
|---|---|
| **Theorem 6** (comparison of two solutions, with the case of equality) | **VALID**; credits F2 |
| **Proposition 8** (linearisation of Π at the ball with an error that is small in H¹, for all convex bodies near the ball) | **VALID** |
| (3.5), Lemma 9 (one step contracts by 4/5) | VALID WITH FIX F1 (one sentence) |
| **Theorem 7** (a), (b), (c) | **VALID** (with F1); credits F3 |
| Reductions (4.1), (4.2), (4.3) | VALID |
| Section 5 and the comments in Section 1 (novelty) | FIXES F2, F3 |

**Overall: VALID WITH FIXES**, all minor and specified in Section 2. No gap in a proof. N108 stays partial; nothing here decides whether strictly convex solutions are ellipsoids.

## 2. Required fixes
**F1 (Lemma 9 and part (a) of Theorem 7).** A is chosen as a minimiser of ⟨h_{AN₁}⟩ among *positive definite symmetric* matrices of determinant 1. To apply (3.5) to the body AN₁ one needs ⟨h_{B'AN₁}⟩ ≥ ⟨h_{AN₁}⟩ for positive definite B', and B'A is in general not symmetric. Add: "Every G ∈ SL(3) is G = OP with O orthogonal and P = (G^tG)^{1/2}, and ⟨h_{GN₁}⟩ = ⟨h_{N₁}(PO^tu)⟩ = ⟨h_{PN₁}⟩. So A minimises ⟨h_{GN₁}⟩ over all G ∈ SL(3), and (3.5) applies to AN₁." The same sentence is needed for N₀ in Section 3.3(a).

**F2 (credits for Theorem 6).** Two papers must be cited; the comparison with the first one belongs into the statement.
 1. R. van Handel, *The local logarithmic Brunn–Minkowski inequality for zonoids*, in: Geometric Aspects of Functional Analysis, Lecture Notes in Math., Springer, 2023, 355–379, DOI 10.1007/978-3-031-26300-2_14 (arXiv:2202.09429), Corollary 1.6: *for every zonoid K ⊂ ℝⁿ and every convex body N = −N, ∫log(h_N/h_K)dV̄_K ≥ (1/n)log(|N|/|K|).* Solutions of Π²K = cK are zonoids. So for two solutions one knows the bound ⅓log(|N|/|K|); Theorem 6 gives ⅓log(c_N/c_K). The new bound is the better one if and only if c_N/|N| > c_K/|K|.
 2. D. Xi, *The Reverse-log-Brunn–Minkowski inequality* (arXiv:2307.04266), Section 4.3: another proof of the same inequality, with the cases of equality. For n = 3 it applies the planar log-Minkowski inequality to the projections of K and N onto u^⊥, uses S(K,[−u,u];·) = S_{K|u^⊥} and integrates against the generating measure of the zonoid K. This is the method of Step 1.
 *Consequence for the special case.* For ellipsoids c_E/|E| = 3π²/4, which is the smallest possible value of c/|K| by the unrefereed preprint of Chen, Feng, Li, Xi and Xu. So the line "for every ellipsoid E: … ≥ ⅓log(3π²|E|/(4c_K))" is not better than van Handel's ⅓log(|E|/|K|). It should be dropped or replaced by the latter. For prisms N the new bound ⅓log(8|N|/c_K) is the better one, since c_K ≤ 8|K| (Saroglou).

**F3 (credits for Theorem 7).** The scheme of Sections 3.2–3.3 (a linear normalisation that removes the harmonics of degree 2, then contraction of the degrees m ≥ 4 by |2P_m(0)| ≤ ¾) is that of Fish–Nazarov–Ryabogin–Zvavitch (Adv. Math. 226 (2011)) for the intersection body operator and of Saroglou–Zvavitch (2017) for Π. For intersection bodies closeness in the Banach–Mazur distance was sufficient from the beginning ([FNRZ], quoted as Theorem A in Saroglou–Zvavitch); for Π the curvature function had to be close to a constant in L^∞. Theorem 7 is the analogue of [FNRZ] for Π in ℝ³. What is new is Proposition 8.

## 3. The points of attack
**(1) Step 1 of Theorem 6.** With 3V(K,M',[−X,X]) = |(K+M')|X^⊥| − |K|X^⊥| − |M'|X^⊥| = 2V(K/X,M'/X) = ∫h_{M'}ds_{K/X} (the segment has the length 2) one gets S(K,[−X,X];·) = s_{K/X}. The body with the support function ∫|·X|dS_L(X) is 2ΠL = 2K, so the integral over X is S(K,2K;·) = 2S_K, and the left side is 2∫log(h_M/h_K)h_KdS_K; the factor ½ in (2.2) comes from the planar inequality. The normalisation c = 1 is used for ΠL = K and |K| = |L|. The planar inequality needs K/X = −K/X and M/X = −M/X; solutions are symmetric about the origin, so there is no question of translations. In Step 2 the second application is to the solution L, with M = ΠN and ΠM = Π²N = N. Correct. The number of the planar theorem (Böröczky–Lutwak–Yang–Zhang, Theorem 1.4) and its cases of equality are quoted correctly.

**(2) Equality.** A = 0 forces equality in (2.2) for K, hence in (2.1) for S_L-almost every X. By Theorem 1 the support of S_L is S², so such X are dense; K/X is strictly convex, so it is not a parallelogram. The factors t(X) with N/X = t(X)·K/X are bounded and extend continuously. Then h_N/h_K is constant on every great circle. Correct. For prisms equality does occur (boxes of equal volume).

**(3) Proposition 8.** Recomputed line by line.
 - (3.2): from (x−y)·ω = h−ρ ≥ 0 and (x−y)·ν ≤ 0. Correct.
 - (ii): the test function h+v−2 ≥ 0 against the measure Δv+2v = 2S(N°,B) ≥ 0. The sign is right: ∫(h+v−2)dΔv = −∫∇h·∇v − ‖∇v‖², so ‖∇v‖² is bounded from above.
 - (iii): 𝒞[(Δ+2)φ] = 2πRφ; 𝒞 is O(m^{−5/2}), so ∇𝒞 maps H^{−3/2} to L². The multiplier γ_m of |p−ξ|^{−1/2} was recomputed. ℱ(ψ) = ∫ψdΣ+∫ψdσ, so (3.3) is right for the functions ψ of mean zero that are tested, and ℱ is linear also on the two parts ψ', ψ'' that do not have mean zero.
 - (iv): the first-order terms cancel: −∇ψ·∇log ρ+∇ψ·∇h and 2ψ(ρ−1)−2ψ(h−1); what remains contains h−ρ, which is quadratic by (3.2).
 - (v): Schur's test with the bounds CΛ^{−1/2} and Cκ^{−3/2}. The point ω* exists also if the infimum is 0.
 - (vi): the heart of the proof. (ν−ν')·(y−y') ≥ 0 makes the maps ω ↦ (1−τ)y+τν expanding with the constant (1−τ)·0.99, without any regularity of N. The loss (1−τ)^{−3/4} is integrable.
 - *Use of n = 3.* In dimension n the kernel of G is |·|^{−(n/2−1)}, its gradient |·|^{−n/2}, and the loss is (1−τ)^{−n/4}; this is integrable only for n ≤ 3, and |·|^{−n/2} is integrable on S^{n−1} only for n ≥ 3. So the proof works exactly for n = 3. The text does not claim more.

**(4) Lemma 9.** A minimiser exists because ⟨|Au|⟩ → ∞; it is close to I because ⟨|Au|⟩ > 1 for A ≠ I with det A = 1. The bound j'' ≥ c|B|² needs only convexity of h_{N₁} and |∇h_{N₁}(z)−z/|z|| = O(√η₀) (gradient in ℝ³); correct as a statement on distributions, and j is differentiable everywhere because a Lipschitz function is differentiable almost everywhere and h_{N₁} is homogeneous. Order of the constants: ε is absolute (so small that (¾+ε)(1+Cε)+Cε < 4/5), then η₀ = η₀(ε) by Proposition 8. F1 is the only point that is missing.

**(5) Part (a).** ΠK is symmetric and lies between (1±ε₀)²Π(E−x), so the reduction is right for bodies K without symmetry. Order: ε, η₀, then E₀ from the uniform control, then ε₀. The induction needs E(N_m) ≤ E₀ ⇒ |h_{N_m}−1| ≤ η₀, which is the uniform control. The last interpolation |h−1| ≤ Ct^{1/2} is right in dimension two.

**(6) Part (c).** |ΠM|³ ≥ |M|²|Π²M| with equality only if Π²M is homothetic to M: this is Schneider's inequality (Minkowski's first inequality and Fubini's theorem), and it holds for M without symmetry. P is invariant under affine maps and continuous. In the case of equality one application gives Π²K = cK+x, and then all Π^{2m}K are homothetic to K. Correct.

**(4.1)–(4.3).** (4.1) is immediate. (4.2): w_min(ΠK) = S_min(K)/4, and the chain b(K) = b(Π²K) ≤ b(ΠK) ≤ b(K) is right; both sides of the hypothesis equal 3π²/4 for the ball and 8 for the cube. (4.3): derived again; the entropies H(X), H(XY) enter with the kinematic measure on flags, the Jacobian of Y ↦ XY is |X·a'|/|X×Y|², and all terms E log|X·a'| and E log|X×Y| cancel in D−4I. The sum of Q for K and for ΠK is 0 for a solution.

## 4. Numerics (evidence only)
r(N) = ‖∇(π^{−1}h_{ΠN}−2Rh_N)‖/‖∇h_N‖, the quantity of Proposition 8.
- `prop8_zonal.py` (bodies of revolution with faces, edges, vertices; Legendre coefficients up to degree 4000): ball cut by two parallel planes: r = 0.50, 0.35, 0.25 for η = 0.020, 0.0050, 0.0012, that is r ≈ 1.3·η^{1/4}; ball with two cones: r = 0.21, 0.15, 0.10 for the same η; polygons of revolution: r = 0.10 to 0.008.
- `prop8_oscillating.py` (h = 1+tP_k with the largest t that convexity allows, so that the curvature does not become close to a constant): r = 0.19, 0.050, 0.013, 0.0032 for k = 4, 16, 64, 256.
- `prop8_polytopes.py` (random symmetric polytopes with 20 to 2560 vertices): r from 0.50 to 0.13.
 In all families r → 0. The first one suggests that the best possible rate is η^{1/4}.
- `theorem6_check.py`: (2.2) for 300 pairs (ball or oblique prism, random polytope), Theorem 6 for 300 pairs of ellipsoids and oblique prisms: no violation; the mixed volume identity of Step 1 against volumes of Minkowski sums: relative error 2·10^{−14}.
- `entropy_identity.py`: the Jacobian of (X,Y,Z) ↦ (a,b,c), error 10^{−9}; Q = D−4I for four random densities within the Monte Carlo error 10^{−3}.
- `leads_check.py`: the two leading numerical statements of Section 4.2, tested independently: |ΠK||(ΠK)°| ≥ |K||K°| for 1500 polytopes (smallest ratio 1.045), b(ΠK) ≤ b(K) for 90 polytopes (largest ratio 0.944). No violation.

## 5. Novelty
Searches of 22 December 2026: three web searches; twelve queries of the arXiv listing (projection body with Banach–Mazur, iterates, stability, fixed point; second projection body; log-Minkowski with projection bodies or zonoids; volume product with projection body; Petty, June to December 2026); consulted: the texts of Saroglou–Zvavitch, Ivaki, van Handel, Xi (Section 4), Böröczky–Lutwak–Yang–Zhang (Section 1), Chen–Feng–Li–Xi–Xu (searched for local results and iterates).
- *Theorem 6*: the inequality with c_N/c_K was not found. The method of Step 1 is known (F2), and so is the inequality with |N|/|K|. New as far as I can tell: the iteration with the dual solution, and with it the bound by the constants c.
- *Theorem 7 (a), (b)*: not found. Saroglou–Zvavitch (Theorems 1.1, 1.3) need an absolutely continuous S_K with density close to a constant in L^∞ after a linear map, Ivaki needs h_K ∈ C² close to 1 in C², Ortega-Moreno (arXiv:2112.03729) needs C² as well. Chen–Feng–Li–Xi–Xu do not speak about solutions that are not minimisers, nor about iterates.
- *Theorem 7 (c)* is contained in the unrefereed preprint of Chen, Feng, Li, Xi and Xu, for all convex bodies in ℝ³. The text says so. The present proof is independent of it.
- *Proposition 8*: not found.

## 6. Accepted wording for the sheet
(xii) *Comparison of solutions.* "If Π²K = c_KK and Π²N = c_NN in ℝ³, then ∫log(h_N/h_K)h_KdS_K ≥ |K|log(c_N/c_K); if K is not a prism, equality holds only for dilates. By van Handel's logarithmic Minkowski inequality for zonoids the left side is also at least |K|log(|N|/|K|); the first bound is better if c_N/|N| > c_K/|K|. (The planar inequality of Böröczky, Lutwak, Yang and Zhang is applied to the projections of K, as in the proof of van Handel's inequality by Xi, and the result is iterated once with ΠK and ΠN.)"
(xiii) *Neighbourhood of the ellipsoids without regularity.* As proposed, with the addition: "The scheme is that of Fish, Nazarov, Ryabogin and Zvavitch for intersection bodies; new is an estimate for the linearisation of Π at the ball that needs only closeness in the Hausdorff metric." Last sentence as proposed.
"Still open" on the sheet: "near the ball" now means: in the Banach–Mazur distance.
