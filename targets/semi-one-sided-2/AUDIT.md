Curated by Paata Ivanisvili

# AUDIT — target `semi-one-sided-2` (N134, third pass; 21 December 2026, PT)

**Subject.** The "missing lemma" to which Nazarov's question on his semi-one-sided uniqueness theorem was reduced (first pass, `targets/semi-one-sided/AUDIT.md`): is |ĥ(N)| ≤ Cⁿρ^ϑ, with absolute C and ϑ > 0, whenever h ∈ H², ‖h‖ ≤ 1, ∫_F|h|² ≤ ρ², |F| ≥ ½, and at most n of the coefficients ĥ(k), k < N, are non-zero? The positions k < N with ĥ(k) ≠ 0 are called the head; k_1 < … < k_n are their distances from N.

## Verdict (21 December 2026, 22:47 PT): VERIFIED — N134 stays PARTIAL
**Condition (G):** for every j < n, gcd(k_{j+1},…,k_n) does not divide k_j (true for k_1 | k_2 | … | k_n, so for the lacunary head {N−2^j}).
1. **Under (G) the missing lemma holds for all |F| ≥ ½** (Theorem R): |ĥ(N)| ≤ 4n^{1/8}ρ^{1/64}. For |F| ≥ ¾ also |ĥ(N)| ≤ 5nρ^{3/8} (Theorem 1, Corollary 1). For every fixed φ > 0 and |F| ≥ φ: |ĥ(N)| ≤ C√n ρ^θ, C and θ > 0 depending on φ only.
2. If no k_j is divisible by m and m(1−|F|) < 1, then |ĥ(N)| ≤ √2ρ^{1−m(1−|F|)} (Theorem 2). A combination of both is Theorem 3 (not on the sheet).
3. **In the reduction it is enough to know the lemma for |F| ≥ 1−δ with one fixed δ ∈ (0, ½]** (Theorem 4); every constant larger than 4 log C/(δϑ) is then admissible in the question.

*Not claimed, and not true as a consequence:* any new case of Nazarov's question. (G) forces n ≤ 1+log₂k_n, and the heads produced by the reduction from a general spectral set do not satisfy it.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | d7edd9ed05808c9357aa9822f213647a (audited); 40d92649e39f8bca42c3e9e06848db0a (now) | Theorems 1–4, Corollary 1. Since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 5de899da1c5ae6290a73a77e482b6029 | hostile audit; Section 3 contains Theorem R (repair) with proof |
| `blind_statements_A.md`, `blind_reconstruction_A.md` | 11ced57db597c370710b499ed27ae0a6, b9c34a06607cd52322ac0d8f7bb3ae92 | Theorems 1–4, Corollary 1; level 1 |
| `blind_statements_B.md`, `blind_reconstruction_B.md` | 9155962a78d64b39f3aa347eea8bba0e, ba903a9d2b90a6291e7013f539a21ab9 | Theorem R and an addition; level 1 |
| `second_look_printed_proofs.md` | 5f12d933ac49a0539cf97e583d5987be | second reading of the proof printed on the sheet (and of N096, N088) |

`code_A/`, `code_audit_A/`, `code_blind_A/`, `code_blind_B/`: numerical and exact tests; no proof depends on them.

## Checks
- **Hostile audit A** (21:47–22:31 PT). Theorems 1–4, Corollary 1 and all lemmas VALID, every step re-derived. The text needed fixes F1–F5 (below). It found that Theorem 1 does not settle the lacunary head as it was claimed, because its exponent tends to 0 as |F| → ½, and repaired this by Theorem R.
- **Blind reconstruction A** (level 1, statements only; 21:47–22:28 PT). Theorems 1–4 and Corollary 1 VALID with own complete proofs; no correction. Stronger constants: 4 log C/(δϑ) instead of 16 log C/(δϑ) in Theorem 4, and 3√n instead of 3n in Theorem 1.
- **Theorem R** was proved in the audit report, so it needed checks by others:
  (a) *Blind reconstruction B* (level 1, statement only; 22:32–22:38 PT): VALID, with an independent proof and the bound 3n^{1/8}ρ^{1/64}. It uses an energy decrement for the averages of 1_F over 1/d_j-translations: at a bad index the energy drops by the factor 2/3, so there is at most one bad index for |F| = ½. The addition (every fixed |F| ≥ φ > 0) is also VALID, with C = 5(1+√2)^J, θ = φ^{J+3}/4, J = ⌊log(1/φ)/log(3/2)⌋.
  (b) *Reading of the auditor's proof by the coordinator*, line by line (reported about 22:40 PT): no error.
  (c) *Reading of reconstruction B by the auditor* (22:40–22:45 PT), line by line, Lemma T, (2.1)–(2.3), Lemma C with the count of residues, Sections 4 and 5: correct. In particular 2⌈q/5⌉−1 ≤ q/2 for all q ≥ 2, and √2(1+√2)^{1/2}(3.41)^{1/4} < 3.
- **The constant in Theorem 4.** The proof of the blind reconstruction (its Section 7) was read line by line by the auditor before it was used: correct. The same constant follows from the constructor's proof if Markov's inequality is used with the threshold (1+η)·mean for the number of head terms. For δ = ½ this gives 8 log C/ϑ, which the blind reconstruction of 7 December 2026 had already found (P5 in `targets/semi-one-sided/AUDIT.md`).
- **Second look at the printed proof** (22:56–23:08 PT, by the author of both reconstructions): statement and printed proof of item (7) CORRECT and complete. Four corrections of wording, C1–C4, applied on the sheet at 23:15 PT. C1 was needed: the example k_j = ⌊θ^j⌋ with any θ > 1 in "Still open" contained the lacunary head (θ = 2); the example is now k_j = ⌊(3/2)^j⌋, for which condition (G) fails for every n ≥ 3 because k_n < 2^{n−1}. The same report shows that the exceptional indices can be counted by u_{j−1} > (3/2)u_j, which gives fewer than log(1/φ)/log(3/2) of them for every φ.

*Bound on the sheet.* The sheet states 4n^{1/8}ρ^{1/64}. This is weaker than 3n^{1/8}ρ^{1/64} (reconstruction B), and the proof printed on the sheet is the auditor's one with Parseval's identity instead of the triangle inequality when the head is subtracted; this changes 4n^{1/4} into 4n^{1/8}.

## Fixes of the audit
| Fix | Content | Status |
|---|---|---|
| F1 | "settles the lacunary head" was not proved for sets F of measure near ½ | withdrawn in the errata of `constructor_A.md`; replaced by Theorem R |
| F2 | credit to Kozma–Olevskii | on the sheet (twice), errata |
| F3 | scope: (G)-heads are thin, no new case of the question | on the sheet ("Limits"), errata |
| F4 | outdated sentences on the sheet: end of item (4), "Still open", status line | changed |
| F5 | O_{δ,ϑ}(1) | errata |

Changed besides: the sentence in "Previous results" that Nazarov's Lemma 2.5 is sharp for general small sets, so that information on the half-line would be needed. It was an unproved assessment and does not fit item (7). The sheet now says what is known: the logarithmic factor in that lemma cannot be removed already for n = 1.

## Known and new
- *Known:* the translation device and the qualitative statement for the spectrum {−2ⁿ} ∪ ℤ₊: G. Kozma, A. Olevskii, *Perturbing PLA*, J. Anal. Math. 121 (2013), 279–298, arXiv:1202.5538, end of §4 ("Privalov spectra"). They ask how sparse Q must be for −Q ∪ ℤ₊ to be a Privalov spectrum, and add that "this problem was considered by F. Nazarov in the early 90s in an unpublished work (private communication)". No later work on this question was found (two citation databases, web, 21 December 2026).
- *Classical:* the extremal problem for a head that is a full block next to N (T. Nakazi, Studia Math. 78 (1984), 7–14).
- *New as far as we can tell, low technical novelty:* the quantitative form, condition (G), the uniformity in |F| ≥ ½. Theorem 4 is a variant of the project's own reduction.

## What stays open
Nazarov's question; the missing lemma for heads that are spread over many scales and do not satisfy (G), for instance k_j = ⌊(3/2)^j⌋, when F contains neither a comb nor an arc of length bounded below, even for |F| close to 1.

## Record
Sheet N134: status line, two paragraphs in "Previous results" (Kozma–Olevskii; the lemma of Nazarov), items (4) and (7), proof of (7), credit, "Still open", references. Openness file `catalog/openness/E1_uncertainty.md` (P005-Q5), index entry N134.
*Outdated sentences in version 2 of the paper* (status sentences only; corrected in version 3, draft 1 of 21 December 2026, before its paper audits): `paper/semi-one-sided/main.tex`, lines 192 (end), 719–720 (Remark "the lacunary test case": "the first open case is …"), 847 (last sentences), 855 ("The first open case is the lacunary head …"): the lacunary head is settled now. The constant 32 log C/ϑ in lines 192 and 695 is correct but can be replaced by 8 log C/ϑ (done in version 3).
No paper of its own; version 3 of `paper/semi-one-sided` contains the results (Theorem G and Section 10, Proposition 8.1(c)).
