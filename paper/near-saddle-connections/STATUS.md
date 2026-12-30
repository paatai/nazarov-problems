Curated by Paata Ivanisvili

# STATUS: `paper/near-saddle-connections/` (problem N066)

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"Near-connections of saddles and the number of neighbouring basins of a Gaussian entire function". Version 1.1, 30 December 2026, 02:48 PT (audited draft: version 1.0, 30 December 2026, 02:16 PT). Problem N066 (Question 12.4 of Nazarov, Sodin and Volberg). The proofs use no computation.

**The result is partial.** Question 12.4 is not answered, and the bounds exp(−CN^{7/5}) ≤ P{N_z ≥ N} ≤ Ce^{−cN} do not change. Section 1.4 of the paper says what is missing.

| | |
|---|---|
| Pages | 15 (draft: 14), 9 references (7), `amsart` |
| `main.tex` | md5 `1e9ceb06099ac08c449dff5bd75d6580` (draft: `1ef49c631d3f972132b8c2e7b417586b`) |
| `main.pdf` | md5 `71e541ac027ad7145f43b51385bd6d4a` (changes with every build) |
| `AUDIT_paper_1.md` | md5 `0be6b84c603a7245467b1ba4606593eb`; tests in `code_audit1/` |
| `AUDIT_paper_2.md` | md5 `6297e69fb6ce84d269f401681e63a5b3`; no program |
| `code/` | unchanged (`variation_check.py`, md5 `2efa665fed9879b85342547c7373a26e`, evidence only) |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull boxes.

## Results

1. **Theorem 1.2:** outside an event of probability C_0e^{−NY} at least ¾N of the saddles between a basin and its N neighbours are T-thin, T = c_0(N/Y)^{2/3}. **Proposition 1.3:** one estimate for thin saddles would give the exponent 7/5.
2. **Theorem 1.6:** T-thin saddles with short near-connections in m distant regular cells have probability at most (Ce^{−2T})^m; the distance does not depend on T.
3. **Theorems 1.7, 1.8, Corollary 1.9:** consequences for N_z. If e^{−cN} is the right order, then this is due to long near-connections.
4. **Propositions 7.1, 7.2:** cells of low regularity are rare; the number of critical points in cells has all exponential moments.

*Later result (30 December 2026, 08:55 PT; not in the paper):* for one saddle in place of N, estimates without a restriction on the length of the near-connection are proved in `targets/neighbour-tail-order-2` (sheet N066, Theorems D, E, F). For N saddles the open points of Section 1.4 are unchanged.

## Fixes of the two audits (exact texts: `REVISIONS.md`)

Both audits derived all proofs again and found no gap. Audit 1: 2 minor, 6 cosmetic. Audit 2: 2 minor, 4 cosmetic.

| fix | place | what was done |
|---|---|---|
| A1.1 (minor, credit) | Section 1.5 | the description of neighbours by saddles is in the source, Section 12.3; the exact form is in `gef-basins` |
| A2.1 (minor, credit) | Section 1.5 | `gef-basins`, Lemma 3.4, is a proof and has the device of Lemma 5.1; what is new here is said |
| A1.2 = A2.2 (minor) | after Definition 1.4; Section 1.2 | "precision" is defined, with a proof for every admissible arc and without regularity (text of audit 2). So the sentence after Corollary 1.9 is correct and stays; the new wording of audit 1 is not needed |
| A2.3 | Section 1.3 | "almost independent" |
| A1.3 | Section 1.6 | only the first separatrix has a speed that is bounded below |
| A1.4 (credit) | Sections 1.6, 5.1, references | Walsh in place of Lavrentiev, as in `gef-basins`; new reference [9] |
| A1.5 | Section 1.1 | Question 12.4 quoted verbatim |
| A1.6 | Section 1.2 | why (1.3) cannot hold with γ > 1 |
| A1.7 = A2.4 | Remark 6.2 | an expectation, not a fact (text of audit 2) |
| A1.8 | Section 3 | N_z in place of N_0 |
| A2.5 | proof of Lemma 5.2 | the missing reason |
| A2.6 | abstract | constant C |

Optional items:

| item | decision |
|---|---|
| A1, 1 to 7: reasons in Lemma 5.2, (E1), Section 5.2; the letter F′; Gass and Stecconi; abstract; Section 12.2 of the source | done. For F′ a sentence at the beginning of the proof of Lemma 5.3 instead of new letters |
| A2, 3, 4, 5, 6: versions of the companion papers; why the distance is essential; Gass and Stecconi (new reference [5]); both choices of δ in Definition 1.4 | done |
| A2, 1: shorter proof of Lemma 4.3 | not done: the printed proof is complete and was checked twice |
| A2, 2: version line on the first page | not done: the rules allow it only if the paper has one |

## Sources and earlier checks

| Part | Source | Checks before the paper audits |
|---|---|---|
| Theorem 1.2 | `targets/neighbour-tail-upper/constructor_A.md`, Section 4 | hostile audit of `neighbour-tail-order-3`, integrator; no blind reconstruction |
| Proposition 1.3 | the same file, Theorem 3 | integrator |
| Theorem 1.6 (exponent 2) | blind reconstruction of `targets/neighbour-tail-order-3`, Section 3 | statement: hostile audit; this proof: its author and the integrator |
| Theorems 1.7, 1.8, Corollary 1.9, Propositions 7.1, 7.2 | blind reconstruction and constructor | hostile audit, blind reconstruction, integrator |
| Proposition 2.4 | proof of Theorem 3.1 of `paper/allocation-tails` | hostile audit, integrator |

Both paper auditors have now derived all of these proofs, too, also Theorem 1.2, Proposition 1.3 and the proof of Theorem 1.6. The eight points of attack of the draft are answered in Section 3 of `AUDIT_paper_1.md` and in Sections 3 and 4 of `AUDIT_paper_2.md`.

What the proofs rest on: estimates of Nazarov, Sodin and Volberg (Theorems 1.2, 1.4, 4.3, Lemmas 2.6, 3.1, 4.1, 4.2, 7.2), the papers `gef-basins` and `allocation-tails` (final), and the theorems in [1], [6], [8]. Both auditors compared the quotations from [2], [4], [6] and [7] with the texts.

## Tests (evidence only)

- `code/variation_check.py`: signs and integrals in steps (i), (ii) of Lemma 5.3, 26 cases; both auditors reproduced the output.
- `code_audit1/near_tests.py`: the bound (2.4) for j, k ≤ 25; Lemma 5.3 for an arc with a right angle at an inner saddle, 400 random pairs, difference at least 4.27·v with the predicted sign.

## Not checked

- The books [1], [8] and Walsh's paper [9] were not opened by the paper auditors; the theorems are the usual ones.
- The proofs of the quoted theorems of the source and of the companion papers.
- No numerical test of Theorem 1.2 and of Sections 7 and 8.
- The new sentences of version 1.1 were read by the merger (auditor 1) only.
