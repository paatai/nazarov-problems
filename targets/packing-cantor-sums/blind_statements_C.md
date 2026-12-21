# Blind reconstruction C — statements only (target packing-cantor-sums, problem N191, badly approximable ratios)

Curated by Paata Ivanisvili. Written by the coordinator on 2026-12-20 (Pacific).

**Allowed reading.**
- The N191 sheet: `problems/N191-*/problem.tex`.
- Our verified paper `paper/packing-cantor-sums/main.tex`: its definitions, Theorem 5.1 (`thm:quant`), the lemmas of §5
  (`lem:transv`, `lem:interval`, `lem:count`), §5.4–5.5, and Lemmas 4.1–4.2 (`lem:criterion`, `lem:tight`). All of these may
  be used as proved.
- Published literature, cited with precise references. Download it to /tmp only.

**Forbidden.** `constructor_A.md`, `constructor_B.md`, `constructor_C.md`, `code_A/`, `code_B/`, `code_C/`, every audit and
blind file other than this one, `AUDIT.md`, and `NOTE.md` in `targets/packing-cantor-sums/`.

## Notation (as in the paper)

- 0 < a < 1/2. C_a = {(1−a)Σ_j ω_j a^j : ω_j ∈ {0,1}}, μ_a is its natural measure, and d_a = log 2 / log(1/a).
- s(b) = d_a + d_b, and b*(a) = 2^{−1/(1−d_a)}, so that s(b) < 1 if and only if b < b*(a).
- For I = [b₁,b₂] ⊂ (0, b*(a)): σ₊ = d_a + d_{b₂}, c₁ = 1 − 2b₂, and m ≥ 4/c₁ is an integer.
- ν_b = μ_a ∗ (μ_b ∘ S_{b^m}^{−1}), and 𝒞_ν(r) = (ν×ν){|x−y| ≤ r} is the correlation integral.
- P^s is the packing measure.
- E_K = {[0; c₁, c₂, …] : 1 ≤ c_i ≤ K} is the set of continued fractions with partial quotients at most K, and
  δ_K = dim_H E_K. F_K = Z + E_K.
- You may use without proof that H^{δ_K} restricted to E_K is Ahlfors δ_K-regular (finite conformal iterated function
  system with the open set condition), with a reference.

## Claims to reconstruct

Prove or refute each claim with your own proof.

**R1 (Ahlfors-regular parameter measures).** Let β ∈ (σ₊, 1]. Let π ≤ π̄ be finite Borel measures, with π carried by I,
such that for some 0 < c ≤ C < ∞:
- (U) π(B(x,ρ)) ≤ Cρ^β for all x ∈ R and ρ > 0;
- (L) π̄(B(x,ρ)) ≥ cρ^β for all x ∈ supp π and 0 < ρ ≤ b₁/2.

Then sup_{0<r≤1/2} ∫_I r^{−s(b)} 𝒞_{ν_b}(r) dπ(b) < ∞. Consequently P^{s(b)}(C_a + C_b) > 0 for π-almost every b ∈ I.
For π = Lebesgue on I this is the paper's Theorem 5.1.

**R2 (badly approximable ratios).**
- (a) Let 0 < a < 1/2 and K ≥ 2 with δ_K > d_a. For H^{δ_K}-almost every α ∈ F_K ∩ (0, δ_K/d_a − 1), the pair
  (a, b) = (a, a^{1/α}) satisfies log a / log b = α, d_a + d_b < 1 and P^{d_a+d_b}(C_a + C_b) > 0.
  - For a = 1/8 (d_a = 1/3) and K = 3, this covers H^{δ₃}-almost every α ∈ E₃.
- (b) For every a ∈ (0, 1/2), the set of b ∈ (0, b*(a)) such that log a / log b is badly approximable and
  P^{d_a+d_b}(C_a + C_b) > 0 has Hausdorff dimension 1.

**R3 (a computable badly approximable ratio).** Let a be rational, e.g. a = 1/8 with K = 3. There is a computable
irrational α ∈ E_K such that P^{d_a+d_b}(C_a + C_b) > 0 for b = a^{1/α}. Here "computable" means that an algorithm
outputs its partial quotients, all at most K.

**R4 (one box-counting scale suffices).** In the setting of R1, replace (L) by a box-counting bound
N(supp π, ρ_i) ≤ C ρ_i^{−β} along some sequence ρ_i ↓ 0. Here N(E,ρ) is the least number of intervals of length ρ
covering E. Then sup_i ∫_I r_i^{−s(b)} 𝒞_{ν_b}(r_i) dπ(b) < ∞ for r_i = e^{−1/ρ_i}. Hence P^{s(b)}(C_a + C_b) > 0 for
π-almost every b.

## What to write

Write `targets/packing-cantor-sums/blind_reconstruction_C.md`, with any code in `targets/packing-cantor-sums/code_blind_C/`.
- Give each claim a verdict: VALID, VALID WITH FIXES, INVALID (with a counterexample), or NOT RECONSTRUCTED.
- NOT RECONSTRUCTED means you could not find a proof, and you must name the smallest missing step. It is not a verdict
  that the claim is false.
- Each verdict must rest on your own complete proof.
- Also report anything in the literature that already proves a claim, in particular any earlier positivity result for a
  pair with badly approximable ratio. Cite it precisely.
