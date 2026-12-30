Curated by Paata Ivanisvili

# Blind reconstruction, problem N133, local theorem (Claims 5 and 6 of version B), reader local_3, LEVEL 2

## Verdict table (updated after every step)
| Claim | Verdict | Where |
|---|---|---|
| Claim 5 (solid exceptional set) | PROVED WITH CHANGED CONSTANTS: C{log(eq)+t+qvt^2/kappa}, t = log_2(l/beta). Literally the claim if t <= C log(eq) or t >= log^14(eq); in between a power of the logarithm is lost | Sections 1, 2 |
| Claim 6 (local statement, loss C_eps n^eps (n rho + 1)) | PROVED, in the stronger form C(n rho + 1)log^14(en) (Theorem LF) | Sections 1-8 |

Started 29 December 2026, 20:38 PT. Skeleton saved: 29 December 2026, 20:53 PT. Finished: 29 December 2026, 21:16 PT.
**Level 2.** Read: n133_blind_statements_B.md (md5 ba62267d058ed0a1bb0dc91c99f39791), n133_level2_hints_B.md (md5 d450e6a664b3334b88a0e707b95093fd), n133_level2_hints_A.md (md5 933742c9a7f2eee32e9fb5f8777eb1f2).
Not opened: constructor files, theorem_LF1_B, part*_A, comparison files, the C folder, logs, audits, files of the readers local_1 and local_2.

**Route.** From the hints B: typical point, u(r), blocks, charges, relevant blocks, jump lemma, top scale. The estimates themselves are proved with other tools: a duality lemma (linear algebra and Turán–Nazarov on the circle) for solid exceptional sets, and a spectral localization lemma with Nazarov's uncertainty principle (N2) for few clusters.
With these tools the recursion for A(n) (Proposition 0) and the "long ranges" (Proposition 10) are not needed, and n^ε improves to a power of the logarithm.

---
## 0. Conventions and quoted theorems
e(x) = e^{2πix}; L = log(en); C, c > 0 absolute constants (may change). For a finite multiset Λ of real numbers E(Λ) = span{y^ie(λy) : 0 ≤ i < mult_Λ(λ)}; Ē_q = union of the E(Λ), #Λ ≤ q (it contains all exponential sums with ≤ q frequencies, and each of its elements is a locally uniform limit of such sums).
**(N1)** sup_I|P| ≤ (316|I|/|G|)^{q−1}sup_G|P| for P ∈ Ē_q, G ⊂ I, |G| > 0 (Nazarov 1993, Theorem 1.5; by limits also on Ē_q).
**(N2)** ∫_ℝ|g|² ≤ A_0e^{A_0|S||Σ|}(∫_{ℝ∖S}|g|²+∫_{ℝ∖Σ}|ĝ|²), g ∈ L²(ℝ), |S|, |Σ| < ∞, A_0 absolute (Nazarov 1993, uncertainty principle).

**Main result (Theorem LF, Section 8).** p = Σ_{j≤n}c_je(λ_jx), I a bounded interval, H ⊂ I, |H| = ρ|I|, ρ ≤ 1/100, |p| ≤ 1 on I∖H ⟹ log sup_{I*}|p| ≤ C(nρ+1)L^{14}. This contains Claim 6.

## 1. A duality lemma
**Lemma 1.** Let #Λ = q, τ > 0, 𝔅 ⊂ ℤ finite, 0 ∈ 𝔅, b = #𝔅, N = 4q. There are numbers a_j (j ∈ ℤ) with a_0 = 1, a_j = 0 for j ∈ 𝔅∖{0} and for dist(j,𝔅) ≥ N, such that Σ_ja_jP(y+jτ) = 0 for all P ∈ E(Λ), y ∈ ℝ, and Σ_j|a_j|² ≤ e^{20b}. If 𝔅 = {0}, then Σ_{j≠0}|a_j|² ≤ 4/9.
*Proof.* Let 𝒱 be the space of all R(z) = Σ_{0≤i<N}r_iz^i that vanish at e(λτ) to the order mult_Λ(λ), for all λ (orders added if points coincide); dim 𝒱 ≥ N−q. Let (R_i) be an orthonormal basis of 𝒱 in L²(𝕋) and F = N^{−1}Σ_i|R_i|².
F is a trigonometric polynomial with spectrum in (−N,N), it vanishes at the points e(λτ) at least to the orders mult(λ), and 0 ≤ F ≤ 1 (the reproducing kernel of all polynomials of degree < N is N on the diagonal), ∫F = dim 𝒱/N ≥ ¾. So G = {F ≥ ½} has |𝕋∖G| ≤ 2∫(1−F) ≤ ½.
Let h = Σ_{i∈𝔅}h_iz^i. For G′ = {θ ∈ G : |h|² ≤ 4∫_G|h|²}, |G′| ≥ ¼, (N1) on [0,1] (b frequencies) gives ∫|h|² ≤ sup|h|² ≤ 1264^{2(b−1)}·4∫_G|h|² ≤ δ^{−1}∫F|h|², δ^{−1} = 8·1264^{2(b−1)}.
So the matrix (F̂(j−i))_{i,j∈𝔅} is ≥ δ, and there is h ∈ ℂ^𝔅, |h| ≤ 1/δ, with Σ_{i∈𝔅}h_iF̂(j−i) = 1 for j = 0 and = 0 for j ∈ 𝔅∖{0}. Let F·h = Σa_jz^j. Then a_j = Σ_ih_iF̂(j−i) has the required zeros, a_0 = 1, and
Σ|a_j|² = ∫F²|h|² ≤ ∫F|h|² = Re h_0 ≤ 1/δ ≤ e^{20b}. As Fh vanishes at e(λτ) to the order mult(λ), Σ_ja_jj^me(λτj) = 0 for m < mult(λ), which is the annihilation property.
If 𝔅 = {0}: a_j = F̂(j)/F̂(0), Σ_{j≠0}|F̂(j)|² ≤ ∫(1−F)² ≤ ∫(1−F) ≤ ¼ and F̂(0) ≥ ¾. ∎

**Lemma 2.** Let P ∈ Ē_q, x ∈ ℝ.
(a) |P(x)|² ≤ (11q/d)∫_{x−d}^{x+d}|P|² for d > 0.
(b) Let s > 0, y_1,y_2 ≥ 0, W = [x−y_1,x+y_2], W_s = [x−y_1−s,x+y_2+s], B ⊂ ℝ measurable. Then |P(x)|² ≤ (48q/s)·exp{20+960q|B∩W|/s}·∫_{W_s∖(B∩W)}|P|².
*Proof.* (1.1) For measurable ψ ≥ 0 and τ_0 > 0: τ_0^{−1}∫_{τ_0}^{2τ_0}Σ_{j≠0}ψ(x+jτ)dτ ≤ (3/τ_0)∫ψ. Indeed the part j ≥ 1 is ∫_{y>x}ψ(y)Σ_{Y/2≤j≤Y}(jτ_0)^{−1}dy with Y = (y−x)/τ_0; the sum is empty for Y < 1 and ≤ (Y/2+1)(2/Y)/τ_0 ≤ 3/τ_0 for Y ≥ 1.
(a) τ_0 = d/(8q), 𝔅 = {0}: |P(x)|² ≤ (4/9)Σ_{0<|j|<4q}|P(x+jτ)|² for τ ∈ [τ_0,2τ_0], and |jτ| < d. Take the mean over τ: ≤ (4/9)(3/τ_0)∫ < (11q/d)∫.
(b) τ_0 = s/(8q). By (1.1) with ψ = 1_{B∩W} and Chebyshev, for τ in a set 𝒯 ⊂ [τ_0,2τ_0] of measure ≥ τ_0/2 the set 𝔅 = {0}∪{j : x+jτ ∈ B∩W} has b ≤ 1+48q|B∩W|/s elements. If a_j ≠ 0 and j ∉ 𝔅, then x+jτ has distance < 4q·2τ_0 = s from W and is not in B∩W.
So |P(x)|² ≤ e^{20b}Σ_{j≠0}ψ(x+jτ) with ψ = |P|²1_{W_s∖(B∩W)}; take the mean over τ ∈ 𝒯 and use (1.1): ≤ e^{20+960q|B∩W|/s}·2·(3/τ_0)∫ψ. ∎

## 2. Claim 5: solid exceptional sets
**Theorem 3.** Let P ∈ Ē_q, J an interval, |J| = ℓ, 0 < κ ≤ ¼, 0 < β ≤ κℓ/16, B ⊂ J a finite union of intervals [s+iβ,s+(i+1)β], |B| ≤ vℓ, v ≤ ½, |P| ≤ 1 on J∖B, t = ⌈log_2(ℓ/β)⌉. If x_0 ∈ J, dist(x_0,∂J) ≥ κℓ, then
**log|P(x_0)| ≤ C_1{log(eq) + t + qvt²/κ}.**
*Proof.* If v ≥ κ/24, (N1) gives log|P| ≤ (q−1)log 632 ≤ 168qv/κ. Let v < κ/24, A = log|P(x_0)|, K = 64t, s_i = 2^{−i}κℓ/(4K), R_i = Ks_i (R_0 = κℓ/4), t_1 = min{i ≥ 0 : s_i ≤ β} ≤ t, Θ = 4√K, |P|_♯ = max(|P|,Θ), ⟨I⟩ = mean value of |P|_♯² on I; so ⟨I⟩ ≥ Θ² = 16K.
Call an interval T *(i,ω)-large* if ⟨I′⟩ ≥ e^{2(A−ω)} for every closed interval I′ ⊂ T of length s_i.
**Step 0.** Let 0 ≤ y_1,y_2 ≤ κℓ/2−s_0, W = [x_0−y_1,x_0+y_2], E_1, E_2 the intervals of length s_0 adjacent to W on the left and on the right. Lemma 2(b) with s = s_0: on W∖B |P| ≤ 1, and |W| ≤ κℓ = 4Ks_0 ≤ ¼∫_{E_1}|P|_♯². So
e^{2A} ≤ 48q·e^{20+960qvℓ/s_0}(5/4⟨E_1⟩+⟨E_2⟩) ≤ e^{2ω_0}max(⟨E_1⟩,⟨E_2⟩), 2ω_0 = log(108q)+20+3840qvK/κ. This holds for all pairs (y_1,y_2). Hence either all left intervals E_1 or all right intervals E_2 have mean ≥ e^{2(A−ω_0)}:
one of [x_0−κℓ/2,x_0], [x_0,x_0+κℓ/2] is (0,ω_0)-large; call it T_0, 𝒯_0 = {(T_0,ω_0)}; |T_0| = 2R_0.
**Step i → i+1 (i < t_1).** Let T be (i,ω)-large, |T| ≥ 2R_i. Cut T from the left end into cells I_c = [α_c,α_c+s_i], 1 ≤ c ≤ N_T = ⌊|T|/s_i⌋. Fix c, let 0 ≤ y_1,y_2 ≤ R_i−s_{i+1}, W = [α_c−y_1,α_c+s_i+y_2], E_1, E_2 the adjacent intervals of length s_{i+1}, b_c = |B∩[α_c−R_i,α_c+s_i+R_i]|, ξ = qb_c/s_{i+1}.
For y ∈ I_c∩B Lemma 2(b) with s = s_{i+1} and |W| ≤ (4K+2)s_{i+1} ≤ ⅓∫_{E_1}|P|_♯² give |P(y)|² ≤ 112q·e^{20+960ξ}max⟨E_ν⟩. As |P|_♯² ≤ Θ²+|P|²1_B: ⟨I_c⟩ ≤ Θ²+(b_c/s_i)112q·e^{20+960ξ}max⟨E_ν⟩ ≤ (1+56ξe^{20+960ξ})max⟨E_ν⟩ ≤ e^{21+1016ξ}max(⟨E_1⟩,⟨E_2⟩).
As in Step 0, one of T_c^L = [α_c−R_i,α_c] (type L), T_c^R = [α_c+s_i,α_c+s_i+R_i] (type R) is (i+1,ω_c)-large with 2ω_c = 2ω+21+1016qb_c/s_{i+1}. Its length is R_i = 2R_{i+1}. Let 𝒯_{i+1} be the family of all these (T_c,ω_c), T ∈ 𝒯_i, and 𝒰_i the union of the intervals of 𝒯_i.
(All windows lie in [x_0−κℓ,x_0+κℓ] ⊂ J, because κℓ/2+ΣR_i < κℓ/2+2R_0 = κℓ.)
**Covering.** Let T ∈ 𝒯_i and z ∈ I_c∖𝒰_{i+1}. Then the cells c−K,…,c−1 of T are of type L and the cells c+1,…,c+K of type R (otherwise z would be covered). So if two different cells c < c′ of T contain uncovered points, then c′−c = 1 or c′−c > K (for 2 ≤ c′−c ≤ K the cell c+1 would be of both types). So at most 2N_T/K+2 cells contain uncovered points, and
|T∖𝒰_{i+1}| ≤ 2|T|/K+3s_i ≤ 3.5|T|/K. A subfamily of 𝒯_i with the same union covers no point more than twice; so |𝒰_i∖𝒰_{i+1}| ≤ 7|𝒰_i|/K ≤ 14κℓ/(64t), and |𝒰_{t_1}| ≥ κℓ/2−0.22κℓ ≥ κℓ/4.
**Total loss.** Let z ∈ 𝒰_{t_1} and ω(z) the least ω with z ∈ T, (T,ω) ∈ 𝒯_{t_1}. Follow the chain of cells that leads to T: the cell used at step i has its window [α_c−R_i,α_c+s_i+R_i] inside [z−4R_i,z+4R_i]. So 2ω(z) ≤ 2ω_0+Σ_{i<t_1}(21+1016q|B∩[z±4R_i]|/s_{i+1}).
As ∫|B∩[z±4R_i]|dz = 8R_i|B| ≤ 16Kvℓs_{i+1}, the mean of the last sum over 𝒰_{t_1} is ≤ 21t+65024tqvK/κ. So on a subset 𝒰′, |𝒰′| ≥ κℓ/8, ω(z) ≤ Ω with 2Ω = 2ω_0+21t+130048tqvK/κ.
**End.** Suppose A > Ω+log Θ. For z ∈ 𝒰′ there is an interval I′ ∋ z of length s_{t_1} ≤ β with ⟨I′⟩ ≥ e^{2(A−Ω)} > Θ²; so |P| > Θ ≥ 1 at some point of I′, this point is in B, and z ∈ B+[−β,β]. But |B+[−β,β]| ≤ 3|B| ≤ 3vℓ < κℓ/8. Contradiction. So A ≤ Ω+log Θ. ∎

**Comparison with Claim 5.** Theorem 3 gives Claim 5 literally if ℓ/β ≤ (eq)^{C}, because then t ≤ C log(eq). In general it has log(ℓ/β) in the place of the inner factor log(eq) (this is the form of the linear Remez lemma in the hints A). Claim 5 also holds literally if t ≥ log^{14}(eq):
by Theorem LF (Section 8, valid on Ē_q by limits) on [x−κℓ,x+κℓ] if v ≤ κ/50, and by (N1) if v > κ/50, log|P(x)| ≤ C(qv/κ+1)log^{14}(eq) for every measurable B. In the remaining range C log(eq) < t < log^{14}(eq) I have only the form of Theorem 3. The literal form of Claim 5 is not used anywhere below.

## 3. Spectral localization of exponential sums with a window
In Sections 3–8 n ≥ 3, L = log(en) ≥ 2, α = 1−1/L; so 1/α = 1+1/log n and x^{1/α} ≤ e^mx for 1 ≤ x ≤ n^m.
**Lemma 4 (window).** For an interval J, |J| = h, and 0 < ϑ ≤ ¼ there is φ ∈ C_c^∞(J), 0 ≤ φ ≤ 1, φ = 1 where dist(·,∂J) ≥ ϑh, with |φ^{(k)}| ≤ (4Lk^{1/α}/(ϑh))^k for k ≥ 1.
*Proof.* a_i = ϑh(i+1)^{−1/α}/(2L), i ≥ 0. As ζ(1+x) ≤ 1+1/x, Σa_i ≤ ϑh/2. Let J_1 = {dist(·,∂J) ≥ ϑh/2}, χ_a = a^{−1}1_{[−a/2,a/2]}, φ = 1_{J_1}∗χ_{a_0}∗χ_{a_1}∗… (Hörmander, Linear PDO I, Theorem 1.3.5). The convolutions move points by at most ϑh/4, and
|φ^{(k)}| ≤ Π_{i<k}(2/a_i) = (4L/(ϑh))^k(k!)^{1/α}. ∎

**Lemma 5.** Let #Λ = q, Q ∈ E(Λ), J, h, ϑ, φ as in Lemma 4, ξ ∈ ℝ, t_* = dist(ξ,Λ), N(ξ,t) = #{λ ∈ Λ : |λ−ξ| ≤ t} (with multiplicities). There is an absolute constant c_* > 0 such that with c_3 = c_*/L, c_1 = c_3/20: if (i) c_3(ϑht_*)^α ≥ 1 and (ii) N(ξ,t) ≤ c_1(ϑht)^α for all t ≥ t_*, then
|∫Qφe(−ξy)dy| ≤ 4h·exp{−c_3(ϑht_*)^α}·sup_J|Q|.
*Proof.* Replacing Q by Qe(−ξ·) we may assume ξ = 0. Put u = ϑht_*, t_i = 2^it_*, Λ_i = {λ ∈ Λ : t_i ≤ |λ| < 2t_i}, n_i = #Λ_i, m_i = ⌈c_3(2^iu)^α⌉ (i ≥ 0). By (i) c_3(2^iu)^α ≤ m_i ≤ 2c_3(2^iu)^α; by (ii) n_i ≤ c_1(2^{i+1}u)^α ≤ m_i/10.
*The polynomials.* If n_i ≥ 1 let R_i be the Hermite interpolation polynomial of z^{−m_i} at the points of Λ_i, deg R_i < n_i, f_i = z^{m_i}R_i; otherwise f_i = 0. 1−f_i vanishes at λ ∈ Λ_i to the order of its multiplicity. For f = Σf_kz^k let |f|(Z) = Σ|f_k|Z^k.
Newton's form R_i = Σ_{l<n_i}[λ_1,…,λ_{l+1}](z^{−m})Π_{r≤l}(z−λ_r) (m = m_i) with |[λ_1,…,λ_{l+1}](z^{−m})| = |Σ_{a_1+…+a_{l+1}=m+l, a_r≥1}Πλ_r^{−a_r}| ≤ 2^{m+l}t_i^{−m−l} gives for 0 ≤ Z ≤ t_i
(3.1) |f_i|(Z) ≤ Z^mΣ_{l<n_i}2^{m+l}t_i^{−m−l}(3t_i)^l ≤ 6^{n_i}(2Z/t_i)^{m_i}. The powers of z in f_i lie between m_i and m_i+n_i−1 ≤ 2m_i.
*Annihilation.* Let D = (2πi)^{−1}d/dy and 𝒫 = Π_i(1−f_i), 1−𝒫 = Σ_kd_kz^k. 𝒫(D)Q = 0, so Q = (1−𝒫)(D)Q, and integration by parts with Lemma 4 gives
|∫Qφ| = |∫Q·(1−𝒫)(−D)φ| ≤ h·sup_J|Q|·Σ_k|d_k|(4Lk^{1/α}/(ϑh))^k.
*Estimate of the sum.* 1−𝒫 is ± the sum over the finite sets I ≠ ∅ of Π_{i∈I}f_i. Consider a product of monomials z^{k_i}, i ∈ I, k = Σk_i, i_1 = max I. As α ≥ ½, k ≤ 2Σ_{i≤i_1}m_i ≤ 14m_{i_1}, k/k_i ≤ 28·2^{i_1−i} and m_i ≤ 2·2^{−(i_1−i)/2}m_{i_1}. So Σ_{i∈I}k_ilog(k/k_i) ≤ C m_{i_1} ≤ Ck, that is,
k^{k/α} ≤ C_3^kΠ_{i∈I}k_i^{k_i/α} with an absolute constant C_3. Hence Σ_k|d_k|(4Lk^{1/α}/(ϑh))^k ≤ Σ_{I≠∅}Π_{i∈I}|f_i|(Z_i) with Z_i = 4LC_3(2m_i)^{1/α}/(ϑh) ≤ 4LC_3·4c_3·2^iu/(ϑh) = 16C_3c_*t_i.
Choose c_* so small that 32C_3c_* ≤ e^{−4}. By (3.1) |f_i|(Z_i) ≤ 6^{m_i/10}e^{−4m_i} ≤ e^{−3m_i}. So the sum is ≤ exp(Σ_ie^{−3m_i})−1. Since m_i ≥ max(1,2^{i/2}m_0/2), Σ_ie^{−3m_i} ≤ 0.65e^{−m_0}, and the sum is ≤ 4e^{−m_0} ≤ 4exp(−c_3u^α). ∎

## 4. Few clusters: an estimate from the uncertainty principle
**Lemma 6.** Let Q ∈ E(Λ), #Λ = q ≤ n⁴, N_0 = number of different elements of Λ, J an interval, |J| = h, 0 < ϑ ≤ 1/8, H ⊂ J measurable, B ∈ ℝ, 1 ≤ G ≤ n³, |Q| ≤ e^B on J∖H, |Q| ≤ e^{B+G} on J. If dist(y,∂J) ≥ 2ϑh, then
log|Q(y)| ≤ B + log(C_2qL/ϑ) + C_2L·(|H|/(ϑh))·(N_0G+q).
(q enters only linearly and G only multiplied by the number N_0 of clusters.)
*Proof.* Take φ from Lemma 4, f = Qφ. *Exceptional frequencies.* Let t_0 = C_4LG^{1/α}/(ϑh) with an absolute constant C_4 for which c_3(ϑht_0)^α = c_*C_4^αL^{α−1}G ≥ 2G (possible: α ≥ ½, L^{−1/L} ≥ 0.69). Let Σ_1 = ⋃_{λ∈Λ}[λ−t_0,λ+t_0], |Σ_1| ≤ 2N_0t_0, and
Σ_2 = {ξ : N(ξ,t) > c_1(ϑht)^α for some t > 0}. For ξ ∈ Σ_2 choose such a t = t_ξ; then t_ξ < (N(ξ,t_ξ)/c_1)^{1/α}/(ϑh). By Vitali's covering lemma a compact part of Σ_2 is covered by the triples of finitely many disjoint intervals [ξ_i−t_i,ξ_i+t_i] (slightly enlarged), and Σ_iN(ξ_i,t_i) ≤ q. As 1/α ≥ 1:
|Σ_2| ≤ 7(ϑh)^{−1}Σ_i(N(ξ_i,t_i)/c_1)^{1/α} ≤ 7(ϑh)^{−1}(q/c_1)^{1/α}. Since c_1^{−1/α} ≤ CL, G^{1/α} ≤ e³G, q^{1/α} ≤ e⁴q, the set Σ = Σ_1∪Σ_2 satisfies |Σ| ≤ CL(N_0G+q)/(ϑh).
*Outside Σ.* For ξ ∉ Σ Lemma 5 applies: |f̂(ξ)| ≤ 4he^{B+G}exp{−c_3(ϑh·dist(ξ,Λ))^α}. So
∫_{ℝ∖Σ}|f̂|² ≤ 16h²e^{2B+2G}·N_0·2∫_{t_0}^∞exp{−2c_3(ϑht)^α}dt ≤ 32h²e^{2B+2G}N_0(ϑh)^{−1}e^{−c_3(ϑht_0)^α}∫_0^∞e^{−c_3s^α}ds ≤ CN_0L(h/ϑ)e^{2B}, because the last integral is c_3^{−1/α}Γ(1+1/α) ≤ CL.
*Conclusion.* (N2) with S = H and ∫_{ℝ∖H}|f|² ≤ he^{2B} gives ∫|f|² ≤ CN_0L(h/ϑ)·e^{2B+A_0|H||Σ|}. If dist(y,∂J) ≥ 2ϑh, then φ = 1 on [y−ϑh,y+ϑh], and Lemma 2(a) with d = ϑh gives |Q(y)|² ≤ (11q/(ϑh))∫|f|² ≤ C(q²L/ϑ²)e^{2B+A_0|H||Σ|}. ∎

## 5. Extraction of a block and Taylor approximation
For p with different frequencies λ_1 < … < λ_n and σ > 0 let **Part(σ)** be the partition of the frequencies into the maximal groups ("blocks") with consecutive gaps ≤ σ; cont(σ,λ) is the block that contains λ. Different blocks of Part(σ) have distance > σ, and a block has a hull of length ≤ nσ.
**Lemma 7 (extraction).** For every C_0 there is n_1(C_0) such that for n ≥ n_1: let f ∈ E_n, |f(y)| ≤ (C_0(1+|y|))^n on ℝ, S a set of frequencies of f with hull of length ≤ nσ and distance ≥ σ from the other frequencies of f, f_S the part of f in S, 0 < a ≤ 1, aσ ≥ n⁴, |y| ≤ 3. Then |f_S(y)| ≤ C_5L·sup_{[y−a,y+a]}|f| + e^{−n²}.
*Proof.* Let [a_1,a_2] be the hull of S, w = a_2−a_1, m = 2n³, χ = normalized indicator of [−σ/(2m),σ/(2m)], Ψ = 1_{[a_1−σ/2,a_2+σ/2]}∗χ∗…∗χ (m factors χ). Ψ = 1 on [a_1,a_2] and Ψ = 0 at distance ≥ σ from it. Let k(t) = ∫Ψ(λ)e(λt)dλ; then
|k(t)| ≤ min{w+σ,1/(π|t|)}·min{1,(m/(πσ|t|))^m}, and f_S(y) = ∫f(y−t)k(t)dt. Splitting at 1/(w+σ) and m/σ: ‖k‖_{L¹} ≤ 4+log(m(n+1)) ≤ C_5L. For |t| ≥ a: m/(πσ|t|) ≤ 2n³a/(πn⁴|t|) ≤ a/(n|t|). So
∫_{|t|>a}|f(y−t)k(t)|dt ≤ 2∫_a^∞(C_0(4+t))^n(πt)^{−1}(a/(nt))^mdt ≤ (5C_0)^nn^{−m} ≤ e^{−n²} for n ≥ n_1. ∎

**Lemma 8 (Taylor approximation).** Let C_0, n ≥ n_1(C_0), f ∈ E_n with |f(y)| ≤ (C_0(1+|y|))^n, all frequencies of f in [Λ_0−ω,Λ_0+ω], 0 < a ≤ 1, aω ≥ n⁴, |z| ≤ 3, |f| ≤ e^B on [z−a,z+a], B ≥ 0, 0 < h ≤ 1/(2ω), κ ∈ ℕ. Then there is a polynomial T, deg T < κ, with |f(y)−e(Λ_0y)T(y)| ≤ C_6Le^B(hω)^κ for |y−z| ≤ h.
*Proof.* Let g(y) = f(y)e(−Λ_0y), m = 2n³, k the kernel of Lemma 7 for the hull [−ω,ω] and σ = ω: k(t) = (sin 3πωt/(πt))·(sin(πωt/m)/(πωt/m))^m, g = g∗k. g and k are entire, and g(z+ζ) = ∫g(z−t)k(t+ζ)dt for complex ζ. Let |ζ| ≤ 1/ω. From |sin v| ≤ cosh(Im v), |sin v/v| ≤ cosh(Im v) and cosh(π/m)^m ≤ e^5:
|k(t+ζ)| ≤ C min{ω,1/|t+ζ|}·min{1,(m/(πω|t+ζ|))^m}, and |t+ζ| ≥ |t|/2 for |t| ≥ 2/ω. So ∫|k(t+ζ)|dt ≤ C(1+log m) ≤ CL, and the part |t| > a contributes at most (5C_0)^n(2/n)^m·C ≤ e^{−n²}, as in Lemma 7. So |g(z+ζ)| ≤ CLe^B for |ζ| ≤ 1/ω.
Cauchy's estimates |g^{(l)}(z)|/l! ≤ CLe^Bω^l give for T(y) = Σ_{l<κ}g^{(l)}(z)(y−z)^l/l! the error ≤ Σ_{l≥κ}CLe^B(hω)^l ≤ 2CLe^B(hω)^κ. ∎

## 6. Setting for Theorem LF
By translation and dilation I = [−5/2,5/2], I* = [−½,½], |H| = 5ρ, 0 < ρ ≤ 1/100, p ∈ E_n with n different frequencies, |p| ≤ 1 on I∖H, n ≥ n_0 (a large absolute constant; for n < n_0 (N1) gives log sup_I|p| ≤ 7n_0; ρ = 0 is trivial).
**A priori bounds.** By (N1), sup_I|p| ≤ e^{7n}, and |p(y)| ≤ (C_0(1+|y|))^n on ℝ. If σ ≥ n⁴ and S is a union of blocks of Part(σ), then |p_S(y)| ≤ (4C_0(1+|y|))^n on ℝ: for one block use p_S = p∗k with the kernel of Lemma 7 (a = 1), ∫(1+|t|)^n|k(t)|dt ≤ 2^nC_5L+1 ≤ 4^n/n; there are at most n blocks.
So Lemmas 7, 8 may be applied to p and to all sums of blocks of Part(σ), σ ≥ n⁴ (with n_1(4C_0) ≤ n_0).
**Typical point.** There is x ∈ I*∖H such that (T1) |H∩[x−r,x+r]| ≤ 120ρr for 0 < r ≤ 2, and (T2) |p_S(x)| ≥ e^{−10m_SL}sup_I|p_S| for every block S of every Part(σ), m_S = #S.
*Proof.* If (T1) fails at x for some r, cover: by Vitali the set of these x has measure ≤ 3Σ2r_i ≤ 6·5ρ/(120ρ) = ¼. The different blocks form a laminar family with at most 2n members. For m_S = 1 |p_S| is constant. For m_S ≥ 2 the set M = {y ∈ I : |p_S| < e^{−10m_SL}sup_I|p_S|} satisfies by (N1)
1 ≤ (1580/|M|)^{m_S−1}e^{−10m_SL}, so |M| ≤ 1580(en)^{−10}; the sum over all blocks is ≤ 3160n(en)^{−10} ≤ ¼. Finally |H| ≤ 1/20 and ¼+¼+1/20 < 1. ∎
Fix x. B(r) = [x−r,x+r], **u(r) = log sup_{B(r)}|p|**, u_+ = max(u,0). u is non-decreasing and continuous for r > 0, u(r) ≤ 7n for r ≤ 2, and u(0+) = log|p(x)| ≤ 0.
**Top scale.** Let θ = 1/(20L). If u(1) ≥ 1, there is a_1 ∈ [1,3/2) with a_1(1+θ) ≤ 3/2 and u(a_1(1+θ)) ≤ 2u(a_1). (Otherwise u would double 8L−1 times along the points (1+θ)^k ≤ (1+θ)^{8L} ≤ e^{0.4} < 3/2, so 7n ≥ 2^{8L−1}, false for n ≥ n_0.)
**Growth above a scale.** D^↑(a_1) = u(a_1(1+θ))−u(a_1) ≤ u(a_1); for a ≤ 2n^{−15} ("interior scale") D^↑(a) = u(n^8a)−u(a).
**Levels at the scale a.** J = ⌈L⌉, σ_{−1}(a) = n^{−3}/a, σ_j(a) = n^{10(j+1)}/a for 0 ≤ j ≤ J+1. For a = a_1 only the levels j ≥ 0 are used; so all levels are ≥ n⁴.
**Charged frequencies.** Ch(a_1) = n; for interior a Ch(a) = #{λ : #cont(σ_{J+1}(a),λ) ≥ 2#cont(σ_{−1}(a),λ)}.

## 7. One step and the jump
Let a be a_1 or an interior scale, u(a) ≥ L⁴, and N_* = c_7/(L⁸ρ) with a small absolute constant c_7. *Radii:* R_i = a(1+θ(i+1)/(4(J+4))), 0 ≤ i ≤ J+2; so a < R_0 < … < R_{J+2} < a(1+θ/4), R_{i+1}−R_i = w := aθ/(4(J+4)) ≥ ca/L².
*Relevant blocks.* For D ∈ [L⁴,u(a)] let τ_i = (D/4)(1+i/(J+2)) ∈ [D/4,D/2] and Rel_i(D) = {S ∈ Part(σ_0(a)) : sup_{B(R_i)}|p_S| ≥ e^{u(a)−τ_i}}. Let K_{i,j}(D) be the number of blocks of Part(σ_j(a)) that contain a member of Rel_i(D).
K_{i,j}(D) is non-decreasing in i and in D and non-increasing in j. Let 𝒟(a) = {D ∈ [L⁴,u(a)] : K_{i,j}(D) < N_* for all 0 ≤ i ≤ J+2, 1 ≤ j ≤ J+1}.

**Lemma 9 (one step).** If D ∈ 𝒟(a), then D ≤ C_8L⁹ρ·Ch(a) or D^↑(a) > 16D.
*Proof.* Let D^↑ = D^↑(a) ≤ 16D. Always |p| ≤ e^{u(a)+D^↑} on B(a(1+θ)).
**(1) Choice of the level.** c_l := K_{l,J+1−l}, 0 ≤ l ≤ J+1, is non-decreasing, c_{J+1} ≤ n, and c_0 ≥ 1 (some S ∈ Part(σ_0) has sup_{B(a)}|p_S| ≥ e^{u(a)}/n). If c_{l+1} > ec_l for all l ≤ J, then n ≥ c_{J+1} > e^{J+1} > n. So there is l ≤ J with c_{l+1} ≤ ec_l.
Let j = J−l, K_− = c_l = K_{l,j+1} < N_*, K_+ = c_{l+1} = K_{l+1,j} ≤ eK_− ≤ eN_*, Δ = τ_{l+1}−τ_l = D/(4(J+2)) ≥ D/(10L), and ϱ_1 = R_l, ϱ_2 = R_l+w/3, ϱ_3 = R_l+2w/3, ϱ_4 = R_{l+1}.
**(2) The function Q.** Let 𝓛 be the set of the K_+ blocks of Part(σ_j) that contain a member of Rel_{l+1}, Q = Σ_{S′∈𝓛}p_{S′}. p−Q is a sum of at most n functions p_S, S ∈ Part(σ_0)∖Rel_{l+1}. So with e^{B_1} = 2ne^{u(a)−τ_{l+1}} (≥ 2):
|p−Q| ≤ ½e^{B_1} on B(ϱ_4), |Q| ≤ e^{B_1} on B(ϱ_4)∖H, |Q| ≤ e^{u(a)+D^↑}+e^{B_1} on B(ϱ_4).
**(3) Small cells.** Let h = n^{−3}/σ_j, z ∈ B(ϱ_3+2h), J_z = [z−h,z+h] ⊂ B(ϱ_4), κ = ⌈(D+D^↑)/log n⌉. For S′ ∈ 𝓛 Lemma 7 (f = p, a → θa/4) gives |p_{S′}| ≤ 2C_5Le^{u(a)+D^↑} on B(a(1+θ/2)). Lemma 8 with ω = nσ_j, a → n³/σ_j ≤ n^{−7}a (product n⁴), hω = n^{−2}
gives a polynomial T_{S′}, deg T_{S′} < κ, and a frequency Λ_{S′} ∈ S′ with |p_{S′}−e(Λ_{S′}y)T_{S′}(y)| ≤ CL²e^{u(a)+D^↑}n^{−2κ} ≤ CL²e^{u(a)−2D} on J_z. So Q_z = Σ_{S′∈𝓛}e(Λ_{S′}y)T_{S′}(y) satisfies |Q−Q_z| ≤ e^{B_1} on J_z.
Q_z has at most K_+ different frequencies and dimension q ≤ K_+κ ≤ n³. |Q_z| ≤ 2e^{B_1} on J_z∖H, and |Q_z| ≤ 2e^{B_1+G} on J_z with G = D+D^↑ ≤ 17D. Lemma 6 with ϑ = 1/8 on J_z (length 2h), κ ≤ CD:
log|Q_z(y)| ≤ B_1+6L+CL(|H∩J_z|/h)K_+D for |y−z| ≤ h/2. Call z *typical* if |H∩J_z| ≤ λ_0h, λ_0 = c_8/(L²K_+), c_8 small and absolute. Then the last term is ≤ Δ/10; also 6L ≤ Δ/10, because Δ ≥ L³/10. Hence
(7.1) |Q| ≤ e^{B_1+Δ/4} on [z−h/2,z+h/2] for typical z.
**(4) The exceptional set.** Let z_k = x+kh, Z_k = [z_k−h/2,z_k+h/2], z_k ∈ B(ϱ_3+2h). The number of non-typical z_k is ≤ (λ_0h)^{−1}Σ_k|H∩J_{z_k}| ≤ 3|H∩B(ϱ_4)|/(λ_0h) ≤ 720ρa/(λ_0h) by (T1). Let V⁺ be the union of the non-typical cells and of their two neighbours: |V⁺| ≤ 2160ρa/λ_0 ≤ CL²ρK_+a.
**(5) Groups.** Let 𝓖 be the set of the K_− blocks g ∈ Part(σ_{j+1}) that contain a member S_g of Rel_l. For g ∈ 𝓖 let P_g = Σ_{S′∈𝓛,S′⊂g}p_{S′}. Since Rel_l ⊂ Rel_{l+1}, S_g lies in one of these S′. The frequencies of P_g have distance > σ_{j+1} from the other frequencies of Q, and σ_{j+1}·h/2 = n^7/2 ≥ n⁴.
If y ∈ B(ϱ_3)∖V⁺, then [y−h/2,y+h/2] is covered by typical cells, and Lemma 7 (f = Q, a → h/2) with (7.1) gives |P_g(y)| ≤ C_5Le^{B_1+Δ/4}+e^{−n²} ≤ e^{B_1+Δ/3}.
**(6) Effective dimension.** *There are P̃_g ∈ Ē_{q_g} with |P_g−P̃_g| ≤ e^{B_1} on B(ϱ_3) and Σ_{g∈𝓖}q_g ≤ Ch(a)+K_+κ.* If a = a_1, take P̃_g = P_g; the number of all frequencies is n = Ch(a_1). Let a be interior and S′ ∈ 𝓛. There is at most one block β ∈ Part(σ_{−1}), β ⊂ S′, with #β > ½#S′.
Every λ ∈ S′∖β (every λ ∈ S′, if there is no β) has #cont(σ_{−1},λ) ≤ ½#S′ ≤ ½#cont(σ_{J+1},λ), so it is charged. If β exists, Lemma 7 (f = p, S = β, a → n^7a, σ_{−1}n^7a = n⁴) gives |p_β| ≤ 2C_5Le^{u(n^8a)} = 2C_5Le^{u(a)+D^↑} on B(n^6a);
Lemma 8 (z = x, a → n^6a, h → 2a, ω = nσ_{−1} = n^{−2}/a, hω = 2n^{−2}) replaces p_β on B(2a) by e(Λ_βy)T_β(y), deg T_β < κ, with an error ≤ CL²e^{u(a)+D^↑}(2n^{−2})^κ ≤ CL²e^{u(a)−3D/2}. The sum of ≤ n such errors is ≤ e^{B_1}. This gives P̃_g with q_g = Σ_{S′⊂g}(#{charged λ ∈ S′}+κ); the g are disjoint.
**(7) Theorem 3 for P̃_g.** Let 𝒥 be the union of the cells Z_k ⊂ B(ϱ_3), ℓ = |𝒥| ∈ [a,4a], B = V⁺∩𝒥 (a union of cells of length h), v = |B|/ℓ ≤ CL²ρK_+ ≤ CL²·eρN_* ≤ ½. Points of B(ϱ_2) have distance ≥ w/4 =: κ_0ℓ from ∂𝒥, κ_0 ≥ c/L², and h ≤ κ_0ℓ/16. t = ⌈log_2(ℓ/h)⌉ ≤ log_2(4n^{10(J+1)+3})+1 ≤ CL².
|P̃_g| ≤ e^{B_1+Δ/3+1} on 𝒥∖B. So Theorem 3 gives on B(ϱ_2)
log|P̃_g| ≤ B_1+Δ/3+1+C_1(log(eq_g)+t+q_gvt²/κ_0) ≤ B_1+Δ/3+CL²+CL⁸ρK_+q_g.
**(8) Every group has many effective frequencies.** Lemma 7 (f = P_g, S = S_g, a → w/3, σ_0w/3 ≥ cn^{10}/L² ≥ n⁴): e^{u(a)−τ_l} ≤ sup_{B(ϱ_1)}|p_{S_g}| ≤ C_5L·sup_{B(ϱ_2)}|P_g|+e^{−n²}. As B_1 = u(a)−τ_l−Δ+log(2n), sup_{B(ϱ_2)}|P̃_g| ≥ e^{u(a)−τ_l}/(4C_5L). Comparison with (7):
u(a)−τ_l−log(4C_5L) ≤ u(a)−τ_l−Δ+log(2n)+Δ/3+CL²+CL⁸ρK_+q_g, so ⅔Δ ≤ CL²+CL⁸ρK_+q_g. Since Δ ≥ L³/10 and Δ ≥ D/(10L), for n ≥ n_0: **q_g ≥ cD/(L⁹ρK_+) for every g ∈ 𝓖.**
**(9) Sum.** Ch(a)+K_+κ ≥ Σ_{g∈𝓖}q_g ≥ K_−·cD/(L⁹ρK_+) ≥ cD/(eL⁹ρ). So D ≤ CL⁹ρ(Ch(a)+K_+κ). Here κ ≤ CD/L and K_+ ≤ eN_* = ec_7/(L⁸ρ), so CL⁹ρK_+κ ≤ Cc_7D ≤ D/2 if c_7 is small. Hence D ≤ C_8L⁹ρCh(a). ∎

*Remark.* The factor K_+ (number of clusters) in the density of the exceptional set is cancelled by the number K_− of groups. This is why two thresholds τ_l, τ_{l+1} with K_+ ≤ eK_− are needed.

**Lemma 10 (jump).** Let D ∈ [L⁴,u(a)], K_{i,j}(D) ≥ N_* for some 0 ≤ i ≤ J+2, 1 ≤ j ≤ J+1, and 𝒩(r) = Σ_λ⌊log_2#cont(n⁵/r,λ)⌋. There is an integer ν ≥ 0 with 2^νN_*/(2L) ≤ n such that
(A) there is a′ ∈ (0,n^{−15}a] with u(a)−u_+(a′) ≤ D/2+24·2^νL and 𝒩(a′)−𝒩(a) ≥ 2^νN_*/(2L), or (B) u(a) ≤ D/2+24·2^νL.
*Proof.* Let r_j = n⁵/σ_j(a) = n^{5−10(j+1)}a ≤ n^{−15}a. For each of the K_{i,j}(D) blocks g fix S_g ∈ Rel_i(D), S_g ⊂ g. For 0 < r ≤ r_j let g_r be the block of Part(n⁵/r) that contains g (n⁵/r ≥ σ_j).
*Claim:* (7.2) u_+(r) ≥ u(a)−D/2−10·#g_r·L−4L for 0 < r ≤ r_j. Lemma 7 (f = p, S = g_r, y = x, a → r; (n⁵/r)·r ≥ n⁴): |p_{g_r}(x)| ≤ C_5Le^{u(r)}+e^{−n²}. Lemma 7 (f = p_{g_r}, S = S_g, a → θa/4) and S_g ∈ Rel_i:
e^{u(a)−D/2} ≤ C_5L·sup_I|p_{g_r}|+e^{−n²}, so sup_I|p_{g_r}| ≥ e^{u(a)−D/2}/(2C_5L). By (T2) C_5Le^{u(r)}+e^{−n²} ≥ e^{u(a)−D/2−10#g_rL}/(2C_5L). The right side is ≥ e^{−10nL}/(2C_5L) ≥ 2e^{−n²}, because u(a) ≥ D. So C_5Le^{u(r)} ≥ e^{u(a)−D/2−10#g_rL}/(4C_5L), which gives (7.2).
*Size class.* ⌊log_2#g⌋ takes at most log_2n+1 ≤ 2L values; so there is ν ≥ 0 such that the set 𝒢 of the g with 2^ν ≤ #g < 2^{ν+1} has at least N_*/(2L) members. n ≥ Σ_{g∈𝒢}#g ≥ 2^νN_*/(2L).
*Merging.* Let 𝓡 = {r ∈ (0,r_j] : #g_r ≥ 2^{ν+1} for all g ∈ 𝒢}. If r ∈ 𝓡, then (0,r] ⊂ 𝓡, because g_r grows when r decreases. r_j ∉ 𝓡, since g_{r_j} = g. If r ∉ 𝓡, then #g_r < 2^{ν+1} for some g ∈ 𝒢 and (7.2) gives (7.3) u_+(r) ≥ u(a)−D/2−24·2^νL.
If 𝓡 = ∅, let r → 0 in (7.3): 0 ≥ u(a)−D/2−24·2^νL, because u(0+) ≤ 0. This is (B). If 𝓡 ≠ ∅, put a′ = sup𝓡. A gap δ belongs to a block of Part(n⁵/r) iff r ≤ n⁵/δ; so g_r is constant on some interval (a′−ε,a′], and a′ ∈ 𝓡, a′ < r_j ≤ n^{−15}a. (7.3) holds for r ∈ (a′,r_j]; u_+ is continuous, so it holds for r = a′.
For λ ∈ g ∈ 𝒢: #cont(n⁵/a′,λ) ≥ 2^{ν+1}, and cont(n⁵/a,λ) ⊂ g, #cont(n⁵/a,λ) < 2^{ν+1}. All terms of 𝒩 are non-decreasing when r decreases. So 𝒩(a′)−𝒩(a) ≥ Σ_{g∈𝒢}#g ≥ 2^νN_*/(2L). This is (A). ∎

## 8. Sum over the scales; Theorem LF and Claim 6
**Theorem LF.** log sup_{I*}|p| ≤ C(nρ+1)log^{14}(en).
*Proof.* We may assume n ≥ n_0 and u(1) ≥ 1; I* ⊂ B(1) ⊂ B(a_1), so it is enough to bound u(a_1). Construct a_1 > a_2 > … : let a_k be given.
(i) If u(a_k) < L⁴, stop. (ii) If u(a_k) ∈ 𝒟(a_k), stop; Lemma 9 with D = u(a_k) gives u(a_k) ≤ C_8L⁹ρCh(a_k)+D^↑(a_k)/16.
(iii) Otherwise let D_k = sup𝒟(a_k), or D_k = L⁴ if 𝒟(a_k) = ∅. By Lemma 9 D_k ≤ L⁴+C_8L⁹ρCh(a_k)+D^↑(a_k)/16. As K_{i,j}(D) is monotone in D, 𝒟(a_k) is an interval with left end L⁴, so D = min{2D_k,u(a_k)} (resp. D = L⁴) is not in 𝒟(a_k), and Lemma 10 applies with this D, D/2 ≤ D_k.
In case (B) stop: u(a_k) ≤ D_k+24·2^{ν_k}L. In case (A) put a_{k+1} = a′ ≤ n^{−15}a_k (an interior scale): u(a_k)−u_+(a_{k+1}) ≤ D_k+24·2^{ν_k}L.
𝒩 is integer valued, ≤ n log_2n, and grows in every step (A); so the construction stops at some k_0. Adding up:
(8.1) u(a_1) ≤ Σ_{k≤k_0}[L⁴+C_8L⁹ρCh(a_k)+D^↑(a_k)/16+24·2^{ν_k}L], where the terms with Ch, D^↑ occur only if u(a_k) ≥ L⁴, and the terms 2^{ν_k} only for steps (iii).
*(a)* Σ_{k<k_0}2^{ν_k}N_*/(2L) ≤ 𝒩(a_{k_0})−𝒩(a_1) ≤ n log_2n ≤ 2nL, and 2^{ν_{k_0}}N_*/(2L) ≤ n. So Σ2^{ν_k} ≤ 6nL²/N_* = 6c_7^{−1}nρL^{10}, and k_0−1 has the same bound.
*(b)* For interior a_k, a_{k′} with k′ ≥ k+J+3: σ_{−1}(a_{k′}) ≥ n^{15(J+3)−3}/a_k ≥ σ_{J+1}(a_k). So for k in one residue class mod J+3 the intervals [σ_{−1}(a_k),σ_{J+1}(a_k)] do not overlap, and a fixed λ is charged at most log_2n times. So ΣCh(a_k) ≤ n+(J+3)n log_2n ≤ CnL².
*(c)* For k ≥ 2 n^8a_k ≤ a_{k−1}, so D^↑(a_k) ≤ u(a_{k−1})−u(a_k); and D^↑(a_1) ≤ u(a_1). As u(a_k) > 0 for the k that occur, ΣD^↑(a_k) ≤ 2u(a_1).
Insert this in (8.1): u(a_1) ≤ L⁴(1+C nρL^{10})+C nρL^{11}+u(a_1)/8+C nρL^{11}, so u(a_1) ≤ C(nρ+1)L^{14}. ∎

**Claim 6 is PROVED:** log^{14}(en) ≤ C_εn^ε. Theorem LF is also the first half of Theorem B of version A, with log^{14} in place of log^{17} (I = 5W, I* = W).

## 9. Remarks
**What is used from the hints and what is not.** No hint was found to be false. Lemma 1(b) of the hints is Lemma 2(a) here. Lemma 2 of the hints (Claim 5): see the comparison after Theorem 3. Lemma 3 of the hints is Lemma 7. Lemma 4 of the hints: Lemma 8, with the constant CL instead of C (harmless). Lemma 8 of the hints (jump) is Lemma 10.
Proposition 9 of the hints is replaced by Lemma 9: two thresholds are used, and D is not the drop over one step but any D for which there are fewer than N_* relevant blocks. So every scale that is visited, except the last one, is followed by a jump, which pays for the additive terms L⁴. This is why Propositions 0 and 10 are not needed.
**The points that decide the validity.** (1) Theorem 3: at every level one of the two sides of a cell is dense in large values, and the switches L|R cost only a fraction 1/K of the length. (2) Lemma 5: a frequency at distance t_* from the spectrum is damped by exp(−c(ϑht_*)^α/L) as soon as the local density of the spectrum is small; multiplicities are allowed. (3) Lemma 9, steps (8), (9): every one of the K_− groups needs q_g ≥ cD/(L⁹ρK_+) frequencies, and K_+ ≤ eK_−.
**Order of the constants.** C_1,…,C_6, c_*, C_3, C_4 absolute → c_8 (Lemma 9(3)) → c_7 (in N_*; needs v ≤ ½ and Cc_7 ≤ ½) → C_8 → n_0 (absorbs all inequalities "L³ ≫ L²", "n² ≫ nL", n ≥ n_1(4C_0)).
**Degenerate cases.** N_* < 1 (then 𝒟(a) is empty and Lemma 10 is used with K_{i,j} ≥ 1); N_* > n (ρ very small: the construction stops at a_1); 𝓡 empty; u(a_{k+1}) < 0; blocks of one frequency in (T2); Q_z with multiple frequencies; Λ with coinciding points e(λτ).
**Numerical checks** (small scripts, not stored; no part of the proofs): Lemma 1 for 200 random cases with q ≤ 5, also with clusters (annihilation to 10^{−14}, prescribed coefficients exact, log(Σ|a_j|²)/b ≤ 0.21); (3.1) in exact rational arithmetic for 300 cases (at most 0.07 of the bound); the entropy inequality before C_3 (constant about 2); the covering step of Theorem 3 for all L/R patterns with K ≤ 4, N_T ≤ 14.
**Consequence.** Together with n133_blind_reduction.md (Theorem C, level 1), Theorem LF gives log C(E,Λ) ≤ C(R/μ(E))log^{17}(2eR/μ(E)), hence β* = 1. The quoted theorems (N1), (N2), (N3) are the only external input.
**Not checked.** Claims 1–4, 7–9 of the statements file (not my task). Nobody else has read this text.
