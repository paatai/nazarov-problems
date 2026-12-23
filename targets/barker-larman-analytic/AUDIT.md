Curated by Paata Ivanisvili

# AUDIT — target `barker-larman-analytic` (N116; 22 December 2026, PT)

**Problem.** N116, the planar Barker–Larman problem: must two planar convex bodies with the unit disc in their interiors and with equal chords on all tangent lines of the unit circle coincide? The answer "no" was recorded on 22 December 2026, 01:32 PT, with bodies whose boundaries are C^∞ curves (`targets/barker-larman-planar-2/AUDIT.md`). Left open there: bodies with real-analytic boundaries.
**Result.** The bodies can be chosen with real-analytic boundaries of positive curvature. **VERIFIED.** The problem stays "disproved", with a stronger theorem.

## 1. The verified statements

B is the closed unit disc, ℓ_K(θ) the length of the chord of K on the tangent line of the unit circle at (cos θ, sin θ), ρ_K the radial function, Rot the rotation by 2π/N about the origin.

**Theorem A.** Let N ≥ 4 be even, 1 ≤ p < N/2 coprime to N, β = πp/N. For every k ≥ 2 and ε > 0 there is a convex body K ⊂ ℝ² such that
1. ∂K is a real-analytic curve with positive curvature, and Rot²K = K; if 4 | N, then K = −K;
2. ‖ρ_K − sec β‖_{C^k} < ε and B ⊂ int K;
3. ℓ_K(θ + 2π/N) = ℓ_K(θ) for all θ, that is, ℓ_K = ℓ_{Rot K};
4. Rot K ≠ K.

**Addendum.** There are ρ₁, δ₀, c, C > 0, depending only on N and p, and bodies K_δ, 0 < δ ≤ δ₀, with the properties 1, 3, 4 and B ⊂ int K_δ, such that ρ_{K_δ} is holomorphic in the strip |Im φ| < ρ₁ with |ρ_{K_δ} − sec β| ≤ Cδ there, and max|ρ_{K_δ} − ρ_{Rot K_δ}| ≥ cδ. The blind reconstruction proves more (its formula (1.3)): ρ_{K_δ}(φ) = sec β + (δ/N) sec β tan β sin(N(φ−β)/2) + O(δ²).

**Corollary B.** For every r ≥ 1, k ≥ 2, ε > 0 there are two different convex bodies K₁, K₂ with ℓ_{K₁} = ℓ_{K₂}, K_i = −K_i, real-analytic boundaries of positive curvature, B ⊂ int K_i and ‖ρ_{K_i} − r‖_{C^k} < ε; K₂ can be a rotation of K₁.

*Not claimed:* central symmetry for N ≡ 2 modulo 4 (there Rot K = −K); explicit bodies or constants; anything on pairs that are not rotations of each other; algebraic curves; dimensions n ≥ 3; inner bodies other than a disc.

## 2. Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 73a90dac3fc8c76562d4ef1d615bcf3f as audited; 1897cbc81af53e72b97ef7b9dcbd4b29 with the appended errata | complete proof: two separatrix connections of a twist map closed by one analytic function |
| `audit_hostile_A.md` | 53ddcbf2df916993b36502dd1ac88e79 | hostile audit |
| `blind_statements_A.md` | 97b3ae642c9cd46b6ba3f83da8805307 | level 1, statements only |
| `blind_hints_A.md` | 9eb36a713c3f82d179f31c152f7da2ca | level 2; not opened by the author of the blind reconstruction |
| `blind_reconstruction_A.md` | 05a8d041a10f31a3ec36a752300608ef | own complete proof of all statements |
| `code_A/`, `code_audit_A/`, `code_blind_A/`, `code_recorder/` | – | numerical evidence only; no proof uses a computation |

*Update (22 December 2026, 23:37 PT):* `blind_reconstruction_A.md` has the md5 63f5e612900f6c574d4ad8335377d404 now, the last version of its author (in the repository since 02:58 PT). The theorems, the lemmas and the course of the proof are the same. New are the statements in a short form, some explanations (why Lemma 5 applies, the passage to the limit, on what the constants depend), the letter κ for m in Theorem E, other parameters in the floating-point tests, and Section 8 (literature).

The constructor's proof started from a draft section by an auditor of the paper `barker-larman-counterexample` (`paper/barker-larman-counterexample/code_audit2/optional_analytic.diff`).

## 3. Checks

| Check | Time (PT) | Verdict |
|---|---|---|
| Hostile audit A | 02:09 – 02:49 | Theorem A, Addendum, Corollary B, Proposition P and every lemma VALID; one correction of a sentence on notation, one addition to the credits |
| Blind reconstruction, level 1 | on file 02:34 | Theorem A (all N, p), Addendum, Corollary B VALID, own complete proof, no correction of the statements |
| Reading of the blind proof by the recorder | 02:50 – 02:58 | no gap; Section 4 |

The recorder is the author of the hostile audit and of the earlier C^∞ paper, and had no part in the two analytic proofs. The audit report was finished before the blind reconstruction was opened.

**Fixes.** Both points of the audit are in the section "Errata after the audit" of `constructor_A.md`. No step of the proof changes.

## 4. Notes of the recorder on the blind proof

Read completely, md5 as above. Recomputed:

1. *Reduction (Lemma 1).* End points of the chord, 2β ≡ 2π/N modulo 4π/N because p is odd, 𝓔 of period 2π/N ⟺ ℓ_K of period 2π/N, formula (1.3).
2. *Formal solution (Lemma 2).* σ_V^{±1} = ϑ ± V + ½VV' + O(ε³); X₂ = −(2κ/3) sin²ϑ; the symmetry ϑ → π − ϑ makes the error antisymmetric, so its integral has double zeros at 0 and π, and the next term X_{M+1} = −(1/sin ϑ)∫₀^ϑ Φ is a trigonometric polynomial.
3. *Time shift (Lemma 3).* V₂ − V₁ = (4κ/3)ε² sin²ϑ·(1 + O(ε)), so x₁ − x₂ = (4κ/3)(ϑ − π/2) + O(ε). With ϑ = Ny/2 and κ = tan β/N this is the constant ⅔tan β of the constructor.
4. *Widths (3.5), (3.8).* The number η₀ < π/2 is chosen such that c₁[artanh(sin η₀) − artanh(sin η₀/cosh ξ₁)] ≥ 10. Then the poles of each arc lie at least 2 below the strip of the other family. This is a larger gap than in the constructor's proof, so the influence of the wrong arc is at most e^{−4πk} for the frequency k.
5. *Linear problem (Lemmas 4, 5).* The arcs have length 1 and the density is 1-periodic, so the main term is exact without a partition of unity. The change from the approximate to the actual orbits is controlled by two derivatives of the difference of two kernels whose poles cancel. The frequency 0 needs no condition because all functions are odd.
6. *One step (Lemma 6).* B(x)(y(x+1) − y(x)) = N(x) by summation along the orbit; (5.2); the quadratic remainder by Cauchy's estimate in a complex parameter s, |s| ≤ ν⁷ϱ³/δ, which needs no bound for derivatives of w. Exponents: error δ → ν^{−15}ϱ^{−6}δ², closed by (5.4).
7. *Fixed points (Lemma 8).* σ is analytic in a disc of fixed radius about 0 by a contraction with the factor 1 − ν, and by the same estimate it is the only solution on each side; the point π by symmetry.

*Own numerical tests of this proof* (`code_recorder/`). `formal_solution.py`: exact recursion with symbolic κ; X₂ to X₅ are trigonometric polynomials with the stated properties, and 𝓔[σ_V] − ½ε² sin 2ϑ has the order ε^{M+2} for M = 1, 2, 3, 4 and (N, p) = (4,1), (6,1), (8,3). `one_step.py`: the linear problem and one step of the iteration for (4,1), (6,1), (8,3), (10,3); the block of the own arc is the identity up to 4·10⁻⁸ for ε = 0.1 and up to 4·10⁻⁴ for ε = 0.2, the block of the other arc decreases geometrically in k, and one step reduces the error by a factor between 120 and 910.

*Comparison.* Both proofs follow the same plan: two families of orbits in complex time, poles on two arcs, a Newton iteration in strips of width const/δ. They were found independently and differ in every technical step: interpolating Hamiltonian against explicit trigonometric polynomials; ℓ¹ estimates with a partition of unity against Cauchy integrals over arcs with a large gap; exactness against symmetry for the mean value; normal form of the map at the fixed point against a contraction for the circle map. The blind proof is self-contained (it uses only calculus and Cauchy's estimates) and shorter.

## 5. Known and new

- *Known:* the chord map and the reduction to two invariant curves (Barker–Larman 2001); C^∞ examples (`targets/barker-larman-planar-2`); real-analytic area-preserving maps with pairs of unbroken separatrix connections (P. Berger, J. Éc. polytech. Math. 10 (2023), 525–547, by surgery on surfaces); two connections restored by one C^r function when a free interval is available (Berger–Turaev 2019, Section 5); no connections for maps that extend to automorphisms of ℂ² (Ushiki 1980; it does not apply to the maps here).
- *New as far as we can tell:* real-analytic planar pairs, near every disc of radius r ≥ 1; the method (one analytic function that closes two connections, poles on two arcs whose effects are separated by the time shift). Searches of 22 December 2026 by the audit (arXiv, zbMATH, web).
- The unrefereed counterexamples of 2026 in dimensions 3 and ≥ 4 have real-analytic boundaries too, but there one of the two bodies is a ball. This is impossible in the plane.

## 6. Open

A description of all pairs; pairs that are not rotations of each other; an exact pair near the certified bodies of `targets/barker-larman-planar`; whether ∂K can be an algebraic curve.

## 7. Record

Sheet N116: "disproved" (progress full, unchanged); theorem, corollary, proof and list of open questions changed on 22 December 2026, 03:01 PT. Literature status: STILL OPEN (no answer for the plane in the literature). Paper: `paper/barker-larman-counterexample`; its final version of 22 December, 01:39 PT (`main.tex` md5 c9571e2afa4d85a2b49484b9a7139d30, 20 pages) contains the C^∞ case only. Version 2 (22 December, 03:24 PT; `main.tex` md5 f2a4716ca0840132d61f1596fdb6ad52, 28 pages) contains the real-analytic case with complete proof in Section 11, which combines the two proofs of this target. This new part, and Remark 12.4 there, passed two paper audits on 22 December 2026 (both ACCEPT WITH FIXES, no gap); final version 2: `main.tex` md5 c4f6e0486e4d948efa7866b476868b05, 28 pages, 05:24 PT.

*Credit, added on 22 December 2026, 17:15 PT:* Conjecture 2 of Barker and Larman was shown to be false before our theorem for inner bodies other than a ball, in every dimension n ≥ 2, also in the plane: A. Vázquez Velasco, `barker-larman-ellipsoid-general-inner.md`, commit fa1c02611, 17 December 2026, 12:11 PT (a ball and an ellipsoid); for finitely many nested inner bodies `yaskin-zhang-many-nested-tangent-section-counterexamples.md`, commit 0bd248d11, 18 December, 15:56 PT. Both texts say that the disc is not settled. They are not refereed; checked by us is only the planar example of the first one (short computation). So "new" refers here to a disc as inner body, the question of the source.
