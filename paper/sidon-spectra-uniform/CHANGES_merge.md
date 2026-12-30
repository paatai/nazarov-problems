Curated by Paata Ivanisvili

# Merge of the two paper audits: `paper/sidon-spectra-uniform` (N132, N233, N127)

Base: commit 17c220ff8 of `cursor/nazarov-48h-hunt-3ca5` (the paper and the three sheets are unchanged since a7c12aa6e). Merged by paper auditor 1.

## Files (relative to the root of the repository)

| File | State |
|---|---|
| `paper/sidon-spectra-uniform/main.tex`, `main.pdf` | changed (17 pages) |
| `paper/sidon-spectra-uniform/STATUS.md` | changed: FINAL |
| `paper/sidon-spectra-uniform/AUDIT_paper_1.md`, `AUDIT_paper_2.md` | new |
| `paper/sidon-spectra-uniform/code_audit1/` (`salie_check.py`, `salie_check_output.txt`, `merged_fixes.diff`), `code_audit2/` (`n132_checks.py`, `n132_checks_output.txt`) | new |
| `problems/N132-quantitative-zygmund-theorem-for-a-union-of-two/problem.tex`, `problem.pdf` | changed (12 pages) |
| `problems/N233-uniform-zygmund-type-inequality-for-random-spars/problem.tex`, `problem.pdf` | changed (7 pages) |
| `problems/N127-kislyakov-type-conjecture-p-sets-versus-uniform/problem.tex`, `problem.pdf` | changed (9 pages) |

## Changed sentences outside proofs

Paper:
1. Abstract, "We also obtain estimates of this kind …": hypothesis of Corollary 1.5, size of the random set, "with probability tending to 1".
2. Section 1.2: "(we may assume that G is not trivial; then μ has no atoms)".
3. Theorem 1.2(a): "all even integers q ≥ 2".
4. After Theorem 1.2: new sentence, F can be chosen nonincreasing, with the reason.
5. After Theorem 1.2: "for example to unions of k sets with R(Λ_j) ≤ R that consist of sums of at most two elements of a dissociate set".
6. Section 8.2: Pisier's criterion for Λ ⊂ Γ∖{0}.
7. End of Section 8.2: credit for the bound C_S log n (Rudin's Theorem 3.6 and its corollary; Stechkin, Helson).
8. Section 8.3: credit for (8.1) (Bonami, Chapter II, Theorem 5 and Corollary 4); [Iv2, Theorem 3].
9. Section 9.2, first sentence: where connectedness is used.
10. Section 9.3: how (9.1) follows from formula (3.4) of Wang; the last statement is conditional on [Wa].

Inside proofs: Lemma 4.1 (I_1 = ℕ), Section 5.1 (μ(E) ≥ m), Section 9.3 (choice of J_n; the 2k Sidon sets in the limit group).

Sheets:
11. N132, summary: "and also if … (for unions of any bounded number of spectra this second statement contains the first one)"; "B₂-set" instead of "Sidon set" in "Further results", (vii), (x) and the credit line; "a nonincreasing F" in (xiv); the paper is final (two places).
12. N233: the paper is final (three places). 13. N127: the paper is final (one place).

## Not applied
Audit 1 no. 10 (optional reference to López and Ross, Chapter 9): neither auditor has seen the book.
