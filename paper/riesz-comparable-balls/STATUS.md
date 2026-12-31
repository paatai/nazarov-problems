Curated by Paata Ivanisvili

**30 December 2026, 21:37 PT: a dated note on the range; the paper stays FINAL.** Dated note in the paragraph "Open" of Section 1.5: the orders between 14 and 15 are settled in every dimension (computer-assisted), and so are all d ≤ 62 (integers: d ≤ 64); the sheet N041 has the present list of pairs. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `adb6e632a42761516f7ff76e91217922` (before: `bccf262344f75fa17ff6b31ec819015c`), `main.pdf` md5 `9a82abec4554bdc44be3be845b86c155` (changes with every build), 34 pages. Source: `targets/riesz-null-forms-integer/AUDIT.md`, Part 3 and Part 4.

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

# STATUS of the paper `riesz-comparable-balls`

*The Riesz transform of a measure whose balls have comparable masses* (N041, N045, N050; Theorem 1.8 also N052). **Version 1.1, final**, 30 December 2026, 08:03 PT. 34 pages, 27 references. Target `targets/riesz-all-dimensions-5`, Parts 1-3.

| | |
|---|---|
| `main.tex` | md5 `bccf262344f75fa17ff6b31ec819015c` |
| version 1.0, read by both auditors (commit f9727f728) | md5 `23dfeea21c0bfa26762b94289dda09c3`, 33 pages |
| `AUDIT_paper_1.md` (A1), programs in `code_audit1/` | md5 `66c02352014d4f349549b5093cfa05af`: 0 fatal, 0 major, 3 minor, 2 cosmetic |
| `AUDIT_paper_2.md` (A2) | md5 `a66d89ccb6ae7807bb3bbfe8d15eb464`: 0 fatal, 0 major, 1 minor (the same as one of A1), 3 cosmetic; its programs were not delivered |

- **Result:** Theorem 1.1. Let 0 < s < d, and let mu be a finite measure without atoms on R^d whose balls of the same small radius, with centres in the support, have comparable masses. Let the s-Riesz transform be bounded on L^2(mu). If s is not an integer, the integral of Theta(r)^2 dr/r over (0,1) is finite. If s is an integer, then either Theta(r) -> 0, or the lower limit of Theta is positive and mu is s-rectifiable. The case s <= 1 is from the literature (Remark 12.1). For Ahlfors-David regular sets nothing new is claimed (Section 1.5).
- **Readers.** Both auditors derived every proof again, twice, and found no error in a proof. No theorem, no proof idea and no number of a statement or formula changed. The merger is the author of audit 1. All readers are automated readers, not human referees.
- **Open, and said so in the paper:** both questions for measures without comparable balls, if min(s,d-s) > 14 and d >= 59 (d >= 60 for integers).

## Fixes of the two audits (all applied; No. 7 adds a reason inside a proof, all others are outside of the proofs)

| No. | Source | Class | Place | What |
|---|---|---|---|---|
| 1 | A1-M1, A2-1 | minor | Section 1.1 | "without atoms" added in the qualitative form of the first question (false for a point mass) |
| 2 | A1-M2 | minor | Section 1.5, "Open" | Theorem 1.6 does not control the places without (Z2) either |
| 3 | A1-M3 | minor | Remark 12.5, fourth sentence | "can be unbounded" had no example and is false for d-1 < s < d; now "we cannot exclude" |
| 4 | A2-2 | cosmetic | Section 1.1 | h-sets: "without atoms" (Bricchi's functions satisfy h(0+) = 0) |
| 5 | A2-4 | cosmetic | after Theorem 1.1 | where rectifiable measures are defined |
| 6 | A1-C2 | cosmetic | Section 1.5, "Open" | exact range; the few further pairs of [SQ] are not listed there |
| 7 | A1-C1 | cosmetic | proof of Lemma 9.6, Step 1 | reason why no mass concentrates on the null set where the kernels jump |
| 8 | A2-3 | cosmetic | Remark 12.5, last sentence | hypothesis: the measure of E is finite |

## Optional items (applied)

| No. | Source | Place | What |
|---|---|---|---|
| 9 | A2-O1 | Section 1.4, end of the paragraph after Theorem 1.8 | for s = d-1 a stronger theorem is known (companion paper) |
| 9b | A2-O1 | Section 1.5, "Integers" | the claim of novelty adapted to item 9 |
| 9c | A2-O1 | References | new entry [CG] |
| 10 | A1-O1 (A2, Section 5) | Section 1.5, "Integers" | why Theorem 1.7 is contained in theorems on sets for the known pairs |
| 11 | A1-O5 | Section 1.5, "Non-integer s" | the sets in [EV11] are a regularized form of the corner Cantor sets |
| 12 | A1-O2 (A2, table) | Section 8.3, proof of Theorem 1.2 | the growth argument is valid for all s >= 1; Section 10 uses it |
| 13 | A2-O2 | Section 11, first paragraph | the argument for (9.8) is used, too |
| 14 | A1-O3 | proof of Lemma 11.5 | the reason for the bound P(r_i)/2 |
| 15 | A1-O4, A2-O3 | Remark 12.2, last sentence | the computation behind the statement |

**Not applied.** A2, optional item 4 (a line of the bibliography that seems to be 3 pt too long): TeX reports no overfull box, also with a tolerance of 0.1 pt (0.5 pt in the bibliography). The 3 pt come from the ligature "ff" in the text extraction.

**Checks of the merger.**
- Item 4: Definition 1.1 in arXiv:1501.02796 repeats Bricchi's definition, with h(0+) = 0.
- Item 9: Theorem 1 of `paper/reflectionless-codimension-one-growth` (version 1.1, final); the pairing in its definition (1.2) is, up to the sign, the pairing (1.4) here, so the classes of measures are the same. The theorem is not used in a proof here.
- Item 11: introduction of arXiv:1012.0941.
- Item 15: derived in both cases, and computed for d = 2 (`code_audit1/check_remark_12_2.py`): for b = 0.2, 0.1, 0.05, 0.025 the mean of |R mu|^2 is between 5.9 and 6.8, while the energy grows like 1/b.
- The text of the new PDF differs from version 1.0 only in the listed places. All 131 labels have the same numbers as before; only the references [25], [26] are [26], [27] now, because of the new entry [25].

## Older records (version 1.0, 30 December 2026, 05:12 PT)

**Sources (md5).** All three have a hostile audit (VALID) and a blind reconstruction (PROVED, level 1); see `targets/riesz-all-dimensions-5/AUDIT.md`.

| Text | md5 |
|---|---|
| D (s not an integer), constructor / blind report / hostile audit | 7c08f44964dbf8061d12b28e6c381050 / 9b39e108fd276dc68b9bf80bbe5246d0 / 1342e651dea3842f79d5bb0515137f5f |
| D2 (s = n with (L)), constructor / blind report / hostile audit | 0d10ebc386c87b3f55457e4f242b2dd5 / 52ee4d617792d1a35826d4999d36f739 / 9f3e646c1c362db2cb1c9e0fb9ffed60 |
| D3 (s = n without (L)), constructor / blind report / hostile audit | f540c1c5dab9e4a0c4333381aa7f780e / 43ddfdb0c653a139bb4c7a6bdb5c9d93 (final version, 05:01 PT; the paper was written from the state of 04:55 PT, md5 3d7064526af1ee2a37ff234a001b12d0, with the same statements and steps) / 32e9c748b3a81dcb8641488418ecdcb7 |

**Where the proofs come from, and what was new in the paper**

| Section | Source | New in the paper (please read these places with special care) |
|---|---|---|
| 2 (tools) | blind D, Section 0 | the growth condition (2.1) with an arbitrary exponent a in (0, 1] |
| 3 (small scales, s not an integer) | blind D, Section 1 | – |
| 4 (large scales, all s) | blind D, 1.3; blind D2, Lemmas 1.2–1.4 | one proof for all s, without (L): the quantity b = max(γ, P/r²), Lemmas 4.3, 4.4, 4.6. (Blind D3, Section 6, has another way to avoid (L).) |
| 5 (local dimensions) | blind D, 1.5–1.6 | – |
| 6 (rigidity, all s) | blind D2, Section 2 | the same proof is used for non-integer s; it replaces the longer proof in D and blind D |
| 7, 8 (estimates, s not an integer) | blind D, Sections 3, 4 | first inequality of Theorem 1.2 for infinite measures (the auditor of D has another proof); Corollaries 1.4(ii) and 1.5 |
| 9 (improvement of flatness) | blind D2, Section 4; blind D3, Section 7(3) | formulation with a top scale r̄; (9.4) replaces (L) |
| 10 (rectifiability) | blind D2, Sections 3, 5; blind D3, Section 7 | growth of μ by the argument in Section 8 |
| 11 (small scales, integers) | constructor D3, Sections 1–7 | rewritten with integrals and first order Taylor expansions (g♭; this also covers point C1 of the audit); Lemma 11.5 under the weaker condition (2.1); Lemma 11.10 is Lemma 1.1 of blind D3 and replaces Lemma 6.1 of D3 |
| 12 (remarks) | – | Remark 12.1 (s = 1 from the theorem of Léger); the remark on restrictions |

Quoted theorems: Edelen–Naber–Valtorta, Corollary 2.13(U), and Azzam–Tolsa, Theorem 1.1, compared with arXiv:1612.08052 and arXiv:1501.01572 on 30 December 2026. The identities in Lemma 6.2 and in Step 2 of the proof of Lemma 11.8 were also checked numerically.

**Points to attack** (given to the auditors; both went through all of them)

1. Lemma 4.3 (one constant C₉ for all M), Lemma 4.5 (induction up to i_*), Lemma 4.6 (both bounds for γ on the long range).
2. Lemma 4.4 for integers: W_j is invariant under A_j; the sign in (4.2); boundedness of B_j and c_j.
3. Lemma 6.3: both ends r → 0 and r' → ∞, two cases each. Lemma 6.5: limits of translates, not of dilates.
4. (9.8) for all i, also beyond the top scale; the cancellation in Lemma 9.5; the end of the proof of Proposition 9.2.
5. Proposition 10.5: order of the constants (c₇ before ε_F; C₁₂ does not depend on κ₁); the hypotheses of Theorem 10.3.
6. Lemma 11.4: C_a does not depend on B_a. Lemma 11.5: the procedure stops under (2.1) for every a > 0.
7. Lemma 11.6: number of steps against the length of the range; the upper bound for ϑ.
8. Lemma 11.8, Step 3: the function b on the support, the pairs with |y−z| ≥ M' (factor log A). Lemma 11.12: three iterations of the bound for m_l; use of S_l ≥ A^(−3/4).
9. Theorem 1.2 for infinite measures; Corollaries 1.4(ii), 1.5; Remark 12.1; the claims of novelty and the credits in Section 1.5.
