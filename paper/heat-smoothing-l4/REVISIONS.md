Curated by Paata Ivanisvili

# Revisions of `paper/heat-smoothing-l4`

## Reference, 22 December 2026, 18:27 PT (12 pages)

Bibliography entry [HI26]: one sentence added, which names arXiv:2612.36345 (22 December 2026) of the same authors. Nothing else changed. `main.tex` md5 76885ff435783afbba318a2ec54e7061.

## Final version, 22 December 2026, 12:22 PT (12 pages)

`main.tex` md5 5dd0bdcfaf07b26aa3c6ba8275395e68. No theorem, constant, certificate or number was changed. Two proofs have a short additional explanation (contraction in Section 2, one integral in Section 6, Step 5).

**Points found by both audits (one wording was chosen)**
- Abstract: only the *Gaussian form* of the conjecture is equivalent to the comparison with one variable (audit 1, issue 1; audit 2, minor 2). Wording of audit 1.
- Section 1.2: the decay for one variable *follows from* a theorem of Eskenazis and Ivanisvili (1: issue 2; 2: minor 4a). Wording of audit 1.
- Credit to Cortooms for the scheme of the half of the proof of Theorem 4 that leads from (1.8) to (1.1): one sentence in Section 1.7 and one at the beginning of this half in Section 7 (1: issue 8; 2: major 1). Audit 2 asked for the first sentence in Section 1.6; it stands in Section 1.7, where audit 1 wanted it, with the more explicit content of audit 2.
- Section 2: the contraction property of e^{−tL} is proved by Mehler's formula, the invariance of the Gaussian measure and Jensen's inequality (1: issue 9; 2: minor 5). Wording of audit 1.

**Audit 1 only (`code_audit1/fixes.diff`, `code_audit1/check_py.diff`, all applied)**
- Section 1.6: exact statements of the results of Eskenazis and Ivanisvili in Gauss space, with their Lemma 9 (issue 3); Theorem 1.3 of Heilman, Mossel and Oleszkiewicz (issue 4); Theorem 10 of Eskenazis and Ivanisvili 2020 with its statement (issue 5); Janson's question is open for p > 2 that is not an even integer (issue 6); "as far as we can tell" (issue 7).
- Section 1.8, numerical remark: "up to about 10^{−4}", because the solvers have reduced accuracy for the window (3,11) (issue 11).
- `code/check.py`: one additional line, which rejects a file with two matrices for the same pair (ℓ,j) (issue 10). The output is unchanged.

**Audit 2 only (`code_audit2/fixes.diff`, all applied)**
- Abstract and Section 1.3: Theorem 1 gives a *sufficient* condition; it is not known whether it is necessary (minor 3).
- Section 1.2: open for functions of arbitrarily many variables (minor 4b).
- Remark 3.3: the kernels live on pairs (I,S) (minor 6).
- Section 6, Step 5: the integral of u^α over (0,b) (minor 7).
- Section 7: Walsh functions instead of "characters"; the case g = 0 (minor 8).
- Section 1.6: earlier sum of squares proof of a fourth moment inequality (Barak et al., new reference [BBH12]) (minor 9).
- Notation (d,D) for windows; "first part of Theorem 2"; "next to them"; the letter y in the remark on projections (minor 10).
- [Cort26]: address of the preprint (minor 11).

## Draft 1, 22 December 2026, 11:21 PT (12 pages)

`main.tex` md5 6d68758d66cf0132763553f5e3b4204c. Both paper audits read this version.
