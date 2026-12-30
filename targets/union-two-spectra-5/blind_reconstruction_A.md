Curated by Paata Ivanisvili

# N132, target union-two-spectra-5, part A: blind reconstruction

**Second round (finished Wednesday 30 December 2026, 00:55 PT; begun Wednesday 30 December 2026, 00:53 PT).** Statement files and verdicts:

| Statement file | md5 | Statements | Verdict |
|---|---|---|---|
| `targets/union-two-spectra-5/blind_statements_A.md` (first round) | 9d7aecc9a88526277df19c85dcc3b633 | S1–S11 | PROVED, level 1 (Sections 1–6) |
| `blind_inputs/n132_A5v2_blind_statements.md` (second round) | 12635f403ec440cb19b85d0d4ad78c7c | S1–S11 literally the same: the second file without its last paragraph S12 has the md5 of the first file | PROVED, level 1 (Sections 1–6) |
| the same | the same | **S12**, new; both forms (general J; J = 2 with the condition for (1,2) only) | **PROVED, level 1, both forms, statement unchanged** (Section 8) |

The result on special pairs of bounded density is S9 (Section 5); the form with a uniform family is S12. In the second round only the second file was opened, and my own two reports.

Started: Wed Dec 30 12:23:12 AM PST 2026. Finished: Wed Dec 30 12:29:24 AM PST 2026. **Verdict: S1–S11 PROVED, level 1, statements unchanged** (table in Section 7).
Input: `targets/union-two-spectra-5/blind_statements_A.md`, md5 9d7aecc9a88526277df19c85dcc3b633 (the only file opened for this task). From earlier work I use only my own report `n132_sidon_blind_reconstruction.md` (md5 80854fbb65e83a60b9ff74b79485445a), quoted below as [B1].
The md5 named in the task is 815a22aaa50963914d6a7d9702163d08; the file that I read has the md5 above (S1–S11). My verdicts are for the file above.

## Skeleton: all statements S1–S11 look true
1. **Lemma R\*** (almost uniform ⟹ uniform): Lemma R of [B1] without its hypothesis (ii). New last step: if f is tiny off a set of very small measure, random translates of f are almost orthogonal.
2. **Lemma D**: for a uniform family there are bounded w, w = 0 off E, ŵ(0) = 1, ŵ = 0 on Γ∖{0}.
3. **S1**: elimination Λ^{(J)}, …, Λ^{(1)} with these w; the rest is Hilbert–Schmidt. **S2** = S1 for 𝓜 = {{0}}. S3, S4, S5, S6 are consequences.
4. **S7, S8**: directly from Lemma R\*. 
5. **S9**: large coefficients give clusters with ≤ J points after deletion of boundedly many points; small coefficients on 𝒫 have small norm (Lemmas 3.2, 3.3 of [B1]). S10 = S9 for J = 2.
6. **S11**: increasing chain of finite sets S_0 ⊂ S_1 ⊂ …, pigeonhole for the clusters.

## 1. Lemma R\*
f = Σf_λe_λ. A family 𝓝 of subsets of ℤ is called **almost uniform** if there are functions N(·) ∈ ℕ, c(·) ∈ (0,1] on (0,1) such that for every finite subset Λ of a member of 𝓝, every m ∈ (0,1) and every E with μ(E) ≥ m there is a subspace V ⊂ L²_Λ of codimension ≤ N(m) with ∫_E|f|² ≥ c(m)‖f‖² for f ∈ V.
**Lemma R\*.** An almost uniform family is uniform; c_𝓝(m) is bounded from below by a positive number that depends only on m, N(·), c(·).
*Proof.* Trigonometric polynomials with spectrum in Λ are dense in L²_Λ; so let Λ be finite. (The case m = 1 follows from any m < 1.)

*Step 1, growth.* Let 0 < θ ≤ ½. **Claim.** There is κ = κ(m,θ,N(m/4)) > 0, and for every α⁺ ∈ (0,1) there is α ∈ (0,α⁺), depending only on α⁺, m, θ, N(m/4), c(m/4), such that: if ‖f‖ = 1, f ∈ L²_Λ, m/2 ≤ μ(E) ≤ 1−θ and |f| ≤ α on E, then |f| ≤ α⁺ on a set E⁺ with μ(E⁺) ≥ μ(E)+κ/4.
This is the claim in the proof of Lemma R in [B1], where 1−θ was 2/3. The proof (steps (1)–(6) there) uses the upper bound of μ(E) only once, for D(½) = μ(E)(1−μ(E)) > κ. Now D(½) ≥ min(m/4,θ/2) ≥ mθ/4, and we take κ = min(mθ/8, m/(64(N+1))), N = N(m/4). Then (N+1)κ ≤ m/64, κ′ = κ/20, and all other lines are unchanged. (Only the inequality of Turan and Nazarov is quoted there.)

*Step 2, sets of almost full measure.* Let n = N(½)+1, c_1 = c(½), θ = 1/(16n²), α_* = min(θ^{1/2},(c_1/(4n))^{1/2}). **Claim.** If f ∈ L²_Λ, ‖f‖ = 1, then |f| ≤ α_* is impossible on a set E_* with μ(E_*) ≥ 1−θ.
Suppose it holds. Then ∫|f| ≤ θ^{1/2}+α_* ≤ 2θ^{1/2}. For independent uniform t_1,…,t_n ∈ 𝕋 and f_k = f(·+t_k), k ≠ l, the mean of |⟨f_k,f_l⟩| is ≤ ∫∫∫|f(x+t_k)||f(x+t_l)| = (∫|f|)² ≤ 4θ. So for some choice Σ_{k≠l}|⟨f_k,f_l⟩| ≤ 4n²θ = ¼, hence ‖Σa_kf_k‖² ≥ ½Σ|a_k|² for all a ∈ ℂⁿ. The set E′ = ∩(E_*−t_k) has the measure ≥ 1−nθ ≥ ½. Since n > N(½), there is a ≠ 0 with u = Σa_kf_k ∈ V_{E′}; Σ|a_k|² = 1. All |f_k| ≤ α_* on E′. So c_1/2 ≤ c_1‖u‖² ≤ ∫_{E′}|u|² ≤ nα_*² ≤ c_1/4, a contradiction.

*Step 3.* Let μ(E) ≥ m, θ as in Step 2, J_0 = ⌈4/κ⌉, α_{J_0} = α_*, and let α_{j−1} belong to α⁺ = α_j in Step 1. If ‖f‖ = 1 and ∫_E|f|² ≤ α_0²m/2, then |f| ≤ α_0 on a set E_0 ⊂ E, μ(E_0) ≥ m/2. We apply Step 1 as long as the measure is ≤ 1−θ. After at most J_0 steps |f| ≤ α_* on a set of measure ≥ 1−θ, which contradicts Step 2. So ∫_E|f|² ≥ α_0²m/2. ∎

## 2. S1 and S2: PROVED
**Lemma H** (from [B1]). If a matrix M on ℓ²(Λ), Λ finite, has Hilbert–Schmidt norm ≤ H, then ‖Mx‖ ≤ η‖x‖ on a subspace of codimension ≤ H²/η².

**Lemma D (bounded dual functions).** Let 𝓜 be uniform, m ∈ (0,1), B = 2/(m·c_𝓜(m/2)^{1/2}). For Γ ∈ 𝓜 with 0 ∈ Γ and μ(E) ≥ m there is w ∈ L^∞(𝕋) with w = 0 off E, |w| ≤ B, ŵ(0) = 1, ŵ(k) = 0 for k ∈ Γ∖{0}.
*Proof.* Let q be a trigonometric polynomial with spectrum in Γ, ‖q‖ = 1, c = c_𝓜(m/2), A = {|q|² < c}. If μ(A) ≥ m/2, then c ≤ ∫_A|q|² < c, which is impossible. So |q| ≥ c^{1/2} on a part of E of measure ≥ m/2, and ∫_E|q| ≥ (m/2)c^{1/2}. Hence |q̂(0)| ≤ ‖q‖ ≤ B∫_E|q| for all q with spectrum in Γ. By Hahn–Banach in L¹(E) there is v ∈ L^∞(E), |v| ≤ B, with ∫_Eqv = q̂(0) for all these q. For q = e_k: v̂(−k) = 1 if k = 0, and 0 for k ∈ Γ∖{0}. Take w = v̄ on E, w = 0 off E. ∎

**Proof of S1.** The hypothesis passes to subsets of Λ (with Λ^{(j)}∩Λ′ and the same Γ_j). So by Lemma R\* it is enough to show that 𝓛(𝓜,J,T) is almost uniform. Let Λ ∈ 𝓛(𝓜,J,T) be finite, μ(E) ≥ m, and let w_j be the function of Lemma D for Γ_j. Let f^{(j)} = Σ_{λ∈Λ^{(j)}}f_λe_λ and f_{≤j} = Σ_{i≤j}f^{(i)}. For U = Σ_{λ′∈Λ^{(j)}}u_{λ′}e_{λ′}
∫_E f_{≤j}w_jŪ = Σ_{λ′}ū_{λ′}f_{λ′} + Σ_{λ′∈Λ^{(j)}}Σ_{λ∈Λ^{(i)}, i≤j, λ≠λ′}ū_{λ′}f_λŵ_j(λ′−λ).
In the last sum k = λ′−λ ≠ 0. If k has more than T representations for some i ≤ j, then k ∈ Γ_j and ŵ_j(k) = 0. The other k occur at most jT times. So the last sum is the form of a matrix with squared Hilbert–Schmidt norm ≤ jTΣ_k|ŵ_j(k)|² ≤ JTB². Let ϱ > 0. By Lemma H there is a subspace V of codimension ≤ J²TB²/ϱ² such that for f ∈ V and all j (take U = f^{(j)}, |∫_Ef_{≤j}w_jŪ| ≤ B(∫_E|f_{≤j}|²)^{1/2}‖U‖)
‖f^{(j)}‖ ≤ B(∫_E|f_{≤j}|²)^{1/2}+ϱ‖f‖ ≤ B(ε+Σ_{i>j}‖f^{(i)}‖)+ϱ‖f‖, ε = (∫_E|f|²)^{1/2}.
Let ‖f‖ = 1. From j = J down to j = 1 we get ‖f^{(j)}‖ ≤ (ϱ+Bε)(1+B)^{J−j}. Put ϱ = (1+B)^{−J}/(4√J). If ε ≤ ϱ/B, then ‖f^{(j)}‖ ≤ 1/(2√J) for all j, and 1 = Σ‖f^{(j)}‖² ≤ ¼, a contradiction. So ∫_E|f|² ≥ (ϱ/B)²‖f‖² on V. The numbers ϱ, B and the codimension depend only on m, J, T, c_𝓜. ∎

**Proof of S2.** {{0}} is uniform (c(m) = m). For Λ ∈ 𝒵_R take J = 1, T = R, Γ_1 = {0} in S1: no k ≠ 0 has more than R representations. So 𝒵_R ⊂ 𝓛({{0}},1,R). (This is the theorem of Zygmund in the form of Nazarov; it is not quoted here.) ∎

## 3. S3, S4, S5, S6: PROVED
If a family 𝓝 is uniform, then C(E,Λ) ≤ 1/c_𝓝(μ(E)) for Λ ∈ 𝓝.

**S3.** Put Λ^{(1)} = Λ_2, Λ^{(2)} = Λ_1∖Λ_2 (Λ_1 and Λ_2 need not be disjoint), T′ = max(T,R), Γ_1 = Γ_2 = {0}∪𝒦_T. A k ≠ 0 with more than T′ representations λ′−λ, λ′ ∈ Λ^{(j)}, λ ∈ Λ^{(i)}, i ≤ j, can occur only for j = 2, i = 1, since R(Λ_1), R(Λ_2) ≤ R ≤ T′. Then M(k) > T, so k ∈ 𝒦_T. Moreover R({0}∪𝒦_T) ≤ R′+2, because for each r ≠ 0 the point 0 adds at most the two pairs (0,−r), (r,0). So Λ_1∪Λ_2 ∈ 𝓛(𝒵_{R′+2},2,T′), which is uniform by S2 and S1. If {0}∪𝒦_T ⊂ Γ ∈ 𝓜, take Γ_1 = Γ_2 = Γ. ∎

**S4.** If we add equal terms on both sides, the assumption on sums of four terms gives the same for sums of two and of three terms.
(a) *R(Λ_2) ≤ 1:* r_a−r_b = r_c−r_d ≠ 0 gives {a,d} = {b,c} as multisets, a ≠ b, so a = c, b = d.
(b) *R(Λ_1) ≤ 1.* Different edges give different sums. Let k = (r_u+r_v)−(r_{u′}+r_{v′}) = (r_x+r_y)−(r_{x′}+r_{y′}) ≠ 0 with four edges uv, u′v′, xy, x′y′. Then {u,v,x′,y′} = {x,y,u′,v′} as multisets. If uv and u′v′ are disjoint, then {u,v} = {x,y} and {u′,v′} = {x′,y′}. Otherwise they have exactly one common vertex, say u = u′, v ≠ v′; then {v,x′,y′} = {x,y,v′}, so v is one of x, y, say x = v, and {x′,y′} = {y,v′}. So y is a common neighbour of v and v′, as u is. Since there is no 4-cycle, y = u, and the two representations agree.
(c) *Let T = 1.* Let k = r_u+r_v−r_w = r_{u′}+r_{v′}−r_{w′} ≠ 0 be two different representations, uv, u′v′ ∈ ℰ. Then {u,v,w′} = {u′,v′,w}. If w ∉ {u,v}, then w = w′ and {u,v} = {u′,v′}, which is excluded. So w ∈ {u,v}, and k is r_v or r_u. Hence 𝒦_1 ⊂ Λ_2 and R(𝒦_1) ≤ 1.
S3 with R = T = R′ = 1 gives an absolute function Φ. ∎

**S5.** Induction on s. For s = 1, ∂_{T_1}Λ = {0} means Λ ∈ 𝒵_{T_1}; use S2. Let s ≥ 2 and let 𝓓 be the family of all Γ with ∂_{T_s}⋯∂_{T_2}Γ = {0}; it is uniform by induction, with constants that depend on T_2,…,T_s. If ∂_{T_s}⋯∂_{T_1}Λ = {0}, then Γ_1 := ∂_{T_1}Λ ∈ 𝓓 contains 0 and all k ≠ 0 with more than T_1 representations. So Λ ∈ 𝓛(𝓓,1,T_1), which is uniform by S1. ∎

**S6.** Otherwise R(𝒦_T^{(n)}) ≤ R′ for some T, R′ and infinitely many n. For these n, by S3, C(E_n,Λ_1^{(n)}∪Λ_2^{(n)}) ≤ 1/c(m) with c(m) > 0 depending on m, R, T, R′, a contradiction. ∎

## 4. S7 and S8: PROVED
**S7.** The family is closed under subsets. Let Λ be a finite member, μ(E) ≥ m, f = Σ_αf_α, f_α the part of f on C_α. Then
∫_E|f|² = Σ_α∫_E|f_α|² + Σ f_λf̄_{λ′}1̂_E(λ′−λ), the last sum over the pairs in different sets C_α.
C_α ⊂ n_α+Γ_α, Γ_α ∈ 𝓜, so ∫_E|f_α|² = ∫_E|e_{−n_α}f_α|² ≥ c_𝓜(m)‖f_α‖². The last sum is the form of a matrix with squared Hilbert–Schmidt norm ≤ KΣ|1̂_E(r)|² ≤ K; by Lemma H it is ≤ ½c_𝓜(m)‖f‖² on a subspace of codimension ≤ 4K/c_𝓜(m)². There ∫_E|f|² ≥ ½c_𝓜(m)‖f‖². So the family is almost uniform; use Lemma R\*. ∎
**S8.** For f ∈ L²_{Λ∪F} with f_λ = 0 on F (codimension ≤ n) we have f ∈ L²_Λ and ∫_E|f|² ≥ c_𝓜(m)‖f‖². Use Lemma R\*. ∎
In particular (𝓜 = {{0}}) all sets with at most J elements form a uniform family. Let c_J(m) ∈ (0,1] be its constant.

## 5. S9 and S10: PROVED
**Proof of S9.** The hypotheses pass to subsets. Let Λ be finite, μ(E) ≥ m, c = c_J(m), t_r = 1̂_E(r); Σ|t_r|² ≤ 1, |t_{−r}| = |t_r|. Put ζ = c²/(512dJ), η = (ζ/2)^{1/2}, 𝒮 = {r ≠ 0 : |t_r| > η}, #𝒮 ≤ η^{−2}. "Delete λ" means: put the condition f_λ = 0.
*Small coefficients on 𝒫.* By (a) every finite set of points contains one that lies in at most 2d of the pairs of 𝒫 inside the set. We remove such points one after the other and direct every pair from the removed point to the other one: every λ is the beginning of at most 2d pairs λ → λ′. For λ′ ∈ Λ and i ≤ J let σ_i(λ′) = Σ|t_{λ−λ′}|² over the λ ∈ Λ^{(i)} with λ → λ′, λ−λ′ ∉ 𝒮. If two numbers n ≠ n′ are such differences for λ′, then λ′+n, λ′+n′ ∈ Λ^{(i)}; this happens for at most R points λ′. So by Lemma 3.2 of [B1] (|t_n|² ≤ ζ/2) σ_i(λ′) ≥ ζ for at most 2R/ζ² points λ′. We delete them for all i. Then
(5.1) 2Σ_{λ→λ′, λ−λ′∉𝒮}|f_λf_{λ′}t_{λ−λ′}| ≤ 2‖f‖(2dΣ_{λ′}|f_{λ′}|²Σ_iσ_i(λ′))^{1/2} ≤ 2(2dJζ)^{1/2}‖f‖² = (c/8)‖f‖².
*Clusters.* Let D be the set of the non-zero sums of at most J elements of 𝒮 (𝒮 = −𝒮). We delete every λ for which there is λ′ ≠ λ in the same set Λ^{(j)} with λ−λ′ ∈ D; these are at most JR#D points. Let G be the graph on the remaining points whose edges are the mixed pairs with λ−λ′ ∈ 𝒮. *Every component of G has at most J points:* otherwise there is a connected set of J+1 points; it contains two points of the same Λ^{(j)}, they are joined by a path of at most J edges, and their difference is in D.
*Conclusion.* Let α run through the components and let f_α be the part of f on α. ∫_E|f|² is the sum of ∫_E|f_α|² ≥ c‖f_α‖² and of the terms f_λf̄_{λ′}t_{λ′−λ} with λ, λ′ in different components. Those with {λ,λ′} ∈ 𝒫 have λ−λ′ ∉ 𝒮 and contribute at most (c/8)‖f‖² by (5.1). The others are pairs inside one Λ^{(j)} or mixed pairs outside 𝒫; for every r there are at most JR+J²T of them, so on a subspace of codimension ≤ 64(JR+J²T)/c² they contribute at most (c/8)‖f‖². Hence ∫_E|f|² ≥ (c/2)‖f‖² on a subspace whose codimension is bounded in terms of m, J, R, T, d. Use Lemma R\*. ∎

**Proof of S10.** Let Λ^{(1)} = Λ_1∖Λ_2, Λ^{(2)} = Λ_2, and let 𝒫 be the set of the pairs {a,b}, a ∈ Λ^{(1)}, b ∈ Λ_2, with M(a−b) > T. A finite set A contains at most Σ_{a∈A∩Λ^{(1)}}d ≤ d#A of them. If a−b = r and {a,b} ∉ 𝒫, then M(r) ≤ T, so there are at most T such pairs; the same holds for b−a = r (use −r). So S9 applies with J = 2. ∎

## 6. S11: PROVED, with η_0 = c_J(m)/16
Let c = c_J(m), I = ⌈16J²/c⌉, η_0 = c/16. Suppose that Λ = ⊔_{j≤J}Λ^{(j)}, γ_l, E are as in S11, and that Σ_{r∉S∪{0}}|ϱ̂(r)|² < η_0² for some S, #S ≤ L. We show ∫_Eϱ > η_0 if N ≥ N_0(m,J,R,L). We may assume S = −S (#S ≤ 2L).
*Sets and graphs.* S_0 = S, S_{i+1} = the set of the non-zero sums of at most J elements of S_i. So S_i ⊂ S_{i+1} = −S_{i+1}, and #S_i is bounded in terms of L, J, i. Let Δ be the set of the λ ∈ Λ for which there is λ′ ≠ λ in the same Λ^{(j)} with λ−λ′ ∈ S_{I+2}; q := #Δ ≤ JR#S_{I+2}. For i ≤ I+1 let G_i be the graph on Λ∖Δ in which two points are joined if their difference is in S_i. As in Section 5 every component of G_i has at most J points. Let C_i(λ) be the component of λ; C_i(λ) ⊂ C_{i+1}(λ). If λ, λ′ lie in one component of G_i, then λ−λ′ ∈ S_{i+1}.
*Weights.* Z(λ,λ′) = Σ_lγ_l(λ)γ̄_l(λ′), γ_l = Σγ_l(λ)e_λ, z(λ) = Z(λ,λ) ≤ 1, Σz(λ) = N, |Z| ≤ 1, and ϱ̂(r) = N^{−1}Σ_{λ−λ′=r}Z(λ,λ′).
*Pigeonhole.* For given λ, C_i(λ) ≠ C_{i+1}(λ) for at most J−1 indices i. So there is i < I such that the λ ∈ Λ∖Δ with C_i(λ) ≠ C_{i+1}(λ) have together the weight Σz(λ) ≤ (J/I)N. Fix this i and let S′ = S_{i+1}. Call a component α of G_{i+1} stable if it is also a component of G_i. In an unstable α all points λ have C_i(λ) ≠ C_{i+1}(λ). Let γ_{l,α} be the part of γ_l on α, and
ϱ_s = N^{−1}Σ_lΣ_{α stable}|γ_{l,α}|² ≥ 0, ϱ_u = N^{−1}Σ_lΣ_{α unstable}|γ_{l,α}|² ≥ 0.
Since #α ≤ J, |γ_{l,α}|² ≤ JΣ_{λ∈α}|γ_l(λ)|² at every point; so 0 ≤ ϱ_u ≤ J²/I ≤ c/16.
*Comparison.* The spectrum of ϱ_s lies in S′∪{0}. For r ∈ S′ all pairs in Λ∖Δ with λ−λ′ = r are edges of G_{i+1}, so they lie in one component; at most 2q pairs with this difference contain a point of Δ. Hence ϱ̂(r) = ϱ̂_s(r)+ϱ̂_u(r)+O(2q/N) for r ∈ S′, and also for r = 0. Let Π be the orthogonal projection onto the span of e_r, r ∈ S′∪{0}. Then ϱ = (ϱ−Πϱ)+ϱ_s+Πϱ_u+e, where ‖ϱ−Πϱ‖ < η_0 because S ⊂ S′, ‖Πϱ_u‖ ≤ c/16, ‖e‖ ≤ (2q/N)(#S′+1)^{1/2}.
*Conclusion.* ∫_Eϱ_s ≥ cN^{−1}Σ_{λ in stable α}z(λ) ≥ c(1−J/I−q/N) ≥ c−c/16−cq/N. So ∫_Eϱ ≥ c−c/16−η_0−c/16−cq/N−(2q/N)(#S′+1)^{1/2} ≥ ¾c > η_0, if N ≥ N_0(m,J,R,L). This contradicts ∫_Eϱ ≤ η_0. ∎

## 7. Result
| Statement | Verdict | Where |
|---|---|---|
| S1 (main claim) | PROVED | Sections 1, 2 |
| S2 | PROVED (S1 for the family {{0}}; Zygmund's theorem is not quoted) | Section 2 |
| S3, S4, S5, S6 | PROVED (from S1 and S2) | Section 3 |
| S7, S8 | PROVED | Section 4 |
| S9, S10 | PROVED | Section 5 |
| S11 | PROVED, η_0 = c_J(m)/16; it does not depend on R | Section 6 |
| S12 (second round) | PROVED, for general J and for J = 2 with the one-sided condition | Section 8 |

Level 1, no request for level 2. Quoted: only the inequality of Turan and Nazarov for exponential sums with n real frequencies on measurable sets (F. Nazarov 1993; in my memory Theorem 1.5 there, the number was not checked) and standard facts (Hahn–Banach, singular values). The result for the union of two sets if μ(E) > ½, quoted in [B1], is not needed any more: Step 2 of Lemma R\* replaces it.
**What a second reader should check first.** (1) Lemma R\*, Step 2, and the fact that the growth claim uses μ(E) ≤ 1−θ only in D(½) > κ (Appendix A). (2) Lemma D: the passage from the L² bound for all sets of measure m/2 to an L¹ bound on E. (3) S1: the order of elimination j = J, …, 1, and that only the differences λ′−λ with λ ∈ Λ^{(i)}, i ≤ j, occur. (4) S9: the components have at most J points after boundedly many deletions. (5) S11: the choice of i before N, and that ϱ_u is small in L^∞.
**Remarks.** The functions Φ are not explicit in a useful way. S4 was also checked on two graphs by a small program (R(Λ_1) = R(Λ_2) = 1, 𝒦_1 ⊂ Λ_2). No other computation was used.

## 8. S12: PROVED, in both forms
S1–S11 are the same statements as in the first round. S12 is new; for 𝓜 = {{0}} it is S9. The proof combines the dual functions of Section 2 with the partners of Section 5; every row λ′ gets its own dual function.
**Proposition 8.1.** Let 𝓜 be uniform, J, R, T, d ∈ ℕ, 0 < m, ϱ < 1. There are numbers A and N, depending only on these data, such that: let Λ = Λ^{(1)}∪…∪Λ^{(J)} be a finite disjoint union, R(Λ^{(j)}) ≤ R, 𝒫 a set of mixed pairs with (a) of S9, Γ ∈ 𝓜, and I ⊂ {1,…,J} such that for i ∈ I, j ≠ i, r ∉ Γ there are at most T pairs (λ′,λ) ∈ Λ^{(i)}×Λ^{(j)} with λ′−λ = r, {λ,λ′} ∉ 𝒫. Let μ(E) ≥ m. Then on a subspace of L²_Λ of codimension ≤ N
‖f_I‖ ≤ A(∫_E|f|²)^{1/2}+ϱ‖f‖, f_I = Σ_{i∈I}f^{(i)}, f^{(i)} the part of f on Λ^{(i)}.

*Proof.* *Dual functions.* By S8 the family {Γ∪F : Γ ∈ 𝓜, #F ≤ J} is uniform. Let B = B(m,𝓜,J) be the number of Lemma D for it. So for every F ⊂ ℤ∖{0} with #F ≤ J−1 there is w_F with w_F = 0 off E, |w_F| ≤ B, ŵ_F(0) = 1, ŵ_F = 0 on (Γ∪F)∖{0} (use Γ∪F∪{0}). We fix one for each F.
*Constants, in this order:* ζ_* = ϱ²/(32dB²), b_0 = 1, and for s = 0, …, J−1: ζ_s = ζ_*/(J²b_s), η_s = B(ζ_s/2)^{1/2}, b_{s+1} = b_s(1+B²/η_s²)^{J−1}.
*Classes.* 𝓕_0 = {∅}. For F ∈ 𝓕_s let 𝒮_F^s = {r ≠ 0 : |ŵ_F(r)| > η_s}; #𝒮_F^s ≤ B²/η_s². Let 𝓕_{s+1} be the set of all F∪F′ with F ∈ 𝓕_s, ∅ ≠ F′ ⊂ 𝒮_F^s, #(F∪F′) ≤ J−1. Then #𝓕_s ≤ b_s. Since ŵ_F = 0 on F, the sets F and F′ are disjoint; so #F ≥ s for F ∈ 𝓕_s, and 𝓕_J = ∅. Let L = b_0+…+b_{J−1}, and let 𝒮 be the union of all 𝒮_F^s, F ∈ 𝓕_s, s ≤ J−1; it is finite, with a bounded number of elements.
*Partners.* We delete all λ′ for which there are r ≠ r′ in 𝒮 and an index j with λ′−r, λ′−r′ ∈ Λ^{(j)}. These are at most JR(#𝒮)² points ("delete": f_{λ′} = 0). For the other λ′ ∈ Λ^{(i)}, i ∈ I, put F_0(λ′) = ∅. If F_s = F_s(λ′) ∈ 𝓕_s is defined and if there are points λ ∈ Λ^{(j)}, j ≠ i, with λ′−λ ∈ 𝒮^s_{F_s}, let F_{s+1}(λ′) be the union of F_s and of all these differences λ′−λ; otherwise stop. All elements of F_{s+1}(λ′) are in 𝒮 and have the form λ′−λ with λ in different sets Λ^{(j)}, j ≠ i. So #F_{s+1}(λ′) ≤ J−1 and F_{s+1}(λ′) ∈ 𝓕_{s+1}. Hence we stop at some s = s(λ′) ≤ J−1. With w^{λ′} := w_{F_s(λ′)}
(8.1) |ŵ^{λ′}(λ′−λ)| ≤ η_{s(λ′)} for all λ ∈ Λ^{(j)}, j ≠ i.
We say that λ′ has the class (s(λ′),F_{s(λ′)}(λ′)); there are at most L classes.
*Test.* Let u be a vector on the remaining points λ′ of Λ_I := ∪_{i∈I}Λ^{(i)}, and Ψ_u = Σū_{λ′}w^{λ′}e_{−λ′}. Then Ψ_u = 0 off E, ‖Ψ_u‖ ≤ BL^{1/2}‖u‖ (add over the classes), and
(8.2) ∫fΨ_u = Σ_{λ′}ū_{λ′}f_{λ′} + Σ_{λ≠λ′}ū_{λ′}f_λŵ^{λ′}(λ′−λ).
(1) *Pairs λ, λ′ in one set Λ^{(i)}, and mixed pairs outside 𝒫.* If λ′−λ ∈ Γ, the coefficient is 0. For r ∉ Γ at most JR+J²T such pairs have λ′−λ = r. So this part is the form of a matrix with squared Hilbert–Schmidt norm ≤ (JR+J²T)Σ_{classes}‖w_F‖² ≤ (JR+J²T)LB², and by Lemma H it is ≤ (ϱ/2)‖u‖‖f‖ on a subspace of codimension ≤ 4(JR+J²T)LB²/ϱ².
(2) *Pairs in 𝒫.* Direct the pairs of 𝒫 as in Section 5: every point is the beginning of at most 2d of them. As there, this part is at most
‖u‖(2dΣ_λσ(λ)|f_λ|²)^{1/2}+‖f‖(2dΣ_{λ′}τ(λ′)|u_{λ′}|²)^{1/2}, σ(λ) = Σ_{λ′:λ′→λ}|ŵ^{λ′}(λ′−λ)|², τ(λ′) = Σ_{λ:λ→λ′}|ŵ^{λ′}(λ′−λ)|².
Fix a class (s,F) and an index i. For given λ consider the differences n = λ′−λ of the λ′ ∈ Λ^{(i)} of this class with λ′ → λ. Two different ones n, n′ give λ+n, λ+n′ ∈ Λ^{(i)}, which happens for at most R points λ. By (8.1) |ŵ_F(n)|²/B² ≤ ζ_s/2, and Σ_n|ŵ_F(n)|²/B² ≤ 1. So by Appendix B the part of σ(λ) that belongs to (s,F) and i is ≥ B²ζ_s for at most 2R/ζ_s² points λ. In the same way, for λ′ of the class (s,F) and an index j the differences n = λ′−λ with λ ∈ Λ^{(j)}, λ → λ′: two of them give λ′−n, λ′−n′ ∈ Λ^{(j)}; so the part of τ(λ′) that belongs to j is ≥ B²ζ_s for at most 2R/ζ_s² of these λ′. We delete all these points, a bounded number. Then σ(λ) ≤ Σ_{s<J}b_sJB²ζ_s = B²ζ_*, τ(λ′) ≤ JB²ζ_s ≤ B²ζ_*, and (2) is at most 2(2dB²ζ_*)^{1/2}‖u‖‖f‖ = (ϱ/2)‖u‖‖f‖.
Let f_λ = 0 at all deleted points and let f be in the subspace of (1). Take u = f_I in (8.2): ‖f_I‖² ≤ BL^{1/2}(∫_E|f|²)^{1/2}‖f_I‖+ϱ‖f‖‖f_I‖. This is the assertion with A = BL^{1/2}. ∎

**Proof of S12, general J.** The hypotheses pass to finite subsets of Λ. Take I = {1,…,J}, ϱ = ½: ‖f‖ ≤ 2A(∫_E|f|²)^{1/2} on a subspace of bounded codimension. So 𝓛_* is almost uniform, and Lemma R\* applies. ∎
**Proof of S12, J = 2, with the condition for (i,j) = (1,2) only.** Take I = {1} and ϱ = (m/2)^{1/2}/8. Let ‖f‖ = 1, ε = (∫_E|f|²)^{1/2}, x_i = ‖f^{(i)}‖. Then x_1 ≤ Aε+ϱ. Since R(Λ^{(2)}) ≤ R, ∫_E|f^{(2)}|² ≥ (m/2)x_2² on a subspace of codimension ≤ 4R/m² (Lemma H), so x_2 ≤ (2/m)^{1/2}(ε+x_1). If ε ≤ ϱ/(A+1), then x_1 ≤ 2ϱ ≤ ¼ and x_2 ≤ (2/m)^{1/2}·3ϱ = 3/8, so 1 = x_1²+x_2² < 1, a contradiction. So ∫_E|f|² ≥ ϱ²/(A+1)² on a subspace of bounded codimension; use Lemma R\*. ∎

**Remark (a common generalization, proved in the same way; my own addition, read by nobody else).** Let R(Λ^{(j)}) ≤ R, let 𝒫 satisfy (a), and suppose that for every j there is Γ_j ∈ 𝓜 such that for i < j and r ∉ Γ_j at most T pairs (λ′,λ) ∈ Λ^{(j)}×Λ^{(i)} with λ′−λ = r lie outside 𝒫. Then the family of these Λ is uniform. This contains S12 in both forms, S9, and S1 for sets Λ^{(j)} ∈ 𝒵_R. *Proof.* Let ‖f‖ = 1, x_j = ‖f^{(j)}‖, ε = (∫_E|f|²)^{1/2}. Proposition 8.1 for Λ^{(1)}∪…∪Λ^{(j)}, I = {j}, gives x_j ≤ A(ϱ_j)(ε+Σ_{i>j}x_i)+ϱ_j on a subspace of bounded codimension. Put s_1 = 1/(2√J), ϱ_j = s_j/2, s_{j+1} = s_j/(4J(1+A(ϱ_j))). If ε ≤ min_j s_j/(4(1+A(ϱ_j))), then x_j ≤ s_j for j = J, …, 1, so 1 = Σx_j² ≤ ¼, a contradiction. Lemma R\*. ∎
**What a second reader should check first in Section 8.** (1) The order of the constants ζ_s, η_s, b_{s+1}: the threshold for the functions w_F, F ∈ 𝓕_s, is chosen after the number of these functions is bounded. (2) After the deletions a row λ′ has at most one partner with a difference in 𝒮 in each other set, so #F ≤ J−1 and the procedure stops. (3) The functions w_F vanish off E; so the factor L^{1/2} in ‖Ψ_u‖ does no harm. (4) In (1) of the proof the differences in Γ drop out for pairs inside 𝒫 and outside 𝒫.

## Appendix A. Proof of the growth claim in Lemma R\*, Step 1 (from [B1], with the constants of this report)
N = N(m/4) ≥ 1, c = c(m/4), κ = min(mθ/8, m/(64(N+1))), κ′ = κ/20; ‖f‖ = 1, m/2 ≤ μ(E) ≤ 1−θ, |f| ≤ α on E. Quoted: **(TN)** F. Nazarov 1993 (Turan's lemma for measurable sets): p(t) = Σ_{i≤n}b_ie^{2πiω_it}, ω_i real, I an interval, S ⊂ I, |S| > 0: sup_I|p| ≤ (C_0|I|/|S|)^{n−1}sup_S|p|.
(1) *The scale.* φ(t) = μ(E∖(E−t)) is continuous, φ(0) = 0. D(s) = (1/2s)∫_{−s}^s φ is continuous on (0,½], tends to 0 for s → 0, and D(½) = μ(E)(1−μ(E)) ≥ min(m/4,θ/2) ≥ mθ/4 > κ. Fix s with D(s) = κ.

(2) *Almost dependent translates.* Let t = (t_0,…,t_N) be uniform in [−s,s]^{N+1}, E_t = ∩(E−t_k). Then μ(E_t) ≥ μ(E)−Σφ(t_k), and the mean of Σφ(t_k) is (N+1)κ ≤ m/64. So the set 𝒯 of the t with μ(E_t) ≥ m/4 has probability ≥ 15/16. For t ∈ 𝒯 there is a unit vector (c_k) with u = Σc_k f(·+t_k) ∈ V_{E_t}; so ‖u‖² ≤ c^{−1}∫_{E_t}|u|² ≤ (N+1)α²/c. The Gram matrix Γ(t) of the functions f(·+t_k) has trace N+1 and least eigenvalue ≤ (N+1)α²/c; so det Γ(t) ≤ (N+1)^{N+1}α²/c on 𝒯. With the probability measure ν = Σ|f_λ|²δ_λ (Cauchy–Binet)
det Γ(t) = (1/(N+1)!) ∫|Δ(λ;t)|² dν^{N+1}(λ), Δ(λ;t) = det(e^{2πiλ_j t_k})_{j,k=0..N}.

(3) *Separated frequencies.* For 0 < ρ ≤ ¼ call λ = (λ_0,…,λ_N) separated if |λ_j−λ_l| ≥ ρ/s for j ≠ l. *There is η = η(N,ρ) > 0 with P{|Δ(λ;t)| ≤ η} ≤ 1/16 for separated λ.* Let p(t) = Σ_{j≤N} b_j e^{2πiλ_j t}. For T ≥ (N+1)/ρ the mean of |p|² over [−Ts,Ts] is ≥ ½Σ|b_j|², since the off-diagonal terms are at most 1/(2πTρ) (Gershgorin). By (TN) sup_{[−s,s]}|p| ≥ c_1(N,ρ)(Σ|b_j|²)^{1/2}, and by (TN) again P{t ∈ [−s,s] : |p(t)| ≤ h} ≤ C(h/(c_1|b|))^{1/N}. Expand Δ along the column of t_N: the coefficient b_N is the minor of (λ_0..λ_{N−1};t_0..t_{N−1}). So the assertion follows by induction on N (for N = 0, |Δ| = 1).
Hence for separated λ: P{t ∈ 𝒯, |Δ| > η} ≥ 7/8. We integrate the two formulas of (2) over 𝒯: ν^{N+1}{λ separated} ≤ C_2α², C_2 = C_2(N,ρ,c).

(4) *Clusters.* Let γ be the smallest ν-mass outside of N open windows {|λ−ω_i| < ρ/s}. If we choose λ_0 arbitrarily, then λ_1 outside the window of λ_0, and so on, we see ν^{N+1}{separated} ≥ γ^N. So γ ≤ (C_2α²)^{1/N}, and f = F_1+…+F_n+G, n ≤ N, with disjoint spectra, |λ−ω_i| < ρ/s on spec F_i, ‖G‖² ≤ γ. For |t| ≤ s write f(x+t) = p_x(t)+q_x(t), p_x(t) = Σ_i F_i(x)e^{2πiω_i t}. By orthogonality ‖q_·(t)‖ ≤ ‖G‖+2πρ =: β for |t| ≤ s.

(5) *The new set.* ψ(x) = (1/2s)|{t ∈ [−s,s] : x+t ∈ E}|, Ê = {ψ ≥ κ′}, B(x) = (1/2s)∫_{−s}^s|q_x(t)|²dt, E⁺ = {x ∈ Ê : B(x) ≤ β, |q_x(0)|² ≤ β}. By Chebyshev μ(Ê∖E⁺) ≤ 2β. For x ∈ E⁺ the set S_x = {t : |t| ≤ s, x+t ∈ E, |q_x(t)|² ≤ 2β/κ′} has the density ≥ κ′/2 in [−s,s], and |p_x| ≤ α+(2β/κ′)^{1/2} on S_x. So (TN) gives
|f(x)| ≤ |p_x(0)|+β^{1/2} ≤ (2C_0/κ′)^{N−1}(α+(2β/κ′)^{1/2})+β^{1/2}.
Choose first ρ, then α (depending on ρ) so small that this is ≤ α⁺ and that 2β ≤ κ/8.

(6) *Its measure.* ∫_E(1−ψ) = D(s) = κ and ∫ψ = μ(E). Cover 𝕋 by ≤ ⌈1/s⌉ intervals of length ≤ s; if such an interval J contains a point x ∈ E∖Ê, then J ⊂ [x−s,x+s] and μ(E∩J) ≤ 2sκ′. So μ(E∖Ê) ≤ 3κ′. Hence
μ(Ê)−μ(E) = ∫(1_Ê−ψ) ≥ ∫_{E∩Ê}(1−ψ)−κ′ ≥ κ−4κ′ = 4κ/5, and μ(E⁺) ≥ μ(E)+4κ/5−κ/8 ≥ μ(E)+κ/4. The claim is proved.

## Appendix B. The lemma on heavy points (Lemma 3.2 of [B1])
Let w_n ≥ 0, Σw_n ≤ 1, w_n ≤ ζ/2 for n ∈ 𝒩, and let N(y) ⊂ 𝒩 be sets such that for n ≠ n′ at most R of the y have n, n′ ∈ N(y). Then σ(y) = Σ_{n∈N(y)}w_n ≥ ζ for at most 2R/ζ² points y. *Proof.* For such y, Σ_{n≠n′∈N(y)}w_nw_{n′} ≥ σ²−(ζ/2)σ ≥ ζ²/2, and the sum over y is at most RΣw_nw_{n′} ≤ R. ∎
