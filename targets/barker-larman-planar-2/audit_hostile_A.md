Curated by Paata Ivanisvili

# N116, hostile audit A of `constructor_A.md`

**Object:** `targets/barker-larman-planar-2/constructor_A.md` (md5 b2d8467c4b6ea5c035b554d7821a1a6d) with `constructor_A2.md` (md5 6ad562e085db7346d10df98df710efd4).
**Claim:** uniqueness in the planar Barker–Larman problem fails: near the disc of radius √2 there is a centrally symmetric C^∞ convex body K with positive curvature, K ≠ Rot K (rotation by π/2), with ℓ_K = ℓ_{Rot K} on all tangent lines of the unit circle.
**Working time:** 21 December 2026, 22:50 PT to 22 December 2026, 01:05 PT. Of the `blind_*` files only `blind_statements_A.md` was read. The other hostile audit was not read.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 2 (reduction to an invariant graph of F_f) | **VALID** |
| Standard form, types, time reversal (2.1)–(2.8) | **VALID** |
| Lemma 4, drift (3.7)–(3.9), uniformity in δ | **VALID** |
| Gevrey calculus (G1)–(G7) | **VALID** (one misprint) |
| Lemmas 5, 6, window condition 𝖶 | **VALID** |
| Lemma 7 (stage lemma), all six steps | **VALID** |
| Lemma 8 (infinitely many stages) | **VALID** |
| Lemmas 9, 10, 11 (unperturbed separatrix) | **VALID** |
| Proposition 3, Section 9 (one f closes both loops; smooth gluing) | **VALID** |
| **Theorem 1 (uniqueness fails)** | **VALID** |
| Section 10 (numerical remarks) | reproduced; not used in the proof |
| Sections 11, 12, 14 (literature, sheet text) | **VALID WITH FIXES** (wording, Section 7 below) |
| Novelty | **NEW AS FAR AS WE CAN TELL** (Section 6) |

I looked for a fatal error in every step named in the task and found none. The proof is complete and uses only textbook tools; no computation enters it. The required fixes concern wording and one misprint.

**Beyond the claim.** The proof gives more than it states: with one change of notation it works near every disc of radius sec(πp/N), N ≥ 4 even, p odd. These radii are dense in (1,∞). So uniqueness fails in every C^k neighbourhood of every disc rB with r > 1, and also arbitrarily close to the unit disc itself, which is the setting of the last sentence of the source. Statement and proof are in Section 8. **This extension is mine and is not covered by the verdicts above; it needs its own check** before it is put on the sheet.

## 2. What was checked by hand, line by line

**Section 1 (Theorem 2).** x' = e^{iu}(−R + i(1+R')); ω' = (R'(1+R') − RR'')/(R² + (1+R')²), so |ω'| ≤ 0.22/1.62 < 1/2 and the tangent angle increases by exactly 2π. The disc |x| < 1.34 does not meet ∂K_R and contains 0 ∈ K_R, so B ⊂ int K_R. Endpoints: the point of L_v with s > 0 is x(v); the point x(θ) with θ + 2arctan R(θ) = v is (1 − iR(θ))e^{iv}, so it is the endpoint with s < 0. Formula (1.3) and the role of the two periods are right: f has period π/2, R has period π, and R(·+π/2) = R(·−π/2) is used once. D[R] = f for an invariant graph follows from F_f(u,R(u)) = (θ, R(u)+f(u)).

**Section 2.** (2.3): for ς = + the coordinate is y = −u, q = S−1; for ς = − it is y = u, q = 1−S; in both cases y' = y + k_ς(q'). Time reversal (2.5) exchanges ς and −ς because K_ς(t) = −K_{−ς}(−t). (2.7): the reversed curve is q = −w̃(N(y)) = −w̃(y) − φ(y), it moves away from 0. (2.8): differentiate. All right.

**Section 3.** d_k = μ_k² − λ^{k−1}(1−λ)² = (1−λ^{k−1})(1−λ^{k+1}); μ_k/d_k ≤ 1/(1−λ) ≤ 2/κ for k ≥ 2. In the norm ν = n/κ all constants are absolute, so ρ₀ does not depend on δ. The bound |𝒴₊ − 𝒴₋| ≤ Cκ|ζ|² has the extra factor κ because D₁ − D₀ has coefficients μ_k²c_k. c_ς = ς(1−λ)(1+λ)/(2(1+λ+λ²)) recomputed. a₁(x) = (1−λ)ζ𝔞(ζ) with 𝔞(0) = 2c_ς/κ → 2ς/3: real, of constant sign, never zero for small ζ. This is where K₊''(0) ≠ 0 enters, and it is the only place.

**Section 4.** (G1): i!(k−i)! ≤ k!. (G2): (k+1)t^k ≤ 1/(1−t). (G3): the point is m! Π i!^{m_i} ≤ k! for Σ i m_i = k; the counting argument is right. (G3'), (G4), (G5), (G6) follow. (G7): sup_t (2/t)^k e^{−2/(9t)} = (9k/e)^k ≤ 9^k k!. The width ϱ_* of the cut-off is absolute. No constant depends on δ, X or the stage.

**Section 5.** (5.1) holds uniformly in X because all functions are analytic functions of ζ = e^{−κx} and e^{25κ} ≤ 2. Lemma 5: ‖η_n‖ ≤ C‖s_n‖/(κζ) and ‖J_n‖ ≤ C‖s_n‖², since the integrand of (5.3) vanishes at its lower end. Lemma 6: dJ_n = −r_{n+1}dy' + s_n dy, so d(𝖤_{n+1} − 𝖤_n) = r_{n+1}dy' − r_n dy. 𝖶(ii) implies invariance of the arc and says in addition that no constant appears.

**Section 6, Lemma 7.** *Step 1:* c_E makes ∫b̂' = 0, so b̂ has compact support; |c_E| ≤ sup|E| because χ/a₁ has constant sign. *Step 2:* ν = 0 off supp b̂', and the diffeomorphism s ↦ s−1+ν maps [X+5.8, X+7.2] onto [X+4.8, X+6.2]; so the leaving curve is unchanged outside. *Step 3:* all three terms of (6.4) vanish off [X+4.8, X+7.2]; the integral is quadratic because its integrand vanishes at m̃(y). *Step 5:* the shift i → i+1 together with ψ(x+i+1) = ψ(x+i)+1+a₁(x+i) gives (6.9); with i = m+4 the argument of b̂' is x+m+5 and the factor a₁(x+m+4) cancels.
 The only terms *linear* in e are −c_E, 𝖫, and Σχ(x+m−X−1)(E(x+m)−E(x)). The last one is quadratic exactly because 𝖶(ii) has no constant. For 𝖫: ‖a₁‖·‖θ+ta₁‖·‖b̂''‖ ≤ Cκζ·ζ·Δ^{−2}·e/(κζ) = CζΔ^{−2}e. The powers of κ cancel; there is no hidden negative power of κ. All other errors are ≤ Λ^p e². *Step 6:* independence of the choice of n, smoothness at X+11.5, and 𝖶(ii) for the new window are right; (6.13) costs one more derivative, so the linear part of e' is Cζ Δ^{−4} e.

**Section 7, Lemma 8.** Recomputed: Σκ(1+κj)^{−2} ≤ 2; Λ_j ≤ Cδ^{−8}e^{12κj}; Λ_j^{p+1}e_j ≤ C_pδ²(δe^{12(p+1)κ})^j; ζ_jΔ_j^{−4} ≤ Cδ²e^{−2κj}. With e_{j+1} = δe^{−2κj}e_j the three inequalities hold for all j ≥ 0. There is no circularity: p and C_* come from Lemma 7, then N₀ = 8p+10, then δ. The factor e^{−κj²} beats every power of ζ_j = ζ₀e^{−10κj}, so the corrections are flat at P. The correction b̂_j depends only on the curve (not on Δ_j, e_j or N), as Section 9.4 needs.

**Section 8.** Lemma 9: the inductive step is right; single-valuedness of h_{i+1} follows from exactness of 𝔽̂*α − α on the cylinder. Lemma 10: Re τ runs from about ½log ρ₁ to τ₃ in n_T ≈ C/δ steps, the bound |P + sin 2y| ≤ C₁δ does not deteriorate because it is recovered from h₀ at every step, and the strip |Im τ| ≤ 4c₃ is never left. The numbers in Step 4 (−¼, −1.225, −1.7, ½log(3/4) = −0.144) fit. (c) follows from H_N(z_s) = H_N(0,0) and |∂_PH_N| ≥ c. (d): the constant is V₀(π/2) = 0. Lemma 11: the loss of radius t ≥ δ³ per step, n₀ ≤ δ^{−2} steps and ē ≤ δ³⁰ are consistent; the exactness relation is transported correctly.

**Section 9.** (9.1), (9.2): the left side of P carries φ₊ (arrival of the lower loop), the right side φ₋ (arrival of the upper loop). *Do the two loops disturb each other?* No. On each side of P one loop arrives and the other one leaves. The correction there is defined through a compactly supported change of the leaving curve, so the leaving loop is the unperturbed curve again for v ≥ 3δ⁶; and all its later corrections, on the other side of P, are computed from this unperturbed curve. So the two constructions do not refer to each other. (9.3), (9.4) and the gluing at 0 and π/2 are right. *Independent argument for the gluing:* near u = 0 both arcs of the graph of R lie in the local stable manifold of P for F_f, near u = π/2 both lie in the local unstable manifold of (π/2,1). F_f is a C^∞ map with a hyperbolic fixed point, so these manifolds are C^∞ graphs, and R is C^∞ there without (3.6).

## 3. Attempts to break the claim

1. *Zero mode.* A non-zero flux through the separatrix would make the correction impossible (b̂ would not have compact support). By exactness the flux is zero; numerically E(x+1+η) − E(x) + J vanishes up to 10⁻³⁶ for δ ≤ 0.2, and with relative accuracy 10⁻¹⁵ even for δ = 0.35 (4.4).
2. *Equal kinetic functions.* If K₊ = K₋ then a₁ = 0 and (6.2) breaks down, as it must. The proof really uses a₁ ≠ 0.
3. *Wrong phase.* If the datum E is moved by a non-integer amount in (6.2) the deviation doubles instead of decreasing (`d2_crosscheck.txt`). The integer shift 5 in (6.2) is essential and right.
4. *Smallness.* If e is not small compared with powers of κζ the scheme diverges (last run of `d1_multi.txt`). Lemma 7 has the hypothesis e ≤ cΛ^{−p}, and Lemma 8 verifies it at all stages, because e₀ is smaller than every power of δ.
5. *Loss of derivatives.* The constant in front of ζ grows from stage to stage (about 5, 5, 6, 9, 20, 43, 121 in the longest run) but ζ decreases by the factor 6 per stage there; the factors decrease. In the proof the growth is controlled by Δ_j^{−4}, polynomial in κj, against ζ_j, exponential in κj.
6. *Known theorems* that could contradict the claim: Section 5. No contradiction.

## 4. Own numerical experiments

Own code in `code_audit_A/` (C++ in 113-bit arithmetic, Python), written before the programs in `code_A/` were opened. Numerics are evidence only.

**4.1 Theorem 2 by geometry** (`a1_theorem2.py`). Six random bodies, 150 lines; chords found by root finding on the boundary curve. Always two intersections; endpoints as stated; the formula holds up to 1.6·10⁻¹⁵, the chord differences are of size 5·10⁻⁴.

**4.2 Signs, types, Lemma 4** (`b1_signs.cpp`). (2.3), (3.1), (3.5), (3.6), (2.7), Lemma 10(a), (9.3) and the directions of motion hold up to rounding for δ = 0.3, 0.1, 0.03, 0.003. The coefficients of 𝒴 stay below 1/3 and tend to those of arctan ζ; a₁/((1−λ)ζ) tends to ±2/3.

**4.3 Gevrey calculus** (`a2_gevrey.py`). The combinatorial inequality for all partitions of k ≤ 26; (G1)–(G4), (G3') on random functions in the extremal case of the hypotheses: ratios up to 0.998, never above 1.

**4.4 Splitting of the true separatrix** (`c1_split.cpp`). sup|rY'|·e^{π²/κ} lies between 1.0·10³ and 1.7·10³ (type +) and between 4.5 and 13 (type −) for δ from 0.35 to 0.15. For δ = 0.15: 7.58·10⁻¹² and 2.07·10⁻¹⁴, as in the claim. For δ ≥ 0.3, type +, the entries of `c1_split.txt` for the residual of 𝖶(ii) are large or undefined. I checked the reason (`c2_exactness.cpp`): there the leaving curve folds over the window and is not a graph; parametrised by its orbits it satisfies the exactness relation there too. This does not concern small δ.

**4.5 Linear part of one stage** (`d0_linear.cpp`). sup|E_new + c_E|/ζ_b for E = cos 2πx + 0.3 sin 2πx, e^{−κX} = 0.005 (types + and − agree in the digits shown):

| δ | 0.3 | 0.1 | 0.03 | 0.01 | 0.003 | 0.001 |
|---|---|---|---|---|---|---|
| ratio | 6.54 | 5.02 | 4.56 | 4.43 | 4.39 | 4.38 |

It converges as δ → 0. A hidden factor κ^{−1} would make it grow by the factor 300.

**4.6 Nonlinear stages for the true separatrix** (`d1_stages.cpp`; all orbits start on the leaving curve of (π/2,0), the splitting is measured on these orbits). ½·osc(E):

| δ, type; support at distance, window distance, cut-off width | start | 1 | 2 | 3 | 4 | 5 | 6 | 7 stages |
|---|---|---|---|---|---|---|---|---|
| 0.15, −; 3, 6, 0.4 | 3.3e−15 | 1.9e−16 | 2.0e−18 | 3.9e−21 | 1.9e−24 | 3.4e−28 | 2.2e−32 | 6.7e−37 |
| 0.15, +; 3, 6, 0.4 | 1.2e−12 | 6.5e−14 | 6.0e−16 | 1.8e−18 | 1.0e−20 | 2.8e−22 | 1.5e−22 | diverges |
| 0.12, +; 3, 6, 0.4 | 4.2e−16 | 1.8e−17 | 1.9e−19 | 5.1e−22 | 4.1e−25 | 2.4e−28 | 5.6e−32 | 6.8e−36 |
| 0.12, −; 3, 6, 0.4 | 7.1e−19 | 3.9e−20 | 5.3e−22 | 1.8e−24 | 2.1e−27 | 1.5e−30 | 4.4e−34 | rounding |
| 0.12, +; **5, 10, 0.2** (Lemma 7) | 4.2e−16 | 1.1e−17 | 3.3e−20 | 1.9e−23 | 7.3e−27 | | | |
| 0.12, −; **5, 10, 0.2** | 7.1e−19 | 2.3e−20 | 9.3e−23 | 4.8e−26 | 9.0e−30 | | | |
| 0.1, +; **5, 10, 0.2** | 1.4e−19 | 3.1e−21 | 1.2e−23 | 7.9e−27 | 3.2e−30 | | | |
| 0.1, −; **5, 10, 0.2** | 1.6e−22 | 4.5e−24 | 2.0e−26 | 1.7e−29 | 8.5e−33 | | | |

The factor of the first stage is 4.6 to 4.9 times ζ_b, of the second stage 5.0 to 6.2 times ζ_b (ζ_b = e^{−κx} at the correction). The relative zero mode of E is 10⁻⁷ to 10⁻¹⁵ as long as rounding does not matter. In the second row the relative displacement ν of (6.3) stays near 10⁻³ and the quadratic term takes over; at δ = 0.15 this datum is not small enough for the hypothesis e ≤ cΛ^{−p}. At δ = 0.12 the same loop goes through. This is the threshold behaviour that Lemma 8 excludes for small δ.

At first the fourth stage stalled; this was the resolution of my interpolation (`d1_resolution.txt`): with 60 and with 120 panels the same reduction is obtained.

**4.7 One f, both loops, final body** (`e1_body.cpp`). f carries corrections on both sides of P. The map F_f itself is iterated from ζ ≈ 5·10⁻⁵ near P. Inside the corrections the leaving curves are displaced (relative size up to 2·10⁻⁷), after them they agree with the unperturbed ones up to 10⁻³³. Then K is assembled and its chords are measured geometrically (δ = 0.12, where sup|R − R(·−π/2)| = 0.239 and ℓ_K varies by 5·10⁻³):

| stages on each side | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| sup over 36 lines of abs(ℓ_K(v+π/2) − ℓ_K(v)) | 6.8·10⁻¹⁴ | 1.9·10⁻¹⁵ | 1.6·10⁻¹⁷ | 3.7·10⁻²⁰ | 1.4·10⁻²¹ |

The remaining error sits only on lines that meet the place where the construction was stopped; on the other lines it is 10⁻³².

**4.8 Section 8** (`a3_section8.py`). With h₁ = ½P sin 4y − ςP³/6 (computed by hand) the defect of H₀ + δh₁ is O(δ³), and |P + sin 2y| ≤ 0.66δ on the strip |Im τ| ≤ 0.15 for δ = 0.2, …, 0.025.

**4.9 The constructor's table** (Section 10, item 3) is reproduced in order of magnitude with my code (`d2_crosscheck.txt`): type +: 7.6·10⁻¹², 6.0·10⁻¹³, 2.3·10⁻¹⁴, 2.3·10⁻¹⁶, 2.0·10⁻¹⁸. The differences come from the position of the cut-off.

## 5. Comparison with known theorems

I read the original paper [BL01] (the full text is available; see Fix 2).
- *Lemma 2 of [BL01]:* in a counterexample N(K₁) = N(K₂) is even, where N is the number of vertices of an inscribed polygon with edges tangent to the circle. Here both bodies pass through the four points √2e^{i(π/4+jπ/2)}, the vertices of a circumscribed square; N = 4.
- *The area argument (Rogers) in [BL01]:* the chord map permutes the lenses between ∂K₁ and ∂K₂ and preserves dθdr. Here there are four lenses of equal measure ∫₀^{π/2}(U−L)du, and the sign of ρ_K − ρ_{Rot K} alternates. ∂K ∩ ∂Rot K has exactly 4 points, the minimum allowed.
- *Theorem 1 of [BL01]* (constant chords): not concerned, ℓ_K is not constant (it varies by about δ²/3 in the example above).
- *Theorem 2 of [BL01]* (all distances in [1−ε,1]) and the theorem for two discs (Yaskin–Zhang): they need more lines than the tangents of one circle.
- *Sheet N116, items (1)–(3):* rotation number 1/4 with even denominator; near odd discs nothing is claimed. The numerical near-counterexamples of item (4) are of the same symmetry type.
- [BL01] remarks that Conjecture 2 is about the possible existence of more than one invariant circle of the chord map. The construction realises exactly this.

## 6. Source and literature

*Source.* I compared the quotation with the authors' preprint of [ANRY23], p. 22: Problem 5 and the sentence after it are quoted correctly. Theorem 1 answers the question asked: such bodies exist. The last sentence ("even in a small neighborhood of the unit ball") is not covered by Theorem 1, since its bodies are near √2B. It would be covered by the extension in Section 8. In [BL01] the statement is Conjecture 2 (all n ≥ 2, any inner body L). Theorem 1 disproves it for n = 2, already for L a disc.

*Searches (22 December 2026):* arXiv API ("Barker" and "Larman": 8 papers, none on two planar bodies; non-central sections; tangent chords; all titles of 12–22 December 2026 in five categories, in three of them only the latest 200); OpenAlex: all 25 papers citing [BL01]; Crossref and Zenodo; web searches with the features of the construction (a body and its rotation, radius √2, invariant curves of the chord map); the December 2026 list of the server that carries the manuscript on dimension three. Nothing on the plane was found. The two counterexamples of 2026 (n = 3, n = 4) compare a body with a ball, which is impossible in the plane. In October 2026 Fish, Ryabogin, Sun and Yaskin call the problem open "even in the plane".
 Related, not overlapping: arXiv:2611.16616 (invariant circles near a non-splitting separatrix) and A. Katok, R. Krikorian, Ergodic Theory Dynam. Systems 42 (2022), 1057–1097, assume that separatrices do not split; they do not construct such maps in the class F_f.

*Verdict:* **NEW AS FAR AS WE CAN TELL.** The DOIs of Fontich–Simó, Marco–Sauzin, [ANRY23] and [BL01] are right.

## 7. Required fixes (all minor)

1. Proof of (G7): "ϱe(1/z) ≥ 2/(9t)" must read "Re(1/z) ≥ 2/(9t)".
2. Section 12: "The original paper [BL01] was not accessible" should be replaced by a direct quotation: Conjecture 2 and Lemma 2 of [BL01]. The theorem disproves Conjecture 2 of [BL01] for n = 2 (L a disc); say so on the sheet.
3. Section 11: "our f is C^∞ and flat-perturbed at four boundary points" is inaccurate. f is not analytic at the places of the cut-off functions; these places accumulate at P, and f is C^∞ and equal to f₀ to infinite order there.
4. Section 11 and Section 14, "still open": say clearly that Theorem 1 concerns bodies near √2B, not near the unit disc. If the extension of Section 8 is confirmed, the items "pairs near discs of radius sec(πp/N), N ≥ 6 even, or sec β with β/π irrational" and "uniqueness near odd discs in general" have to be deleted.
5. Section 10, item 0: use the corrected statement of `constructor_A2.md`.

Optional, for the paper: (a) norms on ℝ in Lemma 7 are norms of functions extended by 0; (b) add the short argument for smooth gluing with the stable manifold theorem (Section 2 above); (c) say that K₊''(0) ≠ 0 is used only in (3.9).

## 8. Extension found in the audit (mine; to be checked by others)

Let N ≥ 4 be even, p odd, 1 ≤ p < N/2, β = πp/N, ω = 2π/N, T = tan β.

> **Theorem E.** For every k ≥ 2 and ε > 0 there is a convex body K with
> (1) e^{2iω}K = K, and ∂K is a C^∞ curve with positive curvature;
> (2) ‖ρ_K − sec β‖_{C^k} < ε, so B ⊂ int K if ε < sec β − 1;
> (3) ℓ_K(θ + ω) = ℓ_K(θ) for all θ, i.e. ℓ_K = ℓ_{K*} with K* = e^{iω}K;
> (4) K* ≠ K.
>
> **Corollary.** For every r ≥ 1, k ≥ 2 and ε > 0 there are two different centrally symmetric convex bodies K₁, K₂ with C^∞ boundaries of positive curvature, B ⊂ int K_i, ‖ρ_{K_i} − r‖_{C^k} < ε and ℓ_{K₁} = ℓ_{K₂}; K₂ is a rotation of K₁.

**Status: proof below written by the auditor, tested numerically, not independently checked.** For N = 4, p = 1 this is Theorem 1. If 4 | N then K = −K. If N ≡ 2 (mod 4) then K* = −K. For N = 6 this gives a body K ≠ −K near the disc of radius 2/√3, with symmetry of order three, whose two tangent chords in every direction have equal lengths.

*Proof of Theorem E.*
*Step 1 (geometry).* Let R > 0 have period 2ω and be close to T in C². As in Section 1.1 of the claim, x(u) = (1+iR(u))e^{iu} is a closed regular curve (2π is a multiple of 2ω) with positive curvature and total curvature 2π; it bounds a strictly convex body K_R with e^{2iω}K_R = K_R. The rotation e^{2iω} is not the identity, so the centroid of K_R is 0, an interior point; since |x(u)| > 1, B ⊂ int K_R. Formula (1.2) holds: ℓ_{K_R}(v) = R(v) + R(θ), θ + 2arctan R(θ) = v. Put g(S) = 2arctan S − 2β and D[R](u) = R(θ) − R(u), θ + g(R(θ)) = u. Take v = u + 2β = u + pω. As p − 1 is even, R(u+pω) = R(u+ω), so
ℓ_{K_R}(u+2β) = R(u) + R(u+ω) + D[R](u).
For R* = R(·−ω) = R(·+ω) we have K_{R*} = e^{iω}K_R and ℓ_{K_{R*}}(u+2β) = R(u+ω) + R(u) + D[R*](u), D[R*](u) = D[R](u−ω). So ℓ_{K_R} = ℓ_{K_{R*}} if and only if D[R] has period ω. If f has period ω and the graph of R is invariant under F_f(u,S) = (u − g(S+f(u)), S+f(u)), then D[R] = f.
*Step 2 (scaling).* Put c = 2/N, σ = c·sec²β, u = 2cũ, S = T + σq, f(u) = σf̃(ũ). Then f̃ has period π/2 and F_f becomes (ũ,q) ↦ (ũ − k₊(q+f̃(ũ)), q+f̃(ũ)), k₊(q) = g(T+σq)/(2c). Its inverse function is
K₊(t) = [tan(β+ct) − tan β]/σ = c^{−1}tan(ct)/(1 − T tan(ct)), K₊(0) = 0, K₊'(0) = 1, K₊''(0) = 2cT = (4/N)tan(πp/N) > 0.
K₊ is analytic for |t| < (π/4)(N−2p), and (π/4)(N−2p) ≥ π/2; k₊ is analytic for |q| < (N/2)cos β, and (N/2)cos β ≥ 1. Put K₋(t) = −K₊(−t). For N = 4, p = 1 these are the functions of the claim, with q = S−1.
*Step 3 (dynamics).* Sections 2–9 of the claim use K_± only through these properties: K_±, k_± are analytic near 0; K_±(0) = 0, K_±'(0) = 1; K₋(t) = −K₊(−t); K₊''(0) ≠ 0. Where they enter, for the checker: (2.3), (2.5), (2.7), (3.6), Lemma 10(a), (9.3): K₋(t) = −K₊(−t). Lemma 4: analyticity, K_±'(0) = 1, and K₊ − K₋ is even and O(t²). Lemma 5: analyticity of K, k. Lemma 6: nothing special. Lemma 7: only through Lemma 5, (5.1) and (3.9). Lemma 9: k_ς(δP) = δP + O(δ²) is a function of P alone (exactness). Lemma 10: K_±'(0) = 1. Section 9: (3.6) and (9.3). The property K₊''(0) ≠ 0 is used only in (3.9): now c_ς = ςK₊''(0)(1−λ)(1+λ)/(2(1+λ+λ²)) and 𝔞(0) → (2/3)ςK₊''(0). So Proposition 3 holds with f₀ = −δ²sin 4ũ and with constants that depend on (p,N) instead of absolute constants. It gives f̃ ∈ C^∞ with period π/2 and an invariant graph q = Q(ũ), Q ∈ C^∞ with period π, Q > 0 on (0,π/2), Q < 0 on (π/2,π), ‖Q‖_{C^k} ≤ C_kδ for small δ.
*Step 4.* R(u) = T + σQ(u/(2c)) has period 2cπ = 2ω, and its graph is invariant under F_f, where f has period cπ = ω. As δ → 0, R → T in C^k, so ρ_{K_R} → (1+T²)^{1/2} = sec β in C^k as in Section 9.5. By Step 1 (3) holds. R(ω/2) > T > R(3ω/2), so R ≠ R* and (4) holds. ∎

*Proof of the Corollary.* The numbers p/2^m, p odd, m ≥ 2, are dense in (0,1/2), so the radii sec(πp/N) with N = 2^m are dense in (1,∞); for these N the body K is centrally symmetric. Choose one with |sec β − r| < ε/2 and apply Theorem E with ε' < min(ε/2, sec β − 1). ∎

*Consistency.* ∂K and ∂K* meet exactly in the N points with u ∈ ωℤ. This is the minimum allowed by item (1) of the sheet. It also agrees with item (2) there: near a disc sec(πp₀/q)B, q odd, the pairs of the Corollary have N → ∞ boundary intersections as ε → 0.

*Numerical evidence.* Stages (`d1_other_discs.txt`) for the discs sec(π/6), sec(π/8), sec(3π/8), sec(π/10), sec(π/40), sec(9π/20): the same decay; the factor of the first stage is 4.6 to 4.8 times K₊''(0)ζ_b for all these discs, as (3.8) and (6.9) predict. Final bodies (`e1_body.txt`), 4 stages on each side:

| disc | radius | sup abs(ℓ_K(v+ω) − ℓ_K(v)) | sup abs(R − R*) |
|---|---|---|---|
| sec(π/6) | 1.1547 | 1.6·10⁻²² | 0.106 |
| sec(3π/8) | 2.6131 | 3.7·10⁻²² | 0.340 |
| sec(π/12) | 1.0353 | 9.3·10⁻²⁶ | 0.043 |
| sec(3π/10) | 1.7013 | 1.2·10⁻²¹ | 0.138 |
| N = 12, p = 3 | 1.4142 | 6.3·10⁻²³ | 0.080 |
| sec(5π/16) | 1.7999 | 1.3·10⁻²² | 0.097 |
| sec(21π/64) (near the odd disc of radius 2) | 1.9451 | 1.2·10⁻²⁵ | 0.028 |

## 9. Accepted wording for the sheet

*Status line:* "the plane: solved, uniqueness fails (our result below; verified by hostile audits and blind reconstruction)" — only after the other checks are complete.

```latex
\begin{theorem*}[the planar Barker--Larman problem: uniqueness fails]
For every $k\ge2$ and $\varepsilon>0$ there is a centrally symmetric convex body $K\subset\R^2$ with $C^\infty$ boundary of
positive curvature and $\|\rho_K-\sqrt2\|_{C^k}<\varepsilon$ such that $\ell_K(\theta+\frac\pi2)=\ell_K(\theta)$ for all
$\theta$, but $R_{\pi/2}K\ne K$. So $K_1=K$ and $K_2=R_{\pi/2}K$ are different convex bodies that contain the unit disc in their
interiors and have equal chords on every tangent line of the unit circle. The answer to the question in Problem~5 of
\cite{ANRY23} is yes, and Conjecture~2 of \cite{BL01} is false for $n=2$, already when the inner body is a disc.
\end{theorem*}
```

The "proof in brief" of Section 14 is accurate and can be used. "Novelty and credit": as in Section 14, and add that Barker and Larman themselves remark that the question is about more than one invariant circle of the chord map. "Still open" (without the extension): real-analytic pairs; pairs close to the unit disc or to other discs; a description of all pairs.

If Theorem E is confirmed, replace the theorem by the following one and reduce "still open" to: real-analytic pairs; a description of all pairs.

```latex
\begin{theorem*}[uniqueness fails near every disc]
Let $N\ge4$ be even, $p$ odd, $1\le p<N/2$. For every $k\ge2$ and $\varepsilon>0$ there is a convex body $K$, invariant under the
rotation by $4\pi/N$, with $C^\infty$ boundary of positive curvature and $\|\rho_K-\sec\frac{\pi p}N\|_{C^k}<\varepsilon$, such
that $K$ and $R_{2\pi/N}K$ are different and have equal chords on every tangent line of the unit circle. Consequently, for every
$r\ge1$, every $C^k$ neighbourhood of the disc $rB$ contains two different centrally symmetric convex bodies with the unit disc in
their interiors and with equal tangent chords. This answers Problem~5 of \cite{ANRY23}, also in every neighbourhood of the unit disc.
\end{theorem*}
```

## 10. Files

`code_audit_A/`: `dyn.hpp` (library), `a1_theorem2.py`, `a2_gevrey.py`, `a3_section8.py`, `b1_signs.cpp`, `c1_split.cpp`, `c2_exactness.cpp`, `d0_linear.cpp`, `d1_stages.cpp`, `d2_crosscheck.cpp`, `e1_body.cpp`, `run_all.sh` and the outputs `*.txt`. Compile with `g++ -O2 -std=gnu++17 -fext-numeric-literals … -lquadmath`.
