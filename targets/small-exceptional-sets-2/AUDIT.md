Curated by Paata Ivanisvili

# AUDIT — target `small-exceptional-sets-2` (problem N234, the power rate; 30 December 2026, PT)

**Subject.** The first theorem on N234 (target `small-exceptional-sets`, 29 December 2026) answers the question with B(x) = C(log log(1/x))²/log(1/x). This target improves the rate for large n. N234 was solved before and stays solved.

## Verdict (30 December 2026, 12:05 PT): VERIFIED (hostile audit and blind reconstruction at level 2 passed).

**Theorem P.** There are absolute constants c > 0 and C ≥ 1 such that sup_I|f| ≤ e^{5βn} sup_{I∖G}|f| for all 0 < β ≤ 1/2, all n ≥ Cβ^{−8}, all sums f of n exponentials with real frequencies and all measurable G ⊂ I = [0,1] with |G| ≤ cβ^{21}(log(e/β))^{−14}.

**Corollary P.** B_∞(x) ≤ C x^{1/21}(log(e/x))^{2/3} for 0 < x ≤ 1/2, where B_∞(x) is the upper limit, as n → ∞, of (1/n) log of the largest quotient sup_I|f|/sup_{I∖G}|f| with |G| ≤ x. Known from below: B_∞(x) ≥ log((1+√x)/(1−√x)) ≥ 2√x.

## Claims and verdicts

Audited text: `constructor_A.md`, md5 555644e2e06e909dec54ec42def3a648.

| Claim | Hostile audit A | Blind reconstruction A (level 2) |
|---|---|---|
| Lemma A (Taylor polynomials), Lemma B (Remez inequality for thin sets) | VALID | PROVED |
| Lemmas 1, 2 (regular and not regular points) | VALID | PROVED |
| Lemmas 3, 4 (typical points, few relevant parts) | VALID | PROVED |
| Lemma 5 (a large critical step loses only the factor 1−2ε) | VALID | PROVED |
| Lemma 6 (the early stage in one step) | VALID | PROVED |
| Proposition 7, Lemma 8 (path, coarsest scale) | VALID | PROVED |
| Theorem P | VALID, even with e^{4βn} | PROVED, with e^{4βn} |
| Corollary P | VALID | PROVED |
| Remarks in Sections 4 and 7 of the text | to be fixed (F1) | not in the statements |

Neither report found a gap or a wrong inequality. Level 2 means that the blind reader was given the statements of the lemmas, without proofs. A proof from the two main statements alone (level 1) was tried for about 50 minutes and not completed; the report says this, and contains only ideas for level 1.

## The items of the hostile audit and where they were carried out

| Item | Carried out |
|---|---|
| F1 the text says too little: Theorem P also removes the factor (log log(1/x))² for all n | Corollary 1.5 of the paper; first page, first theorem and subsection "A power rate" of the sheet |
| F2 quote N133 in its final form (log^{14}; Proposition 4.3 with a union of cells) | paper, (9.6) and Lemma 9.3; Lemma 9.3 is the auditor's Lemma B′ |
| K1 letters with several meanings | new notation in the paper (list below) |
| K2 the cases l = 2, 3 in Lemma 1 | paper, proof of Lemma 9.4: "for l′ ≤ l+2 this is sufficient", C_{11} ≥ 32 |
| K3 Lemma 8, "dimension n" | not needed: Lemma 9.3 is stated for all sums with at most m terms |
| K4 "c = 1/21 up to a power of the logarithm" | the exact form x^{1/21}(log(e/x))^{2/3} is given everywhere |
| K5 the filters and the bookkeeping of the published paper | done: Sections 9.2 and 9.9 of the paper; every active step lowers the level by κM_j |

## The auditor's additions

| Addition | Status |
|---|---|
| 1. For all n ≥ 1 and \|E\| ≤ x ≤ 1/10: sup_I\|P\| ≤ exp{Cn/log(1/x)} sup_{I∖E}\|P\|; optimal order by (1.6) of the paper; the same for the L^q norms with C_q | derived again by the integrator, with a slightly different proof (from addition 2): Corollary 1.5 of the paper |
| 2. For all n ≥ 1 and \|E\| ≤ x ≤ 1/2: sup_I\|P\| ≤ Cn exp{Cx^{1/21}(log(e/x))^{2/3}n} sup_{I∖E}\|P\| | derived again by the integrator: Theorem 1.4 of the paper |
| 2′. n ≥ C″β^{−1}log(e/β) is sufficient in Theorem P | contained in 2; mentioned here only |
| 3. L^q norms: factor 2^{1/q}e^{5βn}, if 2\|E\| satisfies the condition | derived again by the integrator: Remark 9.12(b) of the paper |
| 4. The exponent 1/17 in place of 1/21 (needs a stronger form of the Remez inequality for thin sets) | not used, not checked by a second reader |
| Point B: with an elementary inequality in place of the local theorem of N133 the exponent is 1/28 | not used, not checked by a second reader |

So additions 1, 2 and 3 have been read by two people (the auditor, who found them, and the integrator). The two audits of the paper (30 December 2026) were the third and the fourth reading; no gap was found.

## Where the new section of the paper differs from the audited text

The paper `paper/small-exceptional-sets`, version 2, contains in Section 9 a complete proof in a shortened form. The method and the exponents are those of the audited text. The differences are the points that the paper audits should attack first.

- **J1. One lemma on growth.** Lemma 9.4 (with a parameter l) replaces the growth estimates in Lemmas 1, 2 and 6. It is used with l = 1 at regular points and with the largest bad index l in Lemma 9.5. The levels of the coarser sums may grow like 2^i (as in the first paper) in place of e^i.
- **J2. Partition into parts.** F_v = P_{j+1} ∗ ψ_v with the Fejér kernel times the damping factor b_M; the L¹ norm is at most 1. (Constructor: a sinc kernel, with a logarithmic norm.) Every frequency is in at most three parts.
- **J3. The start of the path.** b is the smallest index > j_* with g_b ≥ ΓM_*, and a = b−1 if M_{b−1} ≥ M_*, else a = b. (Constructor: a condition on the sum S_b.)
- **J4. Bookkeeping.** Every active step, critical or harmless, lowers the level by κM_j; Lemma 5.1(i) gives μ−ℓ_j ≤ ℓ_*+g_j/8. There is no separate sum over the harmless steps.
- **J5. Early stage by contradiction** (Lemma 9.9), as in the blind reconstruction.
- **J6. Quoted inequalities** in the final form of N133: Theorem 1.4 (with log^{14}) and Proposition 4.3.
- **J7. Constants.** ϑ is replaced by the numbers in (9.3); they are all given by Z, β and 𝓛 = log(e/β). A program tests all inequalities "for large Z" with 60 digits, for β from 1/2 to 10^{−1000} and for several values of the quoted constants: all hold for Z ≥ 10^{35} … 10^{43} (`paper/small-exceptional-sets/code/check_power_rate.py`). The proof does not depend on this program.
- **J8. New proof of Corollary 1.5** from Theorem 1.4 and Proposition 8.2.

Names. Constructor → paper: ratio e^q → Q = e^θ; large constant Q → Z; L = 1/β, l_0 = log(eL) → β, 𝓛; Y_0 → M_*; n_0 → Σ_*; Y_1 → ℓ_*; M′ → M_+; v_1, v_2 → η_1, η_2; ρ → ϱ; x(β) → x_1(β); R_v → F_v; Lemmas A, B, 1–6, 8 → Lemmas 9.2, 9.3, 9.4–9.9, 9.11; Proposition 7 → Proposition 9.10.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 555644e2e06e909dec54ec42def3a648 | the audited text (29 December 2026, from 20:22 PT; explicit parameters 22:29 PT) |
| `audit_hostile_A.md` | 41d41dff1fd6dbc8f6b40ac0a07639f2 | hostile audit (30 December, 09:04 – 09:30 PT) |
| `audit_code_A/` | — | three programs of the auditor and their outputs: all inequalities between the parameters, a variant for the exponent 1/17, search for extremal examples |
| `blind_statements_A.md` | 353e961decf115d81a2d370342bd1a4d | statements for the blind reader, level 1 |
| `blind_statements_A_level2.md` | 51baab04847d6689ab7e8dbe4816f746 | the same, level 2 (with the key lemmas) |
| `blind_reconstruction_A.md` | 8300faf0acd87688766567cd326534b6 | blind reconstruction (30 December, 09:53 – 11:15 PT) |

The new texts are byte for byte the files of the exchange folder.

## Quoted theorems

F. L. Nazarov 1993, Theorem 1.5 (Turán's lemma for measurable sets); problem N133, `paper/zygmund-exponent-one`, Theorem 1.4 and Proposition 4.3; T. Erdélyi 2017, Theorem 2.3 of the preprint (Nikolskii inequality with the factor πn/2), only for n ≤ C(x). The constructor also uses the theorem of G. Halász 1983; the paper has Lemma 2.1 in its place. These theorems were not proved again in the two checks, except that the hostile auditor derived the Remez inequality for thin sets again.

## What is not claimed

The powers 21, 14 and 8 are the result of the bookkeeping; nobody tried to improve them, except for addition 4. The right power of x in B_∞(x) is open; it lies between 1/21 and 1/2.

## Recorded

30 December 2026, 12:20 PT. Published in commit 598a0bada (12:14 PT). Entered: `problems.yaml` (N234: `our_status`, `short_title`, one keyword; its target stays `small-exceptional-sets`, and its date stays the time of the solution), `catalog/openness/W001_unsolved_page.md` (W001-Q6), `catalog/openness/E1_uncertainty.md` (P017), `../small-exceptional-sets/AUDIT.md`, `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N234 stays **solved**; no count changed.

Added at 12:42 PT: version 2 of the paper is final since commit a0a675238 (12:35 PT; two independent paper audits, both with every line of Section 9 derived again). Entered: `problems.yaml` (N234, state of the paper), `catalog/openness/W001_unsolved_page.md` (W001-Q6), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N234 stays **solved**; no count changed.

## Added on 30 December 2026, 14:22 PT: two statements of the paper with a second reading

Both statements come from paper audit 1 of version 2 (`paper/small-exceptional-sets/AUDIT_paper_v2_1.md`); they are not in the audited text of this target. Second reading: `paper/small-exceptional-sets/SECOND_READING_v2.md` (12:43 – 12:49 PT).

| Statement | Second reading | Place |
|---|---|---|
| L^q norms, fixed q < ∞: for all n ≥ 1 and \|E\| ≤ x ≤ 1/2 the exponent C_q(x^{1/21}(log(e/x))^{2/3} + x^{1/max{2,q}}log(e/x))n is possible, without an error term; for q < 21 the second term can be omitted. So for all n at once a logarithmic rate is necessary only for q = ∞, or if the constant shall not depend on q | VALID; also derived again by the integrator | paper, version 2.1, Remark 9.12(d); sheet, after the first theorem |
| sup_I\|P\| ≤ exp{Cx^{1/3}(log(en))^{14/3}n + C(log(en))^{14}} sup_{I∖E}\|P\| for all n ≥ 1 and \|E\| ≤ x ≤ 1/2 (from N133, Theorem 1.4) | VALID, derived again; not fully blind, because the form of the bound was known to the reader | paper, Section 10.2; sheet, "A linear rate at the centre" |

The first statement rests on Theorem 1.4 of the paper, so on Theorem P, and on the inequality of Nikolskii type of Erdélyi (Theorems 2.3 and 2.4 of the preprint). Addition 1 above gives C_q/log(1/x) for the L^q norms; for fixed q < ∞ this order is not optimal. Version 2.1 of the paper stays final.

Published in commit aec80ad7a (14:37 PT). Entered at 14:47 PT: `problems.yaml` (N234: `our_status`, `short_title`), `catalog/openness/E1_uncertainty.md` (P017), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N234 stays **solved**; no count changed.
