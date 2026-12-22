Curated by Paata Ivanisvili

# AUDIT — target `ad-regular-zbar-kernel-3` (N053; 22 December 2026, Pacific time)

Problem N053 (P094-Q1; B. Jaye, F. Nazarov, IMRN 2018, Section 1): is there a one-dimensional AD-regular measure μ in the plane with purely unrectifiable support for which the singular integral T_K with kernel K(z) = z̄/z² is bounded on L²(μ)?
Earlier passes: `targets/ad-regular-zbar-kernel/AUDIT.md`, `targets/ad-regular-zbar-kernel-2/AUDIT.md`.

## Status at 12:08 PT

| Part | Hostile audit | Blind reconstruction | Status |
|---|---|---|---|
| Second report, Theorem 6 (`constructor_A2.md`) | VALID, no fixes (12:03) | VALID, complete, level 1, with a different proof (11:55) | **both checks passed** |
| First report, Theorems 1–3, Corollaries 4, 5 (`constructor_A.md`) | VALID (Theorem 1 with two small repairs, F1, F2) (08:57) | **NOT FINISHED**: the file of 09:25 has a table with the verdict VALID for every statement, but no proofs | **not yet verified** by the standard of this collection |
| Corollary 7 (Theorem 3 + Theorem 6) | VALID | one line from Theorem 6, but it rests on Theorem 3 | as Theorem 3 |

**N053 stays PARTIAL. Nothing of this target is on the sheet or in the index yet.** The earlier results on the sheet are not affected.

*What exists of the missing reconstruction.* Draft sections written until 09:36 contain, by their headings, a proof of Theorem 1 and of the meromorphy of γ. Missing are "a pole forces a line" (second half of Theorem 2), Theorem 3 and Corollaries 4, 5. Nobody has checked the drafts.

## Statements

ν is AD-regular with unbounded support, C = (1/z)∗ν, u = K∗ν − λ (normalized at infinity). ν has *constant densities of all orders* if for some numbers λ, γ_1, γ_2, … and γ(t) = Σγ_m t^m
 ∂̄(t u e^{tC}) + ∂(e^{tC}) = t γ(t) ∂̄(e^{tC})
as formal power series in t whose coefficients are distributions. A *blow-up limit* of μ is a weak limit of s_i^{−1}μ(x_i + s_i·), x_i ∈ supp μ, s_i/diam(supp μ) → 0.

- **Theorem 1.** μ AD-regular, T_K bounded on L²(μ), μ not uniformly rectifiable: some blow-up limit of μ has constant densities of all orders and is not contained in a line.
- **Theorem 2.** If ν has constant densities of all orders, then γ converges near 0 and is meromorphic in the plane. If γ has a pole, then ν is a multiple of length on a line.
- **Theorem 3.** In Theorem 1 the limit can be chosen with γ entire and uniformly non-flat: for some c > 0, for all x ∈ supp ν, r > 0 and all lines L, some point of supp ν ∩ B(x,r) has distance ≥ cr from L.
- **Corollary 4.** T_K bounded on L²(μ) implies that μ is uniformly rectifiable if every disc centred on supp μ contains, at a comparable scale, a disc centred on supp μ in which supp μ is nearly flat (exact form: `constructor_A.md`).
- **Corollary 5.** If ν has constant densities of all orders and one flat limit, or meets a rectifiable curve in positive length, then ν is a multiple of length on a line.
- **Theorem 6.** If ν has constant densities of all orders, then γ is not the zero series. If γ has no pole, then γ is a non-constant entire function of exponential type.
- **Corollary 7.** The limit in Theorem 3 has a non-constant entire γ of exponential type.

## Remarks on the checks of Theorem 6

1. *Two proofs.* The author shows that all moments ∫C^i g^j dC over closed curves vanish (g a primitive of −u−z̄C') and follows branches of C^{−1}. The reconstruction shows that, away from a disc, the image under C of |u|²dA has ∂∂̄-derivative equal to the image of dA; so |u| ≤ b|C'| near the support, z̄+u/C' extends across the support, and the support would lie on smooth arcs.
2. *Theorem 6 does not depend on the unfinished part (remark of the recorder).* Both proofs quote Corollary 5, but only for a γ without poles, to see that supp ν is purely unrectifiable. This needs less: if a rectifiable curve met supp ν in positive length, a blow-up at a point of density would be length on a line with the same γ, and that γ has poles. So the hard half of Theorem 2 is not used. What is used from the first report is that weak limits of the rescaled measures keep the law with the same γ (audited, and allowed as a quotation in the reconstruction), the bound for u, and the formula for a line.
3. Corollary 7 was not in the statement file. The reconstruction notes it as a consequence (its Remark 3).
4. *Independence.* The auditor of the second report had worked on the same open question before (`targets/ad-regular-zbar-kernel-4`, no solution), and is also the recorder. The reconstructor saw only the two statement files.

## Files (md5)

- `constructor_A.md`: `891148217080ec4af2d64287bbd6bf64` (frozen 08:36). The errata F1–F6 of its audit are **not** appended yet.
- `constructor_A2.md`: `80b12307061ac5bb59e4bb3801a6d4e0` (frozen 11:48).
- `audit_hostile_A.md`: `8cfaa92c1323f6283e384bb332243e41`; code `code_audit_A/`.
- `audit_hostile_A2.md`: `5d793155039e640bfd5b1f433d2c7ffb`; code `code_audit_A2/`.
- `blind_statements_A.md`: `9103d23fd9cf380b72733e53286a5165`; `blind_hints_A.md`: `1e3444b43ba79b9f6805871e3b30bb85`; `blind_statements_A2.md`: `d850211d0cf0a4be4fc15970386cee36`.
- `blind_reconstruction_A.md`: `0501a15451c71fd4305b97ec9973c314` (unfinished).
- `blind_reconstruction_A2.md`: `aa41cef2d0fab654331132fd53c2e9a9` (11:55); code `code_blind_A2/`.

## Known, and new

Known: the passage from bounded operators to reflectionless limits by compactness (Jaye–Nazarov); the permutation method (Melnikov, Verdera); analytic capacity of purely unrectifiable sets (Mattila–Melnikov–Verdera, David); that a disc is reflectionless for K (Jaye–Nazarov), which is the case γ = 0. New as far as we can tell: all statements above. Three separate searches on 22 December 2026 found nothing on this kernel for general AD-regular sets.

## What stays open

1. The second check of the first report.
2. **(Q′)** Is there an AD-regular ν with unbounded support, uniformly non-flat, with constant densities of all orders, whose γ is a non-constant entire function (necessarily of exponential type)? If there is none, and if the first report is confirmed, the answer to N053 is no, and boundedness of T_K on an AD-regular μ is equivalent to uniform rectifiability.

Not claimed anywhere: Section 5 of `constructor_A2.md` (plans); the sketch for γ(t) = ct in `audit_hostile_A2.md`, Section 6; the complements Z1, Z2 in `audit_hostile_A.md`, Section 6.
