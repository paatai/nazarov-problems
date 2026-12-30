Curated by Paata Ivanisvili

# N055, growth along a sequence of radii, 1 < s ≤ 3 (in particular s = 2): statement for a blind reconstruction (level 1)

Do not open: `targets/riesz-s2-sequence/`, `catalog/recheck/sweep_2026_12_29_older/` (in particular `N055_s2_selfcontained.md`, `notes_D.md`, `report.md`), any file `n055_s2_*audit*`. The published sheets N041, N045, N050, N051, N052, N055 and the papers of this repository may be read and quoted.

Let 1 < s < d and K(v) = v|v|^{−s−1} on ℝ^d∖{0}. A Borel measure μ ≥ 0 on ℝ^d is *nice* if μ(B(x,r)) ≤ Λr^s for all x ∈ ℝ^d, r > 0, with some Λ < ∞. A nice μ is *reflectionless* (for the s-Riesz transform) if for every Lipschitz function f with compact support and ∫f dμ = 0
 ½∬K(x−y)[f(y)χ(x)−f(x)χ(y)]dμ(x)dμ(y) + ∫(1−χ(x))∫K(x−y)f(y)dμ(y)dμ(x) = 0,
where χ is a Lipschitz function with compact support and χ = 1 near supp f (the value does not depend on χ).

**Theorem.** Let 1 < s ≤ 3 and d > s, s and d otherwise arbitrary, and let μ ≠ 0 be nice and reflectionless. Then limsup_{R→∞} R^{−g} μ(B(0,R)) = ∞ for every g < 2s/3.

**Case s = 2, d ≥ 4.** For every g < 4/3 there are R_j → ∞ with μ(B(0,R_j)) ≥ R_j^g.

Task: prove it from these data, or refute it. If you can prove it only for a smaller exponent than 2s/3 (but larger than s/2), say so. When stuck after a serious attempt: "level 2 request" to the coordinator.
