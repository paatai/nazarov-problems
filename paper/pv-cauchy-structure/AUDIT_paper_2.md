Curated by Paata Ivanisvili

# Paper audit 2 of `paper/pv-cauchy-structure` (N054), draft 1

Audited file: `main.tex`, md5 d9210f8d80d42ebe313282548f62592e (same md5 at the start, 05:59, and at the end, 06:20 Pacific time, 22 December 2026). The report of the other paper auditor was not opened. Fixes: `code_audit2/fixes.diff`, md5 dd439dac29270e18b9b73e339182f409.

## Verdict: ACCEPT WITH FIXES

**FATAL 0, MAJOR 0, MINOR 11.** All theorems are correct as stated and their proofs are complete. I re-derived every step of Sections 3–10. The fixes concern one wrong symbol in the introduction, precision of credit, a warning about a weaker notion in the literature, and wording. `fixes.diff` was applied with `patch -p1` to a fresh copy: it compiles in three runs without warnings, 17 pages.

## 1. Statements and proofs

"Once" marks the statements that STATUS.md lists as covered by only one earlier check; they were checked line by line.

| Statement | Result | What was verified |
|---|---|---|
| Lemma 3.1 | correct | (a) from the Lipschitz bound; (b), (c) by integrating the local Lipschitz constant over the segment |
| **Lemma 3.2(a)**, S ≥ 0 for every admissible Φ (once) | **proof complete and correct** | the reduction (3.2) from Melnikov's identity; a < 2φ, \|Φ(p)−φ\| ≤ 0.02φ, d ≥ 0.97φ, a−b ≥ d²/(2a) ≥ 0.23φ ≥ 0.11a, b/Φ(x,z) ≤ 0.91a/φ; also the case of coinciding points. No negative value in 4·10⁶ random triples |
| Proposition 4.1 | correct | growth of the smeared measure in both cases; (4.3) by Lemma 3.1(c); scaling in the T1 step; both cases of the BMO condition (4.4); the inclusions 3r, 4r/δ, 5r/δ, 6r/δ; duality for D₁. N does not depend on inf Φ; (iii) is used only for discs centred in F; ε₁ depends on δ only, because λ = 6/δ |
| Lemma 5.1 | correct | the two error orders O_w(1), O_w(s^{1/2}); the finite case is needed, since a finite σ is not excluded beforehand |
| Lemma 5.2 | correct | Step 1; Step 2 with the constants 0.8, 1/8, 1/(9d); r_j > 0 uses (N4); limit τ is not a point mass; Step 3 with (5.1) at w = 0 |
| Section 6.1, Lemmas 6.1, 6.2, Section 6.5 | correct | scaling to (N1)–(N4); (6.5); both estimates of Lemma 6.1; dominant points, covering, the three conditions on 𝒢_i, the integrals 0.15 and 1/(40δ); c₀ = 10^{−6} does not depend on δ. Order of choices δ, Λ, ε is consistent |
| Proposition 7.1, Theorem 2(b), Theorem 1, Corollary 1.1 | correct | N depends on M only, uniformly in t; Fatou; exhaustion; Theorem C for each value |
| Lemma 8.1, Theorem 3 | correct | signs of the jump; the case a = ∞ in the converse |
| Theorem 4(a) | correct | (9.1) for all θ < 1; density and boundary values; mass \|E\| checked for two intervals |
| Theorem 4(b) | correct | normalisation of γ; expansion of d_y; 0.6 = 0.8·¾ = 2.4·¼; exponent 6/5 > 1; orientation in Green's formula; connectedness of the complement of the closure of E |
| Theorem 4(c), Corollary 1.2 | correct | (9.3) including the sign; Q has only isolated zeros because C∖(P∪E) is connected |
| **Remark 10.1** (once) | **proof complete and correct** | the doubling radii 20r₀; o(m) after normalisation; the later part of the proof of Proposition 7.1 does not use the lower density. One symbol is used twice (fix 9) |
| **Remark 10.2** (once) | **both parts complete and correct** | criterion with atoms via (2.1); example: the root equals −ab at 0, so the mass at 0 is +e/(ab); numerically total mass 1 and principal value −e/(abx) to 6 digits |
| **Remark 10.3** (once) | **proof complete and correct** | monotone limit of a non-negative integral |
| **Remark 10.4** (once) | **proof complete and correct** | Cν ∈ N⁺, Ψ outer, boundary values on and off E. The converse in Helson's theorem is not in the quoted statement but is immediate (the quotient is real where \|I₁\| = \|I₂\| = 1) |

*Theorem A against its source.* Opened: Nazarov–Treil–Volberg, Acta Math. 190. Theorems 0.1 and 0.3, Section 0.3.3 (bounded kernels, uniform estimates) and Section 1.1 (any λ > 1; averages over balls allowed) support it as stated. That discs centred on the support suffice is not said there; it is immediate (fix 8). The linear dependence on B by scaling is correct.

*Theorem C.* It is Theorem 1 of the companion paper with constant h.

## 2. Issues (all MINOR; exact replacements in `fixes.diff`)

1. **Wrong symbol.** Section 1.4, item (3): "contributes at least cA² per unit of mass". A is the area measure; it must be cΛ².
2. **Credit, Theorem 2 for positive measures.** Tolsa's Theorems 1.1 and 1.3 treat the sets {C_*μ < ∞} and {C_rμ = o(μ(B)/r)}. X(ν) contains both, but a point of X(ν) need not belong to either. The sentence now names the two sets.
3. **"But no positive one"** (after Theorem 4): a point mass on the arc is a positive solution. Added "without atoms".
4. **Conjecture 5.13** of Martínez-Finkelshtein–Rakhmanov is a conjecture: "asked whether" → "conjectured that".
5. **Missing credit.** Jones–Poltoratski, Theorem 1.4: for positive measures no singular continuous part on C¹ curves if the principal value exists. One sentence in "Positive measures".
6. **Theorem 5.4 of Melnikov–Poltoratski–Volberg.** The paper adds the hypothesis "absolutely continuous" without saying so. In the arXiv version the theorem has no such hypothesis, but the proof writes ω = g(x)dx, and by Corollary 1.1(b) the statement fails if ω has a singular part (E = an interval and a null Cantor set of positive capacity). The reader is told now. I could not open the published version, so the sentence refers to the arXiv version.
7. **A weaker notion in the literature.** Nazarov–Volberg–Yuditskii (arXiv:0711.0948) and L. Li (arXiv:2609.27133, Theorem 1.1) treat measures with C(ν) = 0 almost everywhere *with respect to length*; these can have a singular continuous part. A reader may take this for a contradiction to Theorem 1. Two sentences and two references are added.
8. **Theorem A:** one sentence why discs centred on the support suffice.
9. **Remark 10.1:** μ₀ means both the part in Theorem 2(b) and the localized measure. The latter is now μ₁.
10. **Lemma 5.2, Step 2:** the last sentence of Lemma 5.1 is never used, while its content is proved again for τ. Step 2 now quotes the lemma; three lines shorter.
11. **Remark 10.3:** "every subset" → "every Borel subset".

*Suggestion, not in the diff.* Before Corollary 1.2 one could say why the polar sets are compact: if P is countable and dense in the support of μ, then h = 0 on the support, and every μ is critical.

## 3. Literature

Opened and compared: Jaye–Nazarov (the quotation is exact; Section 1.2), Tolsa 2007 (Theorems 1.1, 1.3), Tolsa's survey (Section 5, Problem 4), Melnikov–Poltoratski–Volberg (Theorems 2.1, 5.4, arXiv version), Jones–Poltoratski (Theorems 1.1, 1.4), Nazarov–Treil–Volberg (both papers), Garcia–Mashreghi–Ross (Theorem 3.1), Martínez-Finkelshtein–Rakhmanov (Conjecture 5.13, Definition 3.6), Van Assche (Problem 5.1), the companion paper. Koide: abstract in the DOI record only; it agrees with the description. The derivation of Theorem 2(a) on a line from Jones–Poltoratski is correct.

Crossref agrees for the entries GMR, JN and MPV. Not opened: Léger, Federer, Ambrosio–Fusco–Pallara, Coifman–McIntosh–Meyer, John–Nirenberg, Mattila, Melnikov, Melnikov–Verdera, Volberg's book; their use is standard.

Searches on arXiv (complex measures with principal values of the Cauchy transform, reflectionless measures, finite maximal Cauchy transform) gave no earlier version of Theorem 1, 2(a) or 4(b), (c). The claim of novelty is worded with care.

## 4. Style

Author line, pdfauthor and the Acknowledgments sentence are as required; no other mention of tools; no e-mail addresses. Abstract and introduction claim nothing beyond the theorems. All references are cited; no overfull lines.
