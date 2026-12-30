Curated by Paata Ivanisvili

# Hostile audit of riesz-growth-integers/constructor_R.md (N055, Theorem R1)

Text: EX/targets/riesz-growth-integers/constructor_R.md, md5 697cb1d951c54cafed18528270e910a2; frozen copy EX/n055_R_audit_version.md. Used as proved: EX/targets/riesz-growth-all-radii/constructor_G.md (audited, VALID). Started Wednesday 30 December 2026, 01:32 PT. Rules: briefs/CHECK_BRIEF.md. No blind report was opened.

## Verdict

**Theorem R1 is VALID.** Three small corrections (two constants, two half-sentences) are written out below; they change neither a statement nor the logic. No fatal gap was found.

| Claim | Verdict |
|---|---|
| Exponents g_1, g_2, s_*(k), ranges, form of (P) | VALID (also checked numerically) |
| R1.1 estimates with an arbitrary centre, first potential bound (Section 3) | VALID |
| R1.2 Liouville theorem on R^k without pointwise hypothesis (Section 4) | VALID WITH FIXES (wording, issue 2) |
| R1.3 flat scales, every centre (Section 5) | VALID |
| R1.4 thinness by downward induction (Section 6) | VALID WITH FIXES (C_7 ≥ 2^{13}, issue 1a) |
| R1.5 end of the proof, both cases (Section 7) | VALID WITH FIXES (T^{−ε_0/3} for T^{−ε_0/2}, issue 1b) |
| Corollary | VALID; for 3 < s < 7 the condition (P) means d ≤ 11 |

## Steps checked

| Step | What I checked | Result |
|---|---|---|
| 1, exponents | 2g_1−s = (4k−3s)/(3+6s−4k); g_1 ≤ 2k/3 ⟺ 3s−2k ≤ 3s/2 ⟺ s ≤ 4k/3; g_2 > s/2 ⟺ 3s²−2ks−4k < 0 ⟺ s < s_*(k); s_*(4) = 4, s_*(5) = 4.73985, s_*(6) = 5.46410, s_*(7) = 6.17752; s_*(k) < k−1 ⟺ k²−8k+3 > 0 ⟺ k ≥ 8; lower ends 1+2k/3 = 11/3, 13/3, 5, 17/3 < 6 | correct |
| 3.1, arbitrary centre | [G, 4.1] for the translated measure mu(.+x): nice with the same constant and reflectionless; "0 in supp mu" is not used in [G, 4.1, 4.2(a), (b)]; if mu(B(x,2R)) = 0 then h_x(R) = 0. 4.2(b) gives θ(p,r)³r^{s−κ_0} ≤ Ch_x(2R), so the exponent A for every value of A. Only (c) needs the centre 0 | correct |
| 3.2 | ∫_{\|x−y\|<τ}\|x−y\|^{1−s}dν = (s−1)∫_0^τθ dr + τ^{1−s}ν(B(x,τ)) ≤ C∫_0^{2τ}θ dr; Cauchy–Schwarz with the weight r^{−κ_0−1}: factor (∫_0^{2τ}r^{κ_0+1}dr)^{1/2} = Cτ^{1+κ_0/2}; no atoms because h(ν) < ∞; valid for all τ > 0 (used later with τ = R) | correct |
| 3.3 | (3.3) for \|x\| ≤ T/4: terms 2^jρ ≤ T/2 give Mρ^{−s}; for the others max(T/2,\|x−y\|) ≥ c\|y\| for \|y\| ≥ T/8, so ≤ Cρ(a+MT^{−s−1}) | correct |
| 3.4 | layer cake; ρ ≥ t: Mρ^{−s}; ρ ≤ t: θ ≤ min(1,Cα(t/ρ)^A), threshold tα^{1/A}, A > 1 | correct |
| 3.5 | 4.2(c) at R = t, D(t) ≤ Cα; t → ∞ as t^{s+1} ≥ cT | correct |
| quoted results for s > 3 | [Ref], Section 6: needs 0 < κ_1 < 2, s+κ_1 < d, (P), (NI). With κ_1 = κ_0 < 2(k−s): s+κ_0 < 2k−s < k+1 ≤ d; s+κ/2 < k on [0,κ_0], so (NI). (P) in [Ref] is: s ≤ 3, or s ≥ d−3, or d ≤ 11 — the form used in R. [G, 5.2, 6.1–6.3, 7, 8.1, 8.2] read again for s > 3: they use only s > 1, k−1 < s < k, k+1 ≤ d; the places with A < 1 are those that R replaces | correct |
| 4 (i) | \|L_u\| ≤ C(p_{2u}∗\|.\|^{1−s})(x'−y) ≤ Cmin(\|x'−y\|^{1−s},u^{(1−s)/2}) (s−1 < k); near part ∫u^{1/2}θ(x',u^{1/2})dω ≤ Cu^{1/2+κ_0/4}·(h·ν)^{1/2}, middle part by (3.2), rest dominated | correct |
| 4 (ii), δ → 0 in [G, 7.4] | after symmetrization the smoothing acts on both variables: ∬p_δ(x−x')p_δ(y−y')J(x,y)dxdy, J = K(x−y)·(X(x)−X(y)); this is not literally L_u, but it has the same bound and the same limit; X depends on δ and converges uniformly with its derivatives | correct (issue 2) |
| 4 (ii), absolute convergence and (7.5) | ⟨V,X⟩ by (3.2); in (7.6) the integral over (δ,τ) is bounded by C∫ϖ(σ/τ)a_κ³dσ/σ for every δ; if this is infinite, (7.5) is trivial | correct |
| 4 (iii), V^χ | near part in L²(ω) by (3.2); far part Σ2^{−is}2^{i(s−a')} by (L1′); Fubini in 7.5(a) allowed; for \|x\| ≥ 4, V^χ = K∗ω; σ ≥ 1 needs only V^χ in L¹(ω) | correct |
| 4 (iii), L³ bounds | ∫(r^{−s}ω(B(y,r)))²dω ≤ Cr^{κ_0} from (L2) at ρ = 1, 16; ‖ω_σ‖_3 ≤ Cσ^{−ζ}; weak gradient: no term on the diagonal because r^{1−s}r^{k−1} → 0; far part of K⊗∇χ by (L1′), since a' > 0 | correct |
| 4 (iv) | V^χ_uω_u → V^χω weakly by (i) with J = K(z−y)(χ(y)−χ(z)); here y runs over all of supp ν: for \|y\| ≥ 4 one has \|L_u\| ≤ C\|x'−y\|^{−s}, integrable by (L1′) | correct (add this half-sentence, issue 2) |
| 4 (v) | ∇V^χ in L³ and V^χ in L¹_loc give L³_loc; n_1 in L³ with compact support and s < k give V[ω] in L³ | correct |
| 4 (vi) | ν^ρ = ρ^{a'−s}ν(ρ·): h(ν^ρ) = ρ^{3(a'−s)+2s+κ_0}h, so (L2) keeps its constant; 7.9 uses only masses of B(0,2^iR_0) | correct |
| 4, other uses of (L1) in [G, 7] | searched line by line: 7.1–7.3 concern smooth densities; 7.5(d), 7.6, 7.7 use only 7.5(a)–(c) and g; κ_0^* depends on k, s, κ_* only | no further place found |
| 5, choice of r_j | D_x(ρ)ρ^{a'} is bounded on the interval; D_x(r_j) ≤ Cα(t/r_j)^s and 2D_x(r_j)r_j^{a'} ≥ T^{ε_4}αt^{a'} give (t/r_j)^{s−a'} ≥ cT^{ε_4} → ∞ | correct, every centre \|x\| ≤ 2r ≤ T/32 |
| 5, (5.2) | scaling h(ν_j) = r_j^{κ_0−s}D_x(r_j)^{−3}h_x; first bound from θ ≤ D, second from (3.1), third from (4.1) of [G]; all for 1 ≤ ρ ≤ J_j | correct |
| 5, limit on a k-plane | the plane passes within w_j/r_j → 0 of the centre because x_j ∈ supp mu; mass ≥ c in a fixed ball as in [G, 8.1]; h is lower semicontinuous (integral of max(\|x−y\|,\|x−z\|)^{−2s−κ_0}) | correct |
| 5, (L3) with a constant q | near part ≤ Cτ^{1+κ_0/2} uniformly in j by (3.2) for χ_{ρ_2}ν_j; far part Σ2^{−is}2^{i(s−a')}; q_j^n bounded; j → ∞ for all n outside a countable set, then n → ∞ | correct |
| 5, (5.3) | terms with 4^iR > J_j: 4^{−λi}(4^iR/J_j)^{s+3}J_j^{s}, sum ~ (J_j/R)^{−λ}J_j^s → 0 for λ > s+3; the sums are dominated uniformly in j | correct |
| 5, q = 0 | choice of R with ν(B(0,ΛR)) ≤ 2Λ^{s+1}ν(B(0,R)); then h(χ_{8R}ν) ≤ CR^{−2a'−κ_0}ν(B(0,R)); near pairs R^{−1}·R^{1+κ_0/2}(h·ν)^{1/2} = CR^{−a'}ν(B(0,R)); far pairs CR^{−a'}ν(B(0,R)) | correct; this replaces the pointwise bound of [G] completely |
| 6.1(a) | exponents: ε_7 ≤ ε_6/(2s) gives T^{−ε_6+ε_7} ≤ T^{−ε_7}; Mρ_i^{−s} ≤ ar(t/r)^{s+1}T^{sε_7}, sε_7 ≤ ε_2/2; the points of supp f have \|x\| ≤ 2ρ_i ≤ 4r, so (H_r) applies | correct |
| 6.1(b) | [G, 6.2] with (H_r): x ∈ B(p,ϱ_i), \|x\| ≤ 2r+ϱ ≤ 4r; part (ii) with the trivial bound CMϱ^{−s} for charges at distance ≥ ϱ/4; the lemma on small mass in a strong field uses only θ ≤ 1 | correct |
| 6.1(c) | [G, (6.2)] derived again: 2^{−41} = θ_0²/8 with θ_0 = 2^{−19}; pairs in B(0,2r)² ≥ −CY(2r)²r^{−2}∫f p dmu, supp f ⊂ {\|x\| < r}; (ii) needs t^{s−1}T_1^{−s} ≤ T^{−1}, true because sε_1 = (s−1)ε_0/2 | correct |
| 6.2 (1) | p ≤ Ctα^{1/A} = Cλ_0a·tT ≤ CT^{−3ε_S/4}ar² for r ≥ r_# | correct |
| 6.2 (2) | supp mu ∩ B(x,t) ⊂ supp mu ∩ B(0,5r), 5r ≤ T_1; w_r ≤ CT^{ε_1−ε_S/4}t; Proposition 5.1 with the radius 2r in place of r; three parts of p: Mρ^{−s}, (5.1), and w_+D_x(w_+)^{1/A}; w_rα^{1/A} = CT^{ε_1}λ_0ar² | correct |
| 6.2 (3) | (H_r) uses Y on [4r,T_1], (6.1) uses Y on [2r,T_1] and gives Y at 2^{−8}r; factor 2^{16−19+2} = 1/2; the additive term 2^{16}C/T is absorbed because T^{−1} ≪ T^{ε_1−1}; so C_7 does not grow in the ~log T steps | correct; no circularity; but C_7 ≥ 2^{13} is needed at the start (issue 1) |
| 7, order of constants | g → κ_0 → ε_S → ε_0 → ε_1, ε_2, ε_6 → a', ε_4, ε_5 → T | consistent |
| 7.1 | α^{1−1/A} < T^{ε_S−1}t; with α ≥ ct^{−A}: exponents A+A/(A−1) = A²/(A−1); t ≥ cT^{(1−ε_S)/A}; s−A > 0; (s−A)/A → 2k/(3s−2k) | correct, also for s = 1+2k/3, where A ↓ 1 |
| 7.2 | (7.1) for h_1 = max(h_+,R_mu); h_+ ≤ R_mu: right side CT^{3(ε_4+a'−ε_0)}; h_+ > R_mu: E'(τ) = −3s−3a'+2(s−κ_0) = −s−3a'−2κ_0 < 0; value at τ = (g'+1)/(s+1) computed again: gives the fraction of [G, 8.2] | correct; the intermediate bound w ≤ T^{−ε_0/2}t is false for s > 3 (issue 1) |
| Corollary | [11/3,4) and [G] (3,11/3); for 3 < s < 7 the condition (P) is simply d ≤ 11, because s ≥ d−3 gives d < 10 | correct |

## Points that decide the validity, with my own derivation

**1. The potential for A ≥ 1 (Section 6).** Write α = at and p(x) = ∫_{|x−y|<T/8}|x−y|^{1−s}dμ ≤ C∫_0^{T/4}θ(x,ρ)dρ. For x in supp μ, |x| ≤ 4r, t_+ ≤ r < r_#, three ranges: (a) ρ ≥ t: ∫_t^∞Mρ^{−s}dρ = CMt^{1−s} = Ctα = Cat² ≤ CT^{−2ε_2}ar². (b) w_+ ≤ ρ ≤ t: the cluster near x lies within w_r = CT^{ε_1−1}r² of a k-plane, by the thinness on [4r,T_1]; Proposition 5.1 gives ≤ CT^{ε_4}tα. (c) ρ ≤ w_+: the cubic estimate from the scale w_+: θ(x,ρ) ≤ min(1,CD(w_+/ρ)^A), D = D_x(w_+) ≤ T^{ε_4+a'}α, integral ≤ Cw_+D^{1/A} because A > 1. With α^{1/A} = λ_0aT this is ≤ T^{ε_5+ε_4+a'}·CT^{ε_1−1}r²·λ_0aT = CT^{ε_1+ε_4+ε_5+a'}λ_0·ar². So exactly λ_0 ≤ T^{−ε_S} is needed, and the loss is arbitrarily small. The thinness at 2^{−8}r uses (H_r) and Y on [2r,T_1] only; so the induction runs downwards without a circle, and its constant is not enlarged because the contraction factor is 1/2 and the additive term is C/T, not CT^{ε_1−1}.

**2. The Liouville theorem without pointwise bounds (Section 4).** The only information at small scales is h(χ_ρν) < ∞ with κ_0 > 0. It gives ∬_{|x−y|<τ}|x−y|^{1−s}dνdν ≤ Cτ^{1+κ_0/2}, and this is all that is needed to pass to the limit in the three places where [G] used "A < 1": the kernels that occur there are bounded by |x−y|^{1−s}, and mollification with p_u at most replaces this by Cmin(|x−y|^{1−s},u^{(1−s)/2}). On |x−y| < u^{1/2} the mass is estimated by ∫u^{1/2}θ(x,u^{1/2})dν ≤ C(u^{1+κ_0/2}h·ν)^{1/2} → 0. The rest of [G, Section 7] works with ‖ω_σ‖_3, g(σ), ‖∇V^χ‖_3, for which (L2) is enough, and with masses of large balls, for which (L1′) is enough. The number κ_0^* does not depend on A.

**3. The weak far field (7.1).** λ_0 > T^{−ε_S} means α^{1/A} > T^{−ε_S}aT = T^{1−ε_S}α/t, so α < (T^{ε_S−1}t)^{A/(A−1)}. The lower bound α ≥ ct^{−A} (cubic estimate at the scale t) gives T^{(1−ε_S)A/(A−1)} ≤ Ct^{A²/(A−1)}, so t ≥ cT^{(1−ε_S)/A} and M = αt^s ≥ ct^{s−A} ≥ cT^{(1−ε_S)(s−A)/A}. With A → s−2k/3 the exponent tends to 2k/(3s−2k) = g_2. For s = 11/3, k = 4: g_1 = 19/9, g_2 = 8/3, s/2 = 11/6. For s ↑ 4: g_1 → 24/11, g_2 → 2 = s/2. So the restriction s < s_*(k) comes only from here.

## Issues

No fatal gap. Three small corrections; none changes a statement or the logic.

**1. (to be fixed, constants)** (a) Section 6, Proposition 6.2, step (3): "Let C_7 ≥ 2^{12}" must read "Let C_7 ≥ 2^{13}", because 2/ρ ≤ 2·2^{12}/T_1 = 2^{13}T^{ε_1−1} for ρ ≥ 2^{−12}T_1. (The condition "larger than twice the constant C in (6.1)" is not needed: 2^{16}C/T ≤ C_7T^{ε_1−1}/2 for large T.) (b) Section 7.2: "w = CT^{ε_1+2ε_2−1}t² ≤ T^{−ε_0/2}t" is true only for s ≤ 3, since ε_1 = ε_0(s−1)/(2s) is larger than ε_0/3 for s > 3. Replace by: "w ≤ T^{−ε_0/3}t for large T, because ε_1+2ε_2 < ε_0(1/2+1/6) = 2ε_0/3; also h_+ ≤ T^{−ε_0/4}t, because ε_1+3ε_2 < 3ε_0/4, and T^{ε_5}w ≤ h_+ if ε_5 < ε_2." With a', ε_4, ε_5 much smaller than ε_0, as in the choice of the parameters, nothing else changes.

**2. (to be fixed, wording of Section 4)** Add to (i): "The same holds, with the same proof, for ∬p_u(x−x')p_u(y−y')J(x,y)dxdy in place of L_u, and if J depends on u and converges uniformly on compact sets off the diagonal under the same bound; this form is used in (ii)." Add to (iv): "The points y with |y| ≥ 4 are not covered by ν_1 = χ_4ν; for them |L_u(x',y)| ≤ C|x'−y|^{−s} (|x'| ≤ 2, u ≤ 1), which is integrable by (L1′), and dominated convergence applies."

**3. (cosmetic)** Section 5, (L3): "n outside a countable set" (so that ν does not charge the sphere |x| = n) should be repeated from [G, 8.1]. Corollary: for 3 < s < 7 the condition (P) is just d ≤ 11.

## Does it answer the question of the sheet; what is open

Question 10.4 of Jaye and Nazarov asks for μ(B(0,R)) ≥ R^{s/2+ε} for all large R. R1 gives this with every ε < min(g_1,g_2)−s/2, for all large R and not only along a sequence, for non-integer s in [11/3,4), [13/3,4.7398), (5,5.4641), (6,6.1775) and d ≤ 11. Together with [G] and the sheet: yes for all non-integer s in (1,3) and every d > s+1, and for all s in (3,4), (4,4.7398), (5,5.4641), (6,6.1775) if d ≤ 11. Still open: all integer s; non-integer s in [4.7398,5), [5.4641,6), [6.1775,7) and s > 7 if d ≤ 11; all non-integer s > 3 if d ≥ 12; the wish ε = s/2. Near the upper ends of the ranges the gain ε tends to 0. For most of these s it is not known whether there is any nonzero measure of this kind (problem N052), so the statement may be empty.

## Novelty and credit

One search found no result on Question 10.4 outside this project; a preprint of September 2026 (arXiv:2609.32179) assumes a lower growth bound for integer dimension and does not prove one. The ingredients (cubic identity with positivity, inner cluster and far field, Liouville theorem) are those of [Ref] and [G]. New here: the use of the finite cubic quantity h instead of pointwise bounds at small scales, the version of the flat-scale proposition for every centre, and the downward induction in which thinness at the height 4r gives the potential bound at the height r.

Finished: 30 December 2026, 01:40 PT.
