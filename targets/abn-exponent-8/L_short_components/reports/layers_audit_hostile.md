Curated by Paata Ivanisvili

# N131, layers (constructor Z), Section 1: Theorem L and Corollary "dust": hostile audit

Auditor: own machine. Started Thu Dec 31, 2026, 4:45 AM PST. Text: `n131_layers_audit_version/Z_layers_L.md`, md5 8741de05e818cd877331f4a1827e745b (verified); method: `NOTE_M2.md` of the same folder, md5 a202ded71869c1c353ef5015360ea9d3. Sections 2 to 4 of the text (constants) not checked, as asked.
**STATE: finished Thu Dec 31, 2026, 04:58 AM PST.**

## Verdicts

| claim | verdict |
|---|---|
| Step (1): blocks, two parts of level M(x), bridged gaps, K(x) | VALID WITH FIXES (Section 2) |
| Step (2): induction and maximum principle | VALID WITH FIXES (Section 4) |
| Mass balance (B) | **GAP** in the text and in the quoted sources; closed here in the corrected form (B*), Section 3 |
| Passage from A(S,T) to the levels, compactness | **GAP** in the text; closed here, 3.1–3.2 |
| Theorem L, (1.1) | VALID WITH FIXES (complete proof: Sections 2, 3, 4) |
| Corollary (dust) | VALID (for \|J\| ≥ del) |
| Block budgets (last paragraph of Section 1) | VALID WITH FIXES (Section 5) |

**Main point.** Theorem L is right, but the text does not prove it as it stands. (a) The mass balance (B) is only sketched in the quoted sources, and these sources claim less: NOTE_M2 4(d) and D 04:11 (3) give |D|Λ ≤ −(ONE gap), not −(sum of the bridged gaps). The missing step is that the relations between the parts F_j are locally constant in x. (b) With "bridged = some partial sum has a POSITIVE level" the argument does not give the sum; one must take "level M(x)". This is all that Theorem L needs. I give a complete proof in this form, (B*), in Section 3. (c) V_k is only a Borel set; the maximum principle needs open sets. All fixes are written out.

Notation: 𝒟 = |D|. The components of T in the order of frequency are (α_i,β_i), i = 1,…,N, gap i lies between i and i+1, g_i = its length. H_t = PW_{tT} with ‖F‖_t² = ∫_{ℝ∖S}|F|²; E_j(z) ∈ H_t^* is F ↦ F_j(z); E_c = Σc_jE_j for c ∈ ℂ^N; P_i = E_1+…+E_i (functional of the partial sum before gap i); level = lim (1/2πt)log‖·‖². So W_j = level of E_j, π_i := level of P_i, Λ = level of E_1∧…∧E_N.

## 1. Table

| step | what I checked | result |
|---|---|---|
| (iv) passage from A(S,T) to levels | text: one word ("level"). Needed: ONE sequence t_n for A, all W_j, Λ, all minors and all partial sums, with uniform convergence on ℝ. True: these are finitely many functions, equicontinuous by a shift argument (3.1, 3.2) | GAP in the text, closed in 3.1–3.2 |
| 𝒟W_j ≤ \|T_j\|, 𝒟Λ ≤ \|T\| on ℝ | true in the sense of distributions on all of ℝ (3.3) | VALID |
| (1) cancellation at x ∈ Z | "for a function that attains M(x)" mixes functions F for different j. With the functionals E_j no single F is needed: Section 2 | VALID WITH FIXES |
| (1) two parts of level M(x) in a block | Section 2 | VALID |
| (1) K(x), W_{K(x)}(x) = M(x) | true if "two parts" means two parts OF LEVEL M(x). K is defined on all of Z, 2 ≤ K ≤ N, and Borel (the W_j, π_i are continuous) | VALID WITH FIXES |
| (1) all gaps between the two parts are bridged; sum ≥ g^{(k)} | inside a block every gap has π_i(x) = M(x) by construction, also gaps next to short components or to components of lower level. Between the two parts lies at least one pair of neighbours among the k longest | VALID |
| (B) for N ≥ 3 | Section 3 | GAP in the text and in the sources; closed for (B*) |
| ∫𝒟Λ = 0 | needs that Λ is continuous with compact support, so that Z is bounded (3.2) | GAP, closed |
| (2) induction | V_j ⊂ V_k for k ≥ j; Σ_{k≥j}(l_k−l_{k+1}) = l_j; the step off V_j is right at every single x | VALID |
| (2) maximum principle | V_k may be a Borel set without interior points outside S; then "𝒟U_{V_k} = 1 on V_k" has no meaning. Section 4: open supersets | VALID WITH FIXES |
| (3) summation | \|V_k\| = \|S\|+z_2+…+z_k as K ≥ 2; U_O ≤ \|O\|/2 for bounded open O | VALID |
| N = 2, half of the last term | Section 5 | VALID |

## 2. Step (1), complete

Let x ∉ S, M(x) = max_jW_j(x) > 0. All levels are norms of vectors in H_t^*. ‖Σ_jE_j(x)‖ has level 0, since |F(x)|² ≤ e^{o(t)}‖F‖_t² for x ∉ S (3.1). Always π_i ≤ M. Cut at the gaps with π_i(x) < M(x); π_0 = 0, and π_N(x) = 0 < M(x). For a block B between two cuts Σ_{i∈B}E_i(x) is a difference of two partial sums, so its level is < M(x). If j ∈ B and W_j(x) = M(x), then E_j(x) = −Σ_{i∈B,i≠j}E_i(x)+(a vector of smaller level), so by the triangle inequality another i ∈ B has W_i(x) = M(x). So every block that contains a part of level M(x) contains at least two. No single function F is used. Let 𝒥(x) = {j : W_j(x) = M(x)} and
 K(x) := the smallest k such that one block contains two elements of 𝒥(x) with length index ≤ k.
The larger one of the two indices is K(x), so W_{K(x)}(x) = M(x). The two components lie in one block, so all gaps between them have π_i(x) = M(x), and the sum of these gaps is ≥ g^{(K(x))}. ∎

## 3. The mass balance, complete proof of the corrected form

**(B\*)** *Let M > 0 on Z ⊂ ℝ∖S. 𝒟Λ is a signed measure, ≤ |T|dx on ℝ, and for almost every x ∈ ℝ∖S its density is ≤ −Σ{g_i : π_i(x) = M(x) > 0}. Hence ∫_Z Σ{g_i : π_i(x) = M(x)}dx ≤ |S||T|.*

**3.1. Bounds and shifts.** C, C_h do not depend on t ≥ 1 and F. L = |hull T|.
(a) *Lower bound.* For x ∈ ℝ, |c| = 1: ‖E_c(x)‖² ≥ t·min|T_j| ≥ 1 for large t (take F = Σa_jF^{(j)} with F^{(j)} ∈ PW_{tT_j} the normalized reproducing kernels at x; ‖F‖_t ≤ ‖F‖_{L²(ℝ)}). So all singular values s_1 ≥ … ≥ s_N of c ↦ E_c(x) are ≥ 1, and ‖E_I(x)‖ ≤ ‖E_{I′}(x)‖ for I ⊂ I′, where E_I = ∧_{i∈I}E_i.
(b) *Upper bound.* Nazarov's inequality gives ‖E_j(x)‖² ≤ e^{2πtC} on ℝ.
(c) *Near and off S.* For h > 0: |F(x)|² ≤ C_he^{2πtLu*(x)}‖F‖_t², u*(x) = max_{|y|≤h}u_{S_h}(x+iy), S_h = S+[−h,h], u = Martin function. [N_h(z)² = ∫_{−h}^h|G(z+s)|²ds, G = F·e^{−2πitc_Tz}, c_T = centre of hull T: log N_h is subharmonic, ≤ πtL|Im z|+C(F), ≤ log‖F‖_t on ℝ∖S_h; Phragmén–Lindelöf; mean value over a disc.] Since u_{S_h}(z) ≤ C(dist(z,ℝ∖S)+h)^{1/2} near ℝ∖S, the level of F ↦ F(x) is 0 for x ∉ S and ≤ Cr^{1/2} at a distance r from ℝ∖S.
(d) *Shifts.* (Shift_τF)(x) = F(x+τ) maps H_t into itself, commutes with F ↦ F_j, and ‖Shift_τF‖_t² ≤ ‖F‖_t²+∫|F|² over the points of S at a distance ≤ |τ| from ℝ∖S. By (c): sup_{|τ|≤r}‖Shift_τ‖² ≤ e^{2πt(ω(r)+o(1))}, ω(r) = Cr^{1/2}. As E_j(x+τ) = E_j(x)∘Shift_τ,
 (3.1) |level^t of E_I(x+τ) − level^t of E_I(x)| ≤ |I|(ω(|τ|)+o(1)), and the same for every E_c, also if c depends on t.
Here level^t = (1/2πt)log‖·‖².

**3.2. One subsequence; Z is bounded.** Choose t_n → ∞ with (1/2πt_n)log(1/δ(S,t_nT)) → A(S,T). By (a), (b), (3.1) the finitely many functions level^t(E_I), I ⊂ {1,…,N}, and level^t(P_i) are bounded and equicontinuous on ℝ. A subsequence converges locally uniformly for all of them; limits λ_I, π_i, W_j = λ_{{j}}, Λ = λ_{{1,…,N}}: continuous, ≥ 0. Since 1/δ ≤ 1+|S|N Σ_j sup_S‖E_j‖², A(S,T) ≤ max_jmax_SW_j.
*Bounded support.* Let g = min g_i, p = ⌈κt⌉, ψ(y) = (sin(πtgy/p)/(πtgy/p))^p, k_j = ψ·(inverse transform of the indicator of tT_j+[−tg/2,tg/2]). Then k_j^ = 1 on tT_j, = 0 on tT_i (i ≠ j), 0 ≤ k_j^ ≤ 1, so F_j = F*k_j. The part of F on ℝ∖S contributes ≤ Ct^{1/2}‖F‖_t; the part on S contributes ≤ Ct e^{πtC}(p/(πtg d))^p‖F‖_t at a distance d from S, which is ≤ ‖F‖_t for large t if κ = πC+1, d ≥ R_0 := 2eκ/(πg). So W_j = Λ = 0 at distances ≥ R_0 from S, and Z is bounded.

**3.3. 𝒟W_j ≤ |T_j|, 𝒟Λ ≤ |T|.** Let a_I = Σ_Iα_i, b_I = Σ_Iβ_i, P_y = Poisson operator. Π_{i∈I}e^{−2πitα_iz}·E_I(z) is a bounded holomorphic function in ℂ_+, the same with β_i in ℂ_−. So for f = level^t(E_I) and y > 0
 (3.2) f(x+iy) ≤ −2a_Iy+P_yf(x), f(x−iy) ≤ 2b_Iy+P_yf(x).
Let v be the right side in both half-planes, v = f on ℝ. f is subharmonic in ℂ, so v(x) = f(x) ≤ mean of f ≤ mean of v over circles with centre x ∈ ℝ; v is harmonic off ℝ, hence subharmonic, and the jump of ∂_yv on ℝ is 2(b_I−a_I)−2𝒟f ≥ 0. Let t = t_n → ∞. ∎ In particular |T|dx−𝒟Λ is a positive measure.

**3.4. The relations between the parts are locally constant** (this is the step that is missing in the sources). Fix x ∈ ℝ∖S with M(x) > 0. Let v_1^t,…,v_N^t ∈ ℂ^N be right singular vectors of c ↦ E_c(x), s_k = ‖E_{v_k}(x)‖. L_k := max_{|I|=k}λ_I(x) is the level of s_1²⋯s_k² (Cauchy–Binet), σ_k = L_k−L_{k−1} ≥ 0 is non-increasing, σ_1 = M(x). Let m = #{k : σ_k > 0}; so Λ(x) = L_m, L_{m−1} < L_m. Put V_k(z) = E_{v_k}(z), 𝒱 = V_1∧…∧V_m, p_i = (⟨e_i,v_k⟩)_{k≤m} ∈ ℂ^m. Then E_i(z) = Σ_{k≤m}p_{ik}V_k(z)+R_i(z), R_i = E_c with c in the span of v_{m+1},…,v_N, |c| ≤ 1.
*Claim: in |z−x| ≤ ρ the level of R_i(z) is ≤ ε(ρ), ε(ρ) → 0 for ρ → 0.* At x it is σ_{m+1} = 0. By (3.1) it is ≤ ω(r) on (x−r,x+r), where c does NOT change with the point; it is ≤ C on ℝ; so by (3.2) for E_c (with α_1, β_N in the place of a_I, b_I) it is ≤ Cρ+ω(r)+Cρ/r in the disc, for every r > 2ρ. ∎
For |I| = m expand E_I(z) = det(p_i)_{i∈I}·𝒱(z)+rest. Every term of the rest contains some R_i, so its level is ≤ L_{m−1}+ε_1(ρ), ε_1(ρ) → 0. Let ℐ = {I : |I| = m, λ_I(x) = Λ(x)}. At z = x we see: I ∈ ℐ ⟺ |det(p_i)_{i∈I}|² has level 0. Hence for |z−x| ≤ ρ
 (3.3) level^t𝒱(z) ≤ max(level^tE_I(z), L_{m−1}+ε_1(ρ))+o(1) for EVERY I ∈ ℐ, and level^t𝒱(x) → Λ(x).

**3.5. Submean property.** Let a_+ = max_{I∈ℐ}a_I, b_− = min_{I∈ℐ}b_I. log‖𝒱‖² is subharmonic. On a small circle |z−x| = ρ use (3.3) and (3.2) in ℂ_+ with the I that gives a_+, in ℂ_− with the I that gives b_−; note λ_I ≤ Λ on ℝ. The maximum in (3.3) is the first term for small ρ, by continuity. With t_n → ∞, and since the mean of y^+ over the circle is ρ/π:
 (3.4) Λ(x) ≤ mean_{|z−x|=ρ}P_{|y|}Λ(Re z)+(2/π)(b_−−a_+)ρ for all small ρ.
P_{|y|}Λ has the Laplacian −2𝒟Λ on ℝ, so its mean minus Λ(x) is −π^{−1}∫_0^ρ𝒟Λ((x−s,x+s))ds/s. Divide by ρ → 0: at every x where the measure 𝒟Λ has a derivative d(x) (almost every x; it is the density of the absolutely continuous part), **d(x) ≤ b_−−a_+.**

**3.6. Count.** ℐ is the set of bases of a matroid: the Plücker relations give det_I·det_J = Σ_{j∈J∖I}±det_{I−i+j}det_{J−j+i} for i ∈ I∖J, so for I, J ∈ ℐ some j has both factors of level 0. Let r be its rank function. By the greedy algorithm (D 04:11)
 (3.5) b_−−a_+ = ∫(m−r{i : β_i ≤ w}−r{i : α_i > w})dw.
On a gap the integrand is ≤ 0 (submodularity), on a component i it is ≤ 1, and = 1 only if i is in every base.
*Off S no i is in every base, and the integrand is ≤ −1 on gap i if π_i(x) = M(x).* Since Σ_jE_j(x) has level 0, |⟨(1,…,1),v_k⟩|² has level ≤ −σ_k < 0 for k ≤ m; so (∗) Σ_jp_j is exponentially small. Take I ∈ ℐ and write p_j = Σ_{i∈I}γ_{ji}p_i; |γ_{ji}| = |det_{I−i+j}/det_I| ≤ e^{o(t)}, and γ_{ji} is exponentially small if I−i+j ∉ ℐ. If i is in every base, the coefficient of p_i in Σ_jp_j is 1+(exp. small), against (∗). If the rank splits at gap i, r(1..i)+r(i+1..N) = m, take I = I_1∪I_2 with bases of both sides; then p_1+…+p_i = Σ_{I_1}+(exp. small), p_{i+1}+…+p_N = Σ_{I_2}+(exp. small), so by (∗) p_1+…+p_i is exponentially small. But ‖P_i(x)‖² ≤ |p_1+…+p_i|²s_1²+e^{o(t)}; so π_i(x) < σ_1 = M(x). ∎
So b_−−a_+ ≤ −Σ{g_i : π_i(x) = M(x)}. If M(x) = 0, then Λ(x) = 0 ≤ Λ, and d(x) ≤ 0.

**3.7. Balance.** Λ is continuous with compact support, so ∫d(𝒟Λ) = lim_R∫Λ𝒟χ(·/R) = 0. The singular part of 𝒟Λ is ≤ 0 (3.3). So the integral in (B\*) is ≤ −𝒟Λ(ℝ∖S) = 𝒟Λ(S) ≤ |S||T|. ∎

## 4. Steps (2) and (3) with open sets

V_1 = S ⊂ V_2 ⊂ … ⊂ V_N are bounded Borel sets. Let ε > 0. Choose bounded open sets O_1 ⊂ … ⊂ O_N with V_k ⊂ O_k, |O_k| ≤ |V_k|+ε. For open O let U_O(x) = E_x(exit time of the Cauchy process from O). It is the increasing limit of U for finite unions of intervals in O, so U_O ≤ |O|/2, U_O is lower semicontinuous, 0 off O, and U_O(x) = E_xU_O(X_τ)+E_xτ for the exit time τ from an interval B ∋ x, B ⊂ O.
*Claim:* W_j(x) ≤ Σ_{k≥j}(l_k−l_{k+1})U_{O_k}(x) for EVERY x ∈ ℝ. Induction from j = N down. Let D_j be the difference. If x ∉ O_j, then x ∉ V_j, so W_j(x) = 0, or x ∈ Z, K := K(x) > j and W_j(x) ≤ M(x) = W_K(x) ≤ Σ_{k≥K}(…)U_{O_k}(x) by induction; so D_j(x) ≤ 0. Suppose sup D_j > 0. D_j is upper semicontinuous, and D_j ≤ 0 off the bounded set O_j, so the maximum is attained at some x_1 ∈ O_j. Take an interval B ∋ x_1, B ⊂ O_j. By 𝒟W_j ≤ l_j (3.3) W_j(x_1) ≤ E W_j(X_τ)+l_jEτ, and U_{O_k}(x_1) = E U_{O_k}(X_τ)+Eτ for k ≥ j. So D_j(x_1) ≤ E D_j(X_τ) < max D_j, because X_τ ∉ O_j with positive probability. Contradiction. ∎
So 2A ≤ 2max_jmax W_j ≤ Σ_k(l_k−l_{k+1})(|V_k|+ε); ε → 0 gives (1.1), and (B\*) with Section 2 gives Σ_kg^{(k)}z_k ≤ |S||T|. **Theorem L is proved.**

## 5. The other claims of Section 1

*N = 2, half of the last term: VALID.* On Z m = 1 and (3.3) holds for both parts. Use E_2 in ℂ_+ and E_1 in ℂ_−: M(x) ≤ ½Σ_i mean P_{|y|}W_i−(2/π)gρ, so the densities satisfy d_1+d_2 ≤ −2g almost everywhere on Z, d_i ≤ 0 off S∪Z, d_1+d_2 ≤ |T| on S. Hence 2g|Z| ≤ |S||T|.
*Corollary (dust): VALID* for |J| ≥ del: l_1 = |J|, l_k ≤ del, g^{(k)} ≥ d. "Whatever the positions" means: with all gaps ≥ d, d fixed. (If |J| < del the first term is l_1 ≤ del.)
*Block budgets: VALID WITH FIXES.* Let 1_I be the relation Σ_{i∈I}E_i. At points x where both end gaps of I have π = 0, Σ_{i∈I}E_i(x) has level 0, and Section 3 applies to the system {E_i}_{i∈I} without change. So the inequality holds if "not bridged" at the ends means level 0, "bridged" at the ends (right side) means positive level, and "bridged inside I" means: the partial sum inside I has the level max_{i∈I}W_i(x) > 0.

## 6. Exact fixes for the text

1. *Definition of W_j, M, Λ:* "W_j(x) is the level of the functional F ↦ F_j(x) on PW_{tT} with the norm of L²(ℝ∖S), Λ(x) the level of the Gram determinant of these N functionals; all levels are taken along one sequence t_n → ∞ on which (1/2πt)log(1/δ(S,tT)) → A(S,T) and all minors and partial sums converge locally uniformly on ℝ (3.1, 3.2)."
2. *(B):* replace "a gap c is bridged if some partial sum F_{<c} has a positive level at x" by "a gap c is bridged at x if the functional F ↦ F_{<c}(x) has the level M(x) > 0", say "for almost every x off S", and replace the quotation by the proof in Section 3. With "positive level" the inequality is not proved: if P_i = ηE_1+O(1) near x with an exponentially small constant η, the count (3.5) gives 0 for this gap although P_i may have a positive level. I do not know whether this occurs; Theorem L does not need it.
3. *Step (1):* replace the first sentence by Section 2; in the definition of K(x) write "two parts of level M(x) with index ≤ k".
4. *Step (2):* add "V_k is replaced by open sets O_k ⊃ V_k, |O_k| ≤ |V_k|+ε, O_1 ⊂ … ⊂ O_N; ε → 0 at the end" (Section 4), and "Z is bounded" (3.2).
5. *Block budgets:* the three meanings of "bridged" as in Section 5.

## 7. Attacks by numbers (S = an interval, where A(S,T) = |S|·max u_T is known)

(1.1) then says 2max u_T ≤ l_1+|T|max_{k≥2}l_k/g^{(k)} (N = 2: half of the last term). 9000 random T, N = 2,…,7, lengths from 10^{−3} to 1, gaps from 3·10^{−3} to 5: largest quotient .9998, no violation. Dust around J = (0,1), up to 300 pieces, gaps .02 to .1, |T| up to 7: 2max u_T between 1.0000 and 1.012, always below the bound of the Corollary. This does not test sets S with gaps.

## 8. Used without proof, not checked

- Used as known: Nazarov's inequality; U_V ≤ |V|/2 for finite unions; Phragmén–Lindelöf, Poisson and Riesz formulas; Cauchy process (exit times); Plücker relations and the greedy algorithm for matroids.
- Not checked: Sections 2 to 4 of the text (constants); Theorems 1 to 4 of NOTE_M2 as such (Theorem L is proved here without them); the rest of LOG_common.
- Section 3 of this report is new text and has had only my own check. A second reader should read 3.4 and 3.6 first.
- Read for this audit: the two frozen files and, in LOG_common.md, the entries M 03:56, E 04:09, D 04:11, M2 04:26, Z 04:35.
