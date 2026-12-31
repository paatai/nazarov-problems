Curated by Paata Ivanisvili

# N131, (X2), line T: decoupling at one cut, and the removal of light clusters with arbitrary contents

**Status** (30 December 2026, first version). Proved here (checked by the author only): Lemma T1, Theorem T2, Lemma T4, Corollary T5, Theorem T6, Corollary T7, Theorem T8, Corollary T9, Lemma T10, Lemma T11, Corollary T12. Numerical: Sections 4, 6. Not proved: (X2), tightness of near-maximal pairs, the order of the removal steps for a general pair (many classes in both sets).

Notation: uniformity.md of line B ("[U]"). S, Σ measurable, |S|, |Σ| < ∞; P_S = multiplication by 1_S, Q_Σ = projection onto PW_Σ; δ(S,Σ) = min{∫_{ℝ∖S}|f|² : f ∈ PW_Σ, ‖f‖ = 1} = 1−‖P_SQ_Σ‖², E = log(1/δ), T = |S||Σ|. (N): δ ≥ c_0e^{−C_0T}. For f ∈ L²(S), g ∈ PW_Σ: ‖f−g‖² ≥ δ‖f‖², δ‖g‖².

## 1. Decoupling = an angle between two spaces
Let S = A ∪ B, Σ = X ∪ Y (disjoint unions), V_1 = L²(A)+PW_X, V_2 = L²(B)+PW_Y.
**Lemma T1.** Suppose that ‖v_1+v_2‖² ≥ e^{−D}‖v_2‖² for all v_1 ∈ V_1, v_2 ∈ V_2, D ≥ 0. Then E(S,Σ) ≤ max{E(A,X),E(B,Y)}+D+log 8.
*Proof.* Let f = f_A+f_B ∈ L²(S), g = g_X+g_Y ∈ PW_Σ, v_1 = f_A−g_X, v_2 = f_B−g_Y, q = ‖f−g‖ = ‖v_1+v_2‖. Then ‖v_2‖ ≤ e^{D/2}q, ‖v_1‖ ≤ q+‖v_2‖ ≤ 2e^{D/2}q. Hence ‖f_A‖² ≤ e^{E(A,X)}‖v_1‖² ≤ 4e^{E(A,X)+D}q², ‖f_B‖² ≤ e^{E(B,Y)+D}q², and ‖f‖² = ‖f_A‖²+‖f_B‖² ≤ 5e^{max+D}q². Take the best g and then the best f. ∎
*Why this is useful.* Let θ = limsup sup E/(πT) over all pairs, and let a sequence of pairs with T → ∞, E ≥ (θ−o(1))πT be given. If D = o(T) and x, y are the relative measures of B, Y, then θπT(1−o(1)) ≤ θπT·max{(1−x)(1−y), xy}+o(T); so x and y both tend to 0, or both tend to 1. One good cut is enough; nothing is summed over the scales.

## 2. A gap in the distribution of the cell masses [no isolation of the cells is needed]
**Theorem T2.** Let ℓ > 0, r > 0, let S be divided by a partition of ℝ into intervals w of length ℓ, Σ by a partition into intervals u of length r. Let A be a union of at most n_A of the sets S∩w, X a union of at most n_X of the sets Σ∩u, B = S∖A, Y = Σ∖X, |B∩w| ≤ β for all w, |Y∩u| ≤ υ for all u. Put
 η = 4(1+ℓr)·max{n_A υ/r, n_X β/ℓ}. If η ≤ ½e^{−2E(S,Σ)}, then E(S,Σ) ≤ max{E(A,X),E(B,Y)}+log 4.
*Proof.* *Cross terms.* (i) Let f ∈ L²(A), f = Σf_w (n_A windows), c_u = sup_{ξ∈u}|f_w^(ξ)|². Since f_w has its support in an interval of length ℓ, the large sieve inequality gives Σ_uc_u ≤ 2(ℓ+1/r)‖f_w‖². [Points ξ_u ∈ u, taken for every second u, are r-separated, and Σ|f_w^(ξ_u)|² ≤ (ℓ+1/r)‖f_w‖² for them.] So ∫_Y|f_w^|² ≤ υΣ_uc_u ≤ 2υ(ℓ+1/r)‖f_w‖², and by Cauchy–Schwarz ‖Q_Yf‖² ≤ n_A·2υ(ℓ+1/r)‖f‖² ≤ η‖f‖². (ii) In the same way ‖P_Bg‖² ≤ 2n_Xβ(r+1/ℓ)‖g‖² ≤ η‖g‖² for g ∈ PW_X.
*Conclusion.* Let f = f_A+f_B ∈ L²(S), ‖f‖ = 1. ‖Q_Σf‖² = ‖Q_Xf_A+Q_Xf_B‖²+‖Q_Yf_A+Q_Yf_B‖² with ‖Q_Xf_B‖ ≤ η^{1/2}‖f_B‖ (adjoint of (ii)), ‖Q_Yf_A‖ ≤ η^{1/2}‖f_A‖. So
 ‖Q_Σf‖² ≤ (1−δ(A,X))‖f_A‖²+(1−δ(B,Y))‖f_B‖²+4η^{1/2}‖f_A‖‖f_B‖+η ≤ 1−min{δ(A,X),δ(B,Y)}+3η^{1/2}.
Hence min{δ(A,X),δ(B,Y)} ≤ δ(S,Σ)+3η^{1/2} ≤ δ(S,Σ)(1+3/√2) ≤ 4δ(S,Σ). ∎
*Remarks.* (a) By (N) E ≤ C_0T+C; so η ≤ ce^{−2C_0T} is enough. If every set S∩w that belongs to A has measure ≥ β_0, and every Σ∩u that belongs to X has measure ≥ υ_0, then n_A ≤ |S|/β_0, n_X ≤ |Σ|/υ_0, and the condition holds if (1+ℓr)υ/r ≤ c′e^{−2C_0T}β_0/|S| and (1+ℓr)β/ℓ ≤ c′e^{−2C_0T}υ_0/|Σ|. So the cells of B, Y must be lighter than those of X, A by a factor e^{−2C_0T} (up to powers of T). (b) With the remark after Lemma T1: in a near-maximal pair two parts of non-negligible measure cannot be separated in this way, at any scale (ℓ,r) with ℓr ≤ T^A. (c) If there are cells of intermediate measure, nothing is proved, even if their total measure is small: they can act as a bridge.

## 3. Light clusters with arbitrary contents
**Lemma T4 [proved, unconditional].** Let I_1,…,I_m be bounded intervals with mutual distances ≥ h > 0, |I_k| ≤ b, let G ⊂ ∪I_k be measurable and |G∩I_k| ≤ μ for k ∈ 𝒥. Let Σ^♯ be a union of N ≥ 1 bounded intervals, W = |Σ^♯|. For every f ∈ L²(G)
 (3.1) ∫_{∪_{k∈𝒥}I_k}|f|² ≤ e^D∫_{ℝ∖Σ^♯}|f^|², D = C_0μ(1+2b/h)(W+A_0N log(m+1)/h)+A_0log t, t = 2+m+N+(b+h)W+b/h.
The point: μ is the MEASURE of the contents of a light cluster, not its length; the contents are arbitrary, and so are the other clusters (inside intervals of length ≤ b).
*Proof.* This is Lemma R of [U], Section 8, with another last step. Let ∫_{ℝ∖Σ^♯}|f^|² = 1, F_k = (f1_{I_k})^, r = A_1log(m+1)/h, Σ_4 = Σ^♯+(−4r,4r). Steps (a), (b) there use only the lengths and the distances of the I_k. They give λ ≤ A log t and, for every group of intervals, a finite union Ω of open intervals with |Ω| ≤ (1+2b/h)|Σ_4| and
 ∫_{ξ−r}^{ξ+r}|F_k|² ≤ e^{2λ+2} for ξ ∉ Ω and every k of the group.
Step (c) there, with a cut-off function for the single interval I_k, shows that the part of F_k on {dist(ξ,Σ^♯) ≥ ϱ} has L²-norm ≤ 2, and {dist(ξ,Σ^♯) < ϱ}∖Ω is covered by At^A intervals of length 2r with centres outside Ω. So ∫_{ℝ∖Ω}|F_k|² ≤ At^A. Now apply (N) to the pair (G∩I_k,Ω), k ∈ 𝒥: ∫_{I_k}|f|² ≤ c_0^{−1}e^{C_0μ|Ω|}At^A. Sum over k ∈ 𝒥 (at most m ≤ t terms), and use |Σ_4| ≤ W+8Nr. ∎

**Corollary T5 (removal).** Let S be bounded, h > 0; the h-clusters of S are the parts of S in the components of S+[−h/2,h/2]. Let m be their number, b(h) the largest length of their hulls, S_μ the union of the h-clusters of measure ≤ μ. Let Σ be a finite union, Σ_a = Σ+[−a,a], a = log(m+1)/h, N the number of components of Σ_a. Then
 E(S,Σ) ≤ E(S∖S_μ,Σ)+D+log 8, D = C·μ(1+b(h)/h)|Σ_a|+C log(2+m+N+(b(h)+h)|Σ_a|+b(h)/h),
with an absolute constant C; also with S and Σ exchanged. If S∖S_μ is empty, E(S,Σ) ≤ D+log 2.
*Proof.* N log(m+1)/h = Na ≤ |Σ_a|/2; use Lemma T4 with Σ^♯ = Σ_a, D = the exponent in (3.1). Let f ∈ L²(S), ‖f‖ = 1, ∫_{ℝ∖Σ}|f^|² = δ, f″ = f1_{S_μ}, f′ = f−f″. ‖f″‖² ≤ e^Dδ. If e^Dδ > ½, then E ≤ D+log 2. Otherwise ‖f′‖² ≥ ½, ∫_{ℝ∖Σ}|f′^|² ≤ 2δ+2e^Dδ ≤ 4e^Dδ, so δ(S∖S_μ,Σ) ≤ 8e^Dδ. ∎
*What it gives.* Microstructure inside a light cluster is harmless, at the cost of its measure. After M's two-sided periodization m, N, |Σ_a| ≤ T^{C}, so the second term of D is C log T.
**What is still missing in piece (i).** The factor 1+b(h)/h is large if some h-cluster is much longer than h. For a light piece in the middle of a gap 2h between two pieces of length b this loss is real (up to a logarithm): the normal derivative of the Martin function in the gap is about b/(h log(b/h)). There one should fill the gap, which costs only the relative measure 2h/b. For light pieces next to ONE long cluster see Section 3a.

## 3a. Next to ONE long piece: the square-root loss [proved, unconditional]
**Theorem T6.** Let I_0 be an interval of length b_0, I_1,…,I_m intervals of lengths ≤ b ≤ b_0, all mutual distances (also from I_0) ≥ h > 0. Let G ⊂ ∪_{k≥0}I_k, |G∩I_k| ≤ μ for k ∈ 𝒥 ⊂ {1,…,m}, Σ^♯ a union of N ≥ 1 bounded intervals, W = |Σ^♯|. For f ∈ L²(G)
 ∫_{∪_{k∈𝒥}I_k}|f|² ≤ e^D∫_{ℝ∖Σ^♯}|f^|², D = C_0μ(1+4b/h)(1+8b_0/h)^{1/2}(W+A_0N log t/h)+A_0log t, t = 2+m+N+(b_0+h)W+b_0/h.
*Proof.* Notation of the proof of Lemma T4 and of [U], proof of Lemma R, but with r = A_1log t/h. Groups that do not contain I_0 are settled by Lemma T4. Consider the group of I_0, with at least one other interval. Put
 Φ_s = log‖(e_{d_k}F_k)_{k≠0}‖, L = log‖F_0‖, Γ = ½(log‖u‖+log‖w‖), u, w the vectors of the partial sums at all gaps. From [U]: (i) ΛΦ_s ≤ πb, ΛL ≤ πb_0 on ℝ. (ii) There is K, log K ≤ A log t, such that for ξ ∉ Σ_3: if ‖u(ξ)‖ ≥ K, then ΛΓ(ξ) ≤ −¾πh, Γ ≥ 0 and max(Φ_s,L) ≤ Γ+2; if ‖u(ξ)‖ < K, then Φ_s, L, Γ ≤ log K+1. (iii) Γ ≤ max(Φ_s,L)+c′ on ℝ, c′ = log(m+1)+1. (iv) For ξ ∉ Σ_3 ‖F_0‖ ≤ 2+Σ_{k≠0}‖F_k‖, so L ≤ M+c, M := max(Φ_s,0), c = log(m+1)+2.
*The comparison function.* O = Σ_4, u_O its Martin function, Δ = b_0−b. Let w̄ = M+c off O, and in O let w̄ be the solution of Λw̄ = πb with these exterior values (the harmonic extension plus πbu_O). By the maximum principle
 (1) M+c ≤ w̄ on ℝ; (2) L ≤ w̄+πΔu_O on ℝ [off O by (iv); in O Λ(L−w̄−πΔu_O) ≤ πb_0−πb−πΔ = 0]; (3) Λw̄ ≤ πb almost everywhere [off O by (1), with equality in (1)].
*The exceptional zone.* For ξ ∉ O let ẽ(ξ) = −Λu_O(ξ) = (1/π)∫_Ou_O(s)(ξ−s)^{−2}ds = X_O(ξ)−1, Q = {ξ ∉ O : Δẽ(ξ) > h/4}. ẽ is convex in every component of ℝ∖O and tends to ∞ at its end points; so O∪Q has at most N components (up to end points). Lemma 8 of BOUND_FINAL_D.md with 2Δ, h/4 in the place of Δ, s gives (h/4)(|O|+|Q|) ≤ ((h/4)(h/4+2Δ))^{1/2}|O|, that is
 (4) |O∪Q| ≤ (1+8Δ/h)^{1/2}|O|.
Let θ be smooth, 0 ≤ θ ≤ 1, θ = 0 on O∪Q, θ = 1 at distance ≥ r from O∪Q, |Λθ| ≤ A_4/r, O′ = (O∪Q)+(−r,r).
*Gluing.* κ = c+c′+3, Y = Γ−πΔu_O−c′+κθ, V_0 = max(w̄,Y), λ = log K+κ+c+3, V = (V_0−λ)^+. By (iii), (1), (2) Γ−πΔu_O−c′ ≤ w̄ on ℝ; so Y ≤ w̄ where θ = 0. *Claim:* almost everywhere ΛV ≤ πb on O′, ΛV ≤ −¼πh on {V > 0}∖O′, ΛV ≤ 0 on {V = 0}.
[Let V(ξ) > 0. If V_0(ξ) = w̄(ξ), then ΛV ≤ Λw̄ ≤ πb. If V_0(ξ) = Y(ξ) > w̄(ξ), then θ(ξ) > 0, so ξ ∉ O∪Q, and ‖u(ξ)‖ ≥ K (otherwise Y ≤ log K+1+κ < λ); so ΛV ≤ ΛY ≤ −¾πh+πΔẽ(ξ)+κA_4/r ≤ −¼πh, if A_1 is large. Off O′ the second case occurs: V(ξ) > 0 implies ‖u(ξ)‖ ≥ K (otherwise w̄ ≤ log K+1+c < λ and Y < λ), hence Y = Γ−c′+κ = Γ+c+3 ≥ M+c+1 > w̄.]
V has compact support, it is Lipschitz except at the end points of O, where it behaves like a square root; so ΛV ∈ L^p for p < 2 and ∫ΛV = 0. Therefore h|{V > 0}∖O′| ≤ 4b|O′|, and Ω := O′∪{V > 0} satisfies
 (5) |Ω| ≤ (1+4b/h)((1+8Δ/h)^{1/2}|Σ_4|+2Nr); Φ_s ≤ λ off Ω.
*End.* As for Lemma T4: ∫_{ℝ∖Ω}|F_k|² ≤ t^A for k ≠ 0, and (N) for the pairs (G∩I_k,Ω), k ∈ 𝒥. ∎

**Corollary T7.** Let S be bounded, h > 0, C_0 one h-cluster of S, b_0 its hull length, m+1 the number of h-clusters, b the largest hull length of the others, b ≤ b_0; S_μ = union of the h-clusters ≠ C_0 of measure ≤ μ. Let Σ be a finite union with N_0 components, and let t be any number with t ≥ 2+m+N_0+(b_0+h)|Σ_a|+b_0/h, where a = log t/h (all large t have this property). Then E(S,Σ) ≤ E(S∖S_μ,Σ)+C·μ(1+b/h)(1+b_0/h)^{1/2}|Σ_a|+C log t. (Proof as for T5.) Example: light pieces of length and distance ≈ h next to an interval of length 1 are removed at the cost Cμh^{−1/2}|Σ_a|; Corollary T5 gives Cμh^{−1}|Σ_a|.
*Remark.* Theorem T8 below contains Theorem T6 and allows several long clusters. T6 is kept because its proof is shorter.

## 3b. Next to SEVERAL long pieces [proved, unconditional]
**Theorem T8.** Let I_1^l,…,I_q^l ("long") be intervals of lengths ≤ b_0 with mutual distances ≥ h_L, I_1,…,I_m ("short") intervals of lengths ≤ b ≤ b_0; all mutual distances ≥ h > 0, h ≤ h_L (h_L = ∞ if q = 1). Let G be a measurable subset of their union, |G∩I_k| ≤ μ for k ∈ 𝒥 ⊂ {1,…,m}, Σ^♯ a union of N ≥ 1 bounded intervals, W = |Σ^♯|. For f ∈ L²(G)
 ∫_{∪_{k∈𝒥}I_k}|f|² ≤ e^D∫_{ℝ∖Σ^♯}|f^|²,
 D = Cμ(1+b_0/h_L)((1+b/h)(1+b_0/h))^{1/2}(W+N(1+b/h)log t/h)+C(1+b/h)log t, t = 2+q+m+N+(b_0+h)W+b_0/h.
The numbers q, m do not occur outside of log t. For q = 1 this contains Theorem T6 (with a better dependence on b).
*Proof.* A denotes constants that do not depend on A_1. r = ϱ = A_1(1+b/h)log t/h, Σ_i = Σ^♯+(−ir,ir), ∫_{ℝ∖Σ^♯}|f^|² = 1; norms ‖·‖ are taken in L²(−r,r). As in [U] we may consider one group with hull ⊂ [−H,H], Hr ≤ t^A, 𝐅 = ΣF_k the sum over the group, ‖𝐅‖_{L²(ξ−2r,ξ+2r)} ≤ 2 for ξ ∉ Σ_3. If the group contains no long interval, put b_0 = b. Notation:
 Φ_s, L = log of the norm of the vector (e_{d_k}F_k) over the short, respectively the long intervals of the group; M = max(Φ_s,0); u, w, Γ as in [U] (partial sums at ALL gaps). If the group has at least two long intervals: G_j^l = sum of the F_k over its first j long intervals, H_j^l = the sum over the other long ones, c_j^l = centre of the interval between the j-th and the next long interval (length ≥ h_L), u_l = (e_{c_j^l}G_j^l)_j, w_l = (e_{c_j^l}H_j^l)_j, Γ_l = ½(log‖u_l‖+log‖w_l‖).
 *Facts.* There are K, c′ with log K, c′ ≤ A log t such that
 (F1) ΛΦ_s ≤ πb, ΛL ≤ πb_0; Γ ≤ max(Φ_s,L)+c′; Γ_l ≤ L+c′ on ℝ.
 (F2) For ξ ∉ Σ_3: if ‖u‖ ≥ K, then ΛΓ ≤ −¾πh, Γ ≥ 0, max(Φ_s,L) ≤ Γ+2; if ‖u‖ < K, then Φ_s, L, Γ ≤ log K+1.
 (F3) For ξ ∉ Σ_3 with L ≥ M+log K: ΛΓ_l ≤ −¾πh_L, |Γ_l−L| ≤ c′.
 [(F1), (F2): [U]. (F3): G_j^l+H_j^l = F_l := 𝐅−Σ_{short}F_k, so w_l = −u_l+g with ‖g‖ ≤ te^M ≤ (t/K)e^L; from F_k = G^l_j−G^l_{j−1} e^{2L} ≤ 4‖u_l‖²+2‖F_l‖², hence ‖u_l‖ ≥ e^{L−2}. By Markov's inequality (Step D) ‖u_l′‖ ≤ t^Ar^{−1}‖u_l‖, ‖g′‖ ≤ t^Ar^{−1}e^M. So |∂_ylog‖u_l‖−∂_ylog‖w_l‖| ≤ C(‖u_l′‖‖g‖‖u_l‖^{−2}+‖g′‖‖u_l‖^{−1}) ≤ t^A/(rK) ≤ ½πh_L. The spectra of the components of u_l, w_l lie in (−∞,−½h_L], [½h_L,∞); so ∂_ylog‖u_l‖−∂_ylog‖w_l‖ ≤ −2ΛΓ_l−2πh_L.]

**Step 1 (where the long parts dominate).** ϵ = min{⅓,h/(8b)}, X = (1−ϵ)Γ+ϵM, κ_2 = 2c′+1, κ_1 = κ_2+c′+4+ϵ log K, D_0 = max{log K,κ_1/ϵ} ≤ A(1+b/h)log t, λ ≥ log K+1+κ_1 (its size is chosen in Step 3), R′ = {ξ ∉ Σ_5 : L > λ, L > M+D_0}. *Claim:* |R′| ≤ (2b_0/h_L)|Σ_5|.
*Proof.* If ‖u‖ ≥ K, ξ ∉ Σ_3: ΛX ≤ −(1−ϵ)¾πh+ϵπb ≤ −⅜πh, and X ≥ max(M,L)−ϵ(L−M)^+−2. Always X ≤ max(M,L)−ϵ(L−M)^++c′. Let θ_1, θ_2 be smooth, with values in [0,1], θ_1 = 0 on Σ_3, 1 off Σ_4, θ_2 = 0 on Σ_4, 1 off Σ_5, |Λθ_i| ≤ A_4/r;
 Y_1 = X−c′+κ_1θ_1, Y_2 = Γ_l−c′−1+(κ_2+1)θ_2, V_0 = max{M,L,Y_1,Y_2}, V = (V_0−λ)^+.
Let V(ξ) > 0. Where ‖u‖ < K and ξ ∉ Σ_3, all four functions are ≤ log K+1+κ_1 ≤ λ; so ‖u(ξ)‖ ≥ K if ξ ∉ Σ_3.
 (a) V_0 = M or L at ξ: ΛV ≤ πb_0. This does not happen for ξ ∉ Σ_5: if L ≥ M+log K, then Y_2 ≥ L−2c′+κ_2 > L; if L < M+log K, then Y_1 ≥ max(M,L)−ϵ log K−2−c′+κ_1 > max(M,L).
 (b) V_0 = Y_1 > max(M,L): then θ_1(ξ) > 0, ξ ∉ Σ_3, ΛV ≤ −⅜πh+κ_1A_4/r ≤ 0.
 (c) V_0 = Y_2 > max(M,L,Y_1): then ξ ∉ Σ_4 (on Σ_4 Y_2 ≤ L−1), θ_1 = 1. If L < M+log K, then Y_1 ≥ L+κ_2+2 > Y_2, a contradiction; so (F3) holds and ΛV ≤ −¾πh_L+(κ_2+1)A_4/r ≤ −½πh_L.
 If ξ ∈ R′, then Y_2 ≥ L+1 and Y_1 ≤ L−ϵD_0+κ_1 ≤ L; so we are in case (c). V is Lipschitz with compact support, ∫ΛV = 0, hence ½h_L|R′| ≤ b_0|Σ_5|. ∎ (If there is only one long interval in the group, then L ≤ M+A log t off Σ_3, and R′ = ∅ if D_0 is larger than this constant.)

**Step 2 (comparison function).** D_1 = Σ_5∪R′ (up to finitely many points a finite union of open intervals; their number does not matter), |D_1| ≤ (1+2b_0/h_L)|Σ_5|, u_1 = u_{D_1}, Δ = b_0−b, m = (Φ_s−λ)^+; w̄ = m off D_1, and in D_1 w̄ = (harmonic extension of m)+πbu_1. By the maximum principle m ≤ w̄ and
 (1) L ≤ λ+D_0+w̄+πΔu_1 on ℝ [off D_1 L ≤ max(λ,M+D_0) ≤ λ+m+D_0].
P[w̄]+πb|Im z| is subharmonic in ℂ: it is harmonic off ℝ∖D_1, and at ξ ∈ ℝ∖D_1 it is equal to the subharmonic function (Φ_s(z)−λ)^+, which it majorizes everywhere. Let K_ϱ∗φ(ξ) be the mean value of P[φ] over {|z−ξ| < ϱ}, ℓ = 4ϱ/(3π) that of |Im z|. So
 (2) K_ϱ∗w̄−w̄ ≥ −πbℓ on ℝ.
**Step 3 (points off D_1).** *Let ξ_0 ∉ D_1, Φ_s(ξ_0) > λ. Then* (3) K_ϱ∗w̄(ξ_0)−w̄(ξ_0) ≥ πℓ(½h−Δe(ξ_0)), e := K_ϱ∗u_1/ℓ.
*Proof.* Let A_0 = max(Φ_s,L)(ξ_0). By (F2) there is a gap, with centre ζ, such that the sum G_− of the F_k to the left of ζ has ‖G_−(ξ_0)‖ ≥ e^{A_0}/(4(q+m)); let G_+ = 𝐅−G_−. For z ∈ D(ξ_0,ϱ) and s ∈ (−r,r) put 𝓗(z)(s) = e(ζ(z+s))G_−(z+s) for Im z > 0, −e(ζ(z+s))G_+(z+s) for Im z < 0, and Ψ(x) = e(ζ(x+·))𝐅(x+·), Φ_0(z) = (2πi)^{−1}∫_{|x−ξ_0|<2ϱ}Ψ(x)(x−z)^{−1}dx. On this interval ‖Ψ‖ ≤ 2, ‖Ψ′‖ ≤ t^A/r (as x ∉ Σ_3); so ‖Φ_0‖ ≤ t^A, and 𝓗−Φ_0 is holomorphic in the disc. The function log^+(t^{−A}‖𝓗−Φ_0‖) is subharmonic, hence A_0−A log t ≤ mean of log^+‖𝓗‖ over the disc. Every F_k left (right) of ζ has distance ≥ h/2 from ζ; so log‖e(ζ(z+·))F_k(z+·)‖ ≤ P[log‖F_k‖](z)−πh|Im z| in the upper (lower) half-plane. With α = max(Φ_s,L,λ_1), λ_1 = πhϱ ≤ λ, we have P[α] ≥ πh|Im z| in the disc, and
 A_0 ≤ K_ϱ∗α(ξ_0)−πhℓ+A log t. By (1) α ≤ λ+D_0+w̄+πΔu_1, and A_0 ≥ Φ_s(ξ_0) = λ+w̄(ξ_0). So K_ϱ∗w̄(ξ_0)−w̄(ξ_0) ≥ πhℓ−πΔK_ϱ∗u_1(ξ_0)−D_0−A log t, and D_0+A log t ≤ ½πhℓ if A_1 is large. ∎
 [We take λ = max{log K+1+κ_1, λ_1} ≤ C(1+b/h)log t. Step 1 holds for every λ ≥ log K+1+κ_1; in Step 5 λ gives the last term of D.]
**Step 4 (balance).** For ξ ∉ D_1 (4) e(ξ) ≤ C_8(X_{D_1}(ξ)−1), X_{D_1}(ξ) = 1+(1/π)∫u_1(s)(ξ−s)^{−2}ds: by Lemma 6 of BOUND_FINAL_D.md K_ϱ(x) ≤ Cϱ/(ϱ²+x²), and ∫ϱ(ϱ²+(ξ−s)²)^{−1}u_1(s)ds ≤ ϱ∫u_1(s)(ξ−s)^{−2}ds. Let Z = {ξ ∉ D_1 : Φ_s(ξ) > λ}. ∫(K_ϱ∗w̄−w̄)dξ = 0; the integrand is ≥ −πbℓ on D_1 by (2), ≥ 0 where w̄ = 0, and on Z (2), (3), (4) hold. So ∫_Zmax{½h−C_8Δ(X_{D_1}−1),−b}dξ ≤ b|D_1|, that is, with s = ½h+b,
 ½h|Z| ≤ b|D_1|+∫_{ℝ∖D_1}min{s,C_8Δ(X_{D_1}−1)}dξ ≤ (s(s+2C_8Δ))^{1/2}|D_1| (Lemma 8 of BOUND_FINAL_D.md).
Hence Ω = D_1∪Z satisfies |Ω| ≤ C((1+b/h)(1+b_0/h))^{1/2}(1+b_0/h_L)|Σ_5|, and Φ_s ≤ λ off Ω.
**Step 5.** As for Lemma T4: ∫_{ℝ∖Ω}|F_k|² ≤ t^Ae^{2λ} for short k, and (N) for the pairs (G∩I_k,Ω), k ∈ 𝒥, gives ∫_{I_k}|f|² ≤ Ce^{C_0μ|Ω|+2λ}t^A. Sum over k ∈ 𝒥; |Σ_5| ≤ W+10Nr. ∎

**Corollary T9 (removal, two classes of clusters).** Let S be bounded, h > 0, b > 0. Call an h-cluster of S *long* if its hull is longer than b; b_0 ≥ b: the largest hull length, h_L ≥ h: the smallest distance of two long clusters (∞ if there is at most one). S_μ = union of the short h-clusters of measure ≤ μ. Let Σ be a finite union with N_0 components, t any number with t ≥ 2+N_0+(number of h-clusters)+(b_0+h)|Σ_a|+b_0/h, a = (1+b/h)log t/h. Then
 E(S,Σ) ≤ E(S∖S_μ,Σ)+Cμ(1+b_0/h_L)((1+b/h)(1+b_0/h))^{1/2}|Σ_a|+C(1+b/h)log t.
The same with S and Σ exchanged. (Proof as for Corollary T5; N_aa ≤ |Σ_a|/2.)
*Use.* (a) Only short clusters are removed, and nothing is lost by enlarging the rest: S∖S_μ may be replaced by any larger set whose long clusters satisfy the assumptions. So gaps of the rest that contain no light cluster can be filled for free in this lemma. (b) If the heavy part consists of pieces of lengths ≤ b_0 with mutual distances ≥ ηb_0, the loss is C(η)(b_0/h)^{1/2} for b ≤ h. (c) A light piece between two long pieces at distance h_L ≪ b_0 costs the factor b_0/h_L; there one fills the gap (relative cost h_L/b_0). (d) Not covered: more than two classes at once with a small distance between an intermediate piece and a long one; there one has to remove or fill class by class.

## 4. Numerical test: how fast do the eigenvalues E_1 ≥ E_2 ≥ … decrease? [no part of a proof]
ℤ_M×ℤ_M, M prime, E_j = log(1/δ_j), double precision (code_T/zm.py, gap.py). (1) 48687 runs (M = 61, #A = #B = 15, T = 3.69) and 21468 runs (M = 101, #A = #B = 25, T = 6.19) of an alternating maximization: no pair has a larger E_1 than two intervals (9.353 and 17.352); the 14 largest local maxima lie, after one dilation, in intervals with at most 4 extra points. (2) Largest E_1−E_2 under the condition E_1 ≥ cT (annealing): 3.98 (two intervals: 3.88) for M = 61, c = 1 and 1.8; 5.38 (4.52) for M = 101, c = 1.5. A gap proportional to T was not found; since log T is not small compared with T here, this is weak evidence.

## 5. The filling step [proved, elementary]
**Lemma T10.** Let S be a union of finitely many intervals of lengths ≥ s, |S| = 1, 0 < η ≤ ½, η·log_2(4/s) ≤ ¼. There is a finite union S^♯ ⊃ S with |S^♯| ≤ 1+4η log_2(4/s) such that any two different components I, I′ of S^♯ have dist(I,I′) ≥ η·min(|I|,|I′|). All components of S^♯ have lengths ≥ s.
*Proof.* As long as there are two components I, I′ with d = dist(I,I′) < η min(|I|,|I′|), replace all components from I to I′ and the gaps between them by one interval (the hull). Every step reduces the number of components, so the process stops. Let Ψ = Σ_I|I|log_2(4/|I|), the sum over the components; as long as the total measure is ≤ 2, Ψ ≥ 0 and all logarithms are ≥ 1. Consider one step with a = min(|I|,|I′|) ≤ a′ = max(|I|,|I′|); the new interval has length q, a+a′ ≤ q ≤ a+a′+d. The length a (the shorter one of the two) now has the weight log_2(4/q) instead of log_2(4/a), and q ≥ 2a: this lowers Ψ by at least a. The other old lengths get smaller weights too. The added measure, at most d < ηa, raises Ψ by at most ηa log_2(4/s) ≤ ¼a. So Ψ decreases by at least ¾a, while the measure grows by at most ηa ≤ (4/3)η·(decrease of Ψ). At the beginning Ψ ≤ log_2(4/s). So the total growth is ≤ (4/3)η log_2(4/s) ≤ ⅓, the measure stays ≤ 2, and the claim follows. ∎
*Remarks.* (a) With η = ε/(4log_2(4/s)) the growth is ≤ ε. If s ≥ T^{−A}, then η ≥ cε/(A log T): in a removal lemma a loss (C/η)^{C} is a power of log T. (b) The lemma speaks about COMPONENTS. For the h-clusters of S^♯ the inequality may fail: two long chains of short components with gaps < h may have distance h. Such chains must be treated as families of short pieces, not as long clusters.

## 6. How large is the loss next to a chain of long clusters? [exact values for one interval Σ; no part of a proof]
J = a tiny interval at 0, long clusters ±[d_i,d_iQ/2], d_i = Q^{i−1}, i = 1,…,n; gap h = 1, b_0 = longest length. For Σ = one interval content(J) = 2π|Σ|u_S(0), so the loss is the normal derivative of the Martin function at 0 (code_T/chain.py, chain2.py):
 Q = 10: 1.74, 3.11, 5.55, 9.90 (n = 1,…,4); Q = 100: 9.45, 93.8, 933, 9267; Q = 1000: 65.8, 4602, 3.22·10⁵ (n = 1, 2, 3); Q = 10⁴: 505, 2.73·10⁵, 1.48·10⁸.
The factor per scale is close to Q/(2log Q+1): 1.79, 9.9, 70, 541. So for Q = T^k the loss is almost LINEAR in b_0/h (209 times (b_0/h)^{1/2} for Q = 10⁴, n = 3), although every long cluster L has dist(J,L) ≥ (2/Q)|L|. A bound with (b_0/h)^{1−α}, α > 0 fixed, needs dist(L,L′) ≥ η min(|L|,|L′|) also for the pairs of long clusters (here Q ≤ 4/η), as line B assumes.

## 7. Thin points, all scales at once [proved, unconditional]
**Lemma T11.** There are absolute constants C_5, C such that: let |S| = 1, |Σ| = T ≥ 2, ℛ a finite set of positive numbers, D ≥ 1. For R ∈ ℛ let Σ^{(R)} = Σ+[−C_5T/R,C_5T/R] and
 S_thin = {x ∈ S : |S∩(x−2R,x+2R)|·|Σ^{(R)}| ≤ D for some R ∈ ℛ}.
Then E(S,Σ) ≤ E(S∖S_thin,Σ)+C D+C log T+2log(1+#ℛ). The same with S and Σ exchanged.
*Proof.* Let F ∈ PW_Σ, ‖F‖ = 1, δ = ∫_{ℝ∖S}|F|²; by (N) δ ≥ c_0e^{−C_0T}. Fix R ∈ ℛ; k = ⌈C_0T⌉+2, B = 2ek/(πR), φ_w(x) = (sin(πB(x−c_w)/k)/(πB(x−c_w)/k))^k, where the w form a partition of ℝ into intervals of length ℓ = 2k^{1/2}/(πB) = R/(ek^{1/2}) with centres c_w. The spectrum of φ_w lies in an interval of length B centred at 0. On w the argument has modulus ≤ k^{−1/2}, so φ_w² ≥ c > 0 there. For |x−c_w| ≥ R: φ_w² ≤ (k/(πB|x−c_w|))^{2k} = (2e)^{−2k}(R/|x−c_w|)^{2k}. Hence Σ_wφ_w² ≤ Ck^{1/2} and Σ_wφ_w²1_{|x−c_w|≥R} ≤ Ck^{1/2}e^{−2C_0T}. If w contains a point x ∈ S that is thin for R, then (c_w−R,c_w+R) ⊂ (x−2R,x+2R) (ℓ ≤ R), and Fφ_w has its spectrum in Σ+[−B/2,B/2] ⊂ Σ^{(R)}, if C_5 is large. (N) for the pair (S∩(c_w−R,c_w+R),Σ^{(R)}) gives
 c∫_w|F|² ≤ c_0^{−1}e^{C_0D}(∫_{ℝ∖S}|F|²φ_w²+∫_{|x−c_w|≥R}|F|²φ_w²).
Sum over these w: ∫_{thin for R}|F|² ≤ CT^{1/2}e^{C_0D}(δ+e^{−2C_0T}) ≤ C′T^{1/2}e^{C_0D}δ. Sum over R ∈ ℛ, and finish as for Corollary T5. ∎

**Corollary T12 (comparison of the coarse structures).** Let S* = S∖S_thin. Then for R ∈ ℛ
 |S*+[−R,R]| ≤ (10T/D)·N_Σ(R), N_Σ(R) := |Σ^{(R)}|·R/T
(up to a constant the number of intervals of length T/R that are needed to cover Σ). In the same way for Σ* (thin points removed with respect to S; r ∈ ℛ′): |Σ*+[−r,r]| ≤ (10T²/D)·N_S(r), N_S(r) := |S+[−C_5T/r,C_5T/r]|·r/T.
*Proof.* Choose a maximal family of points x_i ∈ S* with mutual distances ≥ 4R. The intervals (x_i−2R,x_i+2R) are disjoint and contain more than D/|Σ^{(R)}| of S each; so their number is < |Σ^{(R)}|/D, and S*+[−R,R] is covered by the intervals (x_i−5R,x_i+5R). So the measure is ≤ 10R|Σ^{(R)}|/D = 10(T/D)N_Σ(R). For Σ* the intervals contain more than D/|S^{(r)}| of Σ, |Σ| = T: 10rT|S^{(r)}|/D = 10(T²/D)N_S(r). ∎
With D = T^{1−c}: |S*_R| ≤ 10T^cN_Σ(R). This is a version of the consequence (a) of Theorem U1 for all scales at the same time; the number of scales enters only through its logarithm.
