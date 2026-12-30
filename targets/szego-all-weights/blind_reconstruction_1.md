Curated by Paata Ivanisvili

# N149, target szego-all-weights: blind reconstruction 1 (Claims A, B, G, C, D)

Started 29 December 2026, 19:46 Pacific. Read: OWN_VM_RULES.md, CHECK_BRIEF.md, blind_statements_A.md. Not opened: constructor_A.md, working_notes_A.md, code_A/, any file n149_*, the sheet, the papers [I]–[III], Section 12 / Section (e) of the target simon-one-critical-point.

Finished 29 December 2026, 20:03 Pacific. All proofs are at level 1 (no hints were asked for or received).

## Status table

| Claim | Status | Level | Where |
|---|---|---|---|
| A (minimizers) | **PROVED** | 1 | Section 2 |
| B (main theorem) | **PROVED** | 1 | Section 3 |
| G (circle), with the homeomorphism | **PROVED** | 1 | Section 4 |
| C (one sufficient condition for all A) | **PROVED** | 1 | Section 5 |
| D (computation) (1)–(4) | **PROVED**; (3) holds for all A, also with A(±2) = 0 | 1 | Section 6 |
| reduction to monic A (remark in the statements) | **PROVED** | 1 | Section 1.1 |
| E, F | not my task | – | – |

## Idea in five lines

Let V(s) be the minimum of F⁰ over all measures with first coefficients s, and T(s,u) the local function in the step-by-step sum rule. The cost D(s,u) = T(s,u)+V(s')−V(s) (s' = shifted state) is ≥ 0 and its sums telescope to Λ_A. I prove, near the free state,
c(|u−Ψ_A(s)|² + g_A(s')) ≤ D(s,u) ≤ C|u−Ψ_A(s)|² + g_A(s).
The lower bound has the g of the NEXT state (a bound D(s,u) ≥ c g_A(s) is false in general, Remark 3.5); it follows from Boole's identity for the discrete Hilbert transform. The upper bound comes from one trial measure σ_s+εfσ_0 that moves no eigenvalue difference in the wrong direction. Both give Claim B at once.

## Section 1. Notation and general facts

**1.0 Notation.** dσ_0 = (1/2π)√(4−x²)dx on [−2,2] is the spectral measure of the free matrix J_0; ν = Aσ_0, ν_0 = ν(ℝ) > 0. A finite measure σ ≥ 0 with compact support is written σ = wσ_0+σ^s: w is the density on [−2,2] of its absolutely continuous part with respect to σ_0, σ^s is all the rest (singular part on [−2,2] and everything outside [−2,2]). So w = 2πσ'/√(4−x²) and
F⁰(σ) = −∫log w dν ∈ (−∞,∞], because ∫log₊w dν ≤ ∫w dν ≤ max_{[−2,2]}A·σ(ℝ).
P_n(x) = U_n(x/2) are the orthonormal polynomials of σ_0; for x = ζ+1/ζ, 0<|ζ|<1: ∫P_n(t)dσ_0(t)/(x−t) = ζ^{n+1}; this holds for ζ = ±1 too, since ∫dσ_0(t)/(2∓t) < ∞.
G(h) = h−1−log h (h > 0), G(0) = ∞. Two elementary bounds:
(1.1) |h−1| ≤ 2G(h)^{1/2}+4G(h); (1.2) G(h) ≤ (h−1)² if |h−1| ≤ 1/2.
Proof. G(h) = ∫_1^h(t−1)dt/t. For h ≤ 1 this is ≥ (1−h)²/2; for 1 ≤ h ≤ 2 it is ≥ (h−1)²/(2h) ≥ (h−1)²/4; for h ≥ 2 convexity and G(1) = 0 give G(h) ≥ (h−1)G(2) = (h−1)(1−log 2) ≥ (h−1)/4. For |h−1| ≤ 1/2 use 1/t ≤ 2. ∎

**1.1 Reduction to monic A with all zeros in [−2,2].** Let A ≥ 0 on ℝ, A ≢ 0, A = A_1A_2, A_1 monic with exactly the zeros of A in [−2,2], with multiplicities. Real zeros of A have even multiplicity, so A_1 ≥ 0 on ℝ, and A_2 > 0 on [−2,2]; hence c ≤ A_2 ≤ C on [−2−η,2+η] for some η, c, C > 0. *For J ∈ 𝒥: Λ_A(J) < ∞ ⟺ Λ_{A_1}(J) < ∞.* Indeed F⁰ > −∞ and ΣF ≥ 0 for both weights, so Λ < ∞ if and only if both parts are finite. The first part is finite iff ∫log₋w·A dσ_0 < ∞, and c∫log₋w·A_1dσ_0 ≤ ∫log₋w·A dσ_0 ≤ C∫log₋w·A_1dσ_0. For 2 < ±y < 2+η we have cF_{A_1}(y) ≤ F_A(y) ≤ CF_{A_1}(y), and only finitely many y ∈ X (X is bounded, accumulates only at ±2) are not of this kind; F_A(y), F_{A_1}(y) are finite for each y. ∎

From now on A is monic, all zeros in [−2,2], deg A = 2k, k ≥ 0 (k = 0 is A = 1: states are empty, and the proofs below stay valid). Then |F_A'(x)| = A(x)√(x²−4) for |x| > 2; it increases on (2,∞) from the limit 0 at 2, because A is a product of factors x−x_i ≥ 0; in the same way it decreases on (−∞,−2) (the number of factors is even).

**1.2 The class 𝒥.** For a bounded Jacobi matrix: J ∈ 𝒥 ⟺ σ_ess(J) = [−2,2] (points of [−2,2] are not isolated in the spectrum; outside the essential spectrum there are only isolated eigenvalues, with accumulation points in σ_ess). By Weyl's theorem J ∈ 𝒥 ⟺ J^{(1)} ∈ 𝒥. In particular J ∈ 𝒥 if p_n → 1, q_n → 0. m(z) = ∫dσ(t)/(t−z) and m_1 (for J^{(1)}) satisfy
(1.3) −1/m(z) = z−q_0+p_1²m_1(z).

**Lemma 1.1 (eigenvalue part).** For J ∈ 𝒥 put
Eig(J) = ∫_2^∞F_A'(x)1_{m(x)>0}dx+∫_{−∞}^{−2}|F_A'(x)|1_{m(x)<0}dx.
Let b_1 > b_2 > … be the eigenvalues of J in (2,∞) and a_1 > a_2 > … those of J^{(1)}. Then, up to finitely or countably many points, {x > 2: m(x) > 0} = ∪_j(a_j,b_j) with b_j > a_j > b_{j+1}; if J has exactly ℓ < ∞ eigenvalues in (2,∞), then J^{(1)} has ℓ or ℓ−1, and in the second case a_ℓ := 2. The same holds on (−∞,−2) with reversed signs. Consequently Eig(J) = Σ_j(F_A(b_j)−F_A(a_j))+(the same on the left) ≥ 0, Eig(J) ≤ F_A(b_1)+(left) < ∞, and
(1.4) Σ_{eig J}F_A = Σ_{eig J^{(1)}}F_A+Eig(J) in [0,∞] (eigenvalues outside [−2,2], F_A(±2) = 0).
If both sums are finite, Eig(J) = Σ_bF_A(b)−Σ_aF_A(a).

*Proof.* e_0 is cyclic, so the eigenvalues of J outside [−2,2] are exactly the poles of m there, with m(x) ~ σ({b})/(b−x). By (1.3) a point x ∉ [−2,2] is a zero of m iff it is a pole of m_1, i.e. an eigenvalue of J^{(1)}; J and J^{(1)} have no common eigenvalue outside [−2,2]. On real intervals without poles m' = ∫dσ(t)/(t−x)² > 0. For x > b_1 (or x > 2 if there is no b_j) m(x) < 0. On (b_{j+1},b_j) m increases from −∞ to +∞: exactly one zero a_j, m > 0 exactly on (a_j,b_j). If b_ℓ is the last eigenvalue, m increases on (2,b_ℓ) to +∞; either it has one zero a_ℓ there, or no zero, and then m > 0 on (2,b_ℓ). This gives the description. The intervals (a_j,b_j) are disjoint and lie in (2,b_1), so Σ(F_A(b_j)−F_A(a_j)) ≤ F_A(b_1). For (1.4) add the identities F_A(b_j) = F_A(a_j)+(F_A(b_j)−F_A(a_j)) for j ≤ N and let N → ∞. ∎

**Lemma 1.2 (step-by-step sum rule).** Let J ∈ 𝒥 have the first coefficients s = (q_0,p_1,…,q_{k−1},p_k), u = (q_k,p_{k+1}), and let σ, σ_1 be the spectral measures of J, J^{(1)}. Then
(1.5) F⁰(σ)+Eig(J) = T(s,u)+F⁰(σ_1) in (−∞,∞], T(s,u) := [z^{−1}]{log(m(z)/m_0(z))·A(z)√(z²−4)}−2ν_0log p_1,
where m_0 = −ζ is the free m-function (z = ζ+1/ζ, |ζ| < 1), √(z²−4) = 1/ζ−ζ, and [z^{−1}] is the coefficient of z^{−1} in the Laurent series at ∞. T is a continuous function of (s,u) alone. With (1.4): Λ_A(J) = T(s,u)+Λ_A(J^{(1)}) in (−∞,∞].

*Proof.* T depends on (s,u) only: m(z)/m_0(z) = 1+O(1/z), log(m/m_0) = Σ_{j≥1}h_jz^{−j}, h_j a polynomial in the moments c_1,…,c_j of σ; A(z)√(z²−4) = z^{2k+1}(1+O(1/z)), so only c_1,…,c_{2k+2} enter, and these are polynomials in q_0,p_1,…,q_k,p_{k+1}.
*The function H.* In ℂ_+ let H = log m−log m_0 with arguments in (0,π); H is analytic, |Im H| < π, H(z) → 0 as z → ∞. Let h(x) = Im H(x+i0) (exists a.e., |h| ≤ π). For |x| > K := max(‖J‖,2) the numbers m(x), m_0(x) are real, ≠ 0, of the same sign, so h = 0 there. The bounded harmonic function Im H is the Poisson integral of h, hence H(z) = (1/π)∫_{−K}^Kh(x)dx/(x−z) in ℂ_+ (same imaginary part, both sides → 0 at ∞). So H(·+iy) → H(·+i0) in L²(ℝ) as y ↓ 0, and this formula continues H to ℂ∖[−K,K] with H(z̄) = conj H(z); at ∞ it is log(m/m_0).

*Contour.* Let R > K and Q(z) = A(z)√(z²−4), with the boundary values Q(x±i0) = ±iA(x)√(4−x²) on (−2,2) (for x = 2cos θ, 0 < θ < π, ζ(x+i0) = e^{−iθ}), Q(x) = sgn(x)A(x)√(x²−4) for |x| > 2. Then 2πi[z^{−1}](HQ) = ∮_{|z|=R}HQdz (counterclockwise). By Cauchy's theorem in {|z| < R, Im z > y} and in the reflected region, and by the L² convergence as y ↓ 0,
2πi[z^{−1}](HQ) = −∫_{−R}^R{(HQ)(x+i0)−(HQ)(x−i0)}dx.
On (−2,2) the bracket is iA√(4−x²)(H(x+i0)+conj H(x+i0)) = 2iA√(4−x²)log|m(x+i0)|, since |m_0(x+i0)| = 1. For |x| > 2 it is 2i sgn(x)A√(x²−4)h(x). For a.e. x > 2, m_0 < 0 has argument π and m(x) is real, so h = −π1_{m(x)>0}; for a.e. x < −2, m_0 > 0 and h = π1_{m(x)<0}. Therefore
π[z^{−1}](HQ) = −∫_{−2}^2A√(4−x²)log|m(x+i0)|dx+πEig(J), i.e.
(1.6) 2∫log|m(x+i0)|dν(x) = Eig(J)−[z^{−1}](HQ).
All integrals converge, since H(·+i0) ∈ L²(ℝ).
*End.* By (1.3), Im m/|m|² = p_1²Im m_1 a.e. on (−2,2) (0 < |m| < ∞ a.e.), so the densities satisfy w = p_1²|m|²w_1 a.e. and log w−log w_1 ∈ L¹(ν). Hence F⁰(σ) = F⁰(σ_1)−2ν_0log p_1−2∫log|m|dν, also when both sides are +∞. Insert (1.6). ∎

(Check: A = 1 gives T = ½q_0²+p_1²−1−log p_1², the Killip–Simon sum rule. I also checked (1.5) numerically for four weights A of degree 2, 4, 6 and random coefficients: agreement up to the quadrature error.)

**Lemma 1.3 (lower semicontinuity).** (a) If σ_n → σ weakly and all supports lie in one compact set, then F⁰(σ) ≤ liminf F⁰(σ_n). (b) If J_n → J entrywise, sup‖J_n‖ < ∞ and J_n, J ∈ 𝒥, then Λ_A(J) ≤ liminf Λ_A(J_n).

*Proof.* (a) For continuous φ > 0 put I_φ(σ) = ∫log φ dν+ν_0−∫φA dσ. Since −log w ≥ log φ+1−φw and ∫φw dν = ∫φAw dσ_0 ≤ ∫φA dσ, we have F⁰(σ) ≥ I_φ(σ). As I_φ is weakly continuous, it suffices that sup_φI_φ(σ) = F⁰(σ). Let 0 < δ < 1, let N be a Borel set with σ_0(N) = 0 = σ^s(ℝ∖N) that contains ℝ∖[−2,2], and put φ_* = max(δ,1/(w+δ)) on ℝ∖N, φ_* = δ on N. By Lusin's theorem there are continuous φ_n with δ ≤ φ_n ≤ 1/δ and φ_n → φ_* a.e. with respect to σ+ν; so I_{φ_n}(σ) → ∫log φ_*dν+ν_0−∫φ_*A dσ. Here ∫log φ_*dν ≥ −∫log(w+δ)dν and ∫φ_*A dσ ≤ ∫w/(w+δ)dν+δ∫A dσ ≤ ν_0+δ∫A dσ. So sup_φI_φ(σ) ≥ −∫log(w+δ)dν−δ∫A dσ, and for δ ↓ 0 the right side tends to F⁰(σ) by monotone convergence (−log(w+δ) ≥ −log(w+1), which is ν-integrable).
(b) J_n → J strongly, so all moments converge and σ_n → σ weakly; use (a). Let N_E(J) be the number of eigenvalues in (E,∞), E > 2. If ψ_1,…,ψ_N are orthonormal eigenvectors of J with eigenvalues > E, then ⟨J_nψ,ψ⟩ > E‖ψ‖² on their span for large n, so N_E(J_n) ≥ N; thus N_E(J) ≤ liminf N_E(J_n). Since Σ_{b>2}F_A(b) = ∫_2^∞F_A'(E)N_E(J)dE, Fatou's lemma gives the semicontinuity of this sum; the left side is the same. All terms are bounded below (F⁰(σ_n) ≥ −max_{[−2,2]}A). ∎

## Section 2. Claim A

𝒫 is the space of real polynomials of degree ≤ 2k, C_+ = {ρ ∈ 𝒫: ρ ≥ 0 on ℝ}. For a state s (with all p_i > 0) let L_s(h) = ∫h dσ, h ∈ 𝒫, σ any measure with first coefficients s (the coefficients s and the moments c_1,…,c_{2k} determine each other continuously; c_0 = 1). s_0 = (0,1,…,0,1) is the free state, L_{s_0}(h) = ∫h dσ_0. For ρ ∈ C_+∖{0}:
Φ_s(ρ) = ∫log(ρ/A)dν+ν_0−L_s(ρ) ∈ ℝ.

**Lemma 2.1 (duality).** Let σ = wσ_0+σ^s be a probability measure with compact support and first coefficients s, and ρ ∈ C_+∖{0}. Then
(2.1) F⁰(σ)−Φ_s(ρ) = ∫G(ρw/A)dν+∫ρ dσ^s ≥ 0.
Equality F⁰(σ) = Φ_s(ρ) holds if and only if σ has the *special form* σ = (A/ρ)σ_0+Σ_zτ_zδ_z, z real zeros of ρ, τ_z ≥ 0. If for a given s there is such a pair (σ,ρ), then ρ is the only maximizer of Φ_s on C_+∖{0}, σ is the only minimizer of F⁰ among the compactly supported probability measures with first coefficients s, and (σ,ρ) is the only pair of this kind.

*Proof.* ∫G(ρw/A)dν = ∫ρw dσ_0−ν_0−∫log(ρ/A)dν+F⁰(σ), and ∫ρw dσ_0 = L_s(ρ)−∫ρ dσ^s. This is (2.1) (both sides may be +∞). Both terms on the right are ≥ 0, and they vanish iff w = A/ρ a.e. and σ^s is carried by {ρ = 0}. If (σ,ρ) is a pair with equality, then F⁰(σ̃) ≥ Φ_s(ρ) = F⁰(σ) ≥ Φ_s(ρ̃) for all other σ̃, ρ̃; so ρ is a maximizer and σ a minimizer. Φ_s is strictly concave (two different polynomials differ a.e.), so ρ is unique. Any other minimizer σ̃ satisfies F⁰(σ̃) = Φ_s(ρ), so it has the special form with the same ρ; then σ̃−σ is a combination of point masses at the real zeros of ρ. These zeros have even multiplicity, so there are at most k of them, and the moments of order 0,…,k−1 of σ̃−σ vanish; a Vandermonde determinant gives σ̃ = σ. Every pair of the special form (with first coefficients s) gives equality in (2.1), so the pair is unique. ∎

**Lemma 2.2 (existence of the maximizer, continuity).** There are a neighbourhood 𝒰_0 of s_0 and M < ∞ such that for s ∈ 𝒰_0 the function Φ_s has a unique maximizer ρ_s on C_+∖{0}, and 1/M ≤ ‖ρ_s‖ ≤ M, ‖ρ‖ = max_{[−2,2]}|ρ|. The maps s ↦ ρ_s and s ↦ V(s) := Φ_s(ρ_s) are continuous on 𝒰_0, ρ_{s_0} = A, V(s_0) = 0.

*Proof.* By compactness ∫ρ dσ_0 ≥ 2c_0‖ρ‖ on C_+ with some c_0 > 0; L_s depends continuously on s, so L_s(ρ) ≥ c_0‖ρ‖ on C_+ for s ∈ 𝒰_0. Hence Φ_s(ρ) ≤ ν_0log‖ρ‖+C−c_0‖ρ‖, while Φ_s(A) = ν_0−L_s(A) ≥ −C; so the supremum is the supremum over K_M = {ρ ∈ C_+: 1/M ≤ ‖ρ‖ ≤ M}, M independent of s. If s_n → s and ρ_n → ρ in K_M, then limsup Φ_{s_n}(ρ_n) ≤ Φ_s(ρ), by Fatou's lemma for −log ρ_n (bounded below) and L_{s_n}(ρ_n) → L_s(ρ). With s_n = s: a maximizer exists; it is unique by strict concavity. If s_n → s in 𝒰_0 and ρ_{s_n} → ρ* along a subsequence, then Φ_s(ρ_s) = lim Φ_{s_n}(ρ_s) ≤ liminf Φ_{s_n}(ρ_{s_n}) ≤ limsup Φ_{s_n}(ρ_{s_n}) ≤ Φ_s(ρ*) ≤ Φ_s(ρ_s). So ρ* = ρ_s and V(s_n) → V(s). For s = s_0 the pair (σ_0,A) has the special form, so ρ_{s_0} = A and V(s_0) = F⁰(σ_0) = 0. ∎

**Lemma 2.3 (the maximizer gives a measure).** Let s ∈ 𝒰_0 and let the coefficient of x^{2k} in ρ_s be ≠ 0. Then there is a (unique) probability measure σ_s = (A/ρ_s)σ_0+Σ_zτ_zδ_z of the special form with first coefficients s, and F⁰(σ_s) = V(s).

*Proof.* Let ρ ∈ C_+ and 0 < t ≤ 1/2. Then (1−t)ρ_s+tρ ∈ C_+∖{0}, so Φ_s((1−t)ρ_s+tρ) ≤ Φ_s(ρ_s), i.e. ∫t^{−1}log(1+t(ρ/ρ_s−1))dν ≤ L_s(ρ)−L_s(ρ_s). For t ↓ 0 the integrand increases to ρ/ρ_s−1 (concavity in t), and it is ≥ 2log(1/2) at t = 1/2; by monotone convergence
∫(ρ/ρ_s)dν−ν_0 ≤ L_s(ρ)−L_s(ρ_s), ρ ∈ C_+.
ρ = 0 and ρ = 2ρ_s give L_s(ρ_s) = ν_0. So ∫(ρ/ρ_s)dν ≤ L_s(ρ) for ρ ∈ C_+; in particular ∫dν/ρ_s < ∞ (ρ = 1). The linear functional ℓ(h) = L_s(h)−∫(h/ρ_s)dν on 𝒫 is therefore finite, ≥ 0 on C_+, and ℓ(ρ_s) = 0.
*Representation of ℓ.* For x ∈ ℝ let e_x(h) = h(x)/(1+x²)^k, and let e_∞(h) be the coefficient of x^{2k} in h. The set E = {e_x: x ∈ ℝ∪{∞}} ⊂ 𝒫* is compact, and e((1+x²)^k) = 1 for e ∈ E; so conv E is compact, does not contain 0, and the cone {te: t ≥ 0, e ∈ conv E} is closed and convex. If ℓ were not in it, there would be h ∈ 𝒫 with e_x(h) ≥ 0 for all x and ℓ(h) < 0; but then h ∈ C_+, a contradiction. So ℓ(h) = Σ_jτ_jh(x_j)+κe_∞(h), a finite sum with τ_j > 0, κ ≥ 0, x_j ∈ ℝ. From 0 = ℓ(ρ_s) = Στ_jρ_s(x_j)+κe_∞(ρ_s), all terms ≥ 0, and e_∞(ρ_s) ≠ 0 we get κ = 0 and ρ_s(x_j) = 0. Hence σ_s := (A/ρ_s)σ_0+Στ_jδ_{x_j} satisfies ∫h dσ_s = L_s(h) for all h ∈ 𝒫: it is a probability measure (h = 1) with the moments c_1,…,c_{2k} of s, so its first coefficients are s (its support is infinite). By Lemma 2.1, F⁰(σ_s) = Φ_s(ρ_s) = V(s), and σ_s is unique. ∎

**Theorem A (= Claim A).** There is a neighbourhood 𝒰 ⊂ 𝒰_0 of s_0 such that for s ∈ 𝒰: deg ρ_s = 2k with leading coefficient r_s ∈ [1/2,2]; there is exactly one probability measure σ_s of the special form with a polynomial of degree 2k that is ≥ 0 on ℝ, and first coefficients s; it is the unique minimizer of F⁰ among all compactly supported probability measures with first coefficients s, and F⁰(σ_s) = V(s). Moreover supp σ_s ⊂ [−9/4,9/4], and s_n → s in 𝒰 implies σ_{s_n} → σ_s weakly. Ψ_A is continuous on 𝒰, Ψ_A(s_0) = (0,1), J_s ∈ 𝒥, g_A(s) = Eig(J_s) ≥ 0, and g_A = 0 near s_0 if A(2) ≠ 0 ≠ A(−2).

*Proof.* ρ_s → ρ_{s_0} = A as s → s_0 (Lemma 2.2), and A is monic of degree 2k. So for s near s_0 the leading coefficient is in [1/2,2], and by Hurwitz' theorem all zeros of ρ_s are as close as we like to zeros of A, which lie in [−2,2]. Lemmas 2.3 and 2.1 give existence, uniqueness and the minimum property; supp σ_s is [−2,2] together with some real zeros of ρ_s, so it lies in [−9/4,9/4] if 𝒰 is small. Let s_n → s in 𝒰. Every subsequence of σ_{s_n} has a weakly convergent subsequence; its limit σ* is a probability measure with first coefficients s, and by Lemma 1.3(a) F⁰(σ*) ≤ liminf F⁰(σ_{s_n}) = lim V(s_n) = V(s). So σ* = σ_s, the unique minimizer. Hence all moments of σ_s are continuous in s, and so is the next pair Ψ_A(s) of J_s. At s_0: σ_{s_0} = σ_0, J_{s_0} = J_0. A/ρ_s > 0 a.e. on [−2,2], so the essential spectrum of J_s is [−2,2] and J_s ∈ 𝒥 (at most k eigenvalues outside [−2,2]); g_A(s) = Eig(J_s) ≥ 0 by Lemma 1.1. If A(±2) ≠ 0, then for s near s_0 all real zeros of ρ_s are in (−2,2); so J_s, and by Lemma 1.1 also J_s^{(1)}, has no eigenvalue outside [−2,2], and g_A(s) = 0. ∎

## Section 3. Claim B

For s = (q_0,p_1,…,q_{k−1},p_k) and u = (q_k,p_{k+1}) let s' = (q_1,p_2,…,q_k,p_{k+1}) (the shifted state; for k = 1, s' = u; for k = 0 all states are empty, V = 0, g_A = 0). For s, s' ∈ 𝒰 define the *cost*
D(s,u) = T(s,u)+V(s')−V(s). "Near the free state" means: s near s_0 and u near (0,1).

**Lemma 3.1.** Let J ∈ 𝒥 have the first coefficients (s,u), s, s' ∈ 𝒰, spectral measures σ (of J), σ_1 (of J^{(1)}). Then
(3.1) [F⁰(σ)−V(s)]+Eig(J) = D(s,u)+[F⁰(σ_1)−V(s')], and all three brackets/terms F⁰(σ)−V(s), Eig(J), F⁰(σ_1)−V(s') are ≥ 0. Hence
(a) D(s,u) ≤ [F⁰(σ)−V(s)]+Eig(J) for every such J;
(b) D(s,u) = [F⁰(σ)−V(s)]+Eig(J) if J^{(1)} = J_{s'}. In particular D(s,u) ≥ 0.

*Proof.* (3.1) is (1.5). J^{(1)} has the first coefficients s', so F⁰(σ_1) ≥ V(s'), with equality for J^{(1)} = J_{s'}; F⁰(σ) ≥ V(s) by Theorem A; Eig ≥ 0 by Lemma 1.1. For (b): the matrix J with first entries q_0, p_1 and J^{(1)} = J_{s'} is in 𝒥 and has the first coefficients (s,u). ∎

**Lemma 3.2 (first lower bound).** There is c > 0 such that D(s,u) ≥ c|u−Ψ_A(s)|² for (s,u) near the free state.

*Proof.* Take J as in Lemma 3.1(b). ‖J_{s'}‖ ≤ 9/4, so ‖J‖ ≤ 5 and supp σ ⊂ [−5,5]. With h = ρ_sw/A, (2.1) for ρ = ρ_s says
e := F⁰(σ)−V(s) = ∫G(h)dν+∫ρ_sdσ^s, and e ≤ D(s,u).
If e > 1, then D(s,u) ≥ 1 ≥ c|u−Ψ_A(s)|² because |u−Ψ_A(s)| is bounded. Let e ≤ 1. For i = 1, 2, since ρ_sσ_s = ν,
|∫x^iρ_sdσ−∫x^iρ_sdσ_s| = |∫x^i(h−1)dν+∫x^iρ_sdσ^s| ≤ 25(∫|h−1|dν+e) ≤ 25(2ν_0^{1/2}e^{1/2}+4e+e) ≤ Ce^{1/2}
by (1.1) and Cauchy–Schwarz. σ and σ_s have the same moments of order ≤ 2k, and ρ_s has the leading coefficient r_s ∈ [1/2,2] and bounded coefficients; so i = 1 gives |c_{2k+1}(σ)−c_{2k+1}(σ_s)| ≤ Ce^{1/2}, and then i = 2 gives |c_{2k+2}(σ)−c_{2k+2}(σ_s)| ≤ Ce^{1/2}. From J^ke_0 = p_1…p_ke_k+(lower) we have
(3.2) c_{2k+1} = (p_1…p_k)²q_k+φ_1(s), c_{2k+2} = (p_1…p_{k+1})²+φ_2(s,q_k), φ_1, φ_2 polynomials.
So for fixed s near s_0 the pair u is a Lipschitz function of (c_{2k+1},c_{2k+2}) near the free values, uniformly in s, and |u−Ψ_A(s)| ≤ Ce^{1/2} ≤ CD(s,u)^{1/2}. ∎

**Lemma 3.3 (second lower bound; the next state).** D(s,u) ≥ g_A(s')/18 for (s,u) near the free state.

*Proof.* *Boole's identity.* If R⁺(x) = Σ_{i≤N}τ_i/(x−b_i), τ_i > 0, b_i different, T = Στ_i, then for λ > 0
|{x: R⁺(x) > λ}| = |{x: R⁺(x) < −λ}| = T/λ.
Indeed R⁺ decreases from +∞ to −∞ between neighbouring poles, so {R⁺ > λ} = ∪(b_i,x_i), where x_1,…,x_N are all roots of λ∏(x−b_i)−Σ_iτ_i∏_{l≠i}(x−b_l) = 0, and Σ(x_i−b_i) = T/λ by Vieta. For −λ replace x by −x.

*Set-up.* Let J be the matrix with first entries q_0, p_1 and J^{(1)} = J_{s'}. By Lemma 3.1(b), D(s,u) ≥ Eig(J). Write m, m_1 for the m-functions of J, J_{s'}, and R(x) = −m_1(x) = ∫dσ_{s'}(t)/(x−t). I show
(3.3) ∫_2^∞F_A'1_{m>0}dx ≥ (1/18)∫_2^∞F_A'1_{m_1>0}dx.
The reflection x → −x (q_n → −q_n, A(x) → A(−x), m(x) → −m(−x)) gives the same for (−∞,−2), and the sum of both is Eig(J) ≥ Eig(J_{s'})/18 = g_A(s')/18.
By (1.3), for x > 2: m(x) > 0 ⟺ x−q_0−p_1²R(x) < 0 ⟺ R(x) > (x−q_0)/p_1² (up to finitely many x); and m_1(x) > 0 ⟺ R(x) < 0. If (s,u) is near the free state, then
supp σ_{s'} ⊂ [−9/4,9/4]; σ_{s'}((2,∞)) ≤ 1/4; (5/2+|q_0|)/p_1² ≤ 3;
the second condition holds because σ_{s'} → σ_0 weakly for s' → s_0 and σ_0([2−δ,2]) → 0 for δ → 0.

*The sets above a level.* Fix y ≥ 2. σ_{s'} has finitely many point masses τ_i at b_i > y; let T_y = Στ_i ≤ 1/4 and R⁺(x) = Στ_i/(x−b_i), R⁻(x) = ∫_{t≤y}dσ_{s'}(t)/(x−t), R = R⁺+R⁻. For x > y we have R⁻(x) > 0. Let E_0 = {x > 2: R(x) < 0} and E_1 = {x > 2: R(x) > (x−q_0)/p_1²}.
(i) E_0 ⊂ (2,9/4), because R > 0 to the right of supp σ_{s'}. For x ∈ E_0, x > y: R⁻(x) ≥ (1−T_y)/(9/2) ≥ 1/6, so R⁺(x) < −1/6. By Boole |E_0∩(y,∞)| ≤ 6T_y.
(ii) The set {R⁺ > 3} has measure T_y/3. It lies in (y,∞), because R⁺ < 0 on (−∞,y], and to the left of 9/4+T_y/3 < 5/2, because R⁺(x) ≤ T_y/(x−9/4) for x > 9/4. On it R ≥ R⁺ > 3 ≥ (x−q_0)/p_1². So {R⁺ > 3} ⊂ E_1∩(y,∞) and |E_1∩(y,∞)| ≥ T_y/3.
Hence |E_1∩(y,∞)| ≥ (1/18)|E_0∩(y,∞)| for every y ≥ 2.

*Integration.* f = F_A' = A√(x²−4) is continuous and increasing on [2,∞), f(2) = 0. So for measurable E ⊂ (2,∞), by Fubini, ∫_Ef(x)dx = ∫_E∫1_{y<x}df(y)dx = ∫_{[2,∞)}|E∩(y,∞)|df(y). Apply this to E_1 and E_0: this is (3.3). ∎

**Lemma 3.4 (upper bound).** There is C < ∞ such that D(s,u) ≤ C|u−Ψ_A(s)|²+g_A(s) for (s,u) near the free state.

*Proof.* I construct a trial measure with first coefficients (s,u) and use Lemma 3.1(a).

*Step 1 (at the free state).* For v ∈ ℝ², |v| ≤ 1, let f_v = v_1P_{2k+1}+v_2P_{2k+2}+4P_{2k+4}. For x = ζ+1/ζ, 0 < |ζ| ≤ 1 real: ∫f_vdσ_0(t)/(x−t) = v_1ζ^{2k+2}+v_2ζ^{2k+3}+4ζ^{2k+5}; this is ≥ 2 for ζ = 1 and ≤ −2 for ζ = −1. By continuity there is η ∈ (0,1/4) such that it is ≥ 3/2 for x ∈ [2,2+η] and ≤ −3/2 for x ∈ [−2−η,−2], for all |v| ≤ 1.

*Step 2 (cut-off).* Let χ_s = min(1,A/ρ_s) on [−2,2]. As s → s_0, ρ_s → A uniformly on [−2,2], so χ_s → 1 outside the zeros of A, and 0 ≤ χ_s ≤ 1. The matrix (∫P_iP_jχ_sdσ_0)_{i,j≤2k+2} tends to the identity; so for s near s_0 there is a unique polynomial κ_{s,v} of degree ≤ 2k+2 such that f_{s,v} := χ_s(f_v+κ_{s,v}) satisfies
∫P_jf_{s,v}dσ_0 = ∫P_jf_vdσ_0 for 0 ≤ j ≤ 2k+2, that is, = 0 for j ≤ 2k, = v_1 for j = 2k+1, = v_2 for j = 2k+2,
and κ_{s,v} → 0 as s → s_0, uniformly in |v| ≤ 1 (the right side of the linear system is ∫P_j(1−χ_s)f_vdσ_0). So |f_{s,v}| ≤ C_1χ_s, and by dominated convergence (∫dσ_0(t)/(2∓t) < ∞)
sup_{±x≥2}|∫(f_{s,v}−f_v)dσ_0(t)/(x−t)| ≤ ∫|f_{s,v}−f_v|dσ_0(t)/(2∓t) → 0 uniformly in v.
Hence for s near s_0 and |v| ≤ 1
(3.4) ∫f_{s,v}dσ_0(t)/(x−t) > 0 on [2,2+η], < 0 on [−2−η,−2].

*Step 3 (the trial measure).* Let 0 ≤ ε ≤ ε_0 := 1/(2C_1) and σ = σ_s+εf_{s,v}σ_0. Its density is w = A/ρ_s+εf_{s,v} ≥ A/ρ_s−½χ_s ≥ ½χ_s > 0 a.e., so σ ≥ 0, supp σ = supp σ_s, J_σ ∈ 𝒥. σ has the same moments of order ≤ 2k as σ_s, hence mass 1 and first coefficients s, and the integrals of (P_{2k+1},P_{2k+2}) differ from those for σ_s by εv. By (3.2) these two integrals are, for fixed s, Lipschitz functions of the pair u, uniformly near the free state. So, given (s,u) near the free state, there are |v| = 1 and ε ≤ C|u−Ψ_A(s)| ≤ ε_0 such that σ has the first coefficients (s,u) (if u = Ψ_A(s), ε = 0).

*Step 4 (its cost).* In (2.1) with ρ = ρ_s: h = ρ_sw/A = 1+εf_{s,v}ρ_s/A, and |f_{s,v}|ρ_s/A ≤ C_1min(ρ_s/A,1) ≤ C_1, so |h−1| ≤ C_1ε ≤ 1/2; σ^s = σ_s^s is carried by zeros of ρ_s. By (1.2), F⁰(σ)−V(s) = ∫G(h)dν ≤ C_1²ν_0ε² ≤ C|u−Ψ_A(s)|².

*Step 5 (its eigenvalues).* Let m_σ, m_s be the m-functions of J_σ, J_s. For s near s_0, supp σ = supp σ_s ⊂ [−2−η,2+η]. For x > 2+η: m_σ(x) < 0. For x ∈ (2,2+η], by (3.4), m_σ(x) = m_s(x)−ε∫f_{s,v}dσ_0(t)/(x−t) ≤ m_s(x). So {x > 2: m_σ(x) > 0} ⊂ {x > 2: m_s(x) > 0}. In the same way {x < −2: m_σ(x) < 0} ⊂ {x < −2: m_s(x) < 0}. Hence Eig(J_σ) ≤ Eig(J_s) = g_A(s).
Lemma 3.1(a) gives D(s,u) ≤ C|u−Ψ_A(s)|²+g_A(s). ∎

**Theorem B (= Claim B).** Let J ∈ 𝒥, s_n = (q_n,p_{n+1},…,q_{n+k−1},p_{n+k}), u_n = (q_{n+k},p_{n+k+1}). Then Λ_A(J) < ∞ if and only if p_n → 1, q_n → 0, Σ_n|u_n−Ψ_A(s_n)|² < ∞ and Σ_ng_A(s_n) < ∞ (sums over large n). Moreover, near the free state,
(3.5) c(|u−Ψ_A(s)|²+g_A(s')) ≤ D(s,u) ≤ C|u−Ψ_A(s)|²+g_A(s).

*Proof.* (3.5) is Lemmas 3.2–3.4. Note (s_n)' = s_{n+1}. If (s_j,u_j) is near the free state for j ≥ n_0, then for n > n_0
(3.6) Σ_{j=n_0}^{n−1}D(s_j,u_j) = Σ_{j=n_0}^{n−1}T(s_j,u_j)+V(s_n)−V(s_{n_0}).

*Necessity.* Let Λ_A(J) < ∞. Then F⁰(σ) < ∞, so w > 0 ν-a.e., i.e. σ' > 0 a.e. on [−2,2]. Since σ_ess(J) = [−2,2], the Denisov–Rakhmanov theorem (S. A. Denisov, On Rakhmanov's theorem for Jacobi matrices, Proc. Amer. Math. Soc. 132 (2004), 847–852: a bounded half-line Jacobi matrix with σ_ess = [−2,2] and σ' > 0 a.e. on [−2,2] has p_n → 1, q_n → 0) gives p_n → 1, q_n → 0. Choose n_0 such that (3.5) and (3.6) apply for j ≥ n_0. By Lemma 1.2 all Λ_A(J^{(n)}) are finite and Σ_{j=n_0}^{n−1}T(s_j,u_j) = Λ_A(J^{(n_0)})−Λ_A(J^{(n)}). J^{(n)} has the first coefficients s_n and the eigenvalue sum is ≥ 0, so Λ_A(J^{(n)}) ≥ F⁰(σ_{(n)}) ≥ V(s_n). With (3.6), Σ_{j=n_0}^{n−1}D(s_j,u_j) ≤ Λ_A(J^{(n_0)})−V(s_{n_0}) for all n > n_0. By the left part of (3.5), Σ|u_n−Ψ_A(s_n)|² < ∞ and Σg_A(s_{n+1}) < ∞.

*Sufficiency.* Let p_n → 1, q_n → 0 and let both sums be finite. Choose n_0 as before. By the right part of (3.5), Σ_{j≥n_0}D(s_j,u_j) =: S < ∞. For n > n_0 let J_n be the Jacobi matrix whose entries are q_{n_0},p_{n_0+1},…,q_{n+k−1},p_{n+k} followed by the entries of J_{s_n} after its first 2k entries; so J_n^{(n−n_0)} = J_{s_n}. (For k = 0: J_n^{(n−n_0)} = J_0.) Then J_n ∈ 𝒥, sup_n‖J_n‖ < ∞ (‖J_{s_n}‖ ≤ 9/4) and J_n → J^{(n_0)} entrywise. By Lemma 1.2 and (3.6),
Λ_A(J_n) = Σ_{j=n_0}^{n−1}T(s_j,u_j)+Λ_A(J_{s_n}) = Σ_{j=n_0}^{n−1}D(s_j,u_j)+V(s_{n_0})−V(s_n)+F⁰(σ_{s_n})+Σ_{eig J_{s_n}}F_A ≤ S+V(s_{n_0})+C',
because F⁰(σ_{s_n}) = V(s_n) and J_{s_n} has at most k eigenvalues outside [−2,2], all in [−9/4,9/4]. (For j ≤ n−1 the pair u_j = (q_{j+k},p_{j+k+1}) belongs to the entries that J_n and J^{(n_0)} have in common.) By Lemma 1.3(b), Λ_A(J^{(n_0)}) ≤ S+V(s_{n_0})+C' < ∞, and by Lemma 1.2, Λ_A(J) = Σ_{j<n_0}T(s_j,u_j)+Λ_A(J^{(n_0)}) < ∞. ∎

*Order of the constants.* A is fixed; then 𝒰_0, M (Lemma 2.2), 𝒰 (Theorem A), η, C_1, ε_0 (Lemma 3.4) and the neighbourhoods of Lemmas 3.2–3.4, then c, C in (3.5), and last n_0 = n_0(J). For A(±2) ≠ 0 the terms g_A vanish near s_0. For k = 0, Theorem B is the Killip–Simon theorem for J ∈ 𝒥 (Ψ_A = (0,1), D = ½q²+p²−1−log p²).

**Remark 3.5 (why the next state).** In (3.5) g_A(s') cannot be replaced by g_A(s): for A = (x−2)² and every c > 0 there are (s,u), as near to the free state as we like, with D(s,u) < c g_A(s). *Proof.* Fix a small d > 0. For small τ > 0 let ρ = r(x−2−d)², σ_s = (A/ρ)σ_0+τδ_{2+d}, with r such that the mass is 1. This measure has the special form, its state s is near s_0 if d and τ are small (A/ρ ≤ 1/r and A/ρ → 1 a.e. as d, τ → 0), so it is the measure of Theorem A. For small τ, m_s has a zero a ∈ (2+d/2,2+d), and 2+d−a = τ/∫(A/ρ)dσ_0(t)/(a−t) ≥ c_1τ; so g_A(s) = F_A(2+d)−F_A(a) ≥ F_A'(2+d/2)c_1τ. Let f be the polynomial of degree ≤ 2 with ∫x^jf(A/ρ)dσ_0 = (2+d)^j, j = 0, 1, 2; for fixed d it is bounded as τ → 0. For small τ, σ = (1+τf)(A/ρ)σ_0 is a probability measure on [−2,2] with first coefficients s; let u be its next pair (u−Ψ_A(s) → 0 as τ → 0). Eig(J_σ) = 0, so Lemma 3.1(a) and (2.1) give D(s,u) ≤ F⁰(σ)−V(s) = ∫G(1+τf)dν ≤ C_dτ². Let τ → 0. ∎ (Numerically for d = 0.05: the ratio of this bound to g_A(s) is 1.2 for τ = 10^{−4}, 0.12 for τ = 10^{−5}.) The sum Σg_A(s_n) is nevertheless controlled, because the step BEFORE the state s_n pays for g_A(s_n).

## Section 4. Claim G (circle)

Convention: α_n are the Verblunsky coefficients in the normalization Φ_{n+1} = zΦ_n−conj(α_n)Φ_n^*; by Geronimus' theorem they are the Schur parameters of the Schur function f of the measure, (1+zf)/(1−zf) = ∫(e^{iθ}+z)/(e^{iθ}−z)dμ. Then w = (1−|f|²)/|1−zf|² a.e. on |z| = 1. For a Schur function g put 𝓔(g) = −∫W log(1−|g|²)dm ∈ [0,∞]. W is a trigonometric polynomial ≢ 0, so W > 0 except at finitely many points. W_0 = ∫W dm.

**4.1 Reduction to f.** log w = log(1−|f|²)−2Re log(1−zf). In |z| < 1 Re(1−zf) > 0, so |Im log(1−zf)| ≤ π/2 and Re log(1−zf) ∈ L²(m) on the circle. Hence ∫W log w dm > −∞ ⟺ 𝓔(f) < ∞.

**4.2 Stripping.** Let f_n be the Schur iterates, f_0 = f, f_n = (α_n+zf_{n+1})/(1+conj(α_n)zf_{n+1}). On the circle 1−|f_n|² = (1−|α_n|²)(1−|f_{n+1}|²)/|1+conj(α_n)zf_{n+1}|², so
(4.1) 𝓔(f_n) = T(α_n,…,α_{n+L})+𝓔(f_{n+1}), T = −W_0log(1−|α_n|²)+2Re∫W log(1+conj(α_n)zf_{n+1})dm.
T is finite and depends only on the L+1 numbers shown: log(1+conj(α_n)zf_{n+1}) = Σ_{j≥1}ℓ_jz^j ∈ H^∞, only ℓ_1,…,ℓ_L enter the integral (deg W ≤ L), and ℓ_j depends on α_n and on the Taylor coefficients of f_{n+1} of order ≤ j−1, i.e. on α_{n+1},…,α_{n+j}.

**Lemma 4.1.** Let deg B ≤ L−1 and f_B = B/A_B. Then f_B is a Schur function, |f_B| < 1 where W > 0, and for every Schur function g with g−f_B = O(z^L) at z = 0
(4.2) 𝓔(g) ≥ 𝓔(f_B)+∫W|g−f_B|²dm.

*Proof.* A_B exists by Fejér–Riesz. A zero of A_B on |z| = 1 is a zero of B of at least the same order, since |B| ≤ |A_B| there; so f_B is analytic in a neighbourhood of the closed disk and |f_B| ≤ 1 by the maximum principle; 1−|f_B|² = W/|A_B|² on the circle, so 𝓔(f_B) = −∫W log(W/|A_B|²)dm < ∞. Let φ(ξ) = −log(1−|ξ|²) = |ξ|²+Σ_{j≥2}|ξ|^{2j}/j. The last sum is convex and smooth in |ξ| < 1; adding |ξ|² = |ξ_0|²+2Re conj(ξ_0)(ξ−ξ_0)+|ξ−ξ_0|² gives for |ξ_0| < 1, |ξ| ≤ 1
φ(ξ) ≥ φ(ξ_0)+2Re{conj(ξ_0)(ξ−ξ_0)}/(1−|ξ_0|²)+|ξ−ξ_0|².
Put ξ_0 = f_B, ξ = g, multiply by W and integrate. As W/(1−|f_B|²) = |A_B|², the linear term is 2Re∫conj(B)A_B(g−f_B)dm = 0, because A_B(g−f_B) ∈ H^∞ vanishes at 0 to the order L and deg B ≤ L−1. ∎

**Lemma 4.2 (homeomorphism).** Γ: B ↦ (first L Schur parameters of f_B) is a homeomorphism of ℂ^L onto 𝔻^L.

*Proof.* *Values.* |f_B| < 1 a.e. on the circle, so f_B is not a finite Blaschke product and its Schur parameters are in 𝔻. *Continuity.* Let B_n → B. The A_{B_n} are bounded polynomials of degree ≤ L; a limit point A' has |A'|² = W+|B|² on the circle, so A' ≢ 0, no zeros in |z| < 1 (Hurwitz), A'(0) ≥ 0, hence A'(0) > 0 and A' = A_B (both are outer with equal modulus). So A_{B_n} → A_B, and the Taylor coefficients of f_{B_n} at 0 converge. *Injectivity.* If Γ(B) = Γ(B'), then f_B−f_{B'} = O(z^L), and (4.2) in both directions gives ∫W|f_B−f_{B'}|²dm = 0, f_B = f_{B'}; then |A_B|² = W/(1−|f_B|²) = |A_{B'}|², A_B = A_{B'}, B = B'.
*Properness.* Let Γ(B_n) stay in a compact subset of 𝔻^L; I show that B_n is bounded. Let g_n be the Schur function with the Schur parameters Γ(B_n),0,0,…. The Schur algorithm gives sup_{|z|<1}|g_n| ≤ 1−c with c independent of n, so 𝓔(g_n) ≤ C, and 𝓔(f_{B_n}) ≤ C by (4.2). On the other side, for a polynomial A of degree ≤ L with ‖A‖ = max_{|z|=1}|A|, coefficients a_j and Mahler measure M(A) we have |a_j| ≤ 2^LM(A), so ∫log(|A|/‖A‖)dm ≥ −log((L+1)2^L), and (the integrand is ≤ 0) ∫W log|A|²dm ≥ W_0log‖A‖²−2max W·log((L+1)2^L). Hence C ≥ 𝓔(f_{B_n}) = ∫W log|A_{B_n}|²dm−∫W log W dm ≥ W_0log‖A_{B_n}‖²−C', and ‖B_n‖ ≤ ‖A_{B_n}‖ ≤ C''.
*End.* Γ is continuous, injective and proper from ℂ^L to 𝔻^L. By invariance of domain it is open; its image is open and (properness) closed in the connected set 𝔻^L, so Γ is onto, and Γ^{−1} is continuous. ∎

For a ∈ 𝔻^L write B(a) = Γ^{−1}(a), f_a = f_{B(a)}, V_W(a) = 𝓔(f_a). By (4.2), V_W(a) is the minimum of 𝓔 over all Schur functions with the first L parameters a. Ψ_W(a) ∈ 𝔻 is the parameter of f_a with the index L; it is continuous in a, and Ψ_W(0) = 0 (B(0) = 0). For α ∈ 𝔻 let a' = (a_2,…,a_L,α) and
D_W(a,α) = T(a,α)+V_W(a')−V_W(a).

**Lemma 4.3.** (i) If g has the first L+1 parameters (a,α), then D_W(a,α) ≤ 𝓔(g)−V_W(a), with equality if the first Schur iterate of g is f_{a'}. (ii) For every compact K ⊂ 𝔻^L there are c, C, δ > 0 such that for a ∈ K
c|α−Ψ_W(a)|² ≤ D_W(a,α) for all α ∈ 𝔻, and D_W(a,α) ≤ C|α−Ψ_W(a)|² if |α−Ψ_W(a)| ≤ δ.

*Proof.* (i) By (4.1), 𝓔(g) = T(a,α)+𝓔(g_1), g_1 has the first L parameters a', so 𝓔(g_1) ≥ V_W(a').
(ii) Let N be the polynomial without zeros in |z| < 1 with |N|² = W on |z| = 1, N(0) > 0. Two Schur functions with the same first L parameters a and next parameters α, α̃ satisfy: their difference is κ(a)(α−α̃)z^L+O(z^{L+1}), κ(a) = ∏(1−|a_j|²).
*Lower bound.* Take g with the first iterate f_{a'}. By (i) and (4.2), D_W(a,α) = 𝓔(g)−V_W(a) ≥ ∫|N(g−f_a)|²dm ≥ |coefficient of z^L of N(g−f_a)|² = N(0)²κ(a)²|α−Ψ_W(a)|².
*Upper bound.* Write A = A_{B(a)}. The function N/A is analytic near the closed disk (each zero of A on |z| = 1 is a zero of N, because |N|² = W ≤ |A|²), and |N/A|² = W/|A|² = 1−|f_a|² on the circle. Let g = f_a+τz^LN²/A² with τN(0)²/A(0)² = κ(a)(α−Ψ_W(a)). On K, A(0) is bounded (B(a) is), so |τ| ≤ C|α−Ψ_W(a)|; let δ be so small that |τ| ≤ 1/4. On the circle |g−f_a| = |τ|(1−|f_a|²) ≤ ½(1−|f_a|), so |g| ≤ 1: g is a Schur function, and it has the first L+1 parameters (a,α). On the segment ξ_t = f_a+t(g−f_a) we have 1−|ξ_t|² ≥ 1−|ξ_t| ≥ ½(1−|f_a|) ≥ ¼(1−|f_a|²), and the second derivative of φ in the direction ξ is ≤ 4|ξ|²/(1−|ξ_t|²)². So, a.e. on the circle, φ(g)−φ(f_a)−2Re{conj(f_a)(g−f_a)}/(1−|f_a|²) ≤ 2|g−f_a|²·16/(1−|f_a|²)² = 32|τ|². Multiply by W and integrate; the linear term gives 0 as in Lemma 4.1. So D_W(a,α) ≤ 𝓔(g)−V_W(a) ≤ 32W_0|τ|² ≤ C|α−Ψ_W(a)|². ∎

**Theorem G (= Claim G).** ∫W log w dm > −∞ if and only if α_n → 0 and Σ_n|α_{n+L}−Ψ_W(α_n,…,α_{n+L−1})|² < ∞.

*Proof.* Put a_n = (α_n,…,α_{n+L−1}); then (a_n)' (with α = α_{n+L}) is a_{n+1}, and
(4.4) Σ_{j=n_0}^{n−1}D_W(a_j,α_{j+L}) = Σ_{j=n_0}^{n−1}T(α_j,…,α_{j+L})+V_W(a_n)−V_W(a_{n_0}).
*Necessity.* If ∫W log w dm > −∞, then w > 0 a.e. (W > 0 a.e.), and Rakhmanov's theorem (E. A. Rakhmanov, Math. USSR Sb. 46 (1983), 105–117: w > 0 a.e. on the unit circle implies α_n → 0) gives α_n → 0. So all a_n lie in one compact set K ⊂ 𝔻^L. By 4.1 and (4.1) all 𝓔(f_n) are finite, and 𝓔(f_n) ≥ V_W(a_n). Hence the left side of (4.4) with n_0 = 0 equals 𝓔(f_0)−𝓔(f_n)+V_W(a_n)−V_W(a_0) ≤ 𝓔(f_0)−V_W(a_0) for all n, and the lower bound in Lemma 4.3 gives Σ|α_{n+L}−Ψ_W(a_n)|² < ∞.
*Sufficiency.* Let α_n → 0 and let the sum be finite. Again all a_n are in a compact set K; choose n_0 with |α_{n+L}−Ψ_W(a_n)| ≤ δ(K) for n ≥ n_0. By Lemma 4.3, Σ_{n≥n_0}D_W(a_n,α_{n+L}) =: S < ∞. For n > n_0 let g^{(n)} be the Schur function with the parameters α_{n_0},…,α_{n−1} followed by the parameters of f_{a_n}; its (n−n_0)-th iterate is f_{a_n}. By (4.1) and (4.4), 𝓔(g^{(n)}) = Σ_{j=n_0}^{n−1}T(α_j,…,α_{j+L})+V_W(a_n) = Σ_{j=n_0}^{n−1}D_W(a_j,α_{j+L})+V_W(a_{n_0}) ≤ S+V_W(a_{n_0}). (The parameters α_{n_0},…,α_{n+L−1} are common to g^{(n)} and f_{n_0}.) The Taylor coefficients of g^{(n)} converge to those of f_{n_0} and |g^{(n)}| ≤ 1, so g^{(n)} → f_{n_0} weakly in L²(m). 𝓔 is a convex functional on {g ∈ L²(m): |g| ≤ 1 a.e.} (φ is convex), lower semicontinuous in the norm by Fatou's lemma, hence weakly lower semicontinuous. So 𝓔(f_{n_0}) ≤ S+V_W(a_{n_0}) < ∞, by (4.1) 𝓔(f_0) < ∞, and by 4.1 ∫W log w dm > −∞. ∎

*Remarks.* (1) Together with Lemma 4.2 this is the whole Claim G. (2) D_W(a,Ψ_W(a)) = 0: the first Schur iterate of f_B is f_{B_1} with B_1 = (B−a_1A_B)/(z√(1−|a_1|²)), A_{B_1} = (A_B−conj(a_1)B)/√(1−|a_1|²), so there is no term g on the circle. (3) No smallness is needed: Lemma 4.3 holds on all compact subsets of 𝔻^L.

## Section 5. Claim C

Let C_• = {ρ ∈ 𝒫: ρ ≥ 0 on [−2,2]} ⊃ C_+.

**Lemma 5.1.** For s in a neighbourhood 𝒰^• of s_0 there is a unique minimizer σ_s^• of F⁰ among the probability measures carried by [−2,2] with first coefficients s. It has the form σ_s^• = (A/ρ_s^•)σ_0+Σ_zτ_zδ_z, ρ_s^• ∈ C_•, z ∈ [−2,2] zeros of ρ_s^•, τ_z ≥ 0. ρ_s^• → A, σ_s^• → σ_0 weakly as s → s_0, and s ↦ V^•(s) := F⁰(σ_s^•), s ↦ Ψ_A^•(s) are continuous on 𝒰^•, V^•(s_0) = 0, Ψ_A^•(s_0) = (0,1).

*Proof.* If σ is carried by [−2,2] and ρ ∈ C_•∖{0}, then (2.1) holds with the same proof, and ∫ρ dσ^s ≥ 0 because σ^s is carried by [−2,2]. So Lemma 2.1 remains true with C_•, measures carried by [−2,2], and z ∈ [−2,2]; in the uniqueness part ρ has at most 2k different zeros in [−2,2], and the moments of order ≤ 2k−1 determine the masses. Lemma 2.2 remains true with C_• (again ∫ρ dσ_0 ≥ 2c_0‖ρ‖ on this closed cone, and the pair (σ_0,A) is special). In Lemma 2.3 the functional ℓ is ≥ 0 on C_•; now E_• = {h ↦ h(x): x ∈ [−2,2]} is compact and takes the value 1 at h = 1, so ℓ = Σ_jτ_jh(x_j) with x_j ∈ [−2,2]; there is no term at infinity, and no condition on the degree of ρ_s^• is needed. The weak continuity of s ↦ σ_s^• follows as in Theorem A (all measures live on [−2,2]). ∎

**Theorem C (= Claim C).** If p_n → 1, q_n → 0 and Σ_n|(q_{n+k},p_{n+k+1})−Ψ_A^•(s_n)|² < ∞, then Λ_A(J) < ∞.

*Proof.* J ∈ 𝒥 by 1.2. Put D^•(s,u) = T(s,u)+V^•(s')−V^•(s).
*Claim: D^•(s,u) ≤ C|u−Ψ_A^•(s)|² near the free state.* Let χ = min(1,A/ρ_s^•) and f_{s,v} = χ(v_1P_{2k+1}+v_2P_{2k+2}+κ_{s,v}), |v| ≤ 1, with the polynomial κ_{s,v} of degree ≤ 2k+2 chosen as in Step 2 of Lemma 3.4 (this uses only ρ_s^• → A; the term 4P_{2k+4} and (3.4) are not needed). By Steps 3 and 4 there, with σ_s^•, ρ_s^• in place of σ_s, ρ_s, there is σ = σ_s^•+εf_{s,v}σ_0 with |v| = 1, ε ≤ C|u−Ψ_A^•(s)|, such that σ is a probability measure carried by [−2,2] with a density > 0 a.e. on [−2,2], with first coefficients (s,u), and F⁰(σ)−V^•(s) ≤ C|u−Ψ_A^•(s)|². The spectrum of J_σ is [−2,2]; J_σ^{(1)} is a compression of J_σ, so its spectrum is in [−2,2] too. Hence Eig(J_σ) = 0, and the spectral measure σ_1 of J_σ^{(1)} is carried by [−2,2] and has the first coefficients s', so F⁰(σ_1) ≥ V^•(s'). By (1.5), D^•(s,u) = F⁰(σ)−F⁰(σ_1)+V^•(s')−V^•(s) ≤ F⁰(σ)−V^•(s). This proves the claim.
*End.* Choose n_0 such that the claim applies to all (s_j,u_j), j ≥ n_0; then Σ_{j=n_0}^{n−1}D^•(s_j,u_j) ≤ C' for all n > n_0. (D^• may be negative; only the upper bound is used.) Let J_n be the matrix with the entries q_{n_0},p_{n_0+1},…,q_{n+k−1},p_{n+k}, continued by the matrix J^•_{s_n} of σ^•_{s_n}: J_n^{(n−n_0)} = J^•_{s_n}. This matrix has spectrum [−2,2], so Λ_A(J^•_{s_n}) = V^•(s_n), and by Lemma 1.2
Λ_A(J_n) = Σ_{j=n_0}^{n−1}T(s_j,u_j)+V^•(s_n) = Σ_{j=n_0}^{n−1}D^•(s_j,u_j)+V^•(s_{n_0}) ≤ C'+V^•(s_{n_0}).
J_n ∈ 𝒥, sup‖J_n‖ < ∞, J_n → J^{(n_0)} entrywise. By Lemma 1.3(b) Λ_A(J^{(n_0)}) < ∞, and by Lemma 1.2 Λ_A(J) < ∞. ∎

## Section 6. Claim D

**D(1).** Let s ∈ 𝒰 (or any state for which σ_s exists) and ρ_s = r∏_{i≤k}(x−λ_i)(x−conj λ_i), different λ_i ∈ ℂ_+. ρ_s has no real zeros, so σ_s = (A/ρ_s)σ_0, ρ_sσ_s = ν. Extend L_s to complex polynomials of degree ≤ 2k. Then L_s(ρ_s) = ∫dν = ν_0, and ρ_s/(λ_i−x) is a polynomial of degree 2k−1 with L_s(ρ_s/(λ_i−x)) = ∫dν(x)/(λ_i−x) = K_A(λ_i).
*These equations determine ρ_s:* let ρ = r∏(x−λ_i)(x−conj λ_i), r > 0, different λ_i ∈ ℂ_+, with L_s(ρ) = ν_0, L_s(ρ/(λ_i−x)) = K_A(λ_i), i ≤ k. The functional ℓ(h) = L_s(h)−∫(h/ρ)dν (deg h ≤ 2k) vanishes at ρ and ρ/(λ_i−x), and, by conjugation, at ρ/(conj λ_i−x). These 2k+1 polynomials are linearly independent (divide by ρ: the functions 1, 1/(λ_i−x), 1/(conj λ_i−x) have different poles), so ℓ = 0. Hence (A/ρ)σ_0 is a probability measure of the special form with first coefficients s, and ρ = ρ_s by Lemma 2.1. ∎

**D(2).** ρ_s vanishes at the point masses of σ_s, so ρ_sσ_s = ν and Σ_iρ_ic_{i+j} = ∫x^jρ_sdσ_s = ∫x^jdν = ν_j for all j ≥ 0. ∎ (For j = 1, 2 this gives c_{2k+1}, c_{2k+2}, and then Ψ_A(s) by (3.2).)

**D(3).** *Statement proved here (for all A, also with A(2) = 0 or A(−2) = 0): Ψ_A is differentiable at s_0, and in the coordinates dj its derivative maps (x_1,…,x_{2k}) to (x_{2k+1},x_{2k+2}), the continuation by b(S)x = 0.*

*The polynomial b.* Write A = B², B = ∏(x−x_i)^{m_i} monic of degree k with zeros in [−2,2], and b(ζ) = ζ^kB(ζ+1/ζ) = Σ_{i=0}^{2k}b_iζ^i, b_{2k} = 1. Then |b(e^{iφ})|² = A(2cos φ). Any real polynomial with this property is ±ζ^jb(ζ) (j ≥ 0): b(ζ)b(1/ζ) = A(ζ+1/ζ) has zeros only on |ζ| = 1, besides 0; the zeros of a real polynomial are symmetric to ℝ, so ζ_0 (|ζ_0| = 1) has in b(ζ) and b(1/ζ) the same order. So the recursion b(S)x = 0 is well defined.

*First order perturbation.* For bounded J with first coefficients near the free ones, ∫P_jdσ is a polynomial in the entries number 1,…,j of J, and
(6.1) ∫P_jdσ = dj_j+O(|(dj_1,…,dj_j)|²), j ≥ 1.
Indeed for |ζ| small −m(z) = Σ_{j≥0}ζ^{j+1}∫P_jdσ; the first variation of m at J_0 in the direction δJ is −⟨δJ ψ,ψ⟩ with ψ = (J_0−z)^{−1}e_0, ψ_n = −ζ^{n+1}, i.e. −Σ_nq_nζ^{2n+2}−2Σ_{n≥1}(p_n−1)ζ^{2n+1} = −Σ_{j≥1}dj_jζ^{j+1}.

*Set-up.* Let s_n → s_0, s_n ≠ s_0, ε_n = |dj(s_n)|, dj(s_n)/ε_n → (x_1,…,x_{2k}). Write σ_n = σ_{s_n} = w_nσ_0+σ_n^s, ρ_n = ρ_{s_n}, w_n = A/ρ_n, κ_n = A−ρ_n, θ_n(h) = ε_n^{−1}(∫h dσ_n−∫h dσ_0). I show: along a subsequence θ_n(h) → θ(h) for all polynomials h, and
(6.2) θ(1) = 0, θ(P_j) = x_j (1 ≤ j ≤ 2k), θ(Bh) = ∫hκ_1dσ_0 for all polynomials h, with a polynomial κ_1 of degree ≤ k.

*Step 1 (energy).* E_n := ∫G(w_n)dν+∫A dσ_n^s ≤ Cε_n². Indeed by (2.1) with ρ = A, E_n = F⁰(σ_n)−Φ_{s_n}(A). Let f_n = Σ_{j=1}^{2k}L_{s_n}(P_j)P_j; by (6.1) |f_n| ≤ Cε_n on [−2,2]. For large n, σ̃_n = (1+f_n)σ_0 is a probability measure with the moments of s_n up to the order 2k, so by minimality and again (2.1), E_n ≤ F⁰(σ̃_n)−Φ_{s_n}(A) = ∫G(1+f_n)dν ≤ ∫f_n²dν ≤ Cε_n².

*Step 2 (κ_n = O(ε_n)).* Let I ⊂ [−2,2] be an interval without zeros of A. For large n, |w_n−1| ≤ 1/2 on I, w_n−1 = κ_n/ρ_n and G(w_n) ≥ ¼(w_n−1)² there. So ∫_Iκ_n²dσ_0 ≤ C∫G(w_n)dν ≤ Cε_n², and ‖κ_n‖ ≤ Cε_n (all norms on 𝒫 are equivalent). Along a subsequence κ_n/ε_n → κ ∈ 𝒫.

*Step 3 (θ exists).* θ_n(1) = 0, θ_n(P_j) = L_{s_n}(P_j)/ε_n → x_j for 1 ≤ j ≤ 2k by (6.1). For a polynomial q, since Aσ_0 = ν = ρ_nσ_n, θ_n(Aq) = ε_n^{−1}∫(A−ρ_n)q dσ_n = ∫(κ_n/ε_n)q dσ_n → ∫κq dσ_0 (σ_n → σ_0 weakly, Theorem A). Division with remainder by A (degree 2k) shows that θ_n(h) converges for every polynomial h.

*Step 4 (the formula for θ(Bh)).* Let g_n = B(w_n−1)1_{w_n≤2}/ε_n and β_n = (w_n−1)1_{w_n>2}σ_0+σ_n^s ≥ 0; then θ_n(Bh) = ∫g_nh dσ_0+ε_n^{−1}∫Bh dβ_n. We have ∫g_n²dσ_0 = ε_n^{−2}∫_{w_n≤2}(w_n−1)²dν ≤ 4E_n/ε_n² ≤ C, and ∫B²dβ_n = ∫_{w_n>2}(w_n−1)dν+∫A dσ_n^s ≤ 4E_n ≤ Cε_n². Moreover β_n(ℝ) → 0: for δ > 0 and large n, {w_n > 2} and supp σ_n^s lie in the closed δ-neighbourhood Z_δ of the zero set of A, so limsup β_n(ℝ) ≤ limsup σ_n(Z_δ) ≤ σ_0(Z_δ), which tends to 0 as δ → 0. By Cauchy–Schwarz ε_n^{−1}|∫Bh dβ_n| ≤ C_h(ε_n^{−2}∫B²dβ_n)^{1/2}β_n(ℝ)^{1/2} → 0. Passing to a subsequence, g_n → g weakly in L²(σ_0), so θ(Bh) = ∫gh dσ_0. Away from the zeros of A, g_n = Bκ_n/(ε_nρ_n) → Bκ/A = κ/B locally uniformly; hence g = κ/B ∈ L²(σ_0). If κ ≢ 0 had at x_i a zero of order < m_i, then |κ/B|²√(4−x²) ≥ c|x−x_i|^{−3/2} near x_i in [−2,2] (the worst case is x_i = ±2), which is not integrable. So B divides κ, and g = κ_1 := κ/B is a polynomial of degree ≤ k. This proves (6.2).

*Step 5 (recursion).* For l ≥ k+1, θ(BP_l) = ∫P_lκ_1dσ_0 = 0. Since xP_l = P_{l+1}+P_{l−1}, we have BP_l = Σ_{i=0}^{2k}b_iP_{l−k+i} for l ≥ k. For l = k+1, k+2: Σ_ib_iθ(P_{1+i}) = 0 = Σ_ib_iθ(P_{2+i}). As b_{2k} = 1, the numbers x_{2k+i} := θ(P_{2k+i}), i = 1, 2, are the continuation of (x_1,…,x_{2k}) by b(S)x = 0. They do not depend on the subsequence, so ε_n^{−1}∫P_{2k+i}dσ_n → x_{2k+i} for the whole sequence. Let y_n = (dj_{2k+1},dj_{2k+2}) = (q*,2(p*−1)) for (q*,p*) = Ψ_A(s_n); y_n → 0 by continuity. (6.1) gives y_n = ε_n(x_{2k+1},x_{2k+2})+o(ε_n)+O(ε_n²+|y_n|²); hence |y_n| ≤ Cε_n and y_n = ε_n(x_{2k+1},x_{2k+2})+o(ε_n). As the sequence s_n was arbitrary, this is the differentiability with the derivative stated. ∎

**D(4).** A = x², k = 1, s = (q,p_1), π = p_1²−1, R = (q²+π²)^{1/2} → 0. ν_0 = 1, ν_1 = 0, ν_2 = ∫x⁴dσ_0 = 2; c_1 = q, c_2 = p_1²+q² = 1+π+q². By Theorem A, ρ_s = r|x−λ|², λ = λ_1+iλ_2, λ_2 ≥ 0, r > 0, and r → 1, λ → 0 as R → 0. If λ_2 = 0, then λ = 0 (integrability of A/ρ_s), σ_s = σ_0/r+(1−1/r)δ_0 and q = 0, 1/r = c_2 = 1+π, π ≤ 0.

*Equations.* K_A(λ) = ∫x²dσ_0/(λ−x) = λ²ζ(λ)−λ, with ζ(λ) = −i√(1−λ²/4)+λ/2 for λ ∈ ℂ_+ near 0 (the root with |ζ| < 1). If λ_2 > 0, D(1) gives r(λ̄−q) = λ²ζ(λ)−λ (as ρ_s/(λ−x) = −r(x−λ̄)) and L_s(ρ_s) = 1. In real form:
(6.3) r(λ_1−q) = −λ_1+2λ_1λ_2+O(|λ|³);
(6.4) (r−1)λ_2 = λ_1²(1+O(λ_1²))−λ_2²+O(λ_2|λ|²);
(6.5) 1/r = 1+π+q²−2λ_1q+|λ|².
Proof of (6.3), (6.4): let f(λ) = λ²√(1−λ²/4), a power series with real coefficients, f(λ) = λ²+f_2(λ), f_2 = O(|λ|⁴), f_2' = O(|λ|³). Then λ²ζ(λ) = −if(λ)+λ³/2. The real part is Im f+½Re λ³ = 2λ_1λ_2+O(|λ|³). The imaginary part is −Re f+½Im λ³, where Re f(λ) = f(λ_1)−λ_2²+O(λ_2|λ|³) (mean value theorem for f_2), f(λ_1) = λ_1²(1+O(λ_1²)), and Im λ³ = O(λ_2|λ|²). (6.5) is L_s(ρ_s) = r(c_2−2λ_1c_1+|λ|²) = 1. For λ_2 = 0 (λ = 0, q = 0, 1/r = 1+π) the three equations hold too.

*First order.* (6.5): |r−1| ≤ C(R+|λ|²). (6.3): |λ_1| ≤ C(R+|λ|²). (6.4): λ_2² ≤ Cλ_1²+|r−1|λ_2+Cλ_2|λ|². So |λ|² ≤ C(R+|λ|²)²+C(R+|λ|²)|λ|, and as λ → 0, |λ| ≤ CR. Then r−1 = −π+O(R²), λ_1 = q/2+O(R²), and by (6.4) λ_2²−πλ_2−q²/4 = O(R³), i.e. (λ_2−π/2)² = R²/4+O(R³). So λ_2 = (π+R)/2+O(R²) or λ_2 = (π−R)/2+O(R²). *The second case is impossible for small R > 0.* By (6.4), λ_2(λ_2+r−1+O(|λ|²)) = λ_1²(1+O(λ_1²)) ≥ 0, and λ_2 > 0, so λ_2 ≥ 1−r−O(R²) = π−O(R²). If λ_2 = (π−R)/2+O(R²), this gives π+R ≤ O(R²), hence λ_2 = −R+(π+R)/2+O(R²) = −R+O(R²) < 0, a contradiction. For λ_2 = 0 we have q = 0, π = −R, and the first formula is exact. In all cases
(6.6) λ_2 = (π+R)/2+O(R²), |λ|² = λ_1²+λ_2² = q²/2+πλ_2+O(R³) = ½R(R+π)+O(R³).

*Second order.* (6.5): 1/r = 1+π+½R(R+π)+O(R³) (since 2λ_1q = q²+O(R³)). (6.3): λ_1(1+r−2λ_2) = rq+O(R³), with 1+r−2λ_2 = 2−2π−R+O(R²), r = 1−π+O(R²): λ_1 = (q/2)(1+R/2)+O(R³).

*Moments.* D(2) with j = 1, 2 and (6.6):
c_3 = 2λ_1c_2−|λ|²c_1 = q(1+R/2)(1+π)+O(R³) = q(1+π+R/2)+O(R³);
c_4 = ν_2/r+2λ_1c_3−|λ|²c_2 = 2+2π+R(R+π)+q²−½R(R+π)+O(R³) = 2+2π+q²+½R(R+π)+O(R³).
On the other side, with Je_0 = qe_0+p_1e_1 and J²e_0 = (q²+p_1²)e_0+p_1(q+q_1)e_1+p_1p_2e_2,
c_3 = q³+2qp_1²+p_1²q_1, c_4 = (q²+p_1²)²+p_1²(q+q_1)²+p_1²p_2².
*Result for q_1:* (1+π)q_1 = c_3−2q(1+π)−q³ = q(−1−π+R/2)+O(R³); multiply by (1+π)^{−1} = 1−π+O(R²): q_1 = −q(1−R/2)+O(R³).
*Result for p_2:* q+q_1 = O(R²), so (1+π)p_2² = c_4−(1+π+q²)²+O(R⁴) = 2+2π+q²+½R(R+π)−1−2π−π²−2q²+O(R³) = 1−R²+½R(R+π)+O(R³) = 1+½πR−½R²+O(R³). Multiply by (1+π)^{−1} = 1−π+π²+O(R³):
p_2²−1 = −π+π²+½πR−½R²+O(R³) = −π(1−R/2)+½(π²−q²)+O(R³), because R² = q²+π². ∎

## Section 7. What is used from outside, numerical checks

*Theorems quoted:* Weyl's theorem on the essential spectrum; Fejér–Riesz; Geronimus' theorem (Schur parameters = Verblunsky coefficients); invariance of domain; Denisov–Rakhmanov (only for "Λ_A(J) < ∞ ⟹ p_n → 1, q_n → 0" in Claim B); Rakhmanov (only for "⟹ α_n → 0" in Claim G). The two quoted convergence theorems were compared with the abstracts and statements of the published papers (Denisov states his theorem for the interval [−1,1]; here it is rescaled by the factor 2). Everything else is proved above. Nothing from the papers [I]–[III] is used.

*Numerical checks (small programs, not needed for the proofs):* (1.5) for A = (x−2)², x², x²(x+2)², (x−2)⁴(x+1)² and three random matrices each: difference of the two sides ≤ 3·10^{−5}, the size of the quadrature error at the jumps of 1_{m>0}. (3.5) for k = 1: for A = x² in closed form with 40 digits, 900 random pairs (s,u) at distance 0.1, 0.01, 0.001 from the free state: D/|u−Ψ_A(s)|² lies between 0.489 and 2.22; for A = (x−2)² by quadrature, 450 random pairs at distance 0.1, 0.03, 0.01, about half of them with s in the region with an eigenvalue: D/(|u−Ψ_A(s)|²+g_A(s')) ≥ 0.24 and D/(|u−Ψ_A(s)|²+g_A(s)) ≤ 8.9. D(4): the errors divided by R³ stay ≤ 0.26 (q_1) and ≤ 0.98 (p_2²−1) for R = 0.1, …, 0.001 in nine directions. D(3) for A = (x−2)² (a case with A(2) = 0, outside the statement of the claim): max over 24 directions of |Ψ_A(s)−linear part|/|s−s_0| is 1.34, 0.69, 0.34 for |s−s_0| = 10^{−2}, 10^{−3}, 10^{−4}; it tends to 0, but slowly (about like |s−s_0|^{1/3}).
