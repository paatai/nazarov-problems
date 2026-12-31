Curated by Paata Ivanisvili

# Hostile audit of n131_PR_audit_version/POINT_REFLECTION_FINAL_A.md (Theorem P, Theorem J+)

Started 2026-12-30 15:25 PST. Audited file: md5 f6517e61ac3970ec4e94dd1fd7cb1903. Quoted: weighted_reflection.md, md5 0d27366179c889d2b504cb741b2d4ad6 ([W]; Theorem Rw is taken as a black box). limit_theorem.md ([L]) is not in the folder and was not read. No blind report was opened. Disclosure: I wrote other checks of N131 (blind reconstruction of file E1, hostile audit of LOCAL_NOISE_E).

## Verdict (kept up to date)

| statement | verdict |
|---|---|
| **Theorem P, (1.1)** | **VALID WITH FIXES** (I1: one s(t) for right and left mirrors) |
| Theorem P, second sentence; Remark | VALID (with I1) |
| Section 2: 𝒦_R, e_R, their properties | VALID WITH FIXES (I2, wording) |
| **Theorem J⁺ (a), (b), (c)** | **VALID**, given Theorem P |
| Corollary | VALID WITH FIXES (I3) |
| Example (1), summary in MAIN_READY | Example: right if both conditions are read together; summary: FALSE as worded for x_1 > 0 (I4) |
| Section 4 | right up to I5, I6 |

All five points of attack hold (table and D1). No counterexample. Everything is relative to Theorem Rw.

## First pass (saved early)

Every case of Sections 1–3 derived again; no wrong step found. Points to settle:
 - P1. Theorem P uses right- AND left-admissible mirrors for the same t. Theorem Rw, applied to S and to −S, gives two subsequences and two numbers s(t), s′(t). One needs the same s(t) (by (1.5) of [W] different s cost e^{C√(s′−s)·t}, not e^{o(t)}).
 - P2. Summary in MAIN_READY and Example (1): "far end q ≤ ½+x_1 forces no additional weight" needs also q ≤ ½−x_1 (otherwise e_R ≠ 0).
 - P3. "every chain is finite" (e_R): there are stationary chains s = k/2; wording.
 - P4. Remark 4(4): with ϱ = 0 the range |x_1| ≤ ½ contains the end points; a finite 𝒦_R exists only for |x_1| < ½.
 - P5. Corollary: the Remark in Section 1 must be applied to S = T, ℓ = 0 (the weights ℓ_{x_1} change with x_1).

## Numerical tests (code_n131_PR_hostile/; floating point / high precision, no part of a proof)

Tool: p_x(e)² = sup{|F(x)|² : F ∈ PW_{tΣ}, ∫_{ℝ∖S}|F|²e^{−2πtℓ} ≤ 1} = K(x,x)+⟨…(1−√g K √g)^{−1}…⟩ (g = 1 on S, 1−e^{−2πtℓ} on the support of ℓ), Nyström method in multiple precision; the exponent is the fitted slope of log p_x²/(2π) in t. Validation: known values (S or Σ an interval) are reproduced up to oscillations O(1/t). *Warning:* the Gauss rule needs (eκ/4n)^{2n} ≪ e^{−2πtA}, κ = π·hull(Σ)·t·length; my first two runs violated this and were discarded.
 T1 (t2.py). Theorem P, ℓ = 0, S = [−½,½]: here EVERY interior x_1 is allowed, so A_x(S,Σ) ≤ |Σ|u_S(x) is claimed up to the end points. Eight sets Σ with 2–4 components (gaps 0.02–2), eight points x up to distance 0.001 from the end, t = 16…48: exponent/bound ≤ 0.84. No violation.

 T2 (t3.py). Theorem J⁺ for four sets T with 3–4 components (K; N on none, one or both sides; far components with (p,q) = (.5,.8); (.4,.6) and left (.5,.9); (.36,.5) and (1,1.3); (.7,1.2)) and five partners T′, |T′| = 1, with 1–3 components. β_i := the largest true exponent on K_i (the sharpest allowed choice). True exponent/bound: (a) at five points |x_1| ≤ 1/6: ≤ 0.88; (b): ≤ 0.25; (c) at x = ±.3, ±.42, ±.48: ≤ 0.71. The largest values occur for T′ = interval, where A_x = u_T(x). No violation. (A first run gave quotients 1.02 and 1.01; the cause was a test point on a quadrature node, NaN, which removed a weight. Repeated with other points.)
 T3 (t4.py, t4b.py). Theorem P with a weight: S = K or K∪[.55,.7], x_1 = 0, ±1/6, ℓ = ℓ_{x_1} of (2.1) for one far component (p,q) = (.5,.8) or (1,1.3) with β = .15 or .45; four partners with 1–3 components (96 cases). Exponent/(|Σ|u_S(x_1)+E_{x_1}ℓ): ≤ 0.89 for two or three components. For Σ = one interval the bound is attained: quotient 1.005 for t = 7…15, 0.993 for t = 14…26, 0.996 for t = 24…40, so the excess is an effect of small t. With the weight on the far component only (not admissible, so not covered by Theorem P) I found no violation either: the extra weights are needed for the proof; the tests do not show that they are needed for the statement.

## Table: step – what I checked – result

| step | what I checked (derived again) | result |
|---|---|---|
| Sect. 1, "right-admissible" = (i), (ii) of Rw | x = 2c−z: z ∈ S ⇒ 2c−z ∈ S is (i); ℓ(z) ≤ ℓ(2c−z) off S is (ii); points of S allowed in both places | right |
| left-admissible mirrors, same t and s | Rw for −S gives another subsequence and another s(t) | issue I1 |
| (1.2) | finitely many steps, each e^{o(t)}, intermediate points bounded because mirrors are; ℝ∖S_s ⊂ ℝ∖S | right |
| determinant argument | D1 below | right; no maximum property of x_1 is used |
| (1.1), limit s_0 → 0 | ‖F‖_s ≤ 1 from ℓ_s ≥ ℓ, S_s ⊃ S; x_1 interior, ℓ_s → ℓ a.e. | right |
| second sentence | p_{s,x}(e) ≤ e^{o(t)}p_{s,x_1}(e); the way may lead through S and through ℝ∖S | right |
| 𝒦_R exists | window [max(s,2/3), s+½−x_1] is non-empty since 1−2x_1 ≥ 2/3; for x_1 = 1/6, s = 1/3 it is the single point 2/3; after that finitely many k with spacing ≥ 1/3 | right |
| e_R | k−s ≤ s for s ≥ k/2; two steps lower s by 0 or by at least the smallest positive difference in 𝒦_R; e_R ≤ B_R | right; stationary chains: I2 |
| semicontinuity | b, B, e are defined by closed conditions (except at s = 0, which belongs to K) | right |
| (3.1), (3.2), (3.3) | all 4+4+8 terms | right |
| 3.2, right and left | images of K, N, far part; N on the right: s_0+x_1−s ≥ −½ needs exactly x_1 ≥ −1/6, s ≤ 1/3; on the left x_1−u_0+s ≤ ½ needs x_1 ≤ 1/6 | right |
| 3.3 | k/2 < s < k: closure property of e_R, monotony of B; image in N is harmless; k ≤ s ≤ k+1: image in K; s > k+1: (3.1) with v = 1+k; N is not met since k/2 ≥ 1/3 | right |
| 3.4 (a) | three ranges of s; mirror ≤ y: k ≤ s+½−x_1 < 2s, and 2/3 < 2s; k−s ≤ ½−x_1 for s < 2/3 ⟺ 2x_1 ≤ 1/3 | right |
| 3.4 (b) | 1/3 ≤ ½∓x_1 | right |
| 3.4 (c) | v = 2c = x+1/6 ≥ 1/3 for x ∈ (1/6,½]; image of N: 2c−½−s ≥ −½ needs 2c ≥ 1/3; e_R, e_L are those for x_1 = 1/6 | right |
| Sect. 3, A_x(T,T′) ≤ A^ℓ_x(T_0,T′) | ∫_{K_i} of abs(F)² with the weight ≤ C because of β_i+2ε | right |
| Corollary | uniformity in x | issue I3 |

## The point that decides the validity (own derivation)

**D1 (Theorem P without a maximum property).** Fix s = s(t), let H = PW_{tΣ} with ‖·‖_s (equivalent to the L²-norm for fixed t). The map F ↦ 𝐅(x_1) ∈ ℂ^N is onto; let F^{(1)},…,F^{(N)} be an orthonormal basis of the orthogonal complement of its kernel. Then 𝒦(x_1) = A(x_1)A(x_1)^*, A = (F_j^{(i)}), and 𝒦(y) ≥ A(y)A(y)^* for every y (complete the basis). So |D(x_1)|² = det 𝒦(x_1), |D(y)|² ≤ det 𝒦(y). With e as first basis vector, det 𝒦 = p(e)²·det 𝒦̄ (Schur complement), and 𝒦̄ is the form inf_λp(v+λe)², which is monotone in p. So (1.2), *for y ∈ ℝ∖S_s only*, gives |D(y)|² ≤ p_y(e)²e^{o(t)}det 𝒦̄(x_1) ≤ e^{2πtℓ_s(y)+o(t)}det 𝒦̄(x_1). This is needed only on ℝ∖S_s, because (F3) for the domain D_{S_s} uses boundary values only there. For |y| ≥ R_1 det 𝒦(y) ≤ t^C and det 𝒦̄(x_1) ≥ c by (1.3) of [W]. D has type π t|Σ| (sum of the N intervals tΣ_j), so log|D(x_1)|² ≤ 2πt|Σ|u_{S_s}(x_1)+E_{x_1}[…]. The factor det 𝒦̄(x_1) appears on both sides and cancels. In Lemma 8w the maximum property served only to pass from x_0 to the other points of S. **So the answer to the first point of attack is yes: (1.2) off S_s is enough.**

## Issues, with the exact text of the fixes

**I1 (to be fixed; one paragraph; not fatal). One s(t) for both directions.** The proof of Theorem P uses right- and left-admissible mirrors in the same chain (3.2 left, 3.3 left). Theorem Rw, as stated, gives for (S,ℓ) a subsequence and numbers s(t); "apply Theorem Rw to −S" gives, after a further subsequence, other numbers s′(t). They cannot be exchanged: by (1.5) of [W] this costs e^{C√|s−s′|·t}. *Replace the bracket "(for left-admissible mirrors apply Theorem Rw to −S and to F(−x))" by:* "(For left-admissible mirrors apply the proof of Theorem Rw to −S and F(−x), with the same subsequence and the same s(t): in [W] these are chosen in Section 3, before any mirror is fixed, and all that is used of them in Section 7 is ψ ≡ 0 (Proposition 9w), that is, V ↦ V̄ has a norm e^{o(t)} for |·|_{s,w}, locally uniformly in w. The substitution F(x) → F(−x) turns |V|_{s,w} into the corresponding norm at −w for (−S, ℓ(−·)), so this property holds for −S with the same s(t).)" The proof of Theorem W in [W] uses both directions in the same way, so the remark belongs there, too. I could check this against [W] only; [L], Section 3, is not in the folder.

**I2 (cosmetic). Section 2, "so every chain is finite".** There are stationary chains: s = k/2 is mapped to itself. *Write:* "so the values along a chain become stationary after finitely many steps, and only finitely many values occur".

**I3 (to be fixed; one sentence). Corollary.** The weights ℓ_{x_1} change with x_1, so the Remark of Section 1 (one weight ℓ) does not apply to them. *Write:* "By Theorem J⁺ A_x(T,T′) ≤ 𝔅 for every x ∈ T_0. The Remark in Section 1, applied to S = T, ℓ = 0, Σ = T′ (a finite set of points x with spacing δ, then δ → 0), gives |F| ≤ Ce^{πt(𝔅+ε)} on T_0 for all F with ∫_{ℝ∖T}|F|² ≤ 1."

**I4 (wording; the short claim in MAIN_READY is false as it stands).** "A far component with far end q ≤ |K|/2+x_1 forces no additional weight" is true only if also q ≤ ½−x_1. *Example:* x_1 = 1/6, [p,q] = [.5,.6], so q ≤ ½+x_1 = 2/3. For s = ½−x_1 = 1/3 the only possible k is 2/3, and k = 2/3 ∈ (p,2q): e_R ≥ β on [2/3−.6, 2/3−.5]. *Write in Example (1) and in the summary:* "One far component on the right with q ≤ ½−|x_1|: …".

**I5 (cosmetic). Remark 4(4).** For ϱ_R = ϱ_L = 0 the stated range is |x_1| ≤ ½; at x_1 = ±½ the point is not interior and no finite 𝒦_R exists (the window [s,s+½−x_1] is a point for every s). *Add:* "|x_1| < ½".

**I6 (cosmetic). Remark 4(2).** I get .00, .33, .73, .81, .88, .93 (text: …, .89, .94) from (2/π)[arctan((q−½)/(q+½))^{1/2}+arctan((q−1)/q)^{1/2}].

**I7 (cosmetic). Letters.** N is the near part and the number of components of Σ; F is a function and the far part; K_i, K, 𝒦, 𝒦_R.

## Closing paragraphs

**What the theorem gives.** Theorem P and J⁺ are tools for A(T,T′) ≤ ½|T||T′|; they do not answer a question of a source by themselves. They are conditional on Theorem Rw (black box). Gain over Theorem W: no maximum point, a weight that may depend on x_1, no gap conditions on the near part. Open: far components whose exit weights are too expensive for every x_1, and the points of S that no admissible mirror carries to x_1.

**Novelty and credit.** Not searched again (the search of n131_LN_audit_hostile.md found nothing of this kind). The determinant argument is that of Lemma 8w of [W]; new is the observation that (1.2) off S suffices.

**Not checked.** Theorem Rw and [L]; code/jq.py of the author (not in the folder; my own values are in I6).
