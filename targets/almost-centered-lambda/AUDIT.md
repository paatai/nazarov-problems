Curated by Paata Ivanisvili

# AUDIT — target `almost-centered-lambda` (N029; 22 December 2026, PT)

Part 3 (question (a), fixed λ) stands first. Then Part 7 (question (b), the endpoint for balls in every dimension n ≥ 3, all functions), Part 6 (the same for n = 3, with another proof), Part 5 (question (b), the endpoint for balls), Part 4 (question (b), other bodies), and Parts 1 and 2 (question (b), the dependence on λ) as recorded at 03:10 PT.

## Part 3 (22 December 2026, 05:02 PT), question (a) for every fixed λ: VERIFIED — N029 is recorded as solved

M_λ is the almost centred maximal operator of a centrally symmetric convex body K ⊂ ℝⁿ, ε*(n,p,λ) the best constant in ‖M_λf‖_p ≥ (1+ε)‖f‖_p, f ≥ 0. c_p > 0 depends only on p.

| Statement (all n ≥ 1, all K, all λ ∈ (0,1], f ≥ 0) | Hostile audit | Blind reconstruction (level 1) | Sheet |
|---|---|---|---|
| **Theorem 1.** ‖M_λf‖_p^p ≥ (1 + c_pλ^{2max(p,4)})‖f‖_p^p, 1 < p < ∞ | VALID, no fix in the proof | VALID, own proof | (xiv) |
| **Theorem 2.** ‖M_λf − f‖_p ≥ c_pλ²‖f‖_p, p ≥ 4 | VALID, no fix in the proof | VALID, own proof | (xiv) |
| The same with 3 in place of 4: exponent 2max(p,3), and p ≥ 3 in Theorem 2 | checked line by line in the blind reconstruction, after the verdict | proved | (xiv), this form |

*Consequence.* For fixed λ and p the gain lies between two positive constants that depend neither on n nor on K (upper bound (p/(p−1))^{1/p} − 1: item (ix), `targets/uncentered-balls-sharp/`). No decay in the dimension. This is the question that the source leaves open in words ("we do not know what the true dependence should be", on n).

**Why "solved".** The source asks about n only; on λ it says that ε must in general tend to 0 and that its own argument is qualitative. The first point is answered for all λ, p, K. The second one is quantitative on the sheet (item (xii)), with the exact order for balls and every p ≠ n/(n−2). What is left are refinements, listed below.

### Files

| File | md5 | Role |
|---|---|---|
| `constructor_A3.md` | audited 7cc8df6bdaf0d8855328c33da5640236; now d60b0017c9ba31b3e5611780227d19e7 (errata appended) | constructor |
| `blind_statements_A3.md` | 1e7e5d3dc6c18f9e87b5fd43e2959bc5 | statements for the blind reader |
| `audit_hostile_A3.md` | 53803989e2fe7b60e0aa40b377e70928 (verdict 04:57 PT) | hostile audit |
| `blind_reconstruction_A3.md` | f072f0deea86882e6c51880692c18ef5 (proofs complete 04:44 PT, final 04:56 PT) | blind reconstruction, level 1 |

`code_audit_A3/`, `code_blind_A3/`: tests only (dimensions 1 and 2, cubes up to dimension 500).

### Checks

- **Hostile audit.** Every inequality derived again. No dimension-free maximal theorem for dilates of K is used, so the restriction p > 3/2 of those theorems plays no role; the quoted theorems are Stein's maximal theorem for the heat semigroup and Borell's lemma.
- **Blind reconstruction (level 1).** Complete own proofs from the statements. The route is the same (gain by a shift of the centre against the weight |∇u|^{p−1}; otherwise small oscillation and a continuous martingale); other proofs of the tools, and the wider range p ≥ 3. The reader disclosed that the statements file names the tools, and that he had seen the name of one program of the constructor.
- **Recorder.** He is the hostile auditor. He opened the blind reconstruction after his own verdict was saved, and read it line by line; no error. The proof on the sheet follows it.

### Fixes

None in the proofs. Credits, and the numbering of the item on the sheet (done; `constructor_A3.md`, errata).

### Known and new

Known: a gain for each n, by a compactness argument (source, Theorem 1 and Lemma 1); no decay for λ = 1 (item (vii), through Bourgain's theorem) and, for fixed λ < 1, for balls and cross-polytopes (item (viii)); the tools. New as far as we can tell: Theorems 1 and 2.

### Not on the sheet (one check only)

`audit_hostile_A3.md`, Section 8: if K contains the ball of radius ϱ in the normalization Cov = I, then λ can be replaced by min(1,λϱ). For balls this gives min(1,nλ²) as the exact joint order of inf‖M_λf − f‖_p/‖f‖_p, n ≥ 3, p ≥ 4. A second reader is needed. *Update (22 December 2026, 23:18 PT):* checked since then. The inradius form is Theorem 5 of `paper/almost-centered-lower-bounds`, and the joint order min(1, nλ²) for balls is Proposition 9.1 there (p ≥ 3, p > n/(n−2)); both paper audits found the proofs complete and correct.

### Open refinements

Sharp constants (cubes and n ≥ 2 for λ = 1; λ < 1); the order as λ → 0 (for balls it is known for all n and p, see Part 7) for bodies that are not ellipsoids what Part 4 leaves open; the best power of λ in bounds that are uniform in n (between 2 and 2max(p,3)).

## Part 7 (22 December 2026, 11:27 PT), question (b), balls in ℝⁿ, every n ≥ 3, the endpoint p = n/(n−2), all f: VERIFIED — addition to N029 (already recorded as solved)

M_λf(x) is the supremum of the means of f over the balls B(a,r) with |x−a| ≤ λr. A_rf(x) is the mean of f over B(x,r), F = M_λf, g = F−f. The constants C, c, c_n, c′_n > 0 depend only on n.

| Statement | Hostile audit | Blind reconstruction | Sheet |
|---|---|---|---|
| **Theorem.** n ≥ 3, p = n/(n−2): ‖M_λf‖_p^p ≥ (1+c_nλ)‖f‖_p^p for all 0 ≤ f ∈ L^p(ℝⁿ), 0 ≤ λ ≤ 1 | VALID | VALID, complete proof, **level 2** | (xvii) |
| **Corollary.** c′_nλ ≤ ε*(n,p,λ) ≤ (1+λ)ⁿ − 1: the order is exactly λ | VALID | VALID (upper bound quoted) | (xvii) |
| **Lemma 2 (peaks; Statement 1 of the blind reader).** δ > 0 1-Lipschitz, δ ≤ 12D on B(x,11D), 0 < ε ≤ ½: ∫_{B(x,3D)} (f−A_{εδ}f)₊δ⁻² ≤ Cε²D^(n−2)A_Df(x) + C∫_{B(x,11D)} gδ⁻² | VALID | VALID, own proof, level 1 | (xvii), Step 1 (2) |
| **Lemma 3 (additivity of the fluxes; Statement 2).** Y ⊂ B̄(x,d) finite, distances ≥ 2Lt, L = 2Λ+1, 0 < t ≤ d/(4L): A_{2d}f(x) ≥ c_*(t/d)^(n−2)Σ_Y(A_tf − A_tA_{Λt}A_{Λt}f)(y) − C_*d^(2−n)∫_{B(x,20d)} g·max(dist(w,Y),t)⁻²dw, c_*, C_* depending on n, Λ | VALID | VALID, own proof, level 1 | (xvii), Step 1 (1) |

*What it changes.* The status of N029 does not change (solved, question (a)). Question (b) is now answered for Euclidean balls and ellipsoids for all n and all 1 < p < ∞. The order of the gain as λ → 0 (n and p fixed) is 1 if n ≤ 2 or p < n/(n−2) (N023), λ if n ≥ 3 and p = n/(n−2) (this part), λ² if n ≥ 3 and p > n/(n−2) (Parts 1 and 2).

### Files

| File | md5 | Role |
|---|---|---|
| `constructor_A7.md` | audited 49e4e871a1845f16c71b81de3a4d41d0; now c5ba5d73c1d0bce38d76f43d49651b68 (errata appended) | constructor |
| `blind_statements_A7.md` | af4e133c7b3b7510d6e15a1663c762dc | statements for the blind reader |
| `blind_hints_A7.md` | fb9b27d2a2c14b3aebcba12fee400d3a | hints (level 2): main idea and order of the lemmas |
| `audit_hostile_A7.md` | c330041947894b283e6e743f20c35641 (final 10:41 PT) | hostile audit |
| `blind_reconstruction_A7.md` | d2e07de7ccaf7c9dd7887a55fb172c9a (final 11:20 PT; proofs on file at 10:58 and 11:12 PT) | blind reconstruction |

`code_A/endpoint_radial_general_n.py`, `code_A/lemmas_2_3_check.py`, `code_audit_A7/`, `code_blind_A7/`: numerical evidence only.

### Checks

- **Hostile audit.** Every step derived again, also Theorem 1 of Part 5, the only result that is used. No gap, no required fix. Numerical attack: the smallest value of (‖M_λf‖_p^p − ‖f‖_p^p)/(λ‖f‖_p^p) that was found does not tend to 0. Among all radial functions it is 1.9 to 2.4 for n = 4 and 3.6 to 3.9 for n = 5 (λ from 0.2 to 0.01). For two peaks (λ from 0.2 to 0.025) and for clusters of up to 27 peaks (λ = 0.1 and 0.05) it is about the same as for one peak.
- **Blind reconstruction.** *Level 1:* own proofs of the two lemmas, with other estimates for the walks (martingales and a direct estimate of the number of visits in place of the potential formula; for Lemma 3 no continuity argument). *Level 2:* the reader had no proof of the Theorem when he read the eleven hints, all at once, at 11:05 PT. This was 57 minutes after the start; the rules allow it after 60 minutes, and he disclosed it. The complete proof was on file at 11:12 PT. The notions of chain, height, floor and window, the stopping rules and the order of the sums are from the hints; the proofs of the lemmas are his. The region of a chain is defined in another way (errata, E5), and so are the levels at which chains start. No correction of the statements. Numerical checks of the walks for n = 3 to 6 agree with the two lemmas.
- **Recorder.** He is the hostile auditor. He opened the hints and the blind reconstruction only after his report was final, and read the proofs line by line; no error.

### Fixes

None required. Remarks: errata E1–E6 of `constructor_A7.md`.

### Known and new

Known: M₀ has no non-zero fixed point in L^p(ℝⁿ) for p = n/(n−2) (Korry); the upper bound; the tools (stopped random walks and the potentials of their occupation measures, Vitali's lemma, a stopping time selection as in the Calderón–Zygmund decomposition). New as far as we can tell (searches of 22 December 2026 in the audit and in the blind reconstruction): the Theorem; Lemma 2 in this form; Σφ_k^p ≤ CG (Proposition 7 of the constructor), a statement on M₀ alone.

### Open

Nothing for balls and ellipsoids if n is fixed. Constants were not computed, and the dependence of c_n on n was not studied. Other bodies at p = p₀(K): see Part 4.

### Sentences in papers that are no longer true

- **Settled (12:31 PT).** `paper/almost-centered-lower-bounds`, version 1, l. 838, open problem (2): "What is the order … It lies between λ² and λ … contains two partial results". Version 2 of this paper is final (26 pages): its Section 10 contains the Theorem (there Theorem 6) with a complete proof, and the open problem is restated for other bodies. The proof is that of `blind_reconstruction_A7.md`, Section 4, with one variant: in Lemma 10.4 (Lemma 3 of the constructor) the walk makes one jump of radius Λt near the points of Y, not two, with Λ ≥ 3 and L = Λ+1. A second reader checked the variant, its use in Lemma 10.5 and the whole section line by line (`AUDIT_paper_3.md` in the folder of the paper: no gap, four small fixes of the wording).
- *Not changed yet:* `paper/uncentered-maximal-dimension/main.tex`, l. 1315 (note of version 5.3): "for p = n/(n−2) its order lies between λ² and λ": it is λ.

## Part 6 (22 December 2026, 09:44 PT), question (b), balls in ℝ³, the endpoint p = n/(n−2) = 3, all f: VERIFIED — addition to N029 (already recorded as solved)

M_λf(x) is the supremum of the means of f over the balls B(a,r) with |x−a| ≤ λr; c, C > 0 are absolute constants.

| Statement (0 ≤ f ∈ L³(ℝ³), 0 ≤ λ ≤ 1) | Hostile audit | Blind reconstruction (level 1) | Sheet |
|---|---|---|---|
| **Theorem.** ‖M_λf‖₃³ ≥ (1+cλ)‖f‖₃³ | VALID | VALID, own proof | (xvii) |
| **Corollary.** c′λ ≤ ε*(3,3,λ) ≤ (1+λ)³ − 1: the order is exactly λ | VALID | VALID | (xvii) |
| **Lemma B (additivity of the fluxes at a point).** For the scales d₁ < d₂ < … with large ratios and separated points y ∈ Y_l ⊂ B(z,d_l) at which the means of f drop by a fixed factor from the scale s_l to a multiple of it, and near which g = M_λf − f is small in the sense ∫_{\|x−y\|<Cd_l} g·max(\|x−y\|,s_l)⁻² dx ≤ κ·s_l·A_{s_l}f(y): M_λf(z) ≥ cΣ_lΣ_y (s_l/d_l)A_{s_l}f(y) | VALID | VALID, own proof, explicit constants | (xvii), Step 2 |

*What it changes.* The status of N029 does not change (solved, question (a)). In question (b) the order for balls in ℝ³ is now known for every p: 1 for p < 3, λ for p = 3, λ² for p > 3.

### Files

| File | md5 | Role |
|---|---|---|
| `constructor_A6.md` | audited f5b0f688b465f863feb99e27c6d28351; now 9e9fde838f4bbb3908f272fec2037183 (errata appended) | constructor |
| `blind_statements_A6.md` | d17806daaf8e3bb534f2afddb9cabc4a | statements for the blind reader |
| `audit_hostile_A6.md` | bc62b992cffb1f4d34dc0fcb321d185c (verdict 09:32 PT, final 09:39 PT) | hostile audit |
| `blind_reconstruction_A6.md` | b0217aab9cc9c2bb26a430efb79d2123 (version of 09:29 PT, which the recorder read); final version c8f214543692ab1908faa137046a0094 (09:55 PT). It adds a summary, one remark, numerical checks and literature; the proofs, Sections 1–4, are unchanged (md5 of these sections in both versions: d2a4963d22b327f524f1a614e5e65aa1) | blind reconstruction, level 1 |
| `NOTE_endpoint.md` | 0fcc6fe6ad45249751074b32a8bde60e | note of the constructor on n ≥ 4; only heuristics there |

`code_A/lemma_B_walk_check.py`, `code_audit_A6/`, `code_blind_A6/`: numerical evidence only.

### Checks

- **Hostile audit.** Every step derived again, also the two results that are used (Theorem 1 of Part 5; the comparison with the heat semigroup of Part 3 for p = 3). No gap, no required fix. Numerical attack on the theorem among all radial functions: the minimum of (‖M_λf‖₃³ − ‖f‖₃³)/(λ‖f‖₃³) that was found stays between 0.5 and 0.71 for λ from 0.1 to 0.005.
- **Blind reconstruction (level 1).** Complete own proofs of the Theorem, the Corollary and Lemma B from the statements. Two earlier results are used as stated (Theorem 1 of Part 5; the comparison with the heat semigroup); the reader checked their proofs again for n = p = 3. The outline is the same (own scales, additivity, growth of the flux, packing), the steps are different: another walk with explicit constants, for which the lower bound of the occupation measure needs no continuity argument; a compactness argument for the oscillation condition in place of Lemma A; cells with a large g are treated with a maximal function and the square function; the packing inequality comes from integrating Lemma B over small balls, not from counting dyadic cubes. No correction of the statements. After the proofs were written down, the reader added numerical checks (`code_blind_A6/`: the probabilities and the density of the visits of the walk for up to 600 points; β/λ ≈ 39.4; a gain of at least 0.79λ in a family of radial functions) and a short literature search, which found neither the Theorem nor Lemma B.
- **Recorder.** He is the hostile auditor. He opened the blind reconstruction after his verdict was saved, and read it line by line; no error. So there are two complete proofs of the new part. The sheet gives the idea of the constructor's proof, with the walk of the blind reconstruction in Step 2.

### Fixes

None required. Remarks: errata E1–E7 of `constructor_A6.md`.

### Known and new

Known: M₀ has no non-zero fixed point in L³(ℝ³) (Korry); the upper bound M_λf ≤ (1+λ)³M₀f; the tools (stopped random walks and their potentials, Vitali's lemma, Littlewood–Paley theory, packing conditions of Carleson type). New as far as we can tell (searches of 22 December 2026 in the audit and in the blind reconstruction): the Theorem and Lemma B.

### Open

Nothing for balls (n ≥ 4: Part 7). The proof of this part uses p − 1 = 2/(n−2) > 1 in two places (`constructor_A6.md`, Section 7; `NOTE_endpoint.md`). Other bodies at p = p₀(K): see Part 4.

### Sentences in papers that become incomplete

- `paper/almost-centered-lower-bounds`, version 1, l. 838 (open problem (2)): "What is the order … It lies between λ² and λ … contains two partial results": the order is λ (Part 7). Settled in version 2 of the paper, see Part 7.
- `paper/uncentered-maximal-dimension/main.tex`, l. 1315 (note of version 5.3): "for p = n/(n−2) its order lies between λ² and λ".

## Part 5 (22 December 2026, 06:36 PT), question (b), balls, n ≥ 3, the endpoint p₀ = n/(n−2): VERIFIED — partial

F = M_λf, g = F−f, b(x,r) = |𝕊^(n−1)|⁻¹∫_{r/e<|y−x|<r} f(y)|y−x|⁻² dy. All constants depend only on n.

| Statement (0 ≤ f ∈ L^(p₀)) | Hostile audit | Blind reconstruction (level 1) | Sheet |
|---|---|---|---|
| **Theorem 1.** For 0 ≤ λ ≤ λ₀ there is β, cλ ≤ β ≤ Cλ, with b(x,er) ≤ C(r/R)^β b(x,R) + C∫_{r<\|y−x\|<R} g\|y−x\|⁻²(r/\|y−x\|)^β dy, R ≥ e²r | VALID | VALID, own proof | (xv), Step 1 |
| **Corollary 2.** sup over balls of (r^(n−2)·mean of f)^(p₀) ≤ C(‖M₀f‖^(p₀) − ‖f‖^(p₀)) | VALID | VALID, own proof | (xv) |
| **Theorem 3.** f radial and non-increasing: ‖M_λf‖^(p₀) ≥ (1+cλ)‖f‖^(p₀), 0 ≤ λ ≤ 1; the order λ is best possible in this class | VALID | VALID, own proof | (xv) |

*What it changes.* The status of N029 and the bounds for general f do not change: at p₀ the gain lies between cλ² and Cλ. New is that no radial non-increasing function can give a smaller order than λ, and that the absence of fixed points of M₀ in L^(p₀) is quantitative.

### Files

| File | md5 | Role |
|---|---|---|
| `constructor_A5.md` | audited 517fba90e3e18bc59567064b1558daa2; now 256d344576c72dc54600d7a35d55368a (errata appended) | constructor |
| `blind_statements_A5.md` | a0a30f85a8c95f56cdc641a9ac390b88 | statements for the blind reader |
| `audit_hostile_A5.md` | f2bb26d7cf2331c67b96b6a670d6b8cf (final 06:20 PT) | hostile audit |
| `blind_reconstruction_A5.md` | d595e314f3527de88c3adb059b300dee (proofs complete about 06:00 PT) | blind reconstruction, level 1 |

`code_audit_A5/`, `code_blind_A5/`: numerical evidence only.

### Checks

- **Hostile audit.** Every step derived again; no gap, no required fix. The two steps that the constructor marked as critical (the sign of 𝖫ψ near the lower end; the lower bound for F on the whole range of scales) are complete.
- **Blind reconstruction (level 1).** Complete own proofs from the statements. *Theorem 1:* the same idea with another ball and a change of measure. *Corollary 2:* another choice of the radius. *Theorem 3:* a different proof, by the inequality ∫a^q(a″−γa′)⁻ ≤ C∫a^q(a″−γa′)⁺ for smoothed functions of log|x|, γ = n−2, q = 2/γ.
- **Recorder.** He is the hostile auditor. He opened the blind reconstruction after his own report was final, and read it line by line; no error. The proof on the sheet is the constructor's, shortened.

### Fixes

None required. One cosmetic number (E1 of the errata).

### Known and new

Known: no non-zero fixed point of M₀ in L^(p₀) (Korry; Zbarsky for all bodies); the monotone flux of superharmonic functions; the upper bound M_λf ≤ (1+λ)ⁿM₀f. New as far as we can tell: Theorem 1, Corollary 2, the lower bound in Theorem 3.

### Not on the sheet

- Blind reconstruction, Remark 6.1: for every radial f, without monotonicity, ‖M_λf‖^(p₀) − ‖f‖^(p₀) ≥ cλ‖φ∗u‖^(p₀), u(t) = e^((n−2)t)·f(e^t), φ a fixed kernel. One proof, read by the recorder.
- Audit, Section 7: two remarks for further work. (a) Theorem 1 gives the factor λ on every long range of scales with nearly constant flux; so the missing step for general f is needed only for λ = 0. (b) A balance inequality between −Δf ≥ 0 and −Δf ≤ 0 at the exponent p₀. One check only.

### Open

Question (b), balls, n ≥ 4, p = n/(n−2), general f: solved, the order is λ (Part 7; for n = 3 also Part 6, which contains the additivity of the fluxes of several poles that was missing here).

## Part 4 (22 December 2026, 06:53 PT), question (b) for bodies other than balls: VERIFIED — addition to N029 (already recorded as solved)

M_λ, ε*_K(p,λ) as below; p_0(K) ∈ (1,∞] is the supremum of the exponents p with ε*_K(p,0) > 0, the critical exponent of the centred operator (N023). 𝒮_K: all 0 ≤ F ∈ L¹_loc with A_rF ≤ F a.e. for every r > 0; F̂(x) = lim_{r→0}A_rF(x).

| Statement | Hostile audit | Blind reconstruction (level 1) | Sheet |
|---|---|---|---|
| **Theorem 1.** ∂K ∈ C³, p > p_0(K): cλ² ≤ ε*_K(p,λ) ≤ Cλ², 0 < λ ≤ 1 | VALID | VALID, own proof | (xvi) |
| **Theorem 2.** K a polytope, p > p_0(K): cλ² ≤ ε*_K(p,λ) ≤ Cλ² log(2/λ) | VALID | VALID, own proof | (xvi) |
| **Proposition 3.** (a) F̂ exists everywhere, A_rF ≤ F̂; (b) ∂K ∈ C³: M_λ(F^θ) ≤ (1+Cλ²)F̂^θ; (c) polytopes: λ² log(1/λ) | VALID | VALID, own proof | (xvi), (b) with proof |
| p < p_0(K): no decay | VALID | VALID, own proof (Jensen) | (xvi) |
| p = p_0(K) < ∞, and other bodies for p ≥ p_0(K): between λ² and λ | VALID (uses N023 at p = p_0(K)) | not in the statements | (xvi) |

*Limits.* The statements for p > p_0(K) are empty if p_0(K) = ∞: this is so for n ≤ 2, and for n ≥ 3 it is not known whether it can happen. The value of p_0(K) is not known for any K with p_0(K) > n/(n−2).

### Files

| File | md5 | Role |
|---|---|---|
| `constructor_A4.md` | audited ea1641d0172aafbf69b53a937e2ee4a0; now 4460088d6bce4118b809ee8c16002331 (errata appended) | constructor |
| `blind_statements_A4.md` | ac9f9a4f70c10153f38b265407cf0956 | statements for the blind reader |
| `audit_hostile_A4.md` | cd81ce2760cf92b8a0bcd52581743323 (verdict 05:30 PT) | hostile audit |
| `blind_reconstruction_A4.md` | 36c071e417c33377c25db4029ee4360b (final 06:48 PT) | blind reconstruction, level 1 |

`code_audit_A4/`: numerical evidence only.

### Checks

- **Hostile audit.** Every inequality derived again, also the lower bound of the first file. No gap. Two fixes of wording (below).
- **Blind reconstruction.** Complete own proofs; the reader opened only the statements file and the rules. The same idea (increasing bodies, Green's formula with a function U ≥ 0 that vanishes on the boundary, strict concavity of t^θ), carried out differently: the family starts from (1−2λ)K, so the speed of the boundary is at least cλ; an explicit smooth function U for polytopes, with a separate estimate of thin strips near the edges; Theorems 1 and 2 through weak limits of measures and upper semicontinuity instead of compactness in L¹_loc. No correction of the statements.
- **Recorder.** He is the hostile auditor. He opened the statements file and the blind reconstruction after his verdict was saved (05:30 PT), and read the final version of the reconstruction line by line; no error. The proof for bodies of class C³ on the sheet follows it.

### Fixes

W1: say that the statements for p > p_0(K) are empty if p_0(K) = ∞. W2: justify the gain at every p < p_0(K) (Jensen's inequality, blind reconstruction, Step 0; also in N023) and the failure at p = p_0(K) (N023). Both are on the sheet and in the errata of `constructor_A4.md`.

### Not on the sheet (one check only)

`audit_hostile_A4.md`, Section 4: A1 (the logarithm is sharp for the sweeping argument, not for the theorem), A2 (p_0(K) < ∞ for bodies close to an ellipsoid), A3 (for n ≥ 3, p_0(K) = ∞ if and only if 𝒮_K contains only constants; this uses a bound that the record of N023 marks as read only). Numerically p_0 ≤ 4.9 for the cube in ℝ³ (|x|^{−β} ∈ 𝒮_K for β ≤ 0.62). *Update (22 December 2026, 23:18 PT):* A2 has been checked since then: it is Remark 8.6 of `paper/almost-centered-lower-bounds`, complete and correct according to both paper audits. A1 and A3 still have one check only.

### Open

Whether the logarithm is necessary for polytopes; p > p_0(K) for bodies that are neither of class C³ nor polytopes; the order at p = p_0(K); the value of p_0(K).

## Parts 1 and 2 (22 December 2026, 03:10 PT), question (b): VERIFIED

M_λ is the almost centred maximal operator of a centrally symmetric convex body K, ε*(n,p,λ) the best constant in ‖M_λf‖_p ≥ (1+ε)‖f‖_p, f ≥ 0.

| Statement | Hostile audit | Blind reconstruction (level 1) | Sheet N029 |
|---|---|---|---|
| **Theorem 1.** For all n ≥ 1, 1 < p < ∞ there is c(n,p) > 0 with ‖M_λf‖_p^p ≥ (1+cλ²)‖f‖_p^p for every K, 0 < λ ≤ 1, 0 ≤ f ∈ L^p | VALID, no fix | VALID, own proof | (xii) |
| **Theorem 2.** Balls, n ≥ 3, p > n/(n−2): c₁λ² ≤ ε*(n,p,λ) ≤ c₂λ² | VALID, no fix | VALID, own proof | (xii) |
| **Proposition 3.** Balls, n ≥ 3, p = n/(n−2): cλ² ≤ ε*(n,p,λ) ≤ (1+λ)ⁿ−1 | VALID, no fix | VALID | (xii) |
| **Theorem S.** n ≥ 3, f ≥ 0 superharmonic on ℝⁿ: t ↦ t^{n/(n−2)}·\|{f > t}\| is non-increasing on (0,∞) | VALID; one credit required | VALID, different proof | (xiii) |
| **Corollary S1.** Equilibrium potential u of a bounded smooth Ω: ∫_{∂Ω}dS/\|∂_νu\| ≥ (n/(n−2))\|Ω\|, equality for balls | VALID | VALID (even pointwise on ∂Ω) | (xiii) |
| **Corollary S2.** The same monotonicity for every 0 ≤ f ∈ L¹_loc with M₀f = f a.e., every K | VALID | VALID | (xiii) |

Together with the theorem of N023 (λ = 0; p < n/(n−2) or n ≤ 2; constants independent of K) the order of ε*(n,p,λ) as λ → 0 is known for balls, and for the constant that serves all K at once, for every p ≠ n/(n−2): it is 1 if n ≤ 2 or p < n/(n−2), and λ² if n ≥ 3 and p > n/(n−2).

## Files

| File | md5 | Role |
|---|---|---|
| `constructor_A.md` | 69b2b2d989201ca1b0866fe9699d1fbf | constructor A (audited version, unchanged) |
| `constructor_A2.md` | audited c7aa0fd1e00d33cff2331ecab8c07106; now d4b5c6be292c902ff8e4a7618628f2b0 (errata appended) | constructor A, addendum: Theorem S |
| `audit_hostile_A.md` | e8f93076596e2ba6e2816717595e7678 (file of 02:49 PT, with the verdicts); final 8a1c8e808784e80befe6c9905ea6d54e (later changes: optional remarks only) | hostile audit of `constructor_A.md` |
| `audit_hostile_A2.md` | 2de961826423d0c9d50bc4027509a00b (file of 02:49 PT, with the verdicts); final 3c9154f4e91d284082353a29af193511 (later changes: optional remarks only) | hostile audit of `constructor_A2.md` |
| `blind_statements_A.md`, `blind_statements_A2.md` | 635b6c82e1e93f52c9d1ca60e252fab5, 55c8d23f207d592f5e3977691c653451 | statements for the blind reader |
| `blind_reconstruction_A.md` | 0856a143f4ceba0744a13f61ea265c67 (02:04 PT) | blind reconstruction, level 1 |
| `blind_reconstruction_A2.md` | 027ae05daff11e8970343b235cda51e8 (02:05 PT) | blind reconstruction of Theorem S, level 1 |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical evidence only.

## Checks

- **Hostile audit** (auditor different from the recorder): every inequality derived again; no gap; no required fix for Theorems 1, 2 and Proposition 3. For Theorem S one credit: the sharp inequality |∇N|² ≤ ((n−2)/n)N in Step 1 is due to V. G. Tkachev (2005).
- **Blind reconstruction** (level 1: complete own proofs from the statements alone). *Theorem 1:* another one-scale lemma (shifts of the centre gain cλr in the mean by telescoping, the averages lose only Cr² by duality with a cut-off function) and another summation over the levels. *Theorem 2:* a more general upper bound, M_λ(u^α) ≤ (1+Cλ²)u^α for every positive superharmonic u and 0 < α < 1 (Poisson kernel and Hölder's inequality). *Theorem S:* a two-point maximum principle for the torsion function and the equilibrium potential; it gives a pointwise form of S1.
  Disclosure of the reader: before this task he had seen, for other tasks, three dated lines of the openness file and one paragraph of a sweep report on λ = 0; nothing of them is used, and they contain nothing on the order in λ.
- **Recorder** (third reader): read all four reports and derived the proofs of both sides again: Lemma 1, Theorem 1, Theorem 2, Proposition 3, Theorem S (constructor), and the local lemma, the summation and the lemma on u^α (blind). No error found. The bibliographic data and the statements of the two new references (Tkachev; Błocki–Zwonek) were checked in the sources.

The sheet gives the idea of the blind reader's proof of the lower bound, his proof of the upper bound (nearly complete), and the idea of the constructor's proof of Theorem S.

## Fixes

Only the credit in Step 1 of the addendum: appended as an erratum to `constructor_A2.md`, and given on the sheet.

## Known and new

Known: a constant larger than 1 for every λ > 0, by a compactness argument (source, Theorem 1); fixed points of M₀ and their exponents (Korry; Martín–Soria; Zbarsky); λ = 0 (Zbarsky for n ≤ 2; N023); the upper bound in Proposition 3 in substance; Tkachev's inequality; the planar analogue of Theorem S (Błocki–Zwonek 2015). New as far as we can tell: Theorems 1 and 2; Theorem S and Corollaries S1, S2 for n ≥ 3.

## Not claimed

The dependence of the constants on n and p; the exact order at p = n/(n−2); sharpness of λ² for bodies that are not ellipsoids. Theorem S has no consequence for the order at p = n/(n−2).
Additions of the auditor (`audit_hostile_A.md`, Section 5: an explicit constant for λ → 0; other bodies; heuristics for the endpoint) were not checked by a second reader and are not on the sheet.

## Open (N029 as of 03:10 PT; for question (a) see Part 3, for balls and p = n/(n−2) see Part 7)

Question (b): balls, n ≥ 3, p = n/(n−2), between λ² and λ (heuristics and numerics of three readers suggest λ); bodies that are not ellipsoids, n ≥ 3, large p; the joint dependence on n and λ. Question (a): see `targets/uncentered-balls-sharp/AUDIT.md`.

Recorded on the sheet N029, items (v), (xii), (xiii), head line, "Still open" and credits, at 03:04 PT. The sheet was corrected where it still called a quantitative lower bound as λ → 0 open.
