Curated by Paata Ivanisvili

# AUDIT — target `bernstein-extremal-structure` (N155; fourteenth pass, fixed target)

Origin: `targets/FOURTEENTH_PASS_BRIEF.md` (Conjecture 7.1 of Nazarov–Peherstorfer–Volberg–Yuditskii, arXiv:0903.3652).

## Constructor A (bc-8ca0d632; delivered 13:28 PT)
`constructor_A.md` md5 bf0dca89d0b198dcc3c003b458c41ac4, 503 lines; `code_A/` (evidence only).

**STATUS: PROVED** (constructor) for every p > 0 that is not an even integer, with the right-hand side of (7.6) read as sgn(x)|x|^p (for p = 1 as printed).

**Theorems.** 1: F = z^p + (−1)^{[p/2]}μ(p)cos φ, conformal map onto the region above a simple curve, L_0 sin v sinh u = sgn(x)|x|^p with L_0 = μ(p)/|sin(πp/2)|,
v increases strictly to π, ψ(z) = z + iπ + c_1/z + O(|z|^{−3}) in the closed half-plane. 2: uniqueness of (L, ψ) if v → π. 3: classification of the symmetric
solutions: none for L < L_0, exactly one for each L ≥ L_0; v → 0 for L > L_0. 4: the printed equation is false for p ≠ 1. Corollary 5: the alternation
conditions of Lubinsky's Theorem 1.2(b) do not characterize the extremal function. Corollary 6: alternation points of F.

**Launched 13:38 PT:** hostile audit A (bc-4a12bbf5), blind A at level 1 (bc-5a97e203; claims B1–B9 in `blind_statements_A.md`), both due 14:55 PT.
