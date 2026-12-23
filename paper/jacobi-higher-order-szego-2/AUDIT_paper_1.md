Curated by Paata Ivanisvili

# Paper audit 1: `paper/jacobi-higher-order-szego-2`

Audited file: `main.tex`, md5 8b283bcc60ddac63974eb207359e5f0b (20 pages). 22 December 2026, 11:45–12:20 PT. The report and the folder of the other auditor were not opened.

## 0. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 11.**

All theorems, corollaries, lemmas and propositions are correct as printed, and their proofs are complete. The fixes concern credit (F1–F4), one unproved sentence about the open cases (F5) and precision of wording (F6–F11). They are in `code_audit1/fixes.diff` (`patch -p1` in the paper folder). The patched file compiles without warnings, 20 pages.

## 1. Proof check

I derived every formula again and checked every estimate. "Once" marks the statements that, by STATUS.md, are not covered by both earlier checks.

| Place | Result |
|---|---|
| 2.2, (2.1)–(2.4), Lemma 2.1 (truncation) | correct; bounded terms need only sup\|α_n\| < 1, which follows from α_n → 0 |
| Lemma 2.2 (quartic symbol) | correct; residues, the symmetry g* = −g and all four signs recomputed |
| Lemma 2.3 (K1)–(K3) | correct; (K3): κ_4 = w_k(8x̄²−x_ax_b−x_cx_d) + order 3 |
| **Lemma 3.1 (frozen waves), once** | **complete and correct.** (3.1) holds. No terms t², t⁴ occur (Lemma 2.3). The matrix e^{−iPtλ/2}T is I+tP·(…)+O(t²), so the eigenvalues are 1±tP(\|ζ_k\|²−λ²/4)^{1/2}+O(t^{3/2}), uniformly up to \|λ\| = 2\|ζ_k\|. The integral is π/16. Step 3: all relations that enter 𝒦_6, 𝒩_τ, Θ (τ critical: length 4; τ = τ': length 6) have length ≤ 6, so the index sets agree |
| 4.1, (4.1), (4.2) | correct |
| Proposition 4.1 | correct. Every term of Step 1 is negligible in the sense defined there. The order of choices is ϰ, then δ_0, then δ. The lo/hi splitting is needed only if τ is critical and is right there |
| Lemma 4.2, Theorem 1 | correct |
| **Lemma 5.1(a), once** | **complete and correct** (R translates, lower bound −max A independent of R) |
| Lemma 5.1(b)–(d), (5.5), Lemma 5.2 | correct; the cited facts are Theorem 1.4, (10) and Corollary 2.3 of the source, with the same J(n) |
| (5.9), B in (1.5) | correct |
| **Lemma 5.3, once** | **complete and correct.** The factor ½ comes from σ'_ac(2cosθ) = w/(2π sinθ). J(α) and J(0) differ only far away. ∫W_A log(1−zf_0) = 0 for n_0 ≥ deg W_A |
| Lemma 6.1 | correct |
| **Lemma 6.2 (form with δ^{1/3}), once** | **complete and correct.** Division by s(φ_3) ~ x_1+x_2 and s(φ_4) ~ x_1+x_2+x_3 is legitimate. In the second symbol the frequency φ_l+φ_4 is away from πℤ. The H_4 term is in case (K1), because otherwise some ω_i ∈ πℤ |
| Proposition 6.3 | correct |
| Theorem 2, (F1)–(F4), all implications | correct; the ℓ² errors in (ii) ⇒ (i) are uniform in n |
| Corollaries 1.1, 1.2, (7.1), case c = 0 | correct |
| **Example after Corollary 1.1, once** | **correct**; c ≠ 0 is needed: for c = 0 the constant wave cancels |
| Lemmas 8.1–8.3 | correct; the identities (8.6)–(8.9) hold exactly |
| **Proposition 8.4, once** | **complete and correct** (Π³+3ΠN*N reproduces all terms, also the one with [a,s]) |
| Theorem 3 | correct |
| Lemma 9.1, (9.1), (9.2) | correct; T_m'/T_m = m/z+O(z^{−2}) gives c = 4m |
| **Theorem 4 with truncation on ℤ, once** | **complete and correct**; the gauges differ by a constant orthogonal factor on the right, and all four local terms are invariant |

The paper does not go beyond the sheet (Theorems 12–14), except Proposition 8.4 and the example, which are proved in the paper.

## 2. Issues (all MINOR; exact texts in `fixes.diff`)

**Credit.**
- **F1 (Section 1.5).** For the critical points 0, π with multiplicities 2, 1 the paper says that (iii) ⇒ (i) was known for real α. Du's preprint states it for complex α: Corollary 4.26 assumes (S−1)²(S+1)α ∈ ℓ², (S−1)α ∈ ℓ⁴, α ∈ ℓ⁶. This is equivalent to (iii) by Breuer–Simon–Zeitouni, Theorem 2.6. Du's sum rule (4.89) is for complex coefficients. Added.
- **F2 (Lemma 2.2).** The formula is the symmetrized case k = 2 of Yan 2018, Theorem 2, which gives the symbols of all degrees (compared by hand and to 12 digits). A sentence with this credit is added; the short direct proof stays.
- **F3 (after Theorem 1).** Conditions of the type (iii), equivalent to Lukic's decomposition for all multiplicities, are in Breuer–Simon–Zeitouni, Section 2 (Theorems 2.1 and 2.4). Added.
- **F4 (inequality (4.1)).** It is due to Simon–Zlatoš (proof of Lemma 4.3, same constant); see also Breuer–Simon–Zeitouni, Theorem 2.5. Added.

**What is open.**
- **F5 (Section 1.7(1)).** "A quadratic correction of dj is not enough" is not proved, and it is false in the class in which the exact condition is known (J(α), α of bounded variation modulo a period). Let 2cosθ be the only zero, of multiplicity 6, with 3θ ∉ πℤ. For x = Γ(α) with slowly varying amplitude r ∈ ℓ⁸ the cubic terms outside ±θ have the frequencies ±θ+π, ±3θ, ±3θ+π. If B̃ is a quadratic expression of finite range that equals B on the waves ±θ, then B̃(x) contains the cubic expression 2B̃(ξ,B(ξ)). It has the same frequencies and free coefficients, because the symbol of B̃ at (±θ,±2θ) and (±θ,0) is not prescribed and the coefficients of B(ξ) are not 0. So a suitable B̃ removes these terms up to O(r⁴) ∈ ℓ² (example θ = π/5 in `check_line.py`: remainder of order ε⁴). Cubic terms do matter, but a quadratic expression can produce them. New text: "so terms of degree three have to be taken into account".

**Precision.**
- **F6 (Section 4.2).** χ has to be even; otherwise β_{−ω} = conj β_ω (Sections 6, 7) is false.
- **F7 (before Corollary 1.2).** α_n → 0 is not assumed, so the spectrum of J(α) can be smaller than [−2,2]. Then J(α) ∉ 𝒥 and Λ_A(J(α)) is not defined by the text. One sentence added.
- **F8 (after (1.5)).** The range x_j,…,x_{j+2K−1} is right only for the interpolation polynomials.
- **F9 (Lemma 3.1, Step 2).** The proof uses Pθ_k ∈ 2πℤ, not only that P is a period of α^t.
- **F10 (abstract).** The failure for multiplicity 3 is a known result; "by known examples" added.
- **F11 (after Theorem 2).** J ∈ 𝒥 is an assumption on the eigenvalues; wording adjusted.

## 3. Comparison with the literature (sources opened)

| Work | Finding |
|---|---|
| Nazarov–Peherstorfer–Volberg–Yuditskii (arXiv v3) | quotation verbatim; Theorems 1.4, 6.4, Lemma 6.8, Section 6.3, (10), Corollary 2.3 as used |
| Lukic 2013 | Conjecture 1.2 and Theorem 1.3 as cited; the counterexample is for the multiplicities 2, 1 at 0, π |
| Lukic 2016 | Theorem 1.1 as cited (first difference in ℓ²) |
| Golinskii–Zlatoš | Theorem 1.4 as cited (α ∈ ℓ⁴, all multiplicities) |
| Simon–Zlatoš | Theorems 1.3, 1.4 as cited; see F4 |
| Kupin 2004 | Theorem 0.1: weight (4−x²)^{5/2}, i.e. A = (4−x²)², J−J_0 compact; as cited |
| Laptev–Naboko–Safronov | Theorem 1.2: weight sin²2θ, i.e. A = x², no a priori assumption; as cited. Their Theorem 1.1 (A = U_m²) has an a priori assumption, so the credit to Theorem 6.4 of the source is right |
| Breuer–Simon–Zeitouni | Theorem 9.1 as cited (real α); see F1, F3, F4 |
| Du | Theorems 4.19, 4.52, 5.12 as cited; see F1 |
| Yan 2018, Yan 2026, Piao | as cited (Yan 2026 refutes only "decomposition ⇒ integral"); see F2 |
| arXiv:2601.12332 | marked as withdrawn by its author |
| Denisov–Kupin; Damanik–Killip–Simon, Theorem 10.1; Gamboa–Nagel–Rouault; Rouault; Missaoui | as cited |
| Companion paper | Theorems 1–6 and Proposition 7.2 as cited. Theorem 2 there applies, because A(±2) ≠ 0 here |

Journal data were compared with Crossref, or with the reference lists of the opened papers; no error. Two web searches (12:05 PT) found no earlier work that contains Theorems 1–4.

## 4. What the paper calls open

The two classes in Section 1.7 are exactly the complement of the solved weights. (1) An interior zero of multiplicity ≥ 6. (2) A(2)A(−2) = 0 and some zero of multiplicity ≥ 4. In (2), 0 or π is a critical point of W_A of multiplicity ≥ 3 (sin²θ gives order 2, a double zero at ±2 gives order 4). I know of no result that settles one of these classes for all J ∈ 𝒥. The partial results listed at the end of the section are stated correctly. Only the sentence in F5 has to be changed.

## 5. Form

Author line, pdfauthor and the acknowledgment sentence are as required. No warnings, no overfull lines, no uncited or missing references. The abstract and the introduction claim nothing beyond the theorems (after F5, F10).

## 6. Numerical checks (evidence only; `code_audit1/`)

`check_circle.py`: Lemma 2.2, (3.1), Lemma 3.1 for five configurations (the bound is approached as t → 0), Proposition 4.1 for complex α. `check_line.py`: Lemma 5.3 (12 digits), the correction B (energy of order ε⁶ with it, ε⁴ if it is changed by 20 per cent), Lemma 6.2 at resonances with sum 0 and π, F5. `check_blocks.py`: Lemma 8.1, (8.6)–(8.9), Proposition 8.4, Lemma 9.1, (9.2) for m ≤ 3.

## 7. Outside the paper

The sheet N149 needs the same two corrections: it lists the sufficiency in Theorem 9 for complex α as new (see F1), and it contains the sentence of F5 in "What remains", (i).
