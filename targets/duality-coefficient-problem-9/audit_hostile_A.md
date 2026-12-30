Curated by Paata Ivanisvili

# Hostile audit: duality-coefficient-problem-9 (Theorems A, B, C; Propositions 5, 6, 7; N141, FD-Q3)

STATUS: FINAL, 2:19 AM PT, 30 December 2026; started 2:09 AM PT, 30 December 2026. Audited text: `n141_A9_audit_version.md`, md5 42115041ffc12b02d50d15c92ea325c5 (constructor A).

## 1. Verdicts
| Claim | Verdict |
|---|---|
| Theorem A, L(K) ≤ 5(ln(em))^{550ε} | **VALID** |
| Theorem B, lower bound c(η)(ln m)^{η²/24} for the correction game | **VALID** |
| Theorem C, log*(m)+C vectors | **VALID**, given Theorem B of target 7 (one constant, Issue 3) |
| Proposition 5 | **VALID** |
| Proposition 6 | **VALID** |
| Proposition 7 (a), (b) | **VALID** (one word on the constants, Issue 4) |

## 2. Steps
### Theorem A
| Step | What I recomputed | Result |
|---|---|---|
| Lemma 2.1, the process | 2^N s < T ≤ 2^{N+1}s; B_j ≥ 2^p s is kept, since min(T, 2B_j+…) ≥ 2^{p+1}s for p < N; U_{N+1} = ∅ | correct |
| energy | ½h(2B) = h(B)−B²; h' ≤ 9T on [0,T]; h(T/2) = 4.25T² ≥ 4T²; 20.25/8 = 2.53; 2.54/55 = 0.046; (4/3)·1.1034 = 1.471 | correct |
| D_T | φ−u² is concave (kink at 0 has the right sign); 13.5/55 = 0.2455 < ¼; 3.7/16 < ¼ | correct |
| Lemma 2.2 | decrease ≥ ½sV and ≥ λR_i | correct |
| start | thresholds 4−i/4, both cases j ∈ S_i and j ∉ S_i need an error > Λ/4; 64·16 = 1024 | correct |
| descent | D_{T_r} ≤ T_rQ_r; cost 16(N+1)^{1/2}σ^{−1}(1−σ)^{−1/2}T_rV_r^{1/4}; V_0^{1/4} = O(η⁴) against σ^{−1} = O(η^{−2}) | correct |
| end | T_{r−1}−T_r ≥ σT_r; 2.71+2.47 ln ln(em); 2·2.5σ = 550ε; m = 1 included | correct |

### Theorem B
| Step | What I recomputed | Result |
|---|---|---|
| parameters | t_n ≥ (1+θ)^{−3} ≥ 0.988; N_k ≤ κN_{k−1}; ΣN_k ≤ 2κm; order: η → θ → Λ → n → κ → m | consistent |
| small and large moves | number of large moves ≤ Λ(m/M_0)^{1/2}; Σ_small mc² ≤ (mM_0)^{1/2}Λ | correct, also for infinitely many moves |
| |R_0| ≥ 0.8m | ‖x‖ ≤ (1+η)Λ, (1.5)²/16 = 0.141 | correct |
| loss of Ψ_k | mean loss ≤ min(β_j²,t'_k²); balancing of the signs: greedy choice, each term ≤ 2t'_kβ_j ≤ 2t'_km^{1/2}c | correct for both signs of the solver |
| refilling | arrival at a level ≤ t_k gives ψ_k ≥ D_k; the smallest ψ_k in a full R_k with Ψ_k < ½N_kD_k is < ½D_k; l_k·½D_k ≥ E_k | correct |
| normal supply | both |u_j| and β_j lie in [0,Δ_k]; 4·4.7θ ≤ 19θ ≤ 0.3η²; 2·9.31·16 = 298 ≤ 300 | correct |
| exceptional supply | ¼D/t'² ≥ 0.497θ; 2l_k ≤ 2.2κN_{k−1}/θ; mc² ≥ 0.48·9·0.9θ³N_{k−1}; 36κΛ²/θ = 0.036θ⁴/n ≤ ¼·3.8·64θ⁴/n | correct |
| loss as supply | t'_k/D_k ≤ 0.53/θ, (N_km)^{1/2} ≤ κ^{1/2}N_{k−1}; first part ≤ 0.0044θN_{k−1}, second by (3.1) | correct |
| size of m | ln(1/p_n) ≤ 2^n ln(2/κ); ln 2/(2·0.998θ) = 22.2/η²; the logarithms fit into Λ^{1.2/η²} | correct |

### Theorem C
| Step | What I recomputed | Result |
|---|---|---|
| quotation | Theorem B of target 7 as stated there (`constructor_A.md` of target 7, Section 2): z_j arbitrary, 0 < V ≤ 1, Cc^{−6}ln(e/V) | quoted correctly; its proof was audited in target 7, I did not check it again |
| normalization | max(a_j,m^{−1/2}) has norm ≤ 2^{1/2}; scaling by 2: constant 2(1+ln 4)A instead of 2A | correct after the change of the constant (Issue 3) |
| step i → i+1 | a' = V_i^{−1/2}a1_{U_i}, |a'| ≤ 1; V_i^{1/2}·A ln(e/W_i) = δ2^{−i−1}; Σ_{U_{i+1}}a_j² ≤ V_iW_i ≤ W_i | correct |
| recursion | y_{i+1} = δ2^{−i−1}e^{y_i/2}/A−1 ≥ e^{y_i/4} if y_i ≥ C_1+4(i−1); e^{y/4} ≥ y+4 | correct |
| number of steps | y = 4(z+ln 8): z_{i+1} ≥ e^{z_i}, so log*(m)+C steps up to 2 ln m; V_i < 1/m gives U_i = ∅ | correct |

### Propositions 5, 6, 7
| Step | What I recomputed | Result |
|---|---|---|
| 5: duality | dist(x,CK) = max_{|z|≤1}(⟨z,x⟩−Ch_K(z)); a positive value forces Ch_K(z) < ⟨z,x⟩ ≤ 1 | correct |
| 5: truncation | Σ|t_j−t'_j| ≤ n/M = τn/2; δ = τ²/4; from t'^s back to t^s because −1 < r_j+α and r_j−α < 1 | correct |
| 5: Elton's theorem for classes | follows from Dudley's integral and the entropy bound of Mendelson and Vershynin (N(t) ≤ (2/t)^{C·v(ct)}), S = a set shattered with a gap; α, γ depend on δ only | the quoted form is correct |
| 5: conclusion | ½(t^s−t^{−s}) ∈ T has s_jt_j ≥ Mα on S; ⟨v,z⟩ ≥ Mα(|S|/n)^{1/2}−η | correct |
| 6 | f^ρ(e) = E f(ee') ∈ ΛK; f odd: only odd |S|; Σ_{|S|≥3}ρ^{2|S|}|f_S|² ≤ ρ^6Λ² | correct |
| 7(a) | compact, symmetric, |·| ≤ 1; the two choices w^j, u for β_j = |b_{j·}| | correct |
| 7(b) | (κL^α)^n ≤ Cq^{−6n}A^n, n-th root | correct; for FD-Q3 the numbers q, κ, α, A must depend on d(K_0) only |

## 3. Issues
**Fatal:** none.

**Issue 1 (to be fixed, one formula). "Theorem A is sharp for the method".** In the game CG(η,m) the solver must choose the sign when he does not know the later answers. The proof of Lemma 2.1 takes the best of all sign sequences ("some choice of the signs is at least as good"); this uses the answers to all later corrections. For a body this is allowed, but for the sentence after Theorem B the upper bound must be a strategy in the game. It is one. *Add after Lemma 2.1:*
> *Remark.* The signs can be chosen one after the other. Let c_p = Π_{q=p}^{N}(1+0.047·2^{−q}) ≤ 1.1, μ = s/(118T) and
> P_p = Σ_{j∉U_p}π_j(T−x_j)_+² + (4/3)(η²+μ)c_pH_p + λΣ_{q<p}Z_q^{1/2} + (N+1−p)λ²/(4μ).
> By (2.1), by the estimate for D_T and by λZ_p^{1/2} ≤ μZ_p+λ²/(4μ) we have E_pP_{p+1} ≤ P_p. So for one of the two signs P_{p+1} ≤ P_p, and P is known when the sign is chosen. As P_{N+1} = D_T(w')+λR and P_0 ≤ D_T(w)−sY+13.5TY(η²+μ)+0.116sY ≤ D_T(w)−½sY, the lemma follows with this choice. Hence the proof of Theorem A is a strategy in the game of Section 3: for η² = 2ε the solver wins CG(η,m) with the cost 5(ln(em))^{550ε}.

(Check: (4/3)·1.1·9 = 13.2 ≤ 13.5; 13.5/55 = 0.2455, 13.5/118 = 0.1144, 118/1024 = 0.1152; the sum is 0.475 < ½.) The stage lemma of `n141_E_blind_reconstruction.md` is a strategy in the game as it stands.

**Issue 2 (cosmetic). Theorem B, two supplies from R_0.** The supply for k = 1 and all exceptional supplies are taken from R_0. *Add after "enough for all k":* "(the sets for different k are chosen disjoint, first the one for k = 1; together they have at most Σ_k2.2N_k/θ ≤ 0.01θm elements)".

**Issue 3 (cosmetic). Theorem C.** *Replace "with 2A in place of A and 4W in place of W; we write again A and W" by* "with the bound 2A ln(4e/W) ≤ 2(1+ln 4)A ln(e/W); we write again A for 2(1+ln 4)A". In the induction write y_i ≥ C_1+4(i−1).

**Issue 4 (cosmetic). Proposition 7(b).** *Add:* "FD-Q3 follows if for every K_0 such bodies exist with q, κ, α, A that depend only on d(K_0)."

**Issue 5 (cosmetic). Proposition 5.** "Let s_j = sgn v_j (s_j = 1 if v_j = 0)".

## 4. The points that decide the validity (own derivation)
**(a) Theorem A, convergence of the energies of one attack.** An unfinished index with the deficit B < T/2 gets β = B. One sign finishes it, the other doubles B (up to |δ|). The energy that is still to be paid for the deficit B is therefore a function h with h(B) ≥ B²+½h(2B), up to B ≈ T, where one last step of the size ≤ 2T is needed. The solution is h(B) ≈ 9TB−B²: a deficit B costs the energy ≈ TB, not B² (martingale). The sum over the steps is ≈ 9TY, *not* 9TY·(N+1); this removes the factor ln(1/ε) of the earlier version. The errors have the energy 2ε·13.5TY, and this is < ¼sY as soon as s > 108εT. This is exactly the loss of order ε in the level per stage. I agree with every line.

**(b) Theorem B, the budget of the adversary.** Let one move have the energy mc². (i) The losses of all R_k together are ≤ mc² (each index lies in one R_k), and random signs keep this for both choices of the solver, up to max_j. (ii) To restore a loss E_k he needs l_k ≈ 2E_k/D_k indices, D_k ≈ 2θt_k², each moved over a distance ≤ Δ_k ≈ 3θt_k. This costs (2E_k/D_k)·2Δ_k² ≈ 18θE_k. Since θ = η²/64, this is < 0.3η²E_k: *the energy for the refilling is a small part of the error that is allowed.* (iii) Rounding up costs 2Δ_k² per level; this is paid because a move is "large" (mc² ≥ M_0); small moves need no answer, because their total loss is ≤ (mM_0)^{1/2}Λ ≪ N_nD_n. (iv) The reserve R_{k−1} loses at most Σ2l_k ≤ C(N_km)^{1/2}Λ/θ indices, by Cauchy–Schwarz for E_k ≤ min(mc²,N_kt'_k²). This is ≪ N_{k−1} if N_k ≪ N_{k−1}²/(mΛ²). So the masses may fall like p_k ≈ κp_{k−1}², and there are ≈ log_2 ln m levels. (v) If the solver lifts most of R_{k−1} in the same move, the move has so much energy that the adversary can take the indices from R_0 at the full price t_0² each. I looked for a hole at each of these points (many equal moves, infinitely many small moves, one huge move, moves with β_j < |x_j|, signs chosen by the solver after he has seen u) and found none.

**(c) Theorem C** uses the exceptional mass only: V → exp(−δ2^{−i}V^{−1/2}/A) for a vector of the norm δ2^{−i}. The vectors are *not* added, so nothing can be damaged. The statement says nothing about Σ±v^i.

**(d) Proposition 5, the quoted theorem.** Mendelson and Vershynin, Theorem 1: N(A,t,L_2(μ)) ≤ (2/t)^{K·vc(A,ct)} for every class A of functions bounded by 1 (no convexity). If no set of γn points is cδ'-shattered by 𝒯 ⊂ [−1,1]^n, Dudley's integral, cut off at δ', gives E sup_{𝒯}|Σe_jt_j| ≤ Cn(γ^{1/2}+δ') < δn for δ' = δ/(4C), γ = (δ/4C)². So the form used in the text holds, with α = cδ'/2 and r_j = h(j)+α. (I looked at the source for Theorem 1; the sentence about Talagrand's paper I did not check.)

## 5. Comparison of the three proofs of the bound (ln(em))^{Cε}
| Text | Bound | Length, tools |
|---|---|---|
| (B) blind reconstruction | 8(ln(em))^{153ε}, bodies | one potential, one sign per step; shortest stage |
| Theorem E⁺ of `n141_E_audit_hostile.md` | (1+Cε^{1/4})(ln(em))^{960ε}, all Banach spaces, version with a_j-dependent levels | random walk, frozen coordinates; most general statement |
| Theorem A here | 5(ln(em))^{550ε}, bodies | doubling of the deficit, energy function h; clear start (7 corrections) and end; fits on one page |

For the paper I keep my recommendation (`n141_E_second_reader.md`, Section 5): stage lemma of (B) in the form of Lemma S, inside the frame of Theorem E⁺; exponent 170ε. From the present text I would take the start (S_1,…,S_7 with the thresholds (4−i/4)Λ; cost 5Λ) for the version with bodies, and Section 3, which exists nowhere else. With Lemma S the upper and the lower bound of Section 3 speak about the same game without the remark of Issue 1.

## 6. The question of the sheet
None of the results decides FD-Q3, N141 or N142, and the text says so. Theorem A gives a bound that still depends on m. Theorem B is a statement about one method; the remark after it (the adversary sees x, a body sees only b) is essential and must stay next to the theorem. Theorem C and Proposition 7 are reductions: the first shows that covering is cheap and only the addition is difficult, the second that any multiplicative composition would prove FD-Q3. Open: L(K) ≤ φ(d(K)), also for d(K) ≥ 1−ε.

## 7. Novelty and credit
Short search (balancing games, plank problems, Elton's theorem): the correction game belongs to the family of balancing games of Spencer (J. Combin. Theory Ser. B 23 (1977) 68–74), where a vector is named and the opponent chooses the sign; there the names of the vectors are free and the sums shall stay small. I found no paper with an approximate answer |u| ≈ β and the aim |x_j| ≥ 1, so Theorem B seems to be new; Spencer's paper should be cited. Theorem C is a short consequence of the logarithmic bound of target 7; Proposition 5 is an application of the theorems of Elton, Talagrand, Mendelson and Vershynin, new in this context as far as I can see; Proposition 7(b) is the usual tensor power argument. The credit for the exponent Cε is stated correctly (three independent proofs).

**Not checked:** the proof of Theorem B of target 7; the heuristic remarks in Section 6 and in the last paragraph of Section 5 of the text (they are marked as such or carry no claim). No numerics were needed.
