Curated by Paata Ivanisvili

# INTEGRATION — target `small-exceptional-sets-2` (problem N234, power rate; 30 December 2026, 12:12 PT)

*Note of 30 December 2026, 14:22 PT. The two paper audits of Section 5 are finished: version 2 of the paper is final since 12:35 PT, and version 2.1 adds Remark 9.12(d). The package named in Section 3 has been carried out; `records/apply_papers.py` must not be run any more. The additions 1 and 2 of the auditor are confirmed by both paper auditors.*

## 1. What is new

N234 (problem 6 of Nazarov's page) was solved on 29 December 2026 with B(x) = C(log log(1/x))²/log(1/x). The label does not change (solved). New is the rate:

- **Theorem P.** sup_I|f| ≤ e^{5βn} sup_{I∖G}|f| for 0 < β ≤ 1/2, n ≥ Cβ^{−8}, all sums f of n exponentials with real frequencies and all measurable G ⊂ I with |G| ≤ cβ^{21}(log(e/β))^{−14}.
- **Corollary P.** B_∞(x) ≤ Cx^{1/21}(log(e/x))^{2/3} for 0 < x ≤ 1/2. From below B_∞(x) ≥ 2√x.
- **All n** (found by the hostile auditor, derived again by the integrator): sup_I|P| ≤ Cn exp{Cx^{1/21}(log(e/x))^{2/3}n} sup_{I∖E}|P| for all n ≥ 1, |E| ≤ x ≤ 1/2; and sup_I|P| ≤ exp{Cn/log(1/x)} sup_{I∖E}|P| for all n ≥ 1, |E| ≤ x ≤ 1/10. The second order is optimal, because B(x) ≥ c/log(1/x) is necessary for an inequality without an error term.

## 2. Idea of the proof

The filtered sums P_j, the levels λ_j and the choice of μ are those of the first proof; the ratio Q = e^θ of consecutive scales is much larger, θ ≈ β^{−4}. In the first proof the set {|P_j| > e^μ} keeps only a power of β of its measure in each of about β^{−1}log(e/β) critical steps. Now:

1. *Large critical steps* (M_j ≥ M_* ≈ β^{−5}) lose only the factor 1−2ε, where ε^{−1} is 8 times the number of critical steps. At most points of I all parts of P_{j+1} with frequencies in short intervals are small (Remez inequality for thin sets, N133, Proposition 4.3). By Nazarov's theorem a part that is large somewhere needs many frequencies, so at most m_0 ≈ β^{−2} parts matter. Near a given point each part is a polynomial of degree about DM_j/θ times an exponential. So P_{j+1} is there a sum of so few terms that Nazarov's theorem costs less than κM_j.
2. *Small critical steps* lie in an initial stage with at most M_+ ≈ β^{−7} frequencies. It is treated as one step with the local inequality of N133 (Theorem 1.4); the measure loses the factor η_2 ≈ β^{7} once.
3. The coarsest sum is estimated with the Remez inequality for thin sets again. All powers: ϱ ≈ β^{14}, η_2 ≈ β^{7}, together β^{21}.

## 3. Where it goes

| Place | What |
|---|---|
| sheet N234 | first page; Section 2, "Best known results now"; first theorem with Cn/log(1/x); new subsection "A power rate" with the idea of the proof, checks, known and new; open points; audit records; paper. Program: `tools/sheet_edit.py` of the package |
| `problems.yaml`, N234 | `our_status`, `short_title`, keyword "power rate" (`yaml/apply_fields.py` of the package). `progress: full`, `result: solved`, `target`, `papers`, `recorded` stay |
| `catalog/openness/W001_unsolved_page.md` (W001-Q6), `catalog/openness/E1_uncertainty.md` (P017), `targets/small-exceptional-sets/AUDIT.md`, `STATE.md` | dated notes (`records/apply_pairs.py` of the package) |
| `catalog/recheck/LOG.md`, `PROGRESS.md` | entries in `records/` of the package |
| `paper/small-exceptional-sets` | version 2 (27 pages): new Section 9 with a complete, shortened proof; Theorem 1.4 and Corollary 1.5; `STATUS.md` "version 2, new section: draft"; `REVISIONS.md` |

**Sheets that quote the old rate:** only N234. The sheet N129 mentions the theorem twice without a rate ("the base of the power tends to 1"); this stays true, no change is needed. The sheet N133 does not mention N234.

**Papers that quote the old rate:** `turan-small-sets` and `turan-small-sets-2` (dated notes of 29 December), `zygmund-exponent-one` (Section 1.4; it also names Section 9.2 of the paper on N234, which is Section 10.2 in version 2). They are correct as they stand, with version 1. When version 2 is final, `records/apply_papers.py` of the package makes the changes; test builds were without errors (31, 14 and 24 pages, as before). `turan-canonical-mean` and `turan-constant-four-sets` quote only Corollary 1.2 of version 1; no change.

## 4. What remains open

1. The right power of x in B_∞(x): between 1/21 and 1/2. The numbers 21, 14 and 8 come from the bookkeeping. The auditor sketches 1/17 with a stronger Remez inequality (Addition 4); not used and not checked by a second reader.
2. A linear rate at the centre, |f(0)| ≤ Cn^C e^{C|X|n} sup_{[−1,1]∖X}|f|. It would give B_∞(x) = O(x^{1/3}).
3. Complex exponents.

For all n at once and without an error term the order of the best rate is known now, 1/log(1/x), if the additions 1 and 2 of the auditor are confirmed by the paper audits.

## 5. Checks that are still missing

- Two paper audits of version 2 (Section 9, the proofs of Theorem 1.4 and Corollary 1.5, the changed places in Sections 1, 8 and 10). The points to attack first are listed in `paper/small-exceptional-sets/STATUS.md`.
- A blind proof of the statements for all n (Theorem 1.4, Corollary 1.5): the blind reader had only Theorem P and Corollary P. The deduction is short (one page).
