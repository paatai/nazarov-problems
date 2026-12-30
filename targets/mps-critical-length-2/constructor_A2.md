Curated by Paata Ivanisvili

# N138, additions to constructor_A.md: better rate, and the case of finitely many cosets (work log)

Started: Tuesday 29 December 2026, 16:57 PT. The main theorem (C(1) = 0) is in `constructor_A.md` and is frozen. This file is a work log; nothing here is needed for the main theorem.

## Plan
P1. Better rate: exponent close to 1/2 instead of 1/6 (weights of Gegenbauer type inside the runs, Poisson summation).
P2. The case named as "simplest undecided" on the sheet: Λ ⊂ ℤ ∪ (½+ℤ) (or finitely many cosets). Is the inequality true there?
P3. Which weights w_j make ∫_I|f| ≥ Σ|a_j|w_j true for all 1-separated sets?

## Log

**N1 (17:05 PT). Two cosets: plan for a PROOF of the inequality. [heuristic, main points checked in the continuous model]**
Obstruction in the known scheme: for jumps ½ the block functions T_k satisfy ‖T_k‖_2 ≤ C(log)^{1/2}2^{-k/2} only. But in L^q, q > 2, there is no loss.
(1) *Error terms with Hausdorff–Young.* Measure data b on J_k in the averaged norm (2^{-k}Σ_{J_k}|2^k b_λ|^p)^{1/p}, p = q/(q−2) ≥ 2, 2 < q ≤ 4. If ‖T_k‖_q ≤ C2^{-k/q} for all k,
then ‖T_k h_l‖_{q/2} ≤ C2^{-(k+l)/q}, and Hausdorff–Young (exponents q/2 → p) gives Σ_{k≥m, l>k} errors ≤ Cε in the averaged norm on J_m. Then iterate (the error is again admissible data).
(2) *Bounds for the interpolation, uniform in the pattern.* Continuous model: R = A ∪ B, G = u + iv analytic in a half-plane, v = 0 on A, u = y on B. Then u on A is a linear image of y with a POSITIVE
kernel (reflected/absorbed Brownian motion), norm ≤ 1 on L^∞. And for q > 2: Im G² = 2uv = 2yv on B and 0 on A, so by M. Riesz ‖G‖_q² = ‖G²‖_{q/2} ≤ C‖Im G²‖_{q/2} ≤ C‖y‖_q‖G‖_q, i.e.
**‖G‖_q ≤ C_q‖y‖_{L^q(B)} for all measurable A, B, 2 < q < ∞.** Dual: the synthesis operator b ↦ T̂ is bounded in ℓ^r for 1 ≤ r < 2.
(3) *Decay above J_k:* multiplier V_k of Theorem F (free half-axis below λ_1), if λ_j − λ_1 ≤ Qj.
To do: a discrete version of (2) (kernel comparison or an exact discrete identity).
Expected result: the inequality is TRUE for all 1-separated Λ ⊂ ℤ ∪ (½+ℤ) with λ_j − λ_1 ≤ Qj, constant c(Q). In particular for n runs of L elements alternately in ℤ and ½+ℤ.

**N2 (17:08 PT). The two key lemmas for Λ ⊂ ½ℤ. [proved]**

*Lemma A.* There is an absolute C such that for all g ∈ L²(0,1) and E(ξ) = ∫_0^1 g(τ)e(−ξτ)dτ:  Σ_{ξ∈½ℤ}|E(ξ)|⁴ ≤ C Σ_{ξ∈½ℤ}|E(ξ)E(ξ+½)|².
Proof. For x ∈ ℝ let N(x)² = ∫_ℝ|E(ξ)|²/(1+(ξ−x)²)dξ, u(x) = ∫_{x−1}^{x+1}|E|². (i) E(ξ)·sinc(ξ−x) has exponential type ≤ 3π and L² norm ≤ CN(x); so |E(z)| ≤ CN(x) for |z−x| ≤ ½.
(ii) For κ > 0 there is c(κ) > 0: if u(x) ≥ κN(x)², then ∫_{x−1}^{x+1}|E(ξ)E(ξ+½)|²dξ ≥ c(κ)N(x)⁴. Let x = 0, N(0) = 1. If this is false, there are E_j with N_j(0) = 1, u_j(0) ≥ κ and integrals → 0.
By (i) and N_j(x)² ≤ C(1+x²)N_j(0)² they are locally bounded in the strip |Im z| < ½; a subsequence converges locally uniformly to an analytic E with ∫_{−1}^1|E|² ≥ κ and E(ξ)E(ξ+½) = 0 on (−1,1). So E ≡ 0, a contradiction.
(iii) N(x)² ≤ Σ_{j∈ℤ}k_ju(x+j) with Σk_j = κ_0 < ∞, so ‖N²‖_{ℓ²(ℤ)} ≤ κ_0‖u‖_{ℓ²(ℤ)}. With κ = 1/(2κ_0) the x ∈ ℤ with u(x) < κN(x)² contribute at most ¼‖u‖² to ‖u‖²_{ℓ²(ℤ)}. As u ≤ 2N², (ii) gives
‖u‖²_{ℓ²(ℤ)} ≤ CΣ_x∫_{x−1}^{x+1}|E(ξ)E(ξ+½)|²dξ ≤ 2C∫_ℝ|E(ξ)E(ξ+½)|²dξ. By (i), (iii) Σ_{½ℤ}|E|⁴ ≤ CΣ_{x∈ℤ}N(x)⁴ ≤ C‖u‖². Finally E(ξ)E(ξ+½) is the Fourier transform of g∗(g e(−·/2)) ∈ L²(0,2), so by Parseval
∫_ℝ|E(ξ)E(ξ+½)|²dξ = ½Σ_{ξ∈½ℤ}|E(ξ)E(ξ+½)|². ∎

*Lemma B.* Let Λ ⊂ ½ℤ be finite and 1-separated, f = Σ_{λ∈Λ}a_λe(λτ), φ(ξ) = ∫_0^1f(τ)e(−ξτ)dτ. Then (Σ|a_λ|⁴)^{1/4} ≤ C(Σ_{n∈ℤ}|φ(n)|⁴)^{1/4}  (≤ C‖f‖_{L^{4/3}(0,1)}).
Proof. F = Σa_λe(λτ) has period 2. Put a_ξ = 0 for ξ ∈ ½ℤ∖Λ. With g(τ) = F(τ+1) on (0,1) and E as in Lemma A, a_ξ = ½(φ(ξ)+e(−ξ)E(ξ)), so |E(ξ)| = |2a_ξ−φ(ξ)|. **As Λ is 1-separated, a_ξa_{ξ+½} = 0 for all ξ ∈ ½ℤ.**
So |E(ξ)E(ξ+½)| ≤ 2|a_ξφ(ξ+½)|+2|a_{ξ+½}φ(ξ)|+|φ(ξ)φ(ξ+½)|, and with ℓ⁴ norms over ½ℤ Lemma A gives ‖E‖_4² ≤ C(‖a‖_4‖φ‖_4+‖φ‖_4²). As ‖a‖_4 ≤ ½(‖φ‖_4+‖E‖_4), we get ‖a‖_4 ≤ C‖φ‖_{ℓ⁴(½ℤ)}.
The values φ(m+½) = Σ_nφ(n)κ(m−n), |κ(j)| = 1/(π|j+½|), are a discrete Hilbert transform of (φ(n)); it is bounded in ℓ⁴ (M. Riesz). The bound by ‖f‖_{4/3} is Hausdorff–Young. ∎
(In L² the inequality ‖a‖_2 ≤ C‖f‖_{L²(0,1)} is false for these sets: Ingham. The exponent 4 is subcritical.)

**N3. Theorem 3 (two cosets), to be written in full.** For every finite 1-separated Λ ⊂ ½ℤ∩[1,∞): Σ_k 2^{−k/2}(Σ_{λ∈Λ, 2^k≤λ<2^{k+1}}|a_λ|²)^{1/2} ≤ C∫_0^1|Σa_λe(λτ)|dτ; in particular Σ|a_λ|/λ ≤ C∫_0^1|f|.

**N4 (17:22 PT). Theorem 3 in full generality (all 1-separated Λ ⊂ θ+½ℤ, RANK weights, absolute constant, arbitrary gaps). Complete proof found; to be written out in Part II below. [proved, text follows]**
Ingredients: Lemma A, B for all exponents 2 < q < ∞ (same proof); Lemma 3 (duality: ℓ^r synthesis, 1 < r < 2); Lemma 4 (for every finite F ⊂ ℤ weights 0 ≤ w_n ≤ 1, Σw_n ≥ #F/8, |Σw_n/(y−n)| ≤ C(1+1/dist(y,F));
from the explicit bounded analytic function (e^{U/2}−1)/(e^{U/2}+1), U = ∫_E dt/(t−z)); Lemma 5 (rising sun: Λ_{≤k} is covered by disjoint clusters Q with Σ|Q| ≤ 16·2^{k+1}, left of each Q at all scales density ≤ 1/16, so there are ≥ |Q|/2 free integers next to Q);
block functions T_k = Σ_Q (V_Q Ŝ_Q)^∨ with |T_k| ≤ C, ‖T̂_k‖_{ℓ^{4/3}} ≤ C2^{−k/4}, tails above J_m ≤ C2^{−k/4}2^{−(2/3)(m−k)}; damping in L⁴; iteration in the norm sup_k 2^{k/2}‖b‖_{ℓ²(J_k)}.

**N5. General positive theorem (contains gaps 5/3, all finite sets of cosets, and Theorem F of the sheet). [proof found; to be written in `constructor_A4.md`]**
*Theorem 5.* Let n ≥ 1, 0 ≤ ω < ½. If λ_1 < … < λ_N are 1-separated and the residues mod 1 of nλ_1, …, nλ_N lie in one arc of length ω, then ∫_I|Σa_je(λ_jt)|dt ≥ c(n,ω)Σ|a_j|/(1+λ_j−λ_1).
Finite sets of m cosets: Dirichlet gives such an n ≤ C^m, so the constant depends only on m. (n = 1: Theorem F. n = 2: ½ℤ. Gaps 5/3: n = 3.) The counterexample of constructor_A.md has no such n.
*Plan of proof.*
(P1) φ(ξ) = ∫_0^1 f e(−ξτ)dτ, R(ξ) = Σa_λ/(ξ−λ), R_ε(ξ) = Σa_λe(λ)/(ξ−λ); 2πiφ = R − e(−ξ)R_ε. h_+ = R(x+iη) ∈ H^q(C_+), h_− = −R_ε(x−iη) ∈ H^q(C_−).
(P2) Local lemma (compactness, for ALL 1-separated sets): for κ > 0 there is C with: for every x there is λ(x) ∈ Λ with |h_−(x) − e(λ(x))h_+(x)| ≤ (κ+Ce^{−2πη})N(x)+Cφ*(x), N = tangential maximal function of (h_+,h_−).
 Limit objects with φ = 0: if Λ_∞ has a gap > 1, then R = 0 (Liouville with an entire function whose zeros are moved outwards); if all gaps are 1, then R_ε − e(θ)R is constant.
(P3) q = 2n: h_−^n = e(nλ(x))h_+^n + small, and h_+^n ⊥ h_−^n in L²(ℝ). As Re(c_0e(nλ)) ≥ cos πω > 0, ‖h_±‖_q ≤ C‖φ‖_q, hence ‖a‖_{ℓ^q} ≤ C‖φ‖_{L^q} ≤ C‖f‖_{L^{q'}(0,1)}.
(P4) Criterion: if ‖a‖_{ℓ^q} ≤ A‖f‖_{L^{q'}(0,1)} for one q < ∞ for Λ ∪ {0,−1,−2,…} (λ_1 = 1), then Σ|a_λ|/λ ≤ C(q,A)∫_0^1|f|. Smooth blocks, block functions T_k = causal convolutions, damping in L^{2q}.

**N6 (18:20 PT). Log closed.** This file is a work log and claims nothing by itself. Where the results are written:
P1 (rate) → `constructor_A5.md`; P2 (cosets ℤ, ½+ℤ; N2–N4) → `constructor_A3.md`; N5 (general theorem) → `constructor_A4.md`; cosets of ⅓ℤ with rank weights → `constructor_A6.md`; intervals of length 1+δ → `constructor_A7.md`.
P3 (sharp order of the constant) was not worked out; `NOTE_sharp_order.md` is only a plan. Index with checksums: `SUPPLEMENTS_READY.txt`.

**N7. A numerical run that does NOT illustrate the smallness of the quotient. [numerical]** `code_A/full_example_exact_phase.py` evaluates the function of `constructor_A.md`, Section 4, with a_k = 1/k, n_k = 2k, 2 ≤ k ≤ K
(phases mod 1 in exact integer arithmetic, integral by stratified Monte Carlo, error not estimated; W = Σ|a_λ|/rank, computed approximately; M = Σ1/n_k):

| K | M | ∫_0^1abs(f) | ∫abs(f)/M | W | ∫abs(f)/W |
|---|---|---|---|---|---|
| 10 | 0.96 | 0.75 | 0.779 | 0.38 | 1.98 |
| 30 | 1.50 | 1.08 | 0.719 | 0.48 | 2.24 |
| 100 | 2.09 | 1.38 | 0.657 | 0.58 | 2.36 |
| 300 | 2.64 | 1.67 | 0.632 | 0.68 | 2.47 |
| 900 | 3.19 | 2.04 | 0.641 | 0.77 | 2.66 |

∫abs(f)/M decreases at first and is flat at the end; the quotient ∫abs(f)/W, which is the one in Theorem 1, INCREASES in this range and is far above 1. This does not contradict Theorem 1: M grows like log K, the constants in the proof are large, and for fixed α (here α = 1)
the bound C(δ+α)M+C_δM^{1/2} does not tend to 0 relative to M. But the run is no evidence for the theorem either. The evidence is the proof.
