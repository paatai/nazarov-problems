Curated by Paata Ivanisvili

# STATUS: target `abn-exponent-5` (problem N131)

State: 30 December 2026, 20:05 PT. Continuation of `targets/abn-exponent-4`. **Verified** (hostile audit and blind reconstruction) for the statements that are used on the sheet; for the others see the table "Claims and verdicts" in `AUDIT.md`. N131 stays **partial**. **Continued in `targets/abn-exponent-6`** (30 December 2026, 23:00 PT): hulls up to 1.2, pairs that are nearly intervals, the structure of a counterexample for finite unions, a sharp form of the thickening lemma of part G.

| Part | Text | Content | Checks |
|---|---|---|---|
| H | `H_short_hulls/SHORT_HULLS_v2.md` | **both hulls at most 1.08 times as long as the measures: exponent π**, any numbers of components (computer-assisted); replaced by 1.2 in `../abn-exponent-6/H2_hulls_1_2/` | both |
| H | `H_short_hulls/LEVELS_ONLY_v2.md` | sets with a short hull and a small Martin function are good against every finite union | both for the pair (.89,1.08); hostile audit for the other pairs |
| H | `H_short_hulls/FEW_COMPONENTS_v2.md`, `TWO_NUMBERS_v2.md` | levels as functions of the gaps, reduction to few components; a bound with two numbers | both; hostile audit |
| G | `G_far_unions/FAR_UNION_v2.md` | a good set and a far interval, or two far good sets: the union is good | both |
| G | `G_far_unions/MULTIPLIER_v2.md`, `THICKENING_v2.md` | removal of a part of a set with a multiplier; thickening of a set at a price that does not depend on the number of components | both |
| G | `G_far_unions/ANY_PARTNER_v2.md`, `NEAR_MIRRORS_v2.md` | small intervals at a distance of more than a third of the hull; mirrors near to the end of a component | hostile audit |
| T | `T_removal/REMOVAL_T_v2.md` | all measurable sets: light clusters can be removed at a price that is proportional to their measure | both for T1, T2, T4, T5, T6, T8; hostile audit for T7, T9, T10 |
| T | `T_removal/REMOVAL_M_v2.md` | tools for a transfer between circle and line; Theorem 4 has a hypothesis that is not proved | hostile audit |
| V | `V_uniformity_2/UNIFORMITY_2_v2.md` | **an implication for all measurable sets: (MS) and (FC) give the exponent π+ε for a range of scales up to exp(T^c). (MS) and (FC) are not proved** | both for U17, U18; hostile audit for R′, U15, U16 |

**Order of reading.** Part H: `FEW_COMPONENTS_v2.md`, `LEVELS_ONLY_v2.md`, `SHORT_HULLS_v2.md`; the blind report `blind_reconstruction_E3.md` is a complete second proof. Part G: `THICKENING_v2.md`, `MULTIPLIER_v2.md`, `FAR_UNION_v2.md`. Part V can be read with the definitions of `../abn-exponent-4/U_uniformity/uniformity_v2.md`; the clearest statement of (MS) is in 1.0 of `blind_reconstruction_U18.md`.

**Programs.** Only part H needs a computer: `H_short_hulls/code_audit_E3/verify.sh` (interval arithmetic, about 5 minutes; Python with numpy and python-flint, g++) or `H_short_hulls/code_blind_E3/verify_ball.py` and `final_ball.py` (ball arithmetic, about 12 minutes). The outputs of the integrator are in `code_integration/`. The other programs are numerical tests.

**Open:** (A) κ(E,Σ) ≤ π|E||Σ| for all pairs of finite unions with at least three components each; (B) constants that are uniform in the numbers of components: (MS) or the weaker (MS*) would settle all pairs with a moderate range of scales, if (A) is given; pairs with a very large range of scales are not covered. The exact statements are in Sections 3.2 and 3.6 of the sheet.
