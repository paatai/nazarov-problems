Curated by Paata Ivanisvili

# N131, two exact inequalities for pairs of finite unions (Theorems 1, 2, 3): blind reconstruction, level 1

STATUS: FINAL, 4:01 to 4:06 AM PT, 31 December 2026. No level 2 request. Read: `blind_inputs/N131_peak_level1.md` (md5 072dbb1a1bcb94f59752c105b368dfc3) only.

## 0. Verdicts
| Claim | Verdict | Level |
|---|---|---|
| Theorem 1, inequality | **PROVED** (2.1, 2.2) | 1 |
| Theorem 1, consequence | **PROVED** (2.3) | 1 |
| Theorem 2, inequality | **PROVED** (3.1) | 1 |
| Theorem 2, consequence | **PROVED** (3.2; also for touching pieces) | 1 |
| Theorem 3 (a) | **PROVED** (4.1) | 1 |
| Theorem 3 (b) | **PROVED** (4.2) | 1 |

Plan. W(x) = det(F_j(x+k eta)), k = 0..N-1, has its spectrum in the interval T_1+...+T_N of length |T|, and it is small where F is small at all points x+k eta. Theorem of Abreu and Speckbacher for W. Lower bound of ||W||: Theorem 1 by a boundary Schwarz lemma at the peak of |F_+|, Theorem 2 by positivity (Vandermonde). Theorem 3: optimal T is a superlevel set of |(F 1_S)^|, so F^ has no zeros on T.

## 1. The determinant
Let T be cut into intervals T_1 < … < T_N, F ∈ PW_T, F = ΣF_j, F_j the part with frequencies in T_j, η > 0, S a union of M bounded intervals, ε = ∫_{ℝ∖S}|F|²,
W(x) = det(F_j(x+kη))_{0≤k<N, 1≤j≤N}, S′ = ∪_{k=0}^{N−1}(S−kη).
**Lemma 1.1.** (a) W ∈ PW_I for the interval I = T_1+…+T_N, |I| = |T|. (b) |S′| ≤ |S|+M(N−1)η. (c) If |F_j| ≤ A_j on ℝ, then for every j_0 ∫_{ℝ∖S′}|W|² ≤ N^N·ε·∏_{j≠j_0}A_j². (d) With n′ = (|S|+M(N−1)η)|T|: ε_{n′}‖W‖² ≤ N^N·ε·∏_{j≠j_0}A_j².
*Proof.* (a) The products F_1(x+k_1η)⋯F_N(x+k_Nη) have frequencies in I (F_j ∈ L²∩L^∞). (b) A component (α,β) of S contributes a subset of (α−(N−1)η,β). (c) Add all other columns to the column j_0: it becomes (F(x+kη))_k. By Hadamard's inequality (columns) |W(x)|² ≤ Σ_k|F(x+kη)|²·∏_{j≠j_0}(NA_j²). For x ∉ S′ all points x+kη are outside of S, so the integral of the sum over ℝ∖S′ is ≤ Nε. (d) The theorem of Abreu and Speckbacher for W, I and E = S′ gives ∫_{ℝ∖S′}|W|² ≥ ε_{|S′||T|}‖W‖² ≥ ε_{n′}‖W‖², since ε_n decreases. ∎

## 2. Theorem 1
T = −T and S is real, so with F also F̄ is a top function; hence there is a real top function F, ‖F‖ = 1, ∫_{ℝ∖S}|F|² = ε, ∫_S|F|² = λ_0. N = 2, F_1 = F̄_2, F_+ := F_2 with frequencies in (a,b), F = 2Re F_+. Let A = max|F_+| = |F_+(x_0)| > 0 (F_+ is continuous and tends to 0 at ∞). Take η = h.
**2.1. Lower bound of W.** W(x) = F̄_+(x)F_+(x+h)−F_+(x)F̄_+(x+h) = 2i·Im(F_+(x+h)F̄_+(x)). Let G(x) = F_+(x_0+x)F̄_+(x_0)/A: frequencies in (a,b), |G| ≤ A, G(0) = A. The function g(x) = e(−ax)G(x) has frequencies in (0,b−a), so it is bounded by A in the upper half-plane. As Re g(iy) ≤ A = g(0) for y > 0, Re(i g′(0)) ≤ 0, that is Im g′(0) ≥ 0. So Im G′(0) = Im g′(0)+2πaA ≥ 2πaA (g(0) = A is real). By Taylor's formula and Bernstein's inequality |G‴| ≤ (2πb)³A
Im G(h)−Im G(−h) ≥ 2h·2πaA−(h³/3)(2πb)³A = 2A[2πah−(2πbh)³/6] ≥ 2πahA,
because (2πbh)² ≤ 3a/b means (2πbh)³/6 ≤ ½·2πah. So |Im G(h)| or |Im G(−h)| is ≥ πahA. As |W(x_0)| = 2A|Im G(h)| and |W(x_0−h)| = 2A|Im G(−h)|, sup|W| ≥ 2πahA². W ∈ PW_I, |I| = |T|, so sup|W|² ≤ |T|‖W‖², and ‖W‖² ≥ (2πah)²A⁴/|T|.
**2.2. End.** Lemma 1.1(d) with N = 2, A_1 = A_2 = A: ε_{n′}(2πah)²A⁴/|T| ≤ 4εA². And λ_0 = ∫_S|F|² ≤ |S|(2A)², so A² ≥ λ_0/(4|S|). Hence ε ≥ ε_{n′}(2πah)²A²/(4|T|) ≥ λ_0(2πah)²ε_{n′}/(16|S||T|). ∎ **PROVED.**
**2.3. The consequence.** For (S,tT) a, b are replaced by ta, tb; take h = h_1/t, h_1 = (3a/b)^{1/2}/(2πb). Then n′ = t|S||T|+Mh_1|T| and ε(S,tT) ≥ λ_0(S,tT)(2πah_1)²ε_{n′}/(16t|S||T|). ε_n ≥ c·n^{1/2}e^{−πn} for n ≥ n_0 > 0 (asymptotics, continuity, positivity); λ_0(S,tT) is positive, continuous in t and tends to 1, so it is ≥ c(S,T) for t ≥ 1. Together ε(S,tT) ≥ c(S,T)t^{−1/2}exp(−πt|S||T|). ∎ **PROVED.**

## 3. Theorem 2
**3.1. The inequality.** F_j(x) = ∫_{T_j}F^(w)e(wx)dw, so |F_j| ≤ m_j =: A_j. With F^(w) = σ_je(−cw)p(w) on T_j
W(x) = ∫_{T_1×…×T_N}∏_jσ_je(−cw_j)p(w_j)·det(e(kηw_j))_{k,j}·e(x(w_1+…+w_N))dw.
The Vandermonde determinant is ∏_{j<k}(e(ηw_k)−e(ηw_j)) = i^{N(N−1)/2}e(η(N−1)(w_1+…+w_N)/2)∏_{j<k}2sin(πη(w_k−w_j)). So W^(ω) = (a number of modulus 1 that depends on ω only)·∫_{w_1+…+w_N=ω}∏_{j<k}2sin(πη(w_k−w_j))∏p(w_j), and the integrand is ≥ 0, because 0 < η(w_k−w_j) ≤ η|hull T| ≤ 1 for j < k. *Nothing cancels*, so
∫|W^(ω)|dω = Δ(η)∏m_j, and ‖W‖² ≥ |T|^{−1}(∫_I|W^|)² = |T|^{−1}Δ(η)²∏m_j² (|I| = |T|).
Let m_{j_0} = max m_j. Lemma 1.1(d): ε_{n′}|T|^{−1}Δ(η)²∏m_j² ≤ N^Nε∏_{j≠j_0}m_j², that is ε ≥ ε_{n′}Δ(η)²m_{j_0}²/(N^N|T|). Finally 1−ε = ∫_S|F|² ≤ |S|(Σm_j)² ≤ |S|N²m_{j_0}². So ε ≥ (1−ε)Δ(η)²ε_{n′}/(N^{N+2}|S||T|). ∎ **PROVED.**
**3.2. The consequence.** Let F = F_t be the top function for (S,tT), D_j = sup_{tT_j}p/m_j.
*Claim: D_j ≤ C₁t for large t, C₁ = C₁(S,T).* From Q_{tT}P_SF = λ_0F: λ_0F^ = ψ on tT, ψ(z) = ∫_SF(x)e(−zx)dx, an entire function with |ψ(z)| ≤ C e^{C|Im z|}. ∫_{tT}|ψ|² = λ_0² and λ_0 → 1, so |ψ(ζ)| ≥ ct^{−1/2} for some ζ ∈ tT. Let J = tT_j, μ = max_J|ψ|, B a disc with the centre in J and the radius 2t|hull T|. In B |ψ| ≤ e^{Ct}; the harmonic measure of J at ζ in B∖J is ≥ c > 0 (scaling). By the two-constant theorem ct^{−1/2} ≤ μ^ce^{Ct}, so μ ≥ e^{−C′t}. Near J the harmonic measure of ∂B is ≤ C(dist(z,J)/t)^{1/2}, so |ψ(z)| ≤ μexp(C″t(dist(z,J)/t)^{1/2}) ≤ Cμ for dist(z,J) ≤ 1/t. By Cauchy's estimate |ψ′| ≤ Ctμ on J, so |ψ| ≥ μ/2 on an interval of the length ≥ c/t in J, and ∫_J|ψ| ≥ cμ/t. As p = |ψ|/λ_0 on J, the claim follows.
*Lower bound of Δ.* Take η = 1/(2t|hull T|). sin(πu) ≥ 2u for 0 ≤ u ≤ ½, so 2sin(πη(w_k−w_j)) ≥ 4η(w_k−w_j), and for j < k w_k−w_j ≥ dist(w_j,∂(tT_j)). Under the probability density ∏p(w_j)/m_j the event {dist(w_j,∂(tT_j)) ≥ r for all j}, r = 1/(4NC₁t), has a probability ≥ 1−N·2r·C₁t = ½. So Δ(η) ≥ ½(4ηr)^{N(N−1)/2} ≥ ct^{−N(N−1)}.
*End.* n′ = t|S||T|+M(N−1)|T|/(2|hull T|) = t|S||T|+O(1), 1−ε → 1; the inequality gives ε(S,tT) ≥ ct^{−C}exp(−πt|S||T|) along the sequence, which is better than the claim. ∎ **PROVED.** (This includes the case of touching neighbours; if all gaps of the pieces are positive, Δ(η) ≥ c is immediate.)

## 4. Theorem 3
**4.1. (a).** Let S = c−S, T optimal for S, λ_0 = λ_0(S,T).
*A symmetric top function.* (𝒥F)(x) = conj F(c−x) has the Fourier transform e(−cw)conj F^(w); 𝒥 is antilinear, isometric, 𝒥² = 1, and it preserves PW_T and ∫_S|F|². So the eigenspace of the top functions is 𝒥-invariant, and one of F+𝒥F, i(F−𝒥F) is ≠ 0 and 𝒥-invariant. Let F = 𝒥F be a top function. Then F^(w) = e(−cw/2)ρ(w) with a real function ρ.
*No zeros on T.* λ_0F^ = (F1_S)^ on T (eigenvalue equation Q_TP_SF = λ_0F). Let f = F1_S/‖F1_S‖. Then ∫_T|f^|² = λ_0, since ‖F1_S‖² = λ_0 and ∫_T|(F1_S)^|² = λ_0². For every measurable T′ with |T′| = |T| ∫_{T′}|f^|² ≤ λ_0(S,T′) ≤ λ_0(S,T) (roles of the two sets exchanged; T is optimal). So T maximizes ∫_{T′}|f^|² among the sets of its measure. Hence |f^| ≥ κ a.e. on T, |f^| ≤ κ a.e. off T for some κ ≥ 0, and κ > 0, because the analytic function f^ is not 0 a.e. off T. By continuity |f^| ≥ κ on the closure of T.
So on every component T_j ρ is continuous without zeros and has a constant sign σ_j; F^ = σ_je(−(c/2)w)|ρ(w)|, m_j > 0. This is the assumption of Theorem 2 (with c/2 in the place of c). The rest is the definition of "optimal" and Theorem 2. ∎ **PROVED.**
**4.2. (b).** ε(S,T) = ε(T,S), and the assumptions are symmetric; so let T be the set with K components, N = K ≥ 2. By (a) Theorem 2 can be used. Take η = min{1/(2H), 1/(M(N−1)|T|)}.
– For w_j ∈ T_j, j < k: g ≤ w_k−w_j ≤ H, so 2sin(πη(w_k−w_j)) ≥ 4ηg, Δ(η) ≥ (4ηg)^{N(N−1)/2}, and 1/(4ηg) = max{2H,M(N−1)|T|}/(4g) ≤ MNH/g (|T| ≤ H).
– n′ ≤ |S||T|+1, and ε_n ≥ c_0e^{−πn} for all n > 0 with an absolute c_0 > 0 (ε_n is continuous and positive, ε_n → 1 for n → 0, asymptotics for n → ∞). So log(1/ε_{n′}) ≤ π|S||T|+C.
– λ_0(S,T) ≥ λ_0(S_1,T_1) for the longest components S_1, T_1, and |S_1||T_1| ≥ |S||T|/(MN) ≥ 1/(MN). For two intervals with the product n ≤ 1 λ_0 ≥ tr(A²)/tr(A) ≥ cn for the operator A = P_SQ_TP_S. So 1−ε(S,T) ≥ c/(MN).
Theorem 2 gives log(1/ε(S,T)) ≤ π|S||T|+C+log(CMN)+N(N−1)log(MNH/g)+(N+2)log N+log(|S||T|) ≤ π|S||T|+O(K²log(e+|S||T|MNH/g)), since N = K ≥ 2, H ≥ g, |S||T| ≥ 1. ∎ **PROVED.**

## 5. Remarks
The only black box is the theorem of Abreu and Speckbacher as quoted (for general measurable E of finite measure and an interval I); I did not check it. *Numerical attempt to refute Theorem 1 (not a part of the proof):* 25 random cases (M = 1 to 3), h maximal: ε(S,T) was at least 9.0 times the right side. In Theorem 2 F need not be a top function; the consequence holds in the stronger form ε(S,tT) ≥ ct^{−C}exp(−πt|S||T|).

End: 4:06 AM PT, 31 December 2026.
