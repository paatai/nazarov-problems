Curated by Paata Ivanisvili

# AUDIT — target `mps-critical-length-2` (problem N138; 29 December 2026, PT)

**Subject.** F. L. Nazarov (Algebra i Analiz 7 (1995), no. 2, p. 107) proved the inequality of McGehee, Pigno and Smith for real frequencies with λ_{j+1} − λ_j ≥ 1 on every interval of length Δ > 1 and wrote: "(К сожалению, нам неизвестно, можно ли взять Δ = 1)" — unfortunately, we do not know whether one can take Δ = 1. This target answers the question: one cannot. Earlier results of the project on N138 (positive results for special frequencies and coefficients) are in `targets/mps-critical-length`, `targets/mps-alternating-cosets` and `targets/mps-inequality`; they stay valid.

## Verdict: VERIFIED (hostile audit VALID, blind reconstruction VALID; both finished on 29 December 2026, 17:55 and 18:03 PT)

Text: `constructor_A.md`. I = [−½, ½], e(x) = e^{2πix}.

1. **Theorem 1.** For every ε > 0 there are finite 1-separated λ_1 < … < λ_N and a_j ∈ ℂ, not all 0, with ∫_I|Σa_je(λ_jt)|dt ≤ ε Σ|a_j|/j. For every N ≥ 20 one can take ε = C(log log N)^{−1/6}.
2. **Corollary 2.** (a) The same with real a_j. (b) The λ_j can be rational. (c) c(Δ) ≤ C(log log(1/(Δ−1)))^{−1/6} for 1 < Δ ≤ 1.01; so c(Δ) → 0 as Δ ↓ 1.

| Claim | Hostile audit | Blind reconstruction |
|---|---|---|
| Theorem 1, first part (the answer to the question) | VALID | VALID (proved, level 1) |
| Theorem 1, rate (log log N)^{−1/6} | VALID | VALID (proved, with the better rate C(log log log N)^{1/2}(log log N)^{−1/4}) |
| Corollary 2(a), (b) | VALID | VALID (proved, both at once) |
| Corollary 2(c) | VALID | VALID (proved, with the corresponding better rate) |
| "full answer to the question of the sheet" | VALID, word by word | — |

## Files (md5)

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 93612267b785957e40a9d2c489f321f6 | the audited text |
| `blind_statements_A.md` | 023ff3df0b29d59fadb18c42eb5d7f29 | statements given to the blind reader |
| `audit_hostile_A.md` (in the shared folder `n138_audit_hostile_A.md`) | 8ce2dae1783272b5c0d65339eb9181e0 | hostile audit, 17:25–17:55 PT; code in `n138_audit_hostile_A_code/` |
| `blind_reconstruction_A.md` (in the shared folder `n138_blind_reconstruction.md`) | 62ac2c70af0f614cf140cd214385e326 | blind reconstruction, level 1, 17:24–18:03 PT; code in `n138_blind_reconstruction_code/` |
| `short_proof_integrator.md` | 91ee55aaf16b21a7143c536a178b21b5 | shorter version of the proof, by the integrator |
| `code_integrator/` | — | three numerical tests of the shorter version (evidence only): the two bounds of Lemma 2.2; the whole construction as an exact list; ∫\|v_k\|/α stays below 0.31 for k ≤ 16 and α = ½, ¼, ⅛ (bound 16), while for a fixed jump b = ½ the integral grows like log L |

## Checks

- **Hostile audit** (finished 17:55 PT): no gap found. Every line derived again; the three decisive points (the estimate at the ends uniformly in k, W ≥ M/8, the mean square in the middle) derived a second time in another way; tests on explicit lists of up to 26,220 exact rational frequencies; every theorem of the sheet and of the two papers compared with the example: no contradiction; literature searched again.
- **Blind reconstruction:** (level 1, statements only; 17:24–18:03 PT): all four claims PROVED, no correction of a statement. **The example is a different one:** frequencies n − (β/π)log p(n), where p(n) is the left end of the run of n, about K log n runs in every dyadic block, the first integer of each run omitted; coefficients (−1)^n A(n) with A(n) ≈ 1/log n. The main term is an exact Gamma integral without stationary point (factor e^{−πβ}); the omitted integers and the steps of the phase are estimated by the large sieve. So the answer has two independent proofs with two different examples. The integrator read this proof line by line: correct.
- **Third reading (integrator, 17:32–17:50 PT):** Sections 2–5 of `constructor_A.md` read line by line, all constants recomputed: correct. The source was opened (Math-Net.Ru, p. 107), and so were arXiv:2311.17714, 2303.10919, 2409.07093 and the published version of the survey: all quotes are correct.

## The version of the proof in the paper and on the sheet

The paper and the sheet use the same example, but a shorter version of the proof (`short_proof_integrator.md`; in the paper Lemmas 2.1, 2.2 and 3.1). The proof of the blind reconstruction is longer (about four pages) and needs more tools, so it was not taken as the main proof; its example is sketched in Section 3.5 of the paper and in a paragraph of the sheet. Differences from the audited text:

1. The interval is centred from the beginning. Then the coefficients of a block are (−1)^{i+l}c_i, so they are real, and Corollary 2(a) needs no separate argument. (The hostile auditor found the same: remark R1.)
2. One block is written as h = u + v with ∫_I|u|² ≤ 4n and ∫_I|v| ≤ 9[(b + 1/n)log L + (nb)^{−3}]. The interval is not split at δ. The estimates are those of Lemma 2(3) and (4) of the audited text.
3. As a consequence the exponent is **1/4 instead of 1/6**.
4. The bounds for D_n come from the single inequality |D_n(y)| ≤ min{n, n^{−3}(2y)^{−4}}.
5. The parameter a of the audited text is called b, to avoid a conflict with the coefficients a_j.

New statements in the paper, and who has checked them:

| Statement | Checked by |
|---|---|
| exponent 1/4 in place of 1/6 (paper, Theorem 1.2; sheet, "Rates") | integrator, both paper auditors; every exponent less than 1/4 follows from the blind reconstruction as well |
| all gaps in [1, 2) | hostile auditor (gaps are 1 or 2 − a_k), integrator |
| one infinite sequence without any constant (paper, Theorem 1.3; sheet, "One sequence") | hostile auditor (remark R2, whose argument is used), integrator |
| bound C(log m)^{−1/4} for m lattice runs (paper, Theorem 1.2(b)) | hostile auditor with the exponent 1/6 (remark R3), integrator |
| Questions 9.1 (first part), 9.4(b) for G ≥ 2 and 9.5 of `paper/mps-inequality` are answered | hostile auditor (R3), integrator |
| the constants in Theorems D and E of the sheet tend to 0 when K → ∞ and κ → 0 | hostile auditor (Section 4), integrator |
| remark that higher powers of the kernel give every exponent less than 1/3 (paper, after Question 5.1; no proof given, not used) | integrator; derived again by both paper auditors |
| gaps in [1, 1+δ] for every δ > 0, and one sequence whose gaps tend to 1 (paper, Proposition 3.2; sheet, "Gaps close to one"); so Question 9.4(b) of `paper/mps-inequality` has the answer no for every G > 1 | paper auditor 1 (author of the statement and of the proof); a second, independent reader: VALID (`AUDIT_prop_3_2.md` in the folder of the paper) |

Both paper auditors confirmed all rows of this table except the last one, which is new (29 December 2026; `paper/mps-critical-length-counterexample/AUDIT_paper_1.md`, `AUDIT_paper_2.md`).

## Fixes of the hostile audit and where they are carried out

| Fix | Carried out |
|---|---|
| F1: the line "Literature status" stays STILL OPEN; the name "Theorem G" is confusing | sheet: status line as asked for; the theorem is called Main Theorem |
| F2: rational α also for the rate | paper, Section 3.3: α is rational from the beginning |
| F3: the survey does not "conjecture" that Δ > 1 is necessary | paper, Section 1.1, and sheet, Section 2: literal quotes, with the second remark of the published version |
| F4 = R1: real coefficients directly | paper, (2.1) and Section 3.1; sheet, proof |
| F5: `code_A/` of the constructor is not in the shared folder | to be done by the coordinator (or delete the references to it) |

No fix concerns the validity of a claim. Corrections of statements: none.

## Known and new

Known: the question (Nazarov 1995; stated as open in Jaming–Kellay–Saba 2024, Jaming–Saba 2024, Question 2, and Jaming–Kellay–Saba–Wang 2025); Ingham's counterexample for the L² norm at the critical length (two lattice runs, another mechanism; it gives no L¹ example, by (iv) of the sheet); concentration of the L¹ norm outside a short interval for nonnegative coefficients (Bonami–Révész 2008, Theorem 5), where the inequality is nevertheless true. The tools (powers of the Dirichlet kernel, random signs, orthogonality; in the second example the large sieve and the Gamma integral) are standard. New as far as we can tell (searches of the constructor, the auditor and the integrator on 29 December 2026): the counterexample and all its consequences.

## What stays open

The order of the loss (between c/log N and C(log log N)^{−1/4} for N frequencies); the class of the frequency sets for which the inequality holds at Δ = 1, in particular finitely many cosets of ℤ; coefficients of modulus one. (Corrected at the merge of the paper audits: a bound for the gaps does not help, see Proposition 3.2 of the paper.) The blind reader gives a heuristic argument (his Remark 5, not proved) that a modification of his example might give the rate (log log log N/log log N)^{1/2}. `constructor_A2.md` of this target announces a positive result for two cosets; it is not audited and is not used here.

All checks were made by automated readers.
