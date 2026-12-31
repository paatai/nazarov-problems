Curated by Paata Ivanisvili

# N131: hostile audit of DECOUPLING_FINAL_D, SMALL_PARTS_FINAL_D, NEAR_PAIRS_FINAL_A, EXTREMAL_PAIR_FINAL_A

Frozen texts in `n131_v6_audit_version/` (checksums verified): [Dec] f2343d35..., [D] SMALL_PARTS 8887b27d..., [NP] NEAR_PAIRS 1680eb49..., [EP] EXTREMAL_PAIR 8a5dd857... . Quoted: [B] BOUND, [C] FAR_CONTENTS, [J] NEAR_MIRRORS (audited in `n131_D3_audit_hostile.md`), near_intervals.md (Lemma 18), CLOSING_GAPS (Lemma G), HEAVY_PIECES (Lemma 1). No other report on these four texts was read.
Hostile auditor, 30 December 2026, 20:46 to 21:50 PT.

## 0. Verdict table

| Statement | Verdict |
|---|---|
| [Dec] Theorem 1 (with uniformity in x), Corollary 2 | VALID |
| [Dec] Corollary 3 | VALID WITH FIXES (condition r+ε < R+½, fix F1) |
| [D] Lemma 1 (a), (b), Lemma 2, Lemma 3 | VALID |
| [D] Proposition 4 (i), (ii) | VALID (fix F2: one sentence on β_k ≤ Y) |
| [D] Section 4 (4.1, 4.2, (4.2)–(4.4)) | VALID WITH FIXES (F3: "≤" in the definition of g; F4: uniformity in x_1, supplied only later by [NP] (f)) |
| [D] Lemma 5 (.84 and 1.985), end of the proof, **Theorem for every X ≥ 2** | VALID |
| [NP] Lemma 3 | VALID (F5: end points) |
| [NP] **Theorem 1**, parts (a)–(f) | VALID |
| [NP] **Theorem 2**, Steps 1, 2 | VALID |
| [NP] Lemma 4, **Theorem 3** (existence, (a), (b), (c)) | VALID |
| [EP] Propositions 1, 2, Corollary 3, Proposition 4 | VALID (F6: the word "force") |
| [EP] (0.1), remarks (1), (3) | relative to quoted results; not re-proved here |

All fixes are one-line changes; none touches an estimate. There is no "Lemma 0" in the frozen text of [Dec]; the kernel lemma is Lemma 1 of [C]; I re-derived it (Section 1).
*Answer to the question on η_*(N)* (Section 7, with proofs that are mine and not audited): if ONE of the two hulls is bounded by X, then η_* depends only on X, not on N; in general η_*(N) ≥ c/(N log 2N); and one pointwise estimate (W) would remove N completely.

## 1. DECOUPLING

| Step | What I checked | Result |
|---|---|---|
| Kernel lemma ([C], Lemma 1) | Own derivation. One obstacle of height α on [d,∞): the function M(x) = (α/π)(2θ−sin 2θ), x = d sin²θ on [0,d], M = 0 for x ≤ 0, M = α for x ≥ d, satisfies 0 ≤ M ≤ α, M ≥ α·1_{[d,∞)}, M(0) = 0 and ΛM = g on (0,d), ΛM ≤ g on ℝ with g = (2/π)α/d. [ΛM < 0 on (d,∞), ΛM increases on (−∞,0) to its value g at 0, no point mass at d.] So V = π(g·abs(Im z)−P[M]) is subharmonic, V(0) = 0, V ≤ −πα on [d,∞), type πg. Records add. Then Hörmander's theorem and a factor (sin bz/bz)^5. Same γ = (2/π)α/d as in [C]. | correct; the constant 2/π is the best one for one obstacle |
| Theorem 1, choice of the kernel | m(x_0−·) is bounded, has compact support and vanishes near 0, because S_1 is closed and x_0 ∈ Q ⊂ S∖S_1; g = 2ε gives frequencies in [−tε,tε] | correct |
| Theorem 1, integral | On ℝ∖S: factor ≤ C e^{πtδ}. On S_1: e^{2πt(m+δ)}·e^{2πt(δ−m)}. S_0 and S_1 may overlap or touch: only ℝ∖S_0 ⊂ (ℝ∖S)∪S_1 is used | correct |
| Uniformity | For m̃ = sup over shifts by ≤ δ_1: m̃^±(y) ≤ m_{x_0}^±(y+δ_1), so 𝓜[m̃] → 𝓜[m](x_0) by dominated convergence (m^± vanishes on [0,dist(x_0,S_1)]). So one family ψ_t serves a neighbourhood of x_0, and Q is compact | correct |
| S_1 not a union of components | Only pointwise bounds on S_1 are used, no removal | correct |
| Corollary 2 | (PW) is true if one of the sets is an interval; distances ½+X∓x | correct (X > 0) |
| Corollary 3 | First step: both sides, 𝓜 ≤ (4/π)c/(R+½−r). Second step: contents of (T_1)_ε, distance R+½−r−ε | correct, needs r+ε < R+½ (F1) |

## 2. SMALL_PARTS

| Step | What I checked | Result |
|---|---|---|
| Lemma 1(a) | w = χ+(1+C_1/s)u_V−u_S: off V either u_S = 0 or χ = 1 ≥ ½\|S\|; on V Λw ≤ C_1/s−(1+C_1/s)+1 = 0; \|Λχ\| ≤ C/s from \|χ″\| ≤ C/s². V has finitely many components in the hull of S | correct |
| Lemma 1(b) | scale v, w = ½vχ+(1+C)u_{V∩(y−v,y+v)}−u_V. Numerically the largest quotient u_V(y)/\|V∩(y−v,y+v)\| in 1500 random sets is .526 | correct |
| Lemma 2 | s = r/2, M = K; Vitali family with disjoint (y_i−f,y_i+f), \|V∩(y_i−f,y_i+f)\| ≥ κf/C_r, total ≤ f; covering by (y_i−2f,y_i+2f) | correct |
| Lemma 3 | (1.1) from Lemma 1(a) with M = (−∞,½+s/2], s/8, and Lemma G for V_e; Λg* ≥ −C on V_e, because the truncated part lives in \|w−x\| < 1/10 at distance ≥ 1/15 from V_e; exit density ≤ C_s(1+η^{1/2}(y−e)^{−1/2}); ∫_e^{e+δ}(…)(η(e+δ−y))^{1/2}dy ≤ C_s(η^{1/2}δ^{3/2}+ηδ); the first term disappears in the sum over small δ | correct. Numerically (u_{S_0}−½)/η² ≤ .54 for s = .1, η = .1, …, .0125 |
| (2.1) | (Q2) needs whole components: S^b is a union of components, and u_S ≤ κf on them; price \|hull T\|κf, then \|hull S°\|κf′ | correct |
| Choice of r* | forbidden radii: n_κ intervals of length (6+2A_0)f; components that meet {dist < r} have length ≤ η | correct |
| (2.2), (2.3) | hull of a cluster ≤ 6n_κf+(n_κ−1)A_0f; u_{S°} ≤ u_S | correct |
| Prop. 4, (3.1) | φ_0 has its frequencies in tJ′, \|φ_0\| ≤ e^{πt(Y+o(1))} off J′, one-interval bound with ℓ′ | correct |
| (3.2) | own computation: (4/π)∫M_0u^{−2}du = (4/π)[ℓ′I(1+2ρ_1/ℓ′)+Y/ρ_1]; I(1+2d) = ∫_0^{1/2}(1−2s)(2(s(1−s))^{1/2})^{−1}(d+s)^{−1}ds, compared with the closed formula at d = .1, .5, 2: 12 digits | correct |
| First cut | symbol 1 on t[½+p_k,X+½], 0 on (−∞,t(½+2r)]; N lies in {dist < 2r}; the other clusters in between may survive partially, which is harmless: G has its frequencies in tF, and G^ = φ^ on tF_k | correct |
| Second cut | only Y_S (not Y_T) enters, because \|G\| ≤ e^{πt(Y_S+o(1))} everywhere; A_0f > (8/π)Y_S/ω′; so f ≪ f′ or f′ ≪ f makes no problem | correct |
| (H) in Prop. 4 | every component of E contains J′ or a component of F′: #E ≤ #T°; F_k does not contain K: #F_k ≤ #S°−1; strictly fewer components in total | correct |
| (i) from the bound for φ_k | factor sin(2πϑtu)/(2πϑtu) centred at an arbitrary ξ_0, then ϑ → 0, Lemma 5 of [B] | correct |

*Sections 4 and 5 of [D]:*

| Step | What I checked | Result |
|---|---|---|
| (Q4) against [J] | I_k may overlap N (ω′ ≫ A_0f): harmless, ℓ is used only off T_0; (1.3) holds for any intervals with p_i > 0 and p_k−ω′ > 0, because p_k > r* > r > ω′; ϱ = 2r ≤ h; the frequency set B is arbitrary and enters by \|B\| only | correct |
| Corollary 2 of [J] for g | g vanishes at distance > h; ρ(3/2) = .3398, so ρ(3/2)+ω < .35 < ½−δ_1 | correct; [J] asks for an upper semicontinuous g, see F3 |
| 4.1 | u_{S_0}(x_1)² ≤ ¼−x_1²+η(½+\|x_1\|) ≤ (½+η)²−δ_1²; (1+η)(…)^{1/2}+Y_S ≤ ½−η^{2/3}+O(η) | correct |
| Bounds off S_0 for F_B | at dist < ρ(p′_j)+ω: \|φ′_j\| ≤ e^{πtβ′_j} ≤ e^{πtg}; elsewhere β_k with dist(x,F_k) ≤ ω′, so x ∈ I_k and ℓ ≥ β_k | correct |
| Ghost zones | sum of the four probabilities [P(q)−P(p)]+P(q−1)+[P(q−½)−P(p−1)]+P(q−3/2) at x_1 = 0; it is c⁺(p_k)+O(ω^{1/2}) | correct |
| (4.2) and the budget | \|S\| = 1+n+f, \|B\| ≥ 1, \|T\| ≥ \|B\|+Σm′_j; light components have dist ≥ r, so n is not changed by Section 2 | correct |
| Table of Lemma 5 | all 16 columns recomputed with 30 digits: ρ(p) < ρ̄, (2/π)I(1+2ρ̄) < p/2, e, z = 2P(ρ̄), c⁺ | correct, no wrong entry |
| Interval products | a ≤ .627, .838, .804, .821 on [.5,1.5]; a+b ≤ 1.8973, 1.9441, 1.9609, 1.9698, 1.9698, 1.9669, 1.9804, 1.9550, 1.9521, 1.9023, 1.8292 on [1.5,3]; p ≥ 3: 1.8429 | correct; true suprema .698 (p = .95) and 1.930 (p = 1.74) |
| End of the proof | coefficients ½(1−a) ≥ .08, ½(2−a−b) ≥ .0075; losses 2Err+2Hκ(f+f′) ≤ .004(f+f′) | correct, .0035 remains |
| Order of the constants | ω; r(ω,X); κ = .0004/H; n_κ = C_r/κ; ω′ ≪ ω/n_κ and (n_κHC_r)^{−2}; A_0 > (8/π)HC_r/ω′; L; η_0. Nothing depends on #S, #T | correct; so the Theorem holds for every X ≥ 2 |

*Own derivation of the deciding point (number-free contents).* The number of components of the partner could enter through |E|. It does not: after (2.1) F′ lies in n_κ intervals of length 6f′, so the ω′-neighbourhood of F′ has measure ≤ n_κ(6f′+2ω′), although F′ itself may have any number of components; (H) is applied to E, whose components are neighbourhoods, #E ≤ #T°.

## 3. NEAR_PAIRS

| Step | What I checked | Result |
|---|---|---|
| Lemma 3, constants | S_1 at distance ≥ ρ/2 from Q on both sides: 𝓜 ≤ (2/π)·2A_*/(ρ/2) = 2.55A_*/ρ < 3A_*/ρ = 2ε; S_0 ⊂ Y+[−ρ,ρ], because ρ/2+ρ/8 < ρ; \|S\|\|T\| ≤ 1.44 ≤ 2 | correct |
| Lemma 3, use of (H) | S_0 = S∩(interval): different components of S_0 lie in different components of S, and one component of S is missed: #S_0 < #S; #T_ε ≤ #T | correct (F5: points) |
| (a) no light components | forbidden radii ≤ N(1+2A_0)f; \|hull F_k\| ≤ N(1+A_0)f. The price \|hull T\| was used in [D] only in (2.1) and (2.3) | correct |
| (b) heights | Y = F, ρ = r/4: Y+[−ρ,ρ] ⊂ {dist > 3r/4}, misses K, μ ≤ f; C_N = C·N/r. β_k ≤ ½f(e(¼)+ω), e(¼) = 5.89 | correct |
| (c) unbounded p_k | p−(4/π)I(1+2ρ(p)+ω/2) > 0, because I decreases; it tends to ∞, since I(1+2ρ+ω/2) ≤ I(1+ω/2); so it has a positive minimum on [¼,∞). I is Lipschitz on [1+ω/4,∞), so ℓ′I(1+2ρ_1/ℓ′) → I(1+2ρ_1) uniformly in p. So r = r(ω) also for p_k → ∞ | correct |
| (c) dependence of o(1) on the pair | S and T are fixed while t → ∞; only exponents are compared | correct |
| (d) | d(S) ≤ \|S\|−\|K\| ≤ η; so d(S)+d(T) ≤ 2η ≪ η^{2/3} | correct |
| (e) | two bounds of the same number \|B\|u_{S_0}(x_1), weights .995 and .005; ½·.005·1.02 = .00255 ≤ .0026; .0075−.0026−.002 = .0029; d(S) ≤ d(S_0)+f, because m(S) ≥ m(S_0) and \|S∖S_0\| ≤ f | correct |
| (e), f = f′ = 0 | min ≤ mean value; \|S\|, \|T\| ≥ 1 | correct |
| (f) | (1.5) of weighted_reflection: \|log p_x−log p_{x′}\| ≤ Ct\|x−x′\|^{1/2}+C log t; a δ-net suffices. The weight ℓ depends on x_1, see F4 | correct |
| Theorem 2, Step 1 | Lemma 18 with q = q_0 and gap distance 2G(d): log(16q_0/G) ≥ .29q_0/d means G ≤ ½G, impossible; hypotheses 0 < 2G ≤ q_0/40, d ≤ 1/10 hold for small d. e ≤ 2·2G(d) | correct |
| (2.2) | A(S,T) = \|J\|\|J′\|A(S^♯/\|J\|,T^♯/\|J′\|); \|S^♯∖J\|/\|J\| ≤ (η_0/2)/.95; .001·.95 ≥ .0009; (H) for the filled pair, since it has at most as many components | correct |
| Step 2, q_1 | Lemma 18 after scaling (gap distance ≥ s/2, defect ≤ ε_1): q̃ ≤ (log 1280/.29)ε_1 = 24.7ε_1 or q̃ ≤ 3.45ε_1log(64q̃/s) ≤ 3.45ε_1log(32/s); factor 2(1+e) ≤ 4 | correct |
| Step 2, b | ρ = s/2 < s: Y+[−ρ,ρ] misses J_1, μ = q_1 | correct |
| (2.4) | S^♯∖J_1 is a union of components; \|J_1\| ≤ \|S^♯\|+Ns; one-interval theorem A(J_1,T) = \|J_1\|m(T) | correct |
| End | ε_1 is exponentially small in q_0/D, so the error is ≤ ¼D | correct; no circular choice: η_0, then q_0, then η_* |

*Section 3 of [NP]:*

| Step | What I checked | Result |
|---|---|---|
| Lemma 4 | F is bounded by e^{πt(β+o(1))} on S_h∖S, β = \|hull T\|max u_{S_h} there; u_{S_h} → u_S uniformly | correct |
| Theorem 3 (i) | one-sided obstacle at distance ≥ D_k: 𝓜 ≤ (2/π)A_*/D_k < 2ε_k; #S′_k < #S_k; both sides of the gap are treated | correct |
| (ii) limit, shrinking components | P_h: Martin function ≤ Ch by Lemma 1 of HEAVY_PIECES with a fixed radius smaller than half of the distances between the points of P and S*: μ = 2h, G bounded. \|S*\| = 1, because only lengths tending to 0 are lost | correct |
| (ii) merging components | the limit intervals touch and are united: #S* < #S_k, then (H_N) gives A(S*,T*) ≤ ½, a contradiction | correct |
| (ii) components that run to infinity | excluded by (i) | correct |
| (ii) order of the limits | first k → ∞ for fixed h, then h → 0; Lemma 4 twice, \|hull T*_h\| bounded | correct |
| (a), (b), (c) | (a) needs that S, T are not intervals: true, since A(S,T) > ½. (b): β+½(1−\|R\|) ≥ ½Θ_N. (c): #S′ ≤ #S | correct |

*Own derivation of the deciding point (Theorem 2 has no gap between "nearly intervals" and "intervals").* The dangerous sets are K cut by gaps of size G ≈ e^{−c/d}: they have small defect although neither Theorem 1 nor continuity applies. Filling costs e ≤ 4G(d), which is exponentially small in 1/d. After filling either the defects of the filled sets are ≥ e/c_1, and Theorem 1 pays the filling, or they are ≤ ε_1 = e/c_1; then the set of LARGER original defect D is kept unfilled as the partner of one interval J_1, and one-interval theory gives the gain ½D ≫ ε_1^{1/2}log(1/ε_1). Both cases are covered, for all ratios d/d′.

## 4. EXTREMAL_PAIR

| Step | What I checked | Result |
|---|---|---|
| maximum point x_0 | covering of S by finitely many neighbourhoods | correct |
| Prop. 1 (a)–(d) | (a) maximality, or (H_N) if #S′ < #S; (b)–(d) by subtraction. "Force" is only a pair of one-sided inequalities, see F6 | correct |
| Prop. 2 | 𝓜[m] < 2ε in a neighbourhood of x_0 in S_0 (= neighbourhood in S, because S_1 has positive distance from x_0); 2ε#T ≥ (Θ\|S\|/\|S_0\|−1)\|T\| | correct |
| Cor. 3 | (a) constants 4/π, 2/π, 2ζ/π, ζ/π; 4/π = 1.27 < 1.3; (b) c = ½Θ\|S\|\|T\| gives 2Θ/π; (c) one-sided, \|S_0\| ≤ \|S\|, \|S_1\| ≥ μ; 1.2/π = .382 < .39 | correct |
| Prop. 4 (P1), (P2) | (P2): ½Θ\|T\| = A(S,T)/\|S\| ≤ A(S,T)/(2\|x_0−b\|) gives 2\|x_0−b\| ≤ \|S\| < \|hull S\| ≤ 2\|x_0−b\| | correct |
| Prop. 4 (P3) | g → 0: Lemma 4 of [NP] and (H_N); g → ∞: [Dec]; induction on N | correct |

## 5. Issues and exact text of the fixes

**F1 ([Dec], Corollary 3; condition missing).** In the second claim ξ must have a positive distance from (T_1)_ε. Replace "Let |x| ≤ r, |ξ| ≤ r, r < R+½" by:
> *Let |x| ≤ r, |ξ| ≤ r, where r < R+½, and in the second claim r+ε < R+½.*

**F2 ([D], Proposition 4(ii) and 4.2; a condition is used but not stated).** In 4.2 the step function b = β_k on F_k is used in Proposition 4(ii) (exchanged roles), so β_k ≤ Y is needed also for p_k ≥ ¼. It is true, but only [NP] says so. Add after the definition of β_k for p_k < ¼:
> *We take C_r ≥ 1 in Lemma 2. As X ≥ 2, H ≥ 5, and e(¼) < 5.9, we have β_k ≤ ½f(e(¼)+ω) ≤ 3f ≤ HC_rf = Y_S (ω ≤ .1) for all k with p_k ≥ ¼; so β_k ≤ Y_S ≤ Y for all k, and β′_j ≤ Y_T ≤ Y for all j.*

**F3 ([D], 4.2; semicontinuity).** Corollary 2 of [J] is formulated for upper semicontinuous step functions. In the definition of g replace "dist(x,K) < ρ(p′_j)+ω" by "dist(x,K) ≤ ρ(p′_j)+ω". [At the end points both bounds for φ′_j hold.]

**F4 ([D], Section 4; uniformity in x).** (Q4) is a statement for one fixed x_1. [NP] (f) supplies the uniformity for [D] too, but there the weight ℓ depends on x_1. Add at the end of 4.2 (and refer to it in [NP] (f)):
> *Uniformity. Let w = β_k on I_k, w = g elsewhere (maximum, if both apply); w does not depend on x_1, and w ≤ max{ℓ,g} for the function ℓ that belongs to any x_1. The functions x ↦ t^{−1}log sup|G(x)|, sup over G ∈ PW_{tB} with ∫_{ℝ∖S_0}|G|²e^{−2πtw} ≤ 1, are equicontinuous on compact sets, uniformly in t ((1.5) of weighted_reflection.md). (Q4) bounds them at the points of a finite δ-net (points x_1, resp. points x ∈ K beyond ±1/6), and the right side of (4.1) is continuous in x_1. Let t → ∞ and then δ → 0. In 4.1 the same argument is used with w = Y_S on the hulls of the F_k.*

**F5 ([NP], Lemma 3; end points).** S∩(Q+[−ρ/2,ρ/2]) may contain isolated points (the window touches an end point of a component). Add: 
> *Isolated points of S_0 are omitted; they belong to S_1 as end points of its intervals, and they are not in Q.*

**F6 ([EP], after Proposition 1).** "every end point of S has the same force ½Θ|T|" is more than is proved (differentiability is not known). Replace the sentence by:
> *In words: let a(h) be the change of A(S,T), if an end point of S is moved outwards by h (inwards for h < 0). Then a(h) ≤ ½Θ|T|h for all admissible h of both signs. So if a is differentiable at 0, then a′(0) = ½Θ|T| for every end point, next to a gap or at the end of the hull; and the maximum of A over the position of a component is attained at the given position, so no gap exerts a force.*

*Wording only:* [NP], after Theorem 3: "it is not close to a pair of intervals" means "the two sets are not both close to intervals (max{d(S),d(T)} > η_*(N))".

## 6. Attempts to refute

1. *Lemma 18* on 6608 random configurations (2 to 5 components, gaps 10^{−6} to .3, d ≤ .1): the quotient d/(.29q/log(32q/G)) is always ≥ 14.7; the form used in [NP], q ≤ max{40G,(d/.29)log(32/G)}, holds with a factor ≥ 17. So Steps 1, 2 of Theorem 2 rest on a very safe inequality. The proof of Lemma 18 was read again; no error.
2. *Lemma G* (u_S(y) ≤ (left mass·right mass)^{1/2}): largest violation 2·10^{−8} (rounding) in 1500 random sets. *Lemma 1(b), Lemma 3 of [D]:* see Section 2.
3. *Table of Lemma 5:* recomputed; besides the products of the table the true functions were scanned with step 1/400 on [½,10].
4. *f ≪ f′.* I looked for a pair where one far mass is much smaller than the other one and a cut costs the larger one. The second cut in S uses only Y_S ∼ f, the first cut uses Y ≤ C_Nη at distance ≥ ω/4 and √η; all error terms are ≤ (small)·(f+f′), and the balance is made for the sum. No counterexample.
5. *Far pieces of both sets at the same distance (resonance), and p_k → ∞.* (3.2) is uniform for p ≥ ¼ (Section 3, (c)). In (4.2) differences of P are ≤ (length)^{1/2} at every distance.
6. *Small pieces within the distance r of K.* They stay in S_0 and T_0 (any number); J⁺⁺ needs only ϱ = 2r ≤ h. The gain (e) covers them by d(S_0), d(T_0).
7. *A set with gaps of size e^{−1/η}* (small defect, large number of large pieces): this is the case where Theorem 1 does not apply; it is covered by filling (Section 3, own derivation).
8. *Limit in Theorem 3 with a component that shrinks while it runs into a longer one, or shrinks to an end point of S\*:* its limit point lies in S*, and S_k ⊂ S*_h for large k; correct.
9. *True exponents.* I solved the extremal problem for t = 6, 9, 12 (70 to 135 basis functions, 260 bits) for four pairs: K∪[1,1.1] twice; K∪[2.1,2.2] against [−2.2,−2.1]∪K; both sets with pieces .05 at distance .3 on both sides; both sets cut by a gap .02. The slopes at the centre are .494 to .519 (½|S||T| = .605), the contents of the far pieces ≤ .098 (≤ .051 at p = .5, where ½m·e(p) = .167). No contradiction (pre-asymptotic values, no proof).

## 7. Can η_* be made independent of N? (requested paragraph, with proofs)

*Short answer.* (A) Yes, if ONE of the two hulls is bounded: then η_* depends only on X = min{|hull S|,|hull T|}, not on N. (B) In general η_0(N) can be taken ≥ c/N and η_*(N) ≥ c/(N log 2N), with absolute c. (C) What remains are pairs in which both hulls are long (≥ a power of 1/η) and N ≥ c/η, that is, long sparse chains of tiny components in both sets; one pointwise estimate, (W) in 7.4, would remove N completely. **(A), (B) and Lemma C are mine and not audited.**

**7.1. Proposition A.** *For every X ≥ 2 there is η_*(X) > 0 (independent of N) such that: |S| = |T| = 1, min{|hull S|,|hull T|} ≤ X, d(S), d(T) ≤ η_*(X) and (H_{#S+#T}) imply A(S,T) ≤ ½, with strict inequality unless S and T are intervals.*

*Part 1: Theorem 1 of [NP] holds with η_0 = η_0(X), if S ⊂ K+[−X,X] and T is arbitrary (or conversely).* η, f, f′, r as in [NP].
(1) Remove from T the components in {dist ≥ r} with max u_T ≤ κf′/(1+2X); by (Q1) the price is ≤ |hull S|·κf′/(1+2X) ≤ κf′. By Lemma 2 of [D] (for T) the far part F′ of the rest T° lies in n′ = C_rX/κ intervals of length 6f′, and by (Q1) A_ξ(T°,S) ≤ Y_T := (1+2X)C_rf′ there. Only the short hull of S was used.
(2) *Heights in S.* Let φ ∈ 𝓕(t;T°,S). Cut with a symbol that is 1 on t[½+r,∞) and 0 on (−∞,t(½+¾r)] (no gap of S is needed), with the height profile A_*1_{u ≥ C/r}+Y_T1_{u ≥ R}, R = CY_T/r. The result has its frequencies in S∩{dist ≥ ¾r} (measure ≤ f, fewer than #S components, because K is missing) and is e^{o(t)} off a set E, #E ≤ #T°, |E| ≤ C/r+n′(6f′+2R) ≤ 2C/r, if X²η ≤ c. By (H) A_y(S,T°) ≤ ½f|E| ≤ C_rf =: Y_S for dist(y,K) ≥ r.
(3) *Contents by local mass.* Let w = A_0f, A_0 = C_rn′, dist(y,K) ≥ 2r. Cut first as in (2), but with the transition zone {r ≤ dist ≤ 3r/2}; the result has its frequencies in {dist ≥ r}, so it is ≤ e^{πt(Y_S+o(1))} on ℝ and e^{o(t)} off a set E as in (2). A second cut to the window [y−w,y+w] (symbol 1 on the half window, profile Y_S1_{u ≥ R_w}, R_w = CY_S/w ≤ 1/n′) enlarges E, which lies in n′+1 intervals, by a set of measure ≤ C. So by (H) A_y(S,T°) ≤ C_r|S∩[y−w,y+w]|.
(4) Choose successively y_1, …, y_n ∈ S∩{dist ≥ 2r} with the largest local mass in [y−w,y+w], such that the component of y_j does not meet [y_i−2w,y_i+2w], i < j. These windows are disjoint; so the local mass of all other components is ≤ f/n, and they can be removed for C_rf/n ≤ κf, n = n(κ). The rest lies in n intervals of length 6w.
(5) Now both far parts lie in a number of short intervals that depends only on X. Continue with Sections 2 to 5 of [D] (heavy intervals of length 6w, resp. 6f′; Y_S, Y_T as above) and with [NP] (c) for the unbounded distances in T, (e), (f). In (e) S∖S_0 and T∖T_0 lie in {dist ≥ r}, so d(S) ≤ d(S_0)+f, d(T) ≤ d(T_0)+f′. All constants depend only on X.

*Part 2: small defects.* Let |hull S| ≤ X, d, d′ > 0 small, D = max{d,d′}, η_0 = η_0(2X) from Part 1, q_0 = η_0/4. Step 1 of [NP] contains no N (Lemma 18 has no N): S^♯, T^♯, e+e′ ≤ 8G(D), and either A(S,T) < ½, or d(S^♯)+d(T^♯) ≤ ε_1 := (e+e′)/c_1 ≤ (256q_0/c_1)e^{−.29q_0/D}. In the second case let s = ε_1^{1/2}, G = S^♯ or T^♯ (the set with the smaller original defect), x_1 a maximum point of u_G, and let J_1 be the hull of the components of G whose GAP DISTANCE from x_1 is < s. Then |J_1∖G| ≤ 2s (not Ns), and Lemma 18 gives q_1 := |G∖J_1| ≤ 100ε_1log(32/s), as in [NP]. Components outside J_1 may now be very close to J_1; so Lemma 3 of [NP] is replaced as follows.
*Case I: D = d(S).* Then G = T^♯. For ξ ∈ T^♯∖J_1, by (Q1) and Lemma G (close all gaps),
  A_ξ(T^♯,S) ≤ |hull S|u_{T^♯}(ξ) ≤ X(|T^♯∩(−∞,ξ)|·|T^♯∩(ξ,∞)|)^{1/2} ≤ X(2q_1)^{1/2}.
Removal: A(S,T) ≤ X(2q_1)^{1/2}+A(S,J_1) = X(2q_1)^{1/2}+|J_1|m(S) ≤ ½−½D+e+e′+s+X(2q_1)^{1/2}.
*Case II: D = d(T).* Then G = S^♯. Let v = D²/X, δ = D/20. Remove from T the components with max u_T ≤ v; price ≤ |hull S|v ≤ D² (partner S^♯, same hull). By Lemma 1(b) of [D] (|T| = 1) the rest T° lies in C/v intervals of length 6. Let R be the union of the components of S^♯ that are not contained in J_1+[−δ,δ]; they have distance ≥ δ/2 from J_1. All functions of 𝓕(t;T°,S^♯) are ≤ e^{πt(X+o(1))}. Cut them at the distance between δ/4 and δ/2 from J_1 with the profile X·1_{u ≥ CX/δ}: the result is e^{o(t)} off a set E, #E ≤ #T, |E| ≤ (C/v)(6+CX/δ) ≤ CX²D^{−3}, and its frequencies lie in a part of S^♯∖J_1. By (H) A_y(S^♯,T°) ≤ ½q_1|E| ≤ CX²D^{−3}q_1 on R. Removal of R:
  A(S,T) ≤ D²+CX²D^{−3}q_1+|J_1+[−δ,δ]|·m(T) ≤ D²+CX²D^{−3}q_1+½(1+e+2s+2δ)(1−D) ≤ ½−½D+D/20+D²+e+s+CX²D^{−3}q_1.
As e+e′, s, q_1 are exponentially small in q_0/D, both bounds are ≤ ½−¼D for D ≤ η_*(X). ∎
*Consequence for Theorem 3 (a):* max{d(S),d(T)} > max{η_*(N),η_*(X)}, X = min of the hull lengths (|S| = |T| = 1). [In the variant with both hulls ≤ X Part 1 is simply the theorem of [D] with the gain (e).]


**7.2. Proposition B.** *There is an absolute c_0 > 0 such that Theorem 1 of [NP] holds with η_0(N) = c_0/N; so Theorem 2 holds with η_*(N) = c/(N log 2N).*
*Proof.* Let Nη ≤ c_0; ω, r, κ, n, ω′, A_1 are absolute constants chosen in this order; C_r depends on r only. f = |S∩{dist > r/2}|, f′ in the same way.
*Step A (heights, replaces (b)).* Let c, c′ ≤ A_* be the best uniform bounds of A_y(S,T) on S∩{dist ≥ r} and of A_ξ(T,S) on T∩{dist ≥ r}. Let φ ∈ 𝓕(t;T,S). Cut with the symbol 1 on t[½+r,∞), 0 on (−∞,t(½+¾r)] (no gap of S is needed) and the radial height profile m_0(u) = A_*1_{u ≥ R_0}+c′1_{u ≥ R}, R_0 = CA_*/r, R = Cc′/r. The result G has its frequencies in t(S∩{dist ≥ ¾r}) (measure ≤ f, fewer than #S components, because K is missing), equals φ on t(S∩{dist ≥ r}) (right side), and |G| ≤ e^{o(t)} off E = {dist(ξ,K′) ≤ r+R_0}∪{dist(ξ,T∩{dist ≥ r}) ≤ R}. #E ≤ #T and |E| ≤ (C/r)(1+Nc′). By (H), and in the same way for T,
  c ≤ ½f(C/r)(1+Nc′), c′ ≤ ½f′(C/r)(1+Nc).
If CNη/r ≤ 1, then c ≤ ½(C/r)f+½c′ and c′ ≤ ½(C/r)f′+½c, so c, c′ ≤ (C/r)(f+f′), Nc, Nc′ ≤ 2, and therefore c ≤ C_rf, c′ ≤ C_rf′, |E| ≤ C_r.
*Step B (contents by local mass, no gaps, no hulls).* Put A_0 = C_rN/ω, w = A_0f (≤ r/2). For y ∈ S, dist(y,K) ≥ 2r: cut first from K as in Step A, now with the transition zone {r ≤ dist ≤ 3r/2}; the result has its frequencies in {dist ≥ r}, so it is ≤ e^{πt(c+o(1))} on ℝ, c ≤ C_rf, and ≤ e^{o(t)} off a set E as in Step A. Then cut to the window with the symbol 1 on [y−w/2,y+w/2], 0 off [y−w,y+w] and the profile c·1_{u ≥ R_w}, R_w = Cc/w ≤ ω/N. The exceptional set is E+[−R_w,R_w], of measure ≤ |E|+2N·ω/N ≤ C_r. By (H)
  (B) A_y(S,T) ≤ C_r·|S∩[y−w,y+w]|.
*Step C (light components; replaces Section 2 of [D]).* Choose successively y_1, …, y_n ∈ S∩{dist ≥ 2r} with the largest local mass |S∩[y−w,y+w]|, where the component of y_j must not meet the intervals [y_i−2w,y_i+2w], i < j. The windows [y_i−w,y_i+w] are disjoint, so every remaining y has local mass ≤ f/n. By (B) all remaining components are removed for the price C_rf/n ≤ κf, n = n(κ). The others lie in n intervals of length 6w. The same for T (w′ = A_0f′).
*End.* Now follow [D] with "heavy intervals" of length 6w, 6w′, clusters separated by A_1f, A_1 > (8/π)C_r/ω′, Y_S = C_rf, Y_T = C_rf′, and [NP] (c), (e), (f). The number of clusters is ≤ n, |hull F_k| ≤ n(6A_0+A_1)f ≤ C(κ,ω)Nη, |E| ≤ 1+4r+2ρ_1+ω′+n(6A_0f′+2ω′). Everything that contains A_0 is ≤ C(κ,ω)Nη, hence small, if c_0 is small. (Q1) is not used. This gives η_0(N) = c_0/N. In Step 2 of Theorem 2 Lemma 3 has the constant CN, q_0 = c_0/(4N), and CNε_1^{1/2}log(32/ε_1^{1/2}) ≤ ¼D as soon as q_0/D ≥ C log 2N. ∎
[In [NP] the same bookkeeping gives only η_0(N) ≈ N^{−10}.]

**7.3. Lemma C (heights without hulls; N only in a logarithm).** *Let S, T, f′ be as in Theorem 1 of [NP], (H_{#S+#T}), p ≥ r. Then for y ∈ S, dist(y,K) ≥ p,*
  A_y(S,T) ≤ C_r(1+f′log³(2N/f′))·|S∩{dist(·,K) ≥ p/2}|.
*Proof.* Let c_q be the best uniform bound on S∩{dist ≥ q}, q ≥ p. Let W be the union of the components of S that lie in {dist > 2q}, S_q = S∖W. If y ∈ S_q, then A_y(S,T) ≤ c_{2q}+A_y(S_q,T), because every F ∈ 𝓕(t;S,T) is ≤ e^{πt(c_{2q}+o(1))} on W. |hull S_q| ≤ Cq/r, so every φ ∈ 𝓕(t;T,S_q) is ≤ exp(πt(Cqu_T(ξ)/r+o(1))) on T. Cut φ with the symbol 1 on dist ≥ q, 0 on dist ≤ q/2 (one side; no gap of S is needed) and the radial profile m_0(u) = c_0q·uθ(u), θ(u) = (2+|log u|)^{−2}; uθ(u) is nondecreasing and ∫_0^∞θdu/u = 1, so c_0 = .39 is allowed (cut off m_0 near 0 and ∞). The result is ≤ e^{o(t)} off E = ∪_{ξ∈T}[ξ−R(ξ),ξ+R(ξ)], R(ξ) ≤ C_ru_T(ξ)(2+log(1/u_T(ξ)))². The quotient |hull S_q|/q is bounded; therefore no hull enters. #E ≤ #T.
*Measure of E.* The points with dist(ξ,K′) ≤ r give ≤ C_r. For dist(ξ,K′) ≥ r we have u_T ≤ C_ru_V, V = T∩{dist > r/2}, |V| = f′ (Lemma 1(a) of [D]). By the thickening lemma (THICKENING_FINAL_A.md) with δ = v/(2K_0) the set {u_V ≥ v}+[−δ,δ] has measure ≤ 2f′, so it has at most 2K_0f′/v components. Hence the points with 2^{−k−1} < u_V ≤ 2^{−k} contribute ≤ C_rf′(1+k)² to |E|. Sum over 2^{−k} ≥ f′/N²; the points with u_V < f′/N² enlarge each of at most N components by ≤ C_r(f′/N²)log²(2N/f′). So |E| ≤ C_r(1+f′log³(2N/f′)).
By (H) A_y(S_q,T) ≤ ½|S∩{q/2 ≤ dist ≤ 2q+η}|·|E|, so c_q ≤ c_{2q}+½|S∩{q/2 ≤ dist ≤ 2q+η}|·|E|. Add these inequalities for q = p, 2p, 4p, …; every point is counted at most three times. ∎
So the constant C_N in (b) of [NP] may be replaced by C_r, if ηlog³(2N/η) ≤ 1, for any hulls. In 7.2 the condition Nη ≤ c_0 is needed only in Steps B, C (contents of single light components). There the heights of the tiny components of the partner contain the additive term "content of the far group", which is not proportional to their length; this is the point where (W) is missing.

**7.4. Where N is really needed, and what would remove it.** In both propositions N (or X) enters only through the measure of the neighbourhoods of the far components of the partner, on which the cut-off function is not yet ≤ e^{o(t)}; the radii are ∼ (height of the component)/(length of the cut). So one needs heights of tiny components that are proportional to their own Martin function. It would be enough to know
 (W) *there is an absolute constant C_W such that sup_C A_y(S,T) ≤ C_W|T|·max_C u_S for every component C of S* (for the pairs of Theorem 1, and (H) may be assumed).
(W) is (Q1) with C_W|T| in the place of |hull T|. If it is true, then in [D] H may be replaced by 2C_W, and with [NP] (c), (e), (f) and Case I of 7.1 (with (W) in the place of (Q1)) both η_0 and η_* are absolute constants. With C_W = 1 and pointwise in y this is (PW), which is false (constructor_A.md, Section 10, numerical; there the quotient is 1.04); (W) with a larger constant is not excluded. (W) is known, if all components of S have lengths ≤ B·(smallest gap of S) (constant depending on B; [B], Theorem 1(d)), and trivially, if |hull T| ≤ C|T|.
*Why (W) is plausible (heuristic, not a proof).* By the mechanism of constructor_A.md, Section 10, a short component C of S (length ℓ, at the point y) sees more than |T|u_S only if parts of F with frequency distance p are exponentially large near y and cancel off S; then the height on C can grow by ≈ pℓ. Such a cancellation at y costs |T|(X_S(y)−1) ≥ cp (X_S = ∂_yu_S off S; for one interval and one gap this is the condition ½(X_S−1) ≥ p of the cluster lemma). But then |T|max_Cu_S ≈ ½|T|X_S(y)ℓ ≥ c′pℓ. So the excess should always be ≤ C|T|max_Cu_S. To make this rigorous one has to control the cancellation for many parts of F on many scales at the same time.
*What is harmless, and a test case.* If for some g ≤ r the far part S_f splits into clusters with hulls ≤ Bg and mutual gaps ≥ g, then [B], Theorem 1(d) (clusters that are intervals), or MASS_CONTENTS, Corollary 2 (with (H)), K_1 = K∪N, gives contents ≤ C(r,B)·(mass of the cluster) for every partner T, without N and without hulls. So regular chains with any number of pieces are harmless. Open are far parts without such a scale. The simplest example is geometric dust: one piece of length f/2 at a point y_0 and very short pieces at y_0±f(1+ε)^j, j = 0, …, J, f(1+ε)^J ≈ r, with ε → 0 (N ≈ ε^{−1}log(1/f)). At every scale g the pieces at distance ≤ g/ε from y_0 form one chain, and all constants (of [B], [Dec], Step B) grow with 1/ε. I suggest to test (W) for this S and for partners T of the same kind.
*Why cutting and decoupling alone will not do it.* Suppose that the heights are ≤ c outside of the window |x−y| < ρ. The smallest type that removes them at y is c/ρ (extremal function c−(c/ρ)(ρ²−x²)^{1/2}). So T is replaced by T_ε, 2ε = c/ρ, and the light components of T_ε cost |window|·½·2ε = 2ρ·c/(2ρ) = c again. The argument is exactly neutral, at every scale.
*Smaller remark.* Only components of the partner with heights > κm_k matter for the content of a cluster of mass m_k: if |φ_k| ≤ e^{πtλ} off E_λ, then by (H) the content is ≤ λ+½m_k|E_λ|. So in Step A of 7.2 N may be replaced by the number of far components of T with heights > κf and of S with heights > κf′.

## 8. End

**(1) Relation to the question of the sheet.** The sheet asks if C(S,Σ) ≤ C(ε)e^{(π+ε)|S||Σ|} for all sets of finite measure; by the earlier reduction this is A(S,T) ≤ ½|S||T| for all finite unions. These four texts do not prove it. They prove: (i) pairs whose two sets are intervals up to parts of measure ≤ η_0 are no minimal counterexamples; (ii) a counterexample with the smallest number N of components can be chosen as a maximizer of 2A(S,T)/(|S||T|), it satisfies max{d(S),d(T)} > η_*(N), every group of components carries at least its fair share, translations do not increase A, far groups are excluded by (2.1) of [EP]. *Open:* all pairs with a defect that is not small; the statements (P1), (P2), (P3); a bound η_* without N for pairs with two long hulls.
(P1)–(P3) are sufficient conditions; [EP] says correctly that they are not proved.

**(2) Novelty and credit (short search).** The setting (Amrein–Berthier, Nazarov 1993) and the higher-dimensional form (Jaming 2007) are classical. If one of the two sets is an interval, there are two recent papers which should be quoted next to the one-interval theorem: arXiv:2607.19192 (July 2026) proves that for an interval Ω and a measurable set E the concentration constant is at most the one for an interval of the length |E| (the conjecture of Donoho and Stark, without restriction on |Ω||E|); arXiv:2607.20965 (July 2026) proves that for one interval maximizing sets exist and are finite unions of intervals. The second one is the closest analogue of Theorem 3 of [NP] (existence of an extremal pair); there one set is a fixed interval, here both sets vary with a fixed number of components, and the quantity is the exponent. I found nothing about pairs of finite unions with small defect, or about the first variation of [EP]. The multiplier with prescribed decay (kernel lemma) is standard (Beurling–Malliavin type constructions, Hörmander's theorem); its use for the decoupling T → T_ε is, as far as I found, new.
[For problem N130 the search also showed: *The sharp one-sided uncertainty principle for signals with spectrum in several intervals*, Mathematics 15 (2027), no. 1, 117; the optimal exponent for a finite union of intervals. I did not read it.]

**(3) Not checked.** The quoted sources beyond the statements that are used: Lemma 5 and the removal in [B], Theorem P of POINT_REFLECTION, (1.5) of weighted_reflection.md, the Main Theorem of constructor_A.md (computer-assisted; it is used only for (0.1) of [EP]). Theorem J⁺⁺ was audited in the previous task. HEAVY_PIECES, Lemma 1: statement and use, not the proof. The numerical remarks in [NP], Section 4, and [EP], Section 3 (3), and the remark (1) after Proposition 4 were not reproduced. Propositions A and B of Section 7 are mine and need an audit by somebody else.
