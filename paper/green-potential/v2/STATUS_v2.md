# Status — paper/green-potential, version 2

- Version 2 of the FINAL version 1.
- Version 1 is not modified:
  - `../main.tex` md5 a4c64725207ee0f67f8387c6a9cbc71e;
  - `../main.pdf` md5 69db8f08bf549512e0018b2c69854ac8, 19 pp.;
  - `../STATUS.md` and the audit files are untouched. The md5s were re-checked at the end.
- New result: Theorem F. It is written from:
  - `targets/green-potential/constructor_B.md`, with the post-audit fix F1 ("for a.e. s" in Lemma 1.3(2); here Lemma 8.4(ii));
  - the constants as re-derived in `audit_hostile_B.md`;
  - the coordinator's conclusion in `AUDIT.md` (2026-12-07 03:49 PT).
- `blind_reconstruction_B.md` uses a different u and is not used in the text.
- Answer after version 2, with the scope of `AUDIT.md`, conditional like Theorem D on the paper's Prop. 7.3:
  - (8.1) is necessary in every class.
  - None of (8.2)–(8.6) is necessary in any of the classes (R1)–(R5). Theorem F gives a pair in (R4), and (R4) is contained in each of the
    other classes.
  - v1's Problem 8.3 (boundedness of H₀) is answered negatively for (R2)–(R5).
  - v1's Problem 8.4 ((8.2), (8.3), (8.5), (8.6)) is answered negatively for (R4).
  - **Open:** both questions for doubling weights, restated as Problem 9.3.
- Novelty: §1.4 says "Theorems C, D, E and F are new as far as we can tell", as in `AUDIT.md`.

## What changed from version 1
Line numbers refer to `v2/main.tex` (1350 lines; v1 has 957) and pages to `v2/main.pdf` (27 pp.; v1 has 19). Everything not listed is
word-for-word v1. The only other change is automatic: the open-questions section is renumbered from §8 to §9, with its statements
8.1–8.4 becoming 9.1–9.3. Sections 1–7 keep their numbers.

| Where | v2 lines (page) | Change |
|---|---|---|
| Preamble | 31–33 | Macros `\cU`, `\tcW`, `\tcV`. |
| Abstract | 49 (p. 1) | "none of the other conditions is, the condition on H₀ for weights that may vanish on sets of positive measure" becomes "none of the other conditions is, even for weights with w^{±1}, v^{±1} ∈ L¹". One new sentence on the perturbed pair. The last sentence asked about H₀ for weights positive a.e.; it now asks about all conditions other than (8.1) for doubling weights. |
| §1.1, tag disclaimer | 97 (p. 2) | The tags (8.1)–(8.6), and NTV's Theorems 8.2 and 8.3, are said to be unrelated to the statements 8.1, 8.2, … of the new Section 8. v1 pointed to its Lemma 8.1, Corollary 8.2 and Problems 8.3, 8.4, which are now Lemma 9.1, Corollary 9.2 and Problem 9.3. |
| §1.3 | 141–147 (p. 3) | One sentence ("For a single pair in the class (R4), the conditions can fail outright"). **Theorem F**. A paragraph on the construction: boundedness rests on Theorem D and [LSSU, L]; pointer to Lemma 8.18. "Theorems C and D" becomes "Theorems C, D and F". |
| §1.3, classes table | 156 (p. 3) | New row: Theorem F, "yes" in (R1)–(R5). |
| §1.3, summary | 161 (p. 3) | Rewritten: (8.1) is necessary for every class; none of (8.2)–(8.6) is necessary in (R1)–(R5); open for doubling weights (Section 9). The Theorem B(ii) / Prop. 4.4 sentence is kept, with the addition that the pair of Theorem F violates (8.2) and (8.3). |
| §1.4, literature | 166 (p. 4) | "Theorems C, D, E and F are new as far as we can tell". One sentence: the pair of Theorem F is obtained from the LSUT-type pair by adding one function, and its boundedness rests on the same characterization. |
| §1.5, organization | 169 (p. 4) | Section 8 proves Theorem F; Section 9 discusses the open questions. |
| Remark 7.6 | 857 (p. 18) | "(compare Problem 8.4)" becomes "; by Theorem F, they can even be infinite". |
| **New §8** "Weights in the class (R4): proof of Theorem F" | 864–1247 (pp. 18–25) | Introduction and notation 866–868. §8.1 the perturbation U, u, w̃, ṽ and Theorem 8.1 (870–902). §8.2 tools, Lemmas 8.2–8.6 (904–985). §8.3 geometry and (R4), Lemmas 8.7–8.8 (987–1019). §8.4 boundedness, Props. 8.9–8.11 (1021–1077). §8.5 H₀: Lemmas 8.12–8.13, Prop. 8.14 (1079–1136). §8.6 Green potentials: Lemmas 8.15–8.16, Prop. 8.17 (1138–1216). §8.7 dips and doubling: Lemma 8.18, the remark after it, the definition of doubling, Cor. 8.19 and one closing sentence (1218–1247). No numbered equations. |
| §9 (v1 §8) "Open questions" | 1249–1299 (pp. 25–26) | New opening paragraph (1251): what Theorems A and F settle. Lines 1253–1292 are unchanged from v1: Lemma 9.1, Cor. 9.2 and the start of the remark after them. In 1293, the end of that remark ("…would need a different mechanism; multi-scale constructions, like the Cantor pair, seem to be needed") is replaced by the mechanism in Theorem F. v1's Problems 8.3 and 8.4 are replaced by Problem 9.3, for doubling weights (1295–1297). The final paragraph is rewritten (1299). It keeps the Theorem B(ii) / Prop. 4.4 reductions and the remark that the weights of Theorem D are not doubling. It drops the Prop. 4.2 sentence on supports in disjoint arcs, which is vacuous for doubling weights. It drops the four-pair splitting idea and "We have not carried this out", which §8 now carries out. It adds the doubling remarks listed below. |
| Acknowledgments, bibliography | 1301–1348 | Unchanged. The required acknowledgment line is still the last line before the bibliography. No new references. |

## New statements and their verification status
"Verified" means the coordinator's conclusion in `AUDIT.md`: constructor B passed the hostile audit and the blind reconstruction,
conditional, like Theorem D, on Prop. 7.3. The constructor_B numbers are in the source column.

| Item | Statement | Source | Status |
|---|---|---|---|
| Theorem F (§1.3) = Theorem 8.1 | w̃ = w + u, ṽ = v + u, with (w, v) the glued pair of Theorem D. (i) 0 < u ≤ κ = 1/100 and ∫u⁻¹ dm ≤ 9·10⁴, so the pair is in (R1)–(R5). (ii) ‖H‖² ≤ (4/π²)(2(𝔑+1)²+3) + 49.6. (iii) ‖H₀‖ ≥ ½c⋆√N for N ≥ 13, so ‖H₀‖ = ∞. (iv) At z_N = Φ(T_N(½+i)), N ≥ 13, the ratios in (8.2), (8.3), (8.5), (8.6) are ≥ 1.2·10⁻¹²N, 9.3·10⁻³N, 3.4·10⁻¹²N, 2.0·10⁻¹⁶N. | §0 | **verified** |
| Lemma 8.2 | Transfer for general weights: Poisson extension, G_ℍ, Green potentials, 𝐊, 𝐌, 𝐍, and the lower bound for H₀ | Lemma 1.1 | verified (part of the proof) |
| Lemmas 8.3–8.6 | Bounded Poisson extensions; local and far bounds, with (ii) "for almost every s" (fix F1); Cayley identity for the far kernel; exact splitting inequality | Lemmas 1.2–1.4, 4.1 | verified |
| Lemmas 8.7–8.8 | Geometry of A_N, B_N and the dips; (R4) | Lemmas 2.1, 3.1 | verified |
| Props. 8.9–8.11 | ‖H‖²_{u,v} ≤ 4.585 (with C_V ≤ 722); ‖H‖²_{w,u} ≤ 45.01; the total bound | Props. 4.2, 4.3, Thm 4.4 | verified |
| Lemmas 8.12–8.13, Prop. 8.14 | 𝒰 on the cones (Ξ_N ≤ 8^N/25 for N ≥ 13); perturbed cone lemma (θ_a, θ_b, θ_d); ‖H₀‖ ≥ θ_aθ_bθ_d c⋆√N ≥ ½c⋆√N | Lemmas 5.1, 5.2, Prop. 5.3 | verified |
| Lemmas 8.15–8.16, Prop. 8.17 | Values at ζ₀ (w̃ ≤ 0.583, ṽ ≤ 0.3284) and G_ℍ(ζ₀,·) ≥ (3/2)η/λ on the cones; product and 𝐊 bounds (c₅, c₆, C_up); c₈₂, c₈₃, c₈₅, c₈₆ | Lemmas 6.1, 6.2, Prop. 6.3 | verified |
| Lemma 8.18 and the remark after it | If H is bounded for (w + u₁, v + u₂) with norm B, the mean of u₂ on the arc I′ next to a smeared atom is ≤ (2π/log 2)²(2ε_N/s_z)B². The remark: if u′ ≥ N²λ_N on Φ(A_N) for infinitely many N, then H is unbounded. This is the S3-type statement; S3 is not named. It also explains why u⁻¹ ∈ L¹ forces dips. | Lemma 7.1, Cor. 7.2 | **beyond the verified list — needs a blind check by the paper audits** (hostile-checked VALID only) |
| Definition of doubling, Cor. 8.19 and the sentence after it | If w + u′ is doubling (arcs with m(J) ≤ ½), then H: L²((w+u′)⁻¹) → L²(v+u′) is unbounded. So no pair obtained by adding one function to both weights of Theorem D is doubling with H bounded. Included with a full proof. | Cor. 7.3 | **beyond the verified list — needs a blind check by the paper audits** (hostile-checked side claim only) |
| §1.3, line 145 | Pointer: "Lemma 8.18 shows that it must be small there" | Lemma 7.1 | beyond the verified list — needs a blind check by the paper audits (with Lemma 8.18) |
| §9, line 1293 | Mechanism of Theorem F: (8.2) and (8.6) fail through the N generations of atoms of the N-th copy; (8.3) and (8.5) fail through a logarithmic integral over the scales from λ_Nε_N to λ_N at one atom | reading of the proof of Prop. 8.17 | beyond the verified list — needs a blind check by the paper audits (descriptive) |
| §9, line 1299 | The first weight of Theorem F is not doubling (Cor. 8.19 with Thm 8.1(ii)). Heuristic obstruction via Lemma 8.18. "A counterexample for doubling weights, if there is one, cannot be obtained from the pair of Theorem D in this way." | Cor. 7.3 | beyond the verified list — needs a blind check by the paper audits |
| Problem 9.3 | Doubling w, v with H bounded: must ‖H₀‖ be finite? Must (8.2), (8.3), (8.5), (8.6) hold? | `AUDIT.md`, "Open" | open question (no claim) |

### Deviations from `constructor_B.md` (rounding and wording only)
1. Theorem 8.1(iv) states the ratio for 𝐌 as ≥ 3.4·10⁻¹²N (constructor: 3.5·10⁻¹²N).
   - With this value it follows from the displayed constants: c₈₅ ≥ 2.0·10⁻¹² and w̃(z_N) ≤ 0.583 give 3.43·10⁻¹².
   - It is weaker than the verified value of 3.51·10⁻¹².
2. Prop. 8.17(ii) displays c₈₃ ≥ 5.46·10⁻³ (constructor: ≥ 5.4·10⁻³; exact value 5.465·10⁻³), so that 9.3·10⁻³ follows from the displayed
   numbers.
3. Notation is renamed to avoid clashes with the paper:
   - constructor δ₁, δ₂, δ₃ become γ₁, γ₂, γ₃;
   - c_d and c_K become c₅ and c₆ = c₅/40;
   - 𝐊, 𝐌, 𝐍 are bold, to avoid a clash with the copy index N.
4. The proof of Lemma 8.4(i) begins "We may assume that both essential suprema are finite". The constructor leaves this trivial case implicit.
5. The optional fix F2 is applied in the paragraph after Theorem 8.1:
   - (ii) rests on Prop. 7.3 and hence on Theorem 6.3;
   - (iii) and (iv) use only Lemma 7.4, inequalities from its proof, and elementary estimates.

## Build
- Three pdflatex passes in `v2/`. The final log has 0 warnings, 0 undefined or multiply defined references, and 0 over- or underfull
  boxes.
- `main.pdf`: 27 pp. pdfinfo gives Author "Curated by Paata Ivanisvili" and empty Creator and Producer. The title is unchanged.
- amsart with `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. The required acknowledgment line is the last line before the
  bibliography. No other company or AI names appear in `main.tex`.
- Auxiliary files (.aux, .log, .out) were removed. `v2/` contains only `main.tex`, `main.pdf` and `STATUS_v2.md`.
- md5:
  - `v2/main.tex` bfa0f930d2ac55669db1fbe68071caaf
  - `v2/main.pdf` bfa569d3a79c32b423d45a05aa0e291c
  - v1 unchanged: `../main.tex` a4c64725207ee0f67f8387c6a9cbc71e, `../main.pdf` 69db8f08bf549512e0018b2c69854ac8,
    `../STATUS.md` e317931967b4c7d8e93d1de4fd20b0cf.
- Numerical cross-check of the new constants and elementary inequalities of §8: a script in /tmp only, not in the repository, with 68
  checks.
  - All pass. Two boundary checks were redone in exact rational arithmetic for N ≤ 400 because of floating-point rounding at large N:
    u_N|𝒟_N| ≤ (c₀³/512)108^{−N}, and the total dip length (2^N−1)·2ℓ_N < (c₀/2)12^{−N}.
  - Values: C_V = 721.99, B²_uv = 4.584, B²_wu = 45.004, Ξ₁₃/8¹³ = 0.01834, θ_aθ_bθ_d = 0.51279, c₅ = 2.2992·10⁻³, C_up = 3.0403·10⁵,
    c₈₂ = 4.017·10⁻¹³, c₈₃ = 5.465·10⁻³.
  - c₈₅ = 2.045·10⁻¹² and c₈₆ = 6.658·10⁻¹⁷, computed with c₆ = c₅/40 as stated in the lemma. The audit's 2.049·10⁻¹² and 6.670·10⁻¹⁷
    use the unrounded factor c_K/c_d ≈ 0.02505.
  - All values are above the displayed bounds.
- Final build: 12:23 UTC.

**Awaiting two independent paper audits of the changes.**

## Audits of version 2
- 2026-12-07 04:31 PT: paper audit 1 (bc-24cd26ab…; blind checks of Lemma 8.18, Cor. 8.19, the §9 remarks; Theorem F vs the verified proof)
  and paper audit 2 (bc-c4f1e310…; independent re-derivation of the core of Theorem 8.1, then line-by-line comparison) launched.
- 2026-12-07 04:55 PT: v2 paper audit 1 finished (`AUDIT_v2_paper_1.md`): **PASS WITH MINOR REVISIONS** — Theorem F, Theorem 8.1 and Lemmas 8.2–8.17
  match constructor_B.md with the fix (l. 961); 81 constant checks pass; both conservative roundings (3.4·10⁻¹², 5.46·10⁻³) are what the printed
  numbers require; the beyond-the-list items (Lemma 8.18, Cor. 8.19, §9 remarks) VALID; clean build, PDF current, metadata fine. Required: R1
  (l. 1299) add a sentence showing that the first weight of Theorem C is not doubling (its second weight sin²(θ/2) is doubling; for J = [δ, 3δ],
  w(2J)/w(J) grows like log(e/δ); text and proof in the report). Optional O1–O3. Paper audit 2 of v2 pending.
- 2026-12-07 05:05 PT: v2 paper audit 2 finished (`AUDIT_v2_paper_2.md`): **PASS WITH MINOR REVISIONS** — Theorem F's proof correct (core re-derived
  independently; every constant incl. the roundings rechecked; cone bounds confirmed numerically at N = 13); Lemma 8.18, Cor. 8.19 and the new
  §1/§9 passages valid; diff against v1 clean; build and metadata exact. Required R1 = audit 1's R1 (first weight of Theorem C not doubling).
- 2026-12-07 05:05 PT: **R1 applied by the coordinator** (both audits' required change, with audit 2's proof text, after "The weights of Theorem D vanish on
  intervals, so they are not doubling." at l. 1299: for J = [δ, 3δ], ∫_{2J}w ≥ ¼m(δ) and ∫_J w ≤ 7m(δ)³, so the doubling ratio is ≥ (1/28)log(e/δ));
  optional items not applied. Clean three-pass build (no warnings, undefined references or boxes), 27 pp., metadata unchanged.
  main.tex md5 526c642538e4934b8cb488f3ba6422d6, main.pdf md5 518846a0925decd05078b2e4bde9fc1d. Round-1 confirmations requested from both v2 auditors.
- 2026-12-07 05:08 PT: v2 paper audit 2 re-review (round 1, v2/main.tex md5 526c6425…): **PASS** — the inserted text matches its suggested proof word for word
  (plus the closing clause) and is correct in context (m(·) is the l. 446 function, dm arc measure); the only change against the audited version is
  l. 1299; clean three-pass build (27 pp.), PDF current, metadata unchanged. v2 paper audit 1 confirmation pending.

