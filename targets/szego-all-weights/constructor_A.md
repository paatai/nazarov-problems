Curated by Paata Ivanisvili

# N149, all weights: an exact local condition, and the classification of the weights with an ℓ^p characterization (constructor A)

Problem: N149, problems/N149-jacobi-counterpart-of-simon-s-higher-order-szeg/problem.tex. Started 2026-12-29 17:42 PT, this version 2026-12-29 19:12 PT.

**Status: PROVED (not audited).** For every polynomial A ≥ 0 and every J in the class of the sheet (eigenvalues outside [−2,2] allowed, no a priori assumption on the coefficients) we give an exact condition for Λ_A(J) < ∞: the sequence of pairs (q_n,p_{n+1}) satisfies, up to an error in ℓ², an explicit nonlinear recursion (its linear part is (r2) if A(2)A(−2) ≠ 0); if A(2)A(−2) = 0, one more series of explicit nonnegative terms has to converge (Theorem II.11). The same is proved on the circle for every weight (Theorem I.3). We also determine all weights for which "(r2) and dj ∈ ℓ^r" is a characterization (Theorem III.1); in particular it is one for A = (2−x)⁴ with r = 6. *Not claimed:* that for A(2)A(−2) = 0 the second series can be omitted; explicit ℓ^p-type forms of the condition for interior zeros of multiplicity ≥ 6.

## Claims

*Setting (line).* J: half-line Jacobi matrix with the entries q_0, p_1, q_1, p_2, … (Je_n = p_ne_{n−1}+q_ne_n+p_{n+1}e_{n+1}, p_n > 0), σ the spectral measure of e_0, J^{(1)} the matrix without the first row and column. 𝒥: spectrum [−2,2] ∪ X, X accumulating at most at ±2. A ≥ 0 a polynomial, F_A(y) = |∫_{±2}^yA(x)√(x²−4)dx| for ±y > 2, dν = (1/2π)A(x)√(4−x²)dx on [−2,2],
Λ_A(J) = Σ_{y∈X}F_A(y)+∫_{−2}^2log(√(4−x²)/(2πσ'(x)))dν(x) ∈ (−∞,∞].
Replacing A by the monic polynomial with the zeros of A in [−2,2] (with multiplicities) does not change the condition Λ_A(J) < ∞ (Lemma II.0). So let A be monic with all zeros in [−2,2], deg A = 2k.
dj_{2n} = 2(p_n−1) (n ≥ 1), dj_{2n+1} = q_n (n ≥ 0), dj_j = 0 (j ≤ 0). b: real polynomial with A(2cos φ) = |b(e^{iφ})|²; (r2): b(S)dj ∈ ℓ²(ℤ), (Sx)_j = x_{j+1}.

**Claim 1 (Prop. II.5, Theorem II.11).** For s = (q_0,p_1,…,q_{k−1},p_k) in a neighbourhood 𝒰 of the free state (0,1,…,0,1) there is exactly one probability measure of the form
σ_s = (1/2π)A(x)√(4−x²)/ρ_s(x)dx|_{[−2,2]}+Σ_zτ_zδ_z, ρ_s a polynomial of degree 2k, ρ_s ≥ 0 on ℝ, z real zeros of ρ_s, τ_z ≥ 0,
whose Jacobi matrix J_s has the first coefficients s. It is the unique minimizer of ∫log(√(4−x²)/(2πσ'))dν among all probability measures with compact support and these coefficients. Let Ψ_A(s) = (q_k,p_{k+1}) of J_s, and g_A(s) = Σ_bF_A(b)−Σ_aF_A(a) ≥ 0, b (a) the eigenvalues of J_s (J_s^{(1)}) outside [−2,2]. Ψ_A is continuous. For J ∈ 𝒥:
Λ_A(J) < ∞ ⟺ p_n → 1, q_n → 0, Σ_n|(q_{n+k},p_{n+k+1})−Ψ_A(s_n)|² < ∞ and Σ_ng_A(s_n) < ∞, s_n = (q_n,p_{n+1},…,q_{n+k−1},p_{n+k})
(sums over large n). If A(2) ≠ 0 ≠ A(−2), then g_A = 0 near the free state and the last condition is void.

**Claim 2 (Prop. II.9; local form).** There is an explicit function e(w) = t(w)+V(s'(w))−V(s(w)) of k+1 consecutive pairs with e ≥ 0, Λ_A(J) < ∞ ⟺ p_n → 1, q_n → 0, Σe(w_n) < ∞, and near the free window |y−Ψ_A(s)|² ≤ C(e(w)+g_A(s)), g_A(s') ≤ 96e(w), e(w) ≤ g_A(s)+C|y−Ψ_A(s)|².

**Claim 3 (Theorem II.12).** For every A the single condition p_n → 1, q_n → 0, Σ|(q_{n+k},p_{n+k+1})−Ψ^•_A(s_n)|² < ∞ is sufficient for Λ_A(J) < ∞, where Ψ^•_A is defined as Ψ_A, with measures carried by [−2,2] and ρ ≥ 0 on [−2,2] only.

**Claim 4 (Prop. II.13, II.14, II.15).** ρ_s and Ψ_A(s) are given by the algebraic system (9.2), (9.3); for one double zero by one equation (9.4), (9.5). If A(±2) ≠ 0, the linear part of the recursion at the free state is (r2). For A = x² the expansion is (11.1).

**Claim 5 (Theorem III.1).** There is r ∈ (0,∞) with [Λ_A(J) < ∞ ⟺ (r2) and dj ∈ ℓ^r] for all J ∈ 𝒥 iff A has (a) no zeros in [−2,2], or (b) only double zeros there, or (c) exactly the zeros 2 and −2 with equal multiplicities, or (d) only one zero there, at 2 or at −2, with multiplicity 4. In (b)–(d) r = multiplicity+2 is the only exponent.

**Claim 6 (Theorem III.9).** For A = (2−y)⁴: Λ_A(J) < ∞ ⟺ (S−1)⁴dj ∈ ℓ² and dj ∈ ℓ⁶ (J ∈ 𝒥), and H_A(x) is comparable to ‖(S−1)⁴x‖_2²+‖x‖_6⁶ for finitely supported small x.

**Claim 7 (Theorem I.3; circle).** Let W ≥ 0, W ≢ 0, be a trigonometric polynomial of degree ≤ L, L ≥ 1, w the density of the absolutely continuous part of a probability measure on |z| = 1 with infinite support, α its Verblunsky coefficients. For a polynomial B of degree ≤ L−1 let A_B be the polynomial of degree ≤ L without zeros in |z| < 1, A_B(0) > 0, |A_B|² = W+|B|² on |z| = 1. B ↦ (the first L Schur parameters of B/A_B) is a homeomorphism ℂ^L → 𝔻^L; let Ψ_W(a) be the next Schur parameter of B/A_B if a are the first L ones. Then ∫W log w dm > −∞ ⟺ α_n → 0 and Σ|α_{n+L}−Ψ_W(α_n,…,α_{n+L−1})|² < ∞.

## Claim ledger

| Claim | Status | Uses |
|---|---|---|
| 1, 2, 3 | [proved] | Denisov's theorem; semicontinuity of entropy (Killip–Simon) |
| 4 | [proved] | – |
| 5 | [proved, conditional on the quoted theorems of papers I–III of this project] | see IV.3 |
| 6 | [proved, conditional on lemmas of papers II, III] | see IV.3 |
| 7 | [proved] | Rakhmanov's and Geronimus' theorems |
| true value function has a cut locus if A(2)A(−2) = 0 | [formula proved, energies numerical] | II.8, Remark 2 |
| necessity of the one-term condition of Claim 3 for A(2)A(−2) = 0 | [open] | |

## Part I. The circle

### I.0 Setting

m is normalized Lebesgue measure on 𝕋 = {|z| = 1}. W ≥ 0 is a trigonometric polynomial, W ≢ 0, of degree ≤ L, L ≥ 1, W = Σ_{|j|≤L}W_jz^j. By Fejér–Riesz W = |D|² on 𝕋 with a polynomial D of degree ≤ L without zeros in 𝔻, D(0) > 0. Let μ be a probability measure on 𝕋 with infinite support, w the density of its absolutely continuous part, α = (α_n)_{n≥0} its Verblunsky coefficients. For a Schur function f (analytic, |f| ≤ 1 in 𝔻) which is not a finite Blaschke product let a_0, a_1, … ∈ 𝔻 be its Schur parameters, f_1 the Schur function with the parameters a_1, a_2, …, and

F(f) = −∫W log(1−|f|²)dm ∈ [0,∞].

From f = (a_0+zf_1)/(1+ā_0zf_1), 1−|f|² = (1−|a_0|²)(1−|f_1|²)/|1+ā_0zf_1|² a.e. on 𝕋 we get
(I.1) F(f) = h(a_0,…,a_L)+F(f_1), h = −W_0 log(1−|a_0|²)+2Re Σ_{j=1}^LW_{−j}γ_j,
where γ_j are the Taylor coefficients of log(1+ā_0zf_1) (bounded and analytic, value 0 at 0). γ_j depends only on a_0,…,a_j. So h is a real-analytic function on 𝔻^{L+1}, h(0) = 0.

### I.1 The minimizers

**Lemma I.1.** [proved] *For a polynomial B of degree ≤ L−1 let A_B be the polynomial of degree ≤ L without zeros in 𝔻 with A_B(0) > 0 and |A_B|² = W+|B|² on 𝕋, and f_B = B/A_B. (a) f_B is a Schur function, not a finite Blaschke product, and F(f) ≥ F(f_B)+∫W|f−f_B|²dm for every Schur function f with the same first L Schur parameters. (b) B ↦ (first L Schur parameters of f_B) is a homeomorphism of ℂ^L onto 𝔻^L. (c) If W(z̄) = W(z) and the parameters are real, then B, A_B are real.*

Proof. (a) A_B is outer, |f_B| ≤ 1 on 𝕋, so f_B is a Schur function; 1−|f_B|² = W/|A_B|² > 0 a.e. The function −log(1−|ω|²) on 𝔻 has the Hessian eigenvalues 2/(1−|ω|²) and 2(1+|ω|²)/(1−|ω|²)², both ≥ 2. So for ω, ω' ∈ 𝔻
−log(1−|ω'|²) ≥ −log(1−|ω|²)+2Re(ω̄(ω'−ω))/(1−|ω|²)+|ω'−ω|².
Put ω = f_B, ω' = f (if |f| = 1 on a set of positive measure, F(f) = ∞), multiply by W, use W/(1−|f_B|²) = |A_B|² and f̄_B|A_B|² = B̄A_B, and integrate (F(f_B) = ∫W log(1+|B|²/W)dm ≤ ∫|B|²dm < ∞):
F(f) ≥ F(f_B)+2Re∫B̄A_B(f−f_B)dm+∫W|f−f_B|²dm.
f−f_B vanishes at 0 to the order L, because the first L parameters determine the first L Taylor coefficients. B̄ has only the frequencies −(L−1),…,0. So B̄A_B(f−f_B) has only positive frequencies, and the middle integral is 0.
(b) A_B depends continuously on B: the coefficients are bounded for bounded B, a limit of such polynomials has no zeros in 𝔻 (Hurwitz; A_B(0)² = exp∫log(W+|B|²)dm is continuous and positive), and the factorization is unique. So the map is continuous. It is injective: if f_B, f_{B'} have the same first L parameters, (a) used twice gives ∫W|f_B−f_{B'}|²dm = 0, so f_B = f_{B'}, |A_B|² = W/(1−|f_B|²) = |A_{B'}|², A_B = A_{B'}, B = B'. It is proper: F(f_B) = ∫W log(1+|B|²/W)dm → ∞ for B → ∞, while by (a) F(f_B) ≤ F(f^{0}) with the Schur function f^0 with the parameters a_0,…,a_{L−1},0,0,…, and by (I.1) F(f^0) is bounded if (a_0,…,a_{L−1}) stays in a compact subset of 𝔻^L. By Brouwer's invariance of domain the image is open, by properness closed in 𝔻^L; so it is 𝔻^L, and the inverse is continuous. (c) Uniqueness. ∎

For s ∈ 𝔻^L let f^s be the function f_B with the first L parameters s, 𝒱(s) = F(f^s), and Ψ_W(s) the next parameter (index L) of f^s. 𝒱 and Ψ_W are continuous on 𝔻^L and vanish at 0. Let
(I.2) e_W(a_0,…,a_L) = h(a_0,…,a_L)+𝒱(a_1,…,a_L)−𝒱(a_0,…,a_{L−1}).

**Lemma I.2.** [proved] *For every ϱ < 1 there are c, C > 0 with c|a_L−Ψ_W(a_0,…,a_{L−1})|² ≤ e_W(a_0,…,a_L) ≤ C|a_L−Ψ_W(a_0,…,a_{L−1})|² for |a_0|,…,|a_L| ≤ ϱ.*
Proof. Let f̃ be the Schur function with the first parameter a_0 and f̃_1 = f^{(a_1,…,a_L)}, and f* = f^{(a_0,…,a_{L−1})}. By (I.1) e_W = F(f̃)−F(f*). Both functions have the first parameters a_0,…,a_{L−1}. The Taylor coefficient of order L of a Schur function is ∏_{i<L}(1−|a_i|²)·a_L plus a function of a_0,…,a_{L−1}; so f̃−f* = z^Lg with g(0) = σ := ∏_{i<L}(1−|a_i|²)·(a_L−Ψ_W(a_0,…,a_{L−1})).
*Lower bound.* By Lemma I.1(a) e_W ≥ ∫W|f̃−f*|²dm = ∫|Dg|²dm ≥ D(0)²|σ|² ≥ D(0)²(1−ϱ²)^{2L}|a_L−Ψ_W|².
*Upper bound.* By (I.1) and Lemma I.1(a) for f̃_1, f̃ minimizes F among all Schur functions with the first L+1 parameters a_0,…,a_L. Write f* = B/A. For the parameters in question B is bounded, so |A|² = W+|B|² ≤ C_1 on 𝕋 and 1−|f*|² = W/|A|² ≥ W/C_1. Let f = f*+σz^LD²/D(0)². On 𝕋 |f−f*| = |σ|W/D(0)². So there is σ_0 > 0 such that for |σ| ≤ σ_0 1−|ω|² ≥ W/(2C_1) for all ω on the segment from f*(z) to f(z). Then f is a Schur function, its first L Taylor coefficients are those of f*, the next one is that of f̃; so f has the first parameters a_0,…,a_L, and e_W ≤ F(f)−F(f*). By Taylor's formula and the bound 4/(1−|ω|²)² for the Hessian
W·(−log(1−|f|²)+log(1−|f*|²)−2Re(f̄*(f−f*))/(1−|f*|²)) ≤ C·W·W^{−2}·|σ|²W² ≤ C|σ|².
The integral of the linear term is 0, as in Lemma I.1. So e_W ≤ C|σ|² ≤ C|a_L−Ψ_W|². If |σ| > σ_0, then |a_L−Ψ_W| ≥ |σ| > σ_0, and e_W is bounded on the compact set |a_i| ≤ ϱ. ∎

### I.2 The theorem on the circle

**Theorem I.3.** [proved] *Let W ≥ 0, W ≢ 0, be a trigonometric polynomial of degree ≤ L, L ≥ 1, and w, α as in I.0. Then ∫W log w dm > −∞ if and only if α_n → 0 and*
(I.3) Σ_{n≥0}|α_{n+L}−Ψ_W(α_n,…,α_{n+L−1})|² < ∞.

Proof. By Geronimus' theorem the Schur function f_0 with the parameters α_0, α_1, … is the Schur function of μ, and w = (1−|f_0|²)/|1−zf_0|² a.e. Since Re(1−zf_0) > 0 in 𝔻, log|1−zf_0| ∈ L¹(𝕋). So ∫W log w dm > −∞ iff F(f_0) < ∞. Let f_n be the n-th Schur iterate and s_n = (α_n,…,α_{n+L−1}).
"⇒" Let F(f_0) < ∞. Then |f_0| < 1 and w > 0 a.e. on 𝕋 (W has finitely many zeros), so α_n → 0 by Rakhmanov's theorem. By (I.1) F(f_n) < ∞, and by Lemma I.1(a) F(f_n) ≥ 𝒱(s_n). So for all N
Σ_{n<N}e_W(α_n,…,α_{n+L}) = F(f_0)−F(f_N)+𝒱(s_N)−𝒱(s_0) ≤ F(f_0)−𝒱(s_0).
Since sup_n|α_n| < 1, Lemma I.2 gives (I.3).
"⇐" Let α_n → 0 and (I.3). By Lemma I.2 Σe_W(α_n,…,α_{n+L}) < ∞. So Σ_{n<N}h(α_n,…,α_{n+L}) = Σ_{n<N}e_W−𝒱(s_N)+𝒱(s_0) is bounded in N. Let f^{(N)} have the parameters α_0,…,α_{N−1},0,0,…. By (I.1) F(f^{(N)}) is the sum of the h over the windows of this sequence; it differs from the last sum by at most L bounded terms. So F(f^{(N)}) ≤ C. The first N Taylor coefficients of f^{(N)} and f_0 agree, so f^{(N)} → f_0 weakly in L²(𝕋), and also in each L^{2j}. The functional g ↦ ∫WΣ_{j≤J}|g|^{2j}/j dm is convex and continuous on L^{2J}, so weakly lower semicontinuous; its value at f_0 is ≤ C. Let J → ∞: F(f_0) ≤ C. ∎

*Remarks.* 1. The condition α_n → 0 in "⇐" is needed only to have sup|α_n| < 1 and bounded 𝒱(s_n); the proof shows: if sup_n|α_n| < 1, then ∫W log w dm > −∞ iff (I.3). (Then α_n → 0 follows.) 2. *Linear part.* If s → 0, then B → 0, A_B → D =: Σd_iz^i. From A_Bf_B = B and deg B ≤ L−1 the Taylor coefficients φ_n of f_B satisfy Σ_iA_{B,i}φ_{L−i} = 0; and φ_n = a_n+O(|s|²). So
(I.4) Ψ_W(a_0,…,a_{L−1}) = −Σ_{i=1}^L(d_i/d_0)a_{L−i}+o(|s|).
If all zeros of W are on 𝕋, W = c∏(1−cos(θ−θ_k))^{m_k}, L = Σm_k, then the linear part of a_L−Ψ_W is, up to a constant factor, ∏_k(S−e^{−iθ_k})^{m_k}α. So (I.3) is Simon's quadratic condition with a nonlinear correction, and this correction replaces the ℓ^p conditions. 3. *Example.* W = 1−cos θ, L = 1: B = b, A_B = a_0'+a_1'z with a_0'a_1' = −½, a_0'^2+a_1'^2 = 1+|b|², and Ψ_W(a) = a/(1+|a|). (With y = 2a_0'^2 one finds (1−|a|²)y²−2y+1 = 0, y = 1/(1−|a|), Ψ_W(a) = a/(y(1−|a|²)).)
## Part II. The line

### II.0 Setting

A half-line Jacobi matrix J acts on ℓ²(ℤ_+) by Je_n = p_ne_{n−1}+q_ne_n+p_{n+1}e_{n+1} (no term with p_0), p_n > 0, q_n ∈ ℝ, bounded. σ is the spectral measure of e_0, m(λ) = ∫dσ(x)/(x−λ), J_0 the free matrix (p = 1, q = 0), σ_0 = (1/2π)√(4−x²)dx on [−2,2]. J^{(n)} is J without the first n rows and columns, so J^{(n)} has the coefficients q_n, p_{n+1}, q_{n+1}, …. 𝒥 is the class of all J with spectrum [−2,2] ∪ X, X ⊂ ℝ∖[−2,2] accumulating at most at ±2. For a polynomial A ≥ 0 on ℝ, A ≢ 0,

Λ_A(J) = F⁰(σ)+Σ_{y∈X}F_A(y), F⁰(σ) = ∫_{−2}^2 log(√(4−x²)/(2πσ'(x))) dν(x), dν = (1/2π)A(x)√(4−x²)dx on [−2,2],

F_A(y) = |∫_{±2}^y A(x)√(x²−4)dx| for ±y > 2; σ' is the density of the absolutely continuous part. F⁰(σ) ∈ (−∞,∞] is defined for every probability measure σ on ℝ, because log⁺s ≤ s: the negative part is at most ∫σ'A dx ≤ max_{[−2,2]}A. We write F_A(±2) = 0 and ν̄ = ν([−2,2]).

**Lemma II.0 (reduction).** [proved] *Write A = A_*A_1, where A_* is monic and contains all zeros of A in [−2,2] with their multiplicities, and A_1 has no zeros in [−2,2]. For J ∈ 𝒥: Λ_A(J) < ∞ iff Λ_{A_*}(J) < ∞.*
Proof. A_1 ≠ 0 on [−2,2] and A ≥ 0; all zeros of A_* have even multiplicity (A ≥ 0 on both sides of each real zero), so A_* ≥ 0 and A_1 > 0 on [−2−η,2+η] for some η > 0. There cA_* ≤ A ≤ CA_*. By the bound of the negative part, Λ_A(J) < ∞ iff ∫log⁺(√(4−x²)/(2πσ'))A√(4−x²)dx < ∞ and ΣF_A(y) < ∞. Both conditions are the same for A and A_*, because all but finitely many y ∈ X are in [−2−η,2+η], and there cF_{A_*} ≤ F_A ≤ CF_{A_*}. ∎

**From now on A is monic and all its zeros are in [−2,2]**; d = deg A = 2k, k ≥ 0. So A > 0 outside [−2,2], and φ(x) := A(x)√(x²−4) is increasing on (2,∞) and decreasing on (−∞,−2).

*Data.* The *data of length 2j* of J (or of σ) are (q_0,p_1,…,q_{j−1},p_j). With c_i = ∫x^idσ one has c_{2i−1} = p_1²⋯p_{i−1}²q_{i−1}+(polynomial in the earlier coefficients), c_{2i} = p_1²⋯p_i²+(…). So the data of length 2j and the moments (c_1,…,c_{2j}) determine each other, and both maps are real-analytic. The *free data* are q = 0, p = 1. A *state* is s = (q_0,p_1,…,q_{k−1},p_k) ∈ (ℝ×(0,∞))^k, the free state is s⁰. (k = 0: there is one state, the empty one.) A *window* is w = (q_0,p_1,…,q_k,p_{k+1}); we write
s(w) = (q_0,…,p_k), s'(w) = (q_1,p_2,…,q_k,p_{k+1}), y(w) = (q_k,p_{k+1}).

### II.1 Krein's function

For a probability measure σ on ℝ with compact support let ξ(x) = (1/π)lim_{ε↓0} arg m(x+iε) ∈ [0,1] (a.e. x), arg ∈ (0,π) in ℂ_+.

**Lemma II.1.** [proved] *(a) If supp σ ⊂ [−R,R], then ξ = 0 on (−∞,−R), ξ = 1 on (R,∞), and log(−λm(λ)) = ∫(ξ(x)−1_{x>0})dx/(x−λ) for λ ∈ ℂ∖[−R,R]. (b) Put χ_j = ∫x^j(1_{x>0}−ξ(x))dx. Then c_n = χ_{n−1}+Q_n(χ_0,…,χ_{n−2}) with polynomials Q_n; so (c_1,…,c_n) and (χ_0,…,χ_{n−1}) determine each other. (c) Every measurable ξ: ℝ → [0,1] with ξ = 1_{x>0} outside a compact set is the function of exactly one probability measure with compact support.*

Proof. (a) For x > R we have m(x) < 0, for x < −R m(x) > 0. In ℂ_+ let u = log m−log(−1/λ), both arguments in (0,π), and u_1(λ) = ∫(ξ−1_{x>0})dx/(x−λ). Im u and Im u_1 are bounded and harmonic and have the same boundary values π(ξ−1_{x>0}) a.e., since arg(−1/x) = π·1_{x>0}. So Im u = Im u_1, u−u_1 is a real constant, and it is 0 because u, u_1 → 0 for λ → i∞. By reflection the formula holds outside [−R,R]. (b) Expand: log(1+Σc_nλ^{−n}) = Σ_{j≥0}χ_jλ^{−j−1}. (c) Let m(λ) = −λ^{−1}exp(∫(ξ−1_{x>0})dx/(x−λ)). In ℂ_+ arg m is the Poisson integral of πξ, so it is in (0,π) (ξ is neither 0 a.e. nor 1 a.e.). So m is a Herglotz function, real-analytic outside a compact set of ℝ, and −λm(λ) → 1 at ∞. Hence m(λ) = ∫dσ/(x−λ) with a probability measure of compact support. It is determined by m. ∎

### II.2 The functional in terms of ξ

Let B(λ) = A(λ)√(λ²−4) on ℂ∖[−2,2], with the branch √(λ²−4) ~ λ at ∞; Φ' is the polynomial part of the Laurent series of B at ∞, deg Φ' = d+1, leading coefficient 1. (Φ is the polynomial of the sum rule of Nazarov–Peherstorfer–Volberg–Yuditskii.) On the upper side of [−2,2] B = iA√(4−x²); for real x, |x| > 2, B(x) = sgn(x)φ(x), φ(x) = A(x)√(x²−4) > 0. Let ξ_0 be Krein's function of σ_0. Since m_0(2cos θ+i0) = −e^{−iθ}, we have ξ_0(2cos θ) = 1−θ/π, sin πξ_0 = ½√(4−x²) and |m_0| = 1 on [−2,2], and ξ_0 = 1_{x>0} outside. For ξ as in Lemma II.1(c) put

Δ(x) = |ξ(x)−1_{x>0}| ∈ [0,1] (|x| > 2), D(ξ) = ∫_{|x|>2}φΔdx ∈ [0,∞), ℓ(ξ) = ∫_ℝ(ξ−ξ_0)Φ'dx, S(ξ) = ∫_{−2}^2 log(sin πξ_0/sin πξ)dν ∈ (−∞,∞].

ℓ and D are affine functions of ξ (Δ = 1−ξ on the right, Δ = ξ on the left), and S is convex. We also write D(σ), D(J).

**Lemma II.2.** [proved] *∫_{−2}^2 log|m(x+i0)|dν = ½ℓ(ξ)+½D(ξ).*

Proof. f = ξ−ξ_0 is bounded with compact support. By Lemma II.1(a) and |m_0| = 1, log|m(x+i0)| = p.v.∫f(y)dy/(y−x) for a.e. x ∈ [−2,2]. The Hilbert transform is skew-symmetric on L²(ℝ), and f and the density of ν are in L². So the left side is ∫f(y)κ(y)dy, κ(y) = p.v.∫dν(x)/(y−x). The function K(λ) = ∫dν(x)/(λ−x) is analytic off [−2,2], O(1/λ) at ∞, and K(y±i0) = κ(y)∓(i/2)A(y)√(4−y²) on (−2,2). The function ½(Φ'−B) has the same three properties: it is O(1/λ), and at y±i0 it is ½Φ'(y)∓(i/2)A√(4−y²). Both are bounded near ±2 (the density of ν is Hölder continuous and vanishes at ±2). So their difference is entire and vanishes at ∞; it is 0. Hence
(2.1) ∫dν(x)/(λ−x) = ½(Φ'(λ)−B(λ)),
κ = ½Φ' on [−2,2] and κ = ½(Φ'−B) outside. Outside, f = ξ−1_{y>0} and −fB = φΔ on both sides. This gives the claim. ∎

**Lemma II.3 (the two functionals).** [proved] *Let J have the measure σ (infinite support), J^{(1)} the measure σ_1, a = 2ν̄, and t(J) = −a log p_1−ℓ(ξ). Then, with values in (−∞,∞],*
(2.2) F⁰(σ) = S(ξ)−½ℓ(ξ)−½D(ξ),
(2.3) t(J)+F⁰(σ_1) = S(ξ)−½ℓ(ξ)+½D(ξ) = F⁰(σ)+D(ξ).
*t(J) is a real-analytic function t(w) of the window w of J, and t = 0 for the free window.*

Proof. A.e. on [−2,2] πσ' = Im m = |m|sin πξ, so √(4−x²)/(2πσ') = sin πξ_0/(|m|sin πξ), and (2.2) follows from Lemma II.2 (log|m| ∈ L¹(ν)). From −1/m = λ−q_0+p_1²m_1 we get p_1² Im m_1 = Im m/|m|², i.e. σ_1' = σ'/(p_1²|m|²) a.e. on [−2,2]. So F⁰(σ_1) = F⁰(σ)+∫log(p_1²|m|²)dν = F⁰(σ)+a log p_1+ℓ+D. This is (2.3). ℓ(ξ) is a linear combination of the numbers χ_j−χ_j(σ_0), j ≤ d+1, because deg Φ' = d+1; by Lemma II.1(b) these are polynomials in c_1,…,c_{d+2}, i.e. functions of the data of length d+2 = 2k+2. ∎

**Lemma II.4 (step rule for Λ_A).** [proved] *For J ∈ 𝒥: D(J) = Σ_bF_A(b)−Σ_aF_A(a) (convergent if the b and a are ordered as below), where b runs through the eigenvalues of J and a through those of J^{(1)} outside [−2,2]; J^{(1)} ∈ 𝒥 and Λ_A(J) = t(J)+Λ_A(J^{(1)}) in (−∞,∞].*

Proof. J^{(1)} ∈ 𝒥 since 0⊕J^{(1)} is a finite rank perturbation of J. On (2,∞) m is meromorphic and real, its poles are the eigenvalues of J, its zeros are the poles of m_1; it increases between two poles, and m(x) < 0 for large x. So the poles and zeros in (2,∞) are b_1 > a_1 > b_2 > a_2 > …, and ξ = 0 on the intervals (a_j,b_j), ξ = 1 on the rest of (2,∞); if there is no zero below b_j, put a_j = 2. So ∫_2^∞φΔdx = Σ_j(F_A(b_j)−F_A(a_j)), a series of terms ≥ 0 with sum ≤ F_A(b_1). The same holds on (−∞,−2). Hence ΣF_A(b) = D(J)+ΣF_A(a) in [0,∞], and with (2.3) Λ_A(J) = F⁰(σ)+D(J)+ΣF_A(a) = t(J)+F⁰(σ_1)+ΣF_A(a). ∎

### II.3 The entropy problem with given data

For a state s let L_s be the linear functional on 𝒫_d (real polynomials of degree ≤ d) with L_s(h) = ∫h dσ for the measures σ with the data s. 𝒞 = {ρ ∈ 𝒫_d: ρ ≥ 0 on ℝ} is a closed convex cone. For ρ ∈ 𝒞, ρ ≠ 0, let

𝒢_s(ρ) = ∫log(ρ/A)dν+ν̄−L_s(ρ).

**Proposition II.5.** [proved] *(a) F⁰(σ) ≥ 𝒢_s(ρ) for every probability measure σ with compact support and data s and every ρ ∈ 𝒞∖{0}. (b) 𝒢_s has exactly one maximizer ρ_s ∈ 𝒞; ρ_s and V(s) := max 𝒢_s depend continuously on s; ρ_{s⁰} = A, V(s⁰) = 0. (c) If deg ρ_s = d (this is so for s near s⁰), there is exactly one probability measure σ_s with data s and F⁰(σ_s) = V(s), namely*
(3.1) σ_s = (1/2π)·A(x)√(4−x²)/ρ_s(x) dx|_{[−2,2]}+Σ_zτ_zδ_z, *z the real zeros of ρ_s, τ_z ≥ 0.*
*(d) If s → s_* and deg ρ_{s_*} = d, then σ_s → σ_{s_*} weakly, and the supports stay in a compact set.*

Proof. (a) Let ν' = A√(4−x²)/2π. For t > 0 −log t ≥ 1−t, so −log(2πσ'/√(4−x²)) = log(ρ/A)−log(σ'ρ/ν') ≥ log(ρ/A)+1−σ'ρ/ν' a.e. on [−2,2]. Integrate with respect to ν: F⁰(σ) ≥ ∫log(ρ/A)dν+ν̄−∫_{−2}^2ρσ'dx, and ∫_{−2}^2ρσ'dx ≤ ∫ρdσ = L_s(ρ), as ρ ≥ 0.
(b) Every ρ ∈ 𝒞 is a sum of two squares of polynomials g of degree ≤ k, and L_s(g²) = ‖g(J)e_0‖² > 0 for g ≠ 0, because e_0, Je_0, …, J^ke_0 are linearly independent. By compactness L_s(ρ) ≥ c_s‖ρ‖ on 𝒞, with c_s > 0 locally uniformly in s. Since ∫log(ρ/A)dν ≤ ν̄log‖ρ‖+C, 𝒢_s(ρ) → −∞ for ‖ρ‖ → ∞, and also for ρ → 0. By Fatou's lemma 𝒢_s is upper semicontinuous. So there is a maximizer. It is unique, because log is strictly concave and two different polynomials are different a.e. If s_n → s, then the ρ_{s_n} are bounded and bounded away from 0; let ρ_* be a limit point. By upper semicontinuity (jointly in s, ρ) 𝒢_s(ρ_*) ≥ limsup𝒢_{s_n}(ρ_{s_n}) ≥ lim𝒢_{s_n}(ρ_s) = V(s). So ρ_* = ρ_s, and V(s_n) → V(s). For s = s⁰: F⁰(σ_0) = 0, so 𝒢_{s⁰} ≤ 0 by (a), and 𝒢_{s⁰}(A) = ν̄−∫A dσ_0 = 0.
(c) Let h ∈ 𝒞. For ε > 0 𝒢_s(ρ_s+εh) ≤ 𝒢_s(ρ_s), i.e. ∫ε^{−1}log(1+εh/ρ_s)dν ≤ L_s(h). For ε ↓ 0 the integrand increases to h/ρ_s; so ∫(h/ρ_s)dν ≤ L_s(h). With h = 1: ∫dν/ρ_s < ∞. So N(h) := L_s(h)−∫(h/ρ_s)dν is a linear functional on 𝒫_d with N ≥ 0 on 𝒞. The function ε ↦ 𝒢_s((1+ε)ρ_s) = const+ν̄log(1+ε)−εL_s(ρ_s) has its maximum at 0, so L_s(ρ_s) = ν̄ and N(ρ_s) = 0. Let ê_z(h) = h(z)/(1+z²)^k for z ∈ ℝ and ê_∞(h) = the coefficient of x^d in h. The set {ê_z: z ∈ ℝ∪{∞}} is compact, and all its elements are 1 at (1+x²)^k; so the convex cone K generated by it is closed. The polynomials that are ≥ 0 on K are those in 𝒞. By the bipolar theorem N ∈ K: N is a finite sum of positive multiples of ê_z's. As N(ρ_s) = 0 and ρ_s has degree d, only real zeros z of ρ_s occur. So L_s(h) = ∫h dσ_s with σ_s as in (3.1). For h = 1 we see that σ_s is a probability measure, and it has the data s. F⁰(σ_s) = ∫log(ρ_s/A)dν = 𝒢_s(ρ_s) = V(s). If F⁰(σ) = V(s) for some σ with data s, then equality in (a) gives σ'ρ_s = ν' a.e. on [−2,2] and that the rest of σ is carried by the (at most k) real zeros of ρ_s; the masses are determined by the moments of order < k. Conversely, if a measure of the form (3.1), with some ρ ∈ 𝒞 of degree d in the place of ρ_s, has the data s, then L_s(ρ) = ∫ρdσ = ν̄, so F⁰(σ) = ∫log(ρ/A)dν = 𝒢_s(ρ) ≤ V(s), while F⁰(σ) ≥ V(s) by (a); hence ρ = ρ_s and σ = σ_s. (d) The coefficients of ρ_s converge and the degree is d, so the real zeros stay bounded. Let σ_* be a weak limit of σ_{s_n}, s_n → s_*. It has the data s_*; off the zeros of ρ_{s_*} it has the density ν'/ρ_{s_*}. So F⁰(σ_*) = ∫log(ρ_{s_*}/A)dν = V(s_*), and σ_* = σ_{s_*} by (c). ∎

### II.4 The minimizers

In the rest of Part II the states s are in a neighbourhood 𝒰 of s⁰ on which deg ρ_s = d. J_s is the Jacobi matrix of σ_s, m_s, ξ_s its m-function and Krein function, and

Ψ_A(s) := the pair (q_k,p_{k+1}) of J_s, g_A(s) := D(J_s) = Σ_bF_A(b)−Σ_aF_A(a)

(b: eigenvalues of J_s, a: eigenvalues of J_s^{(1)} outside [−2,2]; both are finite in number). By Proposition II.5(d) Ψ_A is continuous on 𝒰, Ψ_A(s⁰) = (0,1), J_s → J_0 entrywise for s → s⁰, and the zeros of ρ_s tend to the zeros of A. So, after shrinking 𝒰, for all s ∈ 𝒰: ‖J_s‖ ≤ 5/2, and σ_s({|x| ≥ 2}) ≤ ½ (the set is closed and σ_{s⁰} = σ_0 does not charge it).

**Lemma II.6.** [proved] *Let s ∈ 𝒰. (a) Let ρ_s^{[1]}(λ) = ∫(ρ_s(x)−ρ_s(λ))/(x−λ)dσ_s(x); its coefficients are linear combinations of the coefficients of ρ_s with the moments of order < d as coefficients. Put P_s = −Φ'−2ρ_s^{[1]}. Then*
(4.1) m_s(λ) = (P_s(λ)+A(λ)√(λ²−4))/(2ρ_s(λ)), ξ_s = (1/π)arg(P_s+iA√(4−x²)) on [−2,2].
*If σ_s has no mass outside [−2,2], then P_s²−A²(λ²−4) = 4ρ_sη_s with a polynomial η_s.*
*(b) There is c_0 > 0 with sin πξ_s ≥ c_0A(x)√(4−x²) on [−2,2] for all s ∈ 𝒰.*
*(c) If A(2)A(−2) ≠ 0, then, for s near s⁰, J_s and J_s^{(1)} have no eigenvalues outside [−2,2], and g_A(s) = 0.*

Proof. (a) ρ_s(λ)m_s(λ) = ∫(ρ_s(λ)−ρ_s(x))/(x−λ)dσ_s(x)+∫ρ_s(x)/(x−λ)dσ_s(x). By (3.1) ρ_sdσ_s = dν, so by (2.1) the last integral is −½(Φ'(λ)−B(λ)). This is (4.1); at x ∈ (−2,2), where ρ_s > 0 except for finitely many points, m_s(x+i0) = (P_s+iA√(4−x²))/(2ρ_s). Let σ_s have no mass outside [−2,2]. Then m_s is analytic off [−2,2], so P_s+B vanishes at each zero of ρ_s off [−2,2] at least to the same order, and so does P_s²−B² = (P_s+B)(P_s−B). A zero z ∈ [−2,2] of ρ_s has an even order 2j. Since ν'/ρ_s is integrable, A vanishes at z to an order ≥ 2j (the order is even), and since (λ−z)m_s(λ) is bounded for λ = z+iε, ε ↓ 0, P_s vanishes at z to an order ≥ 2j−1. So P_s²−B² = P_s²−A²(λ²−4) vanishes to an order ≥ min(4j−2,4j) ≥ 2j. (b) sin πξ_s = A√(4−x²)/|P_s+iA√(4−x²)|, and the coefficients of P_s are bounded on 𝒰. (c) ρ_s → A > 0 near ±2, and outside [−2,2] the zeros of ρ_s can only be near ±2. So ρ_s has no real zeros outside (−2,2), and σ_s is carried by [−2,2]. Then m_s is increasing on (2,∞) with the limit 0 at ∞, so m_s < 0 there, and m_s > 0 on (−∞,−2). So ξ_s = 1_{x>0} outside [−2,2] and D(ξ_s) = 0. ∎

### II.5 Two elementary estimates for the part outside [−2,2]

**Lemma II.7.** [proved] *There is C = C(A) with ∫_{2<|x|<3}AΔdx ≤ C(∫_{2<|x|<3}φΔdx)^{1/2} for all measurable Δ with values in [0,1].*

Proof. Consider the right side. On (2,3) A is comparable to (x−2)^μ, μ ≥ 0 the multiplicity of 2 as a zero of A, and φ to (x−2)^{μ+1/2}. Let ε = ∫_2^3(x−2)^{μ+1/2}Δdx ≤ 1. For 0 < r ≤ 1
∫_2^3(x−2)^μΔdx ≤ ∫_2^{2+r}(x−2)^μdx+r^{−1/2}ε ≤ r^{μ+1}+r^{−1/2}ε.
Take r = ε^{1/(μ+3/2)}: the sum is 2ε^{(μ+1)/(μ+3/2)} ≤ 2ε^{1/2}. ∎

**Lemma II.8 (comparison of D(J^{(1)}) and D(J)).** [proved] *Let J satisfy |q_0| ≤ ½, p_1² ∈ [¾,5/4], let σ_1, the measure of J^{(1)}, be carried by [−3,3], let it have only finitely many points outside [−2,2], and let σ_1({|x| ≥ 2}) ≤ ½. Then D(J^{(1)}) ≤ 96·D(J).*

Proof. We compare the parts on (2,∞); the other side follows by x → −x. Let Δ, Δ_1 belong to J, J^{(1)}. On (2,∞) Δ_1 = 1 where m_1 > 0, and Δ = 1 where m > 0, i.e. where −1/m = x−q_0+p_1²m_1 < 0. Let x_0 ≥ 2, E = {x > x_0: Δ(x) = 1}, E_1 = {x > x_0: Δ_1(x) = 1}. We show |E_1| ≤ 96|E|. Then, since φ is increasing on (2,∞) and φ(2) = 0, ∫φ1_{Δ_1=1}dx = ∫_0^∞|{Δ_1 = 1, φ > u}|du ≤ 96∫φ1_{Δ=1}dx, which is the claim.
If σ_1 has no mass in (x_0,∞), then m_1 < 0 there and E_1 = ∅. Otherwise let w_j > 0 be the masses at the points a_j > x_0, w = Σw_j ≤ ½. For x > x_0
m_1(x) = Σ_jw_j/(a_j−x)−L(x), L(x) = ∫_{y≤x_0}dσ_1(y)/(x−y) > 0.
We use Boole's identity: |{x ∈ ℝ: Σw_j/(a_j−x) > u}| = |{x: Σw_j/(x−a_j) > u}| = w/u for u > 0. (The set is the union of the intervals (x_j,a_j), where x_1 < a_1 < x_2 < a_2 < … are the solutions of Σ_iw_i/(a_i−x) = u; multiplying by ∏(a_i−x) one gets Σ_j(a_j−x_j) = w/u from the coefficients of the polynomial. The second set is its mirror image for the points −a_j.) For x ≥ 3 m_1 < 0. For x_0 < x < 3 we have x−y ≤ 6 for the y in the integral, so L(x) ≥ (1−w)/6 ≥ 1/12. Hence E_1 ⊂ {Σw_j/(a_j−x) > 1/12} and |E_1| ≤ 12w. On the other hand let x with Σw_j/(x−a_j) > 8. Then x > min a_j > x_0, and x < 5 (for x ≥ 5 the sum is ≤ w/2 ≤ ¼). So p_1²m_1(x) ≤ −8p_1² ≤ −6 < −(x−q_0), that is x ∈ E. So |E| ≥ w/8. ∎

### II.6 The local two-sided estimate

For a window w near the free one put e(w) = t(w)+V(s'(w))−V(s(w)).

**Proposition II.9.** [proved] *There are a neighbourhood 𝒲 of the free window and C = C(A) such that for w ∈ 𝒲, with s = s(w), s' = s'(w), y = y(w):*
(i) e(w) ≥ 0 and g_A(s') ≤ 96·e(w);
(ii) |y−Ψ_A(s)|² ≤ C(e(w)+g_A(s));
(iii) e(w) ≤ g_A(s)+C|y−Ψ_A(s)|².

Proof. Let 𝒲 be so small that s, s' ∈ 𝒰 and that all smallness conditions below hold. Let J̃ be the matrix with the first two coefficients q_0, p_1 of w and with J̃^{(1)} = J_{s'}; let σ̃, ξ̃ belong to it. Its window is w, so it has the data s. By (2.3) t(w)+F⁰(σ_{s'}) = F⁰(σ̃)+D(ξ̃), hence
(6.1) e(w) = [F⁰(σ̃)−V(s)]+D(ξ̃).
Both terms are ≥ 0, by Proposition II.5. So D(J̃) ≤ e(w), and Lemma II.8 for J̃ (its hypotheses hold by the choice of 𝒰) gives g_A(s') = D(J̃^{(1)}) ≤ 96e(w). This is (i).

(ii) ξ̃ and ξ_s have the same moments χ_j, j < d. So ξ_m = ½(ξ̃+ξ_s) is Krein's function of a probability measure σ_m with data s (Lemma II.1). −log sin πu has the second derivative π²/sin²πu ≥ π² on (0,1); so S(ξ_m) ≤ ½S(ξ̃)+½S(ξ_s)−(π²/8)∫_{−2}^2|ξ̃−ξ_s|²dν, while ℓ and D are affine. With (2.2) and Proposition II.5
V(s) ≤ F⁰(σ_m) ≤ ½F⁰(σ̃)+½V(s)−(π²/8)∫_{−2}^2|ξ̃−ξ_s|²dν,
so (π²/4)∫_{−2}^2|ξ̃−ξ_s|²dν ≤ F⁰(σ̃)−V(s) ≤ e(w). Let δ_j = ∫x^j(ξ_s−ξ̃)dx = χ_j(ξ̃)−χ_j(ξ_s), so δ_j = 0 for j < d. A is monic, so δ_d = ∫A(ξ_s−ξ̃)dx, and δ_{d+1} = ∫xA(ξ_s−ξ̃)dx−(coefficient of x^{d−1} in A)·δ_d. Both matrices have norm ≤ 3, so ξ̃ = ξ_s for |x| > 3. By Cauchy–Schwarz ∫_{−2}^2A|ξ_s−ξ̃|dx ≤ C(∫_{−2}^2|ξ_s−ξ̃|²dν)^{1/2}, because A²/ν' = 2πA/√(4−x²) is integrable. By Lemma II.7 ∫_{2<|x|<3}A|ξ_s−ξ̃|dx ≤ C(D(ξ̃)+D(ξ_s))^{1/2}. So |δ_d|²+|δ_{d+1}|² ≤ C(e(w)+g_A(s)). For fixed s the numbers (χ_d,χ_{d+1}) and the pair (q_k,p_{k+1}) are functions of each other with bounded derivatives near the free data. This is (ii).

(iii) Let δ_d, δ_{d+1} be the same numbers χ_j(w)−χ_j(ξ_s), j = d, d+1 (they depend only on w); |δ_d|+|δ_{d+1}| ≤ C|y−Ψ_A(s)|. There is exactly one polynomial κ of degree ≤ d+1 with ∫_{−2}^2x^jκA√(4−x²)dx = −δ_j for j = d, d+1 and = 0 for j < d, and |κ| ≤ C|y−Ψ_A(s)| on [−2,2]. Let δ = κA√(4−x²) on [−2,2], δ = 0 outside. By Lemma II.6(b) and πmin(u,1−u) ≥ sin πu we have |δ| ≤ ¼min(ξ_s,1−ξ_s) on [−2,2] if 𝒲 is small. So for |τ| ≤ 1 ξ_s+τδ is Krein's function of a measure σ^{[τ]} with data s, and σ := σ^{[1]} has the window w. Its stripped measure σ_1 has the data s', so F⁰(σ_1) ≥ V(s'), and by (2.3)
e(w) ≤ t(w)+F⁰(σ_1)−V(s) = F⁰(σ)−V(s)+D(ξ_s+δ) = F⁰(σ)−V(s)+g_A(s).
Let f(τ) = F⁰(σ^{[τ]}). By (2.2) f''(τ) = ∫_{−2}^2π²δ²/sin²(π(ξ_s+τδ))dν. Here sin π(ξ_s+τδ) ≥ 2·¾min(ξ_s,1−ξ_s) ≥ (3/2π)sin πξ_s ≥ cA√(4−x²), so |f''| ≤ C sup|κ|² ≤ C|y−Ψ_A(s)|². Since f(τ) ≥ V(s) = f(0), f'(0) = 0. So F⁰(σ)−V(s) = f(1)−f(0) ≤ C|y−Ψ_A(s)|². ∎

### II.7 The main theorem

**Lemma II.10 (semicontinuity; known).** [proved] *Let J have p_n → 1, q_n → 0, and let J_n have the coefficients of J up to p_n and the free coefficients afterwards. Then Λ_A(J) ≤ liminf Λ_A(J_n).*
Proof. (This is [NPVY, Corollary 2.3]; for the two parts see also Killip–Simon, Section 5.) σ^{(n)} → σ weakly, with supports in a fixed compact set, so Aσ^{(n)} → Aσ weakly. F⁰(σ) = ∫log(dν/d(Aσ))dν is the relative entropy of ν with respect to the measure Aσ, and it is weakly lower semicontinuous in Aσ [Killip–Simon, Corollary 5.3]. Let E_1(J) ≥ E_2(J) ≥ … be the eigenvalues above 2, continued by 2 if there are only finitely many. By the min–max principle, tested with finitely supported vectors, liminf_nE_j(J_n) ≥ E_j(J). So Σ_jF_A(E_j(J)) ≤ liminfΣ_jF_A(E_j(J_n)), and the same holds below −2. ∎

**Theorem II.11.** [proved] *Let A ≥ 0 be a polynomial, monic with all zeros in [−2,2] (Lemma II.0), deg A = 2k. Let J ∈ 𝒥, s_n = (q_n,p_{n+1},…,q_{n+k−1},p_{n+k}). Then Λ_A(J) < ∞ if and only if p_n → 1, q_n → 0 and*
(7.1) Σ_n|(q_{n+k},p_{n+k+1})−Ψ_A(s_n)|² < ∞ and Σ_ng_A(s_n) < ∞.
*(The sums are over the n with s_n ∈ 𝒰, i.e. over all large n.) If A(2) ≠ 0 and A(−2) ≠ 0, then g_A = 0 near s⁰, and the second condition is void.*

Proof. Let w_n = (q_n,p_{n+1},…,q_{n+k},p_{n+k+1}).
"⇒" Let Λ_A(J) < ∞. Then σ' > 0 a.e. on [−2,2], and the essential spectrum of J is [−2,2]; so p_n → 1 and q_n → 0 by Denisov's theorem. Let w_n ∈ 𝒲 for n ≥ n_0. By Lemma II.4, Λ_A(J^{(n)}) < ∞ for all n, and for N > n_0
Σ_{n_0≤n<N}t(w_n) = Λ_A(J^{(n_0)})−Λ_A(J^{(N)}) ≤ Λ_A(J^{(n_0)})−V(s_N),
because Λ_A(J^{(N)}) ≥ F⁰(σ_N) ≥ V(s_N). Hence Σ_{n_0≤n<N}e(w_n) = Σt(w_n)+V(s_N)−V(s_{n_0}) ≤ Λ_A(J^{(n_0)})−V(s_{n_0}). So Σe(w_n) < ∞. By Proposition II.9(i) Σg_A(s_{n+1}) < ∞, and then (ii) gives (7.1).
"⇐" Let p_n → 1, q_n → 0 and (7.1). By Proposition II.9(iii) Σe(w_n) < ∞. So the sums Σ_{n_0≤n<N}t(w_n) = Σe(w_n)+V(s_{n_0})−V(s_N) are bounded. Apply Lemma II.4 to the matrix J_N^{(n_0)}, where J_N is as in Lemma II.10; its tail J_N^{(N)} is J_0, and Λ_A(J_0) = 0. All but at most k+1 of its windows are the windows w_n, n_0 ≤ n < N, and the others are bounded. So Λ_A(J_N^{(n_0)}) ≤ C for all N. By Lemma II.10 Λ_A(J^{(n_0)}) < ∞, and Λ_A(J) < ∞ by Lemma II.4. ∎

**Remarks.** 1. For k = 0 (no zeros in [−2,2]) Ψ_A = (0,1): the condition is Σ(q_n²+(p_n−1)²) < ∞, the theorem of Killip and Simon. 2. In "⇐" the assumption p_n → 1, q_n → 0 is used only to have w_n ∈ 𝒲 for large n. So for J ∈ 𝒥 it can be replaced by limsup(|p_n−1|+|q_n|) ≤ δ with some δ = δ(A) > 0; p_n → 1, q_n → 0 then follows from Λ_A(J) < ∞. (Lemma II.10 holds for all J ∈ 𝒥 with this proof.) 3. (7.1) can be replaced by Σ_ne(w_n) < ∞, where e is the explicit function (6.1); by Proposition II.9 this is the same condition.

### II.8 A single sufficient condition for every weight; why the second sum is there

Let 𝒞_1 ⊃ 𝒞 be the cone of the ρ ∈ 𝒫_d with ρ ≥ 0 on [−2,2]. For s near s⁰ L_s is positive on 𝒞_1∖{0} (this is so for s⁰, and the condition is open).

**Theorem II.12.** [proved] *For s near s⁰ the functional 𝒢_s has exactly one maximizer ρ^•_s in 𝒞_1, and there is exactly one probability measure σ^•_s carried by [−2,2] with data s that minimizes F⁰ among all these measures; σ^•_s = ν'/ρ^•_s dx+(masses at zeros of ρ^•_s in [−2,2]). Let Ψ^•_A(s) be the pair (q_k,p_{k+1}) of its Jacobi matrix; Ψ^•_A is continuous near s⁰. If p_n → 1, q_n → 0 and Σ_n|(q_{n+k},p_{n+k+1})−Ψ^•_A(s_n)|² < ∞, then Λ_A(J) < ∞. If A(2)A(−2) ≠ 0, then Ψ^•_A = Ψ_A near s⁰.*

Proof. The first two statements are proved as Proposition II.5, with [−2,2] in the place of ℝ: for σ carried by [−2,2] the proof of (a) uses only ρ ≥ 0 on [−2,2]; the closed cone dual to 𝒞_1 is generated by the evaluations at the points of the compact set [−2,2], so no point at infinity is needed. ρ^•_{s⁰} = A, V^•(s) := max_{𝒞_1}𝒢_s is continuous. For σ carried by [−2,2] ξ = 1_{x>0} outside [−2,2], D = 0, and σ_1 is carried by [−2,2] too. Formula (4.1) and Lemma II.6(b) hold for σ^•_s with the same proof. Now let e^•(w) = t(w)+V^•(s')−V^•(s). We repeat the proof of Proposition II.9(iii): with ξ^•_s+δ all measures σ^{[τ]} have data s and are carried by [−2,2] (their m-functions have neither zeros nor poles outside [−2,2]). So e^•(w) ≤ F⁰(σ)−V^•(s) ≤ C|y−Ψ^•_A(s)|². Hence Σ_{n_0≤n<N}t(w_n) = Σe^•(w_n)+V^•(s_{n_0})−V^•(s_N) is bounded from above, and Λ_A(J) < ∞ follows as in the proof of Theorem II.11. If A(±2) ≠ 0, then for s near s⁰ σ_s is carried by [−2,2] (Lemma II.6(c)); so σ_s = σ^•_s. ∎

**Remarks.** 1. Here e^• may be negative, so the proof does not give the converse. For A(2)A(−2) = 0 we do not know whether the condition of Theorem II.12 is necessary [open]. A pointwise inequality |Ψ_A−Ψ^•_A|² ≤ Cg_A, which would give this, is false in general: already for A = (2−x)² it fails for states for which σ_s has a mass at a very small distance from 2 [heuristic: scaling].

2. *Why not the true value function?* The natural potential is V_true(s) = inf{Λ_A(J): J ∈ 𝒥 with data s}. Then t(w)+V_true(s')−V_true(s) ≥ 0, with equality for the minimizers. If A(±2) ≠ 0, then V_true = V near s⁰, because σ_s has no eigenvalues. If A(2) = 0, V_true is not differentiable in general: the minimizer jumps. In the scaling limit of A = (2−x)² (second KdV energy ∫_0^∞(V''²+10VV'²+5V⁴)dx with given V(0), V'(0)) the critical points are V = −2(log((x+a)³+c))'', and the Jacobian of (a,c) ↦ (V(0),V'(0)) is −144(4a³+c)/(a³+c)⁴. It changes its sign inside the region of the regular solutions. So there are data with three critical points, and numerically the energies of two of them cross. [the formula: proved by computer algebra; the crossing: numerical] Therefore one cannot expect a continuous Ψ_A with e ≍ |y−Ψ_A(s)|² for the true value function, and we have used the potential V, in which eigenvalues are free of charge. The price is the second sum in (7.1).

### II.9 How to compute Ψ_A and g_A

Write points off [−2,2] as λ = ζ+1/ζ, 0 < |ζ| < 1, and let

(9.1) K_A(λ) = ∫dν(x)/(λ−x) = ½(Φ'(λ)−A(λ)√(λ²−4)) = the part with positive powers of ζ in A(ζ+1/ζ)(ζ−1/ζ),

a polynomial in ζ of degree d+1. (Both sides are power series in ζ without constant term, and K_A(ζ)−K_A(1/ζ) = −B = −A(ζ+1/ζ)(1/ζ−ζ), where K_A(ζ) := ½(Φ'−A·(1/ζ−ζ)).) Let ν_j = ∫x^jdν, ν_0 = ν̄.

**Proposition II.13 (algebraic system).** [proved] *Let s ∈ 𝒰. (a) ρ = r∏_{i≤k}|x−λ_i|² with r > 0 and pairwise different λ_i ∈ ℂ_+ is equal to ρ_s if and only if*
(9.2) L_s(ρ) = ν̄, L_s(ρ(x)/(λ_i−x)) = K_A(λ_i) (i = 1,…,k).
*These are d+1 real algebraic equations for d+1 real unknowns; ρ/(λ_i−x) is a polynomial. (b) For every s ∈ 𝒰 and j ≥ 0*
(9.3) Σ_{i=0}^dρ_ic_{i+j} = ν_j, ρ_s = Σρ_ix^i, c_i the moments of σ_s.
*So c_{d+1}, c_{d+2}, and with them Ψ_A(s), are rational functions of s and of the coefficients of ρ_s: c_{d+j} = ρ_d^{−1}(ν_j−Σ_{i<d}ρ_ic_{i+j}). (c) If σ_s has no mass outside [−2,2] and 4ρ_sη_s = P_s²−A²(λ²−4) as in Lemma II.6, then the matrix J_s^{(1)} belongs to ρ^{(1)} = p_1²η_s, P^{(1)} = −P_s−2η_s·(λ−q_0), i.e. m_1 = (P^{(1)}+B)/(2ρ^{(1)}). So J_s is produced by an explicit recursion. (d) Ψ_A is semialgebraic on 𝒰, and it is real-analytic near each s for which ρ_s has no real zeros.*

Proof. (a) If ρ_s has no real zeros, then ρ_s is an interior maximum, and L_s(h) = ∫(h/ρ_s)dν for all h ∈ 𝒫_d. Take the basis ρ, ρ/(λ_i−x), ρ/(λ̄_i−x) of 𝒫_d over ℂ. Conversely (9.2) and its conjugate say that the gradient of the concave functional 𝒢_s vanishes at ρ. (b) ρ_sdσ_s = dν. (c) −1/m_s = −2ρ_s/(P_s+B) = −2ρ_s(P_s−B)/(4ρ_sη_s) = (B−P_s)/(2η_s), and p_1²m_1 = −1/m_s−λ+q_0. (d) (9.2), the inequalities Im λ_i > 0, and in the other cases the equations for zeros and masses of (3.1) are semialgebraic conditions (ζ is an algebraic function of λ). If ρ_s has no real zeros, the Hessian h ↦ −∫(h/ρ_s)²dν of 𝒢_s is negative definite, and the implicit function theorem applies. ∎

**One double zero (k = 1), complete solution.** [proved] Let A = (x−2c)², −1 ≤ c ≤ 1. Then ν̄ = 1+4c², ν_1 = −4c, ν_2 = 2+4c², K_A = (1+4c²)ζ−4cζ²+ζ³. The state is (q,p) = (q_0,p_1), and (9.2) is the single equation

(9.4) (1+4c²)(λ̄−q) = (p²+|λ−q|²)·((1+4c²)ζ−4cζ²+ζ³), λ = ζ+1/ζ,

for λ in ℂ_+; r = ν̄/(p²+|λ−q|²). If there is no solution in ℂ_+, then ρ_s = r(x−b)² with a real b, which is again a solution λ = b of (9.4) (|b| > 2), or b = 2c, and σ_s has a mass at b. In all cases (9.3) gives, with λ = b in the second case,

(9.5) q_1 = 2Re λ−q+(ν_1/ν̄−q)(1+|λ−q|²/p²),
p_2² = (ν_2−2qν_1+q²ν̄)(p²+|λ−q|²)/(ν̄p²)+2(Re λ−q)(q_1−q)−(q_1−q)²−|λ−q|²−p².

(Derivation: with y = x−q the moments are γ_2 = p², γ_3 = p²(q_1−q), γ_4 = p⁴+p²(q_1−q)²+p²p_2²; use (9.3) for y^jρ, j = 1, 2. For real b: L_s(ρ) = ν̄ and L_s(ρ/(x−b)) = ∫(x−b)^{−1}dν are the conditions N(ρ) = 0 and N(ρ/(x−b)) = 0 of the proof of Proposition II.5(c).)

*Example A = x², q = 0.* For p ≥ 1 (9.4) has the solution λ = ib, b² = (p²−1)²/(2−p²), and (9.5) gives Ψ_A(0,p) = (0,1/p). For p ≤ 1 one has b = 0, ρ_s = x²/p², σ_s = p²σ_0+(1−p²)δ_0, and Ψ_A(0,p) = (0,√(2−p²)). So Ψ_A is not smooth at p = 1. Along the minimizers p_n²−1 =: π_n satisfies π_{n+1} = −π_n for π_n ≤ 0 and π_{n+1} = −π_n/(1+π_n) for π_n ≥ 0: a wave with frequency π/2 and amplitude ~ 1/n, as for the weight 1−cos θ on the circle, where Ψ_W(a) = a/(1+|a|).

### II.11 A = x² worked out: from the local condition to the known theorem

**Proposition II.15.** [proved] *Let A = x², s = (q,p), π = p²−1, R = (q²+π²)^{1/2}. For s → (0,1) the next pair (q_1,p_2) = Ψ_A(s) satisfies*
(11.1) q_1 = −q(1−½R)+O(R³), p_2²−1 = −π(1−½R)+½(π²−q²)+O(R³).
*Consequently (7.1) for A = x² is equivalent to (r2) and dj ∈ ℓ⁴ (the theorem of Laptev, Naboko and Safronov).*

So the nonlinear part contains a non-smooth term, the square root R (the amplitude of the wave with frequency π/2), and an analytic quadratic term. The first one damps the wave and produces the ℓ⁴ condition.

Proof. In (9.4), c = 0, put ζ = −ie^{−u}, u = α+iβ, α ≥ 0. Then λ = 2i sinh u, K_A = ζ²λ = −2ie^{−2u}sinh u, and (9.4) reads
(11.2) sinh ū−½iq = e^{−2u}sinh u·(p²+|2 sinh u+iq|²).
In the case of a mass at 0 (ρ_s = rx²) one has λ = 0, u = 0, q = 0, and (11.2) holds too; the mass 1−p² is ≥ 0, so π ≤ 0 there. For s → s⁰ u → 0. The imaginary part of (11.2) gives −2β−½q = πβ−4αβ+O(|u|(|u|+R)²). For the real part note that Re(e^{−2u}sinh u) = 2β²(1+O(|u|))+α(1−2α+O(|u|²)); so
(11.3) 2α²−α(π+O((|u|+R)²))−2β²(1+O(|u|+R)) = 0.
These two relations give |u| ≤ CR. Then β = −¼q(1−½π+2α)+O(R³). The quadratic equation (11.3) has a constant term ≤ 0; so α ≥ 0 is its larger root (if β = 0 and π > 0, then α = 0 is excluded, since then λ = 0), α = ¼(π+R)+O(R²). Now (9.5) with ν_1 = 0, ν̄ = 1, ν_2 = 2 and Re λ = −2β+O(R³), |λ−q|² = ¼q²+¼(π+R)²+O(R³) gives (11.1) after a short computation.
*The consequence.* Let w_n → 0 and let (7.1) hold: q_{n+1} = −q_n(1−½R_n)+O(R_n³)+b_n, π_{n+1} = −π_n(1−½R_n)+½(π_n²−q_n²)+O(R_n³)+b_n', b, b' ∈ ℓ², π_n = p_{n+1}²−1. Let U = R²−½π(π²−q²). Then R_{n+1}² = R_n²−R_n³−π_n(π_n²−q_n²)+O(R_n⁴+R_n|b|+|b|²), and π(π²−q²) changes its sign from n to n+1 up to O(R_n⁴+R_n²|b|+|b|³). So U_{n+1} ≤ U_n−R_n³+C(R_n⁴+R_n|b|+|b|²). As U ~ R², the mean value theorem for x^{3/2} gives U_{n+1}^{3/2} ≤ U_n^{3/2}−½R_n⁴+C(R_n²|b|+|b|²) ≤ U_n^{3/2}−¼R_n⁴+C'|b|² for large n (if U_{n+1} ≥ U_n/4; otherwise U_{n+1}^{3/2} ≤ U_n^{3/2}/8, and this is better). So ΣR_n⁴ < ∞, dj ∈ ℓ⁴, all quadratic terms are in ℓ², and q_{n+1}+q_n, p_{n+1}+p_n−2 ∈ ℓ². The converse is clear from (11.1). ∎

### II.10 The quadratic condition (r2) is the linear part

Let b(z) = ∏_k(z−e^{iθ_k})^{μ_k/2}(z−e^{−iθ_k})^{μ_k/2}, 2cos θ_k the zeros of A, μ_k their multiplicities; b is real, monic, of degree d, z^db(1/z) = b(z), A(2cos φ) = |b(e^{iφ})|². x = dj: x_{2n} = 2(p_n−1), x_{2n+1} = q_n.

**Proposition II.14.** [proved] *Let A(2)A(−2) ≠ 0. Then Ψ_A is differentiable at s⁰, and its linear part is the continuation of the sequence x_1,…,x_d by (r2): for s = (x_1,…,x_d) → 0 the next two entries x_{d+1}, x_{d+2} of J_s satisfy Σ_{i=0}^db_ix_{j−i} = o(|s|), j = d+1, d+2.*
So in (7.1) the summands are |(b(S)x)_j+(nonlinear terms)|² up to a bounded linear change of the two components, and "(r2) with a nonlinear correction" is the exact condition.

Proof. Let s be near s⁰, |ζ| < 1, λ = ζ+1/ζ, N_s = P_s+B = 2ρ_sm_s as a Laurent polynomial in ζ (B = A·(1/ζ−ζ)), R_s = (m_s+ζ)/(m_s+1/ζ) = U/Q, U = N_s+2ρ_sζ, Q = N_s+2ρ_s/ζ. From m_s = −ζ+O(ζ²) and deg P_s = d+1: U has frequencies in [−d+2,d+1], Q in [−d−1,d+1], and the coefficient of ζ^{−d−1} in Q is 2ρ_d ≠ 0. *Common factor.* σ_s is carried by [−2,2] (Lemma II.6(c)). At a non-real zero ζ_i+1/ζ_i of ρ_s N_s vanishes at ζ_i to at least the same order; at a zero 2cos φ ∈ (−2,2) of order 2j N_s vanishes at e^{±iφ} at least to the order 2j−1 ≥ j (m_s has at most a simple pole). So U and Q have a common factor κ_s(ζ), monic of degree d, whose zeros are the ζ_i (|ζ_i| < 1) and the numbers e^{±iφ}, each with the multiplicity j. For s → s⁰ the zeros of ρ_s tend to those of A; half of the zeros near 2cos θ_k are in ℂ_+ and half in ℂ_−, so κ_s → b. Write U = ζ^{−d+2}κ_sB_1, Q = ζ^{−d−1}κ_sA_1, deg B_1 ≤ d−1, deg A_1 ≤ d+2. Then R_s = ζ³B_1/A_1; so R_s = Σ_{n≥3}R_nζ^n with
(10.1) Σ_{i=0}^{d+2}A_{1,i}R_{n−i} = 0 for n ≥ d+3.
For s → s⁰ ρ_s → A, P_s → −λA, N_s → −2ζA, Q → 2A·(1/ζ−ζ) = 2ζ^{−d−1}b(ζ)²(1−ζ²). So A_1 → 2b(ζ)(1−ζ²). On the other hand, first order perturbation theory gives m = −ζ−Σ_jx_jζ^{j+1}+O(|x|²) coefficientwise, so (1−ζ²)R = −Σ_jx_jζ^{j+2}+O(|x|²) coefficientwise. The coefficients R_3,…,R_{d+2} are O(|s|). Insert this in (10.1) for n = d+3, d+4: Σ_ib_ix_{n−2−i} = o(|s|). ∎

**Checks against the known theorems.** [consistency; no new proof is claimed]
(1) k = 0: Killip–Simon. (2) A = U_l² and all weights with double interior zeros: by Theorem 2 of the sheet (7.1) is then equivalent to (r2) and dj ∈ ℓ⁴. The nonlinear part of Ψ_A is of second order in s; for one double zero (9.4) shows the mechanism: the amplitude of the wave satisfies a_{n+1} ≈ a_n−c·a_n|a_n|, which forces a ∈ ℓ⁴ as in the example below. (3) For the zeros ±2 with equal multiplicity 2k Theorem 17 of the sheet says that (7.1) is equivalent to (r2) and ℓ^{2k+2}. (4) If the spectrum of J is [−2,2], the Geronimus relations and Theorem I.3 with W_A = 4sin²θ·A(2cos θ), L = d+2, give another exact condition, without a second sum, for every A, also if A(±2) = 0.

*From (I.3) to ℓ^p in the simplest case.* [proved] Let W = 1−cos θ, |α_n| ≤ ½ and β_n = α_{n+1}−α_n/(1+|α_n|) ∈ ℓ². Put u_n = |α_n|, b_n = |β_n| ≤ 1. Then u_{n+1} ≤ u_n/(1+u_n)+b_n. As (1+u)^{−3} is convex, (1+u)^{−3} ≤ 1−u on [0,½], so (u/(1+u))³ ≤ u³−u⁴, and
u_{n+1}³ ≤ u_n³−u_n⁴+3u_n²b_n+3u_nb_n²+b_n³ ≤ u_n³−½u_n⁴+7b_n².
Summation gives ½Σu_n⁴ ≤ u_0³+7Σb_n². So α ∈ ℓ⁴ and (S−1)α = β−α|α|/(1+|α|) ∈ ℓ². The converse is clear. So (I.3) is equivalent to (S−1)α ∈ ℓ² and α ∈ ℓ⁴ (Simon's theorem for one critical point of order 1).

## Part III. Which weights have a characterization by (r2) and an ℓ^p condition?

References: [I], [II], [III] are the three papers of this project on N149 (jacobi-higher-order-szego, jacobi-higher-order-szego-2, simon-one-critical-point). b is the real polynomial with A(2cos φ) = |b(e^{iφ})|²·(positive factor) whose zeros are those on |z| = 1; it has at e^{±iθ} a zero of order μ/2 if 2cos θ ∈ (−2,2) is a zero of A of multiplicity μ, and at ±1 a zero of order μ if ±2 is one. For finitely supported real x on ℤ H_A(x) is the two-sided functional; by the sum rule [III, Lemma 2.3]

(III.1) H_A(x) = ½∫_𝕋W_A(φ)log|𝔞_x(e^{iφ})|²dm+Σ_iF_A(E_i) ≥ 0, W_A(φ) = 4sin²φ·A(2cos φ).

**Theorem III.1 (classification).** [proved, with the quoted theorems] *Let A ≥ 0 be a polynomial, A ≢ 0. There is an r ∈ (0,∞) such that for all J ∈ 𝒥 "Λ_A(J) < ∞ ⟺ (r2) and dj ∈ ℓ^r" if and only if A is one of the following:*
*(a) A has no zeros in [−2,2] (every r ≥ 2 is possible); (b) all zeros of A in [−2,2] are double (r = 4); (c) the zeros of A in [−2,2] are exactly 2 and −2, with the same multiplicity μ (r = μ+2); (d) the only zero of A in [−2,2] is 2, or it is −2, and it has multiplicity 4 (r = 6).*
*In (b), (c), (d) r is the only possible exponent.*

(a) is the theorem of Killip and Simon, (b) is [I, Theorem 1(b)], (c) is [III, Theorem 1.2]. New are (d) (Theorem III.9) and the statement that there are no other weights. Parts of the latter are known: [I, Theorem 2] (an interior zero of multiplicity ≥ 4, under a condition on the other zeros), [I, Proposition 7.3] (different multiplicities at the points 2cos(πl/N)), [III, Theorem 1.4 and Proposition 11.2]. For all weights, also those without such a characterization, Theorem II.11 is an exact condition.

### III.1 Two reductions

**Lemma III.2.** [proved; Step 2 in the proof of [III, Theorem 1.4]] *Let r > 0 and N(x) = ‖b(S)x‖_2²+‖x‖_r^r. If there are finitely supported real x^{[i]} with ‖x^{[i]}‖_∞ → 0, 0 < N(x^{[i]}) → 0 and H_A(x^{[i]})/N(x^{[i]}) → ∞, then there is J ∈ 𝒥 with (r2), dj ∈ ℓ^r and Λ_A(J) = ∞.*
Proof. Pass to a subsequence with N(x^{[i]}) ≤ 2^{−i}, H_A(x^{[i]}) ≥ 2^iN(x^{[i]}), and let dj consist of r_i = ⌈2^{−i}/N(x^{[i]})⌉ translates of x^{[i]} by even numbers, i = 1, 2, …, separated by long intervals of zeros. Then ‖b(S)dj‖_2²+‖dj‖_r^r = Σr_iN(x^{[i]}) ≤ Σ2^{1−i} < ∞, while the numbers H_A of the truncations at the end of the i-th group are ≥ Σ_{i'≤i}2^{i'}r_{i'}N(x^{[i']}) ≥ i. So Λ_A(J) = ∞ by [III, Lemma 2.5(a)]. ∎

**Lemma III.3 (end points).** [proved] *If A(2) = 0 with multiplicity μ and the equivalence in Theorem III.1 holds for r, then r = μ+2. The same holds for −2.*
Proof. Let q_n = 2(p_n−1) = ½n^{−s}, n ≥ 1, s > 0. The first differences of dj are O(j^{−s−1}), so (S−1)dj ∈ ℓ² and (r2) holds. By [I, Proposition 7.2] (J with first differences in ℓ²) Λ_A(J) < ∞ iff Σ|2(p_n−1)+q_n|^{μ+2} < ∞ and Σ|2(p_n−1)−q_n|^{μ'+2} < ∞, i.e. iff s(μ+2) > 1. And dj ∈ ℓ^r iff sr > 1. For −2 take q_n = −2(p_n−1). ∎

### III.2 Waves with slowly varying amplitudes at an interior energy

Let 0 < θ_0 < π, f ∈ C_c^∞(ℝ;ℝ), g ∈ C_c^∞(ℝ;ℂ) and for small t > 0
(III.2) x^t_j = t·( f(tj/2)+2Re[g(tj/2)e^{iθ_0j}] ).
Put κ_0 = ie^{iθ_0}/sin θ_0, G(X) = ½cot(θ_0/2)∫_{−∞}^Xf and q_* = κ_0·g·e^{−2iG}. For a compactly supported q let a(ξ;q) be the inverse transmission coefficient of the Zakharov–Shabat system b' = −qe^{iξX}a, a' = −q̄e^{−iξX}b, (b,a) = (0,1) for large X [III, Section 4].

**Lemma III.4.** [proved] *|𝔞_{x^t}(e^{−i(θ_0+tε)})| → |a(−2ε;q_*)| as t → 0, uniformly for ε in compact sets. So, if 2cos θ_0 is a zero of A of multiplicity 2m,*
liminf_{t→0}t^{−(2m+1)}H_A(x^t) ≥ c∫_ℝε^{2m}log|a(−2ε;q_*)|²dε, c = c(A,θ_0) > 0.

Proof. Let E = 2cos φ, φ = θ_0+tε, J = J_{x^t}, p_n = 1+δp_n, and let ψ solve p_nψ_{n−1}+q_nψ_n+p_{n+1}ψ_{n+1} = Eψ_n. Define A_n, B_n by
ψ_n = e^{iθ_0n}A_n+e^{−iθ_0n}B_n, p_{n+1}ψ_{n+1} = e^{iθ_0(n+1)}A_n+e^{−iθ_0(n+1)}B_n.
Let e_± = e^{±iθ_0(n+1)}, D_A = A_{n+1}−A_n, D_B = B_{n+1}−B_n. The two definitions, for n and n+1, and the equation at n+1 give
e_+D_A+e_−D_B = −δp_{n+1}ψ_{n+1}, e_+e^{iθ_0}D_A+e_−e^{−iθ_0}D_B = (E−2cos θ_0−q_{n+1}−2cos θ_0δp_{n+1})ψ_{n+1}−δp_{n+1}ψ_n.
Solve for D_A and insert ψ_{n+1} = e_+A_n+e_−B_n+O(t), ψ_n = e_+e^{−iθ_0}A_n+e_−e^{iθ_0}B_n:
2i sin θ_0·D_A = [E−2cos θ_0−q_{n+1}−2cos θ_0δp_{n+1}]A_n+e^{−2iθ_0(n+1)}[E−2cos θ_0−q_{n+1}−2e^{iθ_0}δp_{n+1}]B_n+O(t²)(|A_n|+|B_n|),
and D_B is given by the formula with θ_0 replaced by −θ_0 and A_n, B_n exchanged. Now E−2cos θ_0 = −2tε sin θ_0+O(t²), and with f, g taken at t(n+1)
q_{n+1} = t(f+2Re[ge^{iθ_0(2n+3)}])+O(t²), 2δp_{n+1} = t(f+2Re[ge^{iθ_0(2n+2)}])+O(t²).
So (A,B)^T_{n+1} = (I+tE_n+tO_n+O(t²))(A,B)^T_n, where E_n collects the terms without oscillating factor and O_n is a sum of terms e^{iωn}·(smooth matrix function at tn) with ω ∈ {±2θ_0, ±4θ_0}. The coefficient of ḡe^{−4iθ_0(n+1)} in the B_n-term is −t(e^{−iθ_0}+e^{iθ_0}); so ω = ±4θ_0 does not occur if 4θ_0 ∈ 2πℤ (θ_0 = π/2), and e^{iω} ≠ 1 in all other cases. The oscillating terms can be removed: with K_n = Σ_ωe^{iωn}Ψ_ω(tn)/(e^{iω}−1), O_n = Σ_ωe^{iωn}Ψ_ω(tn), one has (I+tK_{n+1})^{−1}(I+tE_n+tO_n)(I+tK_n) = I+tE_n+O(t²). The terms without oscillation are: in the first bracket −t(2ε sin θ_0+(1+cos θ_0)f), in the second one −2te^{iθ_0}g. So for t → 0 A_n, B_n converge to the solution of
𝖠' = i(ε+½cot(θ_0/2)f)𝖠+κ_0g𝖡, 𝖡' = −i(ε+½cot(θ_0/2)f)𝖡+κ̄_0ḡ𝖠,
uniformly for tn and ε in compact sets. With 𝖠 = e^{i(εX+G)}𝖺, 𝖡 = e^{−i(εX+G)}𝖻: 𝖺' = q_*e^{−2iεX}𝖻, 𝖻' = q̄_*e^{2iεX}𝖺. This is the Zakharov–Shabat system for the potential −q_* and the parameter −2ε, and |a(ξ;−q)| = |a(ξ;q)|. Let ψ_n = e^{−iφn} for large n. Then A_n = O(t), |B_n| = 1+O(t) there; to the left of the perturbation ψ_n = 𝔞e^{−iφn}+𝔟e^{iφn}, 𝔞 = 𝔞(e^{−iφ}), so |B_n| = |𝔞|+O(t)(|𝔞|+|𝔟|), |𝔟| ≤ |𝔞|. This proves the first statement. For the second one use (III.1), W_A(±(θ_0+tε)) = w_*(tε)^{2m}(1+O(t)), w_* > 0, |ε| ≤ X, and then X → ∞. ∎

### III.3 The exponent is determined by each zero

**Lemma III.5.** [proved] *Let 2cos θ_0 ∈ (−2,2) be a zero of A of multiplicity μ = 2m, and r > μ+2. Then there is J ∈ 𝒥 with (r2), dj ∈ ℓ^r and Λ_A(J) = ∞.*
Proof. Take f = 0 and g = g_R ∈ C_c^∞(ℝ), 0 ≤ g_R ≤ 1, g_R = 1 on [0,R], g_R = 0 outside [−1,R+1], with ramps that do not depend on R. For |ε| ≤ ½ the system for (𝖠,𝖡) has on [0,R] the constant matrix M = [[iε,κ_0],[κ̄_0,−iε]], M² = (|κ_0|²−ε²)I, |κ_0| ≥ 1; so ‖e^{−RM}‖ ≥ ½|tr e^{−RM}| ≥ ½e^{R/2}. The transfer matrices of the two ramps and their inverses are bounded independently of R, and the norm of the whole transfer matrix is at most 2|a|. So log|a(−2ε;q_*)|² ≥ R−C, and by Lemma III.4 liminf t^{−(μ+1)}H_A(x^t) ≥ c_1R for R ≥ R_0. On the other hand b has zeros of order m at e^{±iθ_0}, so ‖b(S)x^t‖_2² ≤ C(‖g_R^{(m)}‖_2²+o(1))t^{2m+1} ≤ C't^{μ+1} for t ≤ t_0(R), with C' independent of R, and ‖x^t‖_r^r ≤ C_Rt^{r−1} = o(t^{μ+1}). So for R → ∞ and suitable t = t(R) → 0 the quotient H_A(x^t)/N(x^t) tends to ∞. Use Lemma III.2. ∎

**Lemma III.6.** [proved] *Let 2cos θ_0 ∈ (−2,2) be a zero of A of multiplicity μ = 2m, and r < μ+2. Then there is J ∈ 𝒥 with Λ_A(J) < ∞ and dj ∉ ℓ^r.*
Proof. We may assume r ≥ 2 (ℓ^r ⊂ ℓ² for r < 2). For 0 < t ≤ 1 let M = m+1 and
f_t(z) = ⅛[(t/(1+t−e^{−iθ_0}z))^M+(t/(1+t−e^{iθ_0}z))^M] = Σ_nf̂_t(n)z^n.
The coefficients are real, and Σ|f̂_t(n)| ≤ ¼·(value of (t/(1+t−x))^M at x = 1) = ¼. So f_t is a Schur function, |f_t| ≤ ¼; let α_n = α_n^{(t)} ∈ ℝ be its Schur parameters and f_{t,n} its iterates.
*(1) Σ|α_n| ≤ 1.* Let a_n be the sum of the absolute values of the Taylor coefficients of f_{t,n}. From f_{t,n+1} = (f_{t,n}−α_n)/(z(1−α_nf_{t,n})) and α_n = f_{t,n}(0) we get, if a_n < 1, a_{n+1} ≤ (a_n−|α_n|)/(1−|α_n|a_n) = a_n−|α_n|(1−a_n²)/(1−|α_n|a_n) ≤ a_n−|α_n|(1−a_n²). As a_0 ≤ ¼, all a_n ≤ ¼ and (15/16)Σ|α_n| ≤ ¼.
*(2) Upper bound.* At z = e^{i(±θ_0+u)} |1+t−e^{iu}| ≥ c(t+|u|), and W_A vanishes at ±θ_0 to the order 2m. So F_{W_A}(f_t) := −∫W_Alog(1−|f_t|²)dm ≤ C∫W_A|f_t|²dm ≤ C∫u^{2m}(t/(t+|u|))^{2m+2}du+Ct^{2m+2} ≤ C_1t^{2m+1}.
*(3) Lower bound.* For the weight 4sin²θ (that is A = 1): ∫−4sin²θlog(1−|f_t|²)dm ≥ c∫_{|θ−θ_0|≤t}|f_t|²dm ≥ c_1t for small t, because |t/(1+t−e^{iu})| ≥ ½ for |u| ≤ t and the other term is O(t^M). With the weight 1: −Σlog(1−|α_n|²) = −∫log(1−|f_t|²)dm ≤ Ct, so ‖α^{(t)}‖_∞ ≤ C√t.
*(4) Finite sequences.* Let α^{(t,N)} = α^{(t)} on [0,N), 0 elsewhere, x = Γ(α^{(t,N)}) (Geronimus relations, [III, Lemma 2.6]). For N → ∞ the Schur functions of the truncated sequences converge uniformly on 𝕋 to f_t, by (1). So for N = N(t) large, by [III, Lemma 2.6], H_A(x) = ½H_{W_A}(α^{(t,N)}) ≤ C_1t^{2m+1} and H_1(x) ≥ ¼c_1t, where H_1 is the functional for A = 1. As H_1(x) ≤ C‖x‖_2² for ‖x‖_∞ ≤ ½, ‖x‖_2² ≥ c_2t. Γ(α)_j is an analytic function of α_{j−1}, α_{j−2}, α_{j−3} that vanishes at 0; so ‖x‖_1 ≤ C‖α^{(t)}‖_1 ≤ C and ‖x‖_∞ → 0 for t → 0. By Hölder ‖x‖_2² ≤ ‖x‖_1^{(r−2)/(r−1)}‖x‖_r^{r/(r−1)}, hence ‖x‖_r^r ≥ c_3t^{r−1}. Call this sequence x^{(t)}.
*(5)* Let t_i = 2^{−i}, i ≥ i_0, and let dj consist of n_i = ⌈i^{−2}t_i^{−(2m+1)}⌉ translates of x^{(t_i)}, i ≥ i_0, by even numbers, separated by long intervals of zeros. The numbers H_A of the truncations at the ends of the groups are ≤ Σn_iC_1t_i^{2m+1} < ∞. By [NPVY, Corollary 2.3] (or Lemma II.10) Λ_A(J) < ∞. But ‖dj‖_r^r ≥ c_3Σi^{−2}t_i^{r−1−(2m+1)} = ∞, since r < 2m+2. ∎

**Corollary III.7.** [proved] *If the equivalence in Theorem III.1 holds for A and r, then all zeros of A in [−2,2] have the multiplicity r−2.* (Lemmas III.3, III.5, III.6.)

### III.4 An interior zero of multiplicity ≥ 4 excludes a characterization

**Lemma III.8.** [proved, with [I, Theorem 2] and [III, Proposition 5.2]] *Let all zeros of A in [−2,2] have the same multiplicity μ = 2m ≥ 4, and let one of them, 2cos θ_0, be in (−2,2). Then the equivalence in Theorem III.1 holds for no r.*
Proof. By Corollary III.7 only r = μ+2 is possible. *Case 1: A(2) ≠ 0 or A(−2) ≠ 0.* This is [I, Theorem 2]. *Case 2: A(2) = 0.* (Then 2 is a zero of multiplicity 2m.) Fix a real g ∈ C_c^∞(ℝ), g ≢ 0, and χ_0 ∈ C_c^∞(ℝ), 0 ≤ χ_0 ≤ 1, χ_0 = 1 near supp g. For ν ≥ 1 let f_ν = χ_0cos νX and x^t as in (III.2). b has a zero of order 2m at 1 and zeros of order m at e^{±iθ_0}. So for t → 0
‖b(S)x^t‖_2² ≤ Ct^{2m+1}(‖g^{(m)}‖_2²+o(1))+O(t²·t^{4m}·t^{−1}), ‖x^t‖_r^r ≤ Ct^{2m+1}(‖f_ν‖_r^r+‖g‖_r^r+o(1)),
hence N(x^t) ≤ C_2t^{2m+1} for t ≤ t_0(ν), with C_2 independent of ν. On the other hand, by Lemma III.4 and [III, Lemma 4.6 and Proposition 5.2] (N = 1: ∫ξ^{2m}log|a(ξ;q)|²dξ ≥ c‖q^{(m)}‖_2²)
liminf_{t→0}t^{−(2m+1)}H_A(x^t) ≥ c‖(g·e^{−2iG_ν})^{(m)}‖_2², G_ν' = ½cot(θ_0/2)f_ν.
On supp g G_ν' = c_0cos νX with c_0 = ½cot(θ_0/2) ≠ 0. So |G_ν^{(l)}| = c_0ν^{l−1}|τ_l(νX)|, τ_l = cos or sin, and (e^{−2iG_ν})^{(l)} is e^{−2iG_ν}·(−2iG_ν^{(l)}) plus products of at least two derivatives of G_ν, which are O(ν^{l−2}). As m ≥ 2, |(ge^{−2iG_ν})^{(m)}| ≥ 2c_0ν^{m−1}|g·τ_m(νX)|−Cν^{m−2} on supp g, and the L² norm tends to ∞ for ν → ∞. So H_A(x^t)/N(x^t) → ∞ for suitable t = t(ν) → 0, and Lemma III.2 gives J with (r2), dj ∈ ℓ^r, Λ_A(J) = ∞. ∎
(For A = (x(4−x²))^{2m} and p_n = 1 this is [III, Theorem 1.4]; here the slow part acts on both p and q, so only the end point 2 is used.)

### III.5 One end point, multiplicity 4

**Theorem III.9.** [proved, with [II, Lemma 5.2] and [III, Theorem 1.5(b), Lemmas 2.5, 2.6, 4.1–4.3]] *Let the only zero of A in [−2,2] be 2, with multiplicity 4. For J ∈ 𝒥: Λ_A(J) < ∞ iff (S−1)⁴dj ∈ ℓ² and dj ∈ ℓ⁶. For A = (2−y)⁴ there are δ, c, C > 0 such that for all finitely supported real x with ‖x‖_∞ ≤ δ*
cN_6(x) ≤ H_A(x) ≤ CN_6(x), N_6(x) = ‖(S−1)⁴x‖_2²+‖x‖_6⁶.

The first statement follows from the second one by Lemma II.0 and truncation, word for word as in [III, Section 9]. Let A = (2−y)⁴. H_A is continuous on {x ∈ ℓ²(ℤ;ℝ): ‖x‖_∞ ≤ 1}, H_A = Σ_{s=2}^5H_s+O(‖x‖_6⁶) with forms H_s of finite range of type (R) [III, Section 2]; H_2(x) = ½∫A(2cos φ)|x̂|²dm. By [II, Lemma 5.2] and its proof, for small sup norms
(5.1) ‖∇H_A(x)‖_2² ≤ CH_A(x), H_A(x+ρ) ≤ 2H_A(x)+C‖ρ‖_2².

**Step 1.** *For s = 3,4,5 the symbol of H_s vanishes at (0,…,0) at least to the order 12−2s.* Let o_s be the order there, and suppose w := min_{2≤s≤5}(2s+o_s) < 12 (o_2 = 8). For v^t_j = t²u^t(tj), u^t ∈ C_c^∞(ℝ;ℝ) smooth in t ∈ [0,t_0], [III, Lemma 4.2(a)] gives H_A(v^t) = t^{w−1}(E_0(u⁰)+O(t)), where E_0 is the sum of the corresponding energies for the s with 2s+o_s = w. (The remainder is O(t^{11}).) Let g ∈ C_c^∞(ℝ;ℝ), α^t_n = tg(tn), x^t = Γ(α^t). Since W_A = 4sin²θ(2−2cos θ)⁴ ≤ 128(1−cos θ)⁵, [III, Lemmas 2.6 and 4.1] give H_A(x^t) = ½H_{W_A}(α^t) ≤ Ct^{11}. For all j put a = α^t_{j−2}, β = 1+α^t_{j−1}, γ = 1−α^t_{j−3}, v^t_j = (1−a)β+(1+a)γ−2. The Geronimus relations say x^t_j = v^t_j for odd j, and for even j
(1+½x^t_j)² = (1−a²)βγ = (1+½v^t_j)²−¼[(1−a)β−(1+a)γ]²,
where (1−a)β−(1+a)γ = α_{j−1}−2α_{j−2}+α_{j−3}−α_{j−2}(α_{j−1}−α_{j−3}) = O(t³). So x^t−v^t = O(t⁶) on O(1/t) places, ‖x^t−v^t‖_2² = O(t^{11}), and H_A(v^t) = O(t^{11}) by (5.1). Here v^t_j = t²u^t(tj), up to a shift, with u⁰ = 2(g'−g²). As w−1 < 11, E_0(2(g'−g²)) = 0 for all g. As in Steps 3 and 4 of the proof of [III, Lemma 8.1] this implies first E_0 = 0 and then that the parts of order o_s of the symbols with 2s+o_s = w vanish; a contradiction.

**Step 2.** *Write ∇H_3(x)_j = B_0(x,x)_j+(−1)^jB_1(x,x)_j with translation invariant bilinear forms of finite range. Then B_1(x,x) is a linear combination of products S^l(S−1)²x·S^{l'}x and S^l(S−1)x·S^{l'}(S−1)x.* With x^t, v^t as in Step 1, ‖∇H_A(x^t)‖_2 = O(t^{11/2}) by (5.1), so ∇H_A(v^t) = O(t^{11/2}) in ℓ², because ∇H_A is Lipschitz on ℓ² for small sup norms. ∇H_A(v) = A(J_0)v+∇H_3(v)+O(cubic), and the cubic terms are O(‖v^t‖_6³) = O(t^{11/2}) in ℓ². Let P_π be a smooth multiplier that is 1 near φ = π and 0 near φ = 0. P_πA(J_0)v^t and P_πB_0(v^t,v^t) are O(t^K) for all K. So P_π[(−1)^jB_1(v^t,v^t)] = O(t^{11/2}), and since B_1(v^t,v^t) is slowly varying, B_1(v^t,v^t) = O(t^{11/2}) in ℓ². On the other hand B_1(v^t,v^t)_j = t⁴(c_0(u^t)²+c_1t·((u^t)²)'+O(t²)) at tj; the ℓ² norms of the two terms are of the orders t^{7/2} and t^{9/2}. So c_0 = 0 and c_1 = 0. This means that the symbol of B_1, a Laurent polynomial Σc_{ll'}X^lY^{l'} (symmetric), vanishes at (1,1) to the order 2; so it is in the ideal (X−1,Y−1)².

**Step 3 (upper bound).** Let δ_0 be small, v̂ = χ(φ/δ_0)x̂, χ a cut-off as in [III, Section 6], ρ = x−v. Then ‖ρ‖_2 ≤ C‖(S−1)⁴x‖_2 and N_6(v) ≤ CN_6(x). By (5.1) H_A(x) ≤ 2H_A(v)+C‖ρ‖_2². In H_s(v), 3 ≤ s ≤ 5, only frequencies near 0 occur, so only the tuple (0,…,0). By Step 1, [III, Lemma 4.3] and Taylor's formula H_s(v) is a sum of forms with smooth symbols applied to ∂^{γ_1}v,…,∂^{γ_s}v, Σγ_i = 12−2s, γ_i ≤ 3. Hölder's inequality with 1/p_i = (2+γ_i)/12 (the sum is 1) and the Gagliardo–Nirenberg inequality ‖∂^iv‖_{12/(2+i)} ≤ CN_6(v)^{(2+i)/12} [III, Section 6.3] give |H_s(v)| ≤ CN_6(v). H_2(v) = ½‖(S−1)⁴v‖_2², and the remainder is ≤ C‖v‖_6⁶. So H_A(x) ≤ CN_6(x).

**Step 4 (lower bound).** Let ‖x‖_∞ ≤ δ ≤ 1/10. The spectrum of J_x is in [−3,3], and there A_2 := (4−y²)⁴ = (2+y)⁴A ≤ 625A. By [III, Remark 2.4] H_A(x) is the integral of A with respect to a positive measure that is carried by the spectrum of J_x and does not depend on A; so H_{A_2}(x) ≤ 625H_A(x). By [III, Theorem 1.5(b)] with m = 2, for small δ,
(5.2) ‖(S²−1)⁴x‖_2²+‖x‖_6⁶ ≤ CH_A(x).
Let v be as in Step 3, r = P_πx with the symbol χ((φ−π)/δ_0), u = x−v−r. On the frequencies of u and v the factor (e^{iφ}+1)⁴ is bounded from below, on those of u also (e^{iφ}−1)⁴. So ‖u‖_2+‖(S−1)⁴v‖_2 ≤ CH_A(x)^{1/2}, and N_6(v) ≤ CH_A(x). It remains to estimate r. We have ∇H_A(x) = A(J_0)x+∇H_3(x)+O_{ℓ²}(‖x‖_6³). Apply P_π. ‖P_πA(J_0)x‖_2 = ‖A(J_0)r‖_2 ≥ c‖r‖_2, because A(2cos φ) ≥ c on the support of the symbol of P_π. In P_π∇H_3(v+r+u) the terms with a factor r or u are at most C‖x‖_∞(‖r‖_2+‖u‖_2). The term B_0(v,v) has only frequencies near 0 and is annihilated by P_π. By Step 2, Hölder and the Gagliardo–Nirenberg inequality (exponents 4, 4 and 6, 3)
‖P_π[(−1)^jB_1(v,v)]‖_2 ≤ C(‖(S−1)v‖_4²+‖v‖_6‖(S−1)²v‖_3) ≤ CN_6(v)^{1/2} ≤ CH_A(x)^{1/2}.
With (5.1): c‖r‖_2 ≤ CH_A(x)^{1/2}+Cδ‖r‖_2, so ‖r‖_2 ≤ CH_A(x)^{1/2} if δ is small. Hence ‖(S−1)⁴x‖_2 ≤ C(‖(S−1)⁴v‖_2+‖r‖_2+‖u‖_2) ≤ CH_A(x)^{1/2}, and with (5.2) N_6(x) ≤ CH_A(x). ∎

*Remark.* Why 4 is the borderline: a slowly varying dj of size η and frequency ν acts at the other end point −2, where A ≠ 0, through the square of its first difference; this must be in ℓ². For multiplicity μ (r2) and ℓ^{μ+2} give Σ|(S−1)dj|⁴ < ∞ only if 4·3/(2μ+4) ≥ 1, i.e. μ ≤ 4. For μ ≥ 6 the condition fails [III, Proposition 11.2].

### III.6 Proof of Theorem III.1

*"If".* (a) b has no zeros on |z| = 1, so by Wiener's lemma b(S) is invertible on ℓ²(ℤ), and (r2) says dj ∈ ℓ². By Lemma II.0 and Theorem II.11 with k = 0 this is equivalent to Λ_A(J) < ∞, and dj ∈ ℓ² implies dj ∈ ℓ^r for r ≥ 2. (b) [I, Theorem 1(b)]. (c) [III, Theorem 1.2]. (d) Theorem III.9; for the zero −2 use −J, conjugated with diag((−1)^n): p_n is unchanged and q_n ↦ −q_n, that is, dj_j ↦ (−1)^jdj_j, and A(y) ↦ A(−y).
*"Only if".* Let the equivalence hold for A and r, and let A have zeros in [−2,2]. By Corollary III.7 all of them have the multiplicity μ = r−2. This also shows that r is unique. If μ = 2, we are in case (b). Let μ ≥ 4. By Lemma III.8 there are no zeros in (−2,2). If both 2 and −2 are zeros, this is (c). If only one of them is a zero, then μ ≤ 4 by [III, Proposition 11.2], and this is (d). ∎

**Consequences.** (i) The simplest weight that was open, A = (2−x)⁴, has the characterization (r2) and dj ∈ ℓ⁶. (ii) A = (2−x)⁴(2+x)² and all weights with zeros of different multiplicities have none; for the points 2cos(πl/N) with equal multiplicities μ ≥ 4 and N ≥ 2 there is none either (this was expected on the sheet). (iii) For all these weights the exact condition is (7.1).

## Part IV. Meaning, literature, weak points, proposed text

### IV.1 What this gives for the question of the sheet

The sheet asks: characterize Λ_A(J) < ∞ by (r2) and ℓ^p conditions on dj, with exponents given by the multiplicities, "or, where this is impossible, find the condition that has to replace them". The answer of this report, for every polynomial A ≥ 0 and every J ∈ 𝒥:
1. *Where is it possible?* Theorem III.1: exactly if A has no zeros in [−2,2], or only double zeros, or exactly the zeros ±2 with equal multiplicities, or only one zero, at 2 or at −2, of multiplicity 4. The exponent is then multiplicity + 2.
2. *What replaces it?* Theorem II.11: Σ_n|(q_{n+k},p_{n+k+1})−Ψ_A(q_n,p_{n+1},…,p_{n+k})|² < ∞ (2k = number of the zeros of A in [−2,2] with multiplicity), and, only if A(2)A(−2) = 0, a second sum of explicit nonnegative terms g_A(s_n). If A(2)A(−2) ≠ 0, the linear part of the first condition is (r2) (Proposition II.14; for A(2)A(−2) = 0 we have not proved this); Ψ_A is an algebraic function that is given by the equations (9.2), (9.3).
So, at least for A(±2) ≠ 0, (r2) does play the role that the authors expected: it is the linearization of the exact condition; the ℓ^p conditions are replaced by the nonlinear part of Ψ_A.
*What stays open.* (i) Whether for A(2)A(−2) = 0 the second sum in (7.1) can be omitted if Ψ_A is replaced by Ψ^•_A (Theorem II.12: this one-term condition is sufficient). (ii) More explicit forms of (7.1) (decompositions, ℓ^p conditions for corrected sequences) for interior zeros of multiplicity ≥ 6 and dj ∉ ℓ⁶; for multiplicity ≤ 4 they are in [II]. (iii) Kupin's weights (4−x²)^{m−1/2} with even m and J with eigenvalues (there A < 0 outside [−2,2]) are not covered by Part II; for spectrum [−2,2] Theorem I.3 applies.

### IV.2 Literature and credit

*Local densities.* That for every A there is a continuous function g ≥ 0 of finitely many neighbouring coefficients, g = h+γ(x_2,…)−γ(x_1,…), with Λ_A(J) < ∞ iff Σg∘τ^k < ∞, is due to Nazarov, Peherstorfer, Volberg and Yuditskii (Lemma 3.1, Corollaries 3.3, 3.4 of arXiv:math/0311469; the proof is by duality, g is not computed); on the circle Denisov and Kupin (J. Approx. Theory 139 (2006), Lemma 2.2, Theorem 2.3). A sum with explicit terms of both signs is in Golinskii–Zlatoš (arXiv:math/0509192, Theorem 3.3), and "abstract gems" by large deviations are in Breuer–Simon–Zeitouni (arXiv:1703.00653, Theorem 3.5) and Gamboa–Nagel–Rouault. In none of these papers is the density compared with the square of a deviation from an explicit recursion.
*Minimizers of weighted entropies.* Lemma I.1 is essentially known in systems theory: Byrnes, Georgiou, Lindquist, IEEE Trans. Automat. Control 46 (2001), 822–839 (minimizers of −∫Ψlog(1−|f|²) with interpolation conditions, f = b/a, |a|²−|b|² = Ψ; for general log-integrable Ψ see J. Karlsson's thesis, KTH, Paper A). The dual problem of Proposition II.5 (maximize ∫P log Q−⟨c,Q⟩) is the convex functional of Byrnes, Gusev, Lindquist (SIAM Review 43 (2001), 645–675) and Byrnes, Lindquist (Integral Equations Operator Theory 56 (2006), 163–180: moment problem with complexity constraint, also with singular parts on the boundary); there on compact intervals or the circle, here on ℝ with polynomials that are ≥ 0 on ℝ.
*Stripping.* The step-by-step sum rules are due to Killip–Simon (Ann. of Math. 158 (2003)) and Simon (J. Funct. Anal. 214 (2004), 396–409). The representation of m by its argument is Krein's; formula (2.2)–(2.3), that is, that both F⁰ and its stripped version are *convex* in ξ with linear constraints and that their difference is the eigenvalue term D(ξ), we have not found in print.
*By-product.* The idea of Part I (value function, convexity of −log(1−|ω|²), telescoping) is taken from Section 12 of the blind reconstruction A of the target simon-one-critical-point; Part I is a checked and slightly stronger version (Lemma I.2 for all |a_i| ≤ ϱ < 1; no smallness).
*Part III.* See the credits after Theorem III.1. For A = (4−x²)² the condition is Kupin's (2004). Mechanisms: Lukic (2013) for different multiplicities, [III] for the gauge argument and for one end point with multiplicity ≥ 6.
*Verdict.* NEW AS FAR AS WE CAN TELL: Theorems I.3, II.11, II.12, III.1, III.9 and Propositions II.13–II.15 (searches of 30 December 2026: six web searches with the names above and with "higher-order Szegő", "generalized sum rules", "minimizer", "rational covariance extension", "one endpoint", "fourth differences"; the texts of NPVY Section 3, Denisov–Kupin, Golinskii–Zlatoš, Breuer–Simon–Zeitouni, Karlsson's thesis and the preprints of 2026 on Lukic's conjecture were inspected). KNOWN in essence: Lemma I.1, the dual problem in Proposition II.5.

### IV.3 The steps an auditor should attack first

1. Lemma II.2: sign and branch of B on (−∞,−2), the identity (2.1), the skew-symmetry of the Hilbert transform. Formula (2.3): the sign of D. (Numerical check: programs `line_lib.py`, `solve2.py`: e(w) = 0 at y = Ψ_A(s) to 14 digits for x², x⁴, (x−1)⁴, x²(x−1)², x⁶, x²(x−1)⁴.)
2. Proposition II.5(c): KKT conditions when ρ_s has real zeros (masses at zeros of A inside (−2,2) do occur, for example A = x², q = 0, p < 1), the bipolar argument with the point at infinity, and the use of deg ρ_s = d.
3. Proposition II.9(ii): the convexity argument uses the convex combination ξ_m, which has values ½ outside [−2,2]; σ_m then has absolutely continuous spectrum there. This is allowed, because F⁰ and Proposition II.5(a) are for arbitrary probability measures with compact support.
4. Proposition II.9(iii): 0 ≤ ξ_s+τδ ≤ 1, Lemma II.6(b), and f'(0) = 0.
5. Lemma II.8 (Boole's identity) and its hypotheses for J̃.
6. Theorem II.11 "⇒": Λ_A(J^{(N)}) ≥ V(s_N) and the use of Denisov's theorem; "⇐": the windows of the truncated matrices.
7. Lemma III.4: the averaging, in particular θ_0 = π/2 (numerical check: `check_part3.py`).
8. Lemma III.6: the Wiener norm recursion in (1), and H_1(x) ≤ C‖x‖_2².
9. Theorem III.9, Step 1: the exact identity for (1+½x_j)² and the inequality W_A ≤ 128(1−cos θ)⁵; Step 2: the vanishing of c_0, c_1; Step 4: the comparison with (4−y²)⁴ and [III, Theorem 1.5(b)]. (Numerical check: `check_edge4.py`: quotients between 0.3 and 1.5.)
Dependencies on unrefereed texts of this project: Part I and Part II (Theorems I.3, II.11, II.12, Propositions II.5–II.15): none. Part III: [I, Theorems 1(b), 2, Proposition 7.2], [II, Lemma 5.2], [III, Theorems 1.2, 1.5(b), Lemmas 2.3, 2.5, 2.6, 4.1–4.3, 4.6, 8.1 (Steps 3, 4), Propositions 5.2, 11.2].

### IV.4 Proposed text for the sheet (LaTeX)

```latex
\medskip\noindent\textbf{Theorem 19} (an exact condition for every weight). \emph{Let $A\ge0$ be a polynomial, and let
$2k$ be the number of its zeros in $[-2,2]$, counted with multiplicity; replace $A$ by the monic polynomial with these zeros.
For $s=(q_0,p_1,\dots,q_{k-1},p_k)$ near $(0,1,\dots,0,1)$ there is exactly one probability measure
$\sigma_s=\frac1{2\pi}\frac{A\sqrt{4-x^2}}{\rho_s}\,dx+\sum_z\tau_z\delta_z$ with these first coefficients, where $\rho_s$ is a
polynomial of degree $2k$, $\rho_s\ge0$ on $\R$, $\tau_z\ge0$, $\rho_s(z)=0$. Let $\Psi_A(s)$ be the next pair
$(q_k,p_{k+1})$ of its Jacobi matrix $J_s$, and $g_A(s)=\sum F_A(b)-\sum F_A(a)\ge0$, $b$ and $a$ the eigenvalues outside $[-2,2]$ of
$J_s$ and of $J_s$ without the first row and column. Then for $J\in\mathcal J$: $\Lambda_A(J)<\infty$ if and only if $p_n\to1$,
$q_n\to0$ and}
\[
\sum_n\bigl|(q_{n+k},p_{n+k+1})-\Psi_A(q_n,p_{n+1},\dots,q_{n+k-1},p_{n+k})\bigr|^2<\infty,\qquad
\sum_ng_A(q_n,p_{n+1},\dots,q_{n+k-1},p_{n+k})<\infty .
\]
\emph{If $A(\pm2)\ne0$, then $g_A=0$ near the free coefficients, the second condition is void, and the linear part of the first one is
\textup{(r2)}.}

\medskip\noindent\textbf{Theorem 20} (classification). \emph{There is an $r$ such that $\Lambda_A(J)<\infty$ is equivalent to
``\textup{(r2)} and $dj\in\ell^r$'' for all $J\in\mathcal J$ if and only if $A$ has no zeros in $[-2,2]$, or only double zeros, or
exactly the zeros $2$ and $-2$ with equal multiplicities, or only one zero, at $2$ or at $-2$, of multiplicity $4$. If there are zeros,
$r$ is their multiplicity plus $2$.} In particular, for $A=(2-x)^4$ the condition is \textup{(r2)} and $dj\in\ell^6$.

\medskip\noindent\textbf{Theorem 21} (the circle, every weight). \emph{Let $W\ge0$, $W\not\equiv0$, be a trigonometric polynomial of
degree at most $L$. For a polynomial $B$ of degree at most $L-1$ let $|A_B|^2=W+|B|^2$ on $|z|=1$, $A_B$ a polynomial without zeros
in $|z|<1$, and for $a\in\mathbb D^L$ let $B$ be the one for which $B/A_B$ has the first $L$ Schur parameters $a$; let $\Psi_W(a)$ be
the next one. Then $\int W\log w>-\infty$ if and only if $\alpha_n\to0$ and
$\sum_n|\alpha_{n+L}-\Psi_W(\alpha_n,\dots,\alpha_{n+L-1})|^2<\infty$.}
```

### IV.5 Numerical checks (evidence only; no proof depends on them)

Programs and outputs are in `code_A/`.
* `check_step.py`: Λ_A(J) = t(w)+Λ_A(J^{(1)}) for random matrices with eigenvalues outside [−2,2] and four weights, both sides computed independently: agreement up to 8 digits, except where σ' has a very narrow peak near ±2 (error of the quadrature).
* `solve2.py`: ρ_s from its roots, Ψ_A from (9.3), the tail from Proposition II.13(c), V and e from the definitions, for x², x⁴, (x−1)⁴, x²(x−1)², x⁶, x²(x−1)⁴: |e| ≤ 10^{−9} (mostly 10^{−14}) at y = Ψ_A(s), P_s²−A²(λ²−4) divisible by ρ_s up to rounding, and e(w)/|y−Ψ_A(s)|² between 0.25 and 8.6, without a trend for s → s⁰.
* `edge2.py`: A = (2−x)² with states for which σ_s has an eigenvalue: e/(|y−Ψ_A|²+g_A) between 0.24 and 4.6, g_A(s')/e ≤ 0.37.
* `check_part3.py`: Lemma III.4 for θ_0 = 0.7, π/2, 2.0: convergence with an error of order t.
* `check_edge4.py`: Theorem III.9 for slow waves with and without a component at frequency π: H_A/N_6 between 0.3 and 1.5.
* `kdv2_critical_points.py`: Remark 2 in II.8: three critical points in a small sector of the data; the energies of two of them cross.

### IV.6 What was tried and does not work

1. The true value function inf Λ_A as a potential: the minimizer jumps if A(±2) = 0 (II.8, Remark 2).
2. Convexity in the reflection coefficient, as on the circle: with eigenvalues the reflection coefficient has poles in the disc, and the argument of Lemma I.1 breaks down. In Krein's variable ξ the eigenvalue sum is half of the weighted total variation of ξ plus an affine term; this is convex, but the values 0, 1 outside [−2,2] are not a convex constraint. The solution was to give up the eigenvalue sum: F⁰ and its stripped version t+F⁰∘(stripping) are both convex on the set of *all* measures.
3. Removing the second sum in (7.1) by a pointwise comparison of Ψ_A and Ψ^•_A (II.8, Remark 1).

### IV.7 Quoted theorems

* *Rakhmanov.* If the density w of the absolutely continuous part of a probability measure on the unit circle is > 0 a.e., then its Verblunsky coefficients tend to 0. (E. A. Rakhmanov, Math. USSR Sb. 32 (1977), 199–213, and 46 (1983), 105–117; B. Simon, Orthogonal Polynomials on the Unit Circle, Part 2, Theorem 9.1.1.) Used in Theorem I.3, "⇒", only: F(f_0) < ∞ gives |f_0| < 1 a.e., because W has finitely many zeros, and w = (1−|f_0|²)/|1−zf_0|² > 0 a.e.
* *Geronimus.* The Verblunsky coefficients of μ are the Schur parameters of its Schur function (Simon, Part 1, Theorem 3.1.4), and w = (1−|f_0|²)/|1−zf_0|² a.e. (Part 1, Chapters 1 and 3).
* *Denisov.* If J is a bounded half-line Jacobi matrix with essential spectrum [−2,2] and σ' > 0 a.e. on [−2,2], then p_n → 1 and q_n → 0. (S. A. Denisov, Proc. Amer. Math. Soc. 132 (2004), 847–852.) Used in Theorem II.11, "⇒", only.
* *Semicontinuity of the entropy.* If finite measures ν_n → ν' weakly on a compact space, then ∫log(dν/dν')dν ≤ liminf∫log(dν/dν_n)dν for a fixed finite measure ν (R. Killip, B. Simon, Ann. of Math. 158 (2003), Section 5, Corollary 5.3). Used in Lemma II.10.
* Fejér–Riesz factorization, Brouwer's invariance of domain, the bipolar theorem in finite dimensions, skew-symmetry of the Hilbert transform on L²(ℝ), the boundary behaviour of Cauchy integrals (Plemelj), Hurwitz's theorem.
* NPVY = F. Nazarov, F. Peherstorfer, A. Volberg, P. Yuditskii, Int. Math. Res. Not. IMRN 2005, no. 3, 155–186, arXiv:math/0311469. It is used in Part III only (through [I]–[III]); Parts I and II do not use its sum rule.

FINAL VERSION of this report (before the audit).
