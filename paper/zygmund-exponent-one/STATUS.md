Curated by Paata Ivanisvili

# STATUS — paper/zygmund-exponent-one

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

*The exponent in Nazarov's quantitative Zygmund theorem*. Version 1.2, 29 December 2026, 22:55 PT. Problem N133 (P005-Q4), target `targets/zygmund-exponent-7`. 24 pages, 22 references, `amsart`. Merged by paper auditor 1.

| File | md5 |
|---|---|
| `main.tex` (version 1.2) | `2372de6a7cd35f1a8b329c0268a35b2c` |
| audited version 1.1 | `677f24e87d07c48917a70844d8fa14c9` |
| `AUDIT_paper_1.md` | `92869b33fdc7eeced68e2eaf38c3b967` |
| `AUDIT_paper_2.md` | `e26d543af64c85b53eaed12bbd59a8a6` |

Main results: Theorem 1.1, log C(E,Λ) ≤ C·(R/|E|)·log^17(2eR/|E|), so β* = 1; Theorem 1.3, small values and log^s for s < 1; Theorem 1.4, the local theorem with log^14(en); Theorem 1.5, exponent 2/q for differences forming a Λ(q)-set.

Both auditors derived the whole proof again line by line, with all constants. No fatal and no major issue. No theorem, constant or number of a statement or equation changed (94 labels compared).

**Statements that only the integrator had read before the audits:** Theorem 1.5, Proposition 1.2, Proposition 8.1(ii), and the range a > 18 in Havin's question. Both auditors derived them again and confirm them. So they stay.

## Fixes

| Issue | Where | What |
|---|---|---|
| audit 1, no. 1 (credit) | Section 1.4 | three results without a logarithm of n for small removed sets, not two; new paragraph on [Iv5], Theorem 1.1 and Section 9.2 |
| audit 2, no. 3 (credit) | Section 1.4 | Lemma 4.2(a) is known: Borwein and Erdélyi 2006 [BE2]; the merger added the pointer to [Er, Theorem 14.7], where he read the statement |
| audit 1, no. 2 = audit 2, no. 1 | Section 10 | two missing places in the list; text of audit 2 |
| audit 1, no. 3 (credit) | Section 8.2 | the example in Proposition 8.1(ii) is also in [Iv5], Section 1.2 |
| audit 2, no. 2 | Section 11.2(4) | restriction "even for arcs E, at least for q = 4, 6, …" in Nazarov's remark |
| audit 2, no. 4 | Section 11.1 | how the proof was found, without the word "author" |
| audit 1, no. 4 | Section 11.1; sheet | the sheet has the powers of proof A (17, 20) |
| audit 2, no. 5, 6 (cosmetic) | Lemmas 5.2, 6.2 | first condition in (5.1) follows from the second; n_1(A) may be increased |
| audit 1, no. 5, 6 (cosmetic) | references; Section 11.2(5) | [Er] is published; partial answers on unions of two spectra [Iv6], [Iv7] |
| in both reports as a remark | Lemmas 5.3, 7.2 | Σ_2 is open and bounded; the number of clusters is at least 1 also if N_* < 1 |

**Not applied (optional remarks of one report each):** audit 1: a value for c in Section 8.1, Step 3; the exponent 4/q without ε in [N133]; another letter for Γ; Nazarov's remark from the preprint of [Na4] (its source could not be opened). Audit 2: where the three extra logarithms come from (it is in Section 11.2(1)); three reminders in Sections 3.2, 7.1 and 7.2; Proposition 1.2 as a new item on the sheet (it is mentioned there now).

**Sources not opened by either auditor:** Nazarov 1993 and 1995 (both servers refuse automated access). The quotation and the statements were compared with the verbatim records of the project (`catalog/papers/P005.md`, `targets/zygmund-exponent/NOTE.md`).

## Older records (version 1.1, 29 December 2026, 21:37 PT; shortened)

**Which proof of the local theorem.** Sections 4 to 7 contain Theorem LF of the blind reader local_3. Compared with version A (the text of version 1.0): the same two theorems of Nazarov are used, but no Phragmén–Lindelöf argument and no zeros of analytic functions; one kind of step and one jump; log^14 in place of log^17. Version A is typeset as `targets/zygmund-exponent-7/local_theorem_proof_A.pdf`. Versions A, B and C are described in Section 11.1; each has a hostile audit without a gap.

| Part | Source (in `targets/zygmund-exponent-7`) | Checks before the paper audits |
|---|---|---|
| Sections 4 to 7, Theorem 1.4 | `blind_reconstruction_local.md`, md5 aa3764bd8f3c83715944a6a99040090f | hostile audit VALID (`audit_hostile_LF.md`, md5 bafa40b348efee5b5969eed7cdf6f08b); fixes F1 to F7 built in |
| Section 3, Section 9, Proposition 8.1(i) | `constructor_A.md`, Parts I, III.0, Section 4 | hostile audit VALID; blind reconstruction, level 1 |
| Section 8.1, Step 1 | `paper/zygmund-exponent`, Section 6 | two paper audits |
| s = 1 in Theorem 1.3 | `paper/log-integrability-spectra`, Theorem 1 (quoted) | two paper audits |

**Differences from the audited text of Theorem LF.** Notation (ℓ for log(en), γ for c_3, m for the degree, M for the number of levels, V for the exceptional set, G for groups); Proposition 4.3 for a union of intervals of equal length without a common grid; centres of the cells in B(r_3+2h) in Lemma 7.1, Step 3. The quoted theorems were compared by the integrator with the source text of Nazarov 1993: Theorem 1.5 (constant 316) and Theorem 2.2 (130·e^{66μ(E)μ(Σ)}).

**Disclosure.** The integrator of version 1.1 is also the hostile auditor of the reduction (Section 3). The two paper auditors are other readers; auditor 1, who made this merge, had not worked on N133 before.
