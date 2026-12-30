Curated by Paata Ivanisvili

# Hostile audit of H2: growth for all large radii, 3 < s <= 4, in every dimension (N055)

**Verdict: VALID.** No fatal error, no gap, no counterexample; seven small points with complete texts (Section 4: six cosmetic, one credit). No estimate, exponent or conclusion changes.

Text audited: n055_H2_audit_version.md, md5 32bfd8e0f1022b0103bcebbffcda5de7. Used as checked: constructor_G.md (md5 b310cdc0…, Sections 5–7, with fix F1 of its audit), constructor_G2.md (md5 9fc37ad2…, Sections 11, 13–15), [Ref] = targets/reflectionless-square-function/constructor_A.md (md5 457dd5fb…), [V] = paper/reflectionless-all-dimensions/main.tex (md5 2cda61ae…, Section 3). The blind reconstruction of H2 was not opened. Automated reader. Started Wed Dec 30, 02:16 PT 2026; finished: see the last line.

## 0. Claims and verdicts

| Claim | Verdict |
|---|---|
| Lemma 3.2 (positivity with the exponents 3 and s) | VALID in every dimension |
| Prop. 3.3, Cor. 3.4 (mean estimate, every centre) | VALID (cosmetic: C2) |
| Lemma 4.1 (one fixed centre) | VALID, C = C(s) (credit: C7) |
| Prop. 4.2 (centre estimate, both statements) | VALID (cosmetic: C1, C3) |
| Theorem 4.3 (small gain) | VALID |
| 5.1, 5.2, 5.3 (cluster, potential, thinness) | VALID (cosmetic: C4) |
| Lemma 6.1 (bootstrap), Prop. 6.2 (Liouville theorem) | VALID |
| Prop. 7.1, **Theorem H2(a)** (3 < s < 4, every g < (2s-1)/3) | **VALID** (cosmetic: C5) |
| 8.1–8.6, **Theorem H2(b)** (s = 4, ε(d) = β(d)/12) | **VALID** |

## 1. Where [Ref] and condition (P) enter

(P) of [Ref] has three alternatives: s_Ref <= 3, or s_Ref+κ_Ref >= d-3, or d <= 11. Complete list of the uses:

| Place | Space | Exponents (s_Ref, s_Ref+κ_Ref) | Why the multipliers are positive |
|---|---|---|---|
| Lemma 3.2 | ℝ^d, all d | (3, s) | s_Ref = 3, first alternative (M = 2 in [Ref, 3.3]) |
| Lemma 6.1 | ℝ^5 | (min, max) of s and s+κ, max < 8-s < 5 | N = (6-max)/2 <= 2, second alternative |
| [G, 7.2], used for 3 < s < 4 | ℝ^{k+1} = ℝ^5 | (s, s+κ), κ <= κ_* < 5-s | second alternative |
| [G2, 14.2], used for s = 4 | ℝ^5 | (4, 4+κ), κ <= κ_* < 1 | second alternative |

Lemma 4.1 uses [V, 3.1–3.3] for h <= 2 (every dimension). From [G2, Section 11] only the formula for the field V enters, not the square function (Q6); [G, Section 4] and [G2, Section 12] are not used. So nothing with s > 3 is used in ℝ^d outside its proved range. The non-integrality condition (NI) of [Ref] fails for the exponent 3 at κ_Ref = 0, but Lemma 3.2 needs the single value κ_Ref = s-3, where σ = (s+3)/2 lies in (3,7/2]; in Lemma 6.1 σ = s+κ/2 stays in a compact subset of (3,4).

## 2. Order of the constants

*Sections 3, 4:* d, s, C_𝔣, ε' → Λ (3.4) → Q → η → C in (3.7); Λ_1(s,ε') → Λ(Λ_1,ε',s) → C in (4.2); then c_4 (from (4.2)) → J_0 → C_2 → c_5, c_6, c_7 → β = min(c_8/2,1/4). None of these depends on p, R, T or on β; only T_0 depends on μ (through c_μ).
*Theorem H2(a):* g → ε_0 → β(d,s,ε_0) → ε_1, ε_2, ε_3, a', ε_4 small (σ_0 = ε_4+a'+ε_1+3ε_2) → Liouville theorem with A = 1-β, κ_0 ∈ [κ_0^*(4,s),2(4-s)) → T → ∞.
*Theorem H2(b):* d → C_𝔣(d) → β(d) (Theorem 4.3 with ε' = 1/10) → ε_* = β/4, g = 2+β/12, ε_0 = 1/5 → ε_1 = ε_2 = 3ε_3 → a', ε_4 → β' (Theorem 4.3 with ε' = ε_*/2) → κ_*(4), γ_0(4), then ζ in 6.2 → T → ∞. No circle: the functions 𝔣 of 8.2 depend on ε_1, but C_𝔣 does not (𝔣(λr) <= λ²𝔣(r) holds for each of the three terms, and the constant in |x_{N_1}-b_1| <= CT^{ε_1-1}r² is absorbed by a further factor T^{ε_1} for T >= T_0(ε_1)); so β is fixed before ε_1.

## 3. Step – what I checked – result

| Step | What I checked | Result |
|---|---|---|
| 3.0 | doubling and lower bounds of 𝔇_T(p,·) near 2^jr = T/4; 𝔣_p on E∩B(p,2r) (3/2·max(\|p\|,r) <= T/32) | OK |
| 3.1 | field of χ_{p,R}μ with centre p; \|Q_{p,R}\| <= C from S_{4R}(p); (3.2) for W Hölder | OK |
| 3.2 | [Ref, Theorem 4, 3.4, 3.5, 5.3, 5.4] with (3,s); weights; error ε^{-κ_R}∫Φ_3ω → 0; limit of the main term | OK |
| 3.3 | (3.5), (3.6); index j; absorption, all sums finite because h(p,R) <= CR^{2s-3}; exponent -Λ+2s+3 | OK, C2 |
| 4.1 | see Section 5 | OK |
| 4.2 | (4.3); (4.4); maximality of j; h(p,16R_j); (4.5); exponent 3s-Λ_1; Case 2 (needs Λ_1/2 > 2s+s²/ε'); second statement with M = ϖt_*^{s+1} | OK, C1, C3 |
| 4.3 | choice of r_*; (4.7), (4.8); R > 𝖫r_*; disjoint intervals [τ,2τ]; contradiction for β < c_8 | OK |
| 5.1 | t >= T^{1-ε_0} impossible; a = 0; t²/T >= cT^{β/2} | OK |
| 5.2 | hypotheses of the second part of 4.2: 𝔇^e_x(R) <= CaR, at² >= c_μT^{1-s} | OK |
| 5.3 | [G, 5.2, 6.1–6.3] line by line with the factor (log T)(t/r); k+1 <= d or k+2 <= d; \|b\| from 0 ∈ E | OK, C4 |
| 6.1 | (a) uniform constants in ℝ^5; (b) Schur's test, four integrals; (c) (6.3), 2-κ-(s-3) > s-3 > 0; (d) absorption, 2-η_1+κ-γ_0 >= 1/4, start at κ_s, steps γ_0 | OK |
| 6.2 | [G, Section 7] with k = 4 and [G2, Section 14] with k = 4 read again: both are written for every k >= 2; (L2') occurs only in (14.3); powers σ^{-ζ}, σ^{-3ζ}; ζ after κ_*, γ_0 | OK |
| 7 | (7.1), (7.2), scaling of h, non-triviality, (L1), (L2⁻) by lower semicontinuity, (L3) with [G, 8.1]; final exponent | OK, C5 |
| 8.1–8.3 | effective field in both cases; t_3 <= T^{5/6}; exponent >= 2+4β/3-6β/11 > 2+β/2 | OK |
| 8.4 | (a)–(d) with ϖ, t_2, T_2; R = 32ρ <= 2^7T_2; error \|y\| >= T_2/2: (s-1)ε_* >= 3sε_1 | OK |
| 8.5, 8.6 | h_2 → ∞, h_2 <= T^{-ε_*/2}t_2; thinness w_2/h_2 = T^{-ε_1}; M >= cT^{2+ε_*-2σ_0} | OK |

*End points of the ranges.* In 7.1 and 8.5 a maximum near the upper end t (or t_2) is excluded, because 𝔇^e(r_j) <= Cat(t/r_j)^s and the failure of the claim give (t/r_j)^{s-a'} >= cT^{ε_4}. A maximum at the lower end h_+ (or h_2) is allowed: only radii ρr_j with 1 <= ρ <= J_j are compared with r_j, and the radii below r_j are controlled by Theorem 4.3, which does not use the choice of r_j. In 4.2 a maximal index j near the largest one is Case 2. In 4.3 r_* near R is excluded by C_2 > 2K^s.

*Fix F1 of the audit of [G2]* (a > 0 for integer s) concerns [G2, 13.1] only. The text does not quote that passage; it treats a = 0 itself in 5.1, correctly (then μ is finite, F = 0, and R = T^{1/2} gives a contradiction).

## 4. Issues with complete texts (none fatal, none that changes a proof)

**C1 (4.4).** The first inequality is not right as written: if the mass of B(p,2R) sits near |x-p| = 2R, then m_1 ~ R^{2-s}μ(B(p,2R)), while ∫_{r_0}^{2R}r²θ(p,r)dr/r can be arbitrarily small. The last expression in (4.4) is correct, and only this one is used. New text: "m_1 <= C{∫_{r_0}^{2R}r²θ(p,r)dr/r+R^{2-s}μ(B(p,2R))+r_0²} <= C{r_1S+μ(B(p,2R))r_1^{2-s}+r_0²}, since R^{2-s} <= r_1^{2-s}." (Layer cake formula: ∫_{B(p,2R)}N^{2-s}dμ <= Cr_0^{2-s}μ(B(p,r_0))+(s-2)∫_{r_0}^{2R}r^{2-s}μ(B(p,r))dr/r+(2R)^{2-s}μ(B(p,2R)).)

**C2 (3.3 (ii)).** If 8^{j+1}R > T/64, the radius 8^jR may be larger than T. New text: "let i_0 <= j be the largest index with 8^{i_0}R <= T/64; then μ(B(p,2R)) <= Q^{1-i_0}m_{i_0} <= C_Q(R/T)^{log_8Q}T^s." (Used: m_i <= Q^{-(i'-i)}m_{i'} for i <= i' <= j. The index j exists, as in [G, 4.1, Step 2].)

**C3 (4.2).** (a) Case 1: (3.4) at the radius 16R_j also contains two indices i with 8^{i+2}R_j > T/2^{10}, for which the maximality of j says nothing. Add: "These terms are <= C(R_j/T)^ΛT^{2s-3} and are treated like the last term of (3.4)." (b) Second statement: Λ_1 depends on C_1 as well.

**C4 (5.3).** [G, Lemma 6.1] has to be used in the form of fix F1 of its audit, with the induction hypothesis m_l <= δ_02^{-2sl}. With it the brace is <= C(ϱ^{-1}δ_0^{1/s}+ϱ^{-s}δ_0) for all s > 1; I checked it for 3 < s <= 4.

**C5 (Section 7, first paragraph; 7.1, Support).** w = CT^{ε_1+2ε_2-1}t², so |x_N| <= CT^{-ε_2}h_+, and supp ν_j∩B(0,J_j) lies within CT^{-ε_2} of L. Nothing else changes.

**C6 (6.1 (a)), optional.** For κ < 0 both parameters of [Ref] move: s_Ref = s+κ ∈ [3,s), κ_Ref = |κ|. [Ref, 3.4, 5.3, 5.4] are written for a fixed s_Ref. Add: "The proofs are uniform for the pairs (s+κ,|κ|), -(s-3) <= κ <= 0, and (s,κ), 0 <= κ <= κ_e: in ℝ^5 the numbers a_l+M, a_l+N, a_l+M+N stay in compact subsets of (0,∞) for each l, a_0 stays in a compact subset of [-1/2,0), and in the compactness proof 5.3 one lets s_Ref converge as well; the limit σ = s+κ/2 lies in (3,4)."

**C7 (credit; 4.1 and "What is new" in Section 1).** The quadratic form with the field |x-p|^{1-s}(x-p) is the limiting case κ = s-1 studied by S. Eilertsen, *On weighted fractional integral inequalities*, J. Funct. Anal. 185 (2001), 342–366; according to [V, Section 1] his answer is: positive for all functions in all dimensions if s <= 5, and not positive for fixed s > 5 and large d. The text does not name him. Add to 4.1: "The positivity of this form for s <= 5 is due to Eilertsen, see [V, Section 1]. What we need in addition is a lower bound: the mode n = 0 is bounded below, with a constant that does not depend on d."

## 5. The points that decide the validity (own derivation)

**5.1. One fixed centre, all dimensions.** Put λ = (s-1)/2 and let h < λ be close to λ, a_0 = (λ-h)/2. In logarithmic polar coordinates about p' ∈ ℝ^{d+1} the form of the field |z|^{-2h}z is ∬k dm dm with k = Σt^nk_n(w), k^_n = r_nφ^_n, and for n = 0
 r_0 = (1/λ)Re[(2a_0-2iy)Γ(a_0+h+iy)Γ(a_0-iy)]/|Γ(a_0+h/2+iy)|² = (2/λ)Re[Γ(a_0+h+iy)Γ(a_0+1-iy)]/|Γ(a_0+h/2+iy)|².
So the pole at a_0 = y = 0 cancels. For s > 3 we have 1 < h < 2, and for y >= 0 the argument of the bracket is ∫_1^hIm Ψ(a_0+v+iy)dv ∈ [0,arg(a_0+1+iy)]; the modulus of the quotient is ~ |y|. Hence r_0 >= c_0 > 0 uniformly for a_0 → 0. The other r_n are >= 0 (they are not bounded below when a_0 → 0, and this is not needed), and the powers t^n are positive definite in every dimension. So ∬k dm dm >= c_0∬(2cosh(u-u'))^{-λ}dm dm, and for m >= 0 this controls the mass in each dyadic shell about p. With κ = s-1, dm = N^{1-s}dν, I get (4.1) with C = 2^{s-1+λ}/((2s-2)c_0), independent of d. The limitation s < 5 is h <= 2.

**5.2. Why a gain β > 0 follows, for all centres.** Let S² = ∫_0^R(rθ(p,r))²dr/r and D = 𝔇^e_p(R). The field V of χ_{p,R}μ consists of a near part, of size e_R, which on B(p,R/2) is only O(D), of the vector Q_{p,R}, and of 𝔣_p(R). Pairing with Y gives S² <= C(D+|Q_{p,R}|)m_1+CR^{2-s}∫e_Rdμ. The last term is <= CR²D² by (3.7); here one needs the quadratic mean ∫g_R²dμ <= CD³R^s, that is Lemma 3.2. As m_1 <= C(r_1S+…), S <= CRD. So rθ(p,r) is square integrable for dr/r with a bound that does not contain log(R/r). If θ(p,r) were as large as D(R/r)^{1-β} with a tiny β, then rθ(p,r) would be almost constant over ~1/β dyadic scales, and S² >= (c/β)(RD)². So β >= c. The constants are those of (4.2), which do not depend on β.

**5.3. The vector Q_{p,R}.** ∫V dν = 0 determines Q only as a mean over B(p,2R), and this is useless if B(p,2R) is much lighter than the larger balls. With j the maximal index, all balls up to T/2^{10} are controlled by μ(B(p,2R_j)), so |Q_{p,R}| <= C8^{2j}D, while μ(B(p,2R)) <= 8^{-Λ_1j}μ(B(p,2R_j)). The choice r_1 = 8^{-2j}R turns |Q|m_1 into RDS+8^{(3s-Λ_1)j}R²D². So Λ_1 > 3s is what is needed, and it is available.

**5.4. The bootstrap.** (L2⁻) says ∫_0^1Φ(r)r^{s-3}dr/r < ∞, Φ(r) = ∫θ_ω²dω; [G] and [G2] need Φ(r) = O(r^{κ}) for κ < 2(4-s), κ close to 2(4-s). On ℝ^4 the field vanishes on the support, so J^0 contains only the cut-off, and J^0 <= C(H_κ(ε)^{1/2}+1) uses only (L2⁻), because r^{2-κ}·r^{-(s-3)} is integrable at 0 (2-κ-(s-3) > s-3 > 0). So H_κ(ε) <= C_0(mollification error)+C_4 with C_0 = C_0(s,κ_e), and the step γ_0 = γ_0(C_0,η_1) does not shrink. The weight u^{2-η_1} for u <= 1 is necessary: for κ = -1 the weight u of [Ref] would give a divergent integral in (d). It is available, since the part r < ε occurs only in (iii), through ∫_0^{8ε}θ_r(r/ε)dr/r. For s = 4 all κ < 0 are reached, which replaces the logarithmic bound (14.3) by powers σ^{-ζ} with ζ as small as we like, and this is enough, since κ_* and γ_0 are fixed before ζ.

**5.5. Arithmetic.** (a) c <= C𝔇^e(h_+)h_+ ≈ at·t²/T; so at³ >= T^{1-σ_0}, and with a <= C/T the smallest M = at^{s+1} is at a = 1/T, t = T^{2/3}: exponent -1+2(s+1)/3 = (2s-1)/3. (b) Regime D: at_3^{3-β} >= T^{1-ε_*}, M = at_3^6/T; without β the exponent is exactly 2 = s/2, so the uniform gain of Theorem 4.3 decides. Regime F: at_2³ >= T^{1-σ_0} and λ >= T^{ε_*-1}t_2 give M = λat_2^5 >= T^{ε_*-1}(at_2³)²/a >= cT^{2+ε_*-2σ_0}; again the exponent is 2 plus a gain that comes from β only.

## 6. Attempts to refute, own tests (`code_n055_H2_hostile/`, numerical, no proof)

1. `check_multipliers.py`: phases θ_l of [Ref, 3.3] for the exponents 3 and s, d = 12, 14, 18, 25, 40, 80, 200, s = 3.02, 3.2, 3.5, 3.8, 4, l <= 80, 10^{-4} <= ξ/2 <= 10^4: always inside (0,π), with a margin that decreases slowly in d ((π-θ_l)/min(ξ/2,1) >= 0.028 for s = 3.02, d = 200; >= 0.2 for s = 4, d = 200). For comparison, with the exponents s and s+κ_0, κ_0 = 2(4-s)-0.02, the phases leave (0,π) for large d (s = 3.8: d = 40, 80, 200; s = 3.5: d = 200). So the change of the exponent is really needed, and it works. In ℝ^5 (Lemma 6.1) the margins are uniform in κ. r_0 >= 0.63 for 3 < s < 5, h → λ; r_n >= 0 for n <= 200.
2. `check_centre_form.py`: (4.1) for 540 random measures (Gaussian clusters at distances e^{-3} to e^3 from p) in d = 12, 16, 30: quotient left/right <= 0.27, the bound of the proof is 3.4 to 6.0; the right side is never negative.
3. `check_cubic_form.py`: (3.3) for 720 random measures (random and collinear clusters) in d = 12, 16, 30: h(ν)/∫V·W dν <= 0.26, never a negative form.
4. The measure cH^4 on a 4-plane, s = 4: 𝔇^e ~ c, h(p,R) ~ c³R^5, S_p(R) ~ cR; (3.7), (4.2), (4.6) have the right order, and t ~ T, so the case of 5.1 applies. No nice reflectionless measure for 3 < s < 4 is known to me, so (a) cannot be tested on examples.
5. (4.2) with a centre p far from E, or with B(p,2R) empty: both sides are fine, since D >= c(R/T)T^{-s} and T >= T_0.
6. Liouville theorem: Lebesgue measure on ℝ^4 satisfies (L1), (L2⁻), (L3) with a' = 0 for s = 4 (principal value at infinity), so a' > 0 is needed and is used.

## 7. The question, novelty, credit

**(1) The question.** [JN19, Question 10.4]: for a Λ-nice reflectionless μ ≠ 0 and s ∈ (1,d-1), is there ε > 0 with μ(B(0,R)) >= R^{s/2+ε} for all large R; "especially interesting" would be ε = s/2. H2 answers the first form with YES for 3 < s <= 4 and every d > s+1: every ε < (s-2)/6 if s < 4, and some ε(d) > 0, not explicit, if s = 4. The radius from which the bound holds depends on μ. Open after this text: s = 3 (if it is not settled elsewhere in the project), s > 4, and ε = s/2. The remark in Section 1 that the two forms are positive for 3 < s < 5 is correct, but the text claims nothing for 4 < s < 5, and Sections 5–8 do not cover it (dimension k = 5).

**(2) Novelty and credit.** A search on 30 December 2026 found no result on Question 10.4 besides the source; arXiv:2609.32179 (2026) assumes a lower bound of the growth. To be credited: Jaye and Nazarov (reflectionless measures, (F1)–(F3), the question); the cubic identity and its positivity ([Ref]); the form with one centre (Eilertsen for κ = s-1, [V] for κ < s-1; see C7); the independent discovery of the centre estimate in constructor_R2 (stated in the text); Calderón 1965 and Landkof through [G], [G2]. New as far as I can see: the use of the pair of exponents (3,s) in place of (s,s+κ), the uniform small gain for all centres (Theorem 4.3), the bootstrap 6.1.

## 8. Not checked

The proofs in [JN18] behind (F1)–(F3). The proofs of [Ref, Theorem 4] and of [V, Theorem 1.3(a)] were read, not derived again in every line. [G, Section 7] and [G2, Section 14] were read again completely for k = 4; their two audits and the first blind reconstruction found them valid, the blind reconstruction of [G2] is still running, and H2(b) depends on [G2, 13.2, 14, 15.1]. constructor_R2.md was not opened. The repository was only read.

## 9. Log
- (First entry; the time was not read.) Read the whole text once, [Ref] Sections 1, 3, 4, 5, 6. **Lemma 3.2: VALID.** Exponents in [Ref]: s_Ref = 3, κ_Ref = s−3 ∈ (0,1], s' = s < d, σ = (s+3)/2 ∈ (3,7/2]. Condition (P) holds by its first alternative s_Ref ≤ 3 (M = (s_Ref+1)/2 = 2, [Ref, 3.3]) in every dimension. (NI) fails at κ = 0 (σ = 3), but 3.4, 3.5, 5.3, 5.4 are used for the one value κ = s−3 only; in the compactness proof 5.3 the sequence κ_k is constant. θ_ν ≤ 1 for the exponent 3 is replaced by r^{-3}ν(B(x,r)) ≤ C_ν min(r^{s−3},r^{-3}), used only for W < ∞. The error term and the limit ε → 0 recomputed: fine.
- 02:19 PT. **Section 3 (3.0, 3.1, Prop. 3.3, Cor. 3.4): VALID.** Rechecked with centre p: (3.1) (error of K(x−y) → K(p−y), the bound |Q_{p,R}| ≤ C from (F2) at the point p, |q−q'| ≤ C_𝔣 because 0 ∈ E); (3.6) with weight r^{s−3}; the doubling index j and the case 8^{j+1}R > T/64 (use the largest i_0 ≤ j with 8^{i_0}R ≤ T/64); the absorption (Q ≥ 8^{2Λ}, then η; the sum is finite because h(p,R) ≤ CR^{2s−3}); the exponents of 3.4: −Λ+4+(s−3)+(s+2) < 0. Only (F1)–(F3), (5.4) of [G] and Lemma 3.2 enter: no square function, no (P).
- 02:22 PT. **Section 4: VALID.** *Lemma 4.1:* derived again from [V, 3.1–3.3]: with h → λ, a_0 = (λ−h)/2 → 0 only the mode n = 0 is singular, and (γ−iτ)Γ(a_0−iy) = 2Γ(a_0+1−iy) removes the singularity; for s > 3 we have λ > 1, so 1 ≤ h ≤ 2 for small a_0, the argument lies in [0, arg(a_0+1+iy)], and r_0 ≥ c_0(s) uniformly; r_n ≥ 0 for n ≥ 1 is [V] (h ≤ 2). The step k − c_0φ_0 positive, the limit κ → s−1 for fixed ν (r_0 > 0 fixed, dominated convergence) and the sum over dyadic shells are correct. *Proposition 4.2:* the choice of j, both cases and the second statement rechecked with all exponents (3s − Λ_1 < 0; Case 2 needs Λ_1/2 > 2s + s²/ε'). One wrong intermediate term in (4.4), cosmetic (see issues). *Theorem 4.3:* constants in the order C(4.2) → c_4 → J_0 → C_2 → c_6, c_7 → β; none depends on β; correct.
- 02:22 PT. **Section 5: VALID** (first pass). 5.1, 5.2 recomputed; 5.3 compared line by line with [G, 5.2, 6.1–6.3].
- **Lemma 6.1: VALID** (first pass): (a) in ℝ^5 the second alternative of (P) holds (N = (6−s_max)/2 ≤ 2); (b) Schur's test recomputed (1−α/2 ≥ η_1/2, 1+κ−α/2 ≥ 1/4, 1+κ−α ≥ 1/2); (c) needs 2−κ−b > s−3 > 0; (d) needs 2−η_1+κ−γ_0 ≥ 1/4. All constants uniform for κ in I. TO DO: [G, Section 7] and [G2, Section 14] were written for k ≤ 3 and k = 2; check them for k = 4.
- 02:24 PT. **[G, Section 7] for k = 4, 3 < s < 4 and [G2, Section 14] for s = k = 4: usable.** Both are stated for every k ≥ 2 (and their audits checked them so). I went through all places where k or (P) enters: (7.3) uses [Ref, (3.7)] in ℝ^{k+1} = ℝ^5 with s+κ ≥ 2 (second alternative of (P)) and s+κ_* < 5; weights (1+|y|)^{-2k-4}; m_1+m_2+m_3 = 1; Landkof's mean value inequality for β ≤ 1/2. In Section 14 the hypothesis (L2') is used only in (14.3). **Proposition 6.2: VALID**: with ‖ω_σ‖_3 ≤ Cσ^{-ζ} the terms in 14.4(d) are ≤ Cσ^{-3ζ}, 3ζ < (1−κ_*)/4 < (1−κ)/2, and the start of the induction needs γ_0/2 > 3ζ; κ_*, γ_0 depend on k only, ζ is chosen after them.
- Fix F1 of the audit of [G2] (a > 0 for integer s) concerns 13.1 only; the text has its own argument for a = 0 in 5.1. OK.
- 02:28 PT. **Section 7: VALID.** Prop. 7.1: J_j → ∞ excludes a maximum near t; a maximum at the other end h_+ does no harm, because only radii ≥ r_j are compared and the smaller ones are controlled by Theorem 4.3. (L1), (L2⁻), (L3) and ν ≠ 0 derived again. Exponents: M = (at³)^{(s+1)/3}a^{−(s−2)/3} ≥ cT^{(2s−1)/3−σ_0(s+1)/3}. **Section 8: VALID.** 8.2 (C_𝔣 does not depend on ε_1), 8.3 (exponent ≥ 2+4β/3−6β/11 > 2+β/2), 8.4 (a)–(d), 8.5, 8.6 (M ≥ cT^{2+ε_*−2σ_0}) derived again.
- Own test check_multipliers.py: for the exponents 3 and s the phases θ_l lie in (0,π) with a margin for d = 12, …, 200, l ≤ 80 and s = 3.02, …, 4; for the exponents s, s+κ_0 they leave (0,π) for large d (for example s = 3.8, d ≥ 40), as expected; in ℝ^5 the margins are uniform in κ; r_0 ≥ 0.63.
- 02:31 PT. Own test check_centre_form.py of (4.1) (random clusters, d = 12, 16, 30, s = 3.1, 3.5, 4): quotient left/right at most 0.27, never a negative right side. Explicit constant in (4.1) from my derivation: C = 2^{s−1+λ}/((2s−2)c_0), c_0 >= 0.63, λ = (s−1)/2.
- Second pass over Sections 5, 6, 8 (dependence of constants, quantifiers) done; no gap found. Next: list of all uses of [Ref], order of constants, sheet question, literature.

Finished: Wed Dec 30 02:35:20 AM PST 2026
