# Status — paper/green-potential, version 2

- Version 2 of the FINAL version 1. Version 1 is not modified: `../main.tex` md5 a4c64725207ee0f67f8387c6a9cbc71e, `../main.pdf`
  md5 69db8f08bf549512e0018b2c69854ac8 (19 pp.), `../STATUS.md` and the audit files untouched (md5s re-checked at the end).
- New result: Theorem F. It is written from:
  - `targets/green-potential/constructor_B.md`, including the post-audit fix F1: Lemma 1.3(2) says "for a.e. s"; this is Lemma 8.4(ii) here;
  - `audit_hostile_B.md`, for the verified constants;
  - the coordinator's conclusion in `AUDIT.md` (2026-12-07 03:49 PT).
- `blind_reconstruction_B.md` (a different u) is not used in the text.
- Answer after version 2, with the scope of `AUDIT.md`:
  - (8.1) is necessary in every class.
  - None of (8.2)–(8.6) is necessary in any of the classes (R1)–(R5). Theorem F gives one pair in (R4), and (R4) is contained in each of
    the other classes.
  - This settles v1's Problem 8.3 negatively for weights positive a.e. and for (R3), (R4), (R5), and v1's Problem 8.4 negatively.
  - Like Theorem D, this is conditional on the paper's Prop. 7.3.
  - **Open:** doubling weights, both questions (new Problem 9.3).
  - The abstract, §1.3 and §9 all say this.
- Novelty: Theorems C, D, E and F are "new as far as we can tell" (§1.4), as in `AUDIT.md`.

## What changed from version 1
Line numbers refer to `v2/main.tex` (1350 lines; v1 has 957) and pages to `v2/main.pdf` (27 pp.). Everything not listed is unchanged
from v1, apart from the automatic renumbering of the open-questions section from §8 to §9. Sections 1–7 keep their numbers.

| Where | v2 lines (page) | Change |
|---|---|---|
| Preamble | 31–33 | Macros `\cU`, `\tcW`, `\tcV`. |
| Abstract | 49 (p. 1) | "none of the other conditions is, the condition on H₀ for weights that may vanish…" becomes "…none of the other conditions is, even for weights with w^{±1}, v^{±1} ∈ L¹". One new sentence on the perturbed pair. The last sentence now says the doubling case is open. |
| §1.1, tag disclaimer | 97 (p. 2) | The tags (8.1)–(8.6), and NTV's Theorems 8.2 and 8.3, are now said to be unrelated to the statements 8.1, 8.2, … of the new Section 8. v1 pointed instead to Lemma 8.1, Corollary 8.2 and Problems 8.3, 8.4, which are now 9.1–9.3. |
| §1.3 | 141–147 (p. 3) | One sentence ("For a single pair in the class (R4), the conditions can fail outright"); **Theorem F**; a paragraph describing the construction (rests on Theorem D and [LSSU, L]; Lemma 8.18). "Theorems C and D" becomes "Theorems C, D and F". |
| §1.3, classes table | 156 (p. 3) | New row: Theorem F, "yes" in (R1)–(R5). |
| §1.3, summary | 161 (p. 3) | Rewritten: (8.1) is necessary in every class; none of (8.2)–(8.6) is necessary in (R1)–(R5); open for doubling weights (Section 9). The Theorem B(ii) / Prop. 4.4 sentence is kept, with the addition that the pair of Theorem F violates (8.2) and (8.3). |
| §1.4, literature | 166 (p. 4) | "Theorems C, D, E and F are new as far as we can tell". One sentence: the pair of Theorem F comes from the LSUT-type pair by adding one function, and its boundedness rests on the same characterization. |
| §1.5, organization | 169 (p. 4) | Section 8 proves Theorem F; Section 9 discusses the open questions. |
| Remark 7.6 | 857 (p. 18) | "(compare Problem 8.4)" becomes "; by Theorem F, they can even be infinite". |
| **New §8** "Weights in the class (R4): proof of Theorem F" | 864–1247 (pp. 18–25) | Introduction and notation 866–868. Subsections: §8.1 perturbation U, u, w̃, ṽ and Theorem 8.1 (870–902); §8.2 tools, Lemmas 8.2–8.6 (904–985); §8.3 geometry and (R4), Lemmas 8.7–8.8 (987–1019); §8.4 boundedness, Props. 8.9–8.11 (1021–1077); §8.5 H₀, Lemmas 8.12–8.13 and Prop. 8.14 (1079–1136); §8.6 Green potentials, Lemmas 8.15–8.16 and Prop. 8.17 (1138–1216); §8.7 dips and doubling, Lemma 8.18, the remark after it, the doubling definition and Cor. 8.19 (1218–1247). No numbered equations. |
| §9 (v1 §8) "Open questions" | 1249–1299 (pp. 25–26) | New opening paragraph (1251): what Theorems A and F settle. Lemma 9.1 and Cor. 9.2 (v1's Lemma 8.1 and Cor. 8.2) are unchanged (1253–1286). The last sentence of the remark after them is replaced by a description of the mechanism in Theorem F (1293). v1's Problems 8.3 and 8.4 become Problem 9.3, for doubling weights (1295–1297). The final paragraph is rewritten (1299): the Theorem B(ii) / Prop. 4.4 reductions are kept; the Prop. 4.2 sentence is dropped, because doubling weights have full support; the four-pair splitting idea and "We have not carried this out" are removed, since §8 carries it out; doubling remarks are added. |
| Acknowledgments, bibliography | 1301–1348 | Unchanged. The acknowledgment line is still the last line before the bibliography. No new references. |

## New statements and their verification status
"Verified" means the coordinator's conclusion in `AUDIT.md`: constructor B passed the hostile audit and the blind reconstruction,
conditional, like Theorem D, on Prop. 7.3.

| Item | Statement | Source | Status |
|---|---|---|---|
| Theorem F (§1.3) = Theorem 8.1 | w̃ = w + u, ṽ = v + u, with (w, v) the glued pair of Theorem D. (i) 0 < u ≤ κ = 1/100, ∫u⁻¹ dm ≤ 9·10⁴, so the pair is in (R1)–(R5). (ii) ‖H‖² ≤ (4/π²)(2(𝔑+1)²+3) + 49.6. (iii) ‖H₀‖ ≥ ½c⋆√N for N ≥ 13, so ‖H₀‖ = ∞. (iv) At z_N = Φ(T_N(½+i)), N ≥ 13, the ratios in (8.2), (8.3), (8.5), (8.6) are ≥ 1.2·10⁻¹²N, 9.3·10⁻³N, 3.4·10⁻¹²N, 2.0·10⁻¹⁶N. | constructor B §0 | **verified** |
| Lemma 8.2 | Transfer for general weights: Poisson extension, Green function G_ℍ, Green potentials, K, M, N, and the H₀ lower bound | Lemma 1.1 | verified (part of the proof) |
| Lemmas 8.3–8.6 | Bounded Poisson extensions; local and far bounds, with (ii) "for almost every s" (fix F1); Cayley identity for the far kernel; the exact splitting inequality | Lemmas 1.2–1.4, 4.1 | verified |
| Lemmas 8.7–8.8 | Geometry of A_N, B_N and the dips; (R4) | Lemmas 2.1, 3.1 | verified |
| Props. 8.9–8.11 | ‖H‖²_{u,v} ≤ 4.585 (C_V ≤ 722), ‖H‖²_{w,u} ≤ 45.01, total bound | Props. 4.2, 4.3, Thm 4.4 | verified |
| Lemmas 8.12–8.13, Prop. 8.14 | 𝒰 on the cones (Ξ_N ≤ 8^N/25 for N ≥ 13); perturbed cone lemma (θ_a, θ_b, θ_d); ‖H₀‖ ≥ θ_aθ_bθ_d c⋆√N ≥ ½c⋆√N | Lemmas 5.1, 5.2, Prop. 5.3 | verified |
| Lemmas 8.15–8.16, Prop. 8.17 | Values at ζ₀ (≤ 0.583, ≤ 0.3284), G_ℍ(ζ₀,·) ≥ (3/2)η/λ; product, 𝐊 and upper bounds (c₅, c₆, C_up); c₈₂, c₈₃, c₈₅, c₈₆ | Lemmas 6.1, 6.2, Prop. 6.3 | verified |
| Lemma 8.18 and the remark after it | If H is bounded for (w + u₁, v + u₂) with norm B, the mean of u₂ on the arc I′ next to a smeared atom is ≤ (2π/log 2)²(2ε_N/s_z)B². Remark: a perturbation u′ ≥ N²λ_N on Φ(A_N) for infinitely many N gives H unbounded (the S3-type statement; S3 itself is not named). Also explains why u⁻¹ ∈ L¹ forces dips. | Lemma 7.1, Cor. 7.2 | **beyond the verified list — needs a blind check by the paper audits** (hostile-checked VALID only) |
| Doubling definition and Cor. 8.19, with the sentence after it | If w + u′ is doubling (arcs with m(J) ≤ ½), then H: L²((w+u′)⁻¹) → L²(v+u′) is unbounded; so no perturbation of this kind gives doubling weights. Included with a full proof. | Cor. 7.3 | **beyond the verified list — needs a blind check by the paper audits** (hostile-checked side claim only) |
| §1.3, sentence "Lemma 8.18 shows that it must be small there" | Pointer to Lemma 8.18 | — | beyond the verified list — needs a blind check by the paper audits (with Lemma 8.18) |
| §9, line 1293 | Mechanism of Theorem F: (8.2) and (8.6) fail through the N generations of atoms of the N-th copy; (8.3) and (8.5) fail through a logarithmic integral over the scales λ_Nε_N … λ_N at one atom | reading of Prop. 8.17's proof (also stated after that proof) | beyond the verified list — needs a blind check by the paper audits (descriptive) |
| §9, line 1299 | The first weight of Theorem F is not doubling (Cor. 8.19 with Thm 8.1(ii)). Heuristic obstruction: the added function must be small next to the smeared atoms, while doubling weights have comparable mass on adjacent arcs. "A counterexample for doubling weights cannot be obtained from the pair of Theorem D in this way." | Cor. 8.19 | beyond the verified list — needs a blind check by the paper audits |
| Problem 9.3 | Doubling w, v with H bounded: must ‖H₀‖ < ∞? must (8.2), (8.3), (8.5), (8.6) hold? | `AUDIT.md` "Open" | open question (no claim) |

### Deviations from `constructor_B.md` in displayed constants (rounding and wording only)
1. Theorem 8.1(iv): the ratio for M is stated as ≥ 3.4·10⁻¹²N (constructor: 3.5·10⁻¹²N). This makes it follow from the displayed rounded
   constants: c₈₅ ≥ 2.0·10⁻¹² and w̃(z_N) ≤ 0.583 give 3.43·10⁻¹². It is weaker than the verified value, 2.049·10⁻¹²/0.58296 = 3.51·10⁻¹².
2. Prop. 8.17(ii): c₈₃ is displayed as ≥ 5.46·10⁻³ (constructor: ≥ 5.4·10⁻³; exact value 5.465·10⁻³), so that 9.3·10⁻³ follows from the
   displayed numbers.
3. Notation clashes with the paper are avoided:
   - constructor δ₁, δ₂, δ₃ become γ₁, γ₂, γ₃;
   - c_d and c_K become c₅ and c₆ = c₅/40;
   - 𝐊, 𝐌, 𝐍 are bold, so as not to clash with the copy index N.
4. Lemma 8.4(i) starts with "we may assume that both essential suprema are finite" (constructor: "the right side is finite").
5. Fix F2 (optional) is applied in the paragraph after Theorem 8.1. It says which inputs are conditional: (ii) rests on Prop. 7.3 and Thm 6.3,
   while (iii) and (iv) use only Lemma 7.4, its proof and elementary estimates.

## Build
- Three pdflatex passes in `v2/`. The final log has 0 warnings, 0 undefined or multiply defined references, and 0 over- or underfull
  boxes.
- `main.pdf`: 27 pp. pdfinfo gives Author "Curated by Paata Ivanisvili" and empty Creator and Producer. The title is unchanged.
- amsart with `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. The acknowledgment "This work was done with an AI assistant Bot and an AI assistant
  agents." is the last line before the bibliography. No other company or AI names appear.
- Auxiliary files (.aux, .log, .out) were removed. `v2/` contains only `main.tex`, `main.pdf` and `STATUS_v2.md`.
- md5:
  - `v2/main.tex` bfa0f930d2ac55669db1fbe68071caaf
  - `v2/main.pdf` bfa569d3a79c32b423d45a05aa0e291c
  - v1 unchanged: `../main.tex` a4c64725207ee0f67f8387c6a9cbc71e, `../main.pdf` 69db8f08bf549512e0018b2c69854ac8,
    `../STATUS.md` e317931967b4c7d8e93d1de4fd20b0cf.
- Numerical cross-check of all new constants and elementary inequalities of §8: a script in /tmp only, not in the repository, with 70
  checks.
  - All pass. Two boundary checks, u_N|𝒟_N| ≤ (c₀³/512)108^{−N} and the total dip length < (c₀/2)12^{−N}, were redone in exact rational
    arithmetic because of floating-point rounding at large N.
  - The computed values agree with `audit_hostile_B.md`: C_V = 721.99, B²_uv = 4.584, B²_wu = 45.004, Ξ₁₃/8¹³ = 0.018337, θ-product
    0.512785, c₅ = 2.2992·10⁻³, C_up = 3.0403·10⁵, c₈₂ = 4.017·10⁻¹³, c₈₃ = 5.465·10⁻³, c₈₅ = 2.045·10⁻¹², c₈₆ = 6.658·10⁻¹⁷.
  - The last two differ from the audit's 2.049·10⁻¹² and 6.670·10⁻¹⁷ in the third digit; both are above the displayed bounds.
- Timeline (UTC): started 11:59; first clean build 12:19; final build 12:23.

**Awaiting two independent paper audits of the changes.**
