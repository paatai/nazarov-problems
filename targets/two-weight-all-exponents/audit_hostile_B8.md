Curated by Paata Ivanisvili

# Hostile audit of n017 B8 (N017): for non-degenerate kernels the local quadratic tests alone, all 1 < p < ∞

**Verdict: Theorem B19 is VALID**, given the proof of [A] (Theorem 1) and [B7] (audited together with this text: VALID). One clause is missing in Lemma 1 (i) (K1; easily added), one sentence claims too much (K2). No other gap, no counterexample.

Text audited: n017_B8_audit_version/constructor_B8.md, md5 4c2103f9d2a947b2fb103cc5e8b36c5f. Used: constructor_A.md, md5 b27c3016…; constructor_B7.md, md5 8df9a24d… (report n017_B7_audit_hostile.md); constructor_B6.md, Step 1 (audited by me: valid). Automated reader. Started Wed Dec 30, 12:26 PT 2026; finished: see the last line.

## 0. Claims and verdicts

| Claim | Verdict |
|---|---|
| **Theorem B19** (no common atoms; every non-degenerate smooth kernel, all n, all 1 < p < ∞) | **VALID** |
| necessity (ℓ²-boundedness of {T_{a,b}}, different truncations) | VALID ([B6], Step 1, also for the adjoints) |
| **Lemma 1** (one point) | **VALID WITH FIX** (K1, one clause) |
| **Lemma 2** (scalar one-scale A_p condition from local tests) | **VALID** |
| **Lemma 3** (one-scale A₂ condition for vw, u^{−1}σ) | **VALID** |
| B8.4: 𝒜 is used nowhere else in [A], [B7] | TRUE (table in 2.4) |
| "This contains Corollary B17 of [B7] without the constant 𝒜" | true for p = 2 only (K2) |

## 1. Step table

| Step | What I checked | Result |
|---|---|---|
| L1, scaling | k ↦ rⁿk(x₀+r·,x₀+r·) keeps C_j, c₀; factor rⁿ in (1.1). | OK |
| L1, compactness | σ_l → ν on the compact cube; k_l(x_l,·) equicontinuous off 0 (only D_yk is used); ν{\|y\|_∞ ≥ ε} ≥ ε; \|κ\| ≥ c₀\|y\|^{−n}. Uniform in the class. | OK |
| L1 (i) | χ(\|x_l−y\|/a)k_l(x_l,y) → χ(\|y\|/a)κ(y) uniformly on [−1,1]ⁿ (both 0 near 0); good cubes; approximation by R_j. | **K1** |
| L1 (ii) | α = log a; X′ has compact support, supp m bounded above; Titchmarsh for each component of the complex measure m. | OK |
| L1 (iii) | conditions on h, v_i^±, α_i can be satisfied (also v_i = 1); cubes contain 0 in the interior; identity (1.5); \|J\|h²−2hΣ_Jv_i ≠ 0; induction; boxes that contain v generate; injectivity on {y_i = 0, i ∈ I₀}. | OK |
| L2, (2.1), (2.2) | (0.1) for one cube; Lemma 1 for T* too (take common η). | OK |
| L2, exceptional points | \|x₀−x₁\| ≤ ¾r; 16ε² < 1; 2ε+η ≤ 3ε; lattice points near Q_w lie in 𝒳 (0.076r ≤ r/8). | OK |
| L2, cases, limit, splitting | side of Q¹ = (52/300)ℓ(Q); E∩F = ∅ kills the limit point; w(E_i) ≥ ¼w(G). | OK |
| 3.1 | the 3ⁿ systems are nested; 12r_k ≤ 240L ≤ 10³L; Lemma 2.2 of [A] for 3ⁿ+1 families; u ≥ σ(X)^{−1/r₀}; (3.3), (3.4). | OK |
| L3 (a) | k ≥ 1: Q(x₀,εr_k) ⊂ Q(x₀,r_{k−1}); σ(Q)σ(S)/σ(Q(x₀,r_k))² ≤ 2^{4B′−4B′k}; 4B′ ≥ 8n+4; top scale: 1/r₀−2/p′ = −1. | OK |
| L3 (b) | exponent 4B′θ ≥ 8n+4; top scale 8B′/p ≥ 8n. | OK |
| L3 (c) | bad ⊂ exceptional; Case 1: ν(Q) ≤ Cν(Q_w) from v ≥ cν(S)/w(S); Q¹ replaced by a cube in Q. | OK |
| B8.4 | Lemma 4.1(a), (b), (P3), (P4), finiteness; cubes outside [−3L,3L]ⁿ. | OK |

*Constants:* n, p → s, θ, c → B′; ε = 1/300 → K, η, (a_j,R_j) (depend on the kernel class) → C. Nothing depends on L, the grids, a, b, the measures.

## 2. The deciding points, own derivation

**2.1 Lemma 1.** The danger is cancellation: for a complex or vector kernel ∫_Rχ(|y|/a)k(0,y)dσ can vanish for many a, R although σ is large. The lemma says that it cannot vanish for ALL a and all cubes R around 0. Proof in one line: the truncations localize |y| (Titchmarsh), alternating sums of cubes around 0 localize the coordinates y_i ≠ 0; the coordinates y_i ≈ 0 cannot be localized by cubes that contain 0 in the interior, but |y| and the other coordinates together do it, once ρ is known to vanish at points with fewer zero coordinates. I checked the case n = 2, v = (v₁,0) by hand: the second term of (1.5) lives at y₁ ≈ v₁−h ≠ 0, y₂² ≈ h(2v₁−h) ≠ 0, where ρ = 0 by the base case. Compactness then gives finitely many (a_j,R_j), uniformly in the class; the constant is not explicit.

**2.2 Lemma 2 in words.** If at a point x₀ near Q the mass σ is not concentrated in Q(x₀,εr), then T1 is ≥ cr^{−n}σ(Q(x₀,r)) in the sum of finitely many LOCAL tests on a whole cube Q(x₀,ηr), and the test inequality gives the A_p product there. The points where σ (or w) is concentrated lie in one small cube each; if these are far apart, one of them is regular for the other measure; if they are close, one passes to a cube of half the size. Disjoint sets E, F avoid the diagonal; without common atoms they suffice.

**2.3 Lemma 3: why the weights do not destroy this.** For p > 2 the local tests hold with u, v, but σ and w enter (1.1), while the conclusion is about ν = vw, μ = u^{−1}σ. The (A₁) property gives u, v ≥ c·(mean) on every cube S of finitely many grids, so μ(E) ≤ Cσ(E)σ(S)/u(S). This is good only if σ(S) ≲ σ(Q(x₀,r_k)); so one climbs to the first scale r_k at which σ does not grow by more than 2^{4B′}. On the way σ(Q)/σ(Q(x₀,r_k)) gains 2^{−4B′k}, which beats the loss r_k^{2n} = 2^{8nk}r^{2n}. For w the gain is only 2^{−4B′θk} (reverse Hölder), therefore B′ ≥ (2n+1)/θ. If no such scale exists below the size of X, Hölder's inequality and u ≥ σ(X)^{−1/r₀} reduce everything to Lemma 2 for X. I recomputed all exponents; they are correct.

**2.4 Where 𝒜 was used** (all occurrences of 𝒜 and of the integrals with ℓ(R)+|x−c_R| in [A], Sections 1–8, and in [B7]; no common atoms).

| Place | Use | Replacement in B8 |
|---|---|---|
| [A], Lemma 1.2 | ‖T‖ < ∞ | Lemma 2 ✓ |
| [A], (1.1)–(1.5), Lemma 1.1, Lemma 4.1(c), 4.2, 4.3, 7.3(ii) | common atoms | void |
| [A], (4.1) third, (4.2) second integral | proof of Lemma 4.1(a), (b) and of (P3) | not needed any more ✓ |
| [A], Lemma 4.1(a) | (P3), (P4) in case (B), (7.5), 7.3(iii), 8.2(I) second case | Lemma 3 ✓ |
| [A], Lemma 4.1(b); [B7], 2.3 (separated sets) | sizes | Lemma 3 ✓ |
| [A], (P3) case (F); then (P4), Section 6 | σ(P)²ν(P) ≤ CΛ²ℓ(P)^{2n}u(P) | Cauchy–Schwarz and Lemma 3 ✓ |

So the claim of B8.4 is true: no tail condition is used anywhere; one-scale information for μ, ν suffices, because all far interactions carry a derivative or a gain 2^{−q}.

## 3. Answers to the attack points; examples

- *Uniformity in the class:* the contradiction argument takes k_l from the whole class; only the slices k_l(x_l,·) converge, which is enough. The limit κ need not be a slice of a kernel of the class.
- *Good cubes:* ν charges at most countably many hyperplanes {y_i = c}; so almost all parameters are good. But see K1.
- *Titchmarsh:* applied to complex measures on a half-line; reduction to compact supports in K4.
- *Different truncations:* necessity is [B6], Step 1. In the converse they are really used: Lemma 3 puts tests with a = a_jr_k at different scales r_k into one list ℱ. The text says that the version with one a, b in all terms is not claimed. (Known with the same a, b: n = 1, sheet, Theorem t:line(i), and the vector of Riesz transforms, arXiv:2612.37913; both also with common atoms.)
- *Is 𝒜 used elsewhere?* No (2.4).
- *Consistency.* One Riesz transform violates B19 for p ≠ 2 ([B4], B10) and p = 2 (B11); it is degenerate, and Lemma 1 is false for it (σ on x₁ = 0). For σ = w = dx and k = |x−y|^{−n} the tests are infinite and T is unbounded. For p = 2 B19 is B17(b); numerically (report on B7) ‖T‖² ≤ 2.6·(local tests) for the Beurling–Ahlfors kernel.
- *Test of Lemma 2* (check_lemma2; Beurling–Ahlfors kernel, p = 2, disjoint sets E, F, positions and masses optimized): the largest value of w(E)σ(F)ℓ(G)^{−4}/max(local tests) found is 3.99, 3.99, 4.00 for 3, 6, 12 points on each side; 4 is the value for two atoms at opposite corners of G. No growth, also for strongly concentrated masses (the critical case of the proof).

## 4. Issues, with the exact text of each fix (fatal: none)

**K1 (to be fixed, small gap; Lemma 1 (i)).** ν may charge the faces of [−1,1]ⁿ, and cubes with a face on {y_i = 1} are used in (iii) for v_i = 1. If R_j has the face y_i = 1−τ instead of y_i = 1, then σ_l(RΔR_j) does not become small. Replace "whose upper limit is as small as we like if (a_j,R_j) is close to (a,R)" by: "whose upper limit is as small as we like if (a_j,R_j) is close to (a,R) and R_j has the same faces on the boundary of [−1,1]ⁿ as R. (There are such rational cubes: let R = ∏[α_i,α_i+h]; take h′ rational near h, h′ = 2 if h = 2, and α′_i = 1−h′ if α_i+h = 1, α′_i = −1 if α_i = −1, α′_i rational near α_i otherwise.) For then the closure of RΔR_j shrinks to the boundary of R relative to [−1,1]ⁿ, a null set of ν."

**K2 (to be fixed, wording; B8.0).** Replace "This contains Corollary B17 of [B7] without the constant 𝒜." by: "For p = 2 this is Corollary B17(b) of [B7], with another proof of the A₂ condition. For p ≠ 2 it should be compared with Corollary B17(a): there all terms of the test have the same a, b, and 𝒜 is needed; here 𝒜 is not needed, but different truncations are admitted."

**K3 (cosmetic; B8.4).** Add: "The second and third integrals in (4.1), (4.2) of [A] are not available now. Without common point masses they occur in [A] only in the proofs of Lemma 4.1(a), (b) and of (P3) in case (F)."

**K4 (cosmetic; Lemma 1 (ii), necessity).** Add: "(Let τ₀ = sup supp m > −∞ and θ a cut-off function, θ = 1 near τ₀, θm with compact support; near the upper end of the support of the convolution m may be replaced by θm; so the theorem for compact supports is enough.)" In the necessity part: "[B6], (1.1), for T_{a,b} and, with (w,σ,p′), for T*_{a,b}".

**K5 (to be fixed, credit; "Sources").** Add: "The equivalence with one pair a, b in all terms, also for common point masses, is known for n = 1 (sheet, Theorem t:line; for the Hilbert transform arXiv:2612.37913) and for the vector of Riesz transforms (arXiv:2612.37913). New as far as we can tell: n ≥ 2 and other kernels."

## 5. Optional remarks (mine, not audited)

**R1 (fewer tests).** The proof uses in (0.1) only these truncations: one fixed pair (a,b), for which ‖T_{a,b}‖ is estimated, and a_i = θℓ(R_i), b_i = ∞ with θ from a finite set Θ = Θ(n,p,m,c₀,C_j) (the numbers a_j/ℓ(R_j) of Lemma 1). So for each fixed (a,b) ‖T_{a,b}‖ is bounded by the tests with (a_i,b_i) ∈ {(a,b)}∪{(θℓ(R_i),∞) : θ ∈ Θ}. (Θ is not explicit.)

**R2 (common point masses).** For p = 2 they can be admitted: report on B7, R1, with the sheet theorem t:locA(i). For p ≠ 2 Lemmas 2, 3 remain true for *disjoint* sets E, F (the proofs do not use the hypothesis before the last step), but [A] needs at common atoms also the tail conditions (1.1) and Lemma 4.1(c); I did not try to derive the second one from the tests. Open.

## 6. The question of the sheet; not checked

**Sheet.** The item "for n ≥ 2 and p ≠ 2, a characterization for operators other than the vector of Riesz transforms" is settled by B19 for all non-degenerate smooth kernels, pairs without common point masses, by local quadratic tests on indicators; with global tests it is settled for all pairs by [A], Theorem 2. For degenerate kernels and p ≠ 2 it stays open.

**Not checked.** [A], Theorem 3, as such; Marcinkiewicz–Zygmund, Doob, Burkholder, Titchmarsh (quoted); the preprints beyond their statements. The compactness argument gives no explicit constants, so nothing can be said about their size.

## 8. Log
- 12:26 PT. Skeleton saved.
- 12:30 PT. B8 read completely. First derivation: Lemma 1 (scaling, compactness, (1.3), Titchmarsh, induction on zero coordinates, vector values), Lemma 2 (exceptional points: distances 3r/4, 2εr, 4εr; cases 1, 2; limit; splitting), weights 3.1 (shifted dyadic systems nested, (3.3), (3.4)), Lemma 3 (a), (b), (c) with all exponents, B8.4 (every use of 𝒜 in [A], Sections 1, 4–8, and in B7, 2.3): no error in the logic. FOUND (small gap, one clause): Lemma 1 (i): ν may charge {y_i = 1}; the rational cubes R_j must have the same faces on the boundary of [−1,1]^n as R, otherwise σ_l(R Δ R_j) does not become small; possible, and needed for v_i = 1. FOUND (wording): "contains Corollary B17 without 𝒜" is true for p = 2 only (B17(a) has the same truncation in all terms).
- 12:36 PT. Second pass: all exponents of Lemma 3 recomputed; every occurrence of 𝒜 in [A], Sections 1–8, and [B7] listed (2.4); check_lemma2.py; comparison with the sheet theorem t:line and arXiv:2612.37913 (same a, b, common atoms). K1–K5 and R1, R2 written. Report read once more.
- Finished Wed Dec 30, 12:36 PT 2026.
