Curated by Paata Ivanisvili

# N131, near_intervals.md and many_intervals.md (exponent π in the Amrein-Berthier-Nazarov inequality): hostile audit E2

Targets: `near_intervals.md` (md5 03e16574acd67b1d847bf47509a883de), `many_intervals.md` (md5 57ec6d13522443bf7c173bf44345cae7), folder `n131_E_audit_version`. Started: Wednesday 30 December 2026, 10:52 PT. No blind report and no other audit of these texts was opened.

STATUS: FINAL, 11:23 PT, 30 December 2026. All claims are VALID (Corollary 14 and one example of Theorem 17 under the Main Theorem of constructor_A.md). No fatal error, nothing that must be repaired, six cosmetic changes (Section 11).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 13 (closed system) and the tools of constructor_A.md in the form used here | VALID |
| Lemmas 14, 15 (half-line lemma with gain) | VALID |
| Lemmas 16, 17, 18 | VALID |
| **Theorem 11** (symmetric case) | VALID |
| **Proposition 13** (uniformity in the number of components) | VALID |
| Lemmas 19, 20, 21, **Theorem 12** (S arbitrary) | VALID |
| Lemma 22, **Corollary 14** | VALID, conditional on the Main Theorem of constructor_A.md with its certificates |
| **Theorem 15**, integral form (15.2), **Corollary 16** | VALID |
| Lemma 23, **Theorem 17**, **Corollary 18** | VALID (the example with pairs of intervals uses the Main Theorem) |

## 2. The tools in the form used here

| Tool | What I checked | Result |
|---|---|---|
| (S1) (Theorem 7 with a bound b for the other frequencies) | f = F·1_S has spectrum condition ∫_{ℝ∖tΣ}\|f^\|² ≤ 1; the hypothesis A_η(Σ,S) ≤ b on Σ∖J bounds f^ on t(Σ∖J), so sup_ℝ log\|F'\| ≤ πt(b+o(1)); then (F3) for F_J with the type \|J\|; b ≥ 0 | correct; the number of components does not enter |
| (S2) (Theorem 3 for a hull B) | ϱ = 0 on tB, ϱ = e^{−2πt(ℓ+ε)} outside; ∫\|f^\|²ϱ ≤ 1+Ct\|S\|, also if B contains gaps; ϱ is monotone on both sides of the base point; Theorem 4 of round 3 needs only this | correct |
| Theorem 4 of round 3 | Boole map, V_k*L²(S) ⊂ L²(J), PV_k* = PV_k*P, layer-cake over half-lines | correct |
| (S3) | one-interval bound for hull Σ | correct |
| (F1) to (F4), Lemmas 7, 8, (9.3), merging | maximum principle; Neumann series with log-convex terms; merging with one marked point keeps the total gap length | correct in the form used |

## 3. The half-line lemma (point 2 of the task): Lemmas 14, 15

| Step | What I checked | Result |
|---|---|---|
| Step 1 | T is a contraction because every w ∈ G^+ is ≥ D; ũ_G(w) ≤ ũ_{G_1}(w−D) for w ≥ D, ũ_G ≤ L below D. \|P\|−\|P'\| = ∫_{G^+}(w²−(w−D)²)' dw = 2DL **exactly** (own computation), and the price for the interval [0,D] is (2/π)DL; so the rate ½−1/π remains | correct in every step of the iteration, since each P^{(l)} is again a set of the same kind |
| Step 2 | V = τ+P_τφ(0), dV/dτ = P_τ[1−Λφ](0). The only delicate point is Λφ ≤ 1 on the flat pieces (w_0,w_1) of the majorant: Λφ increases there with w and at w_1 (last maximum point) φ = u, φ ≥ u, so Λφ(w_1) ≤ 1; to the right of w_1 u is strictly decreasing near w_1 (real analytic), so φ is C^{1,1} there | correct |
| rebasing | (−∞,0)∪P' = (−∞,e)∪(P''+e); both functions have the same normalisation \|x\|^{1/2}+O(\|x\|^{−1/2}); coefficient of \|x\|^{−1/2}: ½e+K(P'') | correct |
| Step 3 | density of the image of dy after the l-th shift 1−D_l/W_l^{1/2} | correct, (13.2) |
| Step 4 | (g_i/a_i)(p−q)/(1−q) with p−q as in the text; ΣΔ_i ≤ W^{1/2}(1−δ); min over (0,1) of 2.54(−log(1−δ))−2δ−3δ² is ≥ 0 | correct (.0591 ≥ .059) |
| Lemma 15 | supremum at left end points of gaps; contraction of the later gaps; rising sun lemma with equality (b < N because Φ(N) < Φ(t) for all t < N) | correct |

*Own test* (`martin.py`, `check_lemma14.py`; own solver for u_G, checked with Λu = 1): 4000 random sets with up to 8 components, lengths and gaps between e^{−9} and e²: smallest (½\|P\|−K)/Ξ = .333, after a local search .3286 (claim .059). Steps 1 and 2 tested separately: no violation. **No dependence on the number of components.**

## 4. Lemmas 16, 17, 18 and Theorem 11

| Step | What I checked | Result |
|---|---|---|
| Lemma 16(i) | w² = (z−β)/(z−α), u_B = Im(ℓw/(1−w²)), ∂q/∂Im w = ϱ, symmetry on P; so U = G_G[ϱ], ϱ ≥ ℓ | correct |
| (ii) | contraction of the first r/2 of the gaps, merging with the marked point y; K(Q^v) ≥ (2/π)hg^{1/2}, K ≤ ½\|Q^v\| ≤ μ/(2ℓ'); 1.2·(π/4)·(2.1ℓ')^{1/2} ≤ 2.45 for ℓ' ≤ 3.2 | correct (≤ 3) |
| Lemma 17, far points | s > t gives r ≥ ¾s and r/2 ≥ t/4, so μ ≤ f; ∫φ dw ≤ Cf by Lemma 14 with the base (−∞,ζ_1) | correct |
| majorant of U | ϱ ≤ ℓ_+(1+Ct)+Cσ1_{G_f}; T_f ≤ sup_{G_f}T_f on G∖G_f (maximum principle); so the majorant of T_f is ≤ φ | correct |
| expectation | exit density, s^{−1/2}ds = 2ℓ_+^{1/2}(1−w²)^{−3/2}dw; s ↦ s/(s+ℓ_+) concave: the quotients in ρ do not decrease | correct |
| end | ℓ/(2cosh κ)+e^κθ_R+e^{−κ}θ_L, κ-optimisation costs C(θ_R+θ_L)² ≤ Cq² | correct |
| Lemma 18 | P(gap) ≥ log(1/\|w\|)/log(2/s), because arcosh(x)−log x increases; .27 ≤ x_0 ≤ .75; D_0/Y ≥ .58q'^{1/2}; 40/log 1280 = 5.6 > 3.45 | correct |
| Section 16, Step 1 | first gap ≥ ½ηf_R; Ξ ≥ ½ηf_R log(1+2/η) = 7.8ηf_R; f = 0 because κ_0 < t/4; ¼ < .39 | correct |
| Step 2, 3 | (S1) with J_D, \|J_D\| ≤ 1+𝒢+2D; D = 𝒢^{2/3} | correct |
| Step 4 | j < n; Lemma 18 with G_{j+1} ≥ 𝒢²; so all but 𝒢² of the gap length on that side lies at depth ≤ q_* | correct |
| Step 5 | \|B\|+q+f_L ≤ 1+½𝒢+𝒢²; orders: q_*² ~ 𝒢^{4/3}, 𝒢^{1/2}q_* ~ 𝒢^{7/6}, 𝒢^{3/4}q_*^{1/2} ~ 𝒢^{13/12} (up to logarithms), all o(𝒢); gain .05·14·½𝒢 = .35𝒢 against ¼𝒢 | correct |

**Order of the constants in Theorem 11:** c_0, C (Lemma 17) → η = e^{−15} → C_η → κ_0. The numbers of components do not occur: n, j are found by the sizes G_i, q_i only, Lemmas 14 and 15 sum over all gaps. For the points of T near the end points of B and outside B the crude bounds .331\|B\|+small and 2(3q)^{1/2} suffice.

*Own tests* (`check_lemma17.py`): 2500 random sets (up to 6+4 pieces, gaps 10^{−7} to .02): the left side of (14.1) minus ½(\|B\|+q)−.05ΣΞ was always negative (at most −.95 times q²+tq+σf), so (14.1) holds there with C = 0; Lemma 16(ii): largest quotient .12; Lemma 18: 1788 cases, d is at least 9 times the bound.

## 5. Section 17: Proposition 13, Lemmas 19 to 21, Theorem 12 (points 1, 3, 4)

| Step | What I checked | Result |
|---|---|---|
| Prop. 13(a), first use of (R) | hull Σ is **one** interval, so m = 1 and Q = Q(ε') does not see the components of Σ; b = \|hull Σ\| ≤ (1+κ/2)T, cost e^{ε'b} | correct |
| second use of (R) | now S* lies in Q(ε') intervals of length ≤ 2; so Σ* has a number of grid intervals bounded by a function of ε'; mesh cT with c as small as we like (enlarge L in the proof on the sheet: c = η/(2qΛL)) | correct; constants depend on ε only |
| Σ** | intervals of the grid that meet hull Σ cover hull Σ, so measure ≥ T can be reached; \|hull Σ**\| ≤ (1+κ/2+2c)\|Σ**\| | correct |
| compactness | only S* is localised (Lemma 4 of round 3); hull Σ** is bounded; finitely many pairs of coverings; \|Σ°\| ≥ 1, \|hull Σ°\| ≤ 1+κ/2+2c+ε''+2·mesh ≤ 1+κ | correct; order ε, ε', Q, c, number of components of Σ**, ε'', L, mesh |
| (b) | m = K, b = K\|Σ\|, then Theorem 5(ii) of round 3 | correct |
| Lemma 19 | Λ(χ−Eχ) = Λχ ≥ −C/R on G', zero off G'; (F1) for G' | correct |
| Lemma 20 | (13.2) and W_{l+1} = W_l'−e(l); −log(1−x) ≤ 2x for x ≤ ½; at the end W_j' ≤ p | correct, C = (½−π^{−1})(2e)^{1/2} |
| Lemma 21, windows | groups (σ_i/2,σ_i], i ≤ n_0, are disjoint and counted in f, since σ_i/2−q ≥ t/4: one has mass ≤ νf/20; 66 disjoint windows (.998r,r] fit into [.07,.08] (own count 66.7) | correct |
| near part | proof of Lemma 17 for B_+∪N, Cσf ≤ νf/10 | correct |
| middle part | the window of radius σ/4 about y ∈ M contains no point of B_+ or N∖W_1 (these end at σ/2+q); Lemma 19: probability ≤ Cf/σ, times sup U ≤ Cq^{1/2}; own value 1.43104/π = .45551; Lemma 20 needs the gaps ≥ c_ν only | correct |
| far part | \|y−(N∪M)∖W_2\| ≥ .002·.07−q ≥ 10^{−4}; max_Q u ≤ (1+Cq)½p*/a(·) from (9.7), (9.8), because sin θ ≥ a(r) and K_C = 1+O(p); distribution function ≤ λω(s); own value of ½[…]: .3924 (upper sum .4055) | correct (≤ .41) |
| sum | coefficients .46+.41/66 = .4662, .41+.41/66 = .4162, both < .467, .427 < ½ | correct |
| Theorem 12, sizes | f_S ≤ C_ηκ_1^{1/2} from d(S) ≥ c·min(r,1)p; this needs f_{ϱ_1}(p) ≥ ¼p for **all** p ∈ (0,1): χ ≤ K cot γ tan(Γ/2) → 0 for ϱ_1 → ∞ uniformly in p | correct, no computer |
| G_S ≤ 2κ_1, (17.2) | Lemma 18 and x/log(32x) ≥ 1/.29 for x ≥ 40; for r ≥ c XZ is small because p → 0 | correct |
| Step 1a | two cases \|P_R''\| ≥ ½f_R or \|N_R\| ≥ ½f_R; the first gap of N_R is the first gap after I_S | correct (.25+.04 < .37) |
| Step 1b, 2 | \|hull S\| may be large, so (17.3) with D = c_2η replaces (S3); c_2 absolute, chosen after C of Lemma 17 | correct |
| Step 5, T = Σ | extra terms 3c_2ηCf ≤ 12Cc_2𝒢 and C_η𝒢σ^{1/2} (as 1{dist ≤ σ}, so that ℓ stays monotone) | correct |
| Step 5, T = S | the part of N_R behind the n-th gap has mass ≥ ½q_n if \|P_R''\| < ½q_n, so all gaps j+1,…,n lie in front of components of N_R; gain ≥ .05·½·(log(1/2η)−1) = .33 | correct (.25+.004 < .32) |

**Uniformity (point 1).** The only places where a number of components could enter are Lemma 14 (iteration over the components), Lemma 15 (sum over the gaps), Lemma 17/21 (measure f, not numbers) and the choice of n, j. In all of them only total lengths and measures occur. *Order of the constants:* C, c_0 → η → c_2 → ν = η/1000 → n_0, σ_{n_0}, q_0(ν), C_ν → C_η → κ_1. No circular choice.

*Own tests* (`check_lemma21.py`): 3000 random sets with pieces at distances e^{−12} to e³: ½(\|B\|+q)−max_x(u_B+E_xũ) is at least 5.1 times .05(Ξ_R+Ξ_L), without error terms; if 95% of the mass is far, the gain is ≥ .25q (claim .02q).

## 6. Section 18: Lemma 22 and Corollary 14

| Step | What I checked | Result |
|---|---|---|
| Lemma 22, small d | ½−m(Σ_0) ≥ (q/π)h(x), h(x) ≥ min(x,1) > 0 (own check: minimum of h/min(x,1) is 1); λ_I ≤ (d/8D)^{1/2}, D = d^{1/3} | correct |
| d ≥ d_0, k > ¼+ε_1 | (1.3): ½−½q(1−1/(4k)) | correct |
| d ≥ d_0, k ≤ ¼+ε_1 | S enters Section 9 of constructor_A.md only through d, r(λ), l(λ); the negations of (A), (B), (N) change by O(c), uniformly on Π (ω(φ) ≥ q/6, n ≥ q/2); all final contradictions are strict inequalities between continuous functions on a compact set of (q,k) or (q,k,ξ); in (β) the quotient is monotone in d, so only its value at d_N matters | correct, **given** the Main Theorem with its ball-arithmetic certificates (audited elsewhere) |
| Corollary 14 | k ≤ κ_1/8: (1+κ_1/8)² ≤ 1+κ_1/2; k ≥ 1: uniform form of Theorem 1 with s = 1−q, Γ = 1; 1−q+q/(2k) ≤ 1−q_0/2; middle range: compactness, 1−2c < 1/(1+κ) | correct; the constant depends on q_0, ε only |

## 7. Theorem 15, integral form, Corollary 16 (point 5)

| Step | What I checked | Result |
|---|---|---|
| W_m | sum of (σ_l−σ_{l+1})u_{U_l}; U_m ⊂ U_{m+1}, so W_{m+1} is harmonic in D_{U_{m+1}} and has the boundary behaviour πσ_{m+1}t\|Im z\|+P[W_{m+1}] | correct |
| H(m+1) | at x ∉ U_{m+1} all F_j are ≤ e^{W_{m+1}+ε_{m+1}t}: for j ∈ E_{m+1} from α^{m+1}(x) = 0, for shorter ones from H | correct; this makes v_j and q vanish on ℝ∖U_{m+1}, hence subharmonic in ℂ, resp. in D |
| (a) | types σ_j−σ_{m+1} ≥ 0 for j ∈ E_m; the two largest give 2(s̄−σ_{m+1}) | correct |
| (b), short components in a gap | ζ/t is any point of the gap of E_m outside the interiors of the components; ALL parts left of ζ/t go to L. The short parts have \|e(−ζz)F_j\| ≤ exp P[log\|F_j\|] ≤ exp(W_{m+1}+ε_{m+1}t) in their half-plane, below the level ½(ε_m+ε_{m+1})t of q; so they cost nothing, wherever they lie (also if they fill the gap up to one point) | correct |
| mean value | upper and lower half-disc: ½K_r∗(β_++β_−), (d_−+d_++σ_{m+1})λt with d_−+d_+ = length of the gap ≥ g_m | correct |
| balance | (19.3), 1+(s̄−σ)/(g+σ) = (g+s̄)/(g+σ) | correct |
| H(m), equal lengths | if σ_m = … = σ_{m'} > σ_{m'+1}, only the level m' is treated, and H holds for all these components at once; terms with ambiguous g_m have the factor 0 | correct |
| end | (F3) for S_{2r}, W_2 ≤ πtΣ(σ_m−σ_{m+1})½\|U_m\| by (F1) | correct |
| (15.2) | further levels τ with the same E_m; terms (τ'−τ)(g_m+s̄)/(g_m+τ); the last step before σ_m gives H for the m-th component | correct |
| Corollary 16 | Abel summation Σ(m−1)(σ_m−σ_{m+1}) = σ_2+…+σ_N; uniform statement: g_{N'} ≥ s_{N'}(s_1+s_2)/2−o(1) from the term m = N' ≤ 1; short components removed by Theorem 1 of round 3; long gaps cut to L_1; Ψ is continuous also where the order of the lengths changes | correct |

## 8. Lemma 23, Theorem 17, Corollary 18 (point 6)

| Step | What I checked | Result |
|---|---|---|
| Lemma 23 | (R), localisation of S only (K becomes K+[−h,h], h = \|K\|ε'), finitely many S°, A(S°,·) ≤ \|S°\|A*(·); then ε' → 0: A*(K+[−h,h]) ↓ A*_+(K) | correct; the constant is the same for **all** measurable S, which is what 20.4 needs (U depends on F and t) |
| ghosts | Sections 3.1 to 3.3 of constructor_A.md use only spec F_i ⊂ tQ_i, distances ≥ g | correct |
| multiplier | φ has its spectrum in [−ηt/2,ηt/2], φ(0) = 1, ∫φ² = 1/(ηt); \|G(x_0)\|² ≤ \|spec\|·‖G‖² | correct |
| limits | t → ∞, then r → 0, then η → 0; A*_+(K+[−η,η]) ≤ A*(K+[−2η,2η]) → A*_+(K); finally the same for Σ+[−h,h] with g−2h, h → 0 | correct; no interchange of limits is hidden |
| examples of K, Corollary 18 | two components, hull (1+κ_1/2)\|K\|, Ψ(K) ≤ \|K\|: all three conditions are stable under K → K+[−h,h]; P clusters of equal measure: g ≥ s̄/(P−1) | correct |

## 9. Exact tests at finite t (own program `exact.py`, sinc kernel, 180 bits)

`exact.py` reproduces 1−λ_0 ~ 4(πc)^{1/2}e^{−2c} for two intervals and the symmetry δ(S,Σ) = δ(Σ,S).
- *Theorem 12:* 150 random pairs, Σ with 2 to 8 components, |hull Σ| = (1+κ)|Σ|, κ from .007 to .18, S with 1 to 6 components at arbitrary distances, |S||Σ| = 6, 9, 12: log(1/δ(S,Σ)) was always smaller than for two intervals with the same product, by at least 2.0.
- *Theorem 15:* 150 random pairs, N = 2 to 5 very different lengths, short components inside gaps of long ones: log(1/δ) ≤ .806 times the bound (15.1) and .812 times (15.2); the slope between t = 7 and t = 12 is ≤ .940 times (15.2).
- *Theorem 17:* 80 random unions of 2 or 3 pairs of intervals at distances ≥ s̄/(P−1): at most .38 times (17.5).
- *Tools (S1), (S2)* (`check_S1S2.py`, exact pointwise values sup|F(x)|, T = 10, B and J hulls of several components, 40 random pairs): log|F(x)| exceeds πT(u_B(x)+E_xℓ) by at most .64 and πT(|J|u_S(x)+b) by at most 1.12; this is O(1), as it must be (control: one interval gives −.9 at the centre for T = 6 and T = 10).

No violation of any statement.

## 10. The points that decide the validity (own derivation)

**10.1. Why the number of components does not matter.** Closing the first gap D² in the coordinate s^{1/2} moves G^+ by D. The part of the integral K that is lost is at most (2/π)DL, the mass that is lost is exactly 2DL, half of which is worth DL. So each step gains (1−2/π)DL, whatever the rest of P is; the steps are independent, and the total gain is a fixed fraction of the total lost mass. The lost mass at depth y is 1−Π(1−δ_l) ≥ .32·min(1,ρ(y)). For many tiny gaps in front of a long remaining part the rising sun lemma turns this into γ·log(1/η).

**10.2. The balance.** Let 𝒢 be the larger one of the two total lengths of tiny gaps, T its set. Up to o(𝒢), T loses ½·(½𝒢) by the gaps inside its base B (one side carries at least half of 𝒢, and by Lemma 18 almost all gaps of that side lie at depth q_* = o(𝒢^{1/2})), and it gains .05·14·½𝒢 = .35𝒢 from the gaps of the other half. The other set acts on T only through (S1) with D = 𝒢^{1/2}, that is by a factor 1+O(𝒢^{1/2}) on the outer mass q_* and by an additive term on a set of harmonic measure O(q_*^{1/2}): both are o(𝒢). The number 14 = log(1/η)−1 is free; so the constants .059, .05, .02 of the lemmas are not critical.

**10.3. Theorem 15.** On ℝ∖U_{m+1} all parts F_j are below the level W_{m+1}+ε_{m+1}t, so the truncated functions at level m are subharmonic in ℂ although W_{m+1} is not harmonic there. This is what makes the levels independent of each other.

## 11. Issues

**Fatal:** none. **To be fixed:** none. **Cosmetic** (complete texts):
- **E1 (Lemma 14).** Add: "The case g_1 = 0 is allowed (by approximation, or with D = 0 in Step 1); P^{(l)} always denotes a set of the same kind."
- **E2 (Step 2 of Lemma 14).** Add after "(φ is C^{1,1} near w_1)": "w_1 is the last point where h is attained; u_{G'} is real analytic and not constant near w_1, so it decreases strictly to the right of w_1, and φ = u_{G'} there."
- **E3 (Section 17, Step 5, T = Σ).** Write the admissible function: "ℓ = (1+3𝒢^{1/2})ũ+Λ·1{dist(·,B) ≤ t}+3c_2ηũ_t+C_η𝒢·1{dist(·,B) ≤ σ}, which is monotone on both sides of B."
- **E4 (Lemma 21, far part).** Add: "r = .0698 instead of .07 takes care of the difference between the distance s and the gap length ≥ s−q."
- **E5 (Theorem 12, Sizes).** Add the reason: "χ ≤ K cot γ·tan(Γ/2) → 0 for ϱ_1 → ∞, uniformly in p ∈ (0,1)."
- **E6 (Corollary 14 and the examples in Theorem 17).** Say in the statement that they use the Main Theorem, whose proof is computer-assisted.

## 12. The question of the sheet; novelty; not checked

(1) **Question.** κ* = π for all pairs is not proved in these two texts, and they say so. New classes with exponent π and an arbitrary measurable second set: Σ that fills almost all of its hull, with C(ε) independent of all numbers of components (Theorem 12, Proposition 13); a neighbourhood of every pair of intervals (Corollary 14); N components of different lengths with g_m ≥ s̄/(m−1) (Theorem 15, Corollary 16); clusters (Theorem 17). Open: comparable gaps of several scales in both sets at the same time.

(2) **Novelty.** A search of 30 December 2026 (Jaming 2007; Iosevich–Jaming–Mayeli, arXiv 2502.13786; Abreu–Speckbacher, arXiv 2607.19192: one set an interval) found no sharp exponent for unions of intervals. Lemma 14 (half-line lemma with a gain that sums over gaps) and the multi-level balance seem to be new.

(3) **Not checked:** the Main Theorem of constructor_A.md and its certificates (only used in Corollary 14 and in one example), Section 21 (numerical evidence, conjecture), Theorem 1 of round 3 line by line (I read its proof once; Lemma 4 and (R) were checked), the constructor's programs.
