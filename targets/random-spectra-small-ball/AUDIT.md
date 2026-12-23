Curated by Paata Ivanisvili

# AUDIT — target `random-spectra-small-ball` (N233, polynomials with few terms; 22 December 2026, PT)

**Status: VERIFIED (hostile audit and blind reconstruction, level 1). N233 stays PARTIAL; the question itself stays open for every p ∈ (1/2, 1).**

N233 (Nazarov, problem 5 of his problem page): let 1/2 < p < 1, and let A_n be a random set of ⌊n^p⌋ elements of {1, …, n}. Is there F > 0, independent of n, such that with probability 0.99 ∫_E|P|² ≥ F(|E|)∫|P|² for all P with spectrum in A_n and all measurable E of positive measure? Earlier results of the project: `targets/random-sparse-zygmund/AUDIT.md`.

## 1. Recorded statements (sheet N233, item (ix))

Notation: 𝕋 = ℝ/ℤ with normalized measure μ. For β ∈ (0, 1], **(D_β)** is the statement
sup Haar{y ∈ 𝕋^t : |Q(y)| ≤ η‖Q‖₂} → 0 as η → 0,
with the supremum over all t, all finite M ⊂ ℤ^t with rank Y ≥ β|Y| for all Y ⊂ M, and all Q(y) = Σ_{v∈M}c_v e(⟨v,y⟩) ≠ 0. β* is the infimum of all β for which (D_β) holds.

1. **Equivalence for few terms, except for one value of p** (Theorem 4(a), (b), Corollary 5).
   - If p < 1 − β*, there is F > 0 such that with probability → 1 the inequality holds for all P with spectrum in A_n and at most (log n)^{1/3} terms, and all E of positive measure.
   - If p > 1 − β*, the question N233 has a negative answer. For every F and every s_n → ∞, the inequality fails with probability → 1 for some P with spectrum in A_n and at most s_n terms.
   - So a positive answer to N233 for one p ∈ (1/2, 1) would imply (D_{1/2}), a small-ball bound for all Laurent polynomials whose exponents are a union of two linearly independent sets.
2. **β* ≤ 1/2** (Theorem 4(c)), from Nazarov's theorem of 1993 for spectra with bounded multiplicity of differences.
3. **Unconditional bound for large sets** (Theorem 3). With probability → 1, all P with spectrum in A_n and at most c(p)(log n/log log n)^{1/2} terms satisfy ‖P‖² ≤ M(p, μ(E))∫_E|P|² for all E with μ(E) > 1 − 1/k, k = ⌊1/(1−p)⌋ + 1.

Tools, not on the sheet: Theorem 1 (hereditary rank of small subsets of A_n modulo their short relations) and Proposition 2 (relations inside the subset).

## 2. Files

| File | md5 | Role |
|---|---|---|
| `constructor_A.md` | f7b546aac0751df8bc239f31e650fcd4 (12:09 PT, final; the audit also read the version of 12:04 PT, md5 1f790c13343036baa1525d566e6535e9; only remarks changed in between) | constructor; code in `code_A/` |
| `blind_statements_A.md` | bac9c2372baa2187aeeb7213a88f4df6 | statements for the blind reader |
| `blind_hints_A.md` | 6d4e280d2de85101c7e3e9afd98cf076 | hints; not opened by the blind reader |
| `audit_hostile_A.md` | 5352b8e267dbd2ee0dfea55de820aae1 (final 12:41 PT) | hostile audit; code in `code_audit_A/` |
| `blind_reconstruction_A.md` | 05fdb738b683325d9c804e2df049401b (final 12:21 PT) | blind reconstruction, level 1; code in `code_blind_A/` |
| `SKETCH.md` | f1358bfb9bd0fe146a6deb13d78e8821 | ideas of the constructor |

All programs are numerical evidence only; no proof uses them.

## 3. Checks

| Check | Time (PT) | Result |
|---|---|---|
| Hostile audit A | 12:07–12:41 | Theorem 1, Proposition 2, Theorems 3, 4 and Corollary 5 VALID; Theorem 4(a) is an implication whose hypothesis is (D_α) for some α < 1 − p. Nazarov's Theorem 3.6 was read in the original. The fixes concerned only the text for the sheet |
| Blind reconstruction A (level 1) | 12:07–12:21 | all statements VALID, own complete proofs, no correction |
| Third reading | 13:34–13:38 | by the recorder, who is also the hostile auditor. The blind report was opened only after the audit was final. The statements agree; no gap |

**The proofs are different in three places.**
- *Comparison of 𝕋 with the torus 𝕋^t.* The constructor compares characteristic functions with a Gaussian weight (Jacobi–Anger expansion). The blind reader compares the moments of |P|² and |Q|² up to order ≈ s/η² with one explicit polynomial.
- *Theorem 1.* The constructor counts the spaces of relations through the heights of a basis; the blind reader counts lists of short spanning vectors.
- *Theorem 4(a) for small n.* The constructor uses Turán's lemma in Nazarov's form; the blind reader uses compactness.

Theorem 4(b), (c) and Corollary 5 use the same ideas in both: homogenization (v, 1), a second-moment count of copies of M in A_n, and the bound 1/(2β−1) for the number of representations of a difference. The blind reader also proves the Rado–Horn theorem from scratch.

## 4. Fixes (applied on the sheet)

- "A torus form of problem N132 for two Sidon sets" is replaced by what is proved: a positive answer to N132 for two spectra with R ≤ 1 implies (D_{1/2}). The converse is not known.
- "For many terms: everything is open" is replaced by the exact open points (Section 6).
- The measure in (D_β) is defined.
- Credit added: J. Rué, C. Spiegel, A. Zumalacárregui, Math. Z. 288 (2018), Theorem 1.2 (found by the blind reader; checked on Crossref and in the text of the preprint).
- In the mechanism paragraph: the copies of M in A_n are affine images {⟨v,θ⟩ + θ₀}, not images under homomorphisms. For β ≤ 2/3 a set M can contain v, w and −v−w, and then no homomorphism makes all its values positive.

No text of `constructor_A.md` needs an erratum.

## 5. Known and new

- Known: Nazarov's Theorem 3.6 (1993); the theorem of Rado and Horn; the existence of configurations with a rank condition in random sets (Rué, Spiegel, Zumalacárregui, Theorem 1.2), so the first half of the proof of Theorem 4(b) is known in substance. Theorem 1 and Proposition 2 are standard counting arguments. Theorem 4(c) is a direct consequence of Nazarov's theorem.
- **New as far as we can tell:** Theorem 3, Theorem 4(a), (b) and Corollary 5. Searches of 22 December 2026 by the constructor (OpenAlex), the hostile auditor (web, arXiv) and the blind reader (web, arXiv): no work on polynomials with few terms and random spectrum for p > 1/2, and none on (D_β).

## 6. What stays open

- N233 itself, for every p ∈ (1/2, 1).
- For polynomials with few terms: the number β* ∈ [0, 1/2]; (D_β) for every β ≤ 1/2; and the case p = 1 − β*.
- Polynomials with more than about (log n)^{1/2} terms are not touched (except by the negative direction, Theorem 4(b)). For them items (i)–(viii) of the sheet give results for special sets E.

## 7. Notes in this folder that are not recorded

- `supplement_A.md` (12:24 PT, md5 efaa6136102d2809cad06e6b3d1f0957): **unverified note**, not on the sheet. It has only one reading, by the hostile auditor (Section 5 of his report; no gap found), and no blind reconstruction. It claims a larger range in Theorem 3, at most c(p) log n/log log n terms, and that the reduction through short relations stops at about C log n terms.
- `audit_hostile_A.md`, Section 8: a remark for further work on (D_β) with β ≤ 1/2. Two short arguments remove the two obstacles named in Section 6 of `constructor_A.md`. A conditional Gaussian approximation is still missing. Not a claim.
- `blind_reconstruction_A.md`, Section 10, Remark 2: if the constant for a union of k spectra with R ≤ 1 has a bound that depends only on k and μ(E), for every k, then β* = 0. Same argument as Remark 5.2 of the constructor; not on the sheet.
