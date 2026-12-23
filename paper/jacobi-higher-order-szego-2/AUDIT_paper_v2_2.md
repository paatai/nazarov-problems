Curated by Paata Ivanisvili

# Paper audit 2 of version 2: `paper/jacobi-higher-order-szego-2` (N149)

22 December 2026, 13:38–13:51 PT. FINAL.

**Object.** The new section `section_EF.tex` (md5 a392423da04b85d873624dc034c05b90; Section 8, "Coefficients in ℓ⁶ and zeros of arbitrary multiplicity"), inserted into version 1 (`main_v1.tex`, md5 4f87533b2cee0a04e7f8fdab91e70766) before "Block Jacobi matrices". Version 1 has two paper audits; its text was read again only where Section 8 uses it. The report of the other auditor of version 2 was not opened.

## Verdict: ACCEPT WITH FIXES — FATAL 0, MAJOR 0, MINOR 6

All statements of the section are correct and all proofs are complete. The six points are wording, citations, and the changes in the rest of the paper that the new section makes necessary. All are in `code_audit_v2_2/fixes.diff` (md5 8e8c0c57fbc1e76abc0ed68bcf27aaaa), relative to `main_v1.tex` with the section inserted (without its block of comments; md5 of this base 153c6fead8dd41392d28383213b429c7). Tested: 26 pages, no warnings.

## 1. The four places that had only the check of their author

| Place | Result |
|---|---|
| **(8.1), order ½m_ω instead of max m** | **Proof complete and correct.** The condition enters only in (G2), second statement: q = (z⁻¹−z⁻³)R−1 has a zero of order i ≥ ½m_ω, so q(S)ξ ∈ ℓ^{p_i} by (8.3), and 1/p_i = 1/6 + i/(3m_ω) ≥ 1/3. In ℓ³ is all that is used: Γ₂(α+ρ) ≈ Γ₂(α) for ρ ∈ ℓ³, α ∈ ℓ⁶. The inverse of Γ₁ that needs the full order m_ω in the sufficiency is u_ω, not R. The order cannot be lowered to 1 in general (test below). |
| **Remark after Theorem 6** | **Correct.** B_R(dj) ∈ ℓ³ ⊂ ℓ⁴. For m_ω ≤ 2 both forms of the condition are equivalent to Λ_A(J) < ∞. For dj ∈ ℓ⁴ the second condition holds automatically. |
| **Corollary 8.2 (A = x⁶)** | **Proof complete and correct.** (z⁻¹−z⁻³)·¼(z−z³) = sin²φ; order 2 at ±π/2 and 2 ≥ 3/2. The formulas for even and odd j and the translation into p_n, q_n were recomputed; all indices are in range for n ≥ 2. |
| **Proposition 8.1 (sharpness)** | **Proof complete and correct.** W = (cos θ − 1/√2)⁶, W(±3π/4) = 8. The resonant quadruples with one frequency ±3π/4 and three ±π/4 are those in the text, κ₄ = 2 there for all four places, so 16v. k₆ ≥ 4. The passage to the slowly decaying sequence: errors O(n^{−8/6}), Abel summation for the oscillating parts, Lemma 2.1. |

## 2. The rest of the section, line by line

- **Theorem 5, (ii) ⇔ (iii).** Correct; β^{(k)} ∈ ℓ⁶ ⊂ ℓ^{2m_k+2} for m_k ≥ 2, and for m_k = 1 the second product divides π_k.
- **Lemma 8.3.** Correct. The exponents satisfy 1/p_{i−1} + 1/p_{i+1} = 2/p_i; all sums converge absolutely for ζ ∈ ℓ²; the second difference of i(m−i)/2 is −1, so the convexity holds with the constant C₁^{i(m−i)/2}.
- **Section 8.3, list of the parts used for m_k ≥ 3.** Checked one by one: (2.4) and Lemma 2.1 are for every W ≥ 0; Lemma 2.2 for every W; (a)–(c) do not mention W; (K1), (K2) use only the orders of W and W′; (K3) for m_k = 1. **(8.4)**: correct, W″ has order 2m_k−2 and its argument is a linear form in x.
- **Proposition 8.4.** Correct. Degree 2: lower bound with ½|α̂|² ≤ … Degree 4: exponents 2, 6, 6, 6 in (K1), (K2) and for one factor v; exponents p_{j_i} with Σ1/p = 4/3 − 2/(3m) ≥ 1 exactly for m ≥ 2; the power of ‖∂^mβ‖₂ is 2 − 2/m < 2. In (K2) with two different points of type 1 the value of κ₄ is 0, so there are no mixed quartic terms, and the diagonal terms w_k‖β_k‖₄⁴ have the right sign. δ does not depend on λ.
- **Lemma 8.5, Theorem 5.** Correct. The truncation changes boundedly many bounded entries. For m_k = 1 membership in ℓ⁴ comes from 𝒟\*, for m_k ≥ 2 from α ∈ ℓ⁶.
- **Section 8.4.** Lemma 6.1 uses only Γ and ψ; the relation (6.3) follows from Lemma 5.3, which holds for every A. (8.6): correct, by absorption in the fixed-point equation.
- **Lemma 8.6.** Correct, also for m₁ ≠ m₂. The recursion g_{i−1,j+1} + g_{ij} = 0 is right in the stated range; it gives g_ij = 0 for i < m₁, j < m₂ in both cases m₁ ≤ m₂ and m₁ ≥ m₂; this is (8.7).
- **Proposition 8.7.** Correct; the term λ³‖r‖₂ is absorbed by ‖r‖₂² and C(λ).
- **(G1), (G2), Theorem 6.** Correct. *Necessity:* the limit α is the sum of a family and of v ∈ ℓ²; R(S)dj = α′ + ℓ³. *Sufficiency:* R(S)dj = α + ρ with ρ ∈ ℓ³ is derived from y without circularity (B_R(dj) ∈ ℓ³ is known from dj ∈ ℓ⁶); α vanishes for large negative indices, so the cut at 2n₀ changes finitely many entries; Lemma 8.5 is applied to W_A with the right assignment of the critical points.

## 3. MINOR points

- **2-1 (title, abstract, introduction, Section 1.7, bibliography).** They still describe version 1. New texts in the diff: subtitle "zeros of higher multiplicity"; two sentences in the abstract; one sentence each at the ends of Sections 1.1 and 1.2; one paragraph at the end of Section 1.3; a pointer in Section 1.5; a paragraph "Coefficients in ℓ⁶" in Section 1.6; kind (1) in Section 1.7 only for dj ∉ ℓ⁶ if A(±2) ≠ 0. The reference to the problem sheet is replaced by Theorem 6, and the item [N149] is dropped. No new claims.
- **2-2 (Section 8.3).** "From now on a weight is …" would also cover Sections 9 and 10. Better: "In the rest of this section".
- **2-3 (Proposition 8.1).** Say what w is ("as in Theorem 1").
- **2-4 (citations).** [Yan18, Theorem 4] for (ii) ⇒ (i) at one critical point; [Pi] is an unrefereed preprint; for the interpolation inequality [BSZ, Theorem 2.5] and [Yan18, Lemma 6]. The numbers for [Yan18] are those of the arXiv version; add this to the bibliography.
- **2-5 (Section 8.5).** ℰ_ω was defined in Section 7 for sequences on {0, 1, …}; say that it is now used on ℤ.
- **2-6 (after Theorem 6).** The remark on the second condition also applies to Theorem 2(iii): there b₂(S)(dj − B(dj)) ∈ ℓ⁴ can be replaced by b₂(S)dj ∈ ℓ⁴, because B(dj) ∈ ℓ³. One sentence; it makes the main theorem simpler to use.

## 4. Credit

Read again at the source: Yan, arXiv:2607.26419 (critical points 0 and π/2, multiplicities 3, 3, sequence c(n+1)^{−3/20}(1+(−i)ⁿ); he states that the exponent must be larger than 1/8 and at most 1/6): the comparison after Proposition 8.1 is accurate. First paper, Theorem 6(a) (s = 1/6 is allowed): accurate. Du, Theorems 4.45, 4.49, 4.60, 4.68, 5.9, 5.12 (all with α ∈ ℓ⁶ and an assumption on (S−1)α): those with a multiplicity ≥ 3 are special cases of his Theorem 5.9, which is cited. Lukic 2013, Theorem 2.1; Breuer–Simon–Zeitouni, Theorems 2.1, 2.4, 2.5; Yan 2018, Theorem 4 and Lemma 6: as cited. No new literature search was made; the claims of novelty rest on the searches recorded in the target.

## 5. Numerical checks (own programs, `code_audit_v2_2/`; no proof depends on them)

- `check_circle6.py`: (1) t⁻⁶ times the mean energy of the sequence α^t in the proof of Proposition 8.1, from the Schur recursion, minus 16(v²+v), for five values of v at t = 10⁻⁴: 4 with an error of at most 3·10⁻⁶. So k₆ = 4 numerically; the paper needs only k₆ ≥ 4. (2) Orders of κ₄ in (K1), (K2), (K3) for multiplicities up to 4: as stated. (3) Energy per site of slowly varying waves with the types (3,3), (3,2), (3,2,1), (4,3), (1,4,3), also at resonances, amplitude t and frequency shift t^{2/m} (t^{3/2} for both if m = 1): O(t⁶), as the estimates in the proof of Proposition 8.4 say.
- `check_line6.py`: energy per site of periodic Jacobi matrices with dj = Γ₁(α) + B_R(dj) for such waves α (exact traces, extended precision). With the smallest order that (8.1) allows, the energy divided by t⁶ converges or decreases as t goes from 0.04 to 0.0025 (to 0.001 for A = x⁶): A = x⁶ with the R of Corollary 8.2, and zeros of the multiplicities (2,6), (4,6), (6,4,6), (6,10), (8,2), resonances included. If R is exact only to order 1, the quotient grows in all these cases, for A = x⁶ like t^{−2/3}, as expected. So the condition (8.1) is of the right kind.

Not tested numerically: the necessity in Theorem 6 (proof only).
