Curated by Paata Ivanisvili

# N121 (distances between centres of a convex body, planar table): hostile audit 1 of constructor A, Parts I and II

- Target: `targets/centres-planar-table/constructor_A.md`, md5 b8d7128b98626fb8b7d65180260ec578 (audited copy: `n121_audit1_code/audited_copy_constructor_A.md`).
- Started: Tue Dec 29 21:11 PST 2026.
- Status: FINAL (Tue Dec 29 09:37:26 PM PST 2026). No n121_blind* file was opened.

## 1. Verdict table

| Claim | Verdict |
|---|---|
| **Theorem I** (a) sharp bound for ∫(y−k)ds, k ≤ 0.78; (b) case (4), k₄; (c) case (2), k₄/2; (d) case (3), C₃; all equality cases | **VALID WITH FIXES** (I1: one decimal in the proof of (c)) |
| Lemma I.1 (curves x_τ, obstacle problem, free end) | **VALID** |
| Lemma I.2 (C' = (k+sin τ)cos(τ+β), monotonicity) | **VALID** |
| Lemma I.3, (F1)–(F3), Proposition I.4 (A), (B), (C) | **VALID** |
| Lemma I.5 (maximum of Π; −1.6τ for 0.33 ≤ k ≤ 0.39) | **VALID** |
| **Theorem II**, case (6), C₆, equality only for K₆ | **VALID WITH FIXES** (I2, I3: one sentence each) |
| Lemma II.1, existence, Lemma II.2, II.4 (a)–(d) | **VALID** |
| II.5 (B > 0) | **VALID WITH FIXES** (I2: reason for χ < π) |
| II.6 (one lower edge), II.7 (symmetry) | **VALID** |
| II.8 (value, uniqueness) | **VALID WITH FIXES** (I3: (2.4) for K₆) |
| All decimal numbers | re-computed in ball arithmetic (`iv_checks.py`): correct, except the one in I1 |

No gap. The four constants: (2) 0.1945023384702…, (3) 0.2378825739957…, (4) 0.3890046769404…, (6) 0.0579023388949….

## 2. Table: step – what I checked – result
**Part I** (by hand; decimal numbers re-computed by program later)

| Step | What I checked | Result |
|---|---|---|
| Lemma I.1 | Φ' (upper limit cancels with √(1−η²)), Φ → √(1−k²)−cos τ < 0 for η → k, Φ(k/2) > 0; x_τ ≤ q; −sin τ < k−η; first variation with p = −c, −y(k−y), boundary term at the free end p(k) = 0 | correct |
| Lemma I.2 | (1.2), C' = (k+sin τ)cos(τ+β); (i) ⟨P,t⟩ ≤ 0 and mean slope tan((κ−τ)/2); (ii) D' ≥ 1−0.09−0.1521−0.324 = 0.43 | correct |
| Lemma I.3, (1.3), (F1)–(F3) | lowest point of the hull on the y-axis; projection onto a chord; surface of revolution | correct |
| Prop. I.4 (A) | 2v cos τ+v² ≥ s₀²+2s₀, L ≥ 4R | correct |
| Prop. I.4 (B) | overhang, Observation (O), V_l, V_r in the three cases, V ≥ 2k (both end points τ₂ = κ, π/2, concavity in τ₂) | correct |
| Prop. I.4 (C) | no overhang by (F1), x_R ∈ 𝒳(τ₁) | correct |
| Lemma I.5 | −∂_τΠ > 0 (cases u ≤ cos κ, u > cos κ), > 1.6 for 0.33 ≤ k ≤ 0.39; second step with (ii) and s > 0.3 | correct |
| Theorem I (a)–(d) | C(0) < k²; 2−πk+k² > 0.15; m decreasing; (c) by Jung and Prop. I.4, sub-cases (i)–(iii); (d) completion of the square in 1/L | correct |

**Part II**

| Step | What I checked | Result |
|---|---|---|
| Lemma II.1 | dy = −sin θ dN (clockwise), s(K) = mean of the support points over θ, jump rule with mean values, ∫M sin = ∫M cos = 0 | correct |
| Existence | compactness for L = 2π, segments counted twice, J = 0 there, J₆ > 0 | correct |
| (2.1)–(2.4), Lemma II.2 | separation argument, c₃ > 0, choice of the constant (γ = 0), Δ'(θ±), 2J = ∫Δ | correct |
| II.4 (a)–(d) | sign of the jump of Δ' at an atom in U and in D; gaps for B ≥ 0, B ≤ −1, −1 < B < 0; four atoms ⇒ second order term +½t²∫_D M_η²\|cos\|; (2.6) from ±ε | correct |
| II.5, B > 0 | Ψ, concavity in sin ψ; (2.7), (2.8), A₁, A₂, length of the first lower edge, (2.9); χ < 1.6; A₁' = t² sin χ−A₂; 2J < 1.335 < 1.455 | correct (small gap: χ < π has to be said, see Section 3) |
| II.6, r = 1 | Step 1 identity and limit case \|ψ̄\| → π/2−δ/2; (2.10), (2.11), dZ/dτ, ϱ ≥ 0, sign of (ℓ₁−ℓ₂)sin ψ̄ | correct |
| II.7 | concavity of ϑ (B > 0), both inequalities for s ≤ t₀ and s > t₀, direction of the chord | correct |
| II.8 | B = cos φ, (2.0) has one root, J₆ | correct |

## 3. Issues with exact corrections
- **I1 (to be fixed, one word).** Proof of Theorem I (c): "By Jung's theorem D ≥ √3, so 0.3368 < k" does not follow from the bound 0.3889 < k₄ stated in (b), because 0.3889·√3/2 = 0.336797… < 0.3368. It follows from the sharper bound proved in the same place: k₄ > 2/(π+2) = 0.388984…, and 0.38898·√3/2 > 0.33686. *Correction:* in (b) write "0.38898 < k₄ < 0.39", in (c) "k = k₄D/2 ≥ k₄√3/2 > 0.3368". Nothing else changes.
- **I2 (to be fixed, one sentence).** II.5: "χ = θ₃−θ₂ = π−p−q ∈ (0,π)": χ < π needs a reason. *Add:* "χ < π: S vanishes on (θ₂,θ₃) and ∫u dS = 0; if χ ≥ π, then ⟨u(θ),v⟩ ≤ 0 on supp S for v = u((θ₂+θ₃)/2), hence supp S ⊂ {θ₂,θ₃}, which contradicts the density of S on I."
- **I3 (to be fixed, one sentence).** II.2/II.5 use J(K₆) = J₆ before K₆ is known to be a maximizer, while II.8 computes J(K₆) "by (2.4)", which was derived for a maximizer. *Add in II.8:* "The identity (2.4) holds for every S for which Δ = α−B cos θ−W vanishes on supp S (only this was used in its derivation); for K₆ this is true with B = cos φ₆ by (2.7) and Δ(π) = 0. So J(K₆) = J₆ does not depend on the maximality." (Checked directly: −½∫M²cos θ = 0.72762224999…)
- **I4 (cosmetic).** J₆ = 0.72762224999…, so "0.727622250…" is a rounded value, not a truncated one; write "0.7276222499…".
- **I5 (cosmetic).** Table entry (6) in PROGRESS and Theorem II agree with my enclosure C₆ = 0.057902338894965…; (2), (3), (4): 0.194502338470237…, 0.237882573995776…, 0.389004676940475… (`iv_checks.py`).

## 4. Decisive points, own derivations

**4.1 Obstacle problem with free end point (Lemmas I.1, I.2).** C(τ) is the smallest weighted length ∫(k−y)ds of a curve in B from P(τ) = (cos τ,−sin τ) to the line y = k. Calibration: for the field p = (k−y)·(sine of the slope angle), p' ≥ 0 on the contact part [η,k] (since η ≥ k/2) is exactly the sign needed against variations z ≤ 0 there; p(k) = 0 is the natural condition at the free end; on the free part p = −c. So the convexity of √(1+q²) gives global minimality, not only a critical point. *C' again, by the first variation of a weighted length:* moving the initial point by dP changes the minimum by −(k−y)⟨t,dP⟩, t = (−sin β,cos β), dP = (−sin τ,−cos τ)dτ, ⟨t,dP⟩ = −cos(τ+β)dτ; so C' = (k+sin τ)cos(τ+β), as in the text. **ok**

**4.2 Reduction to contact points and the chord (Prop. I.4).** Everything of K above the level k is estimated once by (F3) (area of a surface of revolution is monotone), with the vertical pieces under an overhang added and subtracted; everything below k is estimated by projections (F2) or by dy ≤ ds. An overhang (x_R still increasing above k) is possible only if a contact point lies above the level k, i.e. only in case (B), and there the loss V ≥ 2k is proved for all positions. I tested the statements (A), (B), (C), V ≥ 2k and Lemma I.5 on 60000 random polygons (`random_test_partI.py`; 4330 / 47067 / 8603 in the cases A / B / C): no violation; V = 2k is attained for antipodal contact points with σ₂ ≥ k (then τ = 0, sin δ = σ₂), so this estimate cannot be improved, but the term (k+σ₂)²/2 leaves room. **ok**
 *Where k ≤ 0.78 is used:* Lemma I.2 (ii) (slack 0.43), Prop. I.4 (B) for τ₂ = π/2 (slack 0.11; φ(k) = (1+k)^{3/2}/√2−2k is > 0 for all k < 1), the case τ₂ = κ (k² ≤ 8/11), Lemma I.5 (u > cos κ; slack 0.27), and 2−πk+k² > 0 (k < 0.887). All with room; k₃ = 0.77725 < 0.78 is close to the end, but only k₃ < 0.78 is needed, and this is proved without numerics by f(0.78) ≤ k₄−0.39 < 0.

**4.3 Part (d).** Put t = 1/L(K). (a) says I(K) ≤ kL−|m(k)| for every k ∈ (k₄,0.78], so I/L² ≤ kt−|m(k)|t² ≤ k²/(4|m(k)|). Equality needs K = K_k and t = k/(2|m(k)|), i.e. b_y(K_k) = k/2. So the envelope of the lines (a) gives the constant, the minimum over k and the uniqueness of k₃ at the same time; no monotonicity of f is needed. **ok**

**4.4 Part II, structure.** J = −½∫M²cos θ is concave in M on the upper normals and convex on the lower ones. So on U the first-order condition Δ = Δ' = 0 on supp S fixes M = B tan θ, and on D at most three atoms survive (a second-order term ½t²∫_D M_η²|cos θ| > 0). *Second-order argument:* for two neighbouring lower edges with fixed vector sum and fixed total length the common vertex moves on an ellipse; I recomputed (2.10), (2.11) and dZ/dτ by hand and by finite differences (`check_partII.py`, errors 10^{-6}). In {cos ψ̄(1−σ/H)−ϱ sin ψ̄(ℓ₁−ℓ₂)/(ℓ₁ℓ₂)} the first term is > 0 because H > σ, the second is ≥ 0 because Z = 0 forces (ℓ₁−ℓ₂)sin ψ̄ ≤ 0. Step 1 (H sin²(δ/2) > σ) needs B ≥ 0 only through "ℓ_i ≥ 2v_i". So II.6 is independent of the value of B. **ok**
 *B > 0:* for B ≤ 0 all three parts of 2J = ∫Δ are bounded: below by Ψ (total π²/2−4), on each side by 0.2 after χ < 1.6; the sum 1.335 is < 2J₆ = 1.455. I checked (2.7)–(2.9) for random (χ,ε) (`check_partII.py`). **ok**
 *Symmetry:* only monotonicity and strict concavity of ϑ = κ^{-1} on [0,∞) are used, true for B > 0. **ok**

## 5. Own optimisation (polygons), attempts to find better bodies
All outputs: `results_optimisers.txt`. Every value was computed by an independent routine on the convex hull (circumcircle by enumeration).
- *No structure assumed* (`opt_cma.py`: hull of n free points, evolution strategy, restarts, then refinement), and polishing with n = 20…40 free vertices (`polish.py`, analytic gradients). Best values / claimed suprema: (2) 0.194040 / 0.194502; (3) 0.237569 / 0.237883; (4) 0.388327 / 0.389005; (6) 0.0578219 / 0.0579023. The differences decrease with n; never above the claimed value.
- *The shapes found agree with the text* (`compare_shape.py`): distance of the vertices to K_{k₄}, K_{k₄}, K_{k₃}, K₆: 0.006, 0.004, 0.0008, 0.0002; longest edge in case (6) 2.8902 (a₆ = 2.8899).
- *All positions of three contact vertices* on coarse grids of normals (`opt_exhaustive.py`): nothing above 0.3694 (4), 0.2271 (3), 0.1515 (2).
- *Fixed normals, m = 24, 40, case (6)* (`opt_edges.py`): 0.056701, 0.057443, reached from most starts.
- *Theorem I (a) for k = 0.2, 0.5, 0.7, 0.78* (`opt_cma_fixedk.py`): best integrals 0.944, −0.587, −1.612, −2.017 against m(k) = 0.972, −0.571, −1.598, −2.009.
- The first version of my optimiser (`opt_polygons.py`) returned 0.592 in case (4); this was a doubly winding closed polygon, not a convex one (the constraint was only "all left turns"). On the hull the value is below 0.389.

## 6. Bearing on the sheet, novelty and credit
(1) *Bearing.* The table of the sheet has seven open entries for d = 2. Parts I and II settle four of them completely, with all extremal bodies: c(∂K), o relative to the diameter, the mean width and the circumradius; s(K), c(∂K) relative to the mean width. Open in the plane after this: c(K), o / mean width; s(K), c(∂K) / diameter and circumradius (Part III was not in the audited copy). Nothing is claimed for d ≥ 3. The constants are explicit up to one transcendental equation: (1.1) with τ = 0 and m(k) = 0 or b_y(K_k) = k/2 in Part I, (2.0) in Part II.

(2) *Novelty.* One web search (29 December 2026) and the bibliography of the sheet: no bound for c(∂K) against o or against s(K) was found. Nearest: Eggleston 1969, Dutkevich 1976, Scott 1989 (c(K) and o), Nazarov–Ryabogin–Yaskin 2025 and Myroshnychenko–Ryabogin–Tatarko–Yaskin 2026 (c(K) and c(∂K)); all are cited on the sheet. Tools to be credited in the text: Linhart's inequality L ≥ 4R, Jung's theorem, Minkowski's theorem for polygons (all quoted correctly).
