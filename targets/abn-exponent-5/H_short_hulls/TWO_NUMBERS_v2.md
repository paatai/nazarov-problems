Curated by Paata Ivanisvili

**Version 2 (integrator, 30 December 2026).** Version 1, the text that was audited, is `audited/TWO_NUMBERS_E.md` (md5 9c222ea336ca94a74d4ef77716f70135). Theorems 1 and 2 are valid as they stand (hostile audit E3); nothing is changed. They were not in the statements for the blind reader. Section 3 is numerical and proves nothing. PAIR_METHOD_E.md is not published; (S1), (S3) are Lemma 13 of near_intervals.md, (R) is Lemma 3 of BOUND_FINAL_D.md. The folder names `../energy/`, `../one_set_D/` mean the parts E_two_intervals, R_reflection, S_supremum and D_bound of `../../abn-exponent-4/`; the programs are in `levels_only/` (of the constructor), `code_audit_E3/` (interval arithmetic, hostile auditor) and `code_blind_E3/` (ball arithmetic, blind reader). See `../AUDIT.md`.

# N131: the partner enters only through two numbers; a one-set criterion without the number of components of the partner (line E)

**Status.** 30 December 2026. Sections 1 and 2: complete proofs (from PAIR_METHOD_E.md, FEW_COMPONENTS_E.md and one_set_D/BOUND_FINAL_D.md). Section 3: numerical, clearly separated.

Notation as in PAIR_METHOD_E.md: M_G = 2max u_G, H_G = |hull G|, w_T(K) = 2max_K u_T; (S1), (S3), (R) as there; B⁺ as in Corollary 2 of BOUND_FINAL_D.md, that is 2B⁺(h_1,h_2,g) = (2/π)((g+h_1)(g+h_2))^{1/2} log cot(πg/(4(g+h_2))) for h_1 ≥ h_2.

## 1. Four tests for T
Let T be a finite union, |T| = 1, and M, H > 0. Let Φ*(T;M,H) be the minimum of the following numbers:
 (a) H·M_T;
 (b) |hull T|·M;
 (c) |J|·M+H·max{w_T(K) : K ⊄ J}, J the hull of some consecutive components of T, J ≠ hull T;
 (d) (h_1−h_2)·M+2B⁺(h_1,h_2,g)+H·max{w_T(K) : K ⊄ J_1∪J_2}, J_1, J_2 disjoint hulls of consecutive components, h_1 ≥ h_2 their lengths, g > 0 their distance (max ∅ = 0).
 **V*(M,H) := sup{Φ*(T;M,H) : T a finite union, |T| = 1}.** V* is nondecreasing in M and H.

**Theorem 1.** *Let S be a finite union, |S| ≤ 1, M_S ≤ M, H_S ≤ H. Then 2A(S,T) ≤ Φ*(T;M,H) ≤ V*(M,H) for every finite union T with |T| = 1.*
*Proof.* (a) is (S3): 2A_y(T,S) ≤ H_S·2u_T(y), and A(S,T) = A(T,S). In (b), (c), (d) let T′ be the part of T in J (= hull T), J, or J_1∪J_2. On T∖T′ 2A_y(T,S) ≤ b := H·max{w_T(K) : K ⊄ T′} by (S3). (b), (c): (S1) with this b and 2u_S ≤ M_S. (d): by Corollary 2 of BOUND_FINAL_D.md for the two clusters T∩J_1, T∩J_2 (h_1−h_2,B⁺) is an admissible pair of T′, so 2A_x(S,T′) ≤ (h_1−h_2)·2u_S(x)+2B⁺|S| ≤ (h_1−h_2)M+2B⁺; removal (R) adds b. ∎

**Theorem 2 (windows of S).** *Let |S| = 1, S = S_0∪S_1, S_0 ≠ ∅ a union of components of S, and let c ≥ 0 be a number with 2A_x(S,T) ≤ c uniformly on S_1 for all T with |T| = 1 (c = 0 if S_1 = ∅; for example c = 2β, β a universal bound for S_1 as a part of S). Then 2A(S,T) ≤ c+V*(M_{S_0},H_{S_0}) for all T with |T| = 1. So S is good, i.e. A(S,T) ≤ ½|S||T| for ALL finite unions T, if for one choice of S_0*
 (2.1) c+V*(M_{S_0},H_{S_0}) ≤ 1.
*Proof.* Let F ∈ PW_{tT}, |F| ≤ 1 off S (or the L²-condition of [B]). On S_1 |F| ≤ exp(πt(½c+o(1))) uniformly, so exp(−πt(½c+ε))F satisfies the condition for the pair (S_0,T) up to a constant factor. Hence 2A_x(S,T) ≤ c+2A_x(S_0,T) on S_0; Theorem 1 for S_0; |T| ≠ 1 by scaling. ∎

*What is gained.* In (2.1) nothing about T is left, and of S only two numbers of a window and the universal price of the rest. The sup over T is a problem for ONE set T without any noise theory: only levels, lengths and B⁺.

## 2. Few components are enough, finitely many inequalities at a time
By Theorem 1 of FEW_COMPONENTS_E.md the levels w_T(K) are strictly decreasing, log-convex functions of the vector of gaps of T; lengths of hulls are affine. So every list of k inequalities of the types "H·w_T(K) ≥ 1", "|J|M+H·w_T(K) ≥ 1", "|hull T|M ≥ 1", "g ≤ γ" that holds for some T, holds for a T′ with |T′| = |T| and at most k components (Theorem 3 there). And if T maximizes a minimum of tests with strictly convex dependence on the gaps, then T has at most as many components as there are active tests (Corollary 5 there). This is the reason for the observation (3.1). [It is not yet a proof that V* is attained by three components: the number of tests in (c), (d) grows with the number of components.]

## 3. Numerical values
(Code: code/pc.c, mstar2.py, vtab.c, W2.c, w3.py; levels from the period equations, maximization by random restarts.)
**(3.1) V* is attained by sets T with 3 components.** Largest value found for n = 2, 3, 4, 5 components: (M,H) = (.65,1.7): .763, .914, .914, .915; (.7,1.5): .806, .914, .914, .914; (.8,1.3): .894, .958, .958, .957. The worst sets have one piece on each side of the long one, for example T = (.059, .709, .232), gaps (.089, .109).
**(3.2) The curve V*(M*(H),H) = 1** (sup over n = 3, 4, 5):
 H: 1.01 1.03 1.05 1.10 1.15 1.20 1.25 1.30 1.40 1.50 1.60 1.70 1.80 1.90 2.00 2.10 2.20 2.30 2.40
 M*: .977 .956 .944 .917 .895 .880 .866 .852 .828 .809 .792 .775 .748 .731 .697 .672 .617 .534 .425
So every S with M_S ≤ M*(H_S) is good, whatever T is. In terms of the defect d(S) = 1−M_S and the total gap length G_S = H_S−1: S is good if d(S) ≥ .083, .120, .148, .191, .303 for G_S = .1, .2, .3, .5, 1.
**(3.3) No block longer than .6.** Let W(S) be the minimum of the left side of (2.1) over windows (with the universal prices of BOUND_FINAL_D.md, LOCAL_NOISE_E.md for the rest) and of the universal one-set values κ+2β. Largest W(S) over all S with longest component ≤ .6, all hulls, gaps ≥ 10^{−5} (so filled blocks may be longer): .904, .970, .979, .9997 for n = 2, 3, 4, 5. For longest component ≤ .7: .931, .991, 1.012, 1.029. So up to rounding S with blocks ≤ .6 is good against everything, one set alone.
**(3.4) All sets.** With the reflection test J⁺ of line A (old form, universal prices) added: (1−W)/d(S) ≥ .37, .06, .045 for n = 2, 3, 4 components, longest component between .6 and .98. The worst sets have a far cluster with a small inner gap, where the universal prices of that cluster are bad (hull instead of mass); J⁺⁺ and the local contents of lines A and D are not used yet.
