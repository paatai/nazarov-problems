Curated by Paata Ivanisvili

# Errata to `constructor_A2.md` (written by the recorder after the audit, 22 December 2026)

The audited file (md5 6ac338d2b422dcf9c6450d59d3e015a9) is not changed. Theorem 2, Corollary 3 and their proofs need no correction. The remarks R1–R4 of `audit_hostile_A2.md` concern the text around them.

1. **Section 5, second item: too strong.** It says that the cases still open, among sets with λ_j − λ_1 ≤ Qj, need residues that do not fit into an arc of length < ½ *and* unboundedly many junctions with jumps near ½. The second half does not follow. Read instead: "Theorems 1 and 2 do not apply if the residues do not lie in an arc of length < ½ and there are unboundedly many junctions at comparable ranks." Example without jumps near ½: n runs of L consecutive elements, all gaps between consecutive runs equal to 5/3 (cosets 0, ⅔, ⅓, 0, …), n, L → ∞. Numerically the lower L² bound on [−½,½] tends to 0 for these sets as L grows.
2. **Section 0, the sentence on Question 9.4(a).** The question is asked without the condition λ_j − λ_1 ≤ Qj. Corollary 3 answers it for θ ≠ ½ under this condition only (the file says so; keep the condition whenever the sentence is quoted).
3. **Section 5, third item.** The condition λ_j − λ_1 ≤ Qj is needed only for the weights 1/j: without it the inequality holds with the weights 1/(1+λ_j−λ_1) (`blind_reconstruction_A2.md`, Section 5, remark 3, and the proof on the sheet).
4. **Section 5a.** The norms between 6 and 10 belong to a completed sequence that omits one free point in every gap 2−θ. For the sequence of Section 3 they are at most 14.5 for the same sets (k ≤ 8). The conclusion is the same.
