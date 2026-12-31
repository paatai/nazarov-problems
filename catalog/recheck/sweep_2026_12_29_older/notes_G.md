Curated by Paata Ivanisvili

*Status words in this file ("unchecked", "being checked", "sketch") are those of the time of writing. For every result that `report.md` names, the status given there is the valid one.*

# Older and other-field literature, batch G: N190 N189 N191 N230 (and single leads for N121, N054)

Started 29 December 2026, 07:57 PT. Work in progress.

| Problem | Open item in one sentence | Result | Citation |
|---|---|---|---|
| N230 | Which n ≥ 1 belong to S (the equilateral triangle is a union of n congruent finite unions of polygons with disjoint interiors)? | **HIT (partial): S contains every multiple of 3** | yingqi-z20, 27 Dec 2026; machine-checked independently, dtq1997, 28 Dec 2026 (see report.md, 1.1) |
| N190 | (a) For a, b ∈ E below the thickness line, log b/log a ∉ ℚ, d_a+d_b > 1 (first case a = 1/4, b = 1/3): Leb(C_a+C_b) > 0? | NEAR MISS (one old paper that sounds like an answer and is not) | Brown–Yin 1993 |
| N189 | The same pairs: is μ_a∗μ_b absolutely continuous? | NOTHING | – |
| N191 | For every pair with log b/log a ∉ ℚ and d_a+d_b < 1: is the packing measure of C_a+C_b in dimension d_a+d_b positive? | NOTHING | – |

## N190, N189 (sums and convolutions of two central Cantor sets)

**Theorems that would decide the open items.** (1) Harmonic analysis on the circle: a lower bound Leb(E+F) ≥ c μ(E)^α ν(F)^β for Cantor measures μ, ν in two different bases (school of G. Brown and W. Moran, "sum sets", "Raikov systems", normal numbers). (2) Number theory: positive upper density of the sums of distinct powers of 3 and of 4 at the scales N = 3^k ≈ 4^m (Burr–Erdős–Graham–Li). (3) Joint equidistribution or effective disjointness of ×p and ×q for the measure μ_{1/p}×μ_{1/q} along one line x + y, strong enough for a density (dynamics). (4) Diophantine approximation: a subspace-type bound for |Σε_ip^{−i} − Σδ_jq^{−j}| (this works for one base and an algebraic slope: Jiang–Xi, on the sheet).

**Opened or checked.**
- G. Brown, Q. Yin, *Some metric properties of sum sets*, in: Number Theory with an Emphasis on the Markoff Spectrum, Lecture Notes in Pure and Appl. Math. 147, Dekker, 1993, 17–22 (Zbl 0790.11008; abstract and review read, text not accessible). The abstract asks: "If we add a typical thin set in base a to a typical thin set in base b can we say anything useful about the thickness of the sum set?" *It does not answer N190(a).* All its theorems are of the form m(E+F) ≥ ν(E)^αμ(F)^β for two measures in the **same** base (3 or 4); I compared them with the list in G. Brown, *Inequalities for measures of sum sets*, Proc. Centre Math. Anal. Austral. Nat. Univ. 15 (1987), 34–41, (1)'–(3)'. The method (Woodall's inequality, digit by digit) needs one base.
- G. Brown, W. Moran, J. London Math. Soc. (2) 28 (1983), 531–542; G. Brown, M. Keane, W. Moran, C. Pearce, Mathematika 35 (1988), 87–94; G. Brown, J. H. Williamson, J. Austral. Math. Soc. 43 (1987), 211–219; G. Brown, Q. Yin, Glasgow Math. J. 46 (2004), 345–353; G. Brown, Tohoku Math. J. 62 (2010), 475–483; Pearce–Pečarić and coauthors 1995–2000: one base throughout.
- P. Mendes, Proc. AMS 127 (1999), 3305–3308; C. G. Moreira, E. M. Muñoz Morales, Nonlinearity 16 (2003), 1641–1647 (reviews): resonant pairs, or existence of pairs in the large class of affine Cantor sets; no fixed central pair.
- B. Solomyak, Indag. Math. 8 (1997), 133–141, Remark 2: "All known exceptions lie on the family of curves λ = γ^θ where θ is rational." No later paper changes this for λ = 1.
- H. Yu, *Fractal projections with an application in number theory* (Ergodic Theory Dynam. Systems) and the papers on Erdős problem 125: dimension or counting results with a loss, or lower density zero; no positive measure.

**Verdict.** NOTHING for the open part. (The mirror statement for ×p, ×q invariant sets is asked by Hochman, ICM 2018, and all recent answers concern scalings λ in a dense G_δ set.)

## N191 (packing measure)

**Theorems thought of.** (1) A complement to Marstrand's theorem for *every* direction instead of almost every one (Peres–Simon–Solomyak 2000 has almost every direction; the exceptional set can be nonempty: T. Orponen 2013). (2) A quantitative recurrence theorem for the scale-ratio rotation with unbounded targets, valid for one orbit (metric Diophantine approximation, "shrinking targets with weights": only almost every point or badly approximable angles). (3) A recursion of the type of I. Eroğlu's relatively close squares for lower densities.
Searched: packing measure + projections, arithmetic sums, dense rotations, self-similar sets with overlaps; zbMATH, arXiv, web. The works citing Peres–Simon–Solomyak and Orponen give nothing for a fixed non-resonant pair.
**Verdict.** NOTHING.
