Curated by Paata Ivanisvili

*Status words in this file ("unchecked", "being checked", "sketch") are those of the time of writing. For every result that `report.md` names, the status given there is the valid one.*

# N138 (the inequality of McGehee, Pigno and Smith on an interval of length exactly 1): runs in changing cosets with gaps in arbitrary order; a general criterion

Own derivation of this search (reader of batch D), 29 December 2026, 17:22 PT; not found in the literature. **Status:** the coordinator of the search derived every step again (29 December, 17:26 PT); a hostile check by a third reader, who derived every line again (17:38 PT), found no gap in Lemma 1, Theorem Q, Lemma 2 and Theorem R. His five remarks on the wording are at the end of this file. Not audited by the project.


Notation of `notes_J.md`: I = [−½,½], e(x) = e^{2πix}, f = Σ_{λ∈Λ}a_λe(λ·), r(λ) = rank of λ in Λ, Ĝ(x) = ∫_IG(t)e(xt)dt; ‖x‖ = distance from x to ℤ for real x. "Lemma M" and "Theorem P" are in Part I of `notes_J.md`; "item (v)" and the function (2) of McGehee, Pigno and Smith are on the sheet N138.

**Theorem R.** For B ≥ 1 and 0 < η ≤ ½ there is c(B,η) > 0 with the following property. Let Λ = Γ_1∪…∪Γ_n be 1-separated, Γ_i = p_i+{0,…,L_i−1}, Γ_1 < Γ_2 < …, L ≤ L_i ≤ BL for some L ≥ 1, and ‖p_{i+1}−p_i‖ ≥ η for all i. Then ∫_I|f(t)|dt ≥ c(B,η)Σ_λ|a_λ|/r(λ) for all a.

- *First open case of the sheet, completely:* n runs of L consecutive elements, alternately in ℤ and ½+ℤ, **all gaps, any size, any order** (B = 1, η = ½): an absolute constant.
- Second case (gaps ≡ 2/3 mod 1) also with gaps in any order (η = 1/3).

**The idea.** By Theorem P the scales can be added if multiplication by e(mPt) maps zeros to zeros. Without a period this is replaced by a decomposition in time *and* frequency. Take windows of width 1/K with K = K_0L. (a) In a fixed window (fixed time) the inequality of McGehee, Pigno and Smith is applied to the local Fourier transform; this adds the scales, and it costs nothing, since the windows are disjoint in the mean. (b) At a fixed frequency ξ the local Fourier transform is, as a function of the position t of the window, again a sum Σ_λb_λe(λt) over Λ, b_λ = a_λφ̂((ξ−λ)/K). So Mordell's functions recover the a_λ. The windows must stay inside I, so the ends of I are lost; but Mordell's functions are small near ±½ on the scale 1/L, because the runs lie in different cosets. (For Λ ⊂ ℤ they are not, and this method says nothing.)

---

## 1. Mordell's functions near the end points

**Lemma 1.** Let Λ be finite and 1-separated, … < λ_{−1} < λ_0 = 0 < λ_1 < …. Let μ_0 = 0, let μ_r be any integer in (λ_{r−1},λ_r] for r > 0 and any integer in [λ_r,λ_{r+1}) for r < 0. For ρ > 0 let
 Π(ρ) = ∏_{r≠0}[(1+ρ²/λ_r²)/(1+ρ²/μ_r²)]^{1/2} ≤ 1.
There is G ∈ L^∞(I) with ‖G‖_∞ ≤ 2, Ĝ(0) = 1, Ĝ(λ_r) = 0 for r ≠ 0, and |G(±(½−s))| ≤ 5Π(ρ)+2πρs for all ρ > 0, 0 ≤ s ≤ ½.

*Proof.* The proof of Lemma M uses only that μ_r is in these intervals. So G(t) = A_0^{−1}Σ_s(−1)^{μ_s}A_se(−μ_st), A_0 ≥ 1, A_s ≤ 0 for s ≠ 0, ΣA_s = 1. Put ν_s = |A_s|/A_0 (s ≠ 0); Σν_s = 1−1/A_0. Then R(x)/A_0 = 1/x−Σν_s/(x−μ_s), hence
 xR(x)/A_0 = 1/A_0+Σ_sν_sμ_s/(μ_s−x).
At x = iρ the real part of the right side is 1/A_0+Σν_sμ_s²/(μ_s²+ρ²) ≥ 1/A_0+½Σ_{|μ_s|≥ρ}ν_s. The left side has the modulus ∏_{r≠0}|(iρ−λ_r)/(iρ−μ_r)||μ_r/λ_r| = Π(ρ). So
 (1) Σ_{|μ_s|≥ρ}ν_s ≤ 2Π(ρ), 1/A_0 ≤ Π(ρ).
Since (−1)^{μ}e(∓μ/2) = 1, G(±(½−s)) = 1−Σν_{s′}e(±μ_{s′}s) = 1/A_0+Σν_{s′}(1−e(±μ_{s′}s)). The terms with |μ_{s′}| ≥ ρ are at most 2ν_{s′}, the others at most 2πρsν_{s′}. ∎

(Test with random orders of the gaps 3/2, 5/2, L = 10 and 40, `lemMplus.py`: (1) holds; |G(½−s)| = 1.1–1.2, 0.4–0.5, 0.14–0.16 for sL = 1, 0.1, 0.01 with 60 or 24 runs.)

## 2. Theorem Q

**Theorem Q.** There are absolute constants c_* ∈ (0,1) and C_0 with the following property. Let Λ be finite and 1-separated with the smallest element λ_1, and let K ≥ 8. Suppose that for every λ_0 ∈ Λ there is G ∈ L^∞(I) with ‖G‖_∞ ≤ 2, Ĝ(λ_0) = 1, Ĝ(λ) = 0 for the other λ ∈ Λ, and |G(t)| ≤ c_* for ½−1/K ≤ |t| ≤ ½. Let n_K(λ) be the number of the intervals [λ_1+jK,λ_1+(j+1)K), 0 ≤ j ≤ (λ−λ_1)/K, that contain an element of Λ. Then
 Σ_{λ∈Λ}|a_λ|/(K·n_K(λ)) ≤ C_0∫_I|f(t)|dt for all a.

*Proof.* Let λ_1 = 0. C denotes absolute constants.

**Step 0 (windows and cells).** Fix an even φ ∈ C_c^∞(−1,1), φ ≥ 0, ∫φ = 1; φ̂(y) = ∫φ(u)e(−yu)du is real, |φ̂| ≤ 1, φ̂(y) ≥ cos(π/4) > ½ for |y| ≤ 1/8. For real y, t let
 V(y,t) = Σ_λa_λφ̂(y−λ/K)e(λt).
Let I′ = [−½+1/K,½−1/K]. For t ∈ I′
 (2) V(y,t) = ĝ_t(y) := ∫g_t(u)e(−yu)du, g_t(u) = f(t+u/K)φ(u),
and f is used only on I. Let D ≥ 1 be an integer, to be chosen as an absolute constant. A cell [j,j+1), j ∈ ℤ, is *occupied* if it contains λ/K for some λ ∈ Λ, and *active* if an occupied cell has distance ≤ D in the index. N(y) = number of active cells with index ≤ ⌊y⌋. So N ≥ 1 on active cells and
 (3) N(y′) ≤ N(y)+|y′−y|+1.
On an occupied cell N(y) ≤ (2D+1)·(number of occupied cells with index ≤ ⌊y⌋). So it is enough to bound S below. Let
 M = ∫_{I′}∫_{active}|V(y,t)|dy/N(y) dt, S = (1/K)Σ_λ|a_λ|/N(λ/K). Both are finite.

**Step 1 (fixed frequency): S ≤ 32M.** Let λ_0 ∈ Λ and λ_0/K ≤ y ≤ λ_0/K+1/8. V(y,·) is a sum over Λ with the coefficient a_{λ_0}φ̂(y−λ_0/K) at λ_0. With the function G for λ_0
 ½|a_{λ_0}| ≤ |∫_IG(t)V(y,t)dt| ≤ 2∫_{I′}|V(y,t)|dt+c_*·(2/K)·Σ_λ|a_λ||φ̂(y−λ/K)|,
because |V(y,t)| ≤ Σ_λ|a_λ||φ̂(y−λ/K)| for every t. These y are in active cells, and N(y) ≤ 2N(λ_0/K). Multiply by 2/(K·N(λ_0/K)) ≤ 4/(K·N(y)), take the mean over y, and sum over λ_0; for given y at most K/8+1 ≤ K/4 of the λ_0 occur. This gives
 S ≤ 8∫_{active}(dy/N(y))[2∫_{I′}|V(y,t)|dt+(2c_*/K)Σ_λ|a_λ||φ̂(y−λ/K)|] ≤ 16M+16c_*C_1S, C_1 = ∫|φ̂(y)|(2+|y|)dy,
since N(λ/K) ≤ N(y)(2+|y−λ/K|) on active cells by (3). Take c_* = 1/(32C_1).

**Step 2 (fixed time).** *For t ∈ I′*
 (4) ∫_{active}|ĝ_t(y)|dy/N(y) ≤ 64κ‖g_t‖_1+∫_{not active}|ĝ_t(y)|dy/(1+N(y)), κ = 2+√2.
Let 0 ≤ θ < ½. The numbers ½ĝ_t(θ+n/2), n ∈ ℤ, are the Fourier coefficients of the function g_t(u)e(−θu) on (−1,1), continued with period 2. Let m_1 < m_2 < … < m_R be the n for which θ+n/2 is in an active cell. Every active cell contains exactly two of these points; so if θ+m_k/2 is in the N-th active cell, then k = 2N−1 or 2N. By the construction of McGehee, Pigno and Smith (sheet, proof of Theorem A, (2); unimodular factors do not change it) there is for 0 < ε ≤ 1 and unimodular ε_k a function F of period 2 with |F| ≤ 2/ε and |½∫_{−1}^1F(u)e(nu/2)du−M(n)| ≤ 4κε/(ρ(n)+1) for all n ∈ ℤ, M(m_k) = ε_k/k, M(n) = 0 otherwise, ρ(n) = #{k: m_k < n}. Pair F with g_t(u)e(−θu), with suitable ε_k:
 Σ_k|ĝ_t(θ+m_k/2)|/k ≤ (2/ε)‖g_t‖_1+4κεΣ_n|ĝ_t(θ+n/2)|/(ρ(n)+1).
Integrate over θ ∈ [0,½). On active cells 1/(2N) ≤ 1/k ≤ 1/N and ρ+1 = k; elsewhere ρ(n) = 2N. So with X, Y the two integrals in (4), ½X ≤ ε^{−1}‖g_t‖_1+4κε(X+Y). Take ε = 1/(16κ).

**Step 3 (cells that are not active): ∫_{I′}∫_{not active}|V(y,t)|dy/(1+N(y)) dt ≤ C_2D^{−2}(M+S).** Let y be in a cell that is not active. Then |y−λ/K| > D for all λ. Let δ = 1/16, χ ∈ C_c^∞(−1,1), Σ_{i∈ℤ}χ(x−i) = 1, q_i = iδ. Only the i for which [q_i−δ,q_i+δ] contains some λ/K are used. Let z ∈ [q_i,q_i+δ]. For x in this interval |z−x| ≤ 1/8, so φ̂(z−x) ≥ ½, and |y−x| ≥ ½|y−q_i|. Hence n_i(x) = φ̂(y−x)χ(x/δ−i)/φ̂(z−x) has compact support in an interval of length 2δ and derivatives up to the order 3 of size ≤ C|y−q_i|^{−4}; so n_i(x) = ∫N_i(w)e(xw)dw with |N_i(w)| ≤ C|y−q_i|^{−4}(1+|w|)^{−3}. As Σ_iχ(x/δ−i) = 1,
 V(y,t) = Σ_iΣ_λa_λφ̂(z_i−λ/K)n_i(λ/K)e(λt) = Σ_i∫N_i(w)V(z_i,t+w/K)dw.
The set (I′+w/K)∖I′ has measure ≤ |w|/K. **This is the point where the points outside of I′ are treated: there |V| is only bounded by the sum of the moduli, but the measure is as small as 1/K.** So
 ∫_{I′}|V(y,t)|dt ≤ CΣ_i|y−q_i|^{−4}[∫_{I′}|V(z_i,t)|dt+(1/K)Σ_λ|a_λ||φ̂(z_i−λ/K)|].
Take the mean over z_i ∈ [q_i,q_i+δ]; these z_i are in active cells. Multiply by 1/(1+N(y)) and integrate over y. By (3) N(q_i) ≤ (1+N(y))(1+|y−q_i|), and |y−q_i| ≥ D−δ; so the integral over y gives at most CD^{−2}/N(q_i). By (3) also N(z_i) ≤ 2N(q_i) and N(λ/K) ≤ N(q_i)(2+|q_i−λ/K|). The sum over i is therefore at most CD^{−2}(M+S).

**Conclusion.** Integrate (4) over t ∈ I′. ∫_{I′}‖g_t‖_1dt ≤ ∫φ(u)∫_{I′}|f(t+u/K)|dtdu ≤ ∫_I|f|. So M ≤ 64κ∫_I|f|+C_2D^{−2}(M+S) ≤ 64κ∫_I|f|+33C_2D^{−2}M. Choose D with 33C_2D^{−2} ≤ ½. Then M ≤ 128κ∫_I|f| and S ≤ 4096κ∫_I|f|. ∎

## 3. Runs in different cosets

**Lemma 2.** Let Λ be as in Theorem R and λ_0 ∈ Λ. There is a finite 1-separated Λ⁺ ⊃ Λ such that Lemma 1, applied to Λ⁺−λ_0 with suitable μ_r, gives Π(ρ) ≤ (1+ρ²/(BL)²)^{−γ} for all ρ ≤ L/γ′, where γ = γ(B,η) > 0, and γ′ > 0 is as small as we like (Λ⁺ depends on γ′).

*Proof.* Let λ_0 = 0 ∈ Γ_{i_0}. Add on the right many runs of ⌈L⌉ elements with gaps 3/2. Number the runs to the right of 0: run 0 is Γ_{i_0}, with the last element y_0 ≤ BL−1; run m has the first element x_m, the last element y_m and l_m = y_m−x_m+1 elements, m ≥ 1. For r > 0 let μ_r = ⌊λ_{r−1}⌋+1; for r < 0 any admissible choice. Let q(x) = 2ρ²/(x(x²+ρ²)), a decreasing function, and |J| := ∫_Jq for an interval J ⊂ (0,∞); then |[a,b]| = log(1+ρ²/a²)−log(1+ρ²/b²) and −2 log Π(ρ) ≥ Σ_{r>0}|[μ_r,λ_r]| =: T.
 (i) The first element of run m contributes at least g_m := |[y_{m−1}+1,x_m]|. The gap x_m−y_{m−1} is ≥ 1, and its distance to ℤ is ≥ η; so x_m−y_{m−1}−1 ≥ η and g_m ≥ η|[x_m,x_m+1]|, as q decreases.
 (ii) Let ϑ_m be the fractional part of the elements of run m. The other elements λ of run m have μ = λ−ϑ_m and contribute ≥ ϑ_mq(λ) ≥ ϑ_m|[λ,λ+1]|, together ≥ ϑ_m|[x_m+1,y_m+1]|.
 Call run m heavy if η/2 ≤ ϑ_m ≤ 1−η/2. Of two consecutive runs at least one is heavy, because ‖ϑ_m−ϑ_{m−1}‖ ≥ η; run 1 is heavy since ϑ_0 = 0. For a heavy run d_m := |[x_m,y_m+1]| ≤ η^{−1}g_m+2η^{−1}(contribution (ii)). For a run m ≥ 2 that is not heavy, run m−1 is heavy and lies to the left; as q decreases and l_m ≤ BL ≤ Bl_{m−1}, d_m ≤ (B+1)d_{m−1}. Hence |[y_0+1,X]| = Σ_m(g_m+d_m) ≤ C(B,η)T, X the right end of Λ⁺. The left side is ≥ log(1+ρ²/(BL)²)−log(1+ρ²/X²). ∎

*Proof of Theorem R.* Let c_* be the constant of Theorem Q. By Lemma 2 there is ρ_1 = C(B,η)L with 5Π(ρ_1) ≤ c_*/2 for all λ_0 ∈ Λ. Let K = max{8, BL, 4πρ_1/c_*} ≤ K_0L, K_0 = K_0(B,η). By Lemma 1, for s ≤ 1/K, |G(±(½−s))| ≤ c_*/2+2πρ_1/K ≤ c_*. So Theorem Q applies to Λ. A run has diameter < K and meets at most two of the intervals of length K. For λ ∈ Γ_i, i ≥ 2: n_K(λ) ≤ 2i and r(λ) ≥ (i−1)L ≥ iL/2, so K·n_K(λ) ≤ 4K_0r(λ). Hence Σ_{i≥2}Σ_{λ∈Γ_i}|a_λ|/r(λ) ≤ 4K_0C_0∫_I|f|. For Γ_1 use item (v) of the sheet. ∎

## 4. Remarks

1. *What is used of the sheet:* item (v), for the first run only, and the function of McGehee, Pigno and Smith. No L² bound for blocks, no period.
2. *What Theorem Q says in general.* For λ_0 ∈ Λ let ρ_*(λ_0) be the smallest ρ with Π(ρ) ≤ c_*/10 for a suitable choice of the μ_r. It measures up to which distance Λ looks like a full piece of λ_0+ℤ: Π(ρ) ≥ c means Σ_{0<|λ−λ_0|≤ρ}(|λ−λ_0|−|μ|)/|λ−λ_0| ≤ C. If ρ_*(λ_0) ≤ ρ_1 for all λ_0 ∈ Λ, the inequality holds with an absolute constant for all λ from the second occupied interval of length Cρ_1 on (weights 1/(K·n_K)). This contains (B1) and Theorem P up to constants, for sets with λ_j−λ_1 ≤ Qj, except for a first period without structure.
3. *What is left of the question C(1) > 0.* Only sets with elements λ of arbitrarily large rank r for which Λ looks like λ+ℤ up to a distance ≥ cr. In each dyadic block there are at most C/c such pieces. This is the situation of Theorem E (chains of long runs with geometrically growing ranks) and of (vi), and of the example λ_n = n+β log n in Part II, (B), where the hypothesis "gaps ≥ 1" is critical. A proof for all sets would have to combine Theorem Q (short scales) with the method of Theorem E (scales comparable with the rank).
4. *Where a check should start.* (a) Step 1: V(y,·) is evaluated by G on all of I, but the data are only on I′; the ends cost c_*·S. (b) Step 3, the shift t+w/K. (c) Step 2: the cells below 0 within the distance D are active; so negative frequencies need no extra argument. (d) Lemma 1, the evaluation at iρ. (e) Lemma 2 for l_m = 1 and for large gaps.

## 5. Remarks of the hostile reader (wording only), and his numerical tests

1. Lemma 2: the constant is C(B,η) = 1+2(1+B)/η, so γ can be any number < η/(2η+4(1+B)); "γ′ as small as we like" needs X ≥ C(γ′)L. Fine.
2. Theorem Q: say that S and M are finite because Λ is finite (used in both absorptions).
3. In Step 1 the function G belongs to λ_0; G_{λ_0}(t) = e(−λ_0t)·(G of Lemma 1 for Λ⁺−λ_0).
4. Step 3: "the i for which [q_i−δ,q_i+δ] contains some λ/K": for the other i all terms are 0, because χ is supported in (−1,1).
5. Where 1-separation is used: only in Lemma 1 (‖G‖ ≤ 2) and in the count K/8+1. This is consistent with Proposition B (gaps ≥ 1−B/j): there no G with norm ≤ 2 exists.

* `lemma1.py`: 60 random sets (4–15 runs, L ∈ {1,2,5,10,20}, B ≤ 3, gaps from {3/2, 5/2, 7/2, 4/3, 5/3, 2.7}), λ_0 random, three choices of the μ_r (smallest, largest, random admissible): no wrong sign, ΣA_s = 1, Ĝ(λ_r) = 0 up to 10^{−8}. Largest quotient left/right: tail sum/2Π 0.81, (1/A_0)/Π 0.99, |G(±(½−s))|/(5Π+2πρs) 0.31.
* Π(ρ) for ρ/L = 1, 4, 16, 64, λ_0 at the left end: L = 16, random gaps 3/2, 5/2, 7/2: 0.86, 0.59, 0.38, 0.25; power decay as in Lemma 2.
* `ratio.py`: min over a of ∫_I|f|/Σ|a_λ|/r(λ) (five starting points, among them the sign patterns that are bad for L²). N = 48, 96, 192; L = 4, 8, 16. Random orders of 3/2, 5/2, 7/2: 0.44–0.51. All gaps 3/2: 0.43–0.46, 0.41–0.43, 0.41. Integers: 0.500, 0.472, 0.451. No sign of a decay with N or with the order.
