Curated by Paata Ivanisvili

# N165 — exponents above 1 for the growth of the gradient in critical SQG (target sqg-gradient-growth-8)

Constructor A of target sqg-gradient-growth-6. Work: 30 December 2026 (PT). A helper of the constructor read all proofs line by line; its corrections are included. No independent audit yet.

**STATUS: PARTIAL.** Not found: an example with growth M^α, α > 1, or faster than every multiple of M. Proved here:
(1) **Theorem D and its corollary (sufficient condition for an exponent above 1).** For data odd in x: if a moving saddle on the line x = 0 has the strain S ≥ M^βN(0) for the time C log M/S, if the fluid in front of it has values of size M^{−o(1)}, and if the thickness of the front on x = 0 does not change too fast along the line (all measured from the stable curve of the saddle), then G(M) ≥ M^{1+β−o(1)} along a sequence. The proof is a one-page mass balance. If |Θ| is comparable with the content m near the saddle (**Theorem D′**), a small content m = M^{−μ} is enough and gives the exponent 1+β−μ.
(2) **Theorem B (single fronts).** If near the points of largest gradient the direction of ∇θ is Lipschitz with the constant kN₀/M (where |∇θ| ≥ kN₀), then N ≤ CkM log(kM)N₀. So a single front that varies only on lengths M^{−o(1)} (relative to the datum), alone in a disc of that size, gives at most M^{1+o(1)}.
(3) **Theorem H (the strain grows by a power of M).** For every β < 2/3 there are arbitrarily large M and periodic data with ‖θ₀‖_∞ ≤ M for which the compression −e·∂_eu reaches M^β‖∇θ₀‖_∞, for a time long compared with 1/strain. So the strain does not stay comparable with the initial gradient; for an exponent above 1 in the growth of ∇θ such a growth of the strain is necessary. (The proof uses Sections 7.1–7.5 of `sqg-gradient-growth-6`, which had no independent audit.) It rests on local theorems about a front that runs into a line of oddness (**Theorems E, E′, E2, Corollary E1**): if in a box of size R₀ at the point O of arrival the area of the fluid with other values than the front's is ≤ h₀R₀ for a time ≥ 3R₀/b, then a front of height b makes there a strain b/h₀ up to powers of log(R₀/h₀), although the flow that compresses the front has a strain ~1. In these flows the content in front of the new saddle is 0; so (1) cannot be applied, and no exponent above 1 follows.
(4) **Theorem A (width shock, reduced system).** An exact scalar conservation law for the width of a thin front (arcsine profile) in the long-wave system. The width shock forms inside the life time of the front without any prepared datum; in this closure it does not make the front thinner.
(5) **Theorem S (steady collision states).** The steady states with one saddle on the wall that such a collision produces exist for every monotone profile F, and they have no exponentially growing modes, also for perturbations without the symmetry along the wall; the last statement includes asymmetric states with a value ≠ 0 on the fluid that meets the wall, if such states exist. So the most obvious objection to an exponent above 1 fails at the linear level.
**What blocks an exponent above 1.** One has to add to the flow of Theorem H a small part Θ_e that is even along the wall, so that the fluid that meets the wall at O has a value ≥ M^{−μ}, μ < β < 2/3. This part solves a linear equation exactly. Section 4.7 lists what has to be shown: in short, that the odd core stays near a steady collision state, that Θ_e keeps a non-zero value on the fluid that meets the wall, in proportion to its size, and that the expansion of the flow near the wall holds also at a small distance from it. For the core only the absence of growing modes for exactly steady states is proved (a numerical test of the linear equation, Section 4.9, shows no obstruction: the content at the wall grows linearly in time with a constant sign); for the background the symmetry in x was essential.
**A second route (Section 4.10), found at the end of this work.** An exact energy identity with an arbitrary monotone profile (**Proposition I**) and **Lemma J** show: if the incoming front is a monotone function of the stream function, up to small errors in the mean over a time window, then the outgoing arms must be so as well, and the value of Θ on the separating streamline, known in the incoming arm, has to appear on the wall, with a gradient larger than that of the incoming front by the inverse of the error. Nothing about the shape of the core is needed. The identity and the lemma are proved; five statements about the incoming front and about energies are missing.
[heuristic] Section 4 otherwise: the mechanisms of the task one by one, and what blocks each.

*Credit.* The form of Theorem E given here, Corollary E1, Theorems E2, D′ and the split of the source in Step 5 of Theorem H (exponent 2/3 instead of 1/4) were found by the second reader (the helper of the constructor) and checked by the constructor. The idea of width waves and of the width shock is from `targets/sqg-gradient-growth-7/IDEAS_above_1.md` (constructor of target 7), who also proved the published theorem for all α < 1. "Proposition 4" is in `sqg-gradient-growth-6`, Section 3.

## Claims
G(M), Λ, u = ∇^⊥Λ^{-1}θ as in the sheet N165; (SQG_κ): Θ_t+u·∇Θ+κΛΘ = 0.
- **Theorem A.** In the long-wave system (LW) of Section 1 the fronts Θ = (2A/π)arcsin(x/h(y,t)) are exact solutions if and only if h_t+∂_y(hv) = 0, v = V+(2A/π)log(2/h). Shock times as in (ii). While the solution is smooth, min_y h(t) ≥ min_y h(0)·exp(−∫sup V_y⁺).
- **Proposition 1.** (LW) approximates the velocity of the full equation up to O(Ah₀²log(1/h₀)).
- **Theorem B.** Under (2.1) with K = kN₀/M and the threshold kN₀: N(t) ≤ CkM log(kM)N₀.
- **Theorem D.** Under (i), (ii) of Section 3: m²/N_* ≤ C₀A[x₁e^{−σST}+κℓ(1/(σS)+(x₁+V_η)T/ρ)]. **Theorem D′:** under (iii) in addition, m/N_* ≤ C[the same bracket].
- **Theorem E.** Under (i)–(iii) of Section 3b (only the incoming arm is thin): ∫_{|z|<L}d ≤ C[e^{−bt/(11L)}ε₀L²+(E_*/b+Λ₀)A_*+κAL²ℓ/b²], and the strain at O is ≥ (3b/4π)(2a)^{−1/2}, a = ∫_{|z|<L}d.
- **Corollary E1.** If the incoming front has thickness ≤ h down to the distance h·log^C from O, the strain at O is ≥ c b/(hΛ₀K₁).
- **Theorem E′.** With a background saddle of strain λ and control of the far inflow only: (3.4).
- **Theorem E2.** If ∫_{Q_{R₀}}d ≤ h₀R₀ for a time ≥ 3R₀/b, then u₁(ρ,0) ≥ 0.01b for some ρ ≤ h₀K^{C log Λ₀} during a time ≥ h₀/b (K = C(Λ₀+E_*/b)^C, Λ₀ = 2+log(R₀/h₀)).
- **Theorem H.** For ε ∈ (0,1/40) and small κ: data with |Θ₀| ≤ 1, ‖∇Θ₀‖_∞ ≤ κ^{−ε} whose solution of (SQG_κ) has a compression ≥ κ^{−2/3+4ε} at a time ≤ κ^{−ε}.
- **Theorem S.** Existence of ψ = Λ^{-1}F(ψ), odd in x and y, increasing in x and y; 𝓔(g) = 2∫_HF'(ψ)g²−2∫_HF'(ψ)g𝒢_H(F'(ψ)g) ≥ 0 for g odd in y; no growing modes of finite 𝓔.
- **Corollary (of Theorem D).** If (i), (ii) hold with S ≥ κ^{−β}N₀ for a sequence κ → 0 (precise conditions in Section 3), then limsup log G(M)/log M ≥ 1+β.

## Ledger
| Claim | Tag |
|---|---|
| Proposition 1, Theorem A | [proved] (statements about the reduced system and its consistency, not about solutions of SQG for long times) |
| Theorem B | [proved]; the tools are known |
| Theorems D, D′, Corollary | [proved]; whether the hypotheses can hold with β > 0 is open |
| Theorems E, E′, E2, Corollary E1 | [proved], local statements with hypotheses on the incoming front |
| Theorem S | [proved]; (b), (c) for asymmetric states are conditional on the existence of the state |
| Theorem H | [proved], depends on Sections 7.1–7.5 of target 6 |
| exponents of the strain from 2/3 up to 1 | [expected, not worked out] |
| "no gain from the width shock" for the gradient, or for the full equation | [not proved] |
| the growth bound 0.118a for the linearization, class odd in x and y | [proved], short computation in 4.5; [numerical] check |
| Proposition F, the point X(t), (4.3), Proposition I, Lemma J | [proved], elementary |
| Section 4.9 | [numerical] |
| all of Section 4 otherwise | [heuristic] |
| an exponent above 1 | [open] |


## 1. The thin-front system and the width shock

**Setting.** Θ odd in x, Θ = ±A outside |x| < h, A > 0 constant, level lines x = γ(q,y,t), 0 < q < A, γ increasing in q, γ(−q) = −γ(q). u = ∇^⊥Λ^{-1}Θ, no dissipation. V(y,t) = velocity along the front produced by everything else (and the constant of the infinite front).

**Proposition 1 (consistency).** [proved] Let Θ(x,y) = G(x/h(y)), G odd, smooth, non-decreasing, G = A for X ≥ 1, h = h₀e^{φ}, φ smooth and 2π-periodic with |φ|, |φ'|, |φ''|, |φ'''| ≤ C₁, 0 < h₀ ≤ ½. Then for |x| ≤ 2h(y)
 u₂(x,y) = c(h₀) + v(x,y) + O(A h₀² log(1/h₀)), v(x,y) = −(1/π)∫ log|x−x'| ∂_xΘ(x',y)dx',
where c(h₀) does not depend on x, y (it contains the logarithm of the length of the front).
*Proof.* u₂ = ∫dq' (1/2π)∫ds [(x−γ(q',y+s))²+s²]^{−1/2}, up to the constant. Put d = x−γ(q',y) = O(h₀), γ_y, γ_yy = O(h₀). For |s| ≤ 1 the radicand is s²(1+γ_y²)−2dsγ_y+d²−ds²γ_yy+O(h₀²|s|³). Completing the square, the first three terms give 2log(2/|d|)+O(h₀² log(1/|d|)) for the integral over |s| ≤ 1; the term ds²γ_yy changes it by O(∫h₀²s²(s²+d²)^{−3/2}ds) = O(h₀² log(1/|d|)), the last one by O(h₀²). For |s| ≥ 1 the integrand is 1/|s|+O(h₀²|s|^{−3}). Integrate in q'. ∎ (Smoothness of G is used only through ∫|log|x−x'||∂_xΘ dx' ≤ CA log(1/h₀); so the statement also holds for the arcsine profile of Theorem A.)

**The long-wave system (LW).** With u₂ replaced by V+v the level lines satisfy γ_t+∂_y∫₀^{γ}(V+v)dx = 0. For ρ = γ_q = 1/∂_xΘ this reads
 ρ_t + ∂_y(vρ) = 0, v(q,y,t) = V − (1/π)∫₀^A log|γ(q)²−γ(q')²| dq'.
So the gradient ∂_xΘ = 1/ρ grows along a level line at the rate ∂_y v (at fixed q).

**Theorem A.** [proved]
(i) *Exact closure.* Θ = (2A/π) arcsin(x/h) for |x| ≤ h(y,t), ±A outside, solves (LW) if and only if
 (1.1) h_t + ∂_y(h v) = 0, v = V + (2A/π) log(2/h).
The flux hv is strictly concave in h. With φ = log h: φ_t + (v − 2A/π)φ_y = −V_y.
(ii) *Shocks.* If V = V(t), a smooth solution breaks down at t* = π/(2A sup φ₀') when sup φ₀' > 0. If V = λy (linear saddle, λ > 0), it breaks down if and only if sup φ₀' > πλ/(2A). If V = U₀ for y > 0 and the front enters with h(0,t) = h₀e^{−λt}, h(y,0) = h₀ (front made by a steady saddle), and c₀ = U₀+(2A/π)log(2/(eh₀)) > 0, the first shock is at t* = πc₀/(2Aλ), y* = πc₀²/(2Aλ).
(iii) *The front does not thin itself.* Let y be periodic, or let the minimum be attained (no inflow boundary). As long as the solution is smooth, min_y h(y,t) ≥ min_y h(y,0)·exp(−∫₀^t sup_y V_y⁺ds). At a point of least width the compression ∂_yv is V_y: the front itself contributes nothing. If V = V(t), then ∂_y v ≤ 1/t for all y, while ∂_y v → −∞ at the shock.

*Proof.* (i) ∫_{−h}^{h}log|x−x'|(h²−x'²)^{−1/2}dx' = π log(h/2) for |x| ≤ h. So v = V+(2A/π)log(2/h) does not depend on x inside the front, and γ = h sin(πq/2A) solves γ_t+∂_y(γv) = 0 if and only if h does. (hv)'' = −(2A/π)/h < 0. (ii) Along dy/dt = v−2A/π let p = φ_y. Then p' = (2A/π)p²−V_yp−V_yy. For V = V(t): p = p₀/(1−(2A/π)p₀t). For V = λy: p = p₀e^{−λt}/(1−(2A/(πλ))p₀(1−e^{−λt})). In the third case φ is constant along the characteristic from (0,τ), so y = (c₀+sτ)(t−τ), s = 2Aλ/π; ∂y/∂τ = 0 gives t = 2τ+c₀/s, least for τ = 0. (iii) At a minimum of φ in y, φ_y = 0 and φ_t = −V_y. For r = ∂_yv = −(2A/π)p, V = V(t): r' = −r², so r ≤ 1/t. ∎

**Meaning for N165.** (a) The width shock is there without any prepared change of the datum: on the outflow arm older fluid is wider and the younger, thinner front behind it is faster. In the scaling with viscosity κ the front lives for the time log(1/κ)/λ, so the shock falls into its life time as soon as A > πc₀/(2 log(1/κ)). (b) For this family the shock does not make the front thinner: compression across the front (∂_yv > 0) occurs only on the rarefaction side, where it is at most 1/t; on the shock side the front gets thicker. *What is not proved:* a bound for the gradient. The arcsine profile has an infinite slope at its edge at all times, so (iii) speaks about the width h only. For a general profile v depends on the level q, and at the centre ∂_yv = V_y−(2/π)∫₀^A∂_y log γ(q')dq' can be larger than V_y where the outer levels come closer together in the direction of the flow. So "no gain from the width shock" is proved for the width in the arcsine closure and is only plausible for the gradient. (c) Changes of A are carried with the velocity v; (1.1) stays correct to leading order, but the region outside the front then has ∂_xΘ ≠ 0 and the closure is no longer exact. [remark, not used]

## 2. Slowly curved single fronts give at most M^{1+o(1)} (full equation)

θ_t+u·∇θ+Λθ = 0, u = ∇^⊥Λ^{-1}θ, smooth and periodic, ‖θ₀‖_∞ ≤ M, M ≥ 2, N(t) = ‖∇θ(t)‖_∞, N₀ = N(0) > 0. Where ∇θ ≠ 0 let ξ = ∇θ/|∇θ|. The natural length of the datum is M/N₀.

**Theorem B.** [proved] There is an absolute constant C. Let k ≥ 1, K = kN₀/M, T > 0, and suppose that for 0 ≤ t ≤ T, for every x with |∇θ(x,t)| = N(t) and every x' with |x'−x| ≤ 1/(2K), |∇θ(x',t)| ≥ kN₀,
 (2.1) |ξ(x',t)−ξ(x,t)| ≤ K|x'−x|.
Then N(t) ≤ C k M log(kM)·N₀ for 0 ≤ t ≤ T.

So a growth N ≥ M^{1+s}N₀ is possible only if, near points of largest gradient, the direction of ∇θ changes on lengths ≤ C M^{−s}log M times the length M/N₀ of the datum. For a front x = γ(q,y) the slope is γ_y, it is 0 at the centre and ~h_y at the edge, so K ~ sup|h_y/h|+(curvature of the centre line): *the width or the position of the front must change along the front on a length M^{−s+o(1)}*, or another structure with a gradient ≥ kN₀ and another direction must come that close. A single front whose width and position vary only on lengths M^{−o(1)}, and which is alone in the disc of radius M/(2kN₀) in this sense, gives at most M^{1+o(1)}.

*Proof.* Let x be a point where |∇θ(·,t)| = N, e = ξ(x), S = −e·∂_eu(x), and D = (1/2π)∫|∇θ(x)−∇θ(x+y)|²|y|^{−3}dy. From the equation for |∇θ|², at a maximum point,
 (2.2) ½ d⁺/dt N² ≤ max_x (N²S − ½D), D ≥ c₁N³/M
(Constantin–Vicol: keep |y| > R in D, integrate the mixed term by parts, take R = C M/N). Since e·u = ∫(2π|y|)^{−1}e·∇^⊥θ(x+y)dy,
 (2.3) S = −(1/2π) PV∫ (ŷ·e)|y|^{−2} e·∇^⊥θ(x+y)dy
(Constantin–Majda–Tabak), where e·∇^⊥θ(x+y) = |∇θ(x+y)| e·ξ^⊥(x+y) and |e·ξ^⊥(x+y)| ≤ |ξ(x+y)−ξ(x)|, because e·ξ^⊥(x) = 0.
*|y| ≤ ρ := c₂/(MN).* The kernel is odd, so we may subtract ∇^⊥θ(x); by Cauchy–Schwarz this part is ≤ C√(ρD), and N²C√(ρD) ≤ D/4+C'ρN⁴ ≤ 3D/8 if c₂ is small.
*ρ ≤ |y| ≤ r₁ := 1/(2K), |∇θ(x+y)| ≥ kN₀.* By (2.1) the integrand is at most K|∇θ(x+y)|/|y|, and |ξ(x+y)−e| ≤ ½ gives |∇θ| ≤ (8/7)∂_eθ there. In the rest of the annulus ∂_eθ ≥ −kN₀. So this part is at most
 CK[∫_{ρ≤|y|≤r₁}∂_eθ(x+y)|y|^{−1}dy+2πkN₀r₁] ≤ CKM(1+log(r₁/ρ))+CkN₀,
after an integration by parts (boundary terms ≤ 2πM each, ∫|y|^{−2}dy = 2π log(r₁/ρ)).
*ρ ≤ |y| ≤ r₁, |∇θ(x+y)| < kN₀.* At most kN₀log(r₁/ρ).
*|y| ≥ r₁.* Integrate by parts: at most CM/r₁ = 2CKM.
[If r₁ < ρ, then MN < 2c₂K, so N < 2c₂kN₀/M² and there is nothing to prove at this time.]
As KM = kN₀, S ≤ (part absorbed by D)+C k N₀ Lg, Lg = 1+log⁺(MN/K) = 1+log⁺(M²N/(kN₀)). Insert in (2.2): ½ d⁺/dt N² ≤ CkN₀Lg·N²−(1/8)D ≤ N²(CkN₀Lg−c₁N/(8M)). So N cannot pass the largest solution of N = C'kMN₀Lg, which is ≤ C''kM log(kM)N₀; and N(0) = N₀ is below it. ∎

*Remarks.* 1. (2.1) is a condition on vectors, so it excludes thin strips (two fronts with opposite signs). If the lines in the direction e cross at most n monotone pieces in |y| ≤ r₁ and |ξ(x')·ξ^⊥(x)| ≤ K|x'−x|, the same proof gives N ≤ CnkM log(nkM)N₀.
2. The theorem and Theorem A fit together: near the width shock K ~ sup|∂_y log h| → ∞, so (2.1) is lost there; but in the arcsine closure the compression has the good sign (Theorem A (iii)).
3. *Known tools:* formula (2.3) and the depletion for smooth direction fields (Constantin–Majda–Tabak 1994), the lower bound for D (Constantin–Vicol 2012). The statement with the size of N in terms of M and K was not found stated; only a short look, no systematic search yet.

## 3. A lasting saddle on a line of oddness gives a gradient of size strain/κ

(SQG_κ): Θ_t+u·∇Θ+κΛΘ = 0, u = ∇^⊥Λ^{-1}Θ, on a torus or on the plane, Θ smooth and odd in x. So Θ = 0 and u₁ = 0 on the wall x = 0. Proposition 4 of target 6 says: if the compression at the points of largest gradient is ≤ S, then ‖∇Θ‖_∞ ≤ max(‖∇Θ₀‖_∞, C‖Θ₀‖_∞S/κ). The next theorem goes in the other direction. The front enters only through condition (i), that is, through the variation of its thickness along the wall.

**Theorem D (front lemma).** [proved] There is an absolute constant C₀ with the following property. Let |Θ| ≤ A, 0 < m ≤ A, 0 < σ ≤ 1, S, T, ρ > 0, 0 < x₁ ≤ ρ, r₀ = ρe^{−σST}. Let η(x,t) be a C¹ function on [0,x₁]×[t₀,t₀+T] and V_η = sup_t∫₀^{x₁}|η_x|dx. Suppose that for t₀ ≤ t ≤ t₀+T
 (i) (saddle) sgn(s)·(u₂−η_t−u₁η_x)(x,η(x,t)+s,t) ≥ σS|s| for 0 ≤ x ≤ x₁, r₀ ≤ |s| ≤ ρ;
 (ii) (content) Θ(x₁,η(x₁,t)+s,t) ≥ m for |s| ≤ ρ.
Let N_* = sup‖∇Θ(t)‖_∞ over this time interval and ℓ = 1+log⁺(N_*ρ/A). Then
 (3.1) m²/N_* ≤ C₀A [ x₁e^{−σST} + κℓ( 1/(σS) + (x₁+V_η)T/ρ ) ].
In particular, if σST ≥ log(Sρ/κ) and x₁+V_η ≤ ρ/(σST), then N_* ≥ c (m²/A)·σS/(κ log(2+N_*ρ/A)).

*About (i).* The natural choice of y = η(x,t) is the stable curve of the moving saddle on the wall: it is carried by the flow, so u₂−η_t−u₁η_x = 0 for s = 0, and (i) follows if ∂_yu₂−η_x∂_yu₁ ≥ σS for |y−η| ≤ ρ. *A straight curve η = Y(t) is not allowed in general:* a front with content m and thickness h at the wall has the velocity ≈ (2m/π)log(1/x) along the wall for h < x < x₁. So the points with u₂ = Y' lie on a curve that bends by about (2m/(πS))log(x₁/h), and (i) with η = Y(t) fails for |s| below this size. The bending is harmless in (3.1) as long as m log²(1/κ) ≪ Sρ. (This was pointed out by a second reader; the first version had η = 0.)

*Proof.* Let t₀ = 0 and ζ = (m−Θ)₊ on the whole plane; 0 ≤ ζ ≤ m+A ≤ 2A. The function s ↦ (m−s)₊ is convex, so 1_{Θ<m}ΛΘ ≤ −Λζ, and almost everywhere
 (3.2) ζ_t+u·∇ζ ≤ −κΛζ.
Let r(t) = ρe^{−σS(T−t)}, so r(0) = r₀, r(T) = ρ, r' = σSr; B(t) = {0 < x < x₁, |y−η(x,t)| < r(t)} and M(t) = ∫_{B(t)}ζdz.
*Transport.* There is no flux through x = 0 (u₁ = 0) and none through x = x₁ (ζ = 0 there by (ii)). Through the moving side y = η+r(t) the fluid leaves at the rate (u₂−u₁η_x−η_t−r')dx ≥ (σSr−r')dx = 0, and in the same way through y = η−r(t). Hence M'(t) ≤ −κ∫_{B(t)}Λζdz.
*Viscosity.* With g = 1_{B(t)} and k(v) = (2π|v|³)^{−1},
 −∫gΛζ = ½∬(g(z)−g(z+v))(ζ(z+v)−ζ(z))k(v)dvdz ≤ ½∫min(2A,N_*|v|)·‖g(·+v)−g‖_{L¹}k(v)dv,
and ‖g(·+v)−g‖_{L¹} ≤ min(P|v|, 4rx₁), where P ≤ 4r+2(x₁+V_η) is the perimeter of B(t). The part |v| ≤ 2ρ is at most ½P∫₀^{2ρ}min(2A,N_*s)s^{−1}ds ≤ PA(1+log⁺(N_*ρ/A)); the part |v| ≥ 2ρ is at most 4Arx₁∫_{2ρ}^∞s^{−2}ds ≤ 2Ax₁. So M' ≤ CκAℓ(r(t)+x₁+V_η).
*Integration.* ∫₀^T r dt ≤ ρ/(σS). So M(T) ≤ M(0)+CκAℓ(ρ/(σS)+(x₁+V_η)T), M(0) ≤ 2A·2r₀x₁.
*Lower bound.* Θ = 0 on x = 0, so Θ ≤ N_*x and ζ ≥ m/2 for 0 < x ≤ m/(2N_*). By (ii) m ≤ N_*x₁, so this strip lies in x < x₁. Hence M(T) ≥ 2ρ·(m/2)·m/(2N_*) = ρm²/(2N_*). Divide by ρ. ∎

**Corollary (what an exponent above 1 needs).** [proved] Let G(M) be the function of the sheet and β > 0. Suppose that for a sequence κ → 0 there are smooth periodic solutions of (SQG_κ), odd in x, with |Θ| ≤ 1 and ‖∇Θ₀‖_∞ ≤ N₀(κ) ≤ κ^{−O(1)}, that satisfy (i), (ii) on some time interval with S ≥ κ^{−β}N₀, σ, m ≥ κ^{o(1)}, σST ≥ log(Sρ/κ), x₁+V_η ≤ ρ/(σST), ρ ≤ κ^{−O(1)}. Then limsup log G(M)/log M ≥ 1+β.
*Proof.* (3.1) with A = 1 gives N_*/N₀ ≥ κ^{−1−β+o(1)}/log(2+N_*ρ), and log(2+N_*ρ) = κ^{−o(1)} unless N_* is larger than every power of 1/κ, in which case there is nothing to prove. If P₀ is the period, θ(x,t) = κ^{−1}Θ(P₀x/2π,P₀t/(2πκ)) solves the equation with κ = 1 and the period 2π, ‖θ₀‖_∞ ≤ 1/κ = M, with the same ratio of the gradients. ∎

So a *lasting strain ≥ κ^{−β}N₀ at a saddle on a line of oddness, with non-zero content in front of it and without fast changes of the thickness of the front along the wall*, gives the exponent 1+β. No comparison front and no functional p is needed. This is a sufficient condition, not an equivalence: Proposition 4 only says that some compression ≥ cM^βN₀ at points of largest gradient is necessary.

*Remarks.* 1. (i) contains the velocity that the front itself produces. Its variation across the front only bends the curve η. Its variation along the front must satisfy (2m/π)(log h)_y ≤ (1−σ)S, h(y,t) = thickness, on all scales |s| ≥ κ/S. For |s| ≥ C m log(1/κ)/S this is automatic; for smaller |s| it is an assumption on the front. It is the no-shock condition of Theorem A (ii) with λ = S, A = m.
2. With a straight curve η = Y(t) the conditions (i), (ii) force x₁ ≤ κ^{1−o(1)}/S if m is not too small (the second reader has a proof), so that (ii) alone contains the conclusion. With the curve they are compatible: for u = (−Sx,Sy+E(x)), E = velocity of a front that does not depend on y, take η = −(Sx)^{−1}∫₀^xE; then (i) holds with σ = 1 for all s, and V_η ≈ (2m/(πS))log(x₁/h).
3. If Θ is also odd in y, then η = 0 by symmetry, but the content on the x-axis is 0 and (ii) fails.

**Theorem D′ (small content).** [proved; found by the second reader, checked by me] Let the hypotheses of Theorem D hold, V_η ≤ ρ, x₁ ≤ mρ/A, and suppose that with η̂ = η(min(x,x₁),t)
 (iii) |Θ(x,η̂+s,t)| ≤ C₁m(1+x/x₁)(1+|s|/ρ) for x > 0, s ∈ ℝ.
Then with C = C(C₁) and ℓ = 1+log⁺(N_*ρ/m)
 (3.3′) m/N_* ≤ C[x₁e^{−σST}+κℓ(1/(σS)+(x₁+V_η)T/ρ)];
in particular N_* ≥ c mσS/(κℓ) if σST ≥ log(Sρ/κ), x₁+V_η ≤ ρ/(σST). So in the Corollary a content m ≥ κ^{μ+o(1)} is allowed and gives limsup log G/log M ≥ 1+β−μ.
[(iii) is what one expects in the core of a collision state with a small asymmetric part: |Θ| ≤ C(m+(b/h²)x|s|), ρ ~ h, x₁ ~ (m/b)h.]
*Proof.* As before, but the dissipation is estimated with the values of ζ near B = B(t). Pairs with both points in B cancel, so
 −∫_BΛζ ≤ ∫k(v)∫_{B∖(B−v)}(ζ(z+v)−ζ(z))₊dzdv, |B∖(B−v)| ≤ min(P|v|,2rx₁), P ≤ 4r+2(x₁+V_η).
For |v| ≤ m/N_* use ζ(z+v)−ζ(z) ≤ N_*|v|; contribution ≤ CPm. For |v| > m/N_* (iii), and the oddness if z+v lies behind the wall, give ζ(z+v) ≤ min(2A,Cm(1+|v|/x₁)(1+|v|/ρ)). The part m/N_* < |v| < x₁ is ≤ CmP∫ds/s ≤ CmPℓ; the part x₁ < |v| < ρ is ≤ C·2rx₁·m∫s^{−2}(s/x₁)ds ≤ Cmrℓ; the part |v| > ρ is ≤ C·2rx₁·2A/ρ ≤ Cmr. So −∫_BΛζ ≤ Cm(r+x₁+V_η)ℓ. Moreover M(0) ≤ Cm r₀x₁ by (iii), and M(T) ≥ ρm²/(2N_*) as before. Integrate and divide by mρ. ∎

## 3b. A thin front that runs into a line of oddness makes a strong strain

Θ solves (SQG_κ) on a torus or on the plane, smooth, odd in x and in y, |Θ| ≤ A, N_* = sup‖∇Θ(t)‖_∞ over the time interval. Q = {x,y > 0}, Q_R = Q∩{|z| < R}, 0 < b ≤ A. The front comes along the y-axis, the wall is y = 0, the fluid leaves along the x-axis. For R > 0 let E = E_R = ∇^⊥Λ^{-1}(Θ1_{|z|≥R}) be the velocity produced by the part |z| ≥ R (periodic images included).

**Theorem E (collision).** [proved] There are absolute constants ε₀ ∈ (0,1), C with the following property. Let L > 0, 0 < A_* ≤ L², Λ₀ ≥ 1+log(L²/A_*), R = 32Λ₀L, and suppose for 0 ≤ t ≤ T
 (i) −b ≤ Θ ≤ 0 on Q_R; put d = 1+Θ/b ∈ [0,1] (the *deficit*);
 (ii) E₁ ≥ 0 ≥ E₂ and |E| ≤ E_* on Q_{R/8};
 (iii) ∫_{Q_R∩{y>L/2}}d dz ≤ A_* (the incoming arm is thin) and ∫_{Q_R}d dz ≤ ε₀L².
Then for 0 ≤ t ≤ T, with ℓ = 1+log⁺(N_*L/A),
 (3.3) ∫_{Q∩{|z|<L}}d dz ≤ C[ e^{−bt/(11L)}ε₀L² + (E_*/b+Λ₀)A_* + κAL²ℓ/b² ].
Moreover, if a = ∫_{Q∩{|z|<L}}d ≤ L²/32 at some time, then the strain at O is ∂_xu₁(0,t) ≥ (3b/4π)(2a)^{−1/2}.

*Meaning.* Nothing is assumed about the outgoing arm or the core except the crude bound ε₀L²: they may be full of old fluid. The front brings the deficit A_*; the old deficit is washed out in the time ~L/b.

**Corollary E1 (strain ~ b/h).** [proved] Suppose (i), (ii) with L = L₀, R = R₀ = 32Λ₀L₀, Λ₀ = 1+log(L₀/h), ∫_{Q_{R₀}}d ≤ ε₀L₀², h ≥ κAL₀ℓ/b², K₁ = CΛ₀(E_*/b+Λ₀), and suppose that the incoming front has at most the thickness h down to the distance L_* = CΛ₀K₁h from O: ∫_{Q∩{y>L/2,|z|<32Λ₀L}}d ≤ 32Λ₀Lh for L_* ≤ L ≤ L₀ and 0 ≤ t ≤ T. Then ∂_xu₁(0,t) ≥ c b/(hΛ₀K₁) for C(L₀/b)Λ₀ ≤ t ≤ T.

So a front of height b and thickness h makes a strain b/h up to powers of the logarithm, although the front itself is only compressed at the rate of the background. This is the order that one expects at most (the strain of a structure of height b and size h).

(The first version of Theorem E had a linear weight and needed a thin outgoing arm as well. The weight g below, the present form of (iii) and Corollary E1 were found by the second reader of this file; I have checked the proof.)

*Notation for the proof.* N(v) = 1/(2π|v|), G(z,z') = N(x−x',y−y')−N(x+x',y−y')−N(x−x',y+y')+N(x+x',y+y'), the kernel of Λ^{-1} for functions odd in x and y; V(z,z') = (∂_yG,−∂_xG), e = (1,−1), U_R(z) = ∫_{Q_R}V(z,z')dz', W[f](z) = ∫_QV(z,z')f(z')dz'. On Q: u = E+b(U_R−W[d1_{Q_R}]).
*Four facts.* (F1) K_s := V(z,z')·e+V(z',z)·e = (∂_x+∂_{x'}+∂_y+∂_{y'})G ≥ 0, because (∂_x+∂_{x'})G = π^{−1}(x+x')(r_x^{−3}−r_{xy}^{−3}) with r_x² = (x+x')²+(y−y')² ≤ r_{xy}² = (x+x')²+(y+y')², and the same in y. (F2) For R = ∞, U·e = (2/π)(arsinh(x/y)+arsinh(y/x)) ≥ (4/π)log(1+√2) > 1.12. For |z| ≤ R/8 and |z'| ≥ R, |∂_x∂_yG| ≤ 4·3/(4π)·(8/7)³|z'|^{−3} ≤ 1.43|z'|^{−3}, so |G| ≤ 1.43xy|z'|^{−3}, (∂_x+∂_y)G ≤ 1.43(x+y)|z'|^{−3}, and U_R·e ≥ 1.12−1.43·(π/2)(x+y)/R ≥ 0.72. (F3) ∫_{Q_R}V(z',z)·e dz' = ∫_{Q_R}(∂_{x'}+∂_{y'})G dz' is an integral of G over the arc |z'| = R (G = 0 on the axes), so it lies in [0,0.03] for |z| ≤ R/8. (F4) ‖W[f]‖_{L²(Q)} = ‖f‖_{L²(Q)}, since ∇Λ^{-1} is an isometry on L²(ℝ²).

*Proof of Theorem E.* Let g(s) = min(1,e^{−s/L}), φ(s) = ∫_s^∞g; χ = χ(y) smooth, = 1 for y ≤ L, = 0 for y ≥ 2L, |χ'| ≤ 2/L; ω = ω(|z|) = 1 for |z| ≤ R/16, = 0 for |z| ≥ R/8, |∇ω| ≤ 32/R. Put s = x−y, H = g(s)χω, D = dH, Y = ∫_Qdφ(s)χω dz. On the support s ≥ −2L, hence φ ≤ 3Lg and Y ≤ 3L∫D; for |z| < L we have φ ≥ L/e. On Q, d_t+u·∇d = −(κ/b)ΛΘ, and ∇φ(x−y) = −g(s)e, so
 Y' = −∫Du·e+∫dφ u·∇(χω)−(κ/b)∫_Qφχω ΛΘ.
*(a) Main term ("no trapping").* Write P = V(z,z')·e, P^T = V(z',z)·e, d' = d(z')1_{Q_R}(z'), H' = H(z'), r = |z−z'|. Symmetrizing (the principal values cancel, because the singular part of V is odd),
 ∫DW[d1_{Q_R}]·e = ½∬dd'(HP+H'P^T) = ½∬dd'H K_s+¼∬dd'(H−H')(P−P^T).
Since K_s ≥ 0 and d' ≤ 1, the first term is ≤ ½∫D(z)∫_{Q_R}K_s(z,z')dz'dz ≤ ½∫DU_R·e+0.015∫D by (F3). In the second term |P−P^T| ≤ C/r². 
 – Pairs with y, y' ≤ L and |z|, |z'| ≤ R/16: here |H−H'| ≤ 2(r/L)max(H,H'), and ∫d'r^{−1}dz' ≤ C(∫_{Q_R}d)^{1/2} ≤ Cε₀^{1/2}L; the contribution is ≤ Cε₀^{1/2}∫D.
 – Pairs with a point in {y > L}: |H−H'| ≤ Cr/L; the contribution is ≤ (C/L)A_*·ε₀^{1/2}L = Cε₀^{1/2}A_*.
 – Pairs with a point in {|z| > R/16, y ≤ L}: there s ≥ 2(Λ₀−1)L, so g ≤ e^{2−2Λ₀} ≤ (A_*/L²)²; with |H−H'| ≤ C(r/L)max(g(s),g(s')) the contribution is ≤ Cε₀^{1/2}(∫D+A_*).
As E·e ≥ 0 and U_R·e ≥ 0.72, for small ε₀
 ∫Du·e ≥ b(0.36−0.015−Cε₀^{1/2})∫D−CbA_* ≥ 0.3b∫D−CbA_*.
*(b) Cut-offs.* On L < y < 2L, where ∫d ≤ A_*, we have |φχ'| ≤ 6, |U_R| ≤ C(Λ₀+log⁺(L/x)), so ∫d|U_R| ≤ CΛ₀A_* because d ≤ 1. The deficit in {y' > L/2} gives ∫d|W| ≤ A_* by (F4), the one in {y' ≤ L/2} is at the distance ≥ L/2 and gives |W| ≤ C. So this part is ≤ C(E_*+bΛ₀)A_*. Where ∇ω ≠ 0 and y ≤ 2L we have φ ≤ CL(A_*/L²)² and the area is ≤ CRL; this part is ≤ C(E_*+b)A_*.
*(c) Viscosity.* The odd-odd extension of φχω is ≤ 3L, has the total variation ≤ CL² and the L¹ norm ≤ CL³. As in Theorem D, (κ/b)|∫_QφχωΛΘ| ≤ C(κA/b)L²ℓ.
*Conclusion.* Y' ≤ −0.3b∫D+C(E_*+bΛ₀)A_*+C(κA/b)L²ℓ ≤ −(b/(11L))Y+C(…). Integrate; Y(0) ≤ 3Lε₀L², and ∫_{|z|<L}d ≤ (e/L)Y. This is (3.3).
*The strain.* ∂_x∂_yG(0,z') = (6/π)x'y'|z'|^{−5}, so ∂_xu₁(0) = −∂_x∂_yΛ^{-1}Θ(0) = (6b/π)∫_{Q_R}xy|z|^{−5}(1−d)dz+∂_xE₁(0), and ∂_xE₁(0) ≥ 0. The integral over ρ < |z| < L is ≥ ½(1/ρ−1/L)−½ρ^{−3}a. With ρ² = 2a ≤ L²/16: ∂_xu₁(0) ≥ (6b/π)[1/(4ρ)−1/(2L)] ≥ (3b/(4π))(2a)^{−1/2}. ∎

*Proof of Corollary E1.* Theorem E gives ∫_{|z|<L₀}d ≤ K₁hL₀ after the time C(L₀/b)Λ₀. Put L_{k+1} = (K₁hL_k/ε₀)^{1/2}. As long as L_k ≥ (32Λ₀)²K₁h/ε₀ we have R_{k+1} = 32Λ₀L_{k+1} ≤ L_k, so ∫_{Q_{R_{k+1}}}d ≤ K₁hL_k = ε₀L_{k+1}², which is (iii) at the scale L_{k+1}. Also (ii) holds there: for |z'| ≥ 8|z| one has ∂_x∂_yG ≥ 0 [it is the sum of the four terms q(x'±x,y'±y), q(p,s) = 3ps/(2π|(p,s)|⁵); if x' < x, then s = y'±y ≥ 6.9|z| and q(·,s) increases on [0,s/2] ⊃ [0,x+x']; the same if y' < y], so ∂_xG, ∂_yG ≥ 0 and the part R_{k+1} ≤ |z| < R₀, where Θ ≤ 0, only adds to E₁ ≥ 0 ≥ E₂; it is ≤ Cb. So Theorem E applies at the scale L_{k+1} and gives ∫_{|z|<L_{k+1}}d ≤ K₁hL_{k+1} after a further time C(L_{k+1}/b)Λ₀. The times form a geometric series. The last scale satisfies 32Λ₀K₁h/ε₀ ≤ L_n ≤ (32Λ₀)²K₁h/ε₀, so ∫_{|z|<L_n}d ≤ CΛ₀²K₁²h². Insert this in the lower bound for the strain. ∎

*Remarks.* 1. This concerns part (c) of the task (two fronts that collide at a hyperbolic point). 2. *Why this does not give an exponent above 1.* In this class Θ = 0 on the y-axis in front of O, so condition (ii) of Theorem D fails.

## 3c. The collision when only the far inflow is controlled

Notation of Section 3b: Q = {x,y > 0}, G, V(z,z') = (∂_yG,−∂_xG), W[f] = ∫_QV(·,z')f(z')dz', e = (1,−1), (F1)–(F4). Now there is a background saddle of strain λ, and nothing at all is assumed about the deficit near the wall.

*Setting.* λ, b, κ > 0, 𝓛 ≥ C, X = C_*𝓛b/λ with a large absolute constant C_*, CX ≤ R₀ ≤ e^{𝓛}X, Q₀ = Q∩{|z| < R₀}. For 0 ≤ t ≤ T let u be a smooth divergence free velocity, u₁ odd in x and even in y, u₂ even in x and odd in y. Let ϑ be smooth, odd in x and in y, |ϑ| ≤ b, ‖∇ϑ‖_∞ ≤ e^{𝓛}b/X, ϑ_t+u·∇ϑ+κΛϑ = 0, and suppose
 (H1) −b ≤ ϑ ≤ 0 on Q₀; d = 1+ϑ/b ∈ [0,1];
 (H2) u = E+b(U−W[d1_{Q₀}]) on Q₀, U = ∫_{Q₀}V(·,z')dz', and for z ∈ Q, |z| ≤ R₀/2: E₁ ≥ 0.9λx−τ, E₂ ≤ −0.9λy+τ, |E| ≤ 2λ|z|+τ, where 0 ≤ τ ≤ 0.01b.
Let α(t) = ∫d over {x < R₀/4, R₀/8 < y < R₀/4} (deficit that arrives, far from the wall), a(t) = ∫_{0<x,y<X}d dz.

**Theorem E′.** [proved] There are absolute constants C, c₀ > 0 such that for 0 ≤ s ≤ t ≤ T
 (3.4) a(t) ≤ C[ e^{−c₀λ(t−s)/𝓛}𝓛R₀² + 𝓛² sup_{[s,t]}α + κ𝓛³R₀/λ + e^{−𝓛/3}X² ],
and u₁(ρ,0,t) ≥ 0.01b if (20a(t))^{1/2} ≤ ρ ≤ X/2. So for such ρ the mean of ∂_xu₁ over the segment of the wall from O to (ρ,0) is ≥ 0.01b/ρ.

*Proof.* Let χ₁ be smooth, non-increasing, χ₁(s) = 1 for s ≤ 1, 0 for s ≥ 2, |χ₁'| ≤ 2. Put
 D = dχ₁(x/X)χ₁(y/X), a₁ = ∫D, w = 5−(x−y)/X (so 3 ≤ w ≤ 7 on supp D),
 ω₂ = (1−χ₁(x/X))(X/x)^{1/2}χ₁(8x/R₀)χ₁(y/X), a₂ = ∫dω₂,
 ω₃ = (1−χ₁(y/X))(1+log(y/X))χ₁(8y/R₀)χ₁(8x/R₀), a₃ = ∫dω₃, ā₃ = ∫d(1−χ₁(y/X))χ₁(8y/R₀)χ₁(8x/R₀) ≥ a₃/(C𝓛),
 Z = ∫Dw+a₂+8a₃.
*Bounds for W.* (W1) ‖W[f]‖₂ = ‖f‖₂. (W2) If 0 ≤ f,g ≤ 1 have supports in |z| ≤ R₀, then ∫f|W[g]| ≤ C(∫f)(1+log⁺(R₀²/∫f)) (L^p bounds with p = 2+log⁺(R₀²/∫f)). Since log(R₀/X) ≤ 𝓛 and b𝓛 = λX/C_*, this gives: *for 0 ≤ f ≤ 1 with support in |z| ≤ R₀*
 (3.5) b∫f(|W[d1_{Q₀}]|+|U|)dz ≤ 0.01λX∫f+λe^{−𝓛}X³,
if C_* is large. [|U| ≤ C(1+log⁺(max(x,y)/min(x,y))), and 0 ≤ f ≤ 1 gives ∫f log⁺(X/min(x,y)) ≤ C(∫f)(1+log⁺(XR₀/∫f)). If ∫f ≥ e^{−2𝓛}X², all logarithms are ≤ C𝓛; otherwise the left side is ≤ Cb𝓛e^{−2𝓛}X².] Moreover U₁, −U₂ ≥ −C.
*1. The core.* ∇w = −e/X. In ∫Du·e the background gives ≥ −2τa₁. ∫DW[D]·e = ½∬D(z)D(z')K_s ≤ ½∬D(z)1_{Q₀}(z')K_s ≤ ½∫DU·e+0.015a₁ by (F1), (F3), and U·e ≥ 0.72 on supp D by (F2). This is exact, no smallness of d is used. The rest of the deficit, d1_{Q₀}−D, has three parts: in |z'| ≤ 2^{k₀}X its integral is ≤ C(a₂+ā₃); in {y' ≤ X, x' > 2^{k₀}X} and in {y' > X, |z'| > 2^{k₀}X} it gives |W| ≤ C2^{−k₀} on supp D, because |V(z,z')| ≤ C|z||z'|^{−3} for |z'| ≥ 2|z|. With a fixed large k₀ and (W1):
 −X^{−1}∫Du·e ≤ (b/X)[−0.25a₁+C(a₂+ā₃)] = (λ/(C_*𝓛))[−0.25a₁+C(a₂+ā₃)].
*2. Signs at the sides.* If 0 ≤ f ≤ 1 has support in {x ≥ X, |z| ≤ R₀/2}, then u₁^− ≤ (b|W|+Cb+τ−0.9λX)₊ there, and (3.5) for f1_{u₁<0} gives ∫fu₁^− ≤ λe^{−𝓛}X³. In the same way ∫fu₂⁺ ≤ λe^{−𝓛}X³ if f has support in {y ≥ X, |z| ≤ R₀/2}. So up to such errors the fluid with a deficit moves out through every side x = const ≥ X and down through every side y = const ≥ X. Below "err" stands for terms ≤ Cλe^{−𝓛/2}X².
*3. The fluxes.* Let dμ₁ = X^{−1}|χ₁'(x/X)|χ₁(y/X)dz, dμ₂ = X^{−1}|χ₁'(y/X)|dz. The terms in Z' in which χ₁(x/X) is differentiated are at most −3∫du₁⁺dμ₁+7∫du₁^−dμ₁ (from w) plus ∫du₁⁺dμ₁ (from ω₂), together ≤ err. The terms in which χ₁(y/X) is differentiated are at most
 ∫du₂^−[7χ₁(x/X)+(1−χ₁(x/X))χ₁(8x/R₀)−8χ₁(8x/R₀)]dμ₂+C∫du₂⁺dμ₂ ≤ err,
since the bracket is ≤ 0.
*4. The arms.* The derivative of (X/x)^{1/2} in ω₂ gives −∫du₁ω₂/(2x) ≤ −0.45λa₂+(2X)^{−1}∫dω₂(τ+Cb+b|W|) ≤ −0.4λa₂+err, by (3.5). The derivative of log(y/X) in ω₃ gives in the same way ≤ −0.8λā₃+err. The derivative of χ₁(8x/R₀) gives terms ≤ err by step 2. The derivative of χ₁(8y/R₀) gives the inflow, at most (C𝓛/R₀)∫d|u₂| over the region of α, which is ≤ C𝓛λα+err by |E| ≤ 2λ|z|+τ and (3.5).
*5. Viscosity.* Let q be the total weight, extended as an odd function of x and of y. It is ≤ C𝓛, has support in |z| ≤ R₀/2 and total variation ≤ C𝓛R₀. As in Theorem D, (κ/b)|∫_QqΛϑ| ≤ Cκ𝓛R₀(1+log⁺(‖∇ϑ‖_∞R₀/b)) ≤ Cκ𝓛²R₀.
*6. Sum.* For large C_*
 Z' ≤ −(0.25λ/(C_*𝓛))a₁−0.3λa₂−6λā₃+C𝓛λα+Cκ𝓛²R₀+err ≤ −(c₀λ/𝓛)Z+C𝓛λα+Cκ𝓛²R₀+err.
Integration, Z(s) ≤ C𝓛R₀² and a ≤ a₁ ≤ Z/3 give (3.4).
*7. The velocity on the wall.* V₁((ρ,0),z') = (y'/π)(|z'−(ρ,0)|^{−3}−|z'+(ρ,0)|^{−3}) ≥ 0, and it is ≥ 0.17/ρ² on the disc B of radius ρ/4 about (ρ,ρ/2), B ⊂ {0 < x,y < X}. So u₁(ρ,0) ≥ −τ+b∫_BV₁(1−d) ≥ −0.01b+0.17bρ^{−2}(0.19ρ²−a(t)) ≥ 0.01b if a(t) ≤ 0.05ρ². ∎

*Remark.* Theorems E and E′ complement each other: E′ removes any amount of old fluid by means of the background and brings the deficit down to the size of the arriving one at the scale X ~ b log/λ; from there Theorem E and Corollary E1 can be used at smaller scales, if the arriving front stays thin.

## 3c′. Strain b/h without any hypothesis on the shape of the arriving front

Notation of Sections 3b and 3c. In Corollary E1 the front has to be thin at every scale near O ("the inflow does not bunch"). This can be removed by an average over time. (Statement and proof were found by the second reader of this file; I have checked them.)

**Theorem E2.** [proved] There are absolute constants C with the following property. Let u be a smooth divergence free velocity, u₁ odd in x, u₂ odd in y, let ϑ be smooth, odd in x and in y, |ϑ| ≤ b, ϑ_t+u·∇ϑ+κΛϑ = 0, −b ≤ ϑ ≤ 0 on Q_{R₀}, d = 1+ϑ/b, and on Q_{R₀/8}
 u = E+b(U_{R₀}−W[d1_{Q_{R₀}}]), E₁ ≥ −τ, E₂ ≤ τ, 0 ≤ τ ≤ 0.01b, |E| ≤ E_*.
Let I be a time interval, |I| ≥ 3R₀/b, and ∫_{Q_{R₀}}d dz ≤ h₀R₀ for t ∈ I, where h₀ ≥ (κ/b)R₀ℓ, ℓ = 1+log⁺(‖∇ϑ‖_∞R₀/b). Put Λ₀ = 2+log(R₀/h₀), K = C(Λ₀+E_*/b)^C and assume h₀ ≤ R₀/K. Then there are ρ ≤ h₀K^{C log Λ₀} and an interval I' ⊂ I, |I'| ≥ h₀/b, such that for t ∈ I'
 u₁(ρ,0,t) ≥ 0.01b, and u₁(x,0,t) ≥ c b x/ρ−τ for 0 < x ≤ ρ.

*Proof. One step.* Let R ≤ R₀, |I_R| ≥ 3R/b, M_R(t) = ∫_{Q_R}d ≤ hR on I_R, h ≥ h₀, R ≥ K₂h, where K₂ is a large power of Λ₀+E_*/b. Put l = (hR/ε₀)^{1/2} (ε₀ from Theorem E); so M_R ≤ ε₀l², l ≤ R/(10³Λ₀). *Claim: there is I_l ⊂ I_R, |I_l| ≥ 3l/b, with M_l ≤ K₃hl on I_l, K₃ = C(Λ₀+E_*/b)⁴.* The velocity of the part R < |z| < R₀ of ϑ has u₁ ≥ 0 ≥ u₂ on Q_{R/8} and is ≤ Cb there (proof of Corollary E1); so u has the same form with R in place of R₀, with the same τ and with E_*+Cb.
(a) *Average.* Let Γ = 32Λ₀, g(s) = min(1,e^{−(|s|−Γl)/l}) for s ∈ ℝ, φ(s) = ∫_s^∞g ≤ 3Γl, ω = ω(|z|) = 1 for |z| ≤ R/16, = 0 for |z| ≥ R/8, |∇ω| ≤ 32/R, H = g(x−y)ω, D = dH, Y = ∫_Qdφ(x−y)ω. The function φ is constant on the incoming arm; so a deficit that arrives costs only O(Γl). As in Theorem E
 Y' = −∫Du·e+∫dφu·∇ω−(κ/b)∫_QφωΛϑ, ∫DW[d1_{Q_R}]·e = ½∬dd'HK_s+¼∬dd'(H−H')(P−P^T).
The first double integral contributes ≤ ½∫DU_R·e+0.015∫D by (F1), (F3). For the second one |P−P^T| ≤ Cr^{−2}, |g−g'| ≤ min(1,2r/l)max(g,g'), hence |H−H'| ≤ C(r/l)max(H,H')+C(r/R)max(g,g'); and ∫_{Q_R}d'r^{−1}dz' ≤ CM_R^{1/2} ≤ Cε₀^{1/2}l. So it is ≤ Cε₀^{1/2}[∫D+(l/R)M_R]. With (F2) and E·e ≥ −2τ
 ∫Du·e ≥ b(0.36−0.015−0.02−Cε₀^{1/2})∫D−CblM_R/R ≥ 0.3b∫D−Cblh.
By (W2) the term with ∇ω is ≤ C(Γl/R)[E_*M_R+bM_R(1+log⁺(R²/M_R))] ≤ CΓl(E_*+bΛ₀)h. The odd-odd extension of φω has the total variation ≤ CΓlR, so the viscous term is ≤ CκΓlRℓ ≤ CΓlbh. As 0 ≤ Y ≤ 3ΓlhR and |I_R| ≥ 3R/b, integration over I_R gives, because H = 1 on Q_{Γl},
 (3.12a) the mean over I_R of ∫_{Q_{Γl}}d dz is ≤ CΓ(Λ₀+E_*/b)hl.
(b) *From the mean to all times.* Choose 𝒥 ⊂ I_R of length 66Λ₀l/b on which this mean is at most twice as large, and let I_l be the second half of 𝒥. Let Y₁ be the functional of the proof of Theorem E at the scale L = l, with R there equal to Γl. It is allowed, since M_R ≤ ε₀l²; and the proof gives, with A(t) = ∫_{Q_{Γl}}d,
 Y₁' ≤ −(b/(11l))Y₁+C(E_*+bΛ₀)(A(t)+lh₀)+Cκl²ℓ.
[Λ₀ ≥ 1+log(l²/(A+lh₀)) holds because l ≤ R₀; τ costs 0.02b∫D as above.] So for t ∈ I_l
 M_l(t) ≤ (e/l)Y₁(t) ≤ (e/l)[3e^{−3Λ₀}ε₀l³+C(E_*+bΛ₀)(∫_𝒥A dt+|𝒥|lh₀)+Cκl²ℓ|𝒥|] ≤ K₃hl.
*Iteration.* R_{k+1} = (h_kR_k/ε₀)^{1/2}, h_{k+1} = K₃h_k, as long as R_k ≥ K₂h_k. As R_{k+1}/h_{k+1} ≤ (R_k/(ε₀h_k))^{1/2}, the logarithm of R_k/h_k is halved in each step up to a constant; so there are at most C log Λ₀ steps, and h_n ≤ K₃^{C log Λ₀}h₀. At the end R_n ≤ K₂h_n, and R_n ≥ (K₂/ε₀)^{1/2}h_{n−1} ≥ 1280h_n if K₂ ≥ (1280K₃)². With a = M_{R_n} ≤ h_nR_n and ρ = (20h_nR_n)^{1/2} ≤ R_n/8, step 7 of Theorem E′ gives u₁(ρ,0) ≥ 0.01b. On the disc B used there also V₁((x,0),z') ≥ cx/ρ³ for 0 < x ≤ ρ; this is the second bound. ∎

## 3d. The strain can grow by a power of M: a global example

**Theorem H.** [proved, but it uses Sections 7.1–7.5 (up to (7.6)) of `sqg-gradient-growth-6/constructor_A.md`, which had no independent audit] For every ε ∈ (0,1/40) and all small κ there are a torus and a smooth Θ₀ on it with |Θ₀| ≤ 1, ‖∇Θ₀‖_∞ ≤ κ^{−ε}, whose solution of (SQG_κ) has at some time t ≤ κ^{−ε} a point z and a unit vector e with −e·∂_eu(z,t) ≥ κ^{−2/3+4ε}.
In the normalization κ = 1: for every β < 2/3 there are arbitrarily large M and data with ‖θ₀‖_∞ ≤ M for which the compression −e·∂_eu reaches M^β‖∇θ₀‖_∞.

So the strain does not stay comparable with the initial gradient. (For an exponent above 1 in the growth of ∇θ a compression ≫ N(0) is necessary, by Proposition 4; it is not sufficient. The exponent was 1/4 in the first version; the split of the viscous source in Step 5 and Theorem E2, which give 2/3, were found by the second reader and checked by me.)

*Conventions.* As in Section 7 of target 6 ("[6]" below): 𝓛 = log(1/κ), b = κ^ε, S = (ℝ/2πLℤ)×ℝ, now with L = 𝓛³ (in [6] L = 𝓛²; any fixed power of 𝓛 is allowed there); 𝒦 = factors ≤ exp((log 𝓛)^C) = κ^{−o(1)}; F, ψ, θs = F(ψ) from Lemma 7.1 of [6] (Λψ = F(ψ), ψ odd in x and in y, ψ_y > 0 for 0 < x < πL, inflow along the x-axis, outflow along the y-axis); V = F'(ψ), Q(f) = ⟨Λf,f⟩−∫Vf².
*A priori bound.* If ‖∇Θ(t)‖_∞ > κ^{−2} at some time t ≤ κ^{−ε}, then Proposition 4 of [6] gives a compression ≥ cκ^{−1} at an earlier time, and the theorem holds. So we assume ‖∇Θ‖_∞ ≤ κ^{−2} on [0,κ^{−ε}]. [In [6] the bound κ^{−1} was used; it enters only through logarithms and through the size of a small disc in Lemma 7.4 (i), where the number n of steps has to be increased.]

**Step 1: background with walls.** Let Y_w ≥ L² be of type 𝒦 (fixed in Step 2). We work with functions of period 2πL in x that are odd in x and odd about y = Y_w and y = −Y_w (period 4Y_w in y): this class is preserved. Let ψ_g(x,y) = ψ(x,y) for |y| ≤ Y_w/2 and ψ_g(x,y) = ψ(x,Y_w−y) for Y_w/2 ≤ y ≤ Y_w (smooth partition near y = Y_w/2; ψ_g is odd about y = Y_w and is defined for y < 0 by ψ_g(x,−y) = −ψ_g(x,y)). By the decay of ψ_y (Section 7.2 of [6], rate 1/𝒦) ψ(x,y) differs from its limit for y → ∞ by at most 𝒦e^{−y/𝒦}; so Λψ_g = F(ψ_g)+O(κ^{10}), with derivatives, if Y_w is a sufficiently large factor of type 𝒦. The point P = (0,0) is a saddle with inflow along the x-axis; it does not lie on a line of oddness in y. The points O = (0,±Y_w) are saddles on the walls, with inflow along x = 0 and outflow along the wall.

**Step 2: stability up to a time T_* of type 𝒦.** *Coercivity.* Let Q_g(f) = ⟨Λf,f⟩−∫F'(ψ_g)f² over one cell |y| < Y_w, for f odd in x and odd about y = ±Y_w. Then
 (3.6) ‖f‖²_{H^{1/2}} ≤ 𝒦[Q_g(f)+|∫fρ_P|²], ρ_P = F'(ψ)ψ_y near P.
Take a partition φ_P²+φ_w² = 1, φ_P = 0 for |y| ≥ Y_w/2, φ_w = 0 for |y| ≤ Y_w/4, |∇φ| ≤ C/Y_w, both even about y = ±Y_w. Then Q_g(f) ≥ Q_g(φ_Pf)+Q_g(φ_wf)−(C/Y_w)‖f‖₂². For φ_Pf the Corollary of Lemma 7.2 in [6] gives (3.6). Near a wall use y' = Y_w−y: φ_wf is odd in y', the potential is F'(ψ(x,y')), and Lemma 7.2 gives inf_a‖φ_wf−aψ_{y'}‖² ≤ 𝒦Q; since ψ_{y'} is even in y', it is orthogonal to φ_wf, so ‖φ_wf‖² ≤ 𝒦Q(φ_wf). Finally take Y_w larger than twice the constant of the error term.
*Stability.* The torus has a size of type 𝒦, so no weights are needed. Let ψ_g^Y be ψ_g with the part near P shifted by Y in y, θ^Y = F(ψ_g^Y), 𝓕' = F, Φ the convex dual of 𝓕, D(θ,p) = Φ(θ)+𝓕(p)−pθ ≥ c(θ−F(p))² for |θ| ≤ 1 (Section 7.3 of [6]), ζ_* = Θ−θ^Y, h = Λ^{-1}ζ_*, N_*² = ∫ζ_*² (integrals over one cell) and
 𝒜 = ∫D(Θ,ψ_g^Y)−½∫ζ_*h.
Since Λ^{-1}θ^Y = ψ_g^Y+O(κ^{9}), 𝒜 = ∫Φ(Θ)−½∫ΘΛ^{-1}Θ+const+O(κ^8), where the constant does not depend on Y up to O(κ^8). For κ = 0 both integrals are conserved; the dissipation changes them by −κ∫Φ'(Θ)ΛΘ+κ∫Θ² ≤ κ𝒦 per unit of time. So 𝒜(t) ≤ 𝒜(0)+κ𝒦 ≤ 𝒦b for t ≤ T_*. On the other side 𝒜 ≥ ½Q_{g,Y}(h)−C∫|h|³ (take the supremum over p in D ≥ pθ−𝓕(p)+… at p = ψ_g^Y+h) and 𝒜 ≥ c∫ζ_*²−½∫ζ_*h. Choose Y = Y(t) with ∫ζ_*∂_yψ(x,y−Y) = 0 near P; this number is ∫hρ_P up to O(κ^8). Then (3.6) and |h| ≤ 𝒦N_*^{1/2} give N_*² ≤ 𝒦𝒜+𝒦N_*^{5/2}+κ^7, and by continuity N_*² ≤ 𝒦b on [0,T_*]. Differentiating the condition for Y gives |Y'| ≤ 𝒦(N_*+κ), so |Y| ≤ 𝒦b^{1/2}. Result: ‖Θ(t)−F(ψ_g)‖_{L²} ≤ δ = κ^{ε/3} for t ≤ T_*, if the datum is F(ψ_g)+η₀ with |η₀| ≤ b supported in {|ψ_g| ≤ 1/8}.
*Tube.* Lemma 7.4 and (7.6) of [6] hold for t ≤ T_* with the same proofs (with integrals over the torus in place of the weights in y), N_p = {|ψ_g| < p} (now also a neighbourhood of the walls). So Θ = Θ_out+Θ_in, both solve the linear equation with the velocity u; |Θ_out| ≤ κ𝒦 on N_{1/2}; |u−∇^⊥ψ_g| ≤ δ₁ = κ^{ε/4} on N_{9/16}; u = V_e+∇^⊥Λ^{-1}(Θ_in+ρ_o) on N_{5/16}, V_e = ∇^⊥ψ_e smooth, |∂^j(ψ_e−ψ_g)| ≤ 𝒦δ, |ρ_o| ≤ κ𝒦.

**Step 3: datum.** Lengths of type 1/𝒦, chosen in this order (after Y_w and T_*): r₀, x_w, x_p; see Steps 4 and 6. For 0 < x < πL, |y| < Y_w let η₀ = bS₁(x/x_p)S₁((Y_w−|y|)/x_p)χ₀(ψ_g)χ₁(4x/L), S₁ smooth, odd, non-decreasing, = 1 on [1,∞), χ₀ = 1 on [−1/16,1/16], = 0 outside [−1/8,1/8]; Θ₀ = F(ψ_g)+η₀, extended by the symmetries. Then |Θ₀| ≤ 1, ‖∇Θ₀‖_∞ ≤ 𝒦. By the maximum principle on the cell 0 ≤ Θ_in ≤ b for 0 < x < πL, |y| < Y_w. Let ζ = b−Θ_in ∈ [0,b] there. ‖∇Θ_in‖_∞ ≤ κ^{−5} (linear equation with ‖∇u‖_∞ ≤ κ^{−2−o(1)}: smoothing on time steps κ³).

**Step 4: travel time, and where there is no deficit.** *The arm.* For r₀ ≤ y ≤ y_* := Y_w−r₀/64 let U_a(y) = ∂_xψ_g(0,y) ≥ 1/𝒦 (positivity of ψ_x, Lemma 7.1 of [6]) and 𝔱(y) = ∫_{r₀}^y dy'/U_a(y') (travel time on the axis of the arm). Let q₁ = C₃λ_sr₀², C₃ such that |ψ_g| ≤ q₁ for |x|, |y−Y_w| ≤ r₀. For r₀ ≤ y ≤ y_* the set {|ψ_g| ≤ 2q₁} lies in |x| ≤ 𝒦r₀ (it has width ~ r₀² in the middle of the arm and ~ r₀ at its two ends), and there |∂_xψ_g−U_a(y)| ≤ 𝒦x²U_a(y) (near P and near the wall ψ_g is odd in y, resp. in Y_w−y, so both sides contain this factor). Since u is ∇^⊥ψ_g up to 𝒦δ+Cb𝓛,
 (3.7) |u₂/U_a(y)−1| ≤ η := 𝒦r₀²+𝒦(δ+b𝓛)/r₀ for r₀ ≤ y ≤ y_*, |ψ_g| ≤ 2q₁.
As 𝔱(y_*) ≤ 𝒦°(Y_w+log(1/r₀)), where 𝒦° does not depend on r₀, and the first term of η is 𝒦°r₀², we can choose r₀ such that ηT_* ≤ 1 with T_* := 4(𝔱(y_*)+L). [The restriction to a thin tube is needed: farther from the axis the fluid in the arm has another speed, and the arm is long.]
*Clean regions.* Put q₀ = C x_p log L; where η₀ < b, 0 < x ≤ L/4, |ψ_g| ≤ 1/16, we have |ψ_g| ≤ q₀. Let T_s = L/(32C₁log L), C₁log L ≥ sup|u| on N_{9/16}; so T_s ≥ 𝓛^{5/2}. Define y_−(t) for t ≥ T_s by 𝔱(y_−(t)) = (1+2η)(t−T_s). Then
 (3.8) ζ ≤ κ𝒦 for t ≤ T_s on {3q₀/2 ≤ |ψ_g| ≤ 1/64, 0 < x ≤ L/6} and on {|y| ≤ 1, r₀/2 ≤ x ≤ L/8, |ψ_g| ≤ 1/64};
 (3.9) ζ ≤ κ𝒦 for T_s ≤ t ≤ T_* on {2q₀ ≤ |ψ_g| ≤ q₁, 0 < x ≤ L/8, y ≥ r₀, 𝔱(y) ≥ 𝔱(y_−(t))+2} (𝔱 is continued smoothly beyond y_*, with 0 ≤ 𝔱' ≤ 1/U_a and total increase ≤ 1/100).
*Proof.* As in Lemma 7.4 (ii), (iii) of [6]: for i = 0,…,n, n ~ 1/ε, compare ζ with Z_i = A_i(H_i+H_i^{out}+H_i^{far})+(κb+A_iδ₁)𝒦t on the domain where all three cut-offs are < 1; A₀ = b, A_{i+1} = 𝒦(κb+A_iδ₁). The cut-offs are nested: where one of the level i+1 is not 0 or 1, all those of level i vanish, so ζ ≤ A_{i+1} near the boundary of the next domain, and the values ζ ≤ b outside enter only through κΛ (the term κb). They are of the following kinds; S is non-decreasing from 0 to 1. H: for the first set a function of |ψ_g| that is 1 for |ψ_g| ≤ q₀ (|u·∇ψ_g| ≤ 𝒦δ₁); for the second set 1−S((4x/r₀)−1)S(2−|y|), where the x-derivative meets u₁ ≤ 𝒦δ₁ (−∂_yψ_g ≤ 0 for x > 0, |y| ≤ 2) and the y-derivative meets sgn(y)u₂ ≥ −𝒦δ₁. H^{out}: a function of |ψ_g| that is 1 near |ψ_g| = 1/32 in (3.8), near |ψ_g| = 2q₁ in (3.9). H^{far} in (3.8): S(x−x_f(t)), x_f(t) = L/4−3−2C₁(log L)t, so ∂_tH+u·∇H ≥ 0. H^{far} in (3.9): S(𝔱(y_−(t))+1−𝔱(y)) (= 1 for y ≤ r₀), so ∂_tH+u·∇H = S'·(1+2η−u₂/U_a) ≥ 0 by (3.7), together with S(x−L/7), because in the tube with y ≥ 3 and x ≥ L/7 (near the wall) the fluid moves away from x = 0. After n steps A_n ≤ κ𝒦. ∎

**Step 5: the front near P is thin.** *Splitting of the source.* On the cell 𝒞 = {0 < x < πL, |y| < Y_w} we have Λf = βf+∫_𝒞k(z,z')(f(z)−f(z'))dz' for functions with the symmetries, k > 0, β ≤ C/dist(z,∂𝒞)+𝒦; so ζ_t+u·∇ζ+κΛζ = κβb. The impulse ∫xζ ~ κb comes from the viscous tail ζ ~ κb/x far from the wall x = 0, not from the core of the layer; so we separate the tail. Let n = ⌈60/ε⌉, X₀ = (κb²)^{1/3}, 𝒯f(z) = ∫_{|z−z'|≥r₀/(8n)}k(z,z')f(z')dz', and ζ = ζ^c+ζ^t with
 ζ^c_t+u·∇ζ^c+κ(Λ+𝒯)ζ^c = κβb1_{dist≤X₀}, ζ^c(0) = ζ(0); ζ^t_t+u·∇ζ^t+κΛζ^t = κβb1_{dist>X₀}+κ𝒯ζ^c, ζ^t(0) = 0.
Λ+𝒯 is Λ without the arrivals after jumps longer than r₀/(8n), so both equations have the maximum principle and ζ^c, ζ^t ≥ 0. Hence
 (3.10) sup ζ^t ≤ 𝒦κb/X₀, ∫_𝒞ζ^t dz ≤ 𝒦κb for t ≤ T_*, and ζ^c ≤ κ^{10} for t ≤ T_s on {|y| ≤ 1, r₀/2 ≤ x ≤ L/8, |ψ_g| ≤ 1/64}.
[The last claim is the comparison of Step 4 for the second set: there is no source, and jumps are shorter than the steps of the nested cut-offs, so A_{i+1} = 𝒦δ₁A_i.]
*Impulse.* For x > 0 let G_1 be the kernel of Λ^{-1} for functions odd in x; ∂_yG_1 is antisymmetric in (z,z') and |∂_yG_1| ≤ Cr^{−2}min(1,xx'/r²), so ∫_{|z'|≤8r₀}r|∂_yG_1(z,z')|dz' ≤ Cx(1+log(r₀/x)). Let r_j = r₀(1+j/n), g_j = g_j(y) = 1 for |y| ≤ r_j, 0 for |y| ≥ r_{j+1}; g_* = g_*(x) = 1 for x ≤ r₀, 0 for x ≥ 3r₀/2; I_j(t) = ∫_{x>0}xζ^cg_jg_*dz, m_j = ∫_{x>0}ζ^cg_jg_*dz. Then
 I_j' = ∫ζ^cu₁g_jg_*+∫xζ^cu₂g_j'g_*+∫xζ^cu₁g_jg_*'+κ∫xg_jg_*[βb1_{dist≤X₀}−(Λ+𝒯)ζ^c].
 – Second term: ≤ 0, because sgn(y)u₂ ≥ λ_sr₀/2−Cb𝓛 > 0 for r₀ ≤ |y| ≤ 2r₀, λ_s = ∂_x∂_yψ(0,0) ∈ [c,C log L]. Third term: ≤ κ^{9} by (3.10).
 – Fourth term: κb∫xβ1_{x≤X₀}g_jg_* ≤ CκbX₀; and Λ+𝒯 applied to xg_jg_* is ≥ −𝒦x, and it is ≥ 0 at distance > r₀/(8n) from the support; so the rest is ≤ κ𝒦I_{j+2}.
 – First term: V_e contributes ≤ −(λ_s−1/𝓛)I_j if r₀ is small. Write Θ_in = (b−ζ^c−ζ^t)g_{j+2}g̃+rest, g̃(x) = 1 for x ≤ 2r₀, 0 for x ≥ 4r₀. The rest and bg_{j+2}g̃ give u₁ ≤ (Cn²b𝓛/r₀)x on the support of g_jg_*. The part −ζ^cg_{j+2}g̃ gives
 ½∬ζ^cζ^c'[g_jg_*(z)g_{j+2}g̃(z')−g_jg_*(z')g_{j+2}g̃(z)]∂_yG_1 ≤ (Cnb𝓛/r₀)(I_{j+3}+κ^{9}),
 since the bracket is ≤ Cnr/r₀. The parts −ζ^tg_{j+2}g̃ and ρ_o give velocities whose L^p norms, p = 𝓛, are ≤ 𝒦κb/X₀; their contribution is ≤ (𝒦κb/X₀)(m_j+κ^{20}).
As 0 ≤ ζ^c ≤ b, we have m_j² ≤ Cr₀bI_j. With ν_b = Cn²b𝓛/r₀+κ𝒦 ≤ κ^{ε/2}
 I_j' ≤ −(λ_s−3/𝓛)I_j+ν_bI_{j+3}+𝒦(κ²b³X₀^{−2}+κbX₀)+κ^{8}.
As I_j ≤ 𝒦b always, iteration over j = 0,3,…,n and the choice of X₀ give I_0(t) ≤ 𝒦(e^{−(λ_s−3/𝓛)t}b+κ^{4/3}b^{5/3}). With t₁ = 2𝓛/λ_s and m_0² ≤ Cr₀bI_0, and with (3.10) for ζ^t,
 (3.11) ∫_{0<x<r₀,|y|<r₀}ζ dz ≤ 𝒦κ^{2/3}b^{4/3} for t₁ ≤ t ≤ T_s.

**Step 6: transport along the arm.** Let x_w > 0 be so small that |ψ_g(x,y)| ≤ q₁ for x ≤ x_w, r₀ ≤ y ≤ y_*. Define y_+(t) for t ≥ t₁ by 𝔱(y_+(t)) = min{(1−2η)(t−t₁), 𝔱(y_*)}, and consider the region
 𝓡(t) = {0 < x < r₀, |y| < r₀} ∪ {0 < x < x_w, r₀ ≤ y < y_+(t)} for t₁ ≤ t ≤ T_s, 𝓡(t) = {0 < x < x_w, y_−(t) < y < y_+(t)} for t ≥ T_s.
By (3.7) fluid leaves 𝓡 through y = y_+ (it is faster) and through y = y_− (it is slower); it also leaves through y = −r₀ and through {x_w ≤ x ≤ r₀, y = r₀}. Through the sides x = r₀ and x = x_w only fluid with ζ ≤ κ𝒦 can enter, by (3.8), (3.9): on x = x_w, y ≥ r₀, we have q₁ ≥ |ψ_g| ≥ x_w/𝒦 ≥ 2q₀ if x_p is small enough. [For t ≥ T_s use the region with 𝔱(y) > 𝔱(y_−(t))+2 instead; its lower end moves in the same way.] The dissipation creates at most κ𝒦 per unit of time (as in Theorem D: the perimeter of 𝓡 is of type 𝒦, and ‖∇Θ_in‖_∞ ≤ κ^{−5}, so the logarithm is ≤ C𝓛). With (3.11)
 (3.12) ∫_{𝓡(t)}ζ dz ≤ 𝒦κ^{2/3}b^{4/3} for t₁ ≤ t ≤ T_*.
The curves y_+ and y_− pass a given height at times that differ by at least T_s−t₁−4ηT_*−2 ≥ T_s/2. Since Y_w ≥ L², also 𝔱(y_*) ≥ T_s. So there is an interval J ⊂ [T_s,T_*] of length ≥ T_s/3 ≥ 𝓛^{9/4} during which y_+(t) = y_* and 𝔱(y_−(t))+4 ≤ 𝔱(Y_w−r₀/16).

**Step 7: the wall.** On the upper wall use the reflected solution Θ^♯(x,y) = −Θ(x,Y_w−y), again a solution of (SQG_κ), odd in x and in y, with the velocity u^♯; ϑ(x,y) = −Θ_in(x,Y_w−y) solves the linear equation with u^♯. Apply Theorem E′ on J with λ = λ_s, 𝓛_E = 40𝓛 in place of 𝓛, R₀ = r₀/4 (then R₀/4 = r₀/16, R₀/8 = r₀/32), X = C_*𝓛_Eb/λ_s.
 (H1): −b ≤ ϑ ≤ 0 for x, y > 0 near O, d = ζ/b. (H2): near O we have ψ_g(x,Y_w−y) = ψ(x,y) = λ_sxy(1+O(𝒦|z|²)), the stream function of Θ^♯ is −ψ_g(x,Y_w−y) plus corrections, and ∇^⊥(−λ_sxy) = (λ_sx,−λ_sy). The corrections to E are: V_e−∇^⊥ψ_g, which is smooth and has the symmetries, so its components are ≤ 𝒦δ|x|, 𝒦δ|y|; the velocity of the part |z| ≥ R₀ of ϑ, for |z| ≤ R₀/2 smooth with the symmetries, ≤ 𝒦b|x|, 𝒦b|y|; the velocity of ρ_o, ≤ κ𝒦 =: τ ≤ 0.01b. For small r₀ this gives (H2).
 The deficit α(t), t ∈ J: it is at the heights Y_w−r₀/16 < y < Y_w−r₀/32 and in x < r₀/16. Where x ≤ x_w it is in 𝓡(t), so (3.12) applies; where x ≥ x_w we have q₁ ≥ |ψ_g| ≥ x_wr₀/𝒦 ≥ 2q₀, and (3.9) applies. As d = ζ/b, this gives sup_Jα ≤ 𝒦κ^{2/3}b^{1/3}. Let J' be the second half of J. Its distance from the beginning of J is ≥ 𝓛^{9/4}/2, so the first term in (3.4) is ≤ κ^{10} there, and
 a(t) = ∫_{0<x,y<X}d dz ≤ 𝒦κ^{2/3}b^{1/3} for all t ∈ J'.
**Conclusion.** Now use Theorem E2 on J' with R₀ := X and h₀ := 𝒦κ^{2/3}b^{1/3}/X ≤ 𝒦κ^{2/3}b^{−2/3}. Its hypotheses hold: |J'| ≥ 𝓛^{9/4}/2 ≥ 3X/b, because X/b = 40C_*𝓛/λ_s; the part X < |z| < r₀/4 of ϑ only adds to E₁ ≥ −τ, E₂ ≤ τ; |E| ≤ E_* = C𝓛b for |z| ≤ X/8; h₀ ≥ (κ/b)X·C𝓛; and h₀ ≤ X/K, since b = κ^ε, ε < 1/40. All factors K^{C log Λ₀} are of type 𝒦. So there are t ∈ J' and ρ ≤ 𝒦κ^{2/3}b^{−2/3} with u₁^♯(ρ,0,t) ≥ 0.01b, while u₁^♯(0,0,t) = 0. Hence at some point of the wall ∂_xu₁^♯ ≥ 0.01b/ρ ≥ κ^{−2/3}b^{5/3}/𝒦 ≥ κ^{−2/3+2ε}. On the wall ∂_xu₂^♯ = 0 and ∂_yu₂^♯ = −∂_xu₁^♯; with e = (0,1), −e·∂_eu^♯ = ∂_xu₁^♯. This proves the first statement (choose Y_w with 4Y_w ∈ 2πLℕ; then the solution is periodic on a square torus). The second one follows with the scaling of the Corollary of Theorem D: the quotient of the compression and of the initial gradient does not change, and M = 1/κ. ∎

*Remarks.* 1. The exponent 2/3 is the natural limit of the argument in Step 5 (balance of the tail with the layer). With a front of thickness κ^{1−Cε} at P for all t ∈ [t₁,T_s], Steps 6, 7 would give every β < 1. The front analysis of Sections 7.5–7.8 of [6] stops when the thickness reaches κ^{1−ε}, at a time ~𝓛, and a longer window is needed here; this was not worked out. 2. The strain acts for a time that is long compared with ρ/b and at all scales x ≤ ρ on the wall (Theorem E2). 3. In the example Θ = 0 on the incoming streamline of O. For an exponent above 1 one needs the same with a value m ≠ 0 there (Sections 3e, 4.5–4.8).

## 3e. Steady collision states: existence, and no growing modes, also without the symmetry in x

[The positivity in (b), also for states with content, was found independently by the second reader.] The obstacle in Section 4.5 is the core with a value m ≠ 0. A first question is whether the core is unstable when the symmetry in x is broken. The answer at the level of the linearized inviscid equation is no.

*Notation.* H = {y > 0}, z̄ = (x,−y), G_H(z,z') = (1/2π)(|z−z'|^{−1}−|z−z̄'|^{−1}) > 0, the kernel of Λ^{-1} for functions odd in y; 𝒢_Hf = ∫_HG_H(·,z')f(z')dz'. Q, G as in Section 3b.

**Theorem S.** [proved]
*(a) Existence.* Let F ∈ C^∞(ℝ) be odd, non-decreasing, F = 1 on [1,∞). There is ψ ∈ C^∞(ℝ²), odd in x and in y, with ψ = Λ^{-1}F(ψ), that is ψ = ∫_QG(·,z')F(ψ(z'))dz' on Q, with ψ_x > 0 for y > 0, ψ_y > 0 for x > 0, F(ψ) = 1 on {x,y > K} (K absolute), and 0 < s := ψ_xy(0) < ∞. For J, q > 0 the function Θ_{J,q}(z) = JF(ψ(Jz/q)) is a steady solution of the inviscid equation; it has the values ±J outside layers of flux q along the axes, the core has the radius ~q/J, and the strain at 0 is sJ²/q.
*(b) Positivity.* Let F ∈ C¹(ℝ) be non-decreasing with values in a bounded interval (F(0) ≠ 0 is allowed), and let ψ be a function on H, ψ = 0 on ∂H, with
 (3.13) v := ψ_x > 0 on H, v = 𝒢_H(F'(ψ)v).
[This holds for (a), and for every state Θ = F(ψ) on H, extended oddly in y, with ψ = Wy+𝒢_HF(ψ), W a constant wind, that is monotone in x (the integral converges only if Θ̄(r) → 0 at infinity in the sense of Section 4.8, a condition on the tilt of the arm). Such states may be asymmetric and may have the value F(0) ≠ 0 on the separating streamline. Direction of the flow: with ψ_x > 0 the fluid comes in along the wall; for the collision, where it comes from the interior and leaves along the wall, apply the theorem to (−Θ,−ψ) and −F(−·).] Put V = F'(ψ). Then for every g with ∫_HVg² < ∞
 (3.14) 𝓔(g) := 2∫_HVg²−2∫_HVg𝒢_H(Vg) = ∬_{H×H}G_H(z,z')V(z)V(z')v(z)v(z')(g(z)/v(z)−g(z')/v(z'))²dzdz' ≥ 0.
*(c) No growing modes.* The linearized equation f_t+u_s·∇f+u_f·∇F(ψ) = 0, u_s = ∇^⊥ψ, u_f = ∇^⊥𝒢_Hf, in the class f = Vg (perturbations inside the layers) reads g_t+u_s·∇(g−𝒢_H(Vg)) = 0. Suppose |u_s| ≤ C(1+log⁺|z|+log⁺(1/y)), v ≤ Cy(1+log⁺(1/y))(1+log⁺|z|) and ∫_HVv² = ∞ (this is so if the arm x ≈ 0 is infinitely long). If g ≠ 0, ∫_HVg² < ∞ and e^{μt}g is a solution, then Re μ = 0.

*Proof.* (a) Let ψ_0 = 𝒢1, 𝒢f = ∫_QG(·,z')f(z')dz'; the integral converges since G = O(xyx'y'|z'|^{−5}) at infinity; ψ_0 is homogeneous of degree 1 and positive. Let D_K = {x,y > K}. By scaling 𝒢1_{D_K}(z) = K(𝒢1_{D_1})(z/K), and 𝒢1_{D_1} ≥ c > 0 on D_1 [it is increasing in x and y, see below, and positive at (1,1)]. So for K = 1/c the function ψ_− = 𝒢1_{D_K} satisfies ψ_− ≥ 1 on D_K, hence F(ψ_−) ≥ 1_{D_K} and 𝒢F(ψ_−) ≥ ψ_−; and 𝒢F(ψ_0) ≤ ψ_0, ψ_− ≤ ψ_0. As G > 0 and F is non-decreasing, ψ_{n+1} = 𝒢F(ψ_n) decreases from ψ_0 to a solution ψ ≥ ψ_−. If f ≥ 0 on Q is non-decreasing in x and y, then so is 𝒢f: ∂_x of the odd extension of f is, for y > 0, a non-negative measure (it contains 2f(0+,y) on x = 0) and odd in y, and Λ^{-1} of it is ≥ 0 for y > 0. So all ψ_n, and ψ, are non-decreasing in x and y; ψ_x = 𝒢_H(F'(ψ)ψ_x) ≥ 0 is not identically 0, hence > 0 on H. Smoothness: F(ψ) is bounded, so ψ is C^{1/2} locally, then bootstrap. s = (6/π)∫_Qx'y'|z'|^{−5}F(ψ)dz' is positive, and finite because F(ψ) ≤ min(1,C|ψ|) and |ψ| ≤ Cxy near 0 (ψ is smooth and odd in both variables). Scaling: ψ_q(z) = qψ(Jz/q) satisfies Λψ_q = JF(ψ_q/q).
(b) Expand the square in (3.14); by symmetry and (3.13) the two square terms give 2∫_HVg²v^{−1}𝒢_H(Vv) = 2∫_HVg². The three integrals converge absolutely, the mixed one by Schur's test: ∬G_HVV'|gg'| ≤ ½∬G_HVV'(g²v'/v+g'²v/v') = ∫_HVg².
(c) With f = Vg we have u_f·∇F(ψ) = V u_f·∇ψ = −V u_s·∇𝒢_Hf, and u_s·∇V = 0. Let k = g−𝒢_H(Vg); by (b) ∫_HV|k|² < ∞, and μg = −u_s·∇k. Multiply by V k̄χ, χ = ω(|z|/R)ω₂(y/δ), ω₂ = 0 for y < δ, = 1 for y > 2δ: μ∫_HVg k̄χ = −∫_HV k̄χu_s·∇k, and the real part of the right side is ½∫_HV|k|²u_s·∇χ (u_s is C¹ on the support of χ; for k ∈ L² use the commutator lemma for C¹ fields). The radial part of this is ≤ C(log R+log(1/δ))R^{−1}∫_HV|k|², the part near the wall is ≤ C log(1/δ)·log R·a(δ), a(δ) = ∫_{δ<y<2δ}V|k|², by the bound for v. Take δ = 2^{−j}, R = j². As Σ_ja(2^{−j}) < ∞ and Σ_j1/(j log j) = ∞, we have a(2^{−j})j log j → 0 along a subsequence, so both parts tend to 0 and Re(μ∫_HVg k̄) = 0. But 2∫_HVg k̄ = 𝓔(g) (real; for complex g the sum of the real and imaginary parts). So Re μ·𝓔(g) = 0. If 𝓔(g) = 0, then g = cv on {V > 0} by (3.14) (the kernel is positive and v > 0), and ∫Vv² = ∞ gives c = 0. ∎

*What this means.* The only neutral direction of 𝓔 is g = ψ_x, the translation of the whole state along the wall; for an infinitely long arm it has infinite norm: the far part of the arm holds the core in place. So the collision state of rule (R2) is not destroyed by an exponentially growing asymmetric mode of the inviscid linearized equation, and neither are the states with content F(0) ≠ 0. This supports an exponent above 1. *What it does not give:* neutral (oscillating) modes are not excluded (none was seen in the numerical test of Section 4.9); nothing is said about the nonlinear evolution over a power of 1/κ of turnover times; and existence is proved only in the symmetric case (a).

## 4. The mechanisms of the task, one by one   [heuristic, except where Theorems A, B, D, E are quoted]

Units: |Θ| ≤ 1, viscosity κ; N(0) = initial gradient. J = jump of the first structure, h₁ its thickness, S its strain, m = height of the second front.

**4.1 Three rules.**
- *(R1) Count.* S ~ J/h₁ and the second front has the gradient ~mS/κ, m ≤ J (for |Θ| ≤ 1 Theorem D gives ≥ m²S/κ up to a logarithm, Proposition 4 of target 6 gives ≤ CS/κ). This beats N(0)/κ only if S/N(0) ≫ 1/m. So the first structure has to be thinned by more than the factor 1/J.
- *(R2) Flux.* In a steady collision state Θ = F(ψ) with a transition layer of flux q the core has the radius q/J and the strain J²/q. The strain grows only if q falls. If the saddle that makes the first front lies on a line of oddness, fluid with small values keeps arriving along this line, q does not fall, and S stays ≤ N(0).
- *(R3) Content.* At the second saddle the fluid that meets the wall must have a value ≠ 0 (condition (ii) of Theorem D). In a class that is odd in both variables this value is 0.

**4.2 The width shock (points (a), (b) of the task).** It exists inside the life time of the front and needs no prepared datum (Theorem A (ii)), but in the arcsine closure it does not make the front thinner (Theorem A (iii)); so no gradient above that of a flat front is to be expected. After the shock the front has a jump of the thickness on its own scale. In the frame of the jump the fluid on the axis is faster than the jump on both sides (u₂ is largest at x = 0 and the speed of the jump is [ūh]/[h] < ū₂ < ū₁, ū = mean over the front), so no stagnation point on the axis is to be expected. Stagnation points at the edge of the thick side are possible; nothing is known about their life time. *Blocked by:* no control of the flow at the scale h for log(1/κ) turnover times.

**4.3 A perturbation prepared in the datum, with the right phase.** A thin strip (two fronts of opposite sign) in a strain becomes unstable when its wave number k(t) = Ke^{−λt} passes the neutral value ~1/h(t); the slowly growing wave carries saddles of strain ~ r^{1/2}J/h₁ for a long time (r = relative amplitude). This is one step of the inviscid cascade in the 2026 manuscript of L. Silvestre. Seeds of size h₁^{C} at time 0 are enough. *Blocked by:* (1) the second structure perturbs the strip, and all longer waves of the strip then grow by exp(c·number of turnover times); (2) the second front does not lie on a line of oddness, so Theorem D does not apply. In that cascade itself the amplitudes are exponentially small; with viscosity it can be followed only to a growth ~ exp((log log M)²).

**4.4 A corner of the front.** A corner gives the strain J/r at the distance r. But a front that is made by compression is stretched along itself at the same rate, so corners present at time 0 are straightened: a corner at the scale h₁ has to be made by the front itself.

**4.5 A front that runs into a line of oddness (two fronts that collide at a hyperbolic point).** The best candidate; its first half is Theorem H. F₁ is made at a saddle P that does not lie on a line of oddness and runs along its outflow line into the wall at O; with its mirror image it forms the collision state of (R2) with falling flux q. Count: with J = κ^{ε}, q ≥ κ^{1−}: strain up to κ^{−1+}N(0)·κ^{Cε}; then a second front with content m ≠ 0 would give exponents up to 2.
 *What is under control.* (1) A background with such a P: ψ ≈ −sin(3x/4) sin y with the period 4π in y, class odd in y: P = (0,π), O = (0,0). In the class odd in x and y there is one negative mode, e₁ = sin(3x/4) sin(y/2), and with the weights w_k = 1−5/(4|k|) the linearized equation gives |n₁'| ≤ (a/2)(w₂₃/16+9w₂₁/16)^{1/2}P^{1/2}, P ≤ 0.387n₁²+const, a = 3/4: growth ≤ 0.118a, against the strain a at P. In the class odd in y only, no growth was found for this flow that survives a refinement of the truncation (`code_A/t_growth.py`). [But for a cellular flow Λψ = F(ψ) with a plateau function F as in Section 3d, without the symmetry in x, the second reader found numerically two negative directions of Q_g, and growth at a rate between 0.08 and 0.17 times the strain at P (not converged). So in the geometry of Theorem H a general asymmetric perturbation of the background is not under control for times of type 𝒦.] (2) If q(0) ≪ J², the core is dominated by its own strain from the start, and everything else changes slowly compared with the turnover time q/J² of the core. (3) In the class odd in both variables everything works: fluid with small values cannot stay in the core, and the strain at O grows by a power of 1/κ, every power below 2/3 (Theorems E, E′, E2, H; there with a long cylinder as background instead of the cellular flow). (4) The steady collision states, also those with content, have no growing modes (Theorem S).
 *Blocked by:* the core with m ≠ 0 (and the background without the symmetry in x, see (1)). One must show that it stays near the collision state (or at least that condition (i), and the value m on the fluid that meets the wall, persist) for a power of 1/κ of turnover times, while q falls. An energy functional controls the core only if the layers in the arms are known with the relative error (q/J²)^{1/2}.

**4.6 The plane with θ₀ not small at infinity.** The strain at a point is ∫K(z)∇^⊥Θ dz; the scale 2^j ≥ 1/N(0) contributes ≤ 2^{−j}. So far away parts give at most N(0), and nothing is gained; small scales give at most log(1/κ)·N(0), for a short time.

**4.7 Which statement is missing.** By the corollary of Theorem D it is enough to find *a family of solutions, odd in x, with a saddle on x = 0 whose strain is ≥ M^{β}N(0) for the time C log M/strain, with a value ≥ M^{−o(1)} on the fluid in front of it, and with a front on x = 0 whose thickness changes along the wall more slowly than the strain acts (no width shock).* *The content may be small.* By Theorem D′ a content m = κ^μ gives the exponent 1+β−μ, so every μ < β is enough; with Theorem H (β < 2/3) a content κ^{0.6} would do. *The part that breaks the symmetry solves a linear equation exactly:* if Θ_o, Θ_e are the parts of Θ that are odd and even in x (the variable along the wall), then
 ∂_tΘ_e+u_o·∇Θ_e+u_e·∇Θ_o+κΛΘ_e = 0, ∂_tΘ_o+u_o·∇Θ_o+κΛΘ_o = −u_e·∇Θ_e.
*What is missing (precise form, with the second reader).* Find data near those of Theorem H, with a part Θ_e of small amplitude (sup|Θ_e| = b/𝒦 near the front and the core), such that during a time C log(1/κ)/S: (1) Θ ≥ m on a segment |s| ≤ ρ ~ h in front of O at the distance x₁ ~ (m/b)h, with m ≥ κ^ν sup|Θ_e|, ν < β; (2) condition (i) of Theorem D holds off the wall, up to the distance x₁, relative to the curve η (Theorem E2 gives the expansion only on the wall); (3) the source −u_e·∇Θ_e in the odd equation does not destroy the odd core (F₁ must move sideways by much less than its thickness h, and Θ_e minus its plateau value must be concentrated in the layers); (4) Θ_e(0) is chosen against the finitely many growing directions of the background. Growth of Θ_e by a power of 1/κ is harmless and must be expected (a wind of size 1 moves F₁ by ~1, that is, Θ_e ~ b/h in the front); only the ratio in (1) counts. By Theorem B the direction of ∇Θ must then change on the length M^{−β+o(1)}, or two structures must come that close.

**4.8 A rule for the content in front of the saddle.** Here the wall is y = 0, Θ is odd in y, and V(x,t) is the velocity along the wall that is produced by everything else (an external flow, or the parts of Θ that one treats separately).

**Proposition F (velocity on the wall).** [proved, elementary] On the wall
 (4.1) u₁(x,0) = V − (1/π)∫₀^∞ Θ̄(r) dr/r, Θ̄(r) = ∫₀^π Θ(x+r cos φ, r sin φ) sin φ dφ.
So if X(t) is a point that moves with the fluid on the wall (for instance the moving saddle) and |X(T)−X(0)| ≤ L, then
 (4.2) | (1/T)∫₀^T [ ∫₀^∞ Θ̄(r,t)dr/r − πV(X,t) ] dt | ≤ πL/T, Θ̄ taken at the centre (X(t),0).
*Proof.* u₁ = −∂_yΛ^{-1}Θ, and Λ^{-1}Θ(x,y) = (1/2π)∫_{y'>0}(1/|z−z'|−1/|z−z̄'|)Θ(z')dz' for functions that are odd in y; the derivative of the kernel at y = 0 is y'/(π|z'−(x,0)|³). Polar coordinates give (4.1); X' = u₁(X,0) gives (4.2). [For periodic Θ the scales r ≥ X_0 are put into V.] ∎
*A point that stays.* If u₁(ρ,0,t) > 0 > u₁(−ρ,0,t) for 0 ≤ t ≤ T, then there is a point X(t) that moves with the fluid on the wall and stays in [−ρ,ρ] for 0 ≤ t ≤ T: the starting points that leave through ρ and those that leave through −ρ form two disjoint non-empty relatively open subsets of [−ρ,ρ]. For it the right side of (4.2) is ≤ 2πρ/T, without any assumption on the core. So the average content near X(t) is determined by the outer flow, up to the contribution of the scales r ~ ρ.
*A monotone quantity.* For the inviscid equation and smooth decaying Θ, odd in y,
 (4.3) (d/dt)∫_{y>0}xΘ dz = −(1/2π)∬_{y,y'>0}Θ(z)Θ(z')(y+y')|z−z̄'|^{−3}dzdz' ≤ 0:
positive content moves to the left along the wall, negative content to the right. [∫u₁Θ = −∬ΘΘ'∂_yG_H; symmetrize, (∂_y+∂_{y'})G_H = (1/π)(y+y')|z−z̄'|^{−3}; the kernel is positive definite, because its Fourier transform in x−x' is 2|k|K₁(|k|(y+y')) and K₁(s) = ∫₀^∞e^{−s cosh t}cosh t dt.]

*Consequences.* [heuristic from here on] Every dyadic scale has the same weight in (4.1). If the fluid that meets the wall has the value c, then Θ̄ = 2c for w ≪ r ≪ ρ (w = thickness of the front on the wall, ρ = size of the core), and this contributes 2c log(ρ/w). A saddle that stays within O(1) core radii of the end of the first front, in the frame in which V is measured, therefore needs
 c log(ρ/w) = −(contribution of the scales r ≳ ρ) = O(J) if the core is only known up to O(1).
- *(R4)* So the content in front of such a lasting saddle is at most of the order J/log(ρ/w); a larger content makes the saddle run away along the wall (or the whole core travels with a speed c₀; then V is replaced by V−c₀). This is compatible with exponents above 1 (it costs only a logarithm).
- If the two far values are m ± J/2 and the first front crosses the circle of radius r at the angle φ₀(r), then Θ̄(r) = 2m+J cos φ₀(r). A tilt of the order m/J is already of leading order; in the runs of the second reader it has the same sign as 2m and is about three times as large. So the value on the fluid that meets the wall is not m; it is of the order m, with the opposite sign, and its size depends on the bending of the first front and on the asymmetry of the core. In a steady singular state (corner of two values) the tilt makes Θ̄(r) = 0 at every scale.
- To prove that c is not 0 one has to know Θ̄ at the scales r ~ ρ up to an error ≪ m, that is, the core up to the relative error m/J. This is the precise form of the obstacle in 4.5. For small m it is the problem of 4.7.

*Numerical illustration* (`code_A/core_sim.py`, outputs `core_sim_m*.txt`; imposed saddle flow of strain 0.6, J = 1, κ = 0.004, 768² points, thickness of the first front 0.3 at time 0; the width κ/S of a stationary front on the wall is not resolved and the strain at O stays below 4, so this says nothing about exponents). Let c be the value of Θ in front of the saddle at the distance 30κ/S from the wall.

| m | c at t = 0 | t = 3.2 | t = 4.0 | t = 4.5 | t = 6 |
|---|---|---|---|---|---|
| 0.02 | −0.001 | −0.024 | −0.042 | −0.049 | −0.069 |
| 0.05 | −0.003 | −0.061 | −0.105 | −0.125 | −0.159 |
| 0.1 | −0.006 | −0.117 | −0.187 | −0.216 | |
| 0.25 | −0.015 | −0.166 | −0.214 | −0.224 | |

For small m the value c is proportional to m, with the opposite sign: c/m ≈ −1.2 at t = 3.2, −2 at t = 4, −3.3 at t = 6. For m = 0 it is 0 within the rounding error (`core_sim_m000.txt`), as it must be. This is consistent with (4.1), where the scales inside and outside the core have to balance. From t ~ 4 on the largest gradient sits on the wall. So in these runs the bad case (content 0 on the fluid that meets the wall) occurs only for m = 0. This supports the scenario of 4.5; it proves nothing.

**4.9 A numerical test of the linear equation at the steady core.** [numerical, no proof; `code_A/core_linear.py`, outputs `core_linear_*.txt`] Units: J = q = 1, F(s) = sin(πs/2) for |s| ≤ 1. The steady state ψ = 𝒢F(ψ) is computed by the iteration of Theorem S (a) on graded meshes on the box [0,R]² (exact cell integrals of the kernel); its strain at the saddle is 1.89–1.90 on all meshes. Then the linearized equation of Theorem S (c) is solved with a semi-Lagrangian scheme; nothing enters at the end x = R of the incoming arm.
- *Check.* For two smooth data 𝓔 is conserved up to 2–3% until the perturbation reaches the end of the box; for a third datum with shorter waves the interpolation loses about 20% in the same time (so slow decay cannot be distinguished from numerical damping for short waves).
- *Symmetric class (odd, odd).* The core |z| < 3 becomes empty after about 6 time units.
- *Asymmetric class.* After about 7 time units about 3% (R = 12 and R = 24, first datum) of the perturbation is left in the core, in a mode close to the translation along the wall; it decays at the rate 0.14 for R = 12 and 0.068 for R = 24, that is ∝ 1/R: the arm holds the core. No growing and no oscillating mode was seen (two data, three meshes).
- *Response to a far value m.* With Θ = ±1+m far away, the value c on the fluid that meets the wall changes linearly in time, c/m ≈ 1−0.6(t−t₀) after a short transient, with a fixed sign and without oscillation, and it saturates only at |c|/m ~ R (−11 for R = 12; −22 and still growing at t = 40 for R = 24). The slope (at the height 0.3, between t = 4 and 8.5) is −0.70, −0.63, −0.58 for the mesh widths 0.05, 0.025, 0.0125 at the wall, so it depends only weakly on the wall layer. The reason is simple: the wind of the far value moves the incoming arm, and the offset is multiplied by the slope 1/(core radius) of the profile.

So at the steady core the linear equation for Θ_e (4.7) looks harmless: no exponential growth, and a far value of size only J·(core radius)/R already gives a content of order J with a constant sign, for a time long compared with the turnover time. The logarithm of rule (R4) enters only nonlinearly, when |c|log(ρ/w) ~ J. *For a proof the following is missing:* (1) the core of the symmetric solution of Theorem H stays close to a steady state (only the area of the deficit is controlled); (2) decay for the linearized operator in the asymmetric class, uniformly in the length of the arm (Theorem S gives only the absence of growing modes); (3) the finitely many growing directions of the background without the symmetry in x (4.5 (1)); they might be removed by the choice of the datum (shooting).

**4.10 A way around the unknown core: the energy flux.** The conditions of 4.7 ask for control of the core. The following exact relation suggests that this is not needed: if the incoming front is *sorted* (a monotone function of the stream function), then the outgoing arms must be sorted in the mean, whatever the core does; so the value c on the separating streamline, known far away in the incoming arm, must show up on the wall.

*Notation.* Half plane H = {y > 0}, wall y = 0, Θ odd in y, ψ = Λ^{-1}Θ = 𝒢_HΘ, u = ∇^⊥ψ; the fluid comes from above and leaves along the wall to both sides; on a line across an arm |dψ| is the flux. Let F be non-decreasing with values in [−b,b], F = ±b for ±p ≥ q, Φ* its primitive, Φ the convex dual of Φ*, D(θ,p) = Φ(θ)+Φ*(p)−θp ≥ 0, with equality if and only if θ = F(p) (up to jumps). So D(Θ,ψ) measures how far Θ is from being sorted.

**Proposition I (energy identity).** [proved] Let |Θ| ≤ b on the support of a smooth cut-off function χ. For a smooth solution of (SQG_κ)
 (4.4) (d/dt)∫_Hχ(Φ(Θ)−½Θψ)dz = ∫_HD(Θ,ψ)u·∇χ dz+½∫_HΘ_tK_χdz+κ∫_Hχ(ψ−Φ'(Θ))ΛΘ dz, K_χ = χψ−𝒢_H(χΘ).
*Proof.* (d/dt)∫χΦ(Θ) = ∫Φ(Θ)u·∇χ−κ∫χΦ'(Θ)ΛΘ. Moreover −½(d/dt)∫χΘψ = −∫χψΘ_t+½∫χ(ψΘ_t−Θψ_t), where ∫χΘψ_t = ∫Θ_t𝒢_H(χΘ) by symmetry, and −∫χψΘ_t = −∫Θψu·∇χ+κ∫χψΛΘ, because u·∇ψ = 0. Finally ∫Φ*(ψ)u·∇χ = 0. ∎
[In the same way (d/dt)∫χβ(Θ) = ∫(β(Θ)−β(F(ψ)))u·∇χ−κ∫χβ'(Θ)ΛΘ for every function β.]

**Lemma J (from the flux of D to the gradient).** [proved] Let c, p₁ > 0, F(p) ≥ c for p ≥ −p₁. Let I be a time interval, and suppose that on the segment {x = R, 0 < y < y₁}, t ∈ I, −ψ(R,·,t) increases from 0 to a value ≥ p₁ and −ψ(R,y,t) ≥ u_*y. Let J = |I|^{−1}∫_I∫_{−p₁<ψ<0}D(Θ,ψ)|dψ|dt on this segment. If J ≤ c p₁²/16, then
 (4.5) sup_{t∈I}‖∇Θ(t)‖_∞ ≥ c²p₁u_*/(16J).
*Proof.* If Θ ≤ c/2 at a point with ψ = p ∈ (−p₁/2,0), then D(Θ,p) ≥ ∫_{−p₁}^p(F(s)−Θ)ds ≥ (c/2)(p₁/2) = cp₁/4. So the set of (p,t) ∈ (−p₁/2,0)×I with Θ ≤ c/2 has a measure ≤ 4J|I|/(cp₁). With p₂ = 8J/(cp₁) ≤ p₁/2 there are therefore t ∈ I and p ∈ (−p₂,0) with Θ > c/2 at the point (R,y), −ψ(R,y) = |p| < p₂, so y < p₂/u_*. As Θ = 0 on the wall, the gradient is ≥ (c/2)u_*/p₂. ∎

*How it would work.* [heuristic] Take χ = 1 in a box of size R around O, h ≪ R ≪ b/λ, and average (4.4) over a time T_w with R/b ≪ T_w ≪ 1/λ (λ = rate at which the incoming front changes). The first term on the right is −(outflow of D)+(inflow of D). If the incoming front is sorted up to small errors, and the other terms are small compared with the natural unit bq², say J ≤ δbq², then with p₁ ~ cq/b, c = b/log²(1/κ), u_* ~ b, (4.5) gives a gradient ≥ δ^{−1}b²/q up to powers of the logarithm: *larger than the gradient b/h = b²/q of the incoming front by the factor 1/δ, and nothing is assumed about the core.* With a front F₁ of flux q = κ^{1−} (viscous limit) and δ = κ^{c₀} this is an exponent above 1. The second term in (4.4) is linear in Θ−F(ψ), since Θ_t = −div(u(Θ−F(ψ)))−κΛΘ; in the outgoing arms u·∇K_χ is there approximately a small multiple (1/log(R/h)) of ψ/R·u, so that by the relation for β = Φ it is a small fraction of the outflow of D; in the core K_χ is O(b|z|²/R) and the contribution is O(bq²h/R).
*What has to be shown:*
 (a) A front F₁ with flux q ≤ κ^{1−ε} near P that is steady (viscous equilibrium) during the window, with a power of κ as relative error. Then R may be taken where the background dominates, and the incoming arm is sorted there. (Theorem H has only κ^{2/3}; since δ = κ^{c₀} is needed with 2/3+c₀ > 1, this is not enough. With a front that still gets thinner at the rate λ the lag between inflow and outflow gives δ ~ (λR/b)² or, where the background dominates, δ ~ 1; so one needs R ≪ b/λ and has to follow the arm into the region where its own velocity dominates.)
 (b) The content c(t) = F(0), that is, the offset of the front from the separating streamline at the height R. For the symmetric datum it is 0, it grows with the asymmetry, so a value of the order b/log² at one time can be reached by continuity in one parameter of the datum; a growth of the asymmetry before that time does no harm. But during the window c has to stay almost constant (or one needs a one-sided version of (4.4)); against the growing directions of the background this needs several parameters.
 (c) The deficit stays in the box without the symmetry in x. For this one can use that the energy relative to the corner state −b sgn x is ≥ 0 for all |Θ| ≤ b (rearrangement in x for each pair of heights), and that it cannot increase if the inflow is sorted.
 (d) At the beginning of the window the energy that is stored by misplaced fluid must be ≪ δbq²T_w. The area bounds of Theorems E′, E2 do not give this, because fluid with a deficit may sit far from the axes.
 (e) The second term of (4.4) up to an error that is a power of κ.
I consider this the most promising way to an exponent above 1, because (a)–(e) are statements about the incoming front and about energies, not about the shape of the core. It is not a proof.

## 5. Literature and credit   (four web searches on 30 December 2026; not a systematic search)
- *Direction of ∇θ and depletion of the stretching:* Constantin–Majda–Tabak (Nonlinearity 7 (1994), formula (2.3)); Constantin–Nie–Schörghofer (numerics, arXiv:math/9805027); conditional results in terms of the geometry of level sets for the equation without dissipation (Deng–Hou–Yu; seen only in a search summary, not read). Lower bound for D: Constantin–Vicol (2012). *Theorem B* combines these tools; the bound with M and K for the critical equation was not found stated.
- *Thin fronts:* Córdoba–Fefferman (math/0101243: a semi-uniform front keeps its thickness above a double exponential); almost-sharp fronts: Córdoba–Fefferman–Rodrigo (PNAS 2004), Fefferman–Rodrigo (Nonlinearity 25 (2012)); equations for sharp fronts and for two fronts: Hunter–Shu (Nonlinearity 2018) and later work. These describe the position of a front. The conservation law (1.1) for the width and the arcsine closure were not found.
- *Saddles:* D. Córdoba (Ann. of Math. 148 (1998)); arXiv:2508.15708 (exponential bound for the closing of a hyperbolic saddle of level sets).
- *Theorem D:* no source found. Mass balances for the region between two level sets are a standard idea (Córdoba–Fefferman use one for the upper side).
- *Theorems E, E′, H:* flows that are odd in both variables, with a hyperbolic point at the corner, and lower bounds for the strain there by integrals like ∫xy|z|^{−5}Θ are standard: Kiselev–Šverák (Ann. of Math. 2014) and Zlatoš (2015) for the Euler equation, He–Kiselev (Duke Math. J. 170 (2021), arXiv:1903.07485: growth of second derivatives for SQG without dissipation), Jeong–Kim (Anal. PDE 17 (2024)). Not found: the exact inequality for the first moment ∫d(x−y) (F1), a lower bound of the strain by the thickness of an arriving front, and a growth of the strain by a power of M for the critical equation. (Only one search on this point; abstracts and introductions read.) For the equation without dissipation the manuscript of Silvestre gives an unbounded strain, with exponentially small amplitudes; it gives no power of M here.
- *Inviscid cascade:* L. Silvestre, manuscript of December 2026 (unrefereed), used only in the heuristic part.

## 6. What an auditor should attack first
1. Theorem D: the inequality (3.2) for ζ on the whole plane (ζ > m where Θ < 0); the flux through the moving sides |y| = r(t); the L¹ bound for ‖g(·+v)−g‖ and the logarithm; that (ii) at x = x₁ is used for all |y| ≤ r(t).
2. Theorem E: the symmetrization of ∫DW[d1_{Q_R}]·e with the weight H, the three kinds of pairs, the replacement d(z') ≤ 1. Corollary E1: (ii) at the smaller scales.
2′. Theorem E′: the bound (3.5) and its use for the signs at the sides; the bracket in step 3; that no smallness of d enters.
2″. Theorem H: step 2 (coercivity with walls; energy and Casimir), step 4 (comparison functions with moving cut-offs), step 5 (nested impulses), step 6 (the region 𝓡), step 7 (H2). Then Sections 7.1–7.5 of target 6 themselves.
3. Corollary: the scaling to the period 2π, and that ρ, x₁, T may depend on κ.
4. Theorem B: the absorption of the part |y| ≤ c₂/(MN); the region where |∇θ| < N₀; the last step (N cannot pass the root).
5. Proposition 1: the term ds²γ_yy.
6. Theorem A (iii): that the statement concerns (LW) only. For the full equation the absence of a gain is not proved.

## 7. Proposed text for the sheet (LaTeX)
```latex
\subsection*{Exponents above $1$: a sufficient condition}
Consider $\Theta_t+u\cdot\nabla\Theta+\kappa\Lambda\Theta=0$, $u=\nabla^\perp\Lambda^{-1}\Theta$, with $\Theta$ odd in $x$; so $\Theta=u_1=0$ on the line $x=0$.
\begin{theorem*}[F]
There is an absolute constant $C$ with the following property. Let $|\Theta|\le A$, $0<m\le A$, $0<\sigma\le1$, $S,T,\rho>0$, $0<x_1\le\rho$, let $\eta(x,t)$ be a $C^1$ function for $0\le x\le x_1$ on a time interval of length $T$, and $V=\sup_t\int_0^{x_1}|\eta_x|\,dx$. Suppose that on this time interval, for $0\le x\le x_1$,
\textup{(i)} $\mathrm{sgn}(s)\,(u_2-\eta_t-u_1\eta_x)(x,\eta+s)\ge\sigma S|s|$ for $\rho e^{-\sigma ST}\le|s|\le\rho$, and
\textup{(ii)} $\Theta(x_1,\eta(x_1,t)+s)\ge m$ for $|s|\le\rho$.
Let $N_*$ be the supremum of $|\nabla\Theta|$ on this time interval and $\ell=1+\log^+(N_*\rho/A)$. Then
\[\frac{m^2}{N_*}\le CA\Bigl[x_1e^{-\sigma ST}+\kappa\ell\Bigl(\frac1{\sigma S}+\frac{(x_1+V)T}\rho\Bigr)\Bigr].\]
\end{theorem*}
\noindent\emph{Proof in brief.} (The curve $y=\eta(x,t)$ stands for the stable curve of a moving saddle on $x=0$.) For $\zeta=(m-\Theta)_+$ one has $\zeta_t+u\cdot\nabla\zeta\le-\kappa\Lambda\zeta$. In the region $0<x<x_1$, $|y-\eta|<r(t)$, $r'=\sigma Sr$, $r$ ending at $\rho$, nothing enters by transport, so $\int\zeta$ grows only by the dissipation, at most at the rate $C\kappa A\ell(r+x_1+V)$. At the end $\Theta\le N_*x$ gives $\int\zeta\ge\rho m^2/(2N_*)$.

The velocity of a front with values $\pm m$ depends on the distance $x$ like $\frac{2m}\pi\log\frac1x$; this is why $y$ has to be measured from a curve. If $h(y,t)$ is the thickness of the front, \textup{(i)} contains the condition $\frac{2m}\pi(\log h)_y\le(1-\sigma)S$.

\noindent\emph{Consequence.} Suppose that for a sequence $\kappa\to0$ there are solutions with $|\Theta|\le1$ and initial gradient $N_0$ that satisfy \textup{(i)}, \textup{(ii)} with $S\ge\kappa^{-\beta}N_0$, $m,\sigma\ge\kappa^{o(1)}$, for a time $T\ge(\sigma S)^{-1}\log(S\rho/\kappa)$, with $x_1+V\le\rho/(\sigma ST)$ and $N_0,\rho\le\kappa^{-O(1)}$. Then $\limsup\log G(M)/\log M\ge1+\beta$. Whether this happens for some $\beta>0$ is open. In the other direction:
\begin{theorem*}[G]
Let $\theta$ be a smooth periodic solution of the critical SQG equation, $\|\theta_0\|_\infty\le M$, $M\ge2$, $N(t)=\|\nabla\theta(t)\|_\infty$, $N_0=N(0)$, $k\ge1$, $K=kN_0/M$. Suppose that for $t\le T$ the unit vector $\xi=\nabla\theta/|\nabla\theta|$ satisfies $|\xi(x')-\xi(x)|\le K|x'-x|$ whenever $|\nabla\theta(x)|=N(t)$, $|x'-x|\le1/(2K)$ and $|\nabla\theta(x')|\ge kN_0$. Then $N(t)\le C\,kM\log(kM)\,N_0$ for $t\le T$.
\end{theorem*}
\begin{theorem*}[H]
For every $\beta<\frac23$ there are arbitrarily large $M$ and smooth periodic data with $\|\theta_0\|_\infty\le M$ whose solution of the critical SQG equation has, at some time and some point, a compression $-e\cdot\partial_eu\ge M^\beta\|\nabla\theta_0\|_\infty$, $|e|=1$.
\end{theorem*}
\noindent (The proof uses the background flow and the stability estimates from the proof of $G(M)\ge c_\alpha M^\alpha$, $\alpha<1$, in the version of \texttt{sqg-gradient-growth-6}, which had no independent audit.) So the strain can grow by a power of $M$; for an exponent above $1$ this is necessary. \emph{Mechanism.} A saddle $P$ that does not lie on a line of oddness makes a thin front, which runs along the outflow line of $P$ into a line of oddness; the flow is odd in both variables near the point $O$ where it arrives. Let $\Theta=-b(1-d)$ in the quadrant $x,y>0$ at $O$, $0\le d\le1$, with the fluid coming along the $y$-axis. If $G$ is the kernel of $\Lambda^{-1}$ on the quadrant, then $(\partial_x+\partial_{x'}+\partial_y+\partial_{y'})G\ge0$, and this gives $\frac{d}{dt}\int d\,(x-y)\ge cb\int d$ up to boundary terms: fluid with small values cannot stay at $O$. So the area of the deficit $d$ near $O$ is controlled by the arriving front. With a weight that is constant on the incoming arm and an average over time this can be localized: if the area is at most $h_0R_0$ in a box of size $R_0$ for a time $3R_0/b$, the strain at $O$ becomes $b/h_0$ up to powers of $\log(R_0/h_0)$. In these flows the value of $\Theta$ in front of $O$ is $0$, so \textup{(ii)} of Theorem~F fails; the case of a non-zero value is open. (A value $M^{-\mu}$ with $\mu<\beta/2$ would be enough; if $|\Theta|\le Cm$ near the saddle, the factor $m^2/A$ in Theorem~F can be replaced by $m$, and then $\mu<\beta$ is enough. The steady states with a saddle on the wall that belong to this collision have no exponentially growing modes, also for perturbations without the symmetry along the wall.)

\noindent By Theorem~G a single front that changes only on lengths comparable with those of the datum, with no other strong gradient near it, gives at most $M^{1+o(1)}$. (Tools: the formula of Constantin, Majda and Tabak for the stretching, and the nonlinear maximum principle of Constantin and Vicol.)
```
