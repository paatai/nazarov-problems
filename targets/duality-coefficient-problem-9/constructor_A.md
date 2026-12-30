Curated by Paata Ivanisvili

# FD-Q3 for nearly isometric bodies: the exact strength of the method of successive corrections (constructor A)

Target duality-coefficient-problem-9. Started 29 December 2026, 23:50 Pacific. Status: PARTIAL. FD-Q3 (hence N141) remains open.

## 0. Table of claims

| Claim | Content | Status |
|---|---|---|
| Theorem A | d(K) ≥ 1−ε ⇒ L(K) ≤ 5(ln(em))^{550ε} (before: exponent C√ε; Cε ln(1/ε) in the audit of target 8; independently Theorem E⁺ of n141_E_audit_hostile.md) | proof in Section 2 |
| Theorem B | every strategy of successive corrections that uses only ||v|−b| ≤ η|b| (also with balanced moves) costs ≥ c(η)(ln m)^{η²/24}; so the exponent in Theorem A has the right order for this method | proof in Section 3 |
| Theorem C | log*(m)+C(c) vectors of C(c)K reach all coordinates, for every K with d(K) ≥ c | proof in Section 4, from Theorem B of target 7 |
| Proposition 5 | near isometry ⇒ almost all sign vectors are admissible up to an error τ | proof in Section 5, from the theorem of Elton |
| Proposition 6 | the noise of random corrections can be made almost linear | proof in Section 5 |
| Proposition 7 | d(K_1∘K_2) ≥ d(K_1)d(K_2); tensor power principle for FD-Q3 | proof in Section 5, from Theorem B of target 7 |

Not claimed: a bound for L(K) without ln m, or a counterexample.

## 1. Setting

K ⊂ B_2^m is compact, convex and symmetric; |·| is the Euclidean norm; d(K) = min_b max_{v∈K}Σb_j|v_j|, L(K) = max_a min{λ ≥ 0 : some v ∈ λK has |v_j| ≥ a_j for all j}, a and b run through the unit vectors with entries ≥ 0. FD-Q3: is L(K) ≤ φ(d(K)) with a function φ that does not depend on m?

If d(K) ≥ 1−ε, put η = (2ε)^{1/2}. Then
(1.1) for every b ≥ 0 there is v ∈ |b|K with ||v|−b| ≤ η|b|,
because for |b| = 1 and v ∈ K with Σb_j|v_j| ≥ 1−ε we have ||v|−b|² ≤ 2−2(1−ε). Here |v| = (|v_j|)_j. Sections 2 and 3 use only (1.1).

Let a be a unit vector with a_j > 0, π_j = a_j², ‖u‖ = (Σπ_ju_j²)^{1/2} and π(S) = Σ_Sπ_j. For w ∈ R^m let x_j = |w_j|/a_j be the *level* of j. A *correction* with β ∈ [0,∞)^m: apply (1.1) to b_j = a_jβ_j. We get v ∈ ‖β‖K with |v_j| = a_j(β_j+δ_j), ‖δ‖ ≤ η‖β‖, and replace w by w+v or w−v. It *costs* ‖β‖.

## 2. Upper bound

**Theorem A.** There is ε_0 > 0 such that for 0 < ε ≤ ε_0, all m and all K with d(K) ≥ 1−ε
L(K) ≤ 5(ln(em))^{550ε}.

(Known: (ln em)^{C√ε}, item (x) of the sheet N141, and (ln em)^{Cε ln(1/ε)}, Theorem E of the audit n142_A8_audit_hostile.md. The proof follows that audit. New is the energy function h in Lemma 2.1; it shows that the energies of the steps of one attack form a convergent series, and this removes the factor ln(1/ε). The exponent Cε was found independently, and before this text, in Sections 4 and 5 of the audit n141_E_audit_hostile.md (Theorem E⁺ there, with the sharper factor 1+Cε^{1/4} in front); I saw that file only after this proof was written. The credit for the exponent Cε belongs to both.)

For T > 0 let D_T(w) = Σ_jπ_j(T−x_j)_+².

**Lemma 2.1 (one attack).** Let 55η²T ≤ s ≤ T/4, S = {j : x_j < T−s}, Y = Σ_Sπ_j(T−x_j) > 0 and N = ⌈log_2(T/2s)⌉. There are R > 0 and w' ∈ w+RK with
D_T(w')+λR ≤ D_T(w)−½sY, λ = sY^{1/2}/(16((N+1)T)^{1/2}).

*Proof.* We make corrections p = 0,…,N with independent random signs. At the time p there is a set U_p ⊂ S of *unfinished* indices, and numbers B_j with T−B_j ≤ x_j < T, B_j ≤ T for j ∈ U_p. At the start U_0 = S and B_j = T−x_j ≥ s. Let β_j = 0 for j ∉ U_p. For j ∈ U_p:
– if B_j < T/2, let β_j = B_j. For one of the two signs the new level is ≥ x_j+B_j−|δ_j| ≥ T−|δ_j|; then j is finished. For the other sign the new level is ≥ x_j−B_j−|δ_j| ≥ T−2B_j−|δ_j|. If it is < T, then j remains unfinished, and B_j is replaced by min(T,2B_j+|δ_j|); otherwise j is finished.
– if B_j ≥ T/2, let β_j = T+x_j. For both signs the new level is ≥ β_j−|δ_j|−x_j = T−|δ_j|, and j is finished.
So B_j ≥ 2^ps for j ∈ U_p (note 2^Ns < T), at p = N all B_j are ≥ T/2, and U_{N+1} = ∅.

*Energy.* Let Z_p = ‖β‖² for the p-th correction, h(B) = 9TB−B² and H_p = Σ_{U_p}π_jh(B_j). On [0,T] the function h is increasing, h' ≤ 9T and h(B) ≥ 8TB. Let E_p be the mean over the p-th sign, the past being fixed.
If B_j < T/2, j is unfinished after the step for at most one sign, and then the new h is at most h(2B_j)+9T|δ_j|. Since ½h(2B_j) = h(B_j)−B_j², the mean contribution of j to H_{p+1} is at most h(B_j)−β_j²+4.5T|δ_j|.
If B_j ≥ T/2, the contribution of j to H_{p+1} is 0, and h(B_j) ≥ h(T/2) = 4.25T² ≥ (T+x_j)² = β_j².
So E_pH_{p+1} ≤ H_p−Z_p+4.5TΣ_{U_p}π_j|δ_j|. Here Σ_{U_p}π_j|δ_j| ≤ π(U_p)^{1/2}ηZ_p^{1/2}, and by 4.5Tηπ(U_p)^{1/2}Z_p^{1/2} ≤ ¼Z_p+20.25T²η²π(U_p) and π(U_p) ≤ (2^ps)^{−1}Σ_{U_p}π_jB_j ≤ H_p/(8T2^ps) we get
(2.1) E_pH_{p+1}+¾Z_p ≤ H_p(1+2.54·2^{−p}Tη²/s) ≤ H_p(1+0.047·2^{−p}).
Hence EH_p ≤ e^{0.094}H_0 ≤ 1.1H_0 for all p, and summing (2.1) over p, ¾ΣEZ_p ≤ H_0+0.094·1.1H_0. As H_0 ≤ 9TY,
(2.2) Σ_pEZ_p ≤ 1.5H_0 ≤ 13.5TY; so R := Σ_pZ_p^{1/2} has ER ≤ ((N+1)Σ_pEZ_p)^{1/2} ≤ 3.7((N+1)TY)^{1/2}.
The corrected vector w' is in w+RK.

*The functional D_T.* Let φ(u) = (T−|u|)_+². Then ½(φ(u+h)+φ(u−h)) ≤ φ(u)+h² for all real u, h, because φ'' ≤ 2 outside 0 and φ' jumps down at 0. An index j ∉ S contributes π_jφ at the start, and each step increases the mean of its contribution by at most π_jδ_j². An index that is finished in a step has level ≥ T−|δ_j| after it, so its contribution is then at most π_jδ_j², and in every later step it grows in the mean by at most π_jδ_j² with the new δ_j. So by (2.2)
ED_T(w') ≤ D_T(w)−Σ_Sπ_j(T−x_j)²+EΣ_pη²Z_p ≤ D_T(w)−sY+13.5η²TY ≤ D_T(w)−¾sY,
since 13.5η²T ≤ (13.5/55)s < s/4. Finally λER ≤ (3.7/16)sY < ¼sY. So the mean of D_T(w')+λR is at most D_T(w)−½sY, and some choice of the signs is at least as good. ∎

**Lemma 2.2.** Let T, s, N be as in Lemma 2.1 and V > 0. For every w there is w' ∈ w+RK with
R ≤ 16((N+1)T)^{1/2}D_T(w)/(sV^{1/2}) and Σ_{x'_j<T−s}π_j(T−x'_j) ≤ V.
*Proof.* Apply Lemma 2.1 again and again, as long as Y > V. Each time D_T decreases by at least ½sV, so this ends; and it decreases by at least λR_i ≥ sV^{1/2}R_i/(16((N+1)T)^{1/2}). So ΣR_i has the stated bound. ∎

*Proof of Theorem A.* Let |a'| = 1, a'_j ≥ 0. The vector a_j = ((a'_j²+1/m)/2)^{1/2} is a unit vector with a_j ≥ a'_j/√2 and π_j = a_j² ≥ 1/(2m). We construct w with levels x_j ≥ 1. Then |2^{1/2}w_j| ≥ a'_j. Let σ = 55η² = 110ε; ε is small enough for all estimates below. Let Λ > 0 (chosen at the end).

*Start.* One correction with β_j = 4Λ for all j gives levels ≥ 4Λ−|δ_j|, ‖δ‖ ≤ 4Λη. For i = 1,…,7 let S_i = {j : x_j < (4−i/4)Λ} at this moment, and make the correction with β_j = 4Λ+x_j on S_i, β_j = 0 elsewhere. It gives levels ≥ 4Λ−|δ_j| on S_i, and changes the other levels by at most |δ_j|. So an index belongs to S_1 only if |δ_j| > Λ/4 in the first correction, and to S_{i+1} only if |δ_j| > Λ/4 in the correction for S_i (S_8 is defined in the same way after the last correction). Hence π(S_1) ≤ 256η², and since β_j ≤ 8Λ on S_i, π(S_{i+1}) ≤ (η·8Λ)²π(S_i)/(Λ/4)² = 1024η²π(S_i). So π{x_j < 2Λ} = π(S_8) ≤ (1024η²)^8. The cost is at most 4Λ+8ΛΣ_iπ(S_i)^{1/2} ≤ 5Λ.

*Descent.* Let T_r = 2Λ(1−σ)^r (r ≥ −1), V_0 = 2(1024η²)^8, V_{r+1} = V_r^{3/2}. We construct w_0, w_1, … with
(2.3) Q_r := Σ_{x_j<T_r}π_j(T_{r−1}−x_j) ≤ T_rV_r (levels of w_r).
For r = 0 this holds for the vector of the first part, because T_{−1} ≤ 2T_0. If w_r is given, then D_{T_r}(w_r) ≤ T_rQ_r ≤ T_r²V_r. We use Lemma 2.2 with T = T_r, s = σT_r and V = T_{r+1}V_{r+1}; since T_r−s = T_{r+1}, the new vector w_{r+1} satisfies (2.3) for r+1. The cost is at most
16(N+1)^{1/2}T_r^{1/2}T_r²V_r/(σT_r(T_{r+1}V_{r+1})^{1/2}) ≤ 17(N+1)^{1/2}σ^{−1}T_rV_r^{1/4}, N ≤ 1+log_2(1/2σ)+1.
As T_r ≤ 2Λ and ΣV_r^{1/4} ≤ 2V_0^{1/4} ≤ Cη⁴, all these costs together are at most C(ln(1/η))^{1/2}η²Λ ≤ Λ.

*End.* If x_j < T_r for some j, then T_rV_r ≥ Q_r ≥ π_j(T_{r−1}−T_r) ≥ σT_r/(2m). So V_r < σ/(2m) implies x_j ≥ T_r for all j. For small η we have V_0 ≤ σ² and V_0 ≤ e^{−2}, so ln(1/V_r) = (3/2)^rln(1/V_0) ≥ (3/2)^r+ln(1/σ), and V_r < σ/(2m) if (3/2)^r > ln(2m). Let r_0 be the least such r; (3/2)^{r_0} ≤ 1.5ln(2m)+1.5 ≤ 3 ln(em), so r_0 ≤ (ln 3+ln ln(em))/ln 1.5 ≤ 2.8+2.5 ln ln(em).
Let Λ = ½(1−σ)^{−r_0}. Then T_{r_0} = 1, all levels of w_{r_0} are ≥ 1, and w_{r_0} ∈ 6ΛK. So L(K) ≤ 2^{1/2}·6Λ = 3·2^{1/2}(1−σ)^{−r_0} ≤ 3·2^{1/2}e^{2σr_0} ≤ 5(ln(em))^{5σ} for small σ, and 5σ = 550ε. ∎

## 3. Lower bound for the method

The proof of Theorem A uses of K only (1.1), one vector v after the other, and it decides about the sign of v before the next target is chosen. The following game describes all strategies of this kind for a = (1,…,1)/√m.

**Correction game CG(η,m).** ‖u‖ = (m^{−1}Σu_j²)^{1/2}. The state is x ∈ R^m, at the start x = 0. *One move:* the solver chooses β ∈ [0,∞)^m and pays c = ‖β‖. The adversary, who knows x and β, names u ∈ R^m with ‖|u|−β‖ ≤ ηc. The solver chooses the sign and replaces x by x+u or x−u. The solver has won when |x_j| ≥ 1 for all j.

All moves are allowed, also those with 0 < β_j < |x_j|, which were excluded in the level game (Proposition 4 of target duality-coefficient-problem-8).

**Theorem B.** Let 0 < η ≤ 1/2. There is c(η) > 0 such that for all m every winning strategy of the solver has worst-case total cost at least c(η)(ln m)^{η²/24}.

So Theorem A is sharp for the method, up to the constant in the exponent: with η² = 2ε the exponent is of the exact order ε. In particular (1.1) with successive corrections cannot give a bounded L(K), however small ε is.

*Proof.* Let Λ ≥ 1. We describe the adversary as long as the total cost is ≤ Λ, and show that the solver does not win, if m is large.

**Parameters.** θ = η²/64 ≤ 1/256, t_0 = 4Λ, t_k = t_0(1+θ)^{−2k}, t'_k = (1+θ)t_k, D_k = t'_k²−t_k² ≥ 2θt_k², Δ_k = t'_{k−1}−t_k = ((1+θ)³−1)t_k ∈ [3θt_k, 3.05θt_k]; n is the least k with t'_k < 1. So t_k ≥ 0.95 for k ≤ n. Let κ = θ⁵/(10³nΛ²), N_0 = m, N_k = ⌊κN_{k−1}²/m⌋ for 1 ≤ k ≤ n. We assume
(3.1) N_n ≥ C(η)(mn)^{1/2}Λ² with a sufficiently large C(η).
Call a move *small* if mc² < M_0 := 10³nθ²Λ²/η², otherwise *large*. There are at most Λ(m/M_0)^{1/2} large moves, and Σmc² ≤ (mM_0)^{1/2}Λ for all small moves together.

**Reserves.** The adversary keeps disjoint sets R_1,…,R_n with |R_k| ≤ N_k and |x_j| < t'_k for j ∈ R_k; at the start |R_k| = N_k. Let
ψ_k(y) = (t'_k²−y²)_+, Ψ_k = Σ_{j∈R_k}ψ_k(x_j).
At any time R_0 is the set of all j ∉ R_1∪…∪R_n with |x_j| ≤ t_0. Since ‖x‖ ≤ (1+η)Λ, at most 0.15m indices have |x_j| > t_0, so |R_0| ≥ 0.8m. *Aim:*
(3.2) Ψ_k ≥ ½N_kD_k−G_k, where G_k ≤ ¼N_kD_k is the sum of the losses which are called *ignored* below.
Then R_n ≠ ∅ at all times, and |x_j| < t'_n < 1 on R_n, so the solver has not won.

**The loss in one move.** Let β be given, c = ‖β‖, and E_k = Σ_{j∈R_k}min(β_j²,t'_k²). Then ΣE_k ≤ mc² and E_k ≤ min(mc²,N_kt'_k²) ≤ (N_km)^{1/2}t'_kc. For j ∈ R_k the adversary takes |u_j| = β_j exactly. Since ψ_k(y) ≥ t'_k²−y² and ψ_k ≥ 0, ½(ψ_k(x_j+β_j)+ψ_k(x_j−β_j)) ≥ ψ_k(x_j)−min(β_j²,t'_k²). He chooses the signs of the u_j, j ∈ R_k, one after the other such that the differences ½(ψ_k(x_j+u_j)−ψ_k(x_j−u_j)) have a sum of absolute value at most the largest of them; as ψ_k has the Lipschitz constant 2t'_k, this is at most 2t'_kmax_jβ_j ≤ 2t'_km^{1/2}c. So for both signs of the solver Ψ_k decreases by at most E_k+2t'_km^{1/2}c. Then the indices with |x_j| ≥ t'_k leave R_k (ψ_k = 0 there).

**Ignored losses.** (i) The terms 2t'_km^{1/2}c; their sum is ≤ 2t'_km^{1/2}Λ. (ii) The E_k of the small moves; their sum is ≤ (mM_0)^{1/2}Λ. (iii) The losses of R_{k−1} as a supply, see below. By (3.1) and D_k ≥ 1.8θ, (i) and (ii) together are at most ⅛N_kD_k. In a small move the adversary takes |u_j| = β_j for all j and does nothing else.

**Answer to a large move.** For every k let l_k = ⌈2E_k/D_k⌉. He takes 2l_k indices from a supply (see below), removes them from it and divides them into two sets A_k, B_k of l_k elements. If |x_j| > t_k for such an index, he takes u_j = −sgn(x_j)(|x_j|−t_k) on A_k and u_j = sgn(x_j)(|x_j|−t_k) on B_k; if |x_j| ≤ t_k, he takes u_j = 0. For all other j outside the reserves |u_j| = β_j. So for each sign of the solver one of the sets A_k, B_k arrives at levels ≤ t_k. As long as Ψ_k < ½N_kD_k−G_k, he puts an index that has arrived into R_k, and if |R_k| = N_k, he first removes from R_k the index with the smallest ψ_k(x_j), which is then < ½D_k. Each such step increases Ψ_k by at least ½D_k, since ψ_k ≥ D_k at levels ≤ t_k. By (3.2) before the move, l_k steps are enough to restore (3.2).

**Supply, normal case.** For k ≥ 2 the supply is the set of j ∈ R_{k−1} with β_j ≤ Δ_k, if it has at least 2l_k elements; for k = 1 the same with R_0. There |x_j| ≤ t'_{k−1}, so |u_j| ≤ Δ_k and ||u_j|−β_j| ≤ Δ_k. As Δ_k² ≤ 9.31θ²t_k² ≤ 4.7θD_k, all normal cases of the move contribute to Σ_j(|u_j|−β_j)² at most
Σ_k2(2E_k/D_k+1)Δ_k² ≤ 19θΣE_k+2n·9.31θ²t_0² ≤ (0.3+0.3)η²mc²,
because θ = η²/64, t_0² = 16Λ² and mc² ≥ M_0.

**Supply, exceptional case.** By (3.2) |R_{k−1}| ≥ Ψ_{k−1}/t'_{k−1}² ≥ ¼N_{k−1}D_{k−1}/t'_{k−1}² ≥ 0.49θN_{k−1} for k ≥ 2, and |R_0| ≥ 0.8N_0. Moreover l_k ≤ 2N_kt'_k²/D_k+1 ≤ 1.1N_k/θ, and N_k ≤ κN_{k−1}; so 2l_k ≤ 0.01θN_{k−1}. If the normal case is impossible for k, then at least 0.48θN_{k−1} indices have β_j > Δ_k ≥ 3θt_k. Hence mc² ≥ 3.8θ³N_{k−1}. In this case the supply is the set of j ∈ R_0 with β_j ≤ t_0; at most mc²/t_0² ≤ m/16 indices have β_j > t_0, so this set has more than m/2 elements, enough for all k. Now |u_j| ≤ t_0 and ||u_j|−β_j| ≤ t_0 = 4Λ, and the contribution of k to Σ(|u_j|−β_j)² is at most
2l_k·16Λ² ≤ 36N_kΛ²/θ ≤ 36κN_{k−1}Λ²/θ ≤ θ⁴N_{k−1}/n ≤ η²mc²/(4n).
All exceptional cases of a move contribute at most ¼η²mc². With the normal cases we get Σ_j(|u_j|−β_j)² ≤ 0.85η²mc². So u is admissible.

**The loss of R_{k−1} as a supply.** By the bounds for E_k and for the number of large moves, at most
Σ_{large}2l_k ≤ 4(N_km)^{1/2}t'_kΛ/D_k+2Λ(m/M_0)^{1/2} ≤ 2.2κ^{1/2}ΛN_{k−1}/θ+(m/n)^{1/2}/θ ≤ 0.02θN_{k−1}
indices are taken from R_{k−1} during the whole game (by the choice of κ and by (3.1)). Each of them lowers Ψ_{k−1} by at most t'_{k−1}² ≤ 0.51D_{k−1}/θ. So this loss is at most 0.02N_{k−1}D_{k−1}, and with (i), (ii) G_k ≤ ¼N_kD_k for all k. This proves (3.2) for the whole game.

**The size of m.** Let p_k = N_k/m. As long as κN_{k−1}²/m ≥ 1 we have p_k ≥ κp_{k−1}²/2, hence ln(1/p_n) ≤ 2^nln(2/κ). So (3.1) holds if ½ln m ≥ 2^nln(2/κ)+ln(C(η)n^{1/2}Λ²). Here n ≤ 1+ln(5Λ)/(2ln(1+θ)), so 2^n ≤ 2(5Λ)^{22.3/η²}, and ln(2/κ) ≤ C'(η)(1+ln Λ). Hence ln m ≥ C''(η)Λ^{23.5/η²} is enough. So if a strategy wins with total cost ≤ Λ against every adversary, then ln m < C''(η)Λ^{23.5/η²}, that is Λ ≥ c(η)(ln m)^{η²/23.5}. (The restriction Λ ≥ 1 is harmless: a win needs ‖x‖ ≥ 1, hence a cost ≥ 1/(1+η); for bounded ln m the claim follows from this.) ∎

**Remarks.** 1. Theorem B is a statement about the method, not about L(K): it is not known that one convex body K can give all these answers. In the game the adversary sees the state x; a body K sees only the target b. 2. The game does not describe strategies that ask for several vectors v^1, v^2, … first and choose the coefficients of Σt_iv^i at the end, nor averages of vectors with equal signs on the target set. By Theorem B exactly such strategies are needed for a bounded L(K).

## 4. log* m vectors are enough

Let log*(m) be the number of times the logarithm has to be applied to m until the result is ≤ 1.

**Theorem C.** Let 0 < c ≤ 1 and 0 < δ ≤ 1. There is C(c,δ) such that for all m, all K with d(K) ≥ c and all a ≥ 0 with |a| ≤ 1 there are k ≤ log*(m)+C(c,δ) and vectors v^1 ∈ C(c,δ)K, v^i ∈ δ2^{−i}K (2 ≤ i ≤ k), with
max_{i≤k}|v^i_j| ≥ a_j for all j ≤ m.

So the difficulty of FD-Q3 is not to reach every coordinate at a bounded cost, but to add the corrections without destroying what has been reached. (For k = 1 this would be FD-Q3.)

*Proof.* We use Theorem B of target duality-coefficient-problem-7 with z = 0: there is A = Cc^{−6} ≥ 1 such that for a' ≥ 0, |a'| ≤ 1 and 0 < W ≤ 1 some v ∈ A ln(e/W)K satisfies Σ{a'_j² : |v_j| < a'_j} ≤ W. We may assume |a| ≤ 2 and a_j² ≥ 1/m for all j (replace a_j by max(a_j,m^{−1/2})); applying the statement to a/2 we have it for |a| ≤ 2 with 2A in place of A and 4W in place of W; we write again A and W.
Let V_1 ∈ (0,1) be small, depending on c and δ. The statement gives v^1 ∈ A ln(e/V_1)K such that U_1 = {j : |v^1_j| < a_j} has Σ_{U_1}a_j² ≤ V_1. Suppose that U_i with Σ_{U_i}a_j² ≤ V_i is constructed. We apply the statement to a' = V_i^{−1/2}a1_{U_i} and W_i ∈ (0,1] with A ln(e/W_i) = δ2^{−i−1}V_i^{−1/2}, which is possible if the right side is ≥ A. We multiply the vector by V_i^{1/2} and get v^{i+1} ∈ δ2^{−i−1}K such that U_{i+1} = {j ∈ U_i : |v^{i+1}_j| < a_j} satisfies Σ_{U_{i+1}}a_j² ≤ V_iW_i ≤ W_i =: V_{i+1}. Let y_i = ln(1/V_i). Then
y_{i+1} = δ2^{−i−1}e^{y_i/2}/A−1.
If y_1 ≥ C_1(c,δ), then by induction y_i ≥ C_1+4i, the right side of the equation for W_i is ≥ A, and y_{i+1} ≥ e^{y_i/4}. So y_i ≥ 2 ln m, that is V_i < 1/m and U_i = ∅, after at most log*(m)+C(c,δ) steps. ∎

## 5. Structural facts for the next step

**Proposition 5 (random signs are almost admissible).** For every τ ∈ (0,1) there are ε(τ) > 0 and C(τ) < ∞ such that for all m, all K with d(K) ≥ 1−ε(τ), all J ⊂ {1,…,m} and b = |J|^{−1/2}1_J
E dist(eb, C(τ)K) ≤ τ, where e = (e_j) are independent random signs and eb = (e_jb_j).
So there is f: {−1,1}^J → C(τ)K with E|f(e)−eb|² ≤ τ.

((1.1) gives for b one pair ±s of sign vectors with dist(sb,K) ≤ η. The proposition says that then almost all sign vectors are admissible at the price of a constant, and with an error as small as we like.)

*Proof.* We use the theorem of Elton in the form of Pajor, Talagrand (Invent. Math. 107 (1992)) and Mendelson and Vershynin (Invent. Math. 152 (2003)): for every δ > 0 there are α, γ > 0 such that, if 𝒯 ⊂ [−1,1]^n and E sup_{t∈𝒯}|Σe_jt_j| ≥ δn, then there are S ⊂ {1,…,n}, |S| ≥ γn, and numbers r_j such that for every s ∈ {−1,1}^S some t ∈ 𝒯 has t_j ≥ r_j+α if s_j = 1 and t_j ≤ r_j−α if s_j = −1 (j ∈ S).
Let h_K(z) = max_{v∈K}⟨v,z⟩, C ≥ 1, 𝒵 = {z : |z| ≤ 1, h_K(z) ≤ 1/C} and h_𝒵(x) = max_{z∈𝒵}⟨z,x⟩. For |x| ≤ 1 we have dist(x,CK) = max_{|z|≤1}(⟨z,x⟩−Ch_K(z)); if this is positive, the maximal z satisfies Ch_K(z) ≤ 1. So dist(x,CK) ≤ h_𝒵(x), and it is enough to show Eh_𝒵(eb) ≤ τ.
Suppose that Eh_𝒵(eb) > τ. Let n = |J| and T = {(n^{1/2}z_j)_{j∈J} : z ∈ 𝒵}; T is convex and symmetric, |t|² ≤ n for t ∈ T, and E sup_TΣe_jt_j > τn. Let t' be the vector with t'_j = max(−M,min(M,t_j)), M = 2/τ. Since Σ|t_j−t'_j| ≤ Σt_j²/M ≤ τn/2, the class {t'/M : t ∈ T} satisfies the hypothesis of the theorem with δ = τ²/4. Let α, γ, S, r_j be as in the theorem. Since the class has values in [−1,1], −1 ≤ r_j−α < 1 and −1 < r_j+α ≤ 1; so for every s ∈ {−1,1}^S there is t^s ∈ T with t^s_j ≥ M(r_j+α) if s_j = 1 and t^s_j ≤ M(r_j−α) if s_j = −1. Then ½(t^s−t^{−s}) ∈ T has s_jt_j ≥ Mα on S. So for every s there is z ∈ 𝒵 with s_jz_j ≥ Mαn^{−1/2} for j ∈ S.
Apply (1.1) to |S|^{−1/2}1_S: there is v ∈ K with ||v|−|S|^{−1/2}1_S| ≤ η. Let s_j = sgn v_j on S and z as above. Then 1/C ≥ ⟨v,z⟩ ≥ |S|^{−1/2}Σ_Ss_jz_j−η ≥ Mαγ^{1/2}−η. This is false if η and 1/C are smaller than ½Mαγ^{1/2}, a number that depends only on τ. ∎

**Proposition 6 (the noise can be made linear).** Let f: {−1,1}^J → ΛK be odd and f(e) = Σ_{S}e_Sf_S its Walsh expansion (e_S = Π_{j∈S}e_j). For 0 < ρ ≤ 1 the function f^ρ(e) = Σ_Sρ^{|S|}e_Sf_S has values in ΛK, and
f^ρ(e) = ρΣ_je_jf_{{j}}+r(e), E|r|² ≤ ρ^6Λ².
*Proof.* f^ρ(e) = Ef(ee'), where the e'_j are independent signs with mean ρ. Only odd |S| occur, and Σ_{|S|≥3}ρ^{2|S|}|f_S|² ≤ ρ^6E|f|² ≤ ρ^6Λ². ∎
(So for every b one can have own signals of size b_j at the cost Λ/ρ, a linear noise Σe_jf_{{j}}, and a non-linear noise which is smaller by the factor ρ².)

**Proposition 7 (compositions, and a tensor power principle).** (a) Let K_1 ⊂ B_2^{m_1}, K_2 ⊂ B_2^{m_2} be compact, convex and symmetric, and let K_1∘K_2 be the convex hull of all matrices (u_jw^j_k)_{j≤m_1,k≤m_2} with u ∈ K_1 and w^1,…,w^{m_1} ∈ K_2. Then K_1∘K_2 ⊂ B_2^{m_1m_2} and d(K_1∘K_2) ≥ d(K_1)d(K_2).
(b) Let K_0 be a body, and suppose that for numbers q, κ, α ∈ (0,1], A ≥ 1 and all n ≥ 1 there are bodies K^{(n)} ⊂ B_2^{m_n} with ln(em_n) ≤ A^n, d(K^{(n)}) ≥ q^n, L(K^{(n)}) ≥ (κL(K_0)^α)^n. Then L(K_0) ≤ (Aq^{−6}/κ)^{1/α}.
*Proof.* (a) Σ_{j,k}u_j²|w^j_k|² ≤ Σu_j² ≤ 1. For b = (b_{jk}) ≥ 0 let β_j = (Σ_kb_{jk}²)^{1/2}. Choose w^j ∈ K_2 with Σ_kb_{jk}|w^j_k| ≥ d(K_2)β_j and u ∈ K_1 with Σβ_j|u_j| ≥ d(K_1)|β|. Then Σb_{jk}|u_jw^j_k| ≥ d(K_1)d(K_2)|b|.
(b) By Theorem B of target duality-coefficient-problem-7, L(K) ≤ Cd(K)^{−6}ln(em) for all K ⊂ B_2^m. So (κL(K_0)^α)^n ≤ Cq^{−6n}A^n; take n-th roots and let n → ∞. ∎

So FD-Q3 would follow from *any* construction that multiplies large values of L (up to a constant factor and a power) and loses at most a constant factor in d in every step; the dimension may even grow like exp(A^n). The composition in (a) does not have this property: a row of K_1∘K_2 sees only Σ_tc_t|u^t_j|, the signs of u are lost, and L(K_1∘K_2) ≥ L(K_2) is all we get. If one composes along a linear functional ℓ on K_2 with ℓ = 1 on all answers w (so that the row remembers u_j), then L is multiplicative as long as vectors w with |w_k| ≥ a_k for all k and small |ℓ(w)| cost more than the unconditional norm of the answers u in K_1; since such w exist with norm ≤ C ln(em_2), this needs ln m_2 ≥ c·(that norm), and no contradiction to the logarithmic bound arises.

## 6. What remains

1. *Near isometry.* Is L(K) ≤ C for d(K) ≥ 1−ε_0? By Theorems A and B the method of successive corrections gives exactly (ln m)^{Θ(ε)}. The adversary of Theorem B, and the refined one that wins against every variant of the method which I tried, uses a *reservoir*: at an early stage the errors bring a set of mass M close to the critical level, later this set is dropped in portions of mass V ≤ M², and each portion has to be repaired by a new vector, at the total cost (M/V)V^{1/2} ≥ 1. A bounded L(K) needs an argument that treats all portions by one vector. For a fixed target 1_R (R the reservoir) this is possible: Theorem B of target 7 repairs R up to a part of mass V at the cost M^{1/2}ln(M/V) ≪ 1. The difficulty is that each new vector also damages other coordinates.
2. *What a body can do and the game adversary cannot.* The errors of v(b) depend on b only. If the solver keeps the exact levels secret (random margins, several independent copies treated by one vector), the body can aim only at coordinates whose *law* is dangerous. This weakens the adversary, but reservoirs of coordinates that are dangerous with a small probability remain; I did not get a bounded loss in this way. [heuristic] For a linear noise with bounded operator norm (Proposition 6, after the few directions with a large gain have been projected out) relative entropy limits what a body can know about earlier noises: if later targets carry the information I about a Gaussian vector g, the law of g is shifted by at most (2I)^{1/2} in the Euclidean norm (Talagrand), so all levels together are shifted by O(I) in the square of the norm. This looks like the right tool for K-convex bodies; the non-linear part of the noise ("codebooks", where a lost set identifies the whole state) is not covered.
3. *General d(K) ≥ c.* By Proposition 6 the non-linear part of the noise can be made small, by the bounds of target 7 the linear part has an energy C(c) times the energy of the signal. For a purely linear noise and one target set there is no loss (Bang's lemma; or minimize Σa_j²φ(level_j) for the function φ of target 7, 4.11). So the problem is the interaction of the noises of different targets b.
