Curated by Paata Ivanisvili

# N141: second reader of the two improved bounds for bodies with d(K) ≥ 1−ε

Started 12:23 AM PT, 30 December 2026. STATUS: FINAL, 1:47 AM PT, 30 December 2026.
(B) = `n141_E_blind_reconstruction.md`, md5 1ed4a43b618116506ade5e5fe7475f43. (A) = `n141_E_audit_hostile.md`, md5 733b32366db4bd8b9310b2ae8b71776e, Section 4 (Theorem E⁺) and Section 5 (patch E1′ of Lemma E1 in `n142_A8_audit_hostile.md`, Section E, md5 042b0470735b576ba5428422efd953a4).

# Part I. The two proofs

## 1. Verdicts
| Item | Verdict |
|---|---|
| (B) L(K) ≤ 8(ln(em))^{153ε} for ε ≤ 2^{−60} | **VALID**, no fix needed (two remarks, Section 4) |
| (A) Lemmas F1, F2, F3, iteration (i)–(iv) | **VALID** |
| (A) Theorem E⁺ (1), (2), real and complex scalars, all Banach spaces | **VALID** (three small insertions, Section 4) |
| (A) patch E1′: Theorem E with the exponent 1280ε | **VALID** |
| Better text for a paper | the stage lemma of (B) with the theorem, the start and the end of (A); Section 5 gives the text that joins them |

## 2. (B), step by step
| Step | What I recomputed | Result |
|---|---|---|
| Step 0 | |v| ≤ 1 and Σb_j|v_j| ≥ 1−ε give Σ(|v_j|−b_j)² ≤ 2ε; zeros of b by compactness of K | correct |
| f | value 128ε and slope −16 at p from both sides; f' = −16+16(p−x) ≤ 0 since p ≤ 1; f(0) ≤ 128ε+8 ≤ 12 for ε ≤ 1/32 | correct |
| (F1) | f(|x|)−x²/(2ε) concave: second derivatives −16−1/ε, 0, −1/ε, the kink at 0 has the right sign | correct |
| (F2) | f(|y|) ≤ g(y)+½(1/ε+16)((|y|−p)_+)² in the three ranges; g(|y|) ≤ g(y) for y < 0 because the axis p−1 is ≤ 0; both excesses are ≤ |η|; −8h'² ≤ −4h²+8η² from ½(h+2η)² ≥ 0 | correct; the constant 1/(2ε)+16 is exact |
| Stage lemma, one step | only the unordered pair |x_j±h'_j| enters; −4E+(1/(2ε)+16)2εE = −3E+32εE ≤ −2E | correct |
| Stage lemma, sums | ΣE_i ≤ Φ/2 ≤ 6V, at most 6V^{−1/2} steps, cost ≤ (6V^{−1/2}·6V)^{1/2} = 6V^{1/4}; s²𝓜_{p−s} ≤ E ≤ V^{3/2} | correct; no step at all if E ≤ V^{3/2} at the start |
| 4.1 | a* = max(a_j,m^{−1/2}), factor √2, a_j² ≥ 1/(2m) | correct |
| 4.2 | 2^{12}V^{3/2} ≤ V^{5/4} iff V ≤ 2^{−48}; (5/4)^{10} = 9.313; 32 = (2^{60})^{1/12}; (11/12)·9.3 = 8.525; levels ≥ 0.593 | correct |
| 4.3 | ε^{−2}W^{3/2} ≤ W^{5/4} iff W ≤ ε^8; Lemma used with T = 1, s = ε, p−s = 1−17ε; J; 34/ln(5/4) = 152.4; √2·5·e^{34ε} ≤ 8 | correct |

## 3. (A), step by step
| Step | What I recomputed | Result |
|---|---|---|
| (P) | (D) with 1−ε and truncation give Σb_j|x_j(f)| ≥ (1−2ε)|b|², |x(f)| ≤ |b|; so ‖x(f)|−b|² ≤ 4ε|b|² | correct |
| F1 (1) | on L_p: T²−(ℓ^{p+1})² ≥ −(2T|δ|+δ²), since 0 ≤ ℓ^{p+1} ≤ T+δ; Σ_{U_p}π(β+δ)² ≥ (1−η)²‖β‖²; 9/16−1/16; L_p disjoint in S, π(S) ≤ Y/s; 2(TYQ/80)^{1/2} ≤ TY/4+Q/20; 0.45Q ≤ 2.25TY | correct |
| F1 (2) | β^p > s/2 on U_p ⊃ U_M; Eπ(U_M) ≤ 4Q/(Ms²); M ≥ 80T²/s² | correct |
| F1 (3) | g(r) = T²−2Tr, −r² is concave, non-increasing; every index of S is counted once (≤ s²/4 on leaving, ≤ δ² if overwritten); 1−0.075−0.25 = 0.675 | correct, also for complex scalars |
| F1 (4) | M+1 ≤ 80.5T²/s² because s ≤ T/2; (80.5·6)^{1/2} = 21.98; 0.675−22/52 = 0.2519 ≥ ¼ | correct (little room, but enough) |
| F2, F3 | D_T decreases by ≥ ¼sv, so the process ends; cost 52(80η²)^{−5/2}tρ^{1/4} ≤ η^{−5}tρ^{1/4} | correct |
| Iteration | V_{r+1}^{1/4} = V_r^{1/8}V_r^{1/4}; (iv) from V_0 ≤ 1/e | correct |
| (1), start | S_{i+1} needs an error > Λτ/25 both on and off S_i; π(S_{i+1}) ≤ (75η/τ)²π(S_i); S_25 = {ℓ < Λ} | correct |
| (1), end | V_{r_0} ≤ V_0/m < τ/m ≤ π_j; 1.1σ/ln(3/2) = 2.72σ ≤ 3σ | correct |
| (2) | errors > 1/12; (3/2)^i ≤ 6ln(e/A_j); final level ≥ ½T_i by Bessel; A_j ≥ a_j | correct |
| E1′ | Σ_{U_p}π|δ| ≤ ¼2^{−p/2}Y_p; product ≤ e^{0.427} ≤ 1.54; ½g(2B+|δ|) ≤ g(B)−B²+4T|δ| for B ≤ T/2; g(B) ≥ 7TB ≥ (7/8)β² if overwritten; (8/7)(8+5.6) = 15.54; growth ≤ sY/8; the cost estimate of E1 is not touched | correct |
| Order of the constants | η → σ → ε_0 → m, a → r_0, Λ → signs; no threshold depends on m. The conditions "η small" are very restrictive (2·75^{12.5}η^{5/4} ≤ η^{1/2} needs ε about 10^{−64}), harmless | correct |

## 4. Fixes
None is needed for the validity. *Insertions for (A), complete text:*
1. In (P) add: "For b = 0 take f = 0. For infinite b apply (D) to a finite part of b that carries all but ε|b| of its norm."
2. In F1 (1), after "The L_p are disjoint subsets of S and π(S) ≤ Y/s", add: "so Σ_{p<M}Eπ(L_p) ≤ Y/s, and Σ_{p<M}E‖δ^p‖² ≤ η²Q".
3. In F1 (4) replace "≤ D_T(w)−¼sY" by "≤ D_T(w)−(0.675−0.424)sY ≤ D_T(w)−¼sY".
*Remarks on (B):* it is written for real scalars and finite systems; both restrictions can be removed (Section 5). Remark 5.3 there (relation to the level game) is correct and should stay.

## 5. Recommended text for a paper: stage lemma of (B), frame of (A)
(A) proves more: the factor 1+Cε^{1/4}, all Banach spaces, infinite systems, complex scalars. (B) has the shorter and more transparent stage: one potential, one sign per step, no random walk, no factor η^{−5}. The following lemma replaces F1–F3; everything else of (A) stays.

> **Lemma S.** Let X be a real or complex Banach space, x_j ∈ X*, Σ|x_j(f)|² ≤ ‖f‖², (D) with the constant 1−ε, e := 2ε ≤ 1/32; a_j > 0, Σa_j² ≤ 1, ℓ_j(w) = |w_j|/a_j, M_t(w) = Σ{a_j² : ℓ_j(w) < t}. If t > 0, 0 < ρ ≤ 1 and M_t(w) ≤ ρ, there is F ∈ X with ‖F‖ ≤ 6tρ^{1/4} and M_{(1−17e)t}(w+x(F)) ≤ e^{−2}ρ^{3/2}.
> *Proof.* Dividing w and F by t we may assume t = 1. Use the proof of the stage lemma of (B) with e in place of ε, T = 1, s = e, and (P) in place of Step 0: for b_j = a_jh_j, h_j = (p−ℓ_j)_+ ≤ 1, there is f with ‖f‖ ≤ |b| = E^{1/2} and Σ(|x_j(f)|−b_j)² ≤ 4ε|b|² = 2eE. Real scalars: no change. Complex scalars: the numbers |w_j±x_j(f)|/a_j are now (A±B)^{1/2} with A = ℓ_j²+h'_j², |B| ≤ 2ℓ_jh'_j. The function G(r) = f(√r), r ≥ 0, is convex: it is C¹, equal to const−16(1−p)√r−8r on (0,p²), to (T−√r)²/(2e) = (T²−2T√r+r)/(2e) on (p²,T²), and 0 for r ≥ T². So G(A+B)+G(A−B) increases with |B|, and it is at most its value for |B| = 2ℓ_jh'_j, that is f(|ℓ_j+h'_j|)+f(|ℓ_j−h'_j|). So (F1), (F2) hold for the means over ±. ∎

*Changes in (A).* V_{r+1} := V_r^{5/4}, T_r := T_0(1−17e)^r, and V_0 ≤ min(e^8, 2^{−16}, 1/e_0), e_0 = 2.718…. Then e^{−2}V_r^{3/2} ≤ V_{r+1}, and
(ii) ‖F_{r+1}−F_r‖ ≤ 6T_rV_r^{1/4}, Σ_{r≥i} ≤ 12T_iV_i^{1/4}; (iii) unchanged; (iv) V_r ≤ V_0e_0^{−q} if (5/4)^r ≥ 1+q.
The start of (1) gives V_0 = κ^{50} = O(ε^{12.5}) ≤ e^8, that of (2) gives (96η)^{48}; both are enough. In (1) let r_0 be the least integer with (5/4)^{r_0} ≥ ln(em), Λ = (1−17e)^{−r_0} ≤ (1+Cε)(ln(em))^{170ε}, since 34·1.1/ln(5/4) < 168. In (2) (5/4)^i ≤ 5ln(e_0/A_j), so the final level is ≥ ½(ln(e_0/A_j))^{−170ε}.
> **Theorem (joint form).** For 0 < ε ≤ ε_0: ‖F‖ ≤ (1+Cε^{1/4})(ln(em))^{170ε} in (1), and (2) holds with γ = 340ε. In particular L(K) ≤ (1+Cε^{1/4})(ln(em))^{170ε} if d(K) ≥ 1−ε.

# Part II. Is L(K) bounded for d(K) ≥ 1−ε, or does the exponent Cε have to appear?
*(tags: [proved], [sketch], [heuristic])*

**Answer: not decided, also for small ε.** I found neither bodies with d(K) ≥ 1−ε and L(K) → ∞ nor a proof that L(K) stays bounded. What the ideas of (A) and (B) do say:

**1. For the method the order ε of the exponent is right [sketch].** Both proofs use only this: for every b ≥ 0 there is v ∈ |b|K with ||v|−b| ≤ η|b|, η² ≈ 2ε. So they are strategies in a *game*: the solver names β ≥ 0 and pays |β|, an opponent who sees the current x answers u with ||u|−β| ≤ η|β|, the solver takes x ± u, and he wants |x_j| ≥ a_j for all j. In this game the cost cannot be smaller than c(ln m)^{cε}. *Reason:* to raise mass from the level p−y to p without control of the signs one needs the energy ≈ 2py per unit of mass; the errors have 2ε times this energy, and this pays for pushing the same mass from p+ℓ down to p−y as long as ℓ ≤ cεp. So the opponent can keep masses W_r below the levels p_r = p_0(1−cε)^r; because of the cost (Cauchy–Schwarz) the solver can use up the reservoir at the level r−1 only if W_r ≳ εW_{r−1}². This allows about ln ln m levels. (Potentials and bookkeeping: notes, last section.) Better constants in (A) or (B) can therefore not give a bounded L(K).

**2. Bodies are not opponents of this kind.** In a body v_b depends on b only, not on x, and the solver knows all v_b beforehand. This difference is real: for small d(K) = c (rule of the game: |u| ≤ |β|, Σβ_j|u_j| ≥ c|β|²) the opponent can use levels p_r = (C'c)^r p_0 and forces the cost (ln m)^{log_2(1/(C'c))} [sketch], but L(K) ≤ Cc^{−6}ln(em) for all bodies (item (xviii) of the sheet, by random signs and duality). For d(K) near 1 no bound better than that of the game is known.

**3. The same question for boxes [proved].** Let Q = K° ⊃ B_2^m. Then 1/d(K) is the largest |b| of a box Π[−b_j,b_j] ⊂ Q, because max_{v∈K}Σb_j|v_j| = max_θh_K(θb); and by separation L(K) = sup_a min_σ max{Σa_j|y_j| : y ∈ Q, σ_jy_j ≥ 0 for all j}. So for small ε one asks: *must a symmetric convex Q ⊃ B_2^m that has in every orthant a point y with Σa_j|y_j| ≥ λ(ε) contain a box with |b| > 1/(1−ε)?* If one choice of signs serves for all b ≥ 0, then L(K) ≤ 1/(1−ε) (item (xvii)(b)); the difficulty is only that the signs of v_b change with b.

**4. Where an example could come from [heuristic].** Take functions on a product space, give every b ≥ 0 (depending on finitely many coordinates) a later coordinate of its own, and let this coordinate produce the sign θ_b and an error e_b, |e_b| ≤ η|b|, with conditional mean 0. The closed convex hull K of the normalized ±(θ_bb+e_b) lies in the unit ball and has d(K) ≥ 1−η²/2 for *every* rule b ↦ e_b [proved]. A good rule must guess from b where x has a small margin. This is not hopeless, because b shows the coordinates of the vectors that have pushed down the points which b repairs: *undo the last push and push the fresh points obtained in this way.* The solver can blur this history by repairing only small parts of the low set that could also come from other plays. I could not decide who wins; without atoms the question is exactly the value of this *information game*. The passage to R^m is a separate step, since for b that uses the finest cells no new coordinate is left.

**5. Consequences.** (a) L(K) ≥ 2 with d(K) ≥ 1−ε needs ln(em) ≥ e^{c/ε}, so no numerical search can find an example. (b) For general K nothing new follows for FD-Q3. (c) *Advice:* do not improve the constants of (A) and (B) further; study the information game: for an example first with a small fixed d(K) = c, where errors have energy ≈ |b|² and small shifts of the levels do no harm; for a proof with random signs and duality as in item (xviii).

Working notes (scheme for an example, its gaps, counter-strategies, sketch for point 1): `n141_E_second_reader_notes.md`; nothing there is claimed as proved unless marked.

**Not checked.** Points 1 and 2: the lower bounds for the game are sketches; the constants of the potentials were checked by hand and numerically. Items (xvii), (xviii) are quoted from the sheet, I did not check them. In Part I nothing was left out.
