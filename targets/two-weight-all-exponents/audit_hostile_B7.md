Curated by Paata Ivanisvili

# Hostile audit of n017 B7 (N017): local tests in every dimension

**Verdict: Theorem B16, Corollary B17 and Theorem B18 are VALID**, given the proof of [A] (Theorem 1), the sheet theorem t:locA(i) and, for B18, [B3] v2 (Theorem B9). I went through every place where [A] and [B3] use the tests: the claim that the global output is used only for close pairs and top cubes is true for measures without common point masses, and for [B3] in general. No gap. To be fixed: credit (I1: the step from global to local tests is a known technique, for two weights in Lacey–Wick, Lemma 8.8), three small wordings. Stronger than claimed (R1, mine, complete proof in Section 6, not audited): the restriction "no common point masses" in B16 and B17 can be removed.

Text audited: n017_B7_audit_version/constructor_B7.md, md5 8df9a24d322ce5ea138655d42b8f3a25. Used: constructor_A.md, md5 b27c3016… (Sections 2–8 read line by line for this question), constructor_B3_v2.md, md5 1d14db3f… (compared with the version I audited: only F1–F4 of my report were inserted), sheet theorem t:locA(i) (black box). Automated reader. Started Wed Dec 30, 12:15 PT 2026; finished: see the last line.

## 0. Claims and verdicts

| Claim | Verdict |
|---|---|
| **Theorem B16** (no common atoms, all 1 < p < ∞, every smooth kernel: ‖T‖ ≤ C(𝒜 + local quadratic tests)) | **VALID** |
| Proposition 1.1 (absorption C_κδ^{1/p}N) | VALID |
| **Corollary B17 (a)** | **VALID** |
| **Corollary B17 (b)** (p = 2, local tests alone) | **VALID**, given t:locA(i); the constant is not explicit |
| **Theorem B18** (one Riesz transform, all pairs: 𝒜_P + local tests) | **VALID**, given [B3], Theorem B9 |
| "the global tests are used at one place only" (Idea) | true without common atoms; with them also [A], Lemma 4.3 (I2) |

## 1. Where the tests enter (attack point 1)

| Place | Output needed on | Local? |
|---|---|---|
| [A], 4.1: lists ℱ, 𝒢 of Lemma 2.3 | – | (1_R\|T1_R\|,1_R) satisfies the same hypothesis ✓ |
| [A], Lemma 4.1 (a), (b), (c), Lemma 4.2, (P1)–(P5), Sections 5, 6 | – | only 𝒜, or no T at all ✓ |
| [A], 7.2 (K3): y^S_ℓ = Λ^{−1}∫T1_Sh̃_idw | J ⊂ Q(J) ⊆ S | Δ′_J(T1_S) = Δ′_J(1_ST1_S) ✓ |
| [A], 7.3 (i) (K3) for T* | I ⊂ Q(I) ⊆ S | ✓ (without common atoms S° = S) |
| [A], 7.2 second sum, 7.3 (iii), 8.2 (I) second case | – | size of k and Lemma 4.1(a) ✓ |
| [A], Lemma 4.3; 7.3 (ii) | Q₀ | only for common atoms; void here |
| [A], 8.2 "Top"; 8.2 (I) first case | ℝⁿ | **global**; replaced by Proposition 1.1 |
| [B3], 3.5 (K3) | J ⊂ S | ✓ |
| [B3], (7.9) and after: ∫_{R_I}\|T1_{R_{I″}}\|² | R_I ⊂ R_{I″} | ✓ |
| [B3], n_R, (U), last line: ∫_R\|T1_S\|², R ⊆ S; (V): ∫_B\|T1_B\|² | S, B | ✓ |
| [B3], 2.2 top cubes and (I) first case | ℝⁿ | **global**; replaced in B7.4 |

## 2. Step table for Proposition 1.1

| Step | What I checked | Result |
|---|---|---|
| 2.1 | pairs i < i′−κ: Σ_{−1≤i<j}φ_i = Π_jφ, contains Π₀f; far pairs; the top cubes satisfy (2.1); ē_C (all I, good or not) depends on ω only. | OK |
| 2.2 | the six distances; W, U₁∩W, V₁∩W are unions of cells inside C∩C′; at most C_δ cells. Checked also by a program (400 random pairs). | OK ("three" separated terms are four) |
| 2.3 | (1.1) for the cells G (arbitrary cubes ⊂ X); separated sets by Lemma 4.1(b); for all ω, ω′, ω″. | OK |
| (2.5) | random signs, Khinchine in L^p and L^{p′}. | OK |
| 2.4, first term | 1_{A_θ} ≤ 1_{Z′_i}, Z′_i depends on ω′ only; (Σa_i1_{Z_i})^{p/2} ≤ (Σa_i)^{p/2−1}Σa_i1_{Z_i}. | OK |
| 2.4, second | Jensen for p′/2 ≤ 1; δ^{1/2} ≤ δ^{1/p}. | OK |
| 2.4, third | ηs = 2^{−a−j}L divides L, so the grid is uniformly distributed; P(Z″) ≤ C_κδ. | OK |
| end | κ first (C₃ε_κ ≤ ¼), then δ (C_κδ^{1/p} ≤ ¼); N < ∞ by [A], Lemma 1.2. | OK |

## 3. Answers to the attack points

1. *Global output only for close pairs and top cubes?* Yes, see Section 1.
2. *Proposition 1.1.* The order is right: κ depends on n, p only; C_κ and C_{κ,δ} do not contain N, L, M, the measures or the grids. Independent of ω″: f, g, the weights u, v (they are chosen for *all* cubes R ⊂ X at once, so (1.1) holds for the later cells), ē_C, ē′_{C′}, 𝒩. ē_C must be defined for bad I too, because goodness of I depends on ω′; the text does this. *Measures that charge hyperplanes* do no harm: P_{ω′}(y ∈ Z′_i) ≤ C_κδ holds for EVERY point y, and the σ-integral is taken afterwards (Fubini). No layer of a fixed cube is claimed to be small, only the mean.
3. *Random signs, p ≠ 2.* (2.5) is the ℓ²-valued extension in bilinear form, correct for arbitrary Borel sets; ζ_θ makes all terms ≥ 0, so no cancellation between pairs is lost. The two square functions are Sf, S′g (Burkholder), cut by the random layers.
4. *p = 2, 𝒜 from the local tests.* t:locA(i) is stated with output on R, for one-sided truncations, all closed cubes, common point masses allowed: exactly what is needed. It gives the one-tailed conditions with holes; [A], Section 10, Remark (1) turns them into (0.2). Correct.
5. *B18, common atoms.* k = 0 for x₁ = y₁; sizes enter only through ∫∫(x₁−y₁)²; the local test on a cell G contains its atoms; the errors are bounded by ‖T‖. Correct. For p = 2 no random signs are needed.
6. *What is known.* See Section 4.

*Search for a counterexample to B17(b).* Kernel 1/(z_x−z_y)² (Beurling–Ahlfors), random planar point masses, hill climbing over the masses. With a finite random family of squares ‖T‖²/max(local tests) reached 9.1; with ALL squares spanned by pairs of points (up to 35597, refreshed during the climb) it is ≤ 2.6 for 10 to 60 points, without growth; with 27 of 40 points in common ≤ 3.8. The example of Grigoriadis and Paparizos (arXiv:2004.06207: A₂ and energy hold, off-testing fails) is no contradiction: there the local tests are not claimed.

## 4. Known results; is B17(b) new?

| Operator | Local tests alone / with A₂ | Pairs |
|---|---|---|
| Hilbert transform, p = 2 | Lacey, Sawyer, Shen, Uriarte-Tuero; Lacey: local tests + A₂; Hytönen, arXiv:1312.0843, Theorem 1.1: local tests + A₂ with holes, or global tests; that A₂ follows from the local tests: Sawyer and Wick (quoted in arXiv:2612.37913) | no common atoms; all |
| n = 1, non-degenerate kernels, p = 2 | the sheet, Theorem 1(b) | all |
| vector of Riesz transforms | arXiv:2612.32079 (p = 2), 2612.37913 (all p): local tests alone (unrefereed) | all |
| general kernels, ℝⁿ, p = 2 | Sawyer, Shen, Uriarte-Tuero (arXiv:1305.5104, 1505.07816): local tests + A₂ + **energy conditions** | all |
| the step global → local | Nazarov, Treil, Volberg; for two weights Lacey and Wick, arXiv:1312.6163, Lemma 8.8 ("Surgery"): the statement of Proposition 1.1 for p = 2 | no common atoms |

So B17(b) is *not* new for the Hilbert transform and for the vector of Riesz transforms (there the known results are stronger: common atoms). It is new, as far as I can see, for all other non-degenerate kernels in ℝⁿ, n ≥ 2, for example the Beurling–Ahlfors transform: earlier results need energy conditions. The new content is in [A]; the localization in B7 is a known technique (new only the version for p ≠ 2).

## 5. Issues, with the exact text of each fix (fatal: none)

**I1 (to be fixed, credit; "Sources").** Replace by: "*Sources.* The treatment of the close pairs is the surgery of Nazarov, Treil and Volberg; for two weights without common point masses, p = 2 and local tests it is Lemma 8.8 of Lacey and Wick (arXiv:1312.6163), and Sawyer, Shen and Uriarte-Tuero (arXiv:1505.07816) remark that it extends to general kernels; for p ≠ 2 we add random signs. *Known with local tests:* the Hilbert transform (Lacey, Sawyer, Shen, Uriarte-Tuero; Lacey; Hytönen, arXiv:1312.0843, Theorem 1.1, for all pairs of measures); the vector of Riesz transforms (arXiv:2612.32079, 2612.37913, all pairs of measures, unrefereed, not used); general kernels under energy conditions (Sawyer, Shen, Uriarte-Tuero). *New as far as we can tell:* Theorem B16 and Corollary B17 for n ≥ 2 and kernels other than the vector of Riesz transforms."

**I2 (to be fixed, wording; "Idea").** Replace the first sentence by: "If there are no common point masses, the global tests are used in [A] at one place only, and in [B3] this is so for all pairs of measures: for pairs of cubes of comparable size that are close to each other (and for the top cubes). (With common point masses [A] uses them also in Lemma 4.3.)"

**I3 (cosmetic; 2.2).** "is the sum of three terms with separated sets" → "is the sum of the four terms ⟨T1_{U₂},1_V⟩, ⟨T1_{U₁},1_{V₂}⟩, ⟨T1_{U₁∖W},1_{V₁}⟩, ⟨T1_{U₁∩W},1_{V₁∖W}⟩ with separated sets".

**I4 (cosmetic; 2.1, B7.3, B7.4).** Add in 2.1: "𝒩 is the set of all pairs with (2.1); 𝒩, u, v, ē_C, ē′_{C′} do not depend on ω″." After B17: "The constant in (b) is not explicit (Theorem t:locA(i) is proved by compactness)." In B7.4 (β): "at the beginning of B3.7 read ∫_R|T1_R|²dw ≤ σ(R)".

## 6. R1 (stronger than claimed; mine, complete proof, not audited)

> **R1.** *Theorem B16 and Corollary B17 are true for all pairs of locally finite measures; common point masses are allowed.* So for p = 2, every n and every smooth non-degenerate kernel the two local tests on indicators of cubes characterize boundedness for ALL pairs σ, w.

*Proof.* Notation of [A] with D ≠ ∅: h, T̃, P°, the nodes J°, {t}; Λ = 𝒜+𝒯^ℓ_p(T)+𝒯^{ℓ*}_{p′}(T). By [A], 1.3, |T−T̃| is dominated by a positive operator of norm ≤ C𝒜; so the local quadratic tests hold for T̃, T̃* with CΛ, and (1.1) of B7 holds for T̃, T̃*. Lemmas 4.1, 4.2 of [A] contain only 𝒜.

*Step 1 (local form of [A], Lemma 4.3). For every cube S ⊂ Q₀′ and every t ∈ S*
  ∫_S|T̃*1_{S∖{t}}|²dμ ≤ CΛ²v^{−1}(S∖{t}). (∗)
Let ℓ = ℓ(S), A_i = {y ∈ S : 2^{−i−1}ℓ < |y−t|_∞ ≤ 2^{−i}ℓ}, λ_i = 2^{−i−4}ℓ. Divide S into its dyadic subcubes R′ of side λ_i. If R′ meets A_i, let R = R(R′) ⊂ S be a cube of side 3λ_i that contains S∩3R′ (shift 3R′ into S). A point of A_i∩R′ has |·−t|_∞ > 8λ_i, so every x ∈ R has 5λ_i < |x−t|_∞ ≤ 19λ_i; hence t ∉ R and R ⊂ A_{i−1}∪A_i∪A_{i+1}. Moreover dist(R′,S∖R) ≥ λ_i. For y ∈ A_i∩R′
  T̃*1_{S∖{t}}(y) = T̃*1_R(y)+∫_{S∖(R∪{t})}\overline{k̃(x,y)}dw(x).
*First term:* ∫_R|T̃*1_R|²dμ ≤ CΛ²v^{−1}(R) by the LOCAL test. For fixed i a point lies in at most C of the cubes R; so the sum over R′ and i is ≤ CΛ²Σ_iv^{−1}(A_{i−1}∪A_i∪A_{i+1}) ≤ CΛ²v^{−1}(S∖{t}). *Second term:* there |x−y|_∞ ≥ λ_i ≥ |y−t|_∞/16 and |x−t|_∞ ≤ 17|x−y|_∞; so it is ≤ C∫_{S∖{t}}max(|x−t|,|y−t|)^{−n}dw(x), and this is estimated exactly as in [A], proof of Lemma 4.3 (same shells: Lemma 4.1(b); the rest: Lemmas 4.2, 4.1(c)); y = t also as there. ∎

*Step 2 (Proposition 7.1 of [A]).* 7.2: (K3) for T̃1_S is local, as in B7. 7.3(i): y^S_ℓ = Λ^{−1}∫T̃*1_{S°}h̃_idσ, h̃_i on I ⊂ Q(I) ⊆ S; use (∗) if S° = S∖{t}, and (1.1) if S° = S. 7.3(ii): only ‖T̃*1_{{t}}‖²_{L²(μ)} ≤ CΛ²v(t)^{−1}w_t is needed; this is the size estimate |T̃*1_{{t}}(y)| ≤ C₀w_t|t−y|^{−n} and the second integral of (4.2) for {t}. Everything else is unchanged.

*Step 3 (close pairs).* In 2.1 of B7 now ψ_{i′} = Σe′_{C′}1_{C′°}+Σe′_t1_{{t}}, t ∈ J ∈ 𝒟′_{i′}, ℓ_t ≥ ℓ(J)/2 (top: ℓ_t ≥ L).
*Pairs (C,{t}).* k̃(t,y) = 0 for |t−y| ≤ ℓ_t/2, and ℓ_t ≥ c_κs; so |⟨T̃1_C,1_{{t}}⟩| ≤ C_κs^{−n}w_tσ(C∖{t}) ≤ C_κs^{−n}((ν×μ)({t}×(C∖{t})))^{1/2}(u(C)v(t)^{−1}w_t)^{1/2} ≤ C_κΛ(u(C)v(t)^{−1}w_t)^{1/2} by Lemma 4.1(b); sum by the Cauchy–Schwarz inequality and Lemma 2.1(b) for the tree of nodes.
*Pairs (C,C′°), C′° = C′∖{t′}.* Use (2.4) with 1_{B∖{t′}} in place of 1_B. A cell G ∌ t′ and the separated terms are treated as before. For the cell G ∋ t′ (G ⊂ C∩C′)
  |⟨T̃1_G,1_{G∖{t′}}⟩| ≤ u(G)^{1/2}(∫_G|T̃*1_{G∖{t′}}|²dμ)^{1/2} ≤ CΛ(u(G)v^{−1}(G∖{t′}))^{1/2} by (∗) with S = G.
The errors: (2.5) for T̃, with S′g = (Σē′²_{C′}1_{C′°}+Σē′_t²1_{{t}})^{1/2} (Burkholder for the filtration of the nodes, as in [A], 8.1); the probabilities are estimated for every single point, so atoms do not matter.
So N = ‖T̃‖ ≤ C_{κ,δ}Λ+(C_κδ^{1/p}+C₃ε_κ)N, and ‖T‖ ≤ N+C𝒜. *Corollary B17:* 𝒜 ≤ C sup‖T_{a,b}‖ ([A], Section 9), and for p = 2 t:locA(i) and Remark (1) of [A] hold for all pairs. ∎

*Plausibility:* for n = 1 and H this is Hytönen's theorem, for the vector of Riesz transforms arXiv:2612.32079. Numerically: Section 3; the quotient in (∗) stayed small in 60 optimized configurations with a very heavy atom (check_common_atoms). *Recommendation:* let somebody else check (∗) and Step 3; then B17(b) can be stated for all pairs, and the open item of the sheet is closed with the local tests.

## 7. The question of the sheet; not checked

**Sheet.** "For n ≥ 2 and arbitrary measures, whether indicators suffice in (a)": with global tests the answer is yes for all pairs ([A], Theorem 2); with the local tests 𝒯 of the sheet it is yes for pairs without common point masses (B17(b)), and for all pairs with R1. For one Riesz transform B18 still contains 𝒜_P.

**Not checked.** [A], Theorem 3 (Sections 5, 6) as such: I read it only for hidden uses of T and of the tests (its hostile audit is on record); t:locA(i) (black box); the preprints and papers beyond the quoted statements; whether 𝒜 follows from local quadratic tests (B8 deals with it). The numerical tests have no proof value.

## 8. Log
- 12:15 PT. Skeleton saved.
- 12:17 PT. B7 read completely; [A], Sections 2, 3, 4, 6, 7, 8 read line by line. Every use of the first integrals in (4.1), (4.2) of [A] traced: Lemma 4.3, (K3) in 7.2 and 7.3(i), 8.2 "Top", 8.2 (I) first case; nothing else. First derivation of B7.1, 2.1–2.4 (distances of the sets, number of cells, (2.5), three error terms, constants): **OK** (cosmetic: "three terms with separated sets" are four).
- 12:19 PT. [A], Section 5 read: abstract data only, no T. constructor_B3_v2.md compared with the version I audited: only F1–F4 of my report were inserted. B7.4 (α), (β), (γ) traced through B3_v2 (3.5, 7.2–7.4 incl. (7.9), n_R, (U), (V), last line): all outputs are on the tested cube; close pairs and top cubes redone for p = 2: **OK**. Sheet theorem t:locA(i): local tests, one-sided truncations, common atoms allowed, constant not explicit: gives the one-tailed A_2 conditions; with [A], Section 10, Remark (1): B17(b) **OK**.
- 12:20 PT. Literature: Hytönen, arXiv:1312.0843, Theorem 1.1 (n = 1, Hilbert transform, all pairs of measures): local tests + A_2 with holes, or global tests; arXiv:2612.32079, Theorem 1.1 (vector of Riesz transforms, common atoms allowed): local tests alone; arXiv:2612.37913: local quadratic tests, all p, same operators; its Corollary 5.5: general kernels, n = 1, p = 2, output on an enlarged interval, A_2 assumed; Sawyer, Shen, Uriarte-Tuero (arXiv:1305.5104, 1505.07816): general kernels in R^n, local tests, but with energy conditions (and weak boundedness). No contradiction with Grigoriadis–Paparizos (arXiv:2004.06207) and the example in 2612.37913: there one of the local tests fails or is not claimed.
- 12:23 PT. check_geometry.py: 400 random pairs of squares, three values of δ: identity (2.4) exact, all six distances as claimed (minimum 2.08, 2.08, 1.00, 1.00 times δs; cells 1.03 ηs; layers 1.93 δηs). check_local_plane.py gave ρ = 9.1 for the Beurling–Ahlfors kernel and 40 points: a possible hint against B17(b); check_local_beurling.py with ALL squares spanned by pairs of points (up to 35597): ρ <= 2.6, no growth from 10 to 60 points: the large value came from missing squares.
- 12:32 PT. check_common_atoms.py: with common points (27 of 40) ratio <= 3.8; the local form of Lemma 4.3 of [A] (R1, Step 1) holds in all tests. R1 (common point masses can be allowed in B16, B17) proved and written out. Lacey–Wick, Lemma 8.8 found (surgery for two weights). Report read once more.
- Finished Wed Dec 30, 12:32 PT 2026.
