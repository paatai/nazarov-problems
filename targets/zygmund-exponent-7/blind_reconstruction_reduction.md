Curated by Paata Ivanisvili

# Blind reconstruction, problem N133, part "reduction" (Theorem C, Theorem A from B and C, Corollary D, second half of Theorem B)

## Verdict table (updated after every step)
| Claim | Verdict | Where |
|---|---|---|
| Theorem C | PROVED, with the constants of the statement | Sections 1-5 |
| Theorem A from Theorems B and C (and (N3) for beta* >= 1) | PROVED (conditional on Theorem B, first half) | Section 6 |
| Corollary D (i) | PROVED (conditional on Theorem A) | Section 7 |
| Corollary D (ii) | PROVED (unconditional, from (N3)) | Section 7 |
| Theorem B, second half (n rho is necessary) | PROVED, c = pi/6 | Section 8 |
| Theorem B, first half | not my task | |

Started 29 December 2026, 20:13 PT. Skeleton saved: 29 December 2026, 20:23 PT. Finished: 29 December 2026, 20:30 PT. Level: 1 (no hints asked for or read).

**What was read.** The statements file (md5 eb21ad5acd41b1621cdd38de25ff14ad), the rules, and of the sheet problems/N133-*/problem.tex only the lines 28-129: the statement, "Previous results", and in "Our progress" the subsection "The power 2 without loss" (local estimate and theorem on the power 2 with proof).
Line 29 of the sheet (a one-paragraph summary of the project's progress) was visible in that range; it contains no proof and nothing of it is used beyond the two permitted items. Of the rest of the sheet only the section headings were listed. All other files on this target, the papers and all reports of others were not opened.

---
## 0. Conventions and the idea of the proof of Theorem C
L²_Λ = {f ∈ L²(𝕋) : spec f ⊂ Λ}. Subsets of 𝕋 are identified with 1-periodic subsets of ℝ. For f ∈ L²(𝕋) put v_s(x) = f(x+s). C denotes absolute constants ≥ 1 (it may change). n = R/μ(E) ≥ 1 is fixed throughout, and
𝒮 := sup{(F([32n],3ρ)+log(2en))/ρ : 2^{−16}/n ≤ ρ ≤ 1/500}; we may assume 𝒮 < ∞. With ρ = 2^{−16}/n and F ≥ 0: (0.1) 𝒮 ≥ 2^{16}·n·log(2en).
For u > 0 let d_u(x) = u^{−1}|(x−u/2,x+u/2)∖E| (hole density of E at x, scale u); it is continuous in u, and for a.e. x ∈ E d_u(x) → 0 as u → 0.
*Idea.* Nazarov's scheme: enlarge E step by step until it is 𝕋. (1) If at scale q three quarters of E have hole density ≤ ρ_* := 2^{−16}/n, then any N+1 ≤ 9n shifts by s ∈ [0,q/2] keep half of E, so f satisfies an approximate linear relation for all shifts.
(2) This gives a local estimate: a window W with |5W∖E| ≤ ρ|5W| can be filled at the price e^{2F(9n,3ρ)}·(power of n) instead of e^{Cn}. (3) If q is the largest dyadic scale of this kind, then the windows with hole density ≤ ρ contain, for a suitable ρ ∈ [ρ_*,1/500], new measure ≥ cρ·μ(E)/log²(2en).
So the price per unit of log-measure is ≤ C𝒮log²(2en), and log-measure grows by at most log(1/μ(E)) ≤ log n altogether.

## 1. Quadratic form of the hypothesis on F
**Lemma 1.** Let F be as in Theorem C, N′ ∈ ℕ, 0 < ρ ≤ 1/300, S a bounded interval, S′ its middle fifth (S = 5S′), G ⊂ S measurable with |S∖G| ≤ (7/3)ρ|S|. Let Φ = Σ_β|q_β|² be a finite or countable sum, where every q_β is an exponential sum with at most N′ real frequencies. Then
∫_{S′}Φ ds ≤ A·∫_GΦ ds, A = A(N′,ρ) := (3/(10ρ))·e^{2F(N′,3ρ)}.
*Proof.* By monotone convergence it is enough to treat one q = q_β. Let a² = |S|^{−1}∫_G|q|². If a = 0, then q = 0 on a set of positive measure, so q ≡ 0. Let a > 0 and H = (S∖G)∪{s ∈ G : |q(s)|² > (3/(2ρ))a²}.
By Chebyshev's inequality |H| ≤ (7/3)ρ|S|+(2/3)ρ|S| = 3ρ|S|, and 3ρ ≤ 1/100. The exponential sum p = q/(a(3/(2ρ))^{1/2}) (with zero coefficients added, if there are fewer than N′ frequencies) satisfies |p| ≤ 1 on 5S′∖H. The hypothesis on F with W = S′ gives
∫_{S′}|q|² ≤ (3/(2ρ))a²·|S′|·e^{2F(N′,3ρ)} = (3/(2ρ))·(1/5)·e^{2F(N′,3ρ)}∫_G|q|². ∎

## 2. The local estimate for windows with small holes
This is Step 1 of the proof on the sheet, with Lemma 1 in place of Turán's lemma and with the middle fifth S′ of S on the left.

**Proposition 2.** Let f ∈ L²(𝕋), f ≠ 0, be defined and finite at every point, E ⊂ 𝕋 measurable, N ∈ ℕ, κ ≥ 0, 0 < δ ≤ 1/4. Suppose
(H) for all s_0,…,s_N ∈ [0,4δ] there is a unit vector a ∈ ℂ^{N+1} with ‖Σ_ka_kv_{s_k}‖ ≤ κ.
Let 0 < ρ ≤ 1/300, M ∈ ℕ, 5/M ≤ δ, W_i = [i/M,(i+1)/M), T_i = 5W_i = [(i−2)/M,(i+3)/M) (i mod M), and 𝓘 = {i : |T_i∖E| ≤ ρ|T_i|}. Then
Σ_{i∈𝓘}∫_{W_i}|f|²dμ ≤ 200(N³/ρ²)·e^{2F(N+1,3ρ)}·(∫_E|f|²dμ + κ²).

*Proof.* **(a) Gram determinants.** Let D_l(s_1,…,s_l) = det(⟨v_{s_i},v_{s_k}⟩)_{i,k≤l}. By the Cauchy–Binet formula
(2.1) D_l(s_1,…,s_l) = (1/l!)Σ_{λ_1,…,λ_l∈ℤ}Π_i|f̂(λ_i)|²·|det(e(λ_is_k))_{i,k}|².
So D_l is continuous, and as a function of each single variable it is a convergent sum Σ_β|q_β|² with exponential sums q_β of at most l frequencies. Every determinant in (2.1) is real-analytic on ℝ^l; hence either D_l ≡ 0 or D_l > 0 almost everywhere on ℝ^l.
Let m ∈ {1,…,N} be the largest number with D_m ≢ 0 (D_1 = ‖f‖² > 0). Then for all s_0,…,s_m ∈ [0,4δ]
(2.2) D_{m+1}(s_0,…,s_m) ≤ (N+1)κ²·max_iD_m(s_0,…,ŝ_i,…,s_m).
For m < N the left side is 0. For m = N take a from (H); some |a_i| ≥ (N+1)^{−1/2}, so v_{s_i} has distance ≤ (N+1)^{1/2}κ from the span of the other v_{s_k}, and D_{m+1} is the square of this distance times D_m(…,ŝ_i,…).

**(b) The model space.** Let s* be a maximum point of D_m on [0,4δ]^m; D_m(s*) > 0. Let 𝒫 = span{v_{s*_1},…,v_{s*_m}}, P the orthogonal projection onto 𝒫. The v_{s*_k} are linearly independent, so every element of 𝒫 has a well-defined value at every point, which depends linearly on the element.
Put e_s(x) = f(x+s)−(Pv_s)(x). By (2.2) ‖e_s‖² = D_{m+1}(s,s*)/D_m(s*) ≤ (N+1)κ² for s ∈ [0,4δ]. With an orthonormal basis (h_j) of 𝒫 and ϱ = Σ_j|h_j|²: |h(y)|² ≤ ‖h‖²ϱ(y) for h ∈ 𝒫, and ∫_𝕋ϱ = m ≤ N.

**(c) One window.** Fix i ∈ 𝓘, T_i = [c_i,c_i+l), l = 5/M ≤ δ. Let r ∈ [0,3δ], y = c_i−r, S = [r,r+l) ⊂ [0,4δ], S′ its middle fifth; so y+S = T_i, y+S′ = W_i. Put M_1 = l^{−1}∫_{T_i∩E}|f|², M_2 = l^{−1}∫_S|e_s(y)|²ds (finite for a.e. r) and
G = {s ∈ S : y+s ∈ E, |f(y+s)|² ≤ (3/(2ρ))M_1, |e_s(y)|² ≤ (3/(2ρ))M_2}. By |T_i∖E| ≤ ρl and Chebyshev's inequality |S∖G| ≤ ρl+⅔ρl+⅔ρl = (7/3)ρl, so |G| > 0.
By (a) D_m > 0 a.e. on G^m; choose σ ∈ G^m with D_m(σ) ≥ ½sup_{G^m}D_m > 0. For s ∈ ℝ let Σ_jb_j(s)v_{σ_j} be the orthogonal projection of v_s onto span{v_{σ_1},…,v_{σ_m}}, and let σ^{j,s} be σ with σ_j replaced by s.
By Cramer's rule and the Cauchy–Schwarz inequality for Gram determinants |b_j(s)|² ≤ D_m(σ^{j,s})/D_m(σ); moreover ‖v_s−Σ_jb_j(s)v_{σ_j}‖² = D_{m+1}(s,σ)/D_m(σ).
For s ∈ G all points of σ^{j,s} and of (s,σ) lie in G ⊂ [0,4δ]. So D_m(σ^{j,s}) ≤ 2D_m(σ), and by (2.2) D_{m+1}(s,σ) ≤ (N+1)κ²·2D_m(σ).
By (a) both numerators are, as functions of s, sums Σ|q_β|² with at most m+1 ≤ N+1 frequencies in each q_β. Lemma 1 with A = A(N+1,ρ) (F is monotone) gives
(2.3) ∫_{S′}|b_j(s)|²ds ≤ A∫_GD_m(σ^{j,s})/D_m(σ)ds ≤ 2Al,   ∫_{S′}‖v_s−Σ_jb_j(s)v_{σ_j}‖²ds ≤ 2A(N+1)κ²l.
Let u_s = P(v_s−Σ_jb_j(s)v_{σ_j}) ∈ 𝒫. Since Pv_{σ_j} = v_{σ_j}−e_{σ_j} and v_s = Pv_s+e_s hold at every point,
f(y+s) = Σ_jb_j(s)f(y+σ_j) + u_s(y) + e_s(y) − Σ_jb_j(s)e_{σ_j}(y).
Here |f(y+σ_j)|² ≤ (3/(2ρ))M_1, |e_{σ_j}(y)|² ≤ (3/(2ρ))M_2 because σ_j ∈ G, and |u_s(y)|² ≤ ‖v_s−Σ_jb_j(s)v_{σ_j}‖²ϱ(y). Square (four terms), use Cauchy–Schwarz in the sums over j ≤ m ≤ N, integrate over s ∈ S′ and insert (2.3):
∫_{W_i}|f|² ≤ 4{N·N·2Al·(3/(2ρ))(M_1+M_2) + 2A(N+1)κ²lϱ(y) + lM_2} ≤ (16N²A/ρ){∫_{T_i∩E}|f|² + 2∫_r^{r+l}|e_s(c_i−r)|²ds + κ²lϱ(c_i−r)}
(for the last step: A ≥ 1, ρ ≤ 1, N+1 ≤ 2N).

**(d) Sum over i and mean over r ∈ [0,3δ].** Every point of 𝕋 lies in exactly five of the T_i (M ≥ 20). *First terms:* ≤ 5∫_E|f|². *Third terms:* the number of i with c_i ∈ y+[0,3δ] (mod 1) is ≤ 3δM+1, and l = 5/M ≤ δ, so
(3δ)^{−1}∫_0^{3δ}Σ_iκ²lϱ(c_i−r)dr ≤ κ²·l(3δM+1)/(3δ)·∫_𝕋ϱ ≤ κ²(5+⅓)N ≤ 6Nκ². *Second terms:* for fixed s put z = c_i−r+s ∈ T_i; then
(3δ)^{−1}∫_0^{3δ}Σ_i∫_r^{r+l}|e_s(c_i−r)|²ds dr ≤ (3δ)^{−1}∫_0^{4δ}Σ_i∫_{T_i}|e_s(z−s)|²dz ds ≤ (5/(3δ))∫_0^{4δ}‖e_s‖²ds ≤ (20/3)(N+1)κ² ≤ 14Nκ².
Altogether Σ_{i∈𝓘}∫_{W_i}|f|² ≤ (16N²A/ρ)(5∫_E|f|²+34Nκ²) ≤ (600N³A/ρ)(∫_E|f|²+κ²) and 600·3/10 = 180 ≤ 200. ∎

**Proposition 2′ (the local estimate printed on the sheet; short proof for completeness).** Let f, E, N, κ, δ be as in Proposition 2 with (H), and let J_1,…,J_t be arcs, |J_i| ≤ δ, |J_i∩E| ≥ ½|J_i|, almost no point being in more than two of them. Then ∫_{⋃J_i}|f|² ≤ C^N(∫_E|f|²+κ²).
*Proof.* Turán's lemma in L²: if q has at most N+1 frequencies, G ⊂ S, |G| ≥ ¼|S|, then ∫_S|q|² ≤ C^N∫_G|q|². (Let G′ = {s ∈ G : |q(s)|² ≤ (2/|G|)∫_G|q|²}; |G′| ≥ ½|G| ≥ |S|/8 and (N1) gives sup_S|q| ≤ (316·8)^N·sup_{G′}|q|.) By summation it holds for sums Σ_β|q_β|².
Repeat (a)–(c) for J_i = [c_i,c_i+l_i), y = c_i−r, S = [r,r+l_i), with S in place of S′, with the last inequality in place of Lemma 1 and with G = {s ∈ S : y+s ∈ E, |f(y+s)|² ≤ 8M_1, |e_s(y)|² ≤ 8M_2}, where now M_1 = l_i^{−1}∫_{J_i∩E}|f|²; |G| ≥ ½l_i−⅛l_i−⅛l_i = ¼l_i. The result is
∫_{J_i}|f|² ≤ C^N{∫_{J_i∩E}|f|² + ∫_r^{r+l_i}|e_s(c_i−r)|²ds + κ²l_iϱ(c_i−r)} for a.e. r ∈ [0,3δ].
Sum over i and take the mean over r as in (d): the first terms give ≤ 2∫_E|f|²; for fixed y the J_i with c_i ∈ y+[0,3δ] lie in y+[0,4δ], so their total length is ≤ 8δ and the third terms give ≤ (8/3)κ²N; the second terms give ≤ (2/(3δ))∫_0^{4δ}‖e_s‖²ds ≤ (8/3)(N+1)κ². Powers of N are absorbed in C^N. ∎

## 3. Exceptional directions and shifts
**Lemma 3** (Step 4 of the sheet). Let R(Λ) ≤ R, μ(E′) > 0. There is a subspace V ⊂ L²_Λ, dim V ≤ 4R/μ(E′), with ∫_{E′}|g|² ≥ ½μ(E′)‖g‖² for all g ∈ L²_Λ, g ⊥ V.
*Proof.* In the basis of exponentials the form ∫_{E′}|g|² has the matrix μ(E′)·1+K_0 with off-diagonal entries 1̂_{E′}(λ′−λ). K_0 is self-adjoint and ‖K_0‖²_HS ≤ RΣ_{r≠0}|1̂_{E′}(r)|² ≤ Rμ(E′), so it has at most Rμ(E′)/(μ(E′)/2)² = 4R/μ(E′) eigenvalues below −½μ(E′).
Let V be spanned by the corresponding eigenvectors. ∎

**Lemma 4.** Let m = μ(E) > 0, 0 < q ≤ ½, 0 < ρ_* ≤ 1/100, and suppose μ{x ∈ E : d_q(x) > ρ_*} ≤ m/4. If N ∈ ℕ and (N+1)ρ_* ≤ 1/12, then μ(⋂_{k=0}^N(E−s_k)) ≥ m/2 for all s_0,…,s_N ∈ [0,q/2].
*Proof.* Let E_g = {x ∈ E : d_q(x) ≤ ρ_*}, I_x = (x−q/2,x+q/2), O = ⋃_{x∈E_g}I_x. *Claim:* μ(O∖E) ≤ 3ρ_*m. Let 𝒞 ⊂ O∖E be compact. Finitely many I_x, x ∈ E_g, cover 𝒞; take such a finite family with the smallest number of members.
If three of these arcs had a common point, then one of the three would lie in the union of the other two (the one with the left-most left end and the one with the right-most right end, seen from the common point), and could be omitted. So almost no point lies in more than two of them. For each of them |I∖E| ≤ ρ_*|I|, so
Σ|I| ≤ (1−ρ_*)^{−1}Σ|I∩E| ≤ 2m/(1−ρ_*) and μ(𝒞) ≤ Σ|I∖E| ≤ ρ_*Σ|I| ≤ 3ρ_*m. This proves the claim.
If 0 ≤ s < q/2, x ∈ E_g and x+s ∉ E, then x+s ∈ O∖E. So μ{x ∈ E_g : x+s ∉ E} ≤ 3ρ_*m for these s — *for every single s, not only on average* — and for s = q/2 by continuity in s. Hence
μ(⋂_k(E−s_k)) ≥ μ(E_g)−(N+1)·3ρ_*m ≥ ¾m−¼m. ∎

**Lemma 5.** Let R ≥ 1, R(Λ) ≤ R, f ∈ L²_Λ, m = μ(E) > 0, I = ∫_E|f|²dμ, N = ⌊8R/m⌋, δ > 0, and suppose μ(⋂_{k=0}^N(E−s_k)) ≥ m/2 for all s_0,…,s_N ∈ [0,4δ]. Then (H) of Proposition 2 holds with κ² = 4(N+1)I/m. If m ≥ R/n, then 8 ≤ N, N+1 ≤ 9n ≤ [32n] and κ² ≤ 36n²I.
*Proof.* Let E′ = ⋂_k(E−s_k) and V as in Lemma 3 for E′; dim V ≤ 8R/m, so dim V ≤ N. There is a unit vector a ∈ ℂ^{N+1} such that g = Σ_ka_kv_{s_k} ∈ L²_Λ is orthogonal to V. By Lemma 3 and Cauchy–Schwarz
‖g‖² ≤ (2/μ(E′))∫_{E′}|g|² ≤ (4/m)Σ_k∫_{E′}|f(x+s_k)|²dx ≤ (4/m)(N+1)I, because E′+s_k ⊂ E. If m ≥ R/n: N+1 ≤ 9R/m ≤ 9n (as R/m ≥ 1), 9n ≤ 32n−1 ≤ [32n], and 1/m ≤ R/m ≤ n, so κ² ≤ 4·9n·n·I. ∎

## 4. The growth lemma
**Lemma 6.** Let n ≥ 1, ρ_* = 2^{−16}/n, K = ⌈log_2(1/ρ_*)⌉ (so 16 ≤ K ≤ 17+log_2n). Let E ⊂ 𝕋, m = μ(E) > 0, 0 < Q ≤ 2, δ = Q/32, and suppose μ{x ∈ E : d_{Q/2}(x) > ρ_*} > m/4. Then (A) or (B) holds:
(A) There are ρ ∈ [ρ_*,1/500] and M ∈ ℕ with 5/M ≤ δ such that the union U of those W_i = [i/M,(i+1)/M) with |5W_i∖E| ≤ ρ|5W_i| satisfies μ(U∖E) ≥ ρm/(200K²).
(B) The union 𝒰 of all open arcs J with |J| ≤ δ and |J∩E| ≥ ½|J| satisfies μ(𝒰∖E) ≥ m/(200000K).

*Proof. Levels and scales.* r_0 = 1/(2500K), θ = (r_0/ρ_*)^{1/K}, r_j = r_0θ^{−j} (0 ≤ j ≤ K), so r_K = ρ_*. We have 1 < θ ≤ 2: r_0/ρ_* ≤ 1/ρ_* ≤ 2^K; and r_0 > ρ_*, that is 2^{16}n > 2500K, because K = 16 for n = 1, and for n > 1
2500K ≤ 42500+2500log_2n < 2^{16}n. Let Q_j = Q(1−j/(2K)); Q_0 = Q, Q_K = Q/2, Q_j−Q_{j+1} = Q/(2K). Let M = ⌈12K/Q⌉, w = 1/M. Then w ≤ Q/(12K), 5w ≤ 5Q/192 ≤ δ, and since 1 ≤ 2/Q ≤ K/(8Q): M ≤ 12.2K/Q, 5w ≥ Q/(2.44K).
Put R_j = 2.5Kr_j. Then ρ_* ≤ R_j ≤ 1/1000. Let U_j be the union of the W_i with |5W_i∖E| ≤ R_j|5W_i|, and X_j = {x ∈ E : d_{Q_j}(x) ≤ r_j}.
*Claim 1.* If x ∈ X_j, j < K and |z−x| < Q_{j+1}/2, then z ∈ U_j. Let z ∈ W_i. Then 5W_i ⊂ [z−3w,z+3w] ⊂ (x−Q_j/2,x+Q_j/2), because 3w ≤ Q/(4K) = (Q_j−Q_{j+1})/2. So |5W_i∖E| ≤ Q_jd_{Q_j}(x) ≤ Qr_j ≤ 2.44Kr_j·5w ≤ R_j|5W_i|.
*Claim 2.* r_{j+1}μ(X_j∖X_{j+1}) ≤ μ(U_j∖E). For x ∈ X_j∖X_{j+1} by Claim 1 all holes of E in the window (x−Q_{j+1}/2,x+Q_{j+1}/2) belong to U_j, so
r_{j+1} < d_{Q_{j+1}}(x) = Q_{j+1}^{−1}∫1_{U_j∖E}(z)1_{|z−x|<Q_{j+1}/2}dz. Integrate over x; by Fubini's theorem the right side has the integral μ(U_j∖E) over 𝕋.
*Suppose that (A) fails.* Then for every j < K μ(U_j∖E) < R_jm/(200K²) = r_jm/(80K) ≤ r_{j+1}m/(40K), so μ(X_j∖X_{j+1}) < m/(40K) and Σ_{j<K}μ(X_j∖X_{j+1}) < m/40. By hypothesis μ(E∖X_K) > m/4. As E∖X_K ⊂ (E∖X_0)∪⋃_{j<K}(X_j∖X_{j+1}),
(4.1) μ{x ∈ E : d_Q(x) > r_0} = μ(E∖X_0) > m/4−m/40 > m/5.
*(4.1) implies (B).* For almost every x ∈ E∖X_0 d_u(x) → 0 as u → 0, so by continuity there is u = u(x) ∈ (0,Q) with d_u(x) = r_0. Let I_x = (x−u/2,x+u/2), x ∈ [0,1). There is a compact set 𝒞 of such points x with |𝒞| ≥ m/5; by the finite form of Vitali's covering lemma
there are disjoint I_{x_1},…,I_{x_t} ⊂ (−1,2) with Σ|I_{x_i}| ≥ |𝒞|/3 ≥ m/15.
*Every z ∈ I_x∖E lies in 𝒰.* By symmetry let z ≤ x, and v = 3r_0u ≤ u/2. Then J_0 = [z,z+v] ⊂ I_x and |J_0∖E| ≤ |I_x∖E| = r_0u = v/3. So an open interval J ⊃ J_0 of length ≤ (4/3)v satisfies |J∖E| ≤ v/3+(|J|−v) ≤ ½|J|, and |J| ≤ 4r_0u ≤ 4r_0Q ≤ Q/32 = δ.
The sets I_{x_i}∖E are disjoint subsets of (−1,2), and a point of 𝕋 has at most three representatives there. So μ(𝒰∖E) ≥ ⅓Σ|I_{x_i}∖E| = ⅓r_0Σ|I_{x_i}| ≥ r_0m/45 = m/(112500K). ∎

## 5. The iteration; end of the proof of Theorem C
Let R(Λ) ≤ R, 0 < μ(E) < 1 (for μ(E) = 1 C(E,Λ) = 1), n = R/μ(E), ρ_* and K as in Lemma 6, f ∈ L²_Λ, f ≠ 0, with a representative that is finite at every point. We construct sets E = E_0 ⊂ E_1 ⊂ …; m_k = μ(E_k), I_k = ∫_{E_k}|f|²dμ, N_k = ⌊8R/m_k⌋.
As m_k ≥ μ(E) = R/n, Lemma 5 gives N_k+1 ≤ 9n ≤ [32n] and κ_k² ≤ 36n²I_k. All F-terms below are ≤ F([32n],·) by monotonicity. "Price" of a step: a number π_k with I_{k+1} ≤ e^{π_k}I_k.

**Terminal case: m_k ≥ 1−ρ_*.** For s_j ∈ [0,¼]: μ(⋂_j(E_k−s_j)) ≥ 1−(N_k+1)ρ_* ≥ 1−9·2^{−16} ≥ ½m_k, so (H) holds with δ = 1/16 (Lemma 5). Take M = 80 (5/M = δ) and ρ = 16ρ_* = 2^{−12}/n ≤ 1/500. Every 5W_i has |5W_i∖E_k| ≤ ρ_* = ρ|5W_i|. Proposition 2 with all i:
‖f‖² ≤ 200N_k³ρ^{−2}e^{2F([32n],3ρ)}(1+36n²)I_k. Since N_k ≤ 9n and 1/ρ ≤ 2^{16}n, the price of this last step is π_end ≤ 2F([32n],3ρ)+C log(2en) ≤ C𝒮ρ ≤ C𝒮. The construction ends.

**Case m_k < 1−ρ_*.** Let L(q) = μ{x ∈ E_k : d_q(x) > ρ_*}. L(1) = m_k > m_k/4, because d_1 ≡ 1−m_k > ρ_*. By Lebesgue's density theorem and dominated convergence L(2^{−i}) → 0 (i → ∞). So there is i ≥ 1 with L(2^{−i}) ≤ m_k/4 < L(2^{−i+1}).
Put q = 2^{−i} ≤ ½, Q = 4q ≤ 2, δ = Q/32 = q/8; so 4δ = q/2 and δ ≤ 1/16. As L(q) ≤ m_k/4 and (N_k+1)ρ_* ≤ 9·2^{−16} ≤ 1/12, Lemmas 4 and 5 give (H) for E_k, f, N_k, κ_k, δ. As L(Q/2) = L(2q) > m_k/4, Lemma 6 applies to E_k and Q.
*Alternative (A)* with ρ = ρ_k: E_{k+1} = E_k∪U. By Proposition 2 I_{k+1} ≤ I_k+∫_U|f|² ≤ [1+200N_k³ρ^{−2}e^{2F([32n],3ρ)}(1+36n²)]I_k, so π_k ≤ 2F([32n],3ρ)+C log(2en) ≤ C𝒮ρ.
Let Δ_k = log(m_{k+1}/m_k). Since m_{k+1} ≥ (1+ρ/(200K²))m_k, Δ_k ≥ ρ/(400K²), and π_k ≤ C𝒮K²Δ_k.
*Alternative (B):* E_{k+1} = E_k∪𝒰. A compact subset of 𝒰 is covered by finitely many of the arcs J, and if none of them can be omitted, almost no point lies in three of them (as in Lemma 4). So the local estimate of the sheet (Proposition 2′, with E = E_k, N = N_k, κ = κ_k and this δ) and monotone convergence give
∫_𝒰|f|² ≤ C^{N_k}(I_k+κ_k²) ≤ C^{9n}(1+36n²)I_k. So π_k ≤ Cn ≤ C𝒮/log(2en) by (0.1). Here Δ_k ≥ log(1+1/(200000K)) ≥ 1/(400000K), so π_k ≤ C𝒮KΔ_k/log(2en) ≤ C𝒮K²Δ_k.

**Sum.** In both alternatives m_{k+1} ≥ (1+c(n))m_k with c(n) > 0, and m_k ≤ 1; so the terminal case is reached after finitely many steps. Σ_kΔ_k ≤ log(1/μ(E)) ≤ log n, because R ≥ 1. Hence
‖f‖² ≤ exp{π_end+Σ_kπ_k}·∫_E|f|²dμ, π_end+Σ_kπ_k ≤ C𝒮+C𝒮K²log n ≤ C𝒮log³(2en), since K ≤ 17+log_2n ≤ C log(2en).
The bound does not depend on f. (If ∫_E|f|² = 0, the inequalities I_{k+1} ≤ e^{π_k}I_k give f = 0, a contradiction.) This is Theorem C. ∎

**Theorem C is PROVED (level 1), with exactly the constants [32n], 3ρ, 2^{−16}/n, 1/500 and the power log³(2en) of the statement.**

## 6. Theorem A from Theorems B and C
Let C_B ≥ 1 be the constant of Theorem B and F(n,ρ) = C_B(nρ+1)log^{17}(en). F ≥ 0 is nondecreasing in n and in ρ. If p, n, W, ρ, H are as in Theorem B and |p| ≤ 1 on 5W∖H, then sup_W|p| ≤ e^{F(n,ρ)}, so |W|^{−1}∫_W|p|² ≤ e^{2F(n,ρ)}: F has the property in Theorem C.
Let n = R/μ(E) ≥ 1 and 2^{−16}/n ≤ ρ ≤ 1/500. Then 1/ρ ≤ 2^{16}n, log(32en) ≤ C log(2en), log(2en) ≤ log^{17}(2en)·C, and
(F([32n],3ρ)+log(2en))/ρ ≤ C(96nρ+1)log^{17}(32en)/ρ + C log^{17}(2en)/ρ ≤ C(n+1/ρ)log^{17}(2en) ≤ C n log^{17}(2en).
Theorem C gives log C(E,Λ) ≤ C log³(2en)·n·log^{17}(2en) = C(R/μ(E))log^{20}(2eR/μ(E)). ∎
*β* = 1.* Let β > 1 and R ≥ 1. The function x ↦ x^{β−1}log^{20}(2eR/x) is bounded on (0,1], say by B′(R,β). So log C(E,Λ) ≤ C·R·B′/μ(E)^β for all Λ with R(Λ) ≤ R and all E: β is admissible, β* ≤ 1. By (N3) β* ≥ 1. ∎
(*Other powers.* With log^a(en) in place of log^{17}(en) in Theorem B one gets log^{a+3}. If F(n,ρ) = C_ε(nρ+1)n^ε for every ε > 0, then the same computation gives log C(E,Λ) ≤ C′_ε n^{1+2ε}, which still implies β* = 1.)

## 7. Corollary D
**(i)** Let ‖f‖ = 1, Λ = spec f, R(Λ) ≤ R, t ≥ 1, E_t = {|f| ≤ e^{−t}}, m = μ(E_t). *Claim:* m ≤ C R log^{20}(2eRt²)/t. If m ≤ 1/t², this holds because 1/t² ≤ 1/t and R·log^{20}(2eRt²) ≥ 1. Let m > 1/t².
Then 1 = ‖f‖² ≤ C(E_t,Λ)∫_{E_t}|f|² ≤ C(E_t,Λ)e^{−2t}, so by Theorem A 2t ≤ log C(E_t,Λ) ≤ C(R/m)log^{20}(2eR/m) ≤ C(R/m)log^{20}(2eRt²). Solve for m.
*Integral.* log(1+1/|f|) > τ means |f| < 1/(e^τ−1), and for τ ≥ 2 1/(e^τ−1) ≤ e^{−(τ−1)}. So by the claim with t = τ−1 ≥ 1, for 0 < s < 1,
∫_𝕋log^s(1+1/|f|)dμ = ∫_0^∞sτ^{s−1}μ{log(1+1/|f|) > τ}dτ ≤ 2^s + ∫_2^∞sτ^{s−1}·C R log^{20}(2eRτ²)/(τ−1)dτ =: A(R,s) < ∞,
because the integrand is O(τ^{s−2}log^{20}τ) and s < 1. A(R,s) does not depend on f. ∎

**(ii)** Suppose that for some s > 1 a number A(R,s) < ∞ exists for every R (≥ 1). Let R(Λ) ≤ R, μ(E) = m > 0, f ∈ L²_Λ, ‖f‖ = 1; so R(spec f) ≤ R. Put t = (2A(R,s)/m)^{1/s} (we may assume A(R,s) > 0). On {|f| ≤ e^{−t}} log(1+1/|f|) ≥ t, so by Chebyshev's inequality
μ{|f| ≤ e^{−t}} ≤ A(R,s)/t^s = m/2. Hence |f| > e^{−t} on a subset of E of measure ≥ m/2, and ∫_E|f|² ≥ (m/2)e^{−2t}. As f was arbitrary,
C(E,Λ) ≤ (2/m)exp{2(2A(R,s))^{1/s}m^{−1/s}} ≤ exp{B(R,s)/m^{1/s}} with B(R,s) = 2(2A(R,s))^{1/s}+C_s, because log(2/m) ≤ C_sm^{−1/s} for 0 < m ≤ 1.
This holds for every R. So β = 1/s < 1 is admissible in the definition of β*, and β* ≤ 1/s < 1. This contradicts (N3). ∎
(Part (ii) uses only (N3), not Theorem A. It is a statement about uniform bounds, as in the text of Corollary D.)

## 8. Theorem B, second half: the term nρ is necessary
**Proposition 7.** Let n ≥ 3 and 0 < ρ ≤ 1/100. There are p(x) = Σ_{j=1}^nc_je(λ_jx), an interval W and H ⊂ 5W with |H| = ρ|5W| such that sup_W|p| ≥ ½e^{(π/6)nρ}·sup_{5W∖H}|p|.
*Proof.* Let W = [−½,½], 5W = [−5/2,5/2], H = {|x| < 5ρ/2} ⊂ W, |H| = 5ρ = ρ|5W|. Let N = ⌊(n−1)/2⌋ ≥ 1, φ = πρ/2 ∈ (0,π/2), and let T_{2N} be the Chebyshev polynomial of degree 2N. Put
p(x) = T_{2N}(cos(πx/5)/cos φ).
*Frequencies.* T_{2N} is even, so p is a polynomial of degree N in cos²(πx/5) = ½(1+cos(2πx/5)); so p(x) = Σ_{|k|≤N}c_ke(kx/5) has at most 2N+1 ≤ n frequencies (add zero coefficients).
*Off H.* For 5ρ/2 ≤ |x| ≤ 5/2 we have φ ≤ |πx/5| ≤ π/2, so 0 ≤ cos(πx/5)/cos φ ≤ 1 and |p(x)| ≤ 1.
*At 0.* p(0) = T_{2N}(1/cos φ) = cosh(2N·arcosh(1/cos φ)), and arcosh(1/cos φ) = log(1/cos φ+tan φ) ≥ φ, because the function on the left has the derivative 1/cos φ ≥ 1 and vanishes at 0.
So p(0) ≥ cosh(2Nφ) ≥ ½e^{πρN}. Finally N ≥ (n−2)/2 ≥ n/6 for n ≥ 3. Hence sup_W|p| ≥ p(0) ≥ ½e^{(π/6)nρ} ≥ ½e^{(π/6)nρ}sup_{5W∖H}|p|. ∎
So c = π/6 is admissible, and the first half of Theorem B cannot hold with a term smaller than c·nρ in the exponent as soon as nρ is large compared with the other terms.

## 9. Closing remarks
**Level.** Level 1: no hints. Used from outside: (N1) only inside the local estimate of the sheet (Proposition 2′, needed for alternative (B)); (N3) for β* ≥ 1 and for Corollary D(ii); (N2) not at all. The theorem on the power 2 is not used, only the ideas of its Steps 1 and 4, whose proofs are written out here (Propositions 2, 2′ and Lemma 3).
**What is conditional.** Theorem C, Corollary D(ii) and the second half of Theorem B are proved completely. Theorem A, β* = 1 and Corollary D(i) are proved from the first half of Theorem B, which was not examined here.
**The three points that decide the validity of Theorem C.**
1. *Shifts (Lemma 4).* The holes of E near its good points have total measure ≤ 3ρ_*m, so every single shift s ∈ [0,q/2] loses at most 3ρ_*m. Therefore (H) holds for all (N+1)-tuples of shifts, and no exceptional set of shifts has to be removed.
2. *Local estimate (Proposition 2).* f is never approximated by one exponential sum. Only the Gram determinants D_l(…,s,…) are used, which in each variable are exactly sums of |q|² with ≤ l frequencies; the hypothesis on F is applied to each q, at most N+1 frequencies, exceptional set ≤ 3ρ|S|. The losses besides e^{2F} are powers of N and 1/ρ.
3. *Growth lemma (Lemma 6).* It is applied at the scale Q = 4q, larger than the scale q at which (H) is known; this is allowed because all windows that are filled have length ≤ Q/32 = q/8. The levels r_j go down from 1/(2500K) to ρ_*, the scales Q_j from Q to Q/2.
**Where the logarithms come from.** K² = (number of levels)·(ratio Q/w of window sizes), and one factor log(1/μ(E)) from the sum over the steps. No optimization was tried.
**Order of the constants.** R, μ(E) → n → ρ_* = 2^{−16}/n → K → r_0, θ, r_j, R_j. In step k: m_k → N_k → q → Q, δ → M, ρ → price π_k. All absolute constants C are fixed before n.
**Self-check of degenerate cases.** Λ infinite or with one element; D_{m+1} ≡ 0 for some m < N (few frequencies, κ = 0 possible); M_1 = 0 or M_2 = 0 in the definition of G; windows of length up to 2 (counted on the line, E periodic); m_k = 1−ρ_* (terminal case); ∫_E|f|² = 0; n = 1 (K = 16, r_0/ρ_* = 1.64).
**Numerical checks** (small scripts, not stored; no part of the proofs): Lemma 4 on 1260 random sets with holes on many scales (largest quotient 0.70 of the bound 2ρ_*m/(1−ρ_*), 0.39 for single shifts); Claim 2 of Lemma 6 on random sets with K = 3,…,8 (largest quotient 0.96);
(2.2), the bound for b_j, the residual formula and the pointwise identity in (c) of Section 2 on random functions (identity exact to 10^{−13}); Proposition 7 for n ≤ 200 (quotient ≥ 1.87). A first version of the Lemma 4 test showed a quotient 4.0; the cause was a shift of the discrete windows by one grid point, and with exact windows it disappeared.
