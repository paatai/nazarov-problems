Curated by Paata Ivanisvili

# STATUS: target `abn-exponent-4` (problem N131)

State: 30 December 2026, 16:43 PT (parts U, P, Q, F added; the parts S, N, L were added at 16:24 PT, the parts E, B, R, O, D at 14:39 PT). **Verified** (hostile audit and blind reconstruction for every part below; record: `AUDIT.md`). N131 stays **partial**: κ* = π is proved for the classes of pairs below, not for all pairs of sets of finite measure. **Continued in `targets/abn-exponent-5`** (30 December 2026, 20:10 PT): unions of far sets, removal lemmas for measurable sets, and an implication on question (B); **and in `targets/abn-exponent-6`** (30 December 2026, 23:00 PT): pairs whose hulls are at most 1.2 times as long as their measures, pairs that are nearly intervals, class (h) without the conditions on the gaps (a simpler statement than in part R), and the structure of a counterexample for finite unions.

| Part | Text | Content | Letter on the sheet |
|---|---|---|---|
| E | `E_two_intervals/constructor_A.md` | **two intervals, any lengths and distance, against every set: exponent π** (computer-assisted); gaps comparable to the lengths; tools | (a), (d), (f) |
| E | `E_two_intervals/near_intervals.md` | sets with any number of components that nearly fill one or two intervals; uniformity in the number of components | (e), reductions (i) |
| E | `E_two_intervals/many_intervals.md` | N components of different lengths; clusters | (d), (g) |
| B | `B_many_intervals/constructor_B.md` | exponent κ(b,h) for lengths ≤ b and gaps ≥ h, best possible; equal gaps; every component at least a quarter of the total length | (b), (c), gaps (i) |
| R | `R_reflection/limit_theorem.md`, `weighted_reflection.md` | reflection theorem; one long component | (h) |
| O | `O_one_set/one_set.md` | reduction of the question on two sets to a question on one set (its hypothesis is not proved) | reductions (ii) |
| D | `D_bound/BOUND_FINAL_D.md` | bounds for short components that do not depend on the other set | gaps (ii) |
| S | `S_supremum/SUP_ARGUMENT_FINAL_A.md` | argument with the supremum over all pairs: in the tests for one set the bound ½ times the measure may be used for every cluster, as if the answer were known; an implication, **its hypothesis is not proved** | Section "Tools for the general finite case" |
| S | `S_supremum/CLOSING_GAPS_FINAL_A.md` | closing gaps increases the Martin function; reflection with filling | same section |
| N | `N_noise/NOISE_FINAL_D.md` | bounds for short pieces that do not depend on their number | same section, dust (i) |
| N | `N_noise/DEFECT_FINAL_D.md` | better bounds of part D for partners with small defect (close to an interval) | same section, partners with small defect |
| L | `L_local_noise/LOCAL_NOISE_E.md` | clusters in any number: only the distance of each cluster to the nearest longer one counts | same section, dust (ii), (iii) |
| P | `P_point_reflection/POINT_REFLECTION_v2.md` | reflections to one point, with a weight that may depend on this point; one long component with an arbitrary part near to it | same section, reflection to one point |
| Q | `Q_blocks/BLOCKS_v2.md` | at such a point any union of components of the second set acts like one interval of the same measure | same section, blocks |
| F | `F_far_contents/FAR_CONTENTS_v2.md` | far groups of components: only the gaps next to the group count, not its hull and its inner structure; depends on both sets | same section, far groups |
| U | `U_uniformity/uniformity_v2.md` | **question (B), all measurable sets.** Without hypothesis: localization for all pairs; any number of separated pieces against N intervals; porous sets. **Only if the answer to (A) is yes (hypothesis (FC), not proved):** dust of small measure; isolated pieces of any measure in both sets; pairs with one good scale | Section "Uniformity" |

**The parts are independent folders.** Each one contains the corrected text, `audited/` (the text that the readers had), the statements for the blind reader, the reports and the programs. A new part needs one more folder, one more row in this table and in `AUDIT.md`, and one more line in Sections 3.1 and 3.3 of the sheet. The parts S, N, L, P, Q, F are on the sheet in one block, the section "Tools for the general finite case"; in the source it stands between the comment lines BEGIN MODULE N131-FINITE-TOOLS and END MODULE N131-FINITE-TOOLS, and it contains its own table of sources and checks, so that it can be replaced as a whole. In the same way part U is the block between BEGIN MODULE N131-UNIFORMITY and END MODULE N131-UNIFORMITY. In the parts U, P, Q, F the corrected text is called version 2 (`..._v2.md`).

**Order of reading.** `E_two_intervals/constructor_A.md`, Sections 0 to 3 (notation, balance), then any other part. A shorter proof of the theorem on two intervals is in `E_two_intervals/blind_reconstruction_E1.md`, parts C1 to C6. For the tools: `D_bound`, then `N_noise/NOISE_FINAL_D.md`, then `S_supremum/SUP_ARGUMENT_FINAL_A.md`; `R_reflection`, then `P_point_reflection`, then `Q_blocks`. Part U can be read alone; its Section 8 uses Part VI of `B_many_intervals/constructor_B.md`.

**Open:** (A) κ(E,Σ) ≤ π|E||Σ| for two finite unions with at least three components each; (B) constants that do not depend on K for sets Σ in K intervals of length at most K|Σ|. If (A) is given, what is left for κ* = π are pairs in which, for every K, each of the two sets has a part of relative measure more than θ(ε,K) outside of any K intervals of length at most K times its measure. The exact list, and two statements that would be sufficient, are in the section "Uniformity" of the sheet and in Section 6 of `uniformity_v2.md`.
