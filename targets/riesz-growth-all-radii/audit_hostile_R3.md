Curated by Paata Ivanisvili

# Hostile audit of R3: growth for all large radii, integers s >= 5 with (C) (N055)

**Verdict: VALID.** No fatal error, no gap, no counterexample; seven small points with complete texts (Section 4: six cosmetic, one credit). No estimate, exponent or conclusion changes.

Text audited: n055_R3_audit_version.md, md5 d72fddf1113ea6479caa2e7d55634e59. Used as checked: n055_R2_audit_version.md (md5 264b6e9d…; I checked its Sections 2–5 myself as far as they are used), [H2] (md5 32bfd8e0…, my audit: VALID), [G] Sections 5–7, [G2] Sections 13–15, [Ref] Sections 3–5. No other report on R2 or R3 was opened. Automated reader. Started Wed Dec 30, 02:37 PT 2026; finished: see the last line.

## 0. Claims and verdicts

| Claim | Verdict |
|---|---|
| [R2, 2.1, 2.2] (form with one centre, condition (C)) | VALID (credit: C1) |
| Lemma 2.1 (phases for b close to 2, all l, all η) | VALID |
| Lemma 2.2 (coercivity, regularized measures) | VALID |
| Prop. 2.3, Cor. 2.4 (mean estimate, every centre) | VALID (cosmetic: C3) |
| Prop. 3.1 (centre estimate, both statements) | VALID (cosmetic: C3) |
| Theorem 3.2 (small gain) | VALID |
| 4.1, 4.2, 4.3 (first level), with [R2, 4.1, 5.1] | VALID (C2: independent of [R2, Theorem Q]) |
| Lemma 5.2, Prop. 5.1 (Liouville theorem, s = k, weak bound h_{-b}) | VALID (cosmetic: C4, C5) |
| Remark 5.3 (hyperplanes for non-integer s) | VALID |
| 6.1–6.6, **Theorem R3** (every g < 2(s-1)/3) | **VALID** (cosmetic: C6, C7) |
| Corollary (integers s ≠ 3 with s <= 5, or s >= d-3, or d <= 15) | VALID, given [G2] (s = 2) and [H2] (s = 4) |

## 1. Order of the constants: everything is chosen before T

d, s → δ_0(d,s) (from [R2, (2.1)]) → b = b(d,s) < 2 (Lemma 2.1) → C(d,s,b) in (2.1) and in [R2, 2.2] → C_f = C_f(d,s) (6.2) → g → ε_0 = 1/5, ε' = 1/10: Λ, Q_*, λ → C in (2.8); Λ_1 → C in (3.1) → J_0, C_2 → β → ε_*(g,s) → ε_1 = ε_2 <= ε_*/(100s) → a', ε_4 → ε' = ε_*/2 (new constants in (2.8), (3.5), β' > 0) → constants of Section 5 for this k, b, A = 1-β', a': κ_*(k), γ_0(k) of [G2, 14.5, 14.6], then ζ, κ_e = -6ζ, then γ_0(C_0,b,η_1) of 5.2 → T_0(μ and all of these) → T.

- L_1, N_1, b_1, q, λ, t_2, t_3, ϖ, L_2, r_j depend on T, but no constant depends on them. In particular the constants of 6.4 do not depend on λ, although λ may tend to 0 with T → ∞: all bounds are written with ϖ = λa, the eigenvalues of A_0/ϖ lie in [-k,1], η is one of finitely many numbers, and ϖt_2² = Mt_2^{1-s} >= cT^{1-s} is the lower bound that 3.1 needs.
- C_f does not depend on ε_1 (each of the three terms of f_e satisfies f(λr) <= λ²f(r); the constant in |x_{N_1}-b_1| <= CT^{ε_1-1}r² is absorbed by a further factor T^{ε_1}).
- b depends on d: δ_0 → 0 for s = 5, d → ∞ (δ_0 ≈ 0.25 for d = 250). This is harmless, d is fixed.
- For s >= 5 the size of β is irrelevant in 6.3 and 6.6 (only r = 1, exponent <= 1 is used); β > 0 is needed for t²/T → ∞ (6.1) and for A < 1 in Section 5.

## 2. Step – what I checked – result

| Step | What I checked | Result |
|---|---|---|
| [R2, 2.1] | argument S_l of G_l on Re z = s-1; (2.1) for every real a >= 0; J = 2, 3, 4: 0.8233+0.6174 < π/2; 1.3521+0.7647+0.5581+0.4428 = 3.118 < π for η >= 1; 0.606+0.311+0.189 < π/2 for η < 1 | OK |
| [R2, 2.2] | (2.2) derived again and checked numerically with its constant (six pairs (s,d), quotient 1.0000); shift of the line (only the pole z = s-1 of G_0, cancelled by 1-s+z); lower bound by the mode l = 0; mollification; annuli to balls | OK |
| 2.1 | see 3.1 | OK |
| 2.2 | see 3.2 | OK |
| 2.3 | (2.4) for W; g_R; (2.7): the two parts give λ^{2-b} and λ^b, both small, since 1 < b < 2 | OK |
| 2.4 | exponent -Λ+b+s+6 < 0; last term of (2.5) | OK |
| 3.1 | cut-off terms (iii)–(v): <= Cδ²(1+log(R/δ)); (3.2), (3.3); (3.4); 8^{(3s-Λ_1)j}; Case 2; second statement | OK |
| 3.2 | (3.6), (3.7); R > L_br_*; c_7/β disjoint intervals; contradiction | OK |
| 4.1–4.3 | as [H2, 5.1–5.3]; [R2, 3, 4.1, 5.1] checked as well: relation of Q_{x,R} and q, momentum identity, iteration (4.7), use in [G, 6.2, 6.3] | OK |
| 5.2, 5.1 | see 3.3 | OK |
| 6.2 | case (B): sum of the k+1 lowest eigenvalues >= 0, α_1 >= -kλa; f_e admissible | OK |
| 6.3 | t_3 >= T^{ε_1}t, t_3 <= T^{(4s+9)/(5s+10)} <= T^{9/10}; D^e(t_3); exponent | OK |
| 6.4 | (a)–(d); R = 32ρ <= 2^7T_2 <= T^{1-2ε_1}; (s-1)ε_* >= 3sε_1 | OK, C6, C7 |
| 6.5 | maximum near t_2 excluded ((t_2/r_j)^{s-a'} >= cT^{ε_4}), maximum at h_2 harmless (3.2 controls the smaller radii); ν ≠ 0; (L1), (L2^-), (L3) | OK |
| 6.6 | see 3.4 | OK |

## 3. The points that decide the validity (own derivation)

**3.1. Lemma 2.1.** With x = a_l and M_b = M_0+2e, e = (2-b)/4, the phase is θ_l = S(a_l;M_b,N). For fixed b < 2 the exponent s of [Ref] is s-b, and as b → 2 the numbers a_l = (l-1)/2+b/4 tend to l/2: in the limit θ_l is the phase S_l of the form with one centre. So positivity for b near 2 is a perturbation of positivity at b = 2, if one has a margin that is uniform in l and η. It exists: the majorant in [R2, (2.1)] does not depend on l, is < π for each η > 0, and tends to π/2 (η → 0) and to 0 (η → ∞); so sup S <= π-δ_0. For l >= 1 all arguments of A_η stay in [1/4,∞) and only A_η(a_l+M_b)-A_η(a_l+M_0) <= 2e·sup_{x>=1/2}A_η' <= Ce enters with the bad sign. The only non-uniform place is l = 0, a_0 = -e, η → 0, where the pole of Γ comes close: there π-θ_0 = arctan(η/e)-th', with th' = O(η) and th' <= π/2-δ_0/2. If η/e is large, arctan(η/e) >= π/2-δ_0/4 wins against th'; if η <= C_2e, then arctan(η/e) >= c_2η/e >= 2C_1η wins for small e. Hence 0 < θ_l < π, and near η = 0 sin θ_l >= c_lη, which is (3.6) of [Ref].

**3.2. Regularized measures.** ν_ε has ν_ε(B(x,r)) <= Cr^s uniformly in ε (r >= ε: from ν; r < ε: density <= Cε^{s-d}, d > s). W = K_{s-b}∗ν is bounded and even C^1, because ∫r^{b-1}θ dr/r < ∞ for b > 1; W_ε = W∗φ_ε → W uniformly. Therefore ½∬K(x-y)·(W_ε(x)-W_ε(y))dν_εdν_ε converges: near the diagonal it is <= C_ντ^{γ'}, away from it ν_ε⊗ν_ε → ν⊗ν. The error Cε^{-b}∫Φ(r)ω(r/ε)dr/r with Φ(r) <= C_ν min(r^{2b},r^{-2(s-b)}) is O(ε^b)+O(ε^{a'-b}) (a logarithm if a' = 2b) → 0, since a' > b. θ_ν <= 1 in the normalization of the exponent s-b is not needed; [Ref, 5.4] uses it only for H_κ(ε) < ∞. (NI) is needed for the one value σ = s-b/2, which lies in (s-1,s-3/4) for an integer s.

**3.3. The Liouville theorem, and why hyperplanes are excluded.** The rigidity argument behind the coercivity sees planes of dimension σ. For s = k and κ ∈ [-b,κ_e] we have σ = k+κ/2 ∈ [k-b/2,k), and k-b/2 > k-1. So the constant C_0 of (a) is finite for each b < 2 and degenerates only for b → 2, where σ → k-1, the dimension of a hyperplane. The measure H^{k-1} on a hyperplane has θ(x,r) ~ 1/r; it violates (L1) for every A < 1 (let r → 0 with ρ = 1) and also (L2^-) for every b < 2 (∫_0r^{b-2}dr/r = ∞). In R3 the limits satisfy (L1) with A = 1-β' by the small gain; this is where Theorem 3.2 is indispensable: with the exponent 1, which (3.1) alone gives, hyperplanes would not be excluded by (L1), and the absolute convergence of V^χ in (c) would fail. For non-integer s the hyperplane has θ ~ r^{-f} with f < 1, and Remark 5.3 is right: it satisfies (L1), (L3), and (L2^-) if b > 2f. ([H2] uses b = s-3 = f < 2f, so there is no conflict.)
*Bootstrap 5.2 for b close to 2.* All exponents again, with η_1 = (2-b)/2, κ ∈ [-b,κ_e], α = κ+η_1: 1-α/2 >= 1-η_1/2; 1+κ-α/2 >= (2-b)/4 > 0; on the diagonal X = Y the exponent is -(1-η_1); (ii), (iii) need 2+κ-η_1 >= (2-b)/2 > 0; (c) needs 0 < b < 2 and 2-κ-b > 0; (d) needs 2-η_1+κ-γ_0 >= (2-b)/2-γ_0 > 0. The start is H_{-b}(0+) <= h_{-b}(χν) < ∞. The step γ_0 depends on C_0, b, η_1 only, so κ_e is reached after finitely many steps. Positivity in ℝ^{k+1} for the exponents (k-|κ|,k): N = 1 <= 2. After that Section 14 of [G2] is used for this k; I read it with k >= 5 in mind, and nothing in it depends on k = 2 or 4.

**3.4. The two levels.** Regime D: c <= CD^e(t_3)t_3 gives at_3³ >= cT^{1-ε_*}; M = at_3^{s+2}/T = (at_3³)^{(s+2)/3}a^{-(s-1)/3}T^{-1}, and a <= C/T gives the exponent (s+2)/3+(s-1)/3-1 = 2(s-1)/3 minus ε_*(s+2)/3. Regime F: c <= CT^{σ_0}at_2³/T and λ >= T^{ε_*-1}t_2 give M = λat_2^{s+1} >= T^{ε_*-1}at_2^{s+2} >= cT^{2(s-1)/3+ε_*-σ_0(s+2)/3}. Both are larger than T^g by the choice of ε_*, ε_1, a', ε_4. The exponent exceeds s/2 by (s-4)/6, which is positive exactly for s > 4; for s = 4 the gain β would be needed ([H2]).

## 4. Issues with complete texts (none fatal, none that changes a proof)

**C1 (credit, to be added; [R2, Section 2], R3 Section 1).** The positivity of the form B with the field |x|^{1-s}x is a theorem of S. Eilertsen, *On weighted fractional integral inequalities*, J. Funct. Anal. 185 (2001), 342–366, Section 5, inequality (41): -∫((-Δ)^λu)(x·∇u)|x|^{2λ-n}dx > 0 for real u ≠ 0 in C_0^∞(ℝ^n). With n = d, λ = (d+1-s)/2, u = |·|^{1-s}∗f this is B(f dx) > 0 (for another dense class of functions). He proves it for λ ∈ (0,2] and λ ∈ [n/2-2,n/2), that is, s >= d-3 or s <= 5, he shows that it fails for fixed λ > 2 with n/2-λ > 2 and large n, and he gives the exact condition, in which only the mode 0 occurs. (I read the text of the article at these places. His condition, evaluated numerically, gives d <= 19 for all s, as the remark in [R2, 2.1] says.) Add to [R2, Section 2] and to R3: "For s <= 5 or s >= d-3 the positivity of B is due to Eilertsen [J. Funct. Anal. 185 (2001), Section 5]. New here are the case d <= 15 with a short proof, the lower bound in Lemma 2.2, and the passage to the two-exponent form for b close to 2."

**C2 (4.1, 4.3; recommended).** (a) a > 0 can be proved without [R2, Theorem Q]. New text: "If a = 0, then μ lives on the closed ball of radius T/8 and F = 0; f_e(r) = MT^{-s-1}r is an admissible effective field with q' = q, and with R = T^{1/2} (3.5) gives c_μ <= CMR^{1-s}, where M = μ(ℝ^d) does not depend on T. This is false for large T." ([H2, 5.1].) (b) The potential bound needed in [R2, 5.1] follows from (4.2) alone: for x ∈ E, |x| <= 2r, t_+ <= r <= T_1, ∫_{|x-y|<T/8}|x-y|^{1-s}dμ <= C(log T)atr+CMr^{1-s} <= T^{-ε_2/2}ar². So 4.3 is [H2, 5.3], with this s and k_* = floor(s)+1; R3 then needs from [R2] only Lemmas 2.1, 2.2 and the terms (iii)–(v) of Section 3, and it does not depend on Theorem Q.

**C3 (2.3 (ii), 3.1 Case 1).** As C2, C3 of my audit of [H2]. (ii): "If 8^{j+1}R > T/64, let i_0 <= j be the largest index with 8^{i_0}R <= T/64; then μ(B(p,2R)) <= Q_*^{1-i_0}m_{i_0} <= C_*(R/T)^{log_8Q_*}T^s." Case 1: "The terms of (2.5) at the radius 16R_j with 8^{i+2}R_j > T/2^{10} are <= C(R_j/T)^ΛT^{s+b} and are treated like the last term."

**C4 (5.2, first lines).** (2-b)/2 lies in (0,1/2] for b >= 1, not only in (0,1); η_1 <= 1/2 is used in (b) (exponent -(1-η_1)) and in (d).

**C5 (5.2 (a)).** Both parameters of [Ref] move: s_Ref = k+κ, κ_Ref = |κ|. Add: "[Ref, 3.4, 5.3, 5.4] are uniform for (s_Ref,κ_Ref) = (k+κ,|κ|), -b <= κ <= κ_e: in ℝ^{k+1} the numbers a_l+M, a_l+N, a_l+M+N stay in compact subsets of (0,∞) for each l, a_0 = -1/2+|κ|/4 stays in a compact subset of (-1/2,0), and in the compactness proof 5.3 one lets κ converge; the limit σ lies in [k-b/2,k+κ_e/2], which contains no integer."

**C6 (6.4 (c)).** The factor log T of (b) has to be absorbed: use the momentum identity with the first index i such that μ(B(0,2ρ_i)) <= T^{ε_1/3}μ(B(0,ρ_i)), ρ_i = 2^it_2; it gives |q_{L_1}| <= C(log T)T^{ε_1/3}ϖt_2 <= CT^{ε_1/2}ϖt_2. The radii ρ_i <= C(ε_1)t_2 are <= T_2, since t_2 <= T^{-ε_*}λT and 3ε_1 < ε_*.

**C7 (6.4 (d), 4.3).** [G, Lemma 6.1] has to be used in the form of fix F1 of its audit (induction hypothesis m_l <= δ_02^{-2sl}); it is valid for all s > 1.

## 5. Attempts to refute, own tests (`code_n055_R3_hostile/`, numerical, no proof)

1. `check_phases.py`: for 59 integer pairs with (C) (all s >= 5 with 7 <= d <= 15; s = 5 with d = 16, 20, 30, 60, 120, 250; s = d-3, d-2 with d = 16, 20, 30, 60), l <= 60, 10^{-7} <= η <= 10^5: 0 < θ_l < π for b = 1.999 with (π-θ_l)/min(1,η) >= 0.25. The minimum is always at l = 0. b really depends on d: for s = 5, d = 250, b = 1.6 fails and b = 1.9 works. Real s in (3,d-1) with (C) on a grid of step 0.1, d = 5, …, 16, 40, 100: no failure. Outside (C) the phase exceeds π, for example for (s,d) = (11,22), (12,30), (7,60).
2. `check_forms.py`: formula (2.2) of [R2] with its constant for (5,7), (5,12), (6,9), (7,12), (8,13), (4.5,9), ξ = 0.5, 2, 5: quotient 1.0000. Phases for Lemma 5.2 (a) in ℝ^{k+1}, k = 4, …, 12, |κ| in [0.01,1.999]: inside (0,π) with a margin >= 0.98.
3. Hyperplanes: see 3.3. Lebesgue measure on ℝ^k satisfies (L1), (L2^-), (L3) with a' = 0, so a' > 0 is needed. For the plane measure cH^s on an s-plane (2.8), (3.1), (3.5) have the right order, and t ~ T (case of 4.1).
4. s = 5: exponent 8/3 against s/2 = 5/2; with β = 0 and ε_* = 0 both regimes give 2(s-1)/3 exactly, so the theorem gives the limit of this method.

## 6. The question, novelty, credit

**(1) The question.** [JN19, Question 10.4]: for a Λ-nice reflectionless μ ≠ 0 and s ∈ (1,d-1), is there ε > 0 with μ(B(0,R)) >= R^{s/2+ε} for all large R ("especially interesting": ε = s/2)? R3 answers the first form with YES for the integers s >= 5 with (C): s = 5 in every dimension d >= 7, s ∈ {d-3,d-2}, and all integers 5 <= s <= d-2 if d <= 15; every ε < (s-4)/6 is allowed. The radius from which the bound holds depends on μ. With [G2] (s = 2) and [H2] (s = 4) the corollary follows. Open after this text: s = 3; the integers 6 <= s <= d-4 for d >= 16; ε = s/2. For non-integer s nothing is claimed, rightly (Remark 5.3).

**(2) Novelty and credit.** My search of 30 December 2026 (for the audit of [H2]) found no result on Question 10.4 besides the source. To be credited: Jaye and Nazarov; Eilertsen (C1); the cubic identity with two exponents ([Ref]); [G2] for the two levels and for s = k; [H2] for the bootstrap and the small gain at every centre. New as far as I can see: that the mean form with b close to 2 is positive whenever the form with one centre is, so that one condition suffices; that for s >= 5 the degenerate regime needs no gain.

## 7. Not checked

The proofs in [JN18] behind (F1)–(F3). [Ref, Sections 3–5] and [G2, Section 14] were read again with the present exponents, not derived in every line. [R2, Section 6] and [R1] are not used in R3 and were not checked. The corollary for s = 2 rests on [G2], whose blind reconstruction I did not see. The blind reconstruction of R3 and all other reports on R2 and R3 were not opened. The repository was only read.

## 8. Log
- 02:40 PT. Whole text read once; [R2] Sections 2, 3 (terms (iii)–(v)), 4, 5 read. First pass, each step derived again:
  - **[R2, 2.1]** (S_l < π under (C)): (2.1) there is correct; numbers recomputed (J = 2: two terms < π/2 each; J = 3: 0.824+0.618 < π/2; J = 4: 3.118 < π for η >= 1, 1.106 < π/2 for η < 1). The bound does not depend on l, and its limits for η → 0, ∞ are π/2, 0; so δ_0(d,s) > 0 exists. **[R2, 2.2]**: formula (2.2), cancellation of the pole of G_0 at z = s−1, lower bound by the mode l = 0, mollification, annuli to balls: OK.
  - **Lemma 2.1**: OK for all l >= 0, η > 0 (l >= 1 by continuity in M with sup A' < ∞; l = 0 by the two cases for arctan(η/e)). **Lemma 2.2**: OK (one fixed κ = b; W is even C^1 since b > 1).
  - **2.3, 2.4, 3.1, 3.2, 4.1, 4.2**: same structure as [H2, 3.3, 3.4, 4.2, 4.3, 5.1, 5.2]; the changes (weights r^b, no regularization r_0 but a cut-off ψ_δ) checked: OK.
  - **5.2**: η_1 = (2−b)/2; all exponents of Schur's test, of (ii), (iii), (c), (d) recomputed: OK. **6.3, 6.6**: arithmetic OK.
  Next: numerical test of 2.1, second pass over Section 5 and the order of the constants.
- 02:43 PT. check_phases.py: Lemma 2.1 confirmed for all 59 tested integer pairs with (C) (7 <= d <= 15, s = 5 up to d = 250, s = d−3, d−2 up to d = 60) and for real s on a grid; b must depend on d (s = 5, d = 250: b = 1.6 fails, b = 1.9 works); the minimum is at l = 0.
- Literature: S. Eilertsen, J. Funct. Anal. 185 (2001), Section 5, inequality (41), is exactly the positivity of the form B of [R2, Section 2] (λ = (d+1−s)/2, n = d): true for λ in (0,2] and in [n/2−2,n/2), that is s >= d−3 or s <= 5; exact condition by the mode 0 only. [R2], [R3] do not name him: credit to be added.

Finished: Wed Dec 30 02:46:12 AM PST 2026
