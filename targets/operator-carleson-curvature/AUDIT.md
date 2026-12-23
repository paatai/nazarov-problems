Curated by Paata Ivanisvili

# AUDIT — target `operator-carleson-curvature` (N010; eighteenth pass; 21–22 December 2026, PT)

Operator measures that embed the vector Hardy space H²(H): necessary and sufficient conditions by bounded analytic operator functions, by a curvature (Riccati) inequality and by conformal martingales.

## Files
| File | md5 |
|---|---|
| `constructor_A.md`, audited version (21 December, 23:08 PT) | 8da7e5c0531c3a303646bd1e542c3894 |
| `constructor_A.md` with the new Section 17 (errata) | a2c4622bbee3661213b9f5ba9ad77cfe |
| `blind_statements_A.md` (statements for the blind reconstruction) | a7e5daba0a9d566fd17a64deab86a880 |
| `audit_hostile_A.md` | 32800791017db83f9b22fad9ceb097c9 |
| `blind_reconstruction_A.md` | e5c6a5bbb718e4ba55ebc62ea4ccd50c |

`code_A/` and `code_audit_A/` are evidence only; no statement depends on a computation.

## Verdict (22 December 2026, 00:15 PT): VERIFIED; recorded as PARTIAL
- **Hostile audit A** (23:32–00:13 PT): all statements VALID (Theorems 1–3, Corollaries 4 and 5, Proposition 6); no error in the mathematics; fixes of credit, status and wording only. The auditor found a half-page proof of (a)⟹(b) by commutant lifting (Section 2.2), which also confirms the statement. Recommendation: partial, with the word "characterization" only in the form "abstract characterization" (Section 4). The report was finished before the blind reconstruction was opened.
- **Blind reconstruction A** (level 1: statements only; 23:33–00:15 PT, bc-b29684c5): all statements VALID with complete own proofs. (a)⟹(b) is proved with an explicit function Ψ built from the reproducing kernel; the averaging step is proved by moving points. (a), (b), (c) are equivalent for every Hilbert space H; the constant 1 in Theorem 2 is optimal. No correction of a statement.
- **Recorder** (third reading, 22 December): both reports read in full; the explicit formula for Ψ was tested numerically once more; no further correction.

So (a)⟹(b) has three independent proofs (duality with Wiener–Masani factorization; commutant lifting; explicit kernel), and (a)⟹(c) has two.

## Fixes
All fixes of the hostile audit (its Section 6) are applied: in `constructor_A.md` as errata E1–E7 (Section 17), and on the sheet. No argument changed.

## Known and new
- Known: (b)⟹(a) (product rule; Rydhe 2017). Known in substance: finite Carleson intensity is equivalent to (c) without the quadratic term; for discrete measures, the criterion with functions Θ_j (Treil 1989 with Page 1970, or the operator Nevanlinna–Pick theorem).
- Short consequences of commutant lifting, not found in print: (a)⟹(b), Theorem 2.
- New as far as we can tell: the curvature criterion (c) with operator-valued φ, its explicit solution (Theorem 3), the equivalence with conformal martingales (d); the corollary for the operators D^αΓ_φ, given Rydhe's theorem.
- Not accessible to the auditor (paywall): the full text of Nazarov–Pisier–Treil–Volberg, J. reine angew. Math. 542 (2002). It should be checked there whether the criterion with the functions Θ_j, or (b), is stated.

## Why partial
The conditions ask for an auxiliary function; they are certificates and not tests for a given μ. The source starts from Carleson's condition on μ, and an existence criterion was within reach before the question was asked. In the literature descriptions of this type are called "of an abstract nature" (Rydhe 2017, on the theorem of Nehari and Page).

## Open
A condition on μ itself that can be tested, with constants independent of dim H; already for the Carleson measures of H²(𝔻²). A concrete description of the bounded vectorial Hankel operators.

Recorded on the sheet N010 on 22 December 2026 (partial).

## Update (22 December 2026)
Second target on N010: `../operator-carleson-embedding-2/AUDIT.md` (which tests and which kinds of conditions can and cannot characterize the embedding). The sheet N010 now contains both; the proofs of the theorems of this target are condensed there to their main ideas, the full proofs are in `constructor_A.md` and `blind_reconstruction_A.md` of this folder. Theorems 2 and 3 of the earlier sheet are now complements (1) and (2) of Theorem 1.
