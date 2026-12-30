Curated by Paata Ivanisvili

# AUDIT — target `finite-subsystems-3` (problem N142; N141 where it is touched), 30 December 2026, PT

**Verdict: VERIFIED (hostile audit and blind reconstruction passed for all statements). N142 stays OPEN; the label stays `partial`.**

## Statements

X is a real or complex Banach space with functionals x_j and Bessel's inequality; "finitely C-large" is the hypothesis of N142.

| Text F3 | Statement | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|---|
| Theorem A | ℕ = A ∪ B, unions of finite intervals, X is C′-large for A and for B (C′ > C); X is C′-large for every A that misses infinitely many of the intervals (q,h(q)] | VALID | PROVED |
| Theorem A′ | a right side with liminf Σ_{q<j≤h(q)} a_j^{2/3} = 0 has a solution | VALID | PROVED, same h |
| Theorem B | (FD-U) ⇔ (UP), (FD-U) ⇒ N142 with C′ = ψ(128C²)/C | VALID | PROVED (even with 12C²) |
| Theorem C, Corollaries 1, 2 | one-sided sections; finitely C-large for all C > 1; bounded projections along a sequence | VALID | PROVED |
| Theorem D | one right side: finite subsystems are not enough | VALID | PROVED, shorter example, norms 1 |
| Theorem E, Corollary 3 | Bang's choice of signs with errors; twisted sums with one scale | VALID | PROVED (constants 72C/c₀; 3600C⁷) |
| Theorem F | (FD-Q3) ⇒ (FD-S) ⇒ N142 | VALID | PROVED, by another proof without the bidual |
| Corollary 4 | (FD-Q3) for one c₀ < 1/C is enough | VALID, NOT NEW | PROVED |
| Theorem G, Corollary 5 | bounded spill | VALID | PROVED (in G the condition d^i_j = 0 for large j is not needed) |

**Not proved, and not claimed:** N142, N141, (FD-Q3), (FD-U), (FD-S); whether N142 implies (FD-U) or (FD-S); item (ix) of the sheet N142 for complex scalars.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 82c7ccf41809425e29000c430d4809e0 | text F3 with dated notes |
| `blind_statements_A.md` | 4810e63a86a26b2b4a7bea5db95336f8 | statements for the blind reader |
| `audit_hostile.md` | fb44dd05f22c44384dd8a7d2e5ffa36f | hostile audit, programs `code_audit/` |
| `blind_reconstruction.md` | d365777c682830b2ec7212989a7f456b | blind reconstruction |
| `log.md` | 2636e5e367cdc47426c2825d31e0146d | log of the constructor |
| `MAIN_READY.txt` | 0d603eb7bac56e61d65a7180b27a4852 | note of the constructor |
| `code_audit/theorem_D.py` | 5660b367662b06cfa9684305b1ddc891 | test of Theorem D, with output |
| `code_audit/theorem_E.py` | 8259e82b73bdfc5a53aeae18d6260f15 | test of Theorem E, with output |

The audited text is the version without the notes in brackets, md5 600cd032aa337d3568764558fb3b3848; without the eight notes the file has exactly this md5. The programs in `code_audit/` are those of the auditor; in `theorem_E.py` only spaces were added, and the output files got a header line. The integrator ran both again: the outputs agree.

## Times (PT)

Text complete 4:31. Hostile audit 4:42 to 4:50. Blind reconstruction 4:58 to 5:05. Integration from 5:08.

## Fixes of the hostile audit, and where they were carried out

| Issue | Content | Where |
|---|---|---|
| 1, 1b (credit) | Corollary 4 is the known Reduction | notes in `constructor_A.md`; paper, Section 1.3 and Remark 6.2; not listed as new on the sheet |
| 2 (scope) | the lattice ℤ + iℤ does not give item (ix) for complex scalars | note in `constructor_A.md`; sheet N142: (ix) for complex scalars is named under "Open" |
| 3 (cosmetic) | in Theorem C (c) the constant is only finite | note; sheet, (iv)(c); paper, Theorem 4(c) |
| 4 (cosmetic) | constant in (FD-Q3) ⇒ (FD-S) | note; paper, Lemma 6.1 |
| 5, 6, 7 (cosmetic) | b₀; compactness; the correction game | notes |
| Section 4 of the report | the sentence on initial segments after item (iv) is settled | sheet N142: sentence deleted, new item (iv) |

One remark of the report was made more precise. It says that for linear equations the passage from finite subsystems to the whole system is classical "(Helly; compactness in reflexive spaces)". The classical arguments give a solution in X**, in general not in X; the sheet says it in this form.

A second correction concerns the comparison with older results. The hostile report compares Theorem C(a) with item (iv) of the older sheet, which had the constant 8M. The final paper `large-spaces` (Theorem 5.3, Corollary 5.4) already had every M' > M for sections on all intervals, and 2M₁C for projections that are bounded for all q. The new paper and the sheet compare with these statements. New is only that one-sided sections along a sequence of cuts are enough.

## Sheets

N142: new are (FD-U), (FD-S), item (iv) in a stronger form, items (xvi) to (xviii) and the list "What a counterexample must look like"; the proofs of (x) and (vi) are shortened (complete proofs: papers `coefficient-problem-banach`, `coefficient-problem-u`). N141: item (xxiv) and remarks on (FD-U), (FD-S).

## Paper

`paper/coefficient-problem-finite-subsystems` (version 1.1, 15 pages, final: two independent paper audits, 30 December 2026). For all theorems except E and Corollary 3 it contains the proofs of the blind reader, because they are shorter: the example for one right side needs only a quotient of ℓ¹, and the proof of (FD-S) ⇒ N142 needs neither ℓ¹ nor the bidual. **These proofs were not the object of the hostile audit; the integrator has read them line by line and found no error; both paper auditors have derived them again and found no error.** Differences from the audited statements: 12C² in place of 128C² in Theorem B; Theorem D for every non-summable right side with norms 1 (the last extension is by the integrator, with the same proof); Theorem G without the condition on d^i_j for large j.

**Independence.** The hostile report states that no blind reconstruction was read; the blind report states that only the statements and the check brief were opened. The integrator wrote none of the three texts. The files do not say who the readers were; the coordinator arranged this. All checks were made by automated readers, not by human referees.

## Known and new

Known: Corollary 4; Corollary 1 for real scalars (paper `coefficient-problem-banach`, Section 1.3); two functions are enough (item (x)); sections on all intervals (item (iv), old form); homogeneous spaces on the circle (item (vi)). Tools: gliding blocks, Mazur, Ramsey, Bang's choice of signs, Ball's plank theorem. New as far as we can tell: all other statements. The only literature search for them is a short one by the hostile auditor (30 December 2026).

## Status

N142 `partial`, N141 `partial`, both unchanged. The next step for N142 is (FD-U) or (FD-S).

## Recorded

30 December 2026, 06:15 PT. Published in commit 8836104f8 (05:50 PT). Entered: `problems.yaml` (N142, whose target is this folder now, and N141), `catalog/openness/E1_uncertainty.md` (P014-Q4, P014-Q3), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. The dated notes of part (g) of `INTEGRATION.md` are entered in the three final papers. N142 and N141 stay **partial**, literature status STILL OPEN; no count changed.
