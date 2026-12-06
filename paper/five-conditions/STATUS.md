# Status — paper/five-conditions

- **Target:** five-conditions (P011-Q2, problem N005). Nazarov, Treil and Volberg asked whether their five conditions for the uniform
  two-weight boundedness of the Haar multipliers are independent (J. Amer. Math. Soc. 12 (1999), no. 4, 909–928,
  DOI 10.1090/S0894-0347-99-00310-0, arXiv:math/9711209, §10 "Concluding remarks", item 2, p. 35 of the arXiv PDF). The paper quotes
  the question verbatim in §1.1, with this location; the quote was checked against the arXiv text.
  **Answer: no.** (1.1) and (T1) imply (1.2), and (1.1) and (T2) imply (1.3) (Theorem A).
- **Paper:** `main.tex` (745 lines) / `main.pdf`, **15 pp.**, "The five conditions of Nazarov, Treil and Volberg for two-weight Haar
  multipliers are not independent". The author line is exactly "Curated by Paata Ivanisvili", with no affiliation, address or e-mail.
  `pdfinfo` reports Author "Curated by Paata Ivanisvili" and an empty Creator and Producer.
- **Build:** three pdflatex passes. The log has no warnings, no overfull or underfull boxes and no undefined references. Auxiliary
  files and `__pycache__` were removed. Every file in this folder is < 1 MB (largest: `main.pdf`, 408 KB).
- **Status:** **awaiting two independent paper audits.**

## Contents and status of the results

Sources are files in `targets/five-conditions/`. "Hostile" and "blind" refer to the audits and blind reconstructions recorded there.

| Paper item | Statement | Status |
|---|---|---|
| §1.1 | problem, NTV Theorems 0.2–0.3, verbatim quote, reading of "the 5 conditions" and "independent" | — |
| Lemma 2.1, Remarks 2.2–2.3 | exact recursions for K, P, M, N; bounds K² ≤ aM, K² ≤ bN (and the strict versions); readings ⊆/⊊; full-operator forms of (T1); symmetry; scaling | verified (constructor_B Lemma 0; hostile B) |
| Lemma 3.1 | one-step identity for B(a,b,K) = ab² − bK/2 + K²/(4a), with an explicit remainder ρ ≥ 0 | verified (constructor_B Lemma 1; hostile B; blind B) |
| Theorem 3.2, **Theorem A** | P_J/b_J ≤ (16/3)Q_J + 3T_J − 4s_J; hence (1.1) + (T1) ⇒ (1.2) with constant (16/3)Q + 3T; the mirror | verified (hostile B, blind B) |
| Corollary 3.3 | strict reading: M/b ≤ (√T^⊊ + 4√Q)²; constant (160/3)Q + 24√(QT′) + 3T′ (fix F1) | verified (hostile B F1; blind B) |
| Remark 3.4 | the constant cannot be multiplied by any κ < 27/34; in αQ + βT, α ≥ 4 | complete proof in the remark (explicit pairs); the family and the value 27/34 are from blind_reconstruction_B.md; exact numerics agree |
| **Corollary B** | uniform boundedness ⟺ (1.1) + (T1) + (T2) ⟺ (1.1) + T_0 bounded | verified (hostile B, blind B) |
| Def. 4.1, Lemma 4.2, Def. 4.3 | blocks, gluing, realisation by block sequences (closed under unions) | verified (round 1: hostile + blind) |
| Example 4.4 | dyadic logarithm v = w = W: fail-set {1.1}; best constants 12, 12, 96 ln 2 − 48, 96 ln 2 − 48 (strict: 8, 8, 48 ln 2 − 24, 48 ln 2 − 24) | verified (round 1: hostile + blind, sharp constants) |
| Example 4.5 | spine blocks S_{L,η}, with exact constants (fix F3) | verified (round 1: hostile + blind) |
| **Theorem C** | 8 fail-sets realised; all eight truth patterns of (1.1), (T1), (T2) occur (fix F4) | verified (round 1: hostile + blind; hostile B) |
| Prop. 5.1, Table 1 | 7 excluded, 8 realised by Theorem C, 17 not decided by Theorems A and C; Table 1 also marks the five sets of Prop. 7.2 (fix F2) | verified |
| Problem 5.2, Remark 5.3 | the open problem (N3); facts from NTV Theorems 3.1 and 3.2 (checked against the arXiv text); NTV's §1 claim; block-form caveat | open problem; remarks verified |
| §6 | numerical checks of §§2–4 | evidence only |
| Example 7.1, Prop. 7.2 | block v = 1, w = (3/4)t^{−1/4} has fail-set {1.1, 1.2}; mirror; three unions; tally 13 / 7 / 12 | verified (hostile B; blind C1, C2) |
| (7.1), (7.2), Lemmas 7.3–7.4 | walks; exact reductions τ₁ = τ₂ + E[γ] and the Φ = K²/s identities | verified (constructor_B Lemma 3.1 and Lemma 1(iii); hostile B; part (a) also proved independently in blind D, Lemma 2) |
| Prop. 7.5 | (T2) + V < ∞ ⇒ (T1) with constant T′(1 + √(2V) + 4V), ⊆ reading | verified (hostile B; blind D, which even gets T′(1 + V + √(V² + V))) |
| Remark 7.6(i) | Prop. 7.5 fails in the ⊊ reading (explicit two-level pair, ratio 1/ε, V < 1) | **new in this paper**: taken from blind_reconstruction_D.md §4, where it is the reconstructor's own unchecked claim. I checked it by hand and exactly (`check_pending.py`); no auditor has checked it |
| Remark 7.6(ii) | V is the quadratic variation of v(I)/w(I) along the w-walk | verified (constructor_B; blind D) |
| Prop. 7.7 | Cauchy–Schwarz bounds (i)–(iii) for τ₁; wording after it per fix F5 | verified (hostile B; blind C3c and C §4.2) |
| Cor. 7.8 | an (N3) witness has sup 𝔐 = sup 𝔎 = sup Γ = ∞ and V = ∞ | verified (constructor_B Cor. 3.4; hostile B); immediate from Props. 7.5 and 7.7 |
| Remark 7.9 | the (N3′) reduction, phrased with block sequences | hostile B (§5, stated informally); blind C confirms the "{T1} ⇒ all 12" part; the block-sequence wording is mine |

### Section 7: change of status during writing

The task placed the E1 block, its mirror and the three unions, the §3 reductions of (N3), and the (N3′) remark in a separate section,
to be listed here as pending. While the paper was being written, `AUDIT.md` recorded blind checks C and D, and the verdict update of
12:36 PT reads "All round-2 statements planned for the paper are now verified". The paper therefore presents §7 as proved results.
It has no "under verification" wording, and the abstract, §1 and Table 1 use the tally 13 realised / 7 excluded / 12 undecided.

§7 is still a separate section that the rest of the paper does not use. Blind check D found that Prop. 7.5 fails in the ⊊ reading. So
Remark 2.3(i) claims both readings only for Theorems A and C, Corollary B and Props. 5.1 and 7.2, and §7 says that it uses the ⊆
reading.

**Items still without an independent check:** Remark 7.6(i) (above) and the block-sequence wording of Remark 7.9. Both are elementary
and have complete proofs in the paper, but the paper audits should look at them.

**To restore the pending presentation, or to remove §7:** delete §7 and `code/check_pending.py` / `.txt`. Then revise these
cross-references:
- the abstract: "13 are realised by explicit examples, and 12 remain undecided" (to: "our examples realise 8");
- §1.2: the sentences "Section 7 realises five more … which leaves 12 undecided" and "Section 7 also gives exact reductions …";
- §1.4: the last sentence of "Organization";
- Remark 2.3(i): the sentence on readings (mentions Prop. 7.2 and Remark 7.6);
- Table 1: the five "realised*" cells (back to "undecided"), the totals of the right column (to "4 realised, 12 undecided"), and the
  caption;
- the paragraph after Table 1 (mentions Prop. 7.2).

## Open questions (stated in the paper)
- **Problem 5.2 = (N3):** do (1.1), (1.2), (1.3), (T2) imply (T1)? Equivalently (Theorem A): do (1.1), (1.2), (T2) imply (T1)?
- **12 undecided fail-sets:** {T1}, {T2}, {T1,T2}, {1.2,T1,T2}, {1.3,T1,T2}, and {1.1} ∪ F′ for F′ = {T1}, {T2}, {T1,T2},
  {1.2,T2}, {1.3,T1}, {1.2,T1,T2}, {1.3,T1,T2}. A block-sequence realisation of {T1} would settle all 12 (Remarks 5.3(iii) and 7.9),
  and the weaker (N3′) would settle the seven with (1.1) failing (Remark 7.9). Remark 5.3(iii) explains why a pair as in Problem 5.2
  does not directly give a block sequence.

## Fixes F1–F5 of the round-2 hostile audit (`audit_hostile_B.md` §9)
- F1: Corollary 3.3 (strict reading, constant (160/3)Q + 24√(QT′) + 3T′) and Remark 2.3(ii) (full-operator forms of (T1)).
- F2: Prop. 5.1, Table 1, Prop. 7.2 (13 / 7 / 12), and the reductions to (N3) and (N3′) (Remarks 5.3(iii), 7.9).
- F3: Example 4.5 states exact constants: C_{1.2} = 8(1−η)²(1 − (1−η/2)^L)/η, with a diagonal lower bound for the strict (T1).
  There are no approximations such as "≈ 8/η".
- F4: Theorem C, "each of the eight combinations of truth values of (1.1), (T1), (T2) occurs".
- F5: the paragraph after Prop. 7.7. Corollary 7.8 says that (1.1) is not used.

## Credit and novelty
- The paper credits the Bellman-function method and the variables (averages, potential K_J) to NTV99, and calls Lemma 2.1 an exact
  form of NTV99 (7.1)–(7.3). The paper does not claim that NTV made an error.
- It cites NTV99, NTV08, Vuorinen, Lacey–Sawyer–Uriarte-Tuero, Treil, Sawyer (S1, S2), FKP, Buckley, Nazarov's 1996 preprint [N], and
  Vasyunin–Volberg (for NTV Lemma 3.3 with α = 1).
- Novelty: "As far as we can tell, Theorems A and C and Corollary B are new."

## References
Eleven items. The data were checked against Crossref, the arXiv API and the zbMATH API. Vasyunin–Volberg: St. Petersburg Math. J.
18 (2007), no. 2, 201–222 per zbMATH (Crossref lists 201–223). Treil: the publisher is omitted under the writing rule. [N] follows the
NTV99 reference list.

## code/ (all exact unless stated; outputs regenerated after the final numbering)
| Script | Output | Checks |
|---|---|---|
| `fc_lib.py` | — | the recursions of Lemma 2.1 on step weights; brute-force evaluation from the definitions; exact square-root test |
| `check_identities.py` | `check_identities.txt` | sympy: 33 identities for §§2–4 and 13 for §7; 46 of 46 verified |
| `check_theorem1.py` | `check_theorem1.txt` | 4446 random trees (depth 3–9, six families; 3300 compared with brute force); 513102 identities and 3471030 inequalities (Lemma 2.1, Lemma 3.1 with ρ ≥ 0, Theorem 3.2 and mirror, Corollary 3.3 and mirror); no failure; largest ratio 0.74677; Remark 3.4 families: 0.744485 / 0.781710 / 0.791016 / 0.793342 = (27/34)(1 − 2^{−n}), and 4(1 − 2^{−n}) for c = 0 |
| `check_examples.py` | `check_examples.txt` | Example 4.4 (closed forms at every J_n for L = 6, 10, 14; limits), Example 4.5 (eight blocks), Remark 4.6, Lemma 4.2 |
| `check_pending.py` | `check_pending.txt` | Example 7.1 (floating point: 0.49988 at 24 levels, exact value 1/2); Lemma 7.4, Props. 7.5 and 7.7, Cor. 7.8 on 1608 random trees (682800 exact checks); Remark 7.6(i) for four values of ε (with brute force) |

Run each script with `python3 <script>.py > <script>.txt` from `code/`. `check_theorem1.py` takes about 40 s; the others take under 10 s.

## Writing rule
The required acknowledgment sentence is the last line of the text, just before the bibliography, and no other place in the paper
mentions companies, AI labs or software agents. This was checked by a case-insensitive grep of all files in this folder and of the PDF
text. No third-party paper sources are stored here; the arXiv PDF and its text extraction were kept in /tmp.

## Unresolved
- Problem 5.2 (N3) and the 12 undecided fail-sets: open.
- Remark 7.6(i) and the wording of Remark 7.9: not yet independently checked (see above).
- Blind check D also reports a sharper constant T′(1 + V + √(V² + V)) for Prop. 7.5. It is not used; the paper keeps the verified
  constant.

## Audits
- 2026-12-06 12:53 PT: paper audit 1 (bc-340dfa7f…) and paper audit 2 (bc-9f9e8f36…) launched. They are asked to verify exactly the remarks with
  fewer independent checks: 'On the constant' (κ ≥ 27/34, α ≥ 4), rem:V (i) (strict-reading counterexample), rem:N3prime, rem:N3.
  The strict-reading constant (160/3)Q + 24√(QT) + 3T of Theorem A was derived independently by the round-2 hostile audit and blind reconstruction.
- 2026-12-06 13:24 PT: paper audit 1: PASS WITH MINOR REVISIONS (mathematics checked by hand and exact code, incl. Remarks 3.4 and 7.6(i)).
  Required: R1 split the NTV entry (arXiv preprint vs journal; pinpoints to the preprint); R2 fix 'integer translations preserve the dyadic
  grid' (they preserve dyadic intervals of length ≤ 1 only); R3 cite the Vasyunin–Volberg / Nazarov–Volberg partial result and mark NTV's
  insufficiency claim unproved; R4 rename T′ in Corollary 3.3. To be applied with audit 2's list.
- 2026-12-06 13:25 PT: paper audit 2: PASS WITH MINOR REVISIONS (R1: NTV locators/quote exist only in the arXiv preprint — split the entry, quote
  the journal wording; R2: stale 'under verification' labels in code/check_identities.py, code/check_pending.py). Writer resumed with both lists.
