Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A_asymptotics.md` (N027 (b), leading asymptotics of C(Q))

**Audited:** `constructor_A_asymptotics.md`, md5 f86f5ef20badd59330ecc869b0850420 (293 lines, header "this version 01:05"), with `code_A/asymptotics_checks.*`, `code_A/reduced_lattice.*`. Used as verified: `constructor_A.md` (md5 318b33306d06747476db468869dee8f8) and its `AUDIT.md`.
**Times (PT, Tuesday 22 December 2026):** started 01:01; FIRST VERSION 01:45. No `blind_*` file was opened. Own code: `code_audit_A_asymptotics/`.

## 1. Verdicts (first version)

| Claim | Verdict |
|---|---|
| Theorem A for \|ε_J\| ≤ 1, one- and two-sided level sets: C(Q)/(Q log Q) → 4/(8−e) | **VALID** |
| Theorem A for signs ε_J = ±1 | **VALID**; the proof in the file rests on Theorem 2 of the target `weak-type-multipliers` (N026). A direct proof that does not need it is in Section 3 below |
| Theorem B (explicit supersolution for every θ > θ\*, none for θ < θ\*) | **VALID** |
| Sections 5–9 (remarks, literature, sheet text) | **VALID WITH FIXES** (wording, see Section 5) |

No gap was found in the two proofs. Details, computations, fixes, novelty and accepted wording follow in the final version.
