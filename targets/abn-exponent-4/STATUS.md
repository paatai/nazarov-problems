Curated by Paata Ivanisvili

# STATUS: target `abn-exponent-4` (problem N131)

State: 30 December 2026, 16:09 PT (parts S, N, L added; the parts E, B, R, O, D as at 14:29 PT). **Verified** (hostile audit and blind reconstruction for every part below; record: `AUDIT.md`). N131 stays **partial**: κ* = π is proved for the classes of pairs below, not for all pairs of sets of finite measure.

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
| N | `N_noise/DEFECT_FINAL_D.md` | better bounds of part D for partners with small defect (close to an interval) | same section, last item |
| L | `L_local_noise/LOCAL_NOISE_E.md` | clusters in any number: only the distance of each cluster to the nearest longer one counts | same section, dust (ii), (iii) |

**The parts are independent folders.** Each one contains the corrected text, `audited/` (the text that the readers had), the statements for the blind reader, the reports and the programs. A new part needs one more folder, one more row in this table and in `AUDIT.md`, and one more line in Sections 3.1 and 3.3 of the sheet. The parts S, N, L are on the sheet in one block, the section "Tools for the general finite case"; in the source it stands between the comment lines BEGIN MODULE N131-FINITE-TOOLS and END MODULE N131-FINITE-TOOLS, and it contains its own table of sources and checks, so that it can be replaced as a whole.

**Order of reading.** `E_two_intervals/constructor_A.md`, Sections 0 to 3 (notation, balance), then any other part. A shorter proof of the theorem on two intervals is in `E_two_intervals/blind_reconstruction_E1.md`, parts C1 to C6. For the tools: `D_bound`, then `N_noise/NOISE_FINAL_D.md`, then `S_supremum/SUP_ARGUMENT_FINAL_A.md`.

**Open:** (A) κ(E,Σ) ≤ π|E||Σ| for two finite unions with at least three components each; (B) constants that do not depend on K for sets Σ in K intervals of length at most K|Σ|.
