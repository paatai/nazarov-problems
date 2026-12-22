Curated by Paata Ivanisvili

# REVISIONS — paper/factory-moments-characterization

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 | df96965d509e37187744af788a8f2657 | 1098 lines, 24 pages; read completely by both paper auditors |
| **final** | a4f785b9627673679a612cdc175f48db | 1101 lines, 25 pages; this version (22 December 2026, 09:33 PT) |

No theorem, corollary, proposition or lemma is changed, and no number of a statement, formula or section (all 91 labels compared).

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (nos. 1–11, `code_audit1/fixes.diff`), A2 = `AUDIT_paper_2.md` (I1–I5, `code_audit2/fixes.diff`), N = at the merge. The table was made from the comparison of the two files. These are all changes.

| Place | Change | Source |
|---|---|---|
| Abstract, last sentence | "none of the conditions that define the classical spaces B^{2α}_{∞,1}, B^{2α}_{∞,∞} and F^{2α}_{∞,1}"; before: "none of the classical Besov or Triebel–Lizorkin conditions of order 2α" | A1-1 |
| Section 1.1 | the numbers of results in [HNP] are those of arXiv:0808.1936v3 | A1-2 |
| Section 1.2 | (U_α) and (P_α) are different properties, by [Lon, Proposition 1.2] | A2-I3; "for all s > 0" in place of "for all α > 0", because α is fixed there (N) |
| After Theorem 1.4 | where each implication is proved | A1-3 |
| Section 1.5 | "none of the following three classical conditions" | A1-1 |
| Section 1.5, items 1 and 3 | the other values of the third index: B^{2α}_{∞,r}, 1 < r < ∞, is not necessary; the conditions for F^{2α}_{∞,r}, r > 1, are weaker than for r = 1 | A2-I4 |
| Section 1.5, item 2 | credit: [Lon, Proposition 2.8] | A2-I1 |
| Section 1.6, Mendo | optimal "for some of these functions … among all factories that are fast in the sense of [NP]" (compared with the abstract of the source) | A1-4 |
| Section 1.6, Long | exact description of his Theorems 2.1, 2.2 and Proposition 2.4 | A1-5 |
| Section 1.6, Long | the choice of a random path in the tree and Lemma 2.3 are his | A2-I2 |
| Section 1.6, Farrell | error probabilities of at most ¼; a lower bound for suitable p arbitrarily close to p₀ | A1-6 |
| Section 1.6 and bibliography | new reference [Er] (Erdős, Ann. of Math. 43 (1942), 419–436; data compared with Crossref) for the test of the law of the iterated logarithm | A1-7 |
| Section 2.1, (2.3) | the second inequality holds also for y ∈ {0,1} | A2-I5 |
| After Lemma 2.3 | credit: [Lon, Section 1.1]; for the rounding [HNP, p. 4] | A2-I2 |
| Lemma 7.2(a), proof | the case that I_n(p) contains points larger than ½ | A1-8 |
| Lemma 7.2(b), proof, Step 3 | the form of the bound for (n,p) ∈ 𝒬 with nv ≤ c₅ | A1-9 |
| Section 8, before (8.4) | "If L₀ is large, then θ_L ≤ 1 and"; the same condition stood a second time at the end of the sentence and is removed there (N) | A1-10 |
| Remark 9.1, end | from the bound of ω₀(1/n) to (E_α) | A1-11 |
| Remark 9.2(b) | the one-sided cusp is due to Long [Lon, Proposition 2.8]; pointer to the archive of machine-checked proofs quoted in [FM] | A2-I1 |

The steps that A1-8 to A1-11 add to proofs were checked line by line at the merge.

## Not used

Both audits offer an addition in a separate diff. Neither is in the paper, because the task of the merge did not ask for new results.

- `code_audit1/optional.diff`: Remark 9.2(d), no space B^{2α}_{ϱ,r} or F^{2α}_{ϱ,r} characterizes (U_α). Found by auditor 1; read at the merge by auditor 2 and found correct.
- `code_audit2/optional_critical_exponent.diff`: condition (1.9) is sufficient also for κ = 2α (two checks), and not for κ > 2α (one check). The file `code_audit2/optional_critical_exponent_final.diff` is the same addition for the final version (it then has 26 pages, no warnings).
