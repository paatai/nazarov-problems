Curated by Paata Ivanisvili

# AUDIT — target `ad-regular-zbar-kernel-3` (N053; 22 December 2026, Pacific time)

**Dated note, 29 December 2026, 23:08 PT:** the question of problem N053 is answered; the answer is no: see `targets/ad-regular-zbar-4/AUDIT.md`. The results recorded here stay true; the new proof uses Theorems F and G.

Problem N053 (P094-Q1; B. Jaye, F. Nazarov, IMRN 2018, Section 1): is there a one-dimensional AD-regular measure μ in the plane with purely unrectifiable support for which the singular integral T_K with kernel K(z) = z̄/z² is bounded on L²(μ)?
Earlier passes: `targets/ad-regular-zbar-kernel/AUDIT.md` (self-similar and Moran sets), `targets/ad-regular-zbar-kernel-2/AUDIT.md` (conservation law, constant h, Huovinen's set).

## Verdict (13:38 PT): VERIFIED — N053 stays PARTIAL (stronger)

Both reports, `constructor_A.md` and `constructor_A2.md`, have passed a hostile audit and a blind reconstruction with complete proofs. (A provisional record of 12:08 said that the reconstruction of the first report was not finished. It has been replaced by a new one, final 13:31.)

    10|Notation: ν is AD-regular with unbounded support, C = (1/z)∗ν, u = K∗ν − λ (normalized at infinity). ν has *constant densities of all orders* if for some numbers λ, γ_1, γ_2, … and γ(t) = Σγ_m t^m
 ∂̄(t u e^{tC}) + ∂(e^{tC}) = t γ(t) ∂̄(e^{tC})
as formal power series in t whose coefficients are distributions. A *blow-up limit* of μ is a weak limit of s_i^{−1}μ(x_i + s_i·), x_i ∈ supp μ, s_i/diam(supp μ) → 0. In brackets: the names on the sheet.

- **Theorem 1 [F].** μ AD-regular, T_K bounded on L²(μ), μ not uniformly rectifiable: some blow-up limit of μ has constant densities of all orders and is not contained in a line.
- **Theorem 2 [G].** If ν has constant densities of all orders, then γ converges near 0 and is meromorphic in the plane. If γ has a pole, then ν is a multiple of length on a line.
- **Theorem 3 [H].** In Theorem 1 the limit can be chosen with γ entire and uniformly non-flat: for some c > 0, for all x ∈ supp ν, r > 0 and all lines L, some point of supp ν ∩ B(x,r) has distance ≥ cr from L.
- **Corollary 4 [I(a)].** Suppose that for every ε > 0 there is N such that every disc B(x,r), x ∈ E = supp μ, 0 < r ≤ diam E, r < ∞, contains a disc B(y,s), y ∈ E, s ≥ r/N, in which E lies within distance εs of a line. If T_K is bounded on L²(μ), then μ is uniformly rectifiable.
- **Corollary 5 [I(b)].** If ν has constant densities of all orders and one flat limit (any points and scales), or meets a rectifiable curve in positive length, then ν is a multiple of length on a line.
- **Theorem 6 [J].** If ν has constant densities of all orders, then γ is not the zero series. If γ has no pole, then γ is a non-constant entire function of exponential type.
- **Corollary 7.** The limit in Theorem 3 has a non-constant entire γ of exponential type.

## Checks

| Statement | Hostile audit | Blind reconstruction | Level |
|---|---|---|---|
| Theorem 1 | VALID WITH FIXES (F1: one constant; F2: one sentence) (08:57) | VALID, complete, with a different proof (13:31) | 1 |
| Theorem 2, γ is meromorphic | VALID | VALID, complete | 1 |
| Theorem 2, a pole forces a line | VALID | VALID, complete | **2** (hints H2, H3, H5, H6) |
| Theorem 3, Corollaries 4, 5 | VALID | VALID, complete | 1, given Theorems 1 and 2 |
| Theorem 6 | VALID, no fixes (12:03) | VALID, complete, with a different proof (11:55) | 1 |
| Corollary 7 | VALID | not in the statement file; it is Theorem 3 with Theorem 6 (Remark 3 of the reconstruction) | – |

**What the reconstruction of the first report quotes.** The statement file allowed five quotations. Used are only the three standard facts: (i) dyadic cubes with small boundaries on AD-regular sets; (ii) the Azuma–Hoeffding inequality, both for the good circles in the proof that a pole forces a line; (iii) the theorem of David and Semmes that a Carleson condition for the numbers β_1 implies uniform rectifiability, for Theorem 1. The earlier results of this project, (iv) and (v), are not used. So Theorems 1–3 now have a proof that does not depend on the previous pass; `constructor_A.md` uses it (Sections 5.1–5.3 and 5.5 and Theorem D of `ad-regular-zbar-kernel-2/constructor_A.md`).

**How independent the checks are.** For "a pole forces a line" both proofs use the same idea (vanishing moments on circles that may cross the support), because the reconstruction opened the hints; the last step, from e^{NC} entire to a line, is its own. For Theorem 1 and Theorem 6 the two proofs are different. One reader wrote both reconstructions; for the second one he used from his first one only standard facts, the polygons and the quotient formula for γ, none of which depends on Theorem 2. The auditor of the second report had worked on the same open question before (`targets/ad-regular-zbar-kernel-4`, no solution); he is also the recorder. The audit of the first report has another author.

**Third reading (recorder).** The new reconstruction was read before recording. Checked in detail: weak limits and supports in a line (Lemmas 2.1, 2.2, with the value γ_1 = −π²D²/3), the induction at a pole including the cells that meet the given curve, the residue at s = 0, the last step to one line, and Section 4. In Section 5 (Theorem 1) the structure and the main estimates were followed: the identity for the change of the densities, the exponents 1−2^{−l}, the linearization at a line, and the choice of the place. No error found. The table of verdicts of 09:25 (`blind_reconstruction_A.md`) agrees, but contains no proofs and is not counted as a check.

*Remark.* Theorem 6 does not need the statement "a pole forces a line": Corollary 5 is quoted in its proofs only for γ without poles, and there a blow-up at a point of density is enough, because length on a line has a γ with poles.

## Files (md5)

- `constructor_A.md`: audited version `891148217080ec4af2d64287bbd6bf64` (08:36); with the section "Errata after the audit": `1ab772d2fd27ebf19b11c6bc1f0089f1`. The audited text is unchanged.
- `constructor_A2.md`: `80b12307061ac5bb59e4bb3801a6d4e0` (11:48). No errata.
- `audit_hostile_A.md`: `8cfaa92c1323f6283e384bb332243e41` (08:57); `audit_hostile_A2.md`: `5d793155039e640bfd5b1f433d2c7ffb` (12:03).
- `blind_statements_A.md`: `9103d23fd9cf380b72733e53286a5165`; `blind_hints_A.md`: `1e3444b43ba79b9f6805871e3b30bb85`; `blind_statements_A2.md`: `d850211d0cf0a4be4fc15970386cee36`.
- `blind_reconstruction_A_second.md`: `3ea09930345c7e7fc9edba866ad2e1c9` (13:31); `blind_reconstruction_A2.md`: `aa41cef2d0fab654331132fd53c2e9a9` (11:55); `blind_reconstruction_A.md`: `0501a15451c71fd4305b97ec9973c314` (09:25, unfinished).
- Numerical evidence, not used in a proof: `code_A/`, `code_audit_A/`, `code_audit_A2/`, `code_blind_A/`, `code_blind_A2/`, `code_blind_A_second/`.

## Fixes

F1–F6 of the first audit are written out in "Errata after the audit" of `constructor_A.md`. F1 and F2 concern the proof of Lemma 4.5; F3–F6 concern the wording. The sheet uses the corrected wording. The second report needs no fixes. Both reconstructions ask for no correction of the statements; the last sentence of Corollary 4 is to be read with the hypothesis of the corollary.

## Known, and new

- Known: the passage from bounded operators to reflectionless limits by compactness, and that a disc is reflectionless for K, which is the case γ = 0 (Jaye–Nazarov); the permutation method (Melnikov, Verdera); the notion of uniformly non-flat sets (Bishop–Jones, David); analytic capacity of purely unrectifiable sets (Mattila–Melnikov–Verdera, David). Nearest result on K: Jaye–Merchán, Adv. Math. 400 (2022), Theorem 1.5.
- New as far as we can tell: Theorems 1–3 and 6, Corollaries 4, 5, 7. Four separate searches on 22 December 2026 (two audits, two reconstructions) found no theorem on this kernel for general AD-regular sets and nothing like the function γ.

## What stays open

1. **(Q′)** Is there an AD-regular ν with unbounded support, uniformly non-flat, with constant densities of all orders, whose γ is a non-constant entire function (necessarily of exponential type)? If there is none, the answer to N053 is no, and for AD-regular μ boundedness of T_K is equivalent to uniform rectifiability.
2. Which sets are left: AD-regular sets that have, over arbitrarily long ranges of scales, no nearly flat piece at any point and scale, and that are not covered by the first pass.
3. The other kernels of span{z̄/z², z/z̄², 1/z, 1/z̄} on aperiodic Moran sets.

Not recorded as results: Section 7 of `constructor_A.md` (heuristic); Section 5 of `constructor_A2.md` (plans); the complements Z1, Z2 in `audit_hostile_A.md`, Section 6; the sketch for γ(t) = ct in `audit_hostile_A2.md`, Section 6; the remark on rotations in `blind_reconstruction_A2.md`, Section 7.

## Recorded

Sheet N053 (head, previous results, new first part of "Our progress" with Theorems F–H, J and Corollary I, "What remains open", one new reference; 13 pages, 0 overfull, 0 undefined), `catalog/openness/B_riesz.md` (P094-Q1), index entry, log and progress entries. Literature status unchanged: STILL OPEN.
Earlier paper: `paper/ad-regular-zbar-kernel/main.tex`, note of version 2.1 in "What remains open", states the results of the previous pass. It stays correct, but does not contain the present stronger ones. Not changed.
