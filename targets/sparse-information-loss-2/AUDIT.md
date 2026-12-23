Curated by Paata Ivanisvili

# AUDIT — target `sparse-information-loss-2` (N028, part 2; 22 December 2026, PT)

**Question.** A. K. Lerner, F. Nazarov, *Intuitive dyadic calculus: the basics*, Expo. Math. 37 (2019), Section 14: how much information is lost if Calderón–Zygmund operators are replaced by sparse operators? Part 1 (`targets/sparse-information-loss/AUDIT.md`) left open: one operator other than the Hilbert transform H on one weight, and H on L^p(w) for p ≠ 2. This part and part 3 (`targets/sparse-information-loss-3/AUDIT.md`) answer both for homogeneous singular integrals with smooth kernels. Part 4 (`targets/sparse-information-loss-4/AUDIT.md`): m-linear operators.

## Verdict (22 December 2026, 09:05 PT): VERIFIED — partial answer

T_1, …, T_M have the kernels Ω_j(x/|x|)|x|^{−n}, Ω_j ∈ C^∞ with mean zero, not all ≡ 0; m_j is the multiplier; N_p(w) = max‖T_j‖_{L^p(w)}. (E): the Ω_j have no common zero. (J): for every ξ some m_j(ξ) ≠ m_j(−ξ); by Janson and Uchiyama this means that 1, T_1, …, T_M characterize H¹. λ_p = 1/(p+2) for p ≥ 2, 1/(3p−2) for p ≤ 2; θ_p = ½max(1, 1/(p−1)).

1. **Upper bounds** (Theorem 1). ‖A_𝒮‖_{L^p(w)} ≤ C[w]^{θ_p}N_p(w); under (E) also ≤ CN_p(w)²; under (E) and (J) ≤ CN_p(w)^{3/2} and ≤ C[w]^{λ_p}N_p(w).
2. **Sharpness** (Theorem 2). If (J) fails, θ_p and the power 2 cannot be lowered; for every family λ_p and the power 3/2 are lower bounds. All 1 < p < ∞, all n.
3. **Consequences** (Corollary 3). For p = 2: H, and all Riesz transforms together, lose exactly [w]^{1/4}; one Riesz transform, n ≥ 2, loses exactly [w]^{1/2}.
4. **The characteristic against the norm** (Theorem 4, p = 2). [w]_{A_2} ≤ CN_2(w)⁴; the power 4 cannot be lowered if the Ω_j have a common zero, for instance for one Riesz transform, n ≥ 2. One cube can have the norm cN_2(w)². *No logarithms* (see below).
5. **One Riesz transform** (Theorem 5). ‖A_𝒮‖_{L^p(w)} ≤ C‖R_1‖²_{L^p(w)}, n ≥ 2, 1 < p < ∞; the power 2 cannot be lowered. *No logarithm* (see below).

N028 stays **partial**; the literature status stays UNCLEAR (no precise statement).

## Files

| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 12e5317187600cdd4a09f6a8d7edd6a6 (audited), 5d267f6445b0c63467c535a9f599671c (now) | since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 0c7360bb5aefa0334529198bd72d9cc5 | hostile audit, with the additions A1–A5 |
| `blind_statements_A.md`, `blind_hints_A.md` | 5de09e9833d86dedd9d0656c278e6651, 1de42f170e6cc478e414d272cda8eba6 | |
| `blind_reconstruction_A.md` | 5d60b3b9a71bc36e280e08b56ee916f5 | level 1; level 2 for the statements 2(b), 4(b), 4(c), 5 |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical tests, not used in any proof.

## Checks

- **Hostile audit A** (05:20–06:27 PT). All statements VALID, no gap. Fixes F1–F3 concern credit and wording. Five additions A1–A5 by the auditor.
- **Blind reconstruction A** (08:03–08:49 PT). Level 1 (statements only): 1(a), 1(b), 1(c), 2(a), 3(b), 3(d), 4(a) and the upper bounds in 3(a), 3(c). Level 2 (with the hint file): 2(b), and with it the sharpness in 3(a), 3(c); 4(b), 4(c); 5. All VALID, with own complete proofs.
- **Third reading** (08:54–09:05 PT) by the recorder, who is the author of the hostile audit and opened the blind report after his verdict was final. The blind proofs were read line by line, in particular Sections 8, 9, 10.2–10.4. No gap.

| Statement | Hostile audit | Blind reconstruction |
|---|---|---|
| Theorem 1 (a), (b), (c) | VALID | VALID (level 1); (a) also without (ND) |
| Theorem 2 (a) | VALID | VALID (level 1) |
| Theorem 2 (b) | VALID | VALID (level 2), another construction: the masses sit at the zeros of the field of the whole dual mass, chosen from the last generation upwards |
| Corollary 3 | VALID | VALID (upper bounds level 1, sharpness level 2) |
| Theorem 4 (a) | VALID | VALID (level 1) |
| Theorem 4 (b), (c) | VALID; **without logarithms: A2** | VALID; **without logarithms: Section 9** (level 2) |
| Theorem 5 | VALID; **without the logarithm: A3** | VALID (10.1–10.3); **without the logarithm: 10.4** (level 2) |

*The stronger forms of Theorems 4(b), (c) and 5 have two independent proofs each.* A2 and A3 (audit) were checked line by line in the second paper audit of `paper/sparse-loss-one-weight`. Section 9 and 10.4 of the blind reconstruction were written without knowledge of A2, A3 and were checked in the third reading. The weights in A2 and in Section 9 are different. A3 and 10.4 use the same main idea (both fields are large on a common set near the cube), found independently; the compactness lemmas are different. So the sheet states these forms without a mark.

**The other additions of the hostile audit.** A4 (a common zero: exponent μ_p and power 2 are lower bounds) is Theorem 2(a) of part 3, verified there. A5 (real-analytic kernels with (J): ‖A_𝒮‖ ≤ CN², without logarithm): one proof, one line-by-line check (audit of part 3); marked on the sheet as checked by one reader. A1 (Banach function spaces): one proof, checked in the paper audits; not on the sheet.

## Fixes

F1–F3 and the points of the blind reconstruction are listed as errata at the end of `constructor_A.md`. They are applied on the sheet.

## Known and new

- **Known:** that one non-degenerate operator forces w ∈ A_p (Stein), with [w]_{A_2} ≤ C‖T‖⁴ (Nieraeth, Proposition 3.4); Theorem 1(b) for one operator without zeros of Ω (contained in Nieraeth, Theorem A); Corollary 3(d) (Janson 1977, Corollary 4); the mixed bound of Lemma 3 (Hytönen and Lacey); the bound of the packing constants by all Riesz transforms, essentially (Fujii).
- **New as far as we can tell:** Theorem 1 (a), (c); Theorem 2; Corollary 3 (a)–(c); Theorem 4 (b), (c); Theorem 5. (The case n = 1, p = 2 of 1(c) and 2(b) is Theorem S of part 1.)
- *Nieraeth, Theorem A* states ‖A_𝒮‖ ≤ C‖T‖² for every non-degenerate T on Banach function spaces. The proof in the arXiv version of 15 September 2025 uses [w]_{A_2} ≤ C‖T‖²_{L²(w)}, which is false for one Riesz transform, n ≥ 2, by Theorem 4(b). The bound itself is true for this operator and X = L^p(w) by Theorem 5. It must not be called false.
- arXiv:2608.22988, listed as related work in `audit_hostile_A.md`, Section 8, was withdrawn by its author on 25 August 2026; it is not cited on the sheet.

## Open

See part 3 for families with common zeros. Also: kernels that are not homogeneous or not smooth, endpoint p = 1, matrix weights.

## Recorded

22 December 2026, 09:05 PT, together with parts 3 and 4: sheet N028 (Theorem 9 and the text after it), index entry `/tmp/coord/yaml/N028.yaml`, `/tmp/coord/log/N028.md`, `/tmp/coord/progress/N028.md`, `catalog/openness/A2_weights.md` (block P103-Q1).
