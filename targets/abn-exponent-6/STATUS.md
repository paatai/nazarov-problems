Curated by Paata Ivanisvili

# STATUS: target `abn-exponent-6` (problem N131)

State: 30 December 2026, 23:00 PT. Continuation of `targets/abn-exponent-4` and `targets/abn-exponent-5`. **Verified** (hostile audit and blind reconstruction) for the statements that are used on the sheet; for the others see the table "Claims and verdicts" in `AUDIT.md`. The remarks R1 to R3 of the integrator, which are used on the sheet, were checked by the second reader (`second_reader.md`). N131 stays **partial**.

| Part | Text | Content | Checks |
|---|---|---|---|
| H2 | `H2_hulls_1_2/HULLS_12_v2.md` | **both hulls at most 1.2 times as long as the measures: exponent π**, any numbers of components (computer-assisted); replaces 1.08 in `../abn-exponent-5/H_short_hulls/` | both |
| H2 | the same text, Proposition 3 | **class (h) of the sheet, one long component, without conditions on the gaps next to it** | both |
| X | `X_extremal_pairs/NEAR_PAIRS_WITHOUT_H_v2.md`, Sections 1, 2, 3.1–3.3 | **pairs that are nearly intervals: exponent π** (small parts at bounded distances, any numbers of components; small defects, at most N components) | proof of the blind reader (level 1) with the fixes of its own hostile audit `audit_hostile_without_H.md` |
| X | `X_extremal_pairs/SMALL_PARTS_v2.md`, `NEAR_PAIRS_v2.md` | the same theorems for minimal pairs, first proofs; existence of extremal pairs | both |
| X | `X_extremal_pairs/DECOUPLING_v2.md` | removal of a part at a distance at the price of a small thickening of the other set | both, Corollary 3 hostile audit |
| X | `X_extremal_pairs/EXTREMAL_PAIR_v2.md` | first variation of an extremal pair; three statements that would be sufficient for (A) and are **not proved** | both, Proposition 4 hostile audit |
| M | `M_minimal_pairs/MASS_CONTENTS_v2.md`, `CLUSTER_GAPS_v2.md` | minimal pairs: contents by mass; no long gaps | both |
| M | `M_minimal_pairs/MINIMAL_PAIR_REDUCTION_v2.md` | geometric decay of the measures of clusters; reduction of (A) to an inequality (G_m) for one set, which is **not proved** | both; Theorem 2 hostile audit |
| J | `J_reflection_ranges/REFLECTION_RANGES_v2.md` | Theorem J*: reflections with different ranges on the two sides | both, Corollaries hostile audit |
| J | `J_reflection_ranges/SHARP_THICKENING_v2.md` | sharp flux inequality for Martin functions; thickening of a set at a price that does not depend on the number of components | both, formula (3.1) hostile audit |

**Order of reading.** Part H2: `HULLS_12_v2.md` (needs `../abn-exponent-5/H_short_hulls/FEW_COMPONENTS_v2.md`); `blind_reconstruction_hulls12.md` is a complete second proof. Part X: `NEAR_PAIRS_WITHOUT_H_v2.md`, Sections 1 to 3. Part M: `MASS_CONTENTS_v2.md`, `CLUSTER_GAPS_v2.md`, then `MINIMAL_PAIR_REDUCTION_v2.md`, Section 1.

**Programs.** Only the theorem on hulls needs a computer: `H2_hulls_1_2/code_audit/hull12_iv.c` (interval arithmetic, 15 seconds; compile line in the head of `ivlevel.h`; run `./hull12_iv ../code_constructor/rig_6944.txt QN`), or the constructor's programs in `code_constructor/` (6 minutes); for the second proof `code_integration/run_own_check.sh` (programs of the integrator, interval arithmetic, one minute). The certificate of the blind reader (ball arithmetic) is described in his report; its files are not in this folder. The outputs of the integrator are in `code_integration/`. The other programs are numerical tests.

**Open:** (A) κ(E,Σ) ≤ π|E||Σ| for all other pairs of finite unions with at least three components each; (B), answered on 31 December 2026 in `targets/abn-exponent-7`: constants that are uniform for all measurable sets. The exact statements are in Sections 3.2, 3.6 and 3.8 of the sheet.
