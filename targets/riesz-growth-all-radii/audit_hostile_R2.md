Curated by Paata Ivanisvili

# N055 (Question 10.4 of Jaye–Nazarov): hostile audit of the text R2 (Theorems Q, T, R2)

**Verdict: Theorem Q VALID, Theorem T VALID, Theorem R2 VALID WITH FIXES** (one sentence for 1 < s ≤ 4/3, and one credit). The answer YES to Question 10.4 for all non-integer s ∈ (1,d−1) with s ≤ 3, or s ≥ d−3, or d ≤ 11 is proved. No fatal gap. Audited text: n055_R2_audit_version.md, md5 264b6e9ddf6c841eccaff883733eb34e.
Started: Wednesday, 30 December 2026, 2:17 AM PT. Finished: 2:40 AM PT. No file blind_reconstruction_* and no n055_R2_blind_* file was read.

## 1. Verdict per claim

| Claim | Verdict |
|---|---|
| Lemma 2.1 (multipliers), Lemma 2.2 (lower bound of the form) | VALID; a credit is missing (issue 2) |
| **Theorem Q** (quadratic estimate around one centre), under (C), s integer or not | **VALID** |
| Proposition 4.1 (potential, vector q), Proposition 5.1 (thinness), **Theorem T**, under (C), all s | **VALID** |
| **Theorem R2**, under (P), s not an integer | **VALID WITH FIXES**: one sentence for 1 < s ≤ 4/3 (issue 1) |
| **Answer to Question 10.4: YES** for all non-integer s ∈ (1,d−1) if s ≤ 3, or s ≥ d−3, or d ≤ 11 | **VALID**, not touched by the fixes |

No fatal gap. The parts of [G] and [R1] on which R2 rests I derived again as well; the exact scope is at the end of Section 8.

## 2. Table: step, what I checked, result

| Step | What I checked | Result |
|---|---|---|
| 2.1, formula | S_l from the four Gamma factors; the monotone comparison with an integer J ≥ m_1; every numerical bound (sums 1.4408 < π/2; 3.1176 < π; 1.1057 < π/2) | correct |
| 2.1, b_0 | b_0(0); decay exponent −2N; lower bound S_0 ≥ arctan(M/η) (needs N > 1, that is s < d−1) | correct |
| 2.2(a) | Riesz composition formula with order d+1−s; Mellin inversion; poles in 0 < Re z < s: only z = s−1 (l = 0), cancelled; next pole z = s (l = 1); sign | correct; also confirmed by direct quadrature (Section 5) |
| 2.2(b)–(d) | (Φ∗g)² against b_0; mollification with the majorant C\|x−y\|^{1−s}; annuli to balls (needs s > 1) | correct |
| (3.1), (3.2) | every centre, every radius, x_0 not in supp μ allowed; both signs of 2−s | correct |
| §3, cut-off | algebra; E(i)–(v); each of (iii)–(v) is O(δ²log) or O(δ^s log); I < ∞ before absorption | correct, C = C(d,s), independent of δ |
| §4, a > 0 | compact support gives F = 0, Q = 0 and I → 0 | correct |
| (4.2), (4.5) | inclusions for \|x\| ≤ T/4; Cauchy–Schwarz costs (log T)^{1/2} only | correct |
| 4.1 (3) | Q_{x,R} = q+F(x)+field of the charges in B(0,T/8)∖B(x,4R); it needs x ∈ supp μ and F_{x,R}(x) = 0 | correct |
| 4.1 (4)–(6) | exponents e/4, e/2, e/3; 2ρ_i ≤ r; at² ≤ T^{−4e}ar²; iteration up to 2^Jr ≤ T/200; (4.4) | correct |
| 5.1 | [G, 6.1, 6.2, 6.3 and Lemma 6.1] line by line for all s; (5.2) of [G] is not needed: the field of the other charges is ≤ CMϱ^{−s} | correct; the constants do not grow in the iteration |
| 6 (1) | g_1 ≤ 2k/3 ⟺ s ≤ 4k/3, if s > 2k/3 | correct |
| 6 (2), (3) | w ≤ T^{−ε_0/3+o(1)}t; h_+ ≥ T^{ε_5}w; both cases of h_1; monotonicity in τ; value at τ = (g′+1)/(s+1) | correct |
| [G, 4.1, 4.2], used in (6.1), (6.2) | three steps for an arbitrary centre: bracket with S_ϱ, S_R; first index j without mass growth, m_i ≤ Q^{−(j−i)}m_j; summation with 4^{−λi}, λ ≥ s; (a) with λ = s+4 | correct for all non-integer s with (P) |
| [G, 7.2–7.9] in the form [R1, 4.1] | I_x = c_6κ′(−Δ)^{κ′/2}q; exponents m_1+m_2+m_3 = 1; absorption; end point 2β = s+1−k; subharmonicity; every place where (L1) at small scales or A < 1 was used (4.4) | correct for every A > 0 |
| [R1, 5.1] | see 4.3 | correct for every A > 0 |
| (P), (NI) in [Ref] | conditions of Theorems 2 and 4 and of Section 6 there with κ_1 = κ_0 < 2(k−s): s+κ_0 < k+1 ≤ d, s+κ/2 < k | satisfied for all non-integer s |

## 3. Issues

**1. To be fixed (range of Theorem R2, Section 6, second sentence).** For 1 < s < 4/3 we have g_1(s) > s (for example g_1(1.2) = 1.6), so the growth statement cannot be proved there by estimates; it is true only because there is no such μ. The text quotes the sheet for the answer YES, but not for this exponent. Replace the sentence "For 1 < s < 3/2 … s ≥ 3/2." by:

"For 1 < s ≤ 4/3 there is no nonzero nice reflectionless measure ([Ref, Theorems 1 and 5(a)]; Theorem I on the sheet N052), so there is nothing to prove. Let s > 4/3. Then s > 2k/3: for k = 2 this is the assumption, and for k ≥ 3 we have s > k−1 ≥ 2k/3. So s−κ_0 > 3s−2k > 0 for all κ_0 < 2(k−s), and s/2 < g_1(s) ≤ min(s,2k/3)."

In the statement of Theorem R2 add "(for s ≤ 4/3 there is no such μ)".

**2. To be fixed (credit, Section 2).** Add after Lemma 2.1: "For s ≤ 5 and for s ≥ d−3 the positivity of all multipliers is a theorem of S. Eilertsen, On weighted fractional integral inequalities, J. Funct. Anal. 185 (2001), 342–366 (there n = d, λ = (d+1−s)/2); the diagonalization by spherical harmonics and by the Fourier transform in log|x| is also his method. See paper/reflectionless-growth, Section 14, for fields |x|^{−κ}x with κ < s−1."

**3. Optional improvement.** In (C), "d ≤ 15" can be replaced by "d ≤ 19", with a proof: S_l = Θ(l/2;M,N;η) in the notation of paper/reflectionless-growth, Section 14, and M+N = d/2 ≤ 19/2. The proof of case (c) of the lemma on the phase there works for x = l/2 ≥ 0 and gives S_l ≤ arctan(η/x)+Ψ(x,η) < π/2+π/2. For d = 20, s = 11 positivity fails (numerically max S_0 = π+0.003), so 19 is the best bound of this form. This extends Theorems Q and T, not R2.

**4. Cosmetic.** In Proposition 4.1(4) the letter e is both the exponent and the unit vector. In [G, Lemma 6.1] the induction should start with m_l ≤ δ_0 2^{−2sl} for l ≥ 0 (a factor 2^{2s} in c_1).

## 4. The points that decide the validity, own derivations

**4.1 Positivity.** Let T(x) = Im ψ(x+iη) = Σ_n η/((x+n)²+η²), decreasing in x. The argument of G_l(s−1+iξ) is S_l = ∫_0^{m_2}[T(a+u)−T(a+m_1+u)]du, a = l/2, {m_1,m_2} = {M,N}. Replace m_1 by an integer J ≥ m_1; the sum telescopes:
S_l ≤ Σ_{n<J}[arctan((a+n+m_2)/η)−arctan((a+n)/η)] ≤ Σ_{n<J}arctan(m_2η/(η²+n(n+m_2))).
The term n = 0 is < π/2. For J = 2 the term n = 1 is < π/2, too: this is s ≤ 5 or s ≥ d−3. For d ≤ 15 the maximum over η of the n-th term is arctan(m_2/(2√(n(n+m_2)))), and the sums are those of the text. So 0 < S_l < π and b_l = ξ|G_l|sin S_l > 0. At ξ = 0 only l = 0 survives, b_0(0) = 2Γ(M)/(Γ(N)Γ(M+N)) > 0. This is what makes Lemma 2.2 possible at the end point κ = s−1: the lower bound sees only the image of |x|^{1−s}ν under log|x|. The form is not bounded below by the energy ∬(|x||y|)^{(1−s)/2}|x−y|^{1−s}dνdν, because b_l(0) = 0 for l ≥ 1; Theorem Q does not need this.

**4.2 Why A ≥ 1 does not matter for the thinness.** In [G] the potential p(x) ≤ C∫θ(x,ρ)dρ came from θ(x,ρ) ≤ CD(R/ρ)^A, which is integrable at 0 only for A < 1. Theorem Q bounds I = ∫_0^R(θρ)²dρ/ρ, and ∫_δ^Rθdρ ≤ (log(R/δ))^{1/2}I^{1/2}. The range ρ < δ = T^{−s−1} costs δ, by θ ≤ 1. So no pointwise bound at small scales is used.
*Closing the estimate.* Let R = T^{−e}r, t ≤ R, |x| ≤ 2r, x ∈ supp μ. The three terms of Theorem Q are
(D_xR)² ≤ C(at²+aR²)² ≤ CT^{−4e}(ar²)²; R^{1−s}∫p_Rdμ ≤ MR^{1−s}p̄(2r) ≤ at²p̄(2r) ≤ T^{−4e}ar²p̄(2r); |Q_{x,R}|R ≤ |q|R+CaRr+MR^{1−s}.
The momentum identity at a scale ρ_i ∈ [T^{−e/4}r,r/2] without mass growth gives |q| ≤ CT^{e/4}(T^{e/4}p̄(r)/r+ar), so |q|R ≤ CT^{−e/2}(p̄(r)+ar²). Every term has a factor T^{−e/2} against p̄(2r)+ar². Hence p̄(r) ≤ T^{−e/3}(p̄(2r)+ar²). The iteration ends at p̄ ≤ CT with the factor T^{−s−3}, and T^{−s−2} ≤ CT^{−3}ar², because ar² ≥ at² = Mt^{1−s} ≥ cT^{1−s}. There is no circle: p̄(r) is estimated by p̄ at larger radii only. The gain comes from R ≪ r alone, so it is the same for all s and for all A.

**4.3 Flat scales; the maximum at an end of the range.** Let D = D_x, E(ρ) = D(ρ)ρ^{a′} on [w_*,t], w_* = T^{ε_5}w, and suppose E(ρ_*) > T^{ε_4}(at)t^{a′} for some ρ_*. Choose r_j with E ≤ 2E(r_j) on [w_*,t].
- *Largest scale.* D(r_j) ≤ CMr_j^{−s} = C(at)(t/r_j)^s. So (t/r_j)^{s−a′} ≥ cT^{ε_4}, and t/r_j → ∞. The maximum is never near t.
- *Smallest scale.* r_j = w_* is allowed. The support in B(x,t) is then within w/r_j = T^{−ε_5} → 0 of a plane, in units of r_j. Below r_j nothing is known pointwise, and nothing is used: the limit ν satisfies ν(B(0,ρ)) ≤ Cρ^{s−a′} and h(χ_ρν) ≤ Cρ^{s−κ_0−3a′} for ρ ≥ 1 only. Both come from scales ≥ r_j; the second one is the cubic estimate h_x(R) ≤ CD_x(R)³R^{s−κ_0} at R = ρr_j.
- *No loss of mass.* Σ_{i≥i_0}2^{−i}θ(x,2^ir_j) = 2^{−i_0}D(2^{i_0}r_j) ≤ 2^{1−i_0(1+a′)}D(r_j) ≤ ½D(r_j), so a fixed ball keeps mass ≥ c.
- *Constant vector q = 0.* Choose R with ν(B(0,ΛR)) ≤ 2Λ^{s+1}ν(B(0,R)) for Λ ≥ 1. The cubic estimate for ν gives h(χ_{8R}ν) ≤ CR^{−2a′−κ_0}ν(B(0,R)). The pairs |x−y| < R contribute ≤ R^{−1}·CR^{1+κ_0/2}h^{1/2}ν(B(0,4R))^{1/2} ≤ CR^{−a′}ν(B(0,R)), the others the same. So |q| ≤ CR^{−a′} → 0.

**4.4 The Liouville theorem for A ≥ 1.** All that is known at small scales is h(ω) = ∬θ_ω(x,r)²r^{−κ_0}(dr/r)dω < ∞ for ω = χν. By the Cauchy–Schwarz inequality
∫_{|x−y|<τ}|x−y|^{1−s}dω(y) ≤ C∫_0^{2τ}θ_ω(x,r)dr ≤ Cτ^{1+κ_0/2}(∫_0^∞θ_ω²r^{−κ_0}dr/r)^{1/2} ∈ L²(ω).
So |x−y|^{1−s} ∈ L¹(ω⊗ω). Every kernel J in [G, Section 7] to which "A < 1" was applied has |J| ≤ C|x−y|^{1−s}, and for its heat mollification |J_u| ≤ C p_{2u}∗|·|^{1−s} ≤ C′|x−y|^{1−s} (as 0 < s−1 < k). So dominated convergence with one integrable majorant gives the limits u → 0 in 7.4 and 7.5(c), which are used again in 7.7 and 7.8. (Points y far away: |J| ≤ C|x−y|^{−s}, integrable by the growth of ν.) The rest uses ‖ω_σ‖_3 ≤ Cσ^{−ζ}, 3ζ = k−s−κ_0/2, and ∇V^χ ∈ L³; both follow from h < ∞ and s < k: |∇V^χ| ≤ C+C∫|x−y|^{−s}dν ≤ C+C∫_0^Cσ^{(k−s)/2}(χ_{16}ν)_σdσ/σ. The numbers κ_*, κ_0^* depend on k and s only. So A plays no role. Proposition 7.1 of [G] is used in the form [R1, 4.1], as the text says, not in its original form.

**4.5 Range of (d,s).** *s slightly above an integer n ≥ 2:* k = n+1, k_*−s is close to 1, κ_0 close to 2(k−s) < 2, 3s−2k → n−2 ≥ 0, and g_1 → (n²+2)/(2n−1), for example 2, 11/5, 18/7 for n = 2, 3, 4; nothing degenerates (for n = 2, g_1 → s). *s slightly below k:* c_s = (k−s)/(k+1) and 2(k−s) tend to 0, the constants blow up, but s is fixed; g_1 → k(k+2)/(2k+3) > k/2. *k = d−1:* k_*+1 = d eigenvalues, allowed. *Gain:* g_1−s/2 = (4k−3s)/(2(3+6s−4k)) ≥ k/(2(2k+3)) ≥ 1/7. *Dimension:* (P) enters only through the cubic estimate [Ref, Theorem 4]; in the plane problem positivity is used in ℝ^{k+1}, where s+κ ≥ (k+1)−3 holds always.

## 5. Numerical test of the multipliers

Own programs in EX/code_n055_R2_hostile (with outputs). They support the reading, no step of the audit rests on them.

1. **multipliers.py.** S_l(η) for l < 12, η from 10^{−4} to 10^4, s in steps of 0.05. Largest value of S_l−π over s, l, η:

| d | 5 | 8 | 11 | 13 | 15 | 17 | 19 | 20 | 21 |
|---|---|---|---|---|---|---|---|---|---|
| max S_l−π | −1.571 | −1.517 | −1.182 | −0.927 | −0.666 | −0.400 | −0.132 | +0.003 | +0.138 |
| at s | – | 5.0 | 6.5 | 7.5 | 8.5 | 9.5 | 10.5 | 11.0 | 11.5 |

   The maximum is always at l = 0. *Border of (C):* s = 5 and s = d−3 give −1.044 (d = 16), −0.926 (20), −0.573 (50), −0.403 (100), −0.200 (400): positive in all dimensions, as proved. *Outside (C):* positivity fails for 10.65 ≤ s ≤ 11.35 (d = 20), 7.10 ≤ s ≤ 24.90 (d = 30), 6.25 ≤ s ≤ 45.75 (d = 50). So the remark after Lemma 2.1 is right. b_0(0) and b_0(ξ)ξ^{d+1−s} → 2^{2N}·2MN confirmed for four pairs.
2. **form_direct.py.** Formula (2.2) against direct quadrature of −(s−1)^{−1}∫|x|^{1−s}(x·∇w)f dx for f = φ(|x|)Y_l, l = 0, 1, 3, (d,s) = (3,1.5), (4,2.5), (5,3.5), (7,3), (8,6.5): ratio 1.00000 in all 15 cases. This confirms the sign, the constant and the shift of the line to Re z = s−1.
3. **extension_d19.py.** The bounds in the proof of Lemma 2.1, and max Ψ = 1.505 < π/2 for issue 3.
4. *Exponents.* On a grid s/2 < g_1(s) ≤ min(s,2k/3) for 4/3 < s < 11, min(g_1−s/2) = 1/7.

*Tests on examples.* (a) s = n integer, μ = c𝓗^n on an n-plane, x on it: I = c′R²/2 and (D_xR)² ≥ c′R²; Theorem Q is consistent. Here t is comparable to T, so Theorem T says nothing, as it must. (b) s = 2: the kernel of B is (|x|+|y|)(1−cos γ)|x−y|^{−3}, which is 0 for two points on one ray. No contradiction to Lemma 2.2: a measure on a ray has infinite energy ∬|x−y|^{−1}dνdν, and for a tube of radius δ around a ray 1−cos γ ~ δ² and ∫|x−y|^{−3} ~ δ^{−2} compensate each other.

## 6. Order of the constants

- *Theorem Q:* c(d,s) in 2.1 and 2.2, then C(d,s); δ → 0 last.
- *Theorem T:* ε_0; ε_1 = ε_0(s−1)/(2s); ε_2 ≤ ε_0/12; ε = ε_2/4, e = ε/2, J; η from a finite set that depends on d, s; η′, then I and Λ_0 in [G, 6.2]; then T ≥ T_0(μ,ε_0,ε_2).
- *Theorem R2:* g; κ_0 ∈ [κ_0^*(k,s),2(k−s)) with (2s+κ_0)/3 > g and the last fraction (a′ = 0) > g; ε_0 with (1−ε_0)(2s+κ_0)/3 > g; ε_1, ε_2 = ε_0/12; ε_5 < ε_2 and a′, ε_4 ≪ ε_0; then T. Consistent.

## 7. Answer to the question of the source; what is open

Question 10.4 asks: if μ ≠ 0 is a Λ-nice reflectionless measure for the s-Riesz transform, s ∈ (1,d−1), is there ε > 0 with μ(B(0,R)) ≥ R^{s/2+ε} for all sufficiently large R? Theorem R2 gives this, with every ε < g_1(s)−s/2, so with an ε that depends on s only (for example ε = 1/8), for all large R and not only for a sequence. *The answer is yes for all non-integer s ∈ (1,3) in every dimension d > s+1, for all non-integer s ∈ (d−3,d−1), and for all non-integer s ∈ (1,d−1) if d ≤ 11.* If there is no nonzero measure of this kind for a given s (problem N052), the statement is empty.

Open: all integers s (the text does not claim them; Theorem T holds for them, but (6.1) needs κ_0 > 0); non-integer s ∈ (3,d−3) if d ≥ 12; the strong form ε = s/2.

## 8. Novelty and credit

One search on 30 December 2026: no result on Question 10.4 outside this project. The preprint arXiv:2609.32179 (September 2026) assumes a lower growth bound for integer dimension and does not prove one. New, as far as I can tell: Theorem Q, the potential bound without a pointwise density estimate, and Theorem R2. Not new: the positivity at the end point κ = s−1 for s ≤ 5 and s ≥ d−3 (Eilertsen 2001, issue 2; I know his theorem from the quotation in paper/reflectionless-growth and did not open the article). The cluster and far field, the thinness and the Liouville theorem are from [G]; the version for A ≥ 1 is from [R1]; the cubic estimate is from [Ref].

*Scope of this audit.* Derived again line by line: the whole text R2; [G, 4.1, 4.2] (for every centre), [G, 5.2, 6.1–6.3], [G, 7.2–7.9] in the form [R1, 4.1], and [R1, 3.1, 3.2, 5.1]. Read without a new derivation, no gap seen: Lemma 7.2 of [G] (compactness; I followed the argument) and [Ref, Sections 4 to 6]. Not opened: the facts (F1)–(F3) on S_δ, which [Ref] quotes from Jaye–Nazarov.

## Log
- 2:17 AM PT skeleton saved, md5 of the frozen text checked
- 2:17 AM PT read: rules, frozen text R2 (all), [G] (all)
- 2:23 AM PT Section 2 derived: Riesz composition formula with alpha = d+1-s, Mellin inversion, shift to Re z = s-1 (pole of G_0 cancelled, next pole z = s), (2.2), arg G_l = S_l, bound S_l < pi in the three cases of (C) (sums 1.441 < pi/2; 3.118 < pi; 1.106 < pi/2), b_0(0), asymptotics, 2.2(b)-(d): correct
- 2:23 AM PT Section 3 derived: (3.1) for every centre, (3.2), algebra of the cut-off, E (i)-(v), right side, absorption: correct, constants independent of delta
- 2:23 AM PT Section 4 derived: a > 0, (4.2), (4.5), relation of Q_{x,R} and q (x in supp mu, F_{x,R}(x) = 0), momentum identity, (4.7), iteration, (4.4): correct
- 2:23 AM PT Section 5 derived with [G, 6.1-6.3] line by line (all s, k_* = floor(s)+1): correct; [R1, 4.1 and 5.1] derived again: no use of A < 1; the largest scale is excluded by D <= C at (t/r)^s, the smallest is harmless
- 2:31 AM PT multipliers.py: (C) confirmed with margin: max over s, l, eta of S_l - pi = -0.67 for d = 15, -0.13 for d = 19, +0.003 for d = 20 (s = 11), as the text says; s = 5 and s = d-3 positive up to d = 400 (margin -0.20); b_0(0) and the asymptotics 2^{2N} 2MN xi^{s-1-d} confirmed
- 2:33 AM PT form_direct.py: (2.2) against direct quadrature for signed densities phi(|x|)Y_l, l = 0, 1, 3, (d,s) = (3,1.5), (4,2.5), (5,3.5), (7,3), (8,6.5): ratio 1.00000 in all 15 cases
- 2:35 AM PT Section 6 derived: cases (1)-(3), exponents, monotonicity in tau, value at tau = (g'+1)/(s+1), 2g_1-s = (4k-3s)/(3+6s-4k): correct for s > 2k/3. Grid test: s/2 < g_1 <= min(s,2k/3) for 4/3 < s < 11, min(g_1-s/2) = 1/7. For 1 < s < 4/3 g_1(s) > s, so there the claim is true only because no nonzero measure exists (N052, Theorem I): one sentence is missing
- 2:35 AM PT credit: the positivity in Lemma 2.1 for s <= 5 and s >= d-3 is a theorem of S. Eilertsen (quoted in paper/reflectionless-growth, Section 14, with the same diagonalization); Lemma (c) there gives it for d <= 19 also in the limiting case kappa = s-1; one search: no result on Question 10.4 outside this project
- 2:36 AM PT Sections 1 to 3 written
- 2:37 AM PT Section 4 (own derivations) written
- 2:37 AM PT Sections 5 to 8 written
- 2:39 AM PT [Ref, Sections 4-7] read; [G, 4.1, 4.2] derived again for an arbitrary centre and all non-integer s with (P); [G, 7.2-7.9] derived again (Lemma 7.2 followed, not rewritten): no gap
- 2:40 AM PT [G, 7.8, 7.9] derived once more in the form [R1, 4.1] (truncation G_delta, limits tau_j -> 0 and delta -> 0, sign of div V^chi, mean value inequality with ball masses only): correct. Report finished
