Curated by Paata Ivanisvili

# N132 (Sidon): blind reconstruction

Started: Tue Dec 29 11:08:45 PM PST 2026. Finished: Tue Dec 29 11:50:21 PM PST 2026. **Verdict: Theorems X, W, Z(a), Z(b), Z(c) and both special cases PROVED, level 1, statements unchanged** (table in Section 9).
Input: `blind_inputs/n132_sidon_blind_statements.md` (the only file opened on this subject).
Note: the md5 of the input file is 7833c4213743fdc0e31917303df93b2b (43 lines); the task names 11367f9c... . I work with the file as it is.
Disclosure: earlier in this project I wrote text C for N133 and a note on N131; I have not seen any text on N132.

## Plan (written first; the proofs below follow it)
Notation: f = Σ f_λ e_λ, finite spectra (enough, all hypotheses pass to finite subsets). T_G = P_Λ G P_Λ.
1. **Reduction (R).** If for μ(E) ≥ m/2 there is a subspace V_E of codimension ≤ N on which ∫_E|f|² ≥ c‖f‖², then the full inequality follows for μ(E) ≥ m (translations by kτ, almost linear dependence, Turan-Nazarov on progressions, the set of smallness grows by a fixed amount; stop when the measure is > 1/2).
2. **Theorem W.** Level function ℓ(a) = 2p(a), ℓ(b) = 2q(b)+1: in 𝒬 the larger element has level +1. Twist f^θ = Σ e^{2πiθℓ(λ)} f_λ e_λ. Then |f^θ|² = ‖f‖² + 2Re(e^{2πiθ}k) + (square-summable error), k has one-sided spectrum. Certificate: 1_E − tF, F outer, |F| = 1 on E and δ off E.
3. **Theorems X, Z(b), (c).** Elimination: P(Gf) is small if G is analytic and small off E; G̑(0) >> δ. So the first component C_1 is small, then C_2, ... Rich differences: matchings after removal of boundedly many points, with a function W_r, Ŵ_r(r) = 0.
4. **Theorem Z.** Level sets and the count of singular values: medium multiplicities are small by the energy condition, low ones by a counting argument.

## 0. Conventions
All spectra are finite: C(E,Λ) is the supremum of C(E,Λ′) over the finite Λ′ ⊂ Λ (partial sums), and all hypotheses pass to subsets. e_λ(x) = e^{2πiλx}, ‖·‖ is the norm of L²(𝕋), f = Σ_λ f_λ e_λ. L²_Λ = span{e_λ : λ ∈ Λ}. [N93] = Nazarov 1993. Quoted: **(TN)** [N93, Theorem 1.5]: p(t) = Σ_{i≤n} b_i e^{2πiω_i t}, ω_i real, I an interval, S ⊂ I measurable, |S| > 0: sup_I|p| ≤ (C_0|I|/|S|)^{n−1} sup_S|p|. **(Zy)**: C(E,A), C(E,B) ≤ F_R(μ(E)). **(>½)**: C(E,A∪B) ≤ C_*(R) if μ(E) ≥ 2/3.

## 1. Lemma R (reduction to finite codimension)
**Lemma R.** Let 0 < m ≤ 2/3, N ≥ 1, 0 < c ≤ 1, C_* ≥ 1. There is C_1 = C_1(m,N,c,C_*) such that: if Λ is finite and
(i) for every E with μ(E) ≥ m/4 there is a subspace V_E ⊂ L²_Λ of codimension ≤ N with ∫_E|f|² ≥ c‖f‖² on V_E,
(ii) ‖f‖² ≤ C_*∫_E|f|² on L²_Λ whenever μ(E) ≥ 2/3,
then C(E,Λ) ≤ C_1 for all E with μ(E) ≥ m.

*Proof.* κ := m/(64(N+1)), κ′ := κ/20.
**Claim.** For every α⁺ ∈ (0,1) there is α ∈ (0,α⁺), depending on α⁺, m, N, c only, such that: if ‖f‖ = 1, m/2 ≤ μ(E) ≤ 2/3 and |f| ≤ α on E, then |f| ≤ α⁺ on a set E⁺ with μ(E⁺) ≥ μ(E)+κ/4.

(1) *The scale.* φ(t) = μ(E∖(E−t)) is continuous, φ(0) = 0. D(s) = (1/2s)∫_{−s}^s φ is continuous on (0,½], tends to 0 for s → 0, and D(½) = μ(E)(1−μ(E)) ≥ m/6 > κ. Fix s with D(s) = κ.

(2) *Almost dependent translates.* Let t = (t_0,…,t_N) be uniform in [−s,s]^{N+1}, E_t = ∩(E−t_k). Then μ(E_t) ≥ μ(E)−Σφ(t_k), and the mean of Σφ(t_k) is (N+1)κ = m/64. So the set 𝒯 of the t with μ(E_t) ≥ m/4 has probability ≥ 15/16. For t ∈ 𝒯 there is a unit vector (c_k) with u = Σc_k f(·+t_k) ∈ V_{E_t}; so ‖u‖² ≤ c^{−1}∫_{E_t}|u|² ≤ (N+1)α²/c. The Gram matrix Γ(t) of the functions f(·+t_k) has trace N+1 and least eigenvalue ≤ (N+1)α²/c; so det Γ(t) ≤ (N+1)^{N+1}α²/c on 𝒯. With the probability measure ν = Σ|f_λ|²δ_λ (Cauchy–Binet)
det Γ(t) = (1/(N+1)!) ∫|Δ(λ;t)|² dν^{N+1}(λ), Δ(λ;t) = det(e^{2πiλ_j t_k})_{j,k=0..N}.

(3) *Separated frequencies.* For 0 < ρ ≤ ¼ call λ = (λ_0,…,λ_N) separated if |λ_j−λ_l| ≥ ρ/s for j ≠ l. *There is η = η(N,ρ) > 0 with P{|Δ(λ;t)| ≤ η} ≤ 1/16 for separated λ.* Let p(t) = Σ_{j≤N} b_j e^{2πiλ_j t}. For T ≥ (N+1)/ρ the mean of |p|² over [−Ts,Ts] is ≥ ½Σ|b_j|², since the off-diagonal terms are at most 1/(2πTρ) (Gershgorin). By (TN) sup_{[−s,s]}|p| ≥ c_1(N,ρ)(Σ|b_j|²)^{1/2}, and by (TN) again P{t ∈ [−s,s] : |p(t)| ≤ h} ≤ C(h/(c_1|b|))^{1/N}. Expand Δ along the column of t_N: the coefficient b_N is the minor of (λ_0..λ_{N−1};t_0..t_{N−1}). So the assertion follows by induction on N (for N = 0, |Δ| = 1).
Hence for separated λ: P{t ∈ 𝒯, |Δ| > η} ≥ 7/8. We integrate the two formulas of (2) over 𝒯: ν^{N+1}{λ separated} ≤ C_2α², C_2 = C_2(N,ρ,c).

(4) *Clusters.* Let γ be the smallest ν-mass outside of N open windows {|λ−ω_i| < ρ/s}. If we choose λ_0 arbitrarily, then λ_1 outside the window of λ_0, and so on, we see ν^{N+1}{separated} ≥ γ^N. So γ ≤ (C_2α²)^{1/N}, and f = F_1+…+F_n+G, n ≤ N, with disjoint spectra, |λ−ω_i| < ρ/s on spec F_i, ‖G‖² ≤ γ. For |t| ≤ s write f(x+t) = p_x(t)+q_x(t), p_x(t) = Σ_i F_i(x)e^{2πiω_i t}. By orthogonality ‖q_·(t)‖ ≤ ‖G‖+2πρ =: β for |t| ≤ s.

(5) *The new set.* ψ(x) = (1/2s)|{t ∈ [−s,s] : x+t ∈ E}|, Ê = {ψ ≥ κ′}, B(x) = (1/2s)∫_{−s}^s|q_x(t)|²dt, E⁺ = {x ∈ Ê : B(x) ≤ β, |q_x(0)|² ≤ β}. By Chebyshev μ(Ê∖E⁺) ≤ 2β. For x ∈ E⁺ the set S_x = {t : |t| ≤ s, x+t ∈ E, |q_x(t)|² ≤ 2β/κ′} has the density ≥ κ′/2 in [−s,s], and |p_x| ≤ α+(2β/κ′)^{1/2} on S_x. So (TN) gives
|f(x)| ≤ |p_x(0)|+β^{1/2} ≤ (2C_0/κ′)^{N−1}(α+(2β/κ′)^{1/2})+β^{1/2}.
Choose first ρ, then α (depending on ρ) so small that this is ≤ α⁺ and that 2β ≤ κ/8.

(6) *Its measure.* ∫_E(1−ψ) = D(s) = κ and ∫ψ = μ(E). Cover 𝕋 by ≤ ⌈1/s⌉ intervals of length ≤ s; if such an interval J contains a point x ∈ E∖Ê, then J ⊂ [x−s,x+s] and μ(E∩J) ≤ 2sκ′. So μ(E∖Ê) ≤ 3κ′. Hence
μ(Ê)−μ(E) = ∫(1_Ê−ψ) ≥ ∫_{E∩Ê}(1−ψ)−κ′ ≥ κ−4κ′ = 4κ/5, and μ(E⁺) ≥ μ(E)+4κ/5−κ/8 ≥ μ(E)+κ/4. The claim is proved.

*End of the proof of Lemma R.* Let J_0 = ⌈4/κ⌉, α_{J_0} = (2C_*)^{−1/2}, and let α_{j−1} belong to α⁺ = α_j in the claim. Let ‖f‖ = 1, μ(E) ≥ m and suppose ∫_E|f|² ≤ α_0²m/2. Then |f| ≤ α_0 on a set E_0 ⊂ E with μ(E_0) ≥ m/2. As long as μ(E_j) < 2/3 the claim gives E_{j+1} with μ(E_{j+1}) ≥ μ(E_j)+κ/4 and |f| ≤ α_{j+1} on E_{j+1}. After at most J_0 steps μ(E_j) ≥ 2/3 and |f| ≤ α_{J_0} on E_j, so by (ii) 1 ≤ C_*α_{J_0}² = ½, a contradiction. So ∫_E|f|² ≥ (α_0²m/2)‖f‖². ∎

*Remark.* (ii) holds for A∪B by (>½) with C_* = C_*(R). So for X, W, Z it is enough to prove (i) for every m, with N and c depending on the allowed data only.
(If μ(E) ≥ 2/3, pass to a subset of measure exactly 2/3; so C_* = F_R(2/3) works.)

## 2. Theorem W: PROVED
**Lemma H.** Let M be a matrix on ℓ²(Λ), Λ finite, with Hilbert–Schmidt norm ≤ H. For η > 0 there is a subspace of codimension ≤ H²/η² on which ‖Mx‖ ≤ η‖x‖ (singular values). For finitely many matrices intersect the subspaces.

**Outer function.** For μ(E) ∈ (0,1) and 0 < δ < 1 let F = F_{E,δ} ∈ H^∞ be the outer function with |F| = 1 on E, |F| = δ on E^c, F̂(0) > 0; then F̂(n) = 0 for n < 0 and F̂(0) = exp∫log|F| = δ^{1−μ(E)}.

*Proof of (i) for W.* Let 0 < m < 1, μ(E) ≥ m (for μ(E) = 1 nothing is to prove).
*Levels.* ℓ(a) = 2p(a) on A, ℓ(b) = 2q(b)+1 on B. By (W2), if (a,b) ∈ 𝒬, then the larger one of the numbers a, b has the level of the smaller one plus 1: for a < b, ℓ(b)−ℓ(a) = 2(q(b)−p(a))+1 = 1; for a > b, ℓ(a)−ℓ(b) = 2(p(a)−q(b))−1 = 1.
For θ ∈ ℝ let f^θ = Σ e^{2πiθℓ(λ)}f_λe_λ. For a real bounded w
∫w|f^θ|² = ŵ(0)‖f‖² + 2Re(e^{−2πiθ}β(w)) + Err(w,θ), β(w) = Σ f_λ f̄_{λ′} ŵ(λ′−λ),
where β is the sum over the ordered pairs with λ < λ′, {λ,λ′} = {a,b}, (a,b) ∈ 𝒬, and Err contains the pairs λ ≠ λ′ inside A, inside B, and the pairs outside 𝒬. For given n ≠ 0 at most 2R+2K of the latter ordered pairs have λ′−λ = n. So Err(w,θ) is the quadratic form of a matrix with H² ≤ (2R+2K)‖w‖². The functional β is defined and linear for all complex w ∈ L^∞, and **β(G) = 0 if Ĝ(n) = 0 for all n > 0.**

*Certificate.* Let δ = 4^{−1/m}, F = F_{E,δ}, G = F̄, t = ½δ^{1−m}, H = 1_E−tG. On E |1−tG| ≤ 1−t Re G+t²/2, and Re∫_E G ≥ Ĝ(0)−δ ≥ δ^{1−m}−δ. Since 2δ ≤ ½δ^{1−m},
∫|H| ≤ μ(E)−t(δ^{1−m}−2δ)+t²/2 ≤ μ(E)−κ, κ := δ^{2−2m}/8 = κ(m) > 0.
Let L = L(m) ≥ 3 be such that 2(1/cos(π/L)−1) ≤ κ/2. At each point write H(x) as a combination with coefficients ≥ 0 of the two L-th roots of unity next to its direction: H = Σ_{i<L} e^{2πii/L}w_i, w_i ≥ 0, Σw_i ≤ |H|/cos(π/L) ≤ 4. So ∫Σw_i ≤ μ(E)−κ/2. With θ_i = −i/L
0 ≤ Σ_i∫w_i|f^{θ_i}|² = (∫Σw_i)‖f‖² + 2Re β(H) + ΣErr(w_i,θ_i), β(H) = β(1_E)−tβ(G) = β(1_E),
and ∫_E|f|² = μ(E)‖f‖²+2Re β(1_E)+Err(1_E,0). Subtract:
∫_E|f|² ≥ (κ/2)‖f‖² − |Err(1_E,0)| − Σ_i|Err(w_i,θ_i)|.
By Lemma H the L+1 errors are ≤ κ/(4(L+1))·‖f‖² on a subspace of codimension N ≤ N(m,R,K). There ∫_E|f|² ≥ (κ/4)‖f‖². This is (i), and Lemma R gives Theorem W. ∎
*Special case of W.* Let 𝒬 be the set of the pairs (a,b) in neighbouring blocks of one Λ_y. If I_1 ⊂ A, put p = k on I_{2k+1} and q = k−1 on I_{2k}; if I_1 ⊂ B, put q = k on I_{2k+1} and p = k on I_{2k}. Then (W2) holds in every cluster, and (W1) is the assumption. ∎

## 3. Tools for Theorem X
**Lemma 3.1 (outer functions with one zero coefficient).** For 0 < m < 1, M ≥ 1 there is δ = δ(m,M) ∈ (0,1) such that for μ(E) ≥ m and every integer r ≥ 1 there is W ∈ H^∞ with |W| ≤ w := 1_E+δ1_{E^c}, Ŵ(0) = Mδ, Ŵ(r) = 0. There is also such a W without the condition at r.
*Proof.* Take δ with m²log(1/δ) = 2log(4M)+2; then δ^{−m} ≥ M. Without the condition at r take a multiple of F_{E,δ}. With it, let d be the distance of 1 from the closed subspace ℂz̄^r+H¹_0 of L¹(w dx), H¹_0 = {φ ∈ L¹ : φ̂(n) = 0, n ≤ 0}. By Hahn–Banach there is W, |W| ≤ w, with ∫W = d, ∫z̄^rW = 0, ∫φW = 0 on H¹_0; that is Ŵ(0) = d, Ŵ(r) = 0, W ∈ H^∞. So we have to show d ≥ Mδ. Suppose q = 1+cz̄^r+φ and ∫|q|w < Mδ. Then ∫_E|q| < Mδ, ∫_{E^c}|q| < M. Q = z^rq = c+z^r(1+φ) ∈ H¹. By Jensen's inequality for H¹ functions, and for the concave log on E and E^c (x log(1/x) ≤ 1/e),
log|c| ≤ ∫log|Q| ≤ μ(E)log(Mδ)+(1−μ(E))log M+1, so |c| ≤ eMδ^m;
0 ≤ ∫log|1+φ| = ∫log|Q−c| ≤ μ(E)log(Mδ+|c|)+log(M+|c|)+1 ≤ m log(4Mδ^m)+log(4M)+1 < 0 by the choice of δ, a contradiction. ∎

**Lemma 3.2 (heavy points).** Let w_n ≥ 0, Σ_{n≥1}w_n ≤ 1, w_n ≤ ζ/2 for n ∈ 𝒩, and let N(y) ⊂ 𝒩, y ∈ Y, be sets such that for n ≠ n′ at most R of the y have n, n′ ∈ N(y). Then σ(y) := Σ_{n∈N(y)}w_n ≥ ζ for at most 2R/ζ² points y.
*Proof.* For such y, Σ_{n≠n′∈N(y)}w_nw_{n′} ≥ σ²−(ζ/2)σ ≥ ζ²/2. The sum over y is at most RΣw_nw_{n′} ≤ R. ∎

**Lemma 3.3.** If 𝒫 satisfies (T1) and C, D are finite, then 𝒫 = 𝒫_1 ⊔ 𝒫_2 such that in 𝒫_1 every c, in 𝒫_2 every d belongs to at most 2Q pairs.
*Proof.* Every nonempty C′∪D′ contains a point that belongs to at most 2Q pairs of 𝒫∩(C′×D′) (mean degree). Remove such points one after the other and give the pairs that disappear to the removed point. ∎

## 4. Theorem X: PROVED
**Proposition 4.1.** Let R(A), R(B) ≤ R, let C, S be disjoint subsets of A and D ⊂ B (or with A, B exchanged), all finite, (C,D) thin on the side + with K, Q. Let 0 < m, ρ < 1. There are A_0 = A_0(m,ρ) and N = N(m,ρ,R,K,Q) such that for every E with μ(E) ≥ m there is a subspace V ⊂ L²_{C∪S∪D} of codimension ≤ N with
‖f_C‖ ≤ ρ‖f‖ + A_0(∫_E|f|²)^{1/2} for f ∈ V, where f_C = Σ_{c∈C}f_ce_c.
*Constants, in this order:* M = 4/ρ; δ = δ(m,M) (Lemma 3.1); ζ_0 = δ²/(16Q), η = (ζ_0/2)^{1/2}, L_0 = η^{−2}; ζ_1 = ζ_0/L_0, η′ = (ζ_1/2)^{1/2}.
*Proof.* Let w, W_0 (no condition), W_r be as in Lemma 3.1, Ŵ(0) = Mδ for all of them. 𝒮 := {n ≥ 1 : |Ŵ_0(n)| > η}, #𝒮 ≤ L_0. For r ∈ 𝒮 let 𝒮_r = {n ≥ 1 : |Ŵ_r(n)| > η′}, #𝒮_r ≤ η′^{−2}.
*Classes.* c ∈ C has class r ∈ 𝒮 if c−r ∈ D, and class 0 if there is no such r. For given n ≠ n′ at most R points c have c−n, c−n′ ∈ D (R(B) ≤ R). So, up to a bounded number of points c, which we delete, the class κ(c) is unique, and a point c of class r ∈ 𝒮 has no d ∈ D with c−d ∈ 𝒮_r∖{r}. (Deleting a point λ means: we put the condition f_λ = 0 on V.) Write W^c = W_{κ(c)}.
*Test.* For u ∈ ℓ²(C) let Φ_u = Σ_c ū_cW^ce_{−c}. Since ∫e_λW^ce_{−c} = Ŵ^c(c−λ), which is 0 for λ > c,
(4.1) ∫fΦ_u = MδΣ_cū_cf_c + Σ_{c>λ}ū_cŴ^c(c−λ)f_λ.
(a) *λ ∈ C∪S, or λ = d ∈ D with (c,d) ∉ 𝒫:* at most R+K pairs have the same difference n = c−λ > 0, so the squared Hilbert–Schmidt norm is ≤ (R+K)Σ_nΣ_κ|Ŵ_κ(n)|² ≤ (R+K)(L_0+1).
(b) *(c,d) ∈ 𝒫, c > d.* If κ(c) = 0, then c−d ∉ 𝒮 and |Ŵ^c(c−d)| ≤ η; if κ(c) = r, then either c−d = r and the coefficient is 0, or |Ŵ^c(c−d)| ≤ η′. Split 𝒫 = 𝒫_1⊔𝒫_2 (Lemma 3.3). The part of 𝒫_1 is at most ‖u‖(2QΣ_dσ_d|f_d|²)^{1/2}, σ_d = Σ_{c:(c,d)∈𝒫_1, c>d}|Ŵ^c(c−d)|²; the part of 𝒫_2 at most ‖f‖(2QΣ_cτ_c|u_c|²)^{1/2}, τ_c = Σ_{d:(c,d)∈𝒫_2, c>d}|Ŵ^c(c−d)|². For each class κ we apply Lemma 3.2 to w_n = |Ŵ_κ(n)|², with ζ = ζ_0 if κ = 0 and ζ = ζ_1 if κ ∈ 𝒮, to the sets {n = c−d} belonging to d (two of its elements n, n′ give c, c′ ∈ C with c−c′ = n−n′, so at most R points d) and to those belonging to c (the same with D). After deleting a bounded number of points c and d we have σ_d, τ_c ≤ ζ_0+L_0ζ_1 = 2ζ_0. So (b) contributes at most 2(4Qζ_0)^{1/2}‖u‖‖f‖ = δ‖u‖‖f‖.
(c) *Size of Φ_u.* ∫_{E^c}|Φ_u|² = Σ_{c,c′}ū_cu_{c′}v̂_{κ(c)κ(c′)}(c−c′) with v_{κκ′} = 1_{E^c}W_κW̄_{κ′}, |v_{κκ′}| ≤ δ². The diagonal gives ≤ δ²‖u‖², the rest is the form of a matrix with squared Hilbert–Schmidt norm ≤ RΣ_{κ,κ′}‖v_{κκ′}‖² ≤ R(L_0+1)²δ⁴. In the same way for E, with 1 in place of δ. So for u in a subspace of bounded codimension ‖Φ_u1_{E^c}‖ ≤ √2 δ‖u‖ and ‖Φ_u1_E‖ ≤ √2‖u‖.
Now let V be the set of the f for which f_λ = 0 at the deleted points, g := f_C (as a vector) lies in the subspace of (c), and the matrix of (a) has the norm ≤ δ on f (Lemma H). The codimension is ≤ N(m,ρ,R,K,Q). Take u = g in (4.1); with ε = (∫_E|f|²)^{1/2}
Mδ‖g‖² ≤ (√2 ε + √2 δ‖f‖)‖g‖ + δ‖g‖‖f‖ + δ‖g‖‖f‖,
so ‖g‖ ≤ (4/M)‖f‖+(√2/(Mδ))ε = ρ‖f‖+A_0ε. ∎

**Proof of (i) for Theorem X.** If the pair (C,D) is thin on the side −, apply the proposition to f̄ (spectra −C, −S, −D). So for each j, with C = C_j, D = D_j and S the union of the C_i, i > j, that lie in the same set A or B as C_j, the proposition holds for every ρ_j. Apply it to f_{≥j} = Σ_{i≥j}f_{C_i}. Let ‖f‖ = 1, x_j = ‖f_{C_j}‖, ε = (∫_E|f|²)^{1/2}; then (∫_E|f_{≥j}|²)^{1/2} ≤ ε+Σ_{i<j}x_i, and on a subspace of bounded codimension
x_j ≤ ρ_j+A_0(m,ρ_j)(ε+Σ_{i<j}x_i), 1 ≤ j ≤ J.
Put s_J = 1/(2√J), ρ_j = s_j/2, s_{j−1} = s_j/(4J(1+A_0(m,ρ_j))), backwards from j = J, and ε_0 = min_j s_j/(4(1+A_0(m,ρ_j))). If ε ≤ ε_0, then by induction on j x_j ≤ s_j/2+s_j/4+s_j/4 = s_j ≤ 1/(2√J), so 1 = Σx_j² ≤ ¼, a contradiction. So ∫_E|f|² ≥ ε_0²‖f‖² on this subspace; ε_0 depends on m and J, the codimension on m, R, K, Q, J. Lemma R gives Theorem X. ∎

*Special case of X.* Let I_1(y), I_2(y), … be the blocks of Λ_y. Let C_{2i−1} be the union of the sets I_i(y) ⊂ A and C_{2i} the union of the sets I_i(y) ⊂ B, 1 ≤ i ≤ J. If c ∈ C_j and d ∈ D_j lie in the same cluster, then the block of d has a larger index than that of c (it cannot have the same index), so c < d. So all pairs with c−d > 0 belong to different clusters, and (C_j,D_j) is thin on the side + with 𝒫 = ∅ and K. ∎

## 5. The energy condition and singular values
**Proposition 5.1.** For R ≥ 1, 0 < κ < 1 there is ε_1 = ε_1(R,κ) > 0, and for every K ≥ 2 there are η_1 > 0 and N_1, depending on R, κ, K, such that: if A, B are finite, R(A), R(B) ≤ R, (A,B) satisfies E(𝓡,K,ε_1), and t_r (r ∈ ℤ) are complex numbers, t_r = 0 for r ∉ 𝓡, |t_r| ≤ η_1, Σ|t_r|² ≤ 1, then the matrix T = (t_{a−b})_{a∈A,b∈B} has at most N_1 singular values ≥ κ.

*Proof.* Let N be their number, Ty_i = s_ix_i, s_i ≥ κ, x_i and y_i orthonormal, Z_{ab} = Σ_i x̄_i(a)y_i(b), u_r = |t_r|. Then
(5.1) κN ≤ Σ_i⟨Ty_i,x_i⟩ = Σ t_{a−b}Z_{ab} ≤ Σ_r u_r|Σ_{a−b=r}Z_{ab}|.
ρ(a) = Σ_i|x_i(a)|² and τ(b) = Σ_i|y_i(b)|² are ≤ 1, Σρ = Στ = N, |Z_{ab}|² ≤ ρ(a)τ(b), Σ|Z_{ab}|² = N. Levels: A_s = {2^{−s−1} < ρ ≤ 2^{−s}}, B_t = {2^{−t−1} < τ ≤ 2^{−t}}, s, t ≥ 0; n_s = #A_s, m_t = #B_t, N_s = Σ_{A_s}ρ, N′_t = Σ_{B_t}τ. So n_s ≤ 2^{s+1}N_s, m_t ≤ 2^{t+1}N′_t, and |Z_{ab}| ≤ 2^{−(s+t)/2} on A_s×B_t.

*Far levels.* Let c_0 ∈ ℕ and q_r⁺ = Σ|Z_{ab}| over a−b = r, s(a) ≥ t(b)+c_0. In Σ_r(q_r⁺)² the terms (a,b) = (a′,b′) give ≤ N. For a ≠ a′, a−b = a′−b′, the product |Z_{ab}Z_{a′b′}| is ≤ 2^{−t(b)−t(b′)−c_0}, and for given b ≠ b′ there are at most R pairs (a,a′). So these terms give ≤ R2^{−c_0}(Σ_b2^{−t(b)})² ≤ 4R2^{−c_0}N². The same holds for q_r⁻ (t ≥ s+c_0). We fix c_0 = c_0(R,κ) with 4R2^{−c_0} ≤ κ²/128. If N ≥ 128/κ², then far levels contribute to (5.1) at most 2(N+4R2^{−c_0}N²)^{1/2} ≤ κN/4.

*Near levels, |s−t| < c_0.* Let ν_r = ν_r(A_s,B_t), n = max(n_s,m_t).
(M) r with K ≤ ν_r ≤ n/K: by the energy condition the contribution is ≤ 2^{−(s+t)/2}(Σν_r²)^{1/2} ≤ ε_1^{1/2}2^{−(s+t)/2}(n_s+m_t) ≤ 2·2^{c_0/2}ε_1^{1/2}(N_s+N′_t). The sum over the near pairs is ≤ 8c_02^{c_0/2}ε_1^{1/2}N ≤ κN/8 for a suitable ε_1(R,κ).
(H) r with ν_r ≥ K, ν_r > n/K. *If n ≥ 2K²R, there are fewer than 2K such r:* for 2K of them the sets {b ∈ B_t : b+r ∈ A_s} have more than n/K elements and pairwise at most R common ones, so m_t > 2n−2K²R ≥ n. So the contribution is ≤ 2Kη_1min(n_s,m_t)2^{−(s+t)/2}. With min ≤ n_s for s ≤ t and min ≤ m_t for t < s the sum is ≤ 2Kη_1·14N ≤ κN/8 if η_1 ≤ κ/(224K). If n < n_* := 2K²R, the contribution is ≤ η_1n_sm_t2^{−(s+t)/2}, in total ≤ 12η_1n_*² ≤ 1 if η_1 ≤ 1/(12n_*²).
(L) r with ν_r < K. Fix j = t−s, |j| < c_0, and let q_r^s = Σ|Z_{ab}| over (a,b) ∈ A_s×B_{s+j}, a−b = r, if ν_r(A_s,B_{s+j}) < K, and q_r^s = 0 otherwise. Then Σ_r(q_r^s)² ≤ Kz_s, z_s = Σ_{A_s×B_{s+j}}|Z_{ab}|², Σz_s ≤ N. For s < s′
Σ_r q_r^sq_r^{s′} ≤ max_r q_r^{s′}·Σ_r q_r^s ≤ K2^{−s′−j/2}·n_sm_{s+j}2^{−s−j/2} ≤ 4K2^{s−s′}N_sN′_{s+j}.
We use the first bound (with Cauchy–Schwarz) for |s−s′| < c_2 and the second one for |s−s′| ≥ c_2:
Σ_r(Σ_s q_r^s)² ≤ 2c_2KN+16K2^{−c_2}N².
By Σu_r² ≤ 1 and the sum over j the contribution of (L) is ≤ 2c_0(2c_2KN+16K2^{−c_2}N²)^{1/2} ≤ κN/8, if first c_2 = c_2(K,R,κ) and then N is large, N ≥ N_1′(R,κ,K).

Altogether κN ≤ κN/4+3κN/8+1, so N ≤ 8/(3κ), or N < max(128/κ²,N_1′). ∎

## 6. Theorem Z(a): PROVED
Let 0 < m < 1. By (Zy) for the two-point sets {0,r} (R = 1) there is c_2 = c_2(m) ∈ (0,m/4] with ∫_E|x+ye^{2πirz}|²dz ≥ c_2(|x|²+|y|²) for μ(E) ≥ m/4, r ≠ 0. Put κ = c_2/8 and **ε₀(R,m) = ε_1(R,κ)**; it does not depend on K. Let (A,B) satisfy E(ℤ,K,ε₀), A, B finite, μ(E) ≥ m/4, η_1 = η_1(R,κ,K), 𝒮 = {r ≠ 0 : |1̂_E(r)| > η_1}, #𝒮 ≤ η_1^{−2}.
For r ≠ r′ in 𝒮 at most R points b have b+r, b+r′ ∈ A, and at most R points a have a−r, a−r′ ∈ B. We delete these boundedly many points (f_λ = 0 there). Then the pairs (a,b) with a−b ∈ 𝒮 form a matching (a_i,b_i). So
∫_E|f|² = [μ(E)‖f‖²+2ReΣ_i f̄_{a_i}f_{b_i}1̂_E(a_i−b_i)] + 2Re⟨Tf_B,f_A⟩ + Err.
T has the entries t_{a−b}, t_r = 1̂_E(r) for r ∉ 𝒮, 0 for r ∈ 𝒮. Err contains the pairs λ ≠ λ′ inside A and inside B; its matrix has squared Hilbert–Schmidt norm ≤ 2R. The bracket is Σ_i∫_E|f_{a_i}e_{a_i}+f_{b_i}e_{b_i}|² plus μ(E)|f_λ|² for the other λ; so it is ≥ c_2‖f‖². By Proposition 5.1 and Lemma H, on a subspace of codimension ≤ N(R,m,K), |2Re⟨Tf_B,f_A⟩| ≤ 2κ‖f‖² = c_2‖f‖²/4 and |Err| ≤ c_2‖f‖²/4. There ∫_E|f|² ≥ (c_2/2)‖f‖². This is (i) of Lemma R, which gives C(E,A∪B) ≤ F(R,m,K) for μ(E) ≥ m (for m > 2/3 use (>½)). ∎

## 7. Analytic functions with gaps in boundedly many dyadic blocks
A *block* is [2^k,2^{k+1}) ∩ ℤ, k ≥ 0. For q ∈ L¹ let neg(q) = {n ≥ 1 : q̂(−n) ≠ 0}.
**Lemma 7.1.** For m, θ′ ∈ (0,1), M ≥ 1 there is θ > 0 such that: let 𝖭 = 2^k, q ∈ L¹, q̂(0) = 1, ‖q‖_1 ≤ M, neg(q) ⊂ 𝓘′∪[𝖭,2𝖭) with 𝓘′ ⊂ [1,𝖭), μ(E) ≥ m, ∫_E|q| ≤ θ. Then there are Φ with Φ̂(0) = 1, ‖Φ‖_1 ≤ 2M, neg(Φ) ⊂ 𝓘′, and E′ with μ(E′) ≥ m/2, ∫_{E′}|Φ| ≤ θ′.
*Proof.* Q = z^{2𝖭}q ∈ H¹. Let r_0 = 1−1/(4𝖭), so r_0^{−2𝖭} ≤ 2, and q̃(x) = r_0^{−2𝖭}e^{−2πi2𝖭x}Q(r_0e^{2πix}). Then q̃^(n) = r_0^nq̂(n), so q̃^(0) = 1, neg(q̃) = neg(q), ‖q̃‖_1 ≤ 2M. Let Φ = F_𝖭*q̃ with the Fejér kernel F_𝖭 ≥ 0, F̂_𝖭(n) = (1−|n|/𝖭)_+. Then Φ̂(0) = 1, ‖Φ‖_1 ≤ 2M, and neg(Φ) ⊂ 𝓘′, since F̂_𝖭 = 0 on [𝖭,2𝖭).
Let E′ = {x : μ(E∩[x−1/(2𝖭),x+1/(2𝖭)]) ≥ m/(8𝖭)}. If one of 2𝖭 intervals J of length 1/(2𝖭) that cover 𝕋 contains a point of E∖E′, then μ(E∩J) ≤ m/(8𝖭). So μ(E∖E′) ≤ m/4 and μ(E′) ≥ m/2.
Let P be the Poisson kernel for r_0; P(v) ≥ y/(y²+4π²v²), y = 1/(4𝖭), |v| ≤ ½. Let C ≥ 1 and S = {x′ : |x′−x| ≤ C/𝖭 for some x ∈ E′}. For x′ ∈ S
γ′ := ∫P(x′−v)1_E(v)dv ≥ (m/(8𝖭))·(1/(4𝖭))/((1/16+4π²(C+1)²)/𝖭²) =: γ(m,C) > 0, which does not depend on 𝖭.
log|Q| is subharmonic: log|Q(r_0e^{2πix′})| ≤ ∫P(x′−v)log|q(v)|dv. Jensen's inequality on E and on E^c gives |Q(r_0e^{2πix′})| ≤ e·u_1^{γ′}u_2^{1−γ′} ≤ e·u_1^γu_2^{1−γ}, u_1 = P*(|q|1_E) ≤ u_2 = P*|q|. By Hölder ∫_S|q̃| ≤ 2e(∫u_1)^γ(∫u_2)^{1−γ} ≤ 2eθ^γM^{1−γ}. Since F_𝖭(v) ≤ 1/(4𝖭v²), ∫_{|v|>C/𝖭}F_𝖭 ≤ 1/(2C). Hence
∫_{E′}|Φ| ≤ ∫F_𝖭(v)∫_{E′}|q̃(x−v)|dx dv ≤ 2eθ^γM^{1−γ}+M/C.
Take C = 2M/θ′+1 and then θ small. ∎

**Lemma 7.2.** For m ∈ (0,1), M ≥ 1, D ≥ 0 there is θ_D(m,M) > 0: if q̂(0) = 1, ‖q‖_1 ≤ M, neg(q) lies in a union of D blocks, and μ(E) ≥ m, then ∫_E|q| ≥ θ_D(m,M).
*Proof.* D = 0: q ∈ H¹, 0 ≤ ∫log|q| ≤ μ(E)log∫_E|q|+log M+1, so ∫_E|q| ≥ (eM)^{−1/m}. For D ≥ 1 apply Lemma 7.1 to the largest block, with θ′ = ½θ_{D−1}(m/2,2M). If ∫_E|q| ≤ θ, then Φ and E′ contradict the case D−1. ∎
**Lemma 7.3.** For m ∈ (0,1), M ≥ 1, D₀ ≥ 0 there is δ = δ(m,M,D₀) ∈ (0,1) such that for μ(E) ≥ m, every union 𝓘 of at most D₀ blocks and every r ≥ 1 there is W ∈ H^∞ with |W| ≤ 1_E+δ1_{E^c}, Ŵ(0) = Mδ, Ŵ(r) = 0 and Ŵ = 0 on 𝓘. (The condition at r may also be omitted.)
*Proof.* δ := min(½, θ_{D₀+1}(m,2M))/M (and δ ≤ ½). As in Lemma 3.1 it is enough that ∫|q|(1_E+δ1_{E^c}) ≥ Mδ for all q = 1+Σ_{n∈𝓘∪{r}}c_nz̄^n+φ, φ ∈ H¹_0. If not, then ‖q‖_1 ≤ Mδ+M ≤ 2M, ∫_E|q| < Mδ ≤ θ_{D₀+1}(m,2M), q̂(0) = 1, and neg(q) lies in 𝓘 and the block of r: a contradiction to Lemma 7.2. ∎

## 8. Theorem Z(b), (c): PROVED
**Proposition 8.1.** Let R(A), R(B) ≤ R, let C, S be disjoint subsets of A and D ⊂ B (or with A, B exchanged), all finite. Suppose that for every K ≥ 2 there is a union 𝓘_K of at most D₀ blocks such that (C,D) satisfies E(𝓡_K⁺,K,ε(K)), 𝓡_K⁺ = {n ≥ 1 : n ∉ 𝓘_K}, where ε(K) → 0. Then the conclusion of Proposition 4.1 holds with A_0 = A_0(m,ρ,D₀) and N = N(m,ρ,R,D₀,ε(·)).
*Constants, in this order:* M = 4/ρ; δ = δ(m,M,D₀) (Lemma 7.3); κ_1 = δ/2; K_0 with ε(K_0) ≤ ε_1(R,κ_1); η = η_1(R,κ_1,K_0), L_0 = η^{−2}; κ_2 = κ_1/√L_0; K_1 with ε(K_1) ≤ ε_1(R,κ_2); η′ = η_1(R,κ_2,K_1).
*Proof.* W_0 is the function of Lemma 7.3 without condition at r and with 𝓘 = 𝓘_{K_0}; 𝒮 = {n ≥ 1 : |Ŵ_0(n)| > η}, #𝒮 ≤ L_0. For r ∈ 𝒮 let W_r be the function with Ŵ_r(r) = 0 and 𝓘 = 𝓘_{K_1}; 𝒮_r = {n ≥ 1 : |Ŵ_r(n)| > η′}. Classes, deleted points, W^c, Φ_u, (4.1) and step (c) are the same as in the proof of Proposition 4.1; so is step (a) for λ ∈ C∪S. There is no set 𝒫 now: all pairs (c,d) ∈ C×D, c > d, are treated as follows. Let C^κ be the set of the points of class κ. For c ∈ C^0 all n = c−d > 0 lie outside 𝒮, and Ŵ_0 = 0 on 𝓘_{K_0}; so the rows c ∈ C^0 form the matrix (t_{c−d}) on C^0×D with t_n = Ŵ_0(n) if n ≥ 1, |Ŵ_0(n)| ≤ η, and t_n = 0 otherwise; it is supported on 𝓡⁺_{K_0}. The pair (C^0,D) satisfies the energy condition of (C,D). By Proposition 5.1 this matrix has at most N_1(R,κ_1,K_0) singular values ≥ κ_1. For r ∈ 𝒮 and c ∈ C^r either c−d = r and Ŵ_r(r) = 0, or |Ŵ_r(c−d)| ≤ η′. So the rows of C^r form a matrix of the same kind with 𝓡⁺_{K_1}, and at most N_1(R,κ_2,K_1) of its singular values are ≥ κ_2. Hence on a subspace of bounded codimension the vectors h = f_D are mapped by the whole matrix to vectors of norm ≤ (κ_1²+L_0κ_2²)^{1/2}‖h‖ = √2κ_1‖h‖ ≤ δ‖h‖. This replaces (b) of the proof of 4.1, and the end is the same. ∎

**Proof of (i) for Theorem Z(c).** If the hypothesis for (C_j,D_j) concerns the r < 0, pass to f̄, that is, to −C_j, −D_j; then it concerns the r > 0 with the same blocks. So Proposition 8.1 holds for every j, with C = C_j, D = D_j, S the union of the C_i, i > j, in the same set A or B as C_j. The elimination in Section 4 (numbers ρ_j, s_j, ε_0, now with A_0(m,ρ,D₀)) gives ∫_E|f|² ≥ ε_0²‖f‖² on a subspace of codimension ≤ N, for μ(E) ≥ m, where ε_0 and N depend on m, R, D₀, ε(·), J. Lemma R gives (c).
**(b)** is the case J = 2, C_1 = A, C_2 = B: D_1 = B, and D_2 = ∅ satisfies every energy condition. ∎

## 9. Result
| Statement | Verdict |
|---|---|
| Theorem X, with the special case | PROVED (Sections 1, 3, 4) |
| Theorem W, with the special case | PROVED (Sections 1, 2) |
| Theorem Z(a) | PROVED (Sections 1, 5, 6); ε₀ = ε_1(R, c_2(m)/8) does not depend on K |
| Theorem Z(b), all D₀ | PROVED (Sections 1, 5, 7, 8) |
| Theorem Z(c) | PROVED (Sections 1, 5, 7, 8) |

Level 1. No statement was changed. Quoted: Nazarov 1993, Theorem 1.5 (Turan–Nazarov inequality) and the quantitative Zygmund theorem; the bound for the union of two sets if μ(E) ≥ 2/3; standard facts on H¹ (Jensen, subharmonicity), outer functions, Hahn–Banach. (Zy) is used only for two-point spectra (Section 6).

**What a second reader should check first.** (1) Lemma R, step (3): the constant η depends on N and ρ only, not on the frequencies. (2) Theorem W: β(F̄) = 0, and the L twisted functions use L+1 subspaces only. (3) Proposition 4.1(b): the points of class r have their own function W_r, so the many large coefficients of W_0 do no harm; the order of the constants. (4) Proposition 5.1: c_0 and ε_1 do not depend on K. (5) Lemma 7.1: γ(m,C) does not depend on 𝖭; here it is used that a block has a bounded ratio. (6) Proposition 8.1: two values K_0 < K_1 of K are used, one for class 0 and one for the other classes; so the condition is needed for arbitrarily large K, as it is assumed in (b).
**Remarks.** The proofs give no useful explicit functions F. In Theorem W the subspace in (i) has a codimension that is polynomial in R+K for fixed m. Lemma R is general: it applies to every class of finite spectra with (i) and (ii). The signs and the identity in Section 2 were also checked numerically on one example.
