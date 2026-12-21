Curated by Paata Ivanisvili

# AUDIT — target `natural-upper-tail-kostlan` (N095; natural-speed attack, constructor C, Kostlan on 𝕊^m, m ≥ 2)

Origin: `targets/NATURAL_SPEED_BRIEF.md` (coordinator's plan, unverified). Target statement: P{N(f_n) > (ν_BF + ε)V_n} ≤ Ce^{−cn}, natural for m = 2.

## Constructor A (bc-1741304f; delivered 14:05 PT)
`constructor_A.md` md5 eaecf64bce2bf69b608ebdd0fd7ebe5e, 513 lines; `code_A/` (evidence only).

**STATUS: PROVED** (constructor). Not verified yet.

**Theorems.** 1, 2: P{N(f_n) > (ν+ε)V_n} ≤ Ce^{−cn} for every m ≥ 2 and all n ≥ 1; for m = 2 this is the natural speed. 3: joint exponential tails for the counts in separated balls (m = 2; for m ≥ 3 with
exponent 2/m). 4: core estimate for overloaded balls. 5: every level. Proposition 12.9: the upper-tail probability is at least e^{−Cn^{m/2}}, so the speed n is optimal for m = 2. Method: in a crowded
ball most critical points have tiny values, because the polynomial is close to one of low degree; the joint density of values and gradients at about r² of them, in many balls at once, makes this expensive.
Open: speed n^{m/2} for m ≥ 3.

**Launched 14:19 PT:** hostile audit A (bc-a427735f), due 15:40 PT; blind A at level 1 (bc-3cd01510; claims P1–P8 in `blind_statements_A.md`), due 15:45 PT.
