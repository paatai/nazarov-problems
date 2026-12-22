Curated by Paata Ivanisvili

# CONFIRM — paper/log-integrability-spectra (problems N128 and N127)

Independent reading of the merged paper, 21 December 2026, Pacific time. First version 17:41, final version 17:47.

- `main.tex` that I read: md5 `dafbf8d8b7fe8e1bc71d74091c2ec3ef` (881 lines, 18 pages). `main.pdf` (md5 `68319d0cf3b7df8143f7c1b062fc4257`) has the same text as my own build.
- **Verdict: CONFIRMED WITH CORRECTIONS.** Every numbered statement is correct and is covered by the verified reports, and every proof closes. There are two small corrections of wording (Section 2; exact replacements given): one sentence on earlier work
  leaves the order of the quantifiers open, and one pronoun lost its antecedent when a fix was inserted. Neither is a mathematical error.
- **Order of the quantifiers in the second example.** Theorem 4 says: for every q > 4 there is a set Λ. The set depends on q (that is, on ε in Λ(4+ε)). This is stated correctly at every place where it occurs, see Section 3.

## 1. The demanded fixes

The changed passages were compared word by word with draft 1 (md5 `cc30534e47b2cc6d2845da69d6061de0`).

| Fix | Place in the final text | Result |
|---|---|---|
| Audit 1, M1 (Zygmund's theorem: Vol. I, Chapter V, Section 6) | Section 1.1 | present |
| M2 (𝐏 and 𝐄 used for other variables) | Section 1.4, parenthesis | present; Section 4 is named in addition, rightly (the random set J) |
| M3 (Levin–Livshits: proximate order) | Section 1.5 | present, correct |
| M4 and Audit 2, 4 (Erdős's argument) | Section 1.5 | present, merged; the statement for R(Λ) < ∞ is correct, and Λ does not clash with the spectrum in the lines before |
| M5 (n is an odd prime) | Section 1.5 | present |
| M6 (normalization of the coefficients) | Section 1.6 | present, correct; it is Lemma 2.1 with N = O(M_i^s), m = 2M_i |
| M7 (average at least 1/4 outside a set of measure 2e^{−κk}λ₄(F)⁴) | Section 1.6 | present, correct; it agrees with the proof of Theorem 5 |
| M8 (the coupling has a small error) | Section 1.6 | present, correct |
| M9 (constants given by a formula) | Section 1.8 | present, correct |
| M10 (choice of p₁) | Section 2.4 | present, correct; the conditions depend only on s and hold for all larger primes |
| M11 (start of the induction) | Section 2.4 | present, correct; the hypotheses p > max(s, 2D) of Lemma 2.2 hold at both places |
| M12 (4 ≤ e^{M_i}) | Section 2.5 | present, correct: p₁ ≥ 7 gives M_i ≥ 2 |
| M13 (the criterion for cyclic vectors is classical) | Section 3.1 | present, correct; it needs correction 2 below |
| M14 (Duren, Theorems 2.2 and 3.4) | Section 3.1 | present |
| M15 (normalization ‖f‖₂ = 1) | Section 3.2 | present, correct: log(1+t/c) ≥ c⁻¹log(1+t) for c ≥ 1, t ≥ 0 by concavity |
| M16 (m = m_{i−1}) | Section 3.4 | present |
| M17 (parenthesis on the constant removed) | Section 7.3 | done |
| M18 (comparison with Hadamard gaps) | Remark 7.1 | present in a shorter form, correct: e^{2u} ≤ C(E,Λ) for E = {\|f\| ≤ e^{−u}} gives μ(E) ≤ 2e^{−cu^{1/10}} |
| M19 and Audit 2, 6 (Λ(p)-sets without large parallelepipeds) | Section 8.1 | present, correct |
| M20 and Audit 2, 8 (publisher) | [Man] | present |
| Audit 2, 1 (abstract: second part of Havin's question) | abstract | present, correct |
| Audit 2, 2 (role of the Λ(4)-constant) | abstract | present, correct |
| Audit 2, 3 (C(E,Λ) is the least constant) | Section 1.1 | present; placed after "In particular, f ≠ 0 almost everywhere", so that both sentences keep their meaning |
| Audit 2, 5 (complete argument for the rate) | Remark 7.1 (1) | present; read line by line, correct |
| Audit 2, 7 (uniform integrability) | Section 8.2, last parenthesis | present, correct: Theorem B gives μ{\|f\| ≤ e^{−u}} ≤ 14e^{−u/(m−1)} for m terms, whatever the frequencies are |
| Audit 2, 9 (archived copy) | [N95] | present |

Nothing was damaged: no duplicate or undefined label, numbering unchanged, no numbered statement changed.

## 2. Corrections

**1. Section 1.5, "Part (ii)" (line 184).** "Λ(4)-sets that are not Λ(4+ε)-sets" does not say whether the set depends on ε. In the source it does not: there is one Λ(4)-set that is not a Λ(4+ε)-set for any ε > 0 (Hajela, introduction and first sentence of Section 5, with m = 2 and p > 2; opened).
Since the set in Theorem 4 does depend on q, the difference should be visible, as it is for the results of Rudin and Bourgain in the paragraph on B_s-sets. Replace

```latex
used it to construct $\Lambda(4)$-sets that are not $\Lambda(4+\eps)$-sets in the group $\Z/n\Z\oplus\Z/n\Z\oplus\cdots$.
```

by

```latex
used it to construct a $\Lambda(4)$-set in the group $\Z/n\Z\oplus\Z/n\Z\oplus\cdots$ that is not a $\Lambda(4+\eps)$-set for any $\eps>0$.
```

**2. Section 3.1 (line 376), caused by fix M13.** The inserted sentence speaks of "every f ∈ L²(𝕋) with …", so in the next sentence "all these functions" seems to mean all such f. It means e^{inx}f, n ≥ 0. Replace

```latex
Let $g\in L^2(\T)$ be orthogonal to all these functions, and let $h=f\bar g\in L^1(\T)$.
```

by

```latex
Let $g\in L^2(\T)$ be orthogonal to $e^{inx}f$ for all $n\ge0$, and let $h=f\bar g\in L^1(\T)$.
```

Both are in `code_confirm/corrections.diff` (`patch -p0` in the paper folder; against md5 `dafbf8d8b7fe8e1bc71d74091c2ec3ef`). The corrected file compiles without warnings, 18 pages.

## 3. Statements against the verified reports; quantifiers

| Paper | Verified as | Result |
|---|---|---|
| Theorem 1 (for every s ≥ 2 one B_s-set Λ and one f for all φ with (1.3)) | blind reconstruction of N128, Theorem A | same; one f serves all φ and all c |
| Corollary 2 | P3 of the target on Havin's question | same |
| Theorem 3 (every real p > 2; Λ and f depend on p) | P4 and E1 of the target on Havin's question | same |
| Theorem 4 (for every q > 4 there is Λ) | P1 of the target on direction (ii) | same; C and c depend on q |
| Theorem 5 (constant 8, γ = κ/(4(n−1)log 3), every r) | P2 of the target on direction (ii) | same exponent; the constant 8 is that of the sheet N127 (6b) |
| Corollary 6 (C depends on p, n, κ) | P3 of the target on direction (ii) | same |
| Remark 7.1 (Λ depends on q and ψ) | blind reconstruction, Section 4; paper audits 1 and 2 | same |

Places where the dependence of the set on q matters, all correct: abstract ("for every q > 4 we construct a set"); Theorem 4; the text after it ("(c)_p ⇒ (b)_q is false for all p > 2 and q > 4", and for p > 4 one takes 4 < q < p, ε = p−q);
Section 1.7 (4) ("The set in Theorem 4 depends on q"); Section 5 (κ, then n, then γ are fixed in terms of q, and none of them depends on r); Section 6 ("Fix q > 4"); Section 8.2 ("for every q > q₀ there is a set"). Nowhere does the paper claim one set for all q > 4.

## 4. Proofs

Read completely, with all constants: Sections 2.1–2.5, 3.1–3.4, 4, 5, 6 and 7 with Remark 7.1; Sections 8.1–8.3. No gap. Points that I tested in particular:

- Lemma 2.2: the case i ≠ i′ (the shift h makes the left side a nonzero number of modulus less than L) and the case 1 ≤ i ≤ s−1 with old elements present (only the power sums of order at most s−1 are available, and i of them are needed).
- Lemma 2.3: both uses of the convexity of log Γ go in the right direction.
- Section 2.4: all conditions on p₁ depend on s only; no circle in the choice of p_i, M_i, g_i.
- Lemma 3.1: (n_k) and 𝒦′ are independent, so the bound also holds for the complement, although those points need not lie in S.
- Theorem 5: nothing depends on r; J is chosen after f, and this is allowed.
- Section 6: E_j, T_j, δ_j are fixed before the numbers q_l; (6.4) is a condition on q_{l_j−1} only.
- Section 7.3: in Case II, N ≤ T_{j−1} < √u and the exponent is N−1; the constant in Lemma 6.3 does not depend on the number of blocks.
- Remark 7.1 (1): 1/(N−1) ≥ 4ψ(u)/u and t < 1 are used in the right direction; the numbers T_j do not depend on δ_j, so u_j can be chosen.
- Small independent tests (evidence only): Lemma 2.2 in 92 random cases with s = 2, 3, 4 and the least admissible prime, no failure; Lemma 2.3 in exact arithmetic, max |ℓ_n(0)|/(2M) = 0.37.

## 5. Open problems and credit

The four items in Section 1.7 agree with the sheets N127 and N128, and neither the paper nor the sheets prove any of them at this time.

**For the coordinator.** Item (4), one set for all q > 4, is under check as an extension (`targets/lambda-p-direction-two/supplement_S.md`). At 17:46 it had not passed both checks: `audit_hostile_S.md` says VALID WITH FIXES, the first version of `blind_reconstruction_S.md` says NOT RECONSTRUCTED. So item (4) must stay as it is.
It has to be changed only when the extension is recorded as verified on the sheet.

The credits agree with the sheets. Novelty is claimed only as "New as far as we know". Opened again for this report: Rudin (4.7, 4.8: one B_s-set that is not of type Λ(2s+ε) for any ε > 0, with at least cN^{1/s} elements in progressions of N terms for infinitely many N), Hajela (introduction, 2.1.3, Section 5), Talagrand ((2.7) with its setting: any p > 2, mean n^{2/p−1}), Bourgain (Theorem 1) and [N95] (Theorem 2, the bound with log¹⁰, Corollary 3). The text agrees with them, apart from correction 1.

## 6. Form

Author line and the sentence in the Acknowledgments are as prescribed; there is no other mention of tools or companies and no e-mail address, also not in the PDF metadata. (The address in [N95] is that of the archived preprint.) My copy compiles in three runs with 0 errors, 0 undefined references, 0 overfull boxes.
All 25 entries of the bibliography are cited. All md5 values in `STATUS.md` agree with the files.
