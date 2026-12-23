Curated by Paata Ivanisvili

# AUDIT — target `sparse-information-loss-3` (N028, part 3; 22 December 2026, PT)

**Question.** A. K. Lerner, F. Nazarov, *Intuitive dyadic calculus: the basics*, Expo. Math. 37 (2019), Section 14 (see `targets/sparse-information-loss/AUDIT.md`). Here: which power of the characteristic, and which power of the norm, does a finite family of homogeneous singular integrals lose against sparse operators on one weight? This part completes part 2 (`targets/sparse-information-loss-2/AUDIT.md`).

## Verdict (22 December 2026, 09:05 PT): VERIFIED — partial answer

Notation as in part 2; Z is the set of the common zeros of the Ω_j on the sphere, |Z| its surface measure, μ_p = 1/(p+1) for p ≥ 2 and 1/(2p−1) for p ≤ 2; λ_p < μ_p < θ_p. For p = 2: 1/4, 1/3, 1/2.

1. **Every family** (Theorem 1). ‖A_𝒮‖_{L^p(w)} ≤ C[w]^{θ_p}N_p(w), also for kernels that vanish on a half-sphere. The exponent θ_p is sharp if and only if (J) fails.
2. **Common zeros** (Theorem 2). If Z ≠ ∅, no exponent below μ_p and no power of N_p(w) below 2 is possible. If (J) holds and |Z| = 0, then ‖A_𝒮‖ ≤ C[w]^{μ_p}N_p(w).
3. **The power of [w]** (Corollary 3). For |Z| = 0, in particular for real-analytic kernels, the exact exponent is θ_p if (J) fails, λ_p if (J) holds and Z = ∅, μ_p if (J) holds and Z ≠ ∅.
4. **The power of the norm** (Theorem 4). If (J) holds and |Z| = 0, or if n = 2 and the Ω_j are real-analytic: ‖M‖_{L^p(w)} ≤ CN_p(w)² and ‖A_𝒮‖_{L^p(w)} ≤ CN_p(w)² log(e+N_p(w)).
5. **|Z| > 0** (Proposition 5). Larger exponents occur: for every n ≥ 3 there is a family with (J) for which at least [w]^{(n−1)/(2n−1)} is lost (p = 2), and the power of the norm is at least n.

N028 stays **partial**; the literature status stays UNCLEAR.

## Files

| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 268f051afd9d04e3d3f6b3cb46162950 (audited), d8055e1848c0de2d1432773802cf1253 (now) | since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 3f74d2ede725b6eb58a13c50f507e294 | hostile audit; also the second check of A4, A5 of part 2, and two additions B1, B2 |
| `blind_statements_A.md`, `blind_hints_A.md` | 816e5abcf51b808fb5d32ab8c7c9aa4d, e2cd1b03803805b969897c32b3c71267 | the hint file was not opened by the blind reconstruction |
| `blind_reconstruction_A.md` | 1b9eb1ebfdca91a3b4eec8d61c6e6c60 | level 1 |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical tests, not used in any proof.

## Checks

- **Hostile audit A** (06:32–07:00 PT). All statements VALID; no gap, no required fix.
- **Blind reconstruction A** (level 1, 06:32–08:03 PT). All statements VALID with own proofs, except one case of Theorem 4 (next table).
- **Third reading** (08:54–09:05 PT) by the recorder (author of the hostile audits of parts 2 and 4). Audit and blind report read line by line; no gap. The lemmas of part 2 on which the constructor's proofs rest are verified.

| Statement | Hostile audit | Blind reconstruction |
|---|---|---|
| Theorem 1 | VALID | VALID |
| Theorem 2 (a) (lower bounds) | VALID; a second proof is A4 of the audit of part 2 | VALID, own weight |
| Theorem 2 (b) (upper bound μ_p) | VALID | VALID, another summation: the cubes with a large product of averages are packed with the weight ⟨w⟩⟨σ⟩^{p−1} |
| Corollary 3 with the examples | VALID | VALID |
| Theorem 4, (J) and \|Z\| = 0 | VALID | VALID |
| Theorem 4, n = 2, real-analytic, Z = ∅ | VALID | VALID (from part 2) |
| Theorem 4, n = 2, real-analytic, (J) fails, Z ≠ ∅ | VALID | VALID if for every z ∈ Z some m_j has m_j(z^⊥) ≠ m_j(−z^⊥) or m_j′(z^⊥) ≠ 0 or m_j′(−z^⊥) ≠ 0, for example for every Riesz transform. **Exceptional families** (this fails for some z, then ±z ∈ Z; example Ω = cos 2φ − cos 4φ): only the lower bound 2 was reconstructed. **There the upper bound has been checked by the hostile audit only** |
| Proposition 5 | VALID | VALID |

*On the sheet* the exceptional families are marked "checked by one independent reader only". *Update (22 December 2026, 23:18 PT):* a second reader has checked this proof since then, in the text of `paper/sparse-loss-one-weight` (Theorem 6, Section 12.4; `CHECK_new_sections.md`, reader 2): complete and correct, up to one missing half-sentence, which has been added. There is still no second proof. The mark on the sheet now says this.

**Additions of the hostile audit.** B1 (when does N_p(w) < ∞ imply w ∈ A_p, with a power of the norm) and B2 ([w]_{A_p} ≤ CN^p if Z = ∅, ≤ CN^{2p} if |Z| = 0, sharp if Z ≠ ∅, all p): one proof each, checked line by line in the third reading (09:00 PT): VALID. For p = 2, B2 is Theorem 4 of part 2, verified. Only the case p = 2 is on the sheet.

## Fixes

None required. Six remarks are listed as errata at the end of `constructor_A.md`.

## Known and new

- **Known:** condition (J) (Janson, Uchiyama); that Uchiyama's theorem implies theorems of F. and M. Riesz type (Brummelhuis 1989); the domination of sparse operators by maximal functions up to a logarithm is standard (compare Lerner and Moen, arXiv:1212.0571).
- **New as far as we can tell:** all theorems, apart from the parts that are in part 2.

## Open

- The exponent of [w], and the power of the norm, if (J) holds and |Z| > 0.
- The power of the norm if (J) fails and Z ≠ ∅: for n ≥ 3 (except for one Riesz transform) and for kernels in the plane that are not real-analytic.
- The logarithm in item 4. (For one Riesz transform it is not needed: part 2. For real-analytic kernels with (J) it is not needed by A5 of the audit of part 2; one proof, one check.)
- Kernels that are not homogeneous or not smooth; the endpoint p = 1; matrix weights.

## Recorded

22 December 2026, 09:05 PT, together with parts 2 and 4: sheet N028 (Theorem 9 and the text after it), index entry `/tmp/coord/yaml/N028.yaml`, `/tmp/coord/log/N028.md`, `/tmp/coord/progress/N028.md`, `catalog/openness/A2_weights.md` (block P103-Q1). The wording for `paper/sparse-loss-one-weight` is in `/tmp/coord/N028_note_for_paper_sparse-loss-one-weight.md`.
