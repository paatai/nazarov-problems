Curated by Paata Ivanisvili

# N138: lower bounds of the order (log log)^{−1/2} for 1-separated frequencies on an interval of length 1. Self-contained proof

Self-contained text for auditors, 29 December 2026 (searcher D, 19:56 PT). It is the proof of `notes_M.md`, Part VII, written out so that no other file is needed; no new results. **Status: the shorter text was derived again by the coordinator (19:45 PT) and by a hostile reader (20:04 PT), no gap. The same reader then derived every step of this longer text from this file alone (20:24 PT): complete and correct; his small corrections are entered. Not audited by the project.** The only deep classical result that is quoted is Fefferman's inequality for H¹ and BMO.

## 0. Statements

e(x) = e^{2πix}, I = [−½,½], log = natural logarithm, log_+ = max(log,0). λ_1 < … < λ_N are real with λ_{j+1}−λ_j ≥ 1, a_j ∈ ℂ, f(t) = Σ_ja_je(λ_jt), S = Σ_j|a_j|/(1+λ_j−λ_1).

**Theorem A.** There is an absolute constant C such that S ≤ C(1+log K)^{1/2}∫_I|f(t)|dt whenever K ≥ 2 is an integer and 1+λ_N−λ_1 < 2^K.
 If λ_j−λ_1 ≤ Qj for all j, then 1+λ_j−λ_1 ≤ (1+Q)j, and so ∫_I|f| ≥ c_Q(log log(N+10))^{−1/2}Σ_j|a_j|/j.

**Theorem B.** There is an absolute constant C such that S ≤ C(log log(16/δ))^{1/2}∫_{|t|<(1+δ)/2}|f(t)|dt for 0 < δ ≤ 1.

*Not proved here:* the weights 1/j for sequences with arbitrary gaps; anything about the sharpness. (Context, not used: the examples of `targets/mps-critical-length-2/constructor_A5.md`, for which λ_j−λ_1 ≤ 3j, show that the exponent ½ cannot be replaced by a smaller one.)

**Conventions.** C, c > 0 are absolute constants that may change from line to line; they never depend on K, k, λ, ζ, on the frequencies, on the constants C_1, C_2 of Section 1, or on H (Section 6), unless this is said. ζ ∈ [0,1/8] is a parameter; **𝔼 is the mean over ζ ∈ [0,1/8]**; all quantities below depend piecewise continuously on ζ. For h ∈ L¹(ℝ), ĥ(ξ) = ∫h(t)e(−ξt)dt. By translation of the frequencies λ_1 = 1; so S = Σ|a_λ|/λ. Λ = {λ_1,…,λ_N}, J_k = Λ∩[2^k,2^{k+1}); #J_k ≤ 2^k.

**Idea.** For every λ ∈ Λ one needs a bounded function G_λ on I that is orthogonal to e(μt), μ ∈ Λ∖{λ}. Mordell's functions G_λ = e(−λt)−Σ(±)ν_pe(−(λ+p)t), ν_p ≥ 0, Σν_p ≤ 1, p ∈ ℤ, have this property. Σ_λ(ε_λ/λ)G_λ is then tested against f; its norm in BMO is controlled if the masses ν_p do not concentrate for many λ in the same place. They can concentrate at a gap of Λ where the fractional parts go down by a small a. We replace the lattice λ+ℤ by lattices with a slowly varying shift, at the distance u from λ of size at least cζ(1+log_+(2^k/u))^{−3}. For most ζ the mass does not concentrate at a given place, and the mean over ζ is spread sufficiently.

---

## 1. A lattice with a small variable shift

Let K ≥ 2, Λ ⊂ [1,2^K). C_2 ≥ 40 and C_1 ≥ 4C_2 are constants, fixed in Section 6. Let k_1 be the smallest integer with 2^{k_1} ≥ C_1K².

**The case k ≥ k_1.** Let U = 2^k, let 𝒥 ≥ 0 be the largest integer with 2^𝒥 ≤ U/(C_2K), and
 s_j = 2^j/U, ϵ_j = c_𝒥(1+j)^{−3} (0 ≤ j ≤ 𝒥), Σϵ_j = 1 (so ½ ≤ c_𝒥 ≤ 1).
Then C_2K ≤ 1/s_𝒥 ≤ min(2C_2K,U). For w ∈ ℂ∖(−∞,−1/s_𝒥] let b(w) = ∏_{j≤𝒥}(1+s_jw)^{2ζϵ_j} (principal branches), and
 B(z) = b(2πiz), B̃(z) = b(−2πiz), A(x) = Σ_jϵ_jarctan(2πs_jx), α(x) = 2ζA(x) (x ∈ ℝ).
B̃ is analytic in Im z > −1/(2πs_𝒥), B in Im z < 1/(2πs_𝒥). For x ∈ ℝ: B̃(x) = conj B(x), B(x) = |B(x)|e^{iα(x)}. α is odd, increasing, |α| ≤ πζ ≤ π/8.

**(1.1)** For w, w′ ≥ 0: b is non-decreasing, b ≥ 1, b(w+w′) ≤ b(w)b(w′), b(2w) ≤ 2b(w), **b(w) ≤ C(1+w/U)^{1/4}**. *Proof.* b(U) = ∏(1+2^j)^{2ζϵ_j} ≤ exp(¼Σ_j(1+j)ϵ_j) ≤ C. For w ≥ U, 1+s_jw ≤ (1+s_jU)w/U, so b(w) ≤ b(U)(w/U)^{2ζ}. The rest is clear. ∎

**(1.2)** Let κ(s) = π^{−1}∫_{1/s_𝒥}^∞Im b(−x+i0)e^{−xs}dx for s > 0. Then κ ≥ 0, and for Re w ≥ 0: b(w) = 1+∫_0^∞(1−e^{−ws})κ(s)ds.
*Proof.* |b(w)| ≤ C_U(1+|w|)^{1/4}. Cauchy's formula for (b(w)−1)/w in the plane without the cut (large circle, both sides of the cut, b(w̄) = conj b(w)) gives (b(w)−1)/w = π^{−1}∫_{1/s_𝒥}^∞Im b(−x+i0)dx/(x(x+w)). Now w/(x(x+w)) = ∫_0^∞(1−e^{−ws})e^{−xs}ds. The argument of b(−x+i0) is 2πζΣ_{s_jx>1}ϵ_j ∈ [0,π/4]; so Im b(−x+i0) ≥ 0. ∎
Hence B̃(z) = 1+∫_0^∞(1−e(zs))κ(s)ds for Im z ≥ 0, and B(z) = 1+∫_0^∞(1−e(−zs))κ(s)ds for Im z < 1/(2πs_𝒥) (first for Im z ≤ 0, then by analytic continuation, because of (1.4)).

Let ω(v) = 1+∫_v^∞κ(s)ds, v > 0. κ is decreasing. **For v > 0**
 **(1.3)** ω(v) ≤ 2b(1/v), ∫_0^vsκ(s)ds ≤ 2v b(1/v), |κ^{(i)}(v)| ≤ C_iv^{−i−1}b(1/v) (i = 0,1,2,…);
 **(1.4)** κ(s+s′) ≤ e^{−s′/s_𝒥}κ(s), and ∫_v^∞κ ≤ Ce^{−v/s_𝒥} ≤ Cε_* for v ≥ ¼, where **ε_* = e^{−C_2K/4}.**
*Proof.* Put w = 1/v in (1.2). As 1−e^{−s/v} ≥ (1−1/e)min(1,s/v), we get the first two bounds. κ(v) ≤ (2/v)∫_{v/2}^vκ ≤ (2/v)ω(v/2) ≤ Cv^{−1}b(1/v), and x^ie^{−xv} ≤ C_iv^{−i}e^{−xv/2} gives |κ^{(i)}(v)| ≤ C_iv^{−i}κ(v/2). In (1.4) the first part holds since x ≥ 1/s_𝒥 in the integral; so ∫_v^∞κ ≤ e^{1−v/s_𝒥}ω(s_𝒥), and ω(s_𝒥) ≤ 2b(1/s_𝒥) ≤ 2b(U) ≤ C. ∎

**(1.5) The lattice.** Let S_0(z) = (1/2i)[e(z/2)B(z)−e(−z/2)B̃(z)], |Im z| < 1/(2πs_𝒥). For x ∈ ℝ, S_0(x) = Im(e^{iπx}B(x)) = |B(x)|sin(πx+α(x)). The function πx+α(x) is an increasing bijection of ℝ. So the real zeros of S_0 are the points e_m (m ∈ ℤ) with πe_m+α(e_m) = πm. We have e_0 = 0, e_{−m} = −e_m, 0 ≤ m−e_m ≤ 1/8 for m ≥ 0, and since 0 ≤ α(e_{m+1})−α(e_m) ≤ π/8 for m ≥ 0,
 **7/8 ≤ l_m := e_{m+1}−e_m ≤ 1, Σ_{m≥0}(1−l_m) ≤ 1/8.**
S_0′(0) = π+α′(0) =: πc_0, 1 ≤ c_0 ≤ 2.

**(1.6) Dependence on ζ.** Let 0 ≤ ζ < ζ′ ≤ 1/8 and m ≥ 1, e = e_m for ζ, e′ = e_m for ζ′. Then c(ζ′−ζ)A(e′) ≤ e−e′ ≤ 1/8. Moreover, with **θ_k(x) := (1+log_+(2^k/x))^{−3}**, A(x) ≥ cθ_k(x) for x ≥ C_2K. (θ_k is non-decreasing; this is used in Lemma 3 (ii) for A(e′_{m+1}) ≥ cθ_k(e′_{m+1}) ≥ cθ_k(D).)
*Proof.* π(e−e′) = 2ζ′A(e′)−2ζA(e) = 2(ζ′−ζ)A(e′)−2ζ(A(e)−A(e′)). If e ≤ e′, the right side would be > 0, a contradiction; so e > e′. As 2πs/(1+(2πsx)²) ≤ 1/(2x), 0 ≤ A′ ≤ 1 on [½,∞), and (π+¼)(e−e′) ≥ 2(ζ′−ζ)A(e′). The upper bound holds as both points are in [m−1/8,m]. For x ≥ C_2K let i be the smallest integer ≥ 0 with 2^i ≥ U/(2x); i ≤ 𝒥 because 2^{𝒥+1} > U/(C_2K). For i ≤ j ≤ 𝒥 we have s_jx ≥ ½, so A(x) ≥ ϵ_iarctan π ≥ c(1+i)^{−3}. ∎

**(1.7) The dual functions.** For p ∈ {e_m: m ∈ ℤ} let
 **β_p(v) = ω(v)+∫_0^vκ(s)(1−e(ps))ds (v > 0)**,
 Ξ_p(t) = e(−p(½+t))β_p(½+t)+∫_{1/2−t}^∞κ(s)e(−p(t−½+s))ds for |t| < ½,
 Ξ_p(t) = e(−p(½+t))∫_{1/2+t}^∞κ(s)e(ps)ds for t > ½, Ξ_p(t) = ∫_{1/2−t}^∞κ(s)e(−p(t−½+s))ds for t < −½.
*Then Ξ_p ∈ L¹(ℝ), and ∫_ℝΞ_p(t)e(xt)dt = S_0(x)/(π(x−p)) for x ∈ ℝ.*
*Proof.* Let 0 < Im z < 1/(2πs_𝒥). All integrals below converge absolutely, and ∫_0^∞e(−pv)e(zv)dv = −1/(2πi(z−p)).
 Let Y(v) = 1_{v>0}e(−pv)β_p(v). Since β_p(v) = 1+∫_0^∞κ(s)(1−1_{s<v}e(ps))ds, we have Y(v) = 1_{v>0}e(−pv)+∫_0^∞κ(s)[1_{v>0}e(−pv)−1_{v>s}e(−p(v−s))]ds, and so ∫Y(v)e(zv)dv = −B̃(z)/(2πi(z−p)).
 Let Z(t) = 1_{t>1/2}e(−p(t−½))+∫_0^∞κ(s)[1_{t>1/2}e(−p(t−½))−1_{t>1/2−s}e(−p(t−½+s))]ds. In the same way ∫Z(t)e(zt)dt = −e(z/2)B(z)/(2πi(z−p)).
 So the transform of Y(½+t)−Z(t) at z is [e(z/2)B(z)−e(−z/2)B̃(z)]/(2πi(z−p)) = S_0(z)/(π(z−p)). Now Y(½+t)−Z(t) = Ξ_p(t): this is immediate for |t| < ½ and for t < −½. For t > ½ use β_p(v) = B̃(p)+∫_v^∞κ(s)e(ps)ds and Z(t) = e(−p(t−½))B(p); the terms without integral over κ add up to e(−pt)[e(−p/2)B̃(p)−e(p/2)B(p)] = −2ie(−pt)S_0(p) = 0. By (1.4) Ξ_p decays exponentially; so both sides are analytic near ℝ, and z may be real. ∎

**(1.8)** |β_p(v)| ≤ Cb(max(1/v,|p|)); hence ‖Ξ_p‖_{L¹(ℝ)} ≤ Cb(|p|), and |Ξ_p(t)| ≤ ∫_{|t|+1/2}^∞κ ≤ Ce^{−|t|/s_𝒥} for |t| > ½.
*Proof.* |1−e(ps)| ≤ min(2,2π|p|s). For |p|v ≤ 1 use (1.3): |β_p(v)| ≤ 2b(1/v)+4π|p|v b(1/v). For |p|v > 1 split at 1/|p|: ≤ 2b(1/v)+4πb(|p|)+2ω(1/|p|). By (1.1) ∫_0^1b(1/v)dv ≤ C. ∎

**The case k < k_1.** Put B = B̃ = b = ω = β_p = 1, κ = 0, S_0(x) = sin πx, c_0 = 1, e_m = m, l_m = 1, Ξ_p(t) = 1_I(t)e(−p(½+t)). All statements above that make sense hold (with ε_* replaced by 0). Nothing depends on ζ.

## 2. Mordell's lemma for this lattice

**Lemma 1.** Let 0 < p_1 ≤ x_1 < p_2 ≤ x_2 < … and 0 < q_1 ≤ u_1 < q_2 ≤ u_2 < … be finite or infinite, in the infinite case tending to ∞ with Σ(1/p_r−1/x_r) < ∞, Σ(1/q_r−1/u_r) < ∞. Let
 P_+(z) = ∏_r(1−z/x_r)/(1−z/p_r), P_−(z) = ∏_r(1+z/u_r)/(1+z/q_r), P = P_+P_−, 𝒫 = {p_r}∪{−q_r}.
Then P(z)/z = 1/z−Σ_{p∈𝒫}ν_p/(z−p) with **ν_p ≥ 0**, Σν_p = 1−lim_{ρ→∞}P(iρ) ≤ 1, |P(iρ)| ≤ 1, and Σ_{|p|≥ρ}ν_p ≤ 2|P(iρ)| for ρ > 0.
*Proof.* Finite sequences: P(z)/z has simple poles and is O(1/|z|) at ∞, so it is the sum of its principal parts; the residue at 0 is 1. Near p_s write P(z)/z = z^{−1}·∏(p_r(x_r−z)/(x_r(p_r−z)))·P_−(z). At z = p_s all factors with r ≠ s are positive (x_r < p_s for r < s, p_r > p_s for r > s), P_−(p_s) > 0, x_s−p_s ≥ 0, and 1/(p_s−z) = −1/(z−p_s); so the residue is ≤ 0. In the same way at −q_s: the factor 1/z is negative, all others are ≥ 0. So ν_p ≥ 0. From P(z) = 1−Σν_pz/(z−p) we get Σν_p = 1−P(∞), P(∞) = ∏(p_r/x_r)∏(q_r/u_r) ∈ (0,1], and P(z) = P(∞)+Σν_pp/(p−z); so |P(iρ)| ≥ Re P(iρ) ≥ Σν_pp²/(p²+ρ²) ≥ ½Σ_{|p|≥ρ}ν_p. |P(iρ)|² = ∏(1+ρ²/x_r²)/(1+ρ²/p_r²)·∏(1+ρ²/u_r²)/(1+ρ²/q_r²) ≤ 1.
 Infinite sequences: take the first n factors, n → ∞. The products converge locally uniformly off 𝒫, the residues converge, Σν_p ≤ 1, and |1/(z−p)| ≤ 2/|p| for |p| ≥ 2|z|, so the partial fractions converge. The last inequality passes to the limit. At z = iρ all |z/(z−p)| ≤ 1; so P(iρ) → 1−Σν_p. ∎

**The functions G_λ.** Let λ ∈ J_k, 0 ≤ k < K. Let x_1 < x_2 < … be the numbers μ−λ, μ ∈ Λ, μ > λ. Let u_1 < u_2 < … be the numbers λ−μ, μ ∈ Λ, μ < λ, followed by the *free points* e_n+½, n ≥ n_0, where n_0 = min{n ≥ 1: e_n ≥ λ−½}. For x ≥ e_1 let ⌊x⌋_e be the largest e_m ≤ x. Put p_r = ⌊x_r⌋_e, q_r = ⌊u_r⌋_e.

*Interlacing.* **Each cell [e_m,e_{m+1}) has length ≤ 1 and Λ is 1-separated; so a cell contains at most one x_r and at most one of the u_r that come from Λ.** These u_r are ≤ λ−1 < e_{n_0}, and a free point e_n+½ lies in the cell of e_n since l_n ≥ 7/8. Moreover x_1 ≥ 1 ≥ e_1, and u_1 ≥ 1 or u_1 = e_1+½. Hence the hypotheses of Lemma 1 hold. (Convergence: 1/e_n−1/(e_n+½) ≤ 1/(2e_n²).) Let P, 𝒫, ν_p be as in Lemma 1.

**(2.1)** *Σ_{|p|≥ρ}ν_p ≤ C(λ/ρ)^{1/2} for ρ > 0, and Σ_pν_p = 1.*
*Proof.* Let ψ_ρ(u) = 2ρ²/(u(u²+ρ²)) = −(d/du)log(1+ρ²/u²), a decreasing function of u > 0. In |P(iρ)|² (see the proof of Lemma 1) all factors are ≤ 1; the free points alone give exp(−Σ_{n≥n_0}∫_{e_n}^{e_n+1/2}ψ_ρ) ≤ exp(−½∫_{e_{n_0}}^∞ψ_ρ) = (1+ρ²/e_{n_0}²)^{−1/2}, because ∫_{e_n}^{e_n+1/2}ψ_ρ ≥ ½∫_{e_n}^{e_n+1}ψ_ρ ≥ ½∫_{e_n}^{e_{n+1}}ψ_ρ. As e_{n_0} ≤ λ+½ ≤ 3λ/2, we get |P(iρ)| ≤ (3λ/(2ρ))^{1/2}; now use Lemma 1. ∎

Define **G_λ(t) = c_0^{−1}e(−λt)[Ξ_0(t)−Σ_{p∈𝒫}ν_pΞ_p(t)]**; the series converges in L¹(ℝ), by (1.8), (1.1) and (2.1). By (1.7) and Lemma 1
 ∫_ℝG_λ(t)e(ξt)dt = S_0(ξ−λ)P(ξ−λ)/(πc_0(ξ−λ)).
This is 1 for ξ = λ. For μ ∈ Λ∖{λ} it is 0: let μ−λ = x_r (or −u_r). If x_r ≠ p_r, then P(x_r) = 0; if x_r = p_r, then this factor of P is 1, P is finite at x_r and S_0(x_r) = 0. With (1.8) for |t| > ½ (for k < k_1 with error 0)
 **(2.2)** |∫_IG_λ(t)e(μt)dt−δ_{λμ}| ≤ Cε_* for all μ ∈ Λ.
For −½ < t ≤ ¼ and v = ½+t ∈ (0,¾], by (1.7) and (1.4), up to an error of modulus ≤ Cε_*,
 **(2.3)** c_0e(λt)G_λ(t) = ω(v)−Σ_pν_pe(−pv)β_p(v).
The transform of e(λt)G_λ(t) is real on ℝ; therefore G_λ(−t) = conj G_λ(t) for all t.

Let **ν^λ = Σ_{p∈𝒫}ν_pδ_{λ+p}**, a positive measure of mass 1.

## 3. The jumps

**Lemma 2.** Let 0 < p_1 ≤ x_1 < p_2 ≤ … be as in Lemma 1, M(z) = ∏(1−z/x_r)/(1−z/p_r), E = ∪[p_r,x_r], and σ_r = −(residue of M at p_r). For z = x+iy, y > 0:
 (a) M(z) ≠ 0, (log M)′(z) = ∫_Edu/(u−z)²;
 (b) |M(iy)| ≤ 1; |log|M(x+iy)|−log|M(x′+iy)|| ≤ |x−x′|/y; and for 0 < y_1 < y_2, with w = u−x,
 log|M(x+iy_1)|−log|M(x+iy_2)| = ∫_{y_1}^{y_2}∫_E 2wy/(w²+y²)² du dy;
 (c) σ_r ≥ 0, and Σ_{p_r∈J}σ_r ≤ 2|J|·|M(x_0+i|J|)| for every interval J and x_0 ∈ J.
*Proof.* (a) 1/(z−x_r)−1/(z−p_r) = ∫_{p_r}^{x_r}du/(u−z)². (b) The first part as in Lemma 1. ∂_xlog|M| = Re(log M)′ = ∫_E(w²−y²)/(w²+y²)²du; the positive and the negative part of this kernel have the integral 1/y over ℝ, so the modulus is ≤ 1/y. ∂_ylog|M| = −Im(log M)′ = −∫_E2wy/(w²+y²)²du. (c) For finite products M(z) = M(∞)+Σσ_r/(p_r−z) with M(∞) > 0 and σ_r ≥ 0 (signs as in Lemma 1), so Im M(x_0+iy) = Σσ_ry/((p_r−x_0)²+y²) ≥ (2y)^{−1}Σ_{|p_r−x_0|≤y}σ_r; take y = |J|. For infinite products pass to the limit. ∎

We use Lemma 2 for P_+ (with p_r, x_r) and for z ↦ P_−(−z) (with q_r, u_r). By Lemma 1
 **(3.0)** ν_{p_r} = P_−(p_r)σ_r/p_r, ν_{−q_r} = P_+(−q_r)σ_r/q_r, and 0 < P_−(x) ≤ 1, 0 < P_+(−x) ≤ 1 for x > 0.
Let g_y(w) = 2wy/(w²+y²)². ∫_0^∞g_y = 1/y, max g_y ≤ 1/y², ∫_{|w|>a}|g_y| = 2y/(a²+y²).

**(3.1) (Free points.)** *Let J ⊂ ℝ be an interval, x ∈ ℝ, y ≥ 1, w = u−x, and let E_f be the union of the intervals [e_n,e_n+½], n ≥ n_0. Then |∫_{E_f∩J}g_y(w)du−½∫_{J∩[e_{n_0},∞)}g_y(w)du| ≤ C/y².*
*Proof.* On a cell [e_n,e_{n+1}) of length l_n ≤ 1 the difference of the two integrals is at most (oscillation of g_y on the cell)+½(1−l_n)max|g_y|, and the at most two cells that are cut by the ends of J give ≤ 2max|g_y|. The total variation of g_y is 4max|g_y|, and Σ(1−l_n) ≤ 1/8 (so this correction is ≤ (1/16)max|g_y|). ∎

**(3.2) (Low end.)** *ν^λ([−h,h]) ≤ C(h/λ)^{1/2} for h ≥ 1.*
*Proof.* Let h ≤ λ/4 (otherwise trivial). Only the p = −q_r with q_r ∈ J := [λ−h,λ+h] count; q_r ≥ λ/2. Let M(z) = P_−(−z), E = ∪[q_r,u_r]. By (3.0) and Lemma 2(c) ν^λ([−h,h]) ≤ (2/λ)Σ_{q_r∈J}σ_r ≤ (8h/λ)|M(λ+2ih)|. By Lemma 2(b) |M(iλ)| ≤ 1, |M(λ+iλ)| ≤ e, and
 log|M(λ+2ih)|−log|M(λ+iλ)| ≤ ∫_{2h}^λ∫_{E∩(λ,∞)}g_y(u−λ)du dy.
**On (λ,∞) the set E consists only of intervals of free points** (the other u_r are ≤ λ−1). By (3.1) the inner integral is ≤ 1/(2y)+C/y². So |M(λ+2ih)| ≤ C(λ/h)^{1/2}. ∎

**Lemma 3 (concentration).** Let k ≥ k_1, λ ∈ J_k, let R be an interval of length r ≥ 1 and D = dist(λ,R) ≥ max(64r,2C_2K). Then
 𝔼ν^λ(R) ≤ C·min(1,λ/D)^{1/2}/(θ_k(D)·log(D/r)).

*Proof.* **Case 1: R on the left of λ and D > 2λ.** Here J = λ−R ⊂ [D,D+r]; M(z) = P_−(−z), x_0 ∈ J. As in (2.1) |M(iD)| ≤ (e_{n_0}/D)^{1/2} ≤ C(λ/D)^{1/2}, and |M(x_0+iD)| ≤ e²|M(iD)|. For |u−x_0| ≤ D/2 we have u ≥ D/2 > λ, so only free points occur there; since g_y is odd, (3.1) gives ∫_{E,|w|≤D/2}g_y ≤ C/y². (The interval |w| ≤ D/2 may begin up to ½ below e_{n_0}; this piece costs at most max g_y ≤ 1/y².) The part |w| > D/2 gives ≤ 8y/D². So by Lemma 2(b) log|M(x_0+ir)|−log|M(x_0+iD)| ≤ ∫_r^D(C/y²+8y/D²)dy ≤ C, and by (3.0) and Lemma 2(c) ν^λ(R) ≤ D^{−1}·2r·C(λ/D)^{1/2}, for every ζ. This is enough.

**Case 2: R on the right of λ, or on the left and D ≤ 2λ.** Let J = R−λ, M = P_+, and let (p_r,x_r) be as in Section 2; or J = λ−R, M(z) = P_−(−z), and (p_r,x_r) stands for (q_r,u_r). So J ⊂ [D,D+r]. Let x_0 ∈ J, E = E_ζ = ∪[p_r,x_r], L = log(D/r).
 *(i)* By (3.0) and Lemma 2(c) ν^λ(R) ≤ C min(1,λ/D)^{1/2}·D^{−1}·2r|M(x_0+ir)|. (On the right the first factor is a bound for P_−(p_r), p_r ≥ D: as in (2.1), with x/(u(u+x)) = −(d/du)log(1+x/u) in place of ψ_ρ, the free points give P_−(x) ≤ (1+x/e_{n_0})^{−1/2} for x > 0.) By Lemma 2(b) |M(x_0+iD)| ≤ e^{x_0/D} ≤ e², and
 log|M(x_0+ir)|−log|M(x_0+iD)| ≤ ∫_{E∩(x_0,∞)}W(u)du, W(u) = ∫_r^Dg_y(w)dy = w/(w²+r²)−w/(w²+D²) = w(D²−r²)/((w²+r²)(w²+D²)), w = u−x_0 > 0.
 ∫_{x_0}^∞W = L. Let **F_ζ = (x_0,∞)∖E_ζ, Ψ_ζ = ∫_{F_ζ}W.** Then
 **(3.3)** ν^λ(R) ≤ C min(1,λ/D)^{1/2}e^{−Ψ_ζ}.
 W ≤ 1/w; and W ≥ 1/(7w) for r ≤ w ≤ D+1 (w²+r² ≤ 2w², w²+D² ≤ 3D²). ∫_{r≤w≤D}W ≥ L−log 2.
 *(ii)* **Claim.** *There are absolute C, c such that ζ < ζ′, Ψ_ζ ≤ τ, Ψ_{ζ′} ≤ τ, L ≥ C and τ ≤ cL imply ζ′−ζ ≤ Cτ/(θ_k(D)L).*
 Let x = x_r be one of the points that come from Λ, with w_r = x−x_0 ∈ [r,D]; x does not depend on ζ. Let e_m, e_m′ be the lattices for ζ, ζ′. Let e_{m+1} be the first point > x of the lattice for ζ, and φ = e_{m+1}−x ∈ (0,1]. Then (x,x+φ) ⊂ F_ζ, because the next interval of E_ζ begins at a lattice point ≥ e_{m+1}. Let d = e_{m+1}−e′_{m+1}. As e_{m+1} ∈ [D+1,3D] and e′_{m+1} ≥ D ≥ C_2K, (1.6) gives c(ζ′−ζ)θ_k(D) ≤ d ≤ 1/8.
 If φ > d, then F_ζ contains (x,x+d). **If φ ≤ d, then e′_{m+1} = x+φ−d ≤ x, and e′_{m+2} ≥ e′_{m+1}+7/8 ≥ x+¾;** so the first point > x of the lattice for ζ′ is e′_{m+2}, and (x,x+¾) ⊂ F_{ζ′}.
 In both cases x contributes at least cd/w_r to Ψ_ζ+Ψ_{ζ′}, and the intervals (x_r,x_r+¾) are disjoint. So
 2τ ≥ c(ζ′−ζ)θ_k(D)𝒮, where 𝒮 is the sum of 1/w_r over all points x_r that come from Λ and have w_r ∈ [r,D].
 On the other hand L−log 2 ≤ ∫_{E_ζ,r≤w≤D}W+Ψ_ζ. The interval of E_ζ that belongs to a point x_r of Λ lies in [x_r−1,x_r]; these intervals contribute ≤ C𝒮+C. If free points occur (R on the left), F_ζ contains (e_n+½,e_{n+1}), of length ≥ 3/8, in each of their cells, and W varies on a cell with w ≥ r at most by a constant factor; so their intervals contribute ≤ CΨ_ζ+C. Hence L ≤ C𝒮+CΨ_ζ+C, and 𝒮 ≥ cL if L ≥ C, τ ≤ cL. This proves the claim.
 *(iii)* By the claim |{ζ ∈ [0,1/8]: Ψ_ζ < τ}| ≤ Cτ/(θ_k(D)L) for τ ≤ cL, L ≥ C. So
 𝔼e^{−Ψ} = 8∫_0^∞e^{−τ}|{ζ: Ψ_ζ < τ}|dτ ≤ C/(θ_k(D)L)+e^{−cL} ≤ C/(θ_k(D)L),
 and the lemma follows from (3.3). If L ≤ C, it follows from (2.1), since θ_k ≤ 1. ∎

## 4. Local form and size of G_λ

**(4.1) Size.** Let λ ∈ J_k. |G_λ(t)| ≤ C if dist(t,{±½}) ≥ 2^{−k}, t ∈ I. For 0 < v ≤ 2^{−k}: |G_λ(±(½−v))| ≤ C(2^kv)^{1/4}+Cε_*.
*Proof.* By symmetry let t = −½+v; we use (2.3), (1.8) and Σν_pb(|p|) ≤ CΣ_{i≥0}2^{−i/2}2^{i/4} ≤ C (by (2.1) for ρ = 2^{k+i}, and (1.1)). If 2^{−k} ≤ v ≤ ½, then b(1/v) ≤ C, and |G_λ| ≤ C(b(1/v)+Σν_pb(max(1/v,|p|))) ≤ C. If v < 2^{−k}, use Σν_p = 1: the right side of (2.3) is Σν_p[ω(v)−e(−pv)β_p(v)]. For |p|v ≤ 1 the bracket is (1−e(−pv))ω(v)−e(−pv)∫_0^vκ(s)(1−e(ps))ds, of modulus ≤ C|p|v b(1/v) by (1.3); for |p|v > 1 it is ≤ Cb(|p|). By (2.1) Σ_{|p|≤1/v}ν_p|p|v ≤ v∫_0^{1/v}Σ_{|p|≥ρ}ν_pdρ ≤ C(λv)^{1/2}, and Σ_{|p|>1/v}ν_pb(|p|) ≤ CΣ_{i≥0}(2^{−i}λv)^{1/2}(2^i/(2^kv))^{1/4}. With b(1/v) ≤ C(2^kv)^{−1/4} both parts are ≤ C(2^kv)^{1/4}. ∎

**(4.2) Local form.** Let 0 < ℓ ≤ ½, and let 𝒱_ℓ be {t: ℓ/100 ≤ ½+t ≤ 100ℓ, t ≤ ¼} or its image under t ↦ −t. On 𝒱_ℓ, up to an error ≤ Cε_*,
 G_λ(t) = c_λ(t)e(−λt)+Σ_{p∈𝒫,|p|ℓ>1}ν_pc_{λ,p}(t)e(−(λ+p)t), |c_λ^{(i)}| ≤ Cℓ^{−i}b(1/ℓ), |c_{λ,p}^{(i)}| ≤ Cℓ^{−i}b(|p|), 0 ≤ i ≤ 3.
*Proof.* Consider the first set and (2.3); the second one follows by complex conjugation. Let v = ½+t. By (1.3) ω(v) is a contribution to c_λ. *Let |p|ℓ ≤ 1.* As β_p′(v) = −κ(v)e(pv), (1.8) and (1.3) show that e(−pv)β_p(v) has derivatives ≤ Cℓ^{−i}b(1/ℓ): a contribution to c_λ (Σν_p ≤ 1). *Let |p|ℓ > 1.* Fix v_* in the range of v. Then β_p(v) = β_p(v_*)−∫_{v_*}^vκ(s)e(ps)ds, and six integrations by parts give
 ∫_{v_*}^vκ(s)e(ps)ds = [Σ_{i=0}^5(−1)^iκ^{(i)}(s)e(ps)/(2πip)^{i+1}]_{s=v_*}^{s=v}+ϱ(v), ϱ(v) = (2πip)^{−6}∫_{v_*}^vκ^{(6)}(s)e(ps)ds.
Multiply by e(−pv). The boundary term at v becomes Σ±κ^{(i)}(v)/(2πip)^{i+1}: **no oscillation**, with derivatives ≤ Cℓ^{−i}b(1/ℓ): a contribution to c_λ. The constants β_p(v_*) and the boundary term at v_* are ≤ Cb(|p|): contributions to c_{λ,p}. Finally |ϱ^{(i)}| ≤ Cℓ^{−i}(|p|ℓ)^{i−6}b(1/ℓ) for i ≤ 3: a contribution to c_{λ,p}. ∎

## 5. The blocks

Let |ε_λ| = 1, ε_λa_λ = |a_λ|, and
 **F_k = Σ_{λ∈J_k}(ε_λ/λ)𝔼G_λ (0 ≤ k < K), F = ΣF_k, Γ_k = Σ_{λ∈J_k}λ^{−1}(δ_λ+𝔼Σ_{p∈𝒫}ν_pb(|p|)δ_{λ+p}), 𝔪_k(r) = sup{Γ_k(R): R an interval, |R| = r}.**

**(5.1)** Let A_0 = {|x| < 1}, A_j = {2^{j−1} ≤ |x| < 2^j}. Then Γ_k(ℝ) ≤ C and Γ_k(A_j) ≤ C2^{−|j−k|/4}. [For j = k+1, k+2 the second bound follows from the first one.]
*Proof.* Σν_pb(|p|) ≤ C and #J_k ≤ 2^k give the first bound. Let j ≥ k+3. If λ+p ∈ A_j, then |p| ≥ 2^{j−2}, and by (2.1), (1.1) the mass is ≤ CΣ_{i≥j−2}2^{(k−i)/2}2^{(i−k)/4} ≤ C2^{−(j−k)/4}. Let j ≤ k. Then λ ∉ A_j, |p| ≤ 2^{k+2} and b(|p|) ≤ C; use (3.2) with h = 2^j. ∎

**(5.2)** 𝔪_k(r) ≤ C/(1+log(2^k/r)) for k ≥ k_1 and 1 ≤ r < 2^k.
*Proof.* Let U = 2^k, Y = 1+log(U/r) ≤ K+1, |R| = r. We may assume Y ≥ C. At most 2U/Y+r+1 of the λ ∈ J_k have dist(λ,R) < U/Y; they contribute ≤ (C/U)(U/Y+r+1) ≤ C/Y. For all other λ ∈ J_k let D = dist(λ,R). Then D ≥ U/Y ≥ 64r and D ≥ C_1K²/(K+1) ≥ 2C_2K (as C_1 ≥ 4C_2), so Lemma 3 applies. For 0 ≤ i ≤ 1+log_2Y at most C2^{−i}U of these λ have D ∈ (2^{−i−1}U,2^{−i}U]; then log(D/r) ≥ Y−1−log(2^{i+1}) ≥ Y/2, θ_k(D)^{−1} ≤ C(1+i)³, and b(|p|) ≤ C if λ+p ∈ R; together they contribute ≤ C2^{−i}(1+i)³/Y. If D > U, then θ_k(D) = 1, λ/D ≤ 2U/D, b(|p|) ≤ C(D/U)^{1/4} for λ+p ∈ R, so λ contributes ≤ (C/U)/Y. The sum is ≤ C/Y. ∎

**(5.3)** 𝔄 := sup_{r≥1}Σ_{0≤k<K, 2^k>r}𝔪_k(r) ≤ Ck_1+CΣ_{j=1}^K1/j ≤ C_3(1+log K), where C_3 depends on C_1 only (k_1 ≤ 2log_2K+log_2C_1+1). Let **𝒴 = (1+log K)^{1/2}.**

**(5.4) Almost orthogonality.** For r ≥ 1 and R_i = [ir,(i+1)r), i ∈ ℤ: Σ_i(Σ_{k: 2^k>r}Γ_k(R_i))² ≤ C(1+𝔄).
*Proof.* By Minkowski's inequality in ℓ²(ℤ) the square root of the left side is ≤ Σ_{l∈ℤ}T_l, T_l² = Σ_i(Σ_{k: 2^k>r, k+l≥0}Γ_k(R_i∩A_{k+l}))². Fix l.
 *The k with 2^{k+l} ≤ r < 2^k:* then l < 0, there are at most |l| such k, A_{k+l} ⊂ (−r,r) ⊂ R_{−1}∪R_0, and Γ_k(A_{k+l}) ≤ C2^{−|l|/4}. Their part of T_l is ≤ C|l|2^{−|l|/4}.
 *The k with 2^{k+l} > r:* every R_i meets at most 4 of the sets A_j with 2^j > r (|x| varies on R_i by a factor ≤ 2 for i ≥ 1 and i ≤ −2, and |x| ≤ r on R_{−1}∪R_0). By Cauchy–Schwarz their part of T_l² is ≤ 4Σ_kΣ_iΓ_k(R_i∩A_{k+l})² ≤ 4Σ_k𝔪_k(r)Γ_k(A_{k+l}) ≤ C2^{−|l|/4}𝔄.
 Sum over l. ∎

**Lemma 4.** Let Q be an interval, |Q| = 1/r, 2Q the interval with the same centre t_0 and length 2/r. Let μ ≥ 0 be a finite measure on a set Θ, X_θ ∈ ℝ, w_θ ≥ 0, c_θ ∈ C²(2Q), |c_θ^{(i)}| ≤ r^iw_θ on 2Q for i ≤ 2. Then |Q|^{−1}∫_Q|∫_Θc_θ(t)e(−X_θt)dμ(θ)|²dt ≤ CΣ_{i∈ℤ}(∫_{X_θ∈R_i}w_θdμ)².
*Proof.* Let η ∈ C_c^∞((−1,1)), η = 1 on [−½,½]. Expand η(r(t−t_0))c_θ(t) on 2Q in a Fourier series Σ_nc_{θ,n}e(nrt/2); |c_{θ,n}| ≤ C(1+n²)^{−1}w_θ. Let Φ_n(t) = ∫c_{θ,n}e(−(X_θ−nr/2)t)dμ. The function ψ(t) = 4(sin y/y)², y = πr(t−t_0)/2, is ≥ 1 on Q, |ψ̂| ≤ 8/r, and ψ̂ = 0 outside [−r,r]. So
 ∫ψ|Φ_n|² = ∫∫c_{θ,n}conj(c_{θ′,n})ψ̂(X_θ−X_θ′)dμdμ ≤ (C/r)(1+n²)^{−2}∫∫_{|X_θ−X_θ′|≤r}w_θw_θ′dμdμ ≤ (C/r)(1+n²)^{−2}·3Σ_i(∫_{X_θ∈R_i}w_θdμ)².
 Now use Minkowski's inequality for the sum over n. ∎

**(5.5)** *Let 0 < ℓ ≤ 1/32, |Q| = 1/r ≤ ℓ/32, 2Q ⊂ 𝒱_ℓ. Then the oscillation of Σ_{k: 2^k≤r}F_k on Q is ≤ C(1+Kε_*), and |Q|^{−1}∫_Q|Σ_{k∈𝒦}F_k|² ≤ C(1+𝔄+K²ε_*²) for every set 𝒦 of integers k < K with 2^k > r.*
*Proof.* Let 2^k ≥ 1/ℓ; so b(1/ℓ) ≤ C. By (4.2) F_k(t) = ∫c_θ(t)e(−X_θt)dμ_k(θ)+O(ε_*), where θ runs through the triples (λ,ζ,p), |p|ℓ > 1, with X_θ = λ+p, w_θ = Cb(|p|), dμ_k = λ^{−1}ν_p·8dζ, and through the pairs (λ,ζ) with X_θ = λ, w_θ = C, dμ_k = λ^{−1}·8dζ. So |c_θ^{(i)}| ≤ ℓ^{−i}w_θ for i ≤ 3, and the image of w_θdμ_k under θ ↦ X_θ is ≤ CΓ_k. Since ℓ^{−1} ≤ r, Lemma 4 and (5.4) give the second statement. For 1/ℓ ≤ 2^k ≤ r: |F_k(t)−F_k(t′)| ≤ C∫(min(1,|X|/r)+1/(ℓr))dΓ_k(X)+Cε_* ≤ C(2^k/r)^{1/4}+C/(ℓr)+Cε_* on Q, by (5.1); there are at most log_2(ℓr)+1 of these k. For 2^k < 1/ℓ: |F_k| ≤ C(2^kℓ)^{1/4}+Cε_* on 𝒱_ℓ by (4.1). Sum over k. ∎

## 6. Proof of Theorem A

**Step 1.** By (2.2) |∫_IF(t)e(λt)dt−ε_λ/λ| ≤ CKε_* for λ ∈ Λ (as Σ_{J_k}1/λ ≤ 1). So |∫_IFf−S| ≤ C_4Kε_*Σ|a_λ| ≤ C_4Kε_*2^KS with an absolute C_4. **Now fix C_2 ≥ 40 such that C_4K2^Ke^{−C_2K/4} ≤ ¼ for all K ≥ 2, and C_1 = 4C_2.** Then Kε_* ≤ C, C_3 is an absolute constant, 1+𝔄 ≤ C𝒴², and
 **(6.1)** ¾S ≤ |∫_IFf dt|.

**Step 2 (Whitney intervals).** Let ϑ ∈ C^∞(ℝ), ϑ = 0 on (−∞,1], ϑ = 1 on [2,∞), non-decreasing, and s(t) = dist(t,{±½}). On (−½,½) 1 = ϑ(2^6s)+Σ_{j≥6}[ϑ(2^{j+1}s)−ϑ(2^js)]. The j-th term lives on 2^{−j−1} ≤ s ≤ 2^{1−j}; each of its two halves is a function φ_Q with ℓ_Q = 2^{−j}. The first term lives on s ≥ 2^{−6}; write it as a sum of C functions φ_Q with support of length ≤ 2^{−5}, ℓ_Q = 2^{−5}. (Near t = 0, where s is not smooth, ϑ(2^6s) = 1.) So **Σ_Qφ_Q = 1 on (−½,½)**, 0 ≤ φ_Q ≤ 1, φ_Q(t) = φ^{(Q)}((t−t_Q)/ℓ_Q) with φ^{(Q)} from a bounded subset of C_c^∞((−1,1)); at most C of the Q belong to each ℓ ∈ {2^{−5},2^{−6},…}; on supp φ_Q s(t) ≥ ℓ_Q/2, and s(t) ≤ 2ℓ_Q if ℓ_Q < 2^{−5}. Let χ_Q ∈ C_c^∞((−½,½)), 0 ≤ χ_Q ≤ 1, χ_Q = 1 on supp φ_Q, supported in the ℓ_Q/16-neighbourhood of supp φ_Q, |χ_Q^{(i)}| ≤ C_iℓ_Q^{−i}. The ℓ_Q/16-neighbourhood of supp χ_Q is contained in one of the two sets 𝒱_{ℓ_Q}.

Let H ≥ 64 be a power of 2, and m ∈ C_c^∞((−½,½)) even, 0 ≤ m ≤ 1, m = 1 on [−¼,¼]. **Fix Q, ℓ = ℓ_Q.** Let 𝓛 be the convolution operator with (𝓛h)^(ξ) = m(ξℓ/H)ĥ(ξ). Its kernel is even, with L¹ norm ≤ C independent of H/ℓ. Let
 F_> = Σ_{k: 2^k>H/ℓ}F_k, F_< = F−F_>, F̃ = χ_QF_> (0 outside I), g_Q = fφ_Q, h_Q = g_Q−𝓛g_Q.
As the kernel of 𝓛 is even and χ_Q = 1 on supp φ_Q,
 **(6.2)** ∫_IFfφ_Q = ∫F_<fφ_Q+∫(𝓛F̃)fφ_Q+∫F̃h_Q.

**Step 3: |F_<| ≤ C(1+log H) on supp φ_Q.** Let ℓ < 2^{−5}. For 2^k ≤ 1/(2ℓ) we have s(t) ≤ 2ℓ ≤ 2^{−k}, and (4.1) gives |F_k| ≤ C(2^kℓ)^{1/4}+Cε_*, summable. The other k with 2^k ≤ H/ℓ are at most log_2H+2, with |F_k| ≤ C. For ℓ = 2^{−5} there are at most log_2H+6 values of k.

**Step 4: |𝓛F̃| ≤ C.** If 2^k > H/ℓ, then 2^k > 1/ℓ and F_k = ∫c_θ(t)e(−X_θt)dμ_k(θ)+O(ε_*) on supp χ_Q, as in (5.5). Let e_θ = χ_Qc_θ; so |ê_θ(ξ)| ≤ Cℓ(1+ℓ|ξ|)^{−3}w_θ. The transform of e_θ(t)e(−X_θt) is ê_θ(ξ+X_θ). *If |X_θ| ≤ H/ℓ*, then |𝓛(e_θe(−X_θ·))| ≤ Cw_θ. *If |X_θ| > H/ℓ*, then |ξ+X_θ| ≥ |X_θ|/2 for |ξ| ≤ H/(2ℓ), so |𝓛(e_θe(−X_θ·))| ≤ ∫_{|ξ|≤H/2ℓ}|ê_θ(ξ+X_θ)|dξ ≤ CH(ℓ|X_θ|)^{−3}w_θ. By (5.1), for i ≥ 0, Σ_{k: 2^k>H/ℓ}Γ_k({|X| ≤ 2^iH/ℓ}) ≤ C(1+i) (at most i+1 values of k with 2^k ≤ 2^iH/ℓ; the others form a geometric series). Therefore |𝓛F̃| ≤ C+CΣ_{i≥0}H(2^iH)^{−3}(2+i)+CKε_* ≤ C.

**Step 5: ‖F̃‖_{BMO(ℝ)} ≤ C𝒴.** Let Q′ be an interval, |Q′| = 1/r. *Let r ≥ 64/ℓ.* We may assume that Q′ meets supp χ_Q; then 2Q′ ⊂ 𝒱_ℓ. By (5.5) the mean of |Σ_{2^k>max(r,H/ℓ)}F_k|² over Q′ is ≤ C𝒴². For the k with H/ℓ < 2^k ≤ r the oscillation of χ_QF_k is at most that of F_k plus C(ℓr)^{−1}sup|F_k|; by the proof of (5.5) and as there are at most log_2(ℓr) such k, the sum is ≤ C. So the mean oscillation of F̃ on Q′ is ≤ C𝒴. *Let r < 64/ℓ.* supp χ_Q is covered by C intervals Q″ of length ℓ/64 with 2Q″ ⊂ 𝒱_ℓ; since all k in F_> satisfy 2^k > H/ℓ ≥ 64/ℓ, (5.5) gives ∫_{Q″}|F_>|² ≤ Cℓ𝒴². So |Q′|^{−1}∫_{Q′}|F̃|² ≤ C𝒴².

**Step 6: ‖h_Q‖_{H¹(ℝ)} ≤ C∫|f|φ_Q+Cℓ_QΣ_{λ∈Λ}|a_λ|(H+λℓ_Q)^{−2}.** Here ‖h‖_{H¹} = ‖h‖_1+‖𝓗h‖_1, 𝓗 = Hilbert transform (symbol −i sgn ξ). g_Q ∈ C_c^∞(ℝ), h_Q is a Schwartz function, ‖h_Q‖_1 ≤ C‖g_Q‖_1, and ĥ_Q(ξ) = (1−m(ξℓ/H))ĝ_Q(ξ) vanishes for |ξ| ≤ H/(4ℓ). Let h_− be the function with ĥ_− = 1_{ξ<0}ĥ_Q; so 𝓗h_Q = −i(h_Q−2h_−), and it is enough to estimate ‖h_−‖_1. The function χ(u) = 1_{u<0}(1−m(u)) is C^∞ with bounded derivatives, and χ(u) = 0 for u > −¼. As ĝ_Q(ξ) = Σ_λa_λφ̂_Q(ξ−λ), h_− = Σa_λh_λ with ĥ_λ(ξ) = χ(ξℓ/H)φ̂_Q(ξ−λ), and φ̂_Q(ξ) = ℓe(−ξt_Q)(φ^{(Q)})^(ℓξ). With ξ = u/ℓ
 |h_λ(t)| = |Φ((t−t_Q)/ℓ)|, Φ̂(u) = χ(u/H)(φ^{(Q)})^(u−λℓ), so ‖h_λ‖_1 = ℓ‖Φ‖_1 ≤ Cℓ(‖Φ̂‖_2+‖Φ̂′‖_2).
 Φ̂ lives on u ≤ −H/4. **As λ > 0, |u−λℓ| ≥ H/4+λℓ there**, and (φ^{(Q)})^ and its derivative are ≤ C(1+|·|)^{−3}. So ‖h_λ‖_1 ≤ Cℓ(H+λℓ)^{−2}.

**Step 7.** F̃ is bounded and h_Q ∈ H¹(ℝ); by Fefferman's inequality |∫F̃h_Q| ≤ C‖F̃‖_{BMO}‖h_Q‖_{H¹}. Moreover, for λ ≥ 1,
 Σ_Qℓ_Q(H+λℓ_Q)^{−2} ≤ CΣ_{j≥5}2^{−j}(H+λ2^{−j})^{−2} ≤ CΣ_{2^j≤λ/H}2^jλ^{−2}+CΣ_{2^j>λ/H,j≥5}2^{−j}H^{−2} ≤ C/(Hλ).
 F is bounded on I, so ∫_IFf = Σ_Q∫Ffφ_Q. By (6.1), (6.2) and Steps 3–6
 ¾S ≤ C(1+log H+𝒴)∫_I|f|+C_5(𝒴/H)S with an absolute C_5.
 **Choose H = a power of 2 with 4C_5𝒴+64 ≤ H ≤ 8C_5𝒴+128.** Then S ≤ C𝒴∫_I|f|. ∎ (Theorem A)

## 7. Proof of Theorem B

**Lemma 5 (Mordell; Ingham).** Let Λ be finite and 1-separated, λ ∈ Λ. There is T ∈ L^∞(I), |T| ≤ 2, with ∫_IT(t)e(μt)dt = δ_{λμ} for μ ∈ Λ. Hence |a_λ| ≤ 2∫_I|Σ_μa_μe(μt)|dt.
*Proof.* As in Section 2 with the lattice ℤ (B = 1), without free points: x_r, u_r are the distances to the points of Λ on the right and on the left, p_r = ⌊x_r⌋, q_r = ⌊u_r⌋. T(t) = e(−λt)[1−Σν_pe(−p(½+t))], Σν_p ≤ 1. ∎

Let 0 < δ ≤ 1, λ_1 = 1, 𝒜 = ∫_{|t|<(1+δ)/2}|f|, and let K be the integer with 2^{K−1} < 64/δ² ≤ 2^K. So δ ≥ 8·2^{−K/2}, K ≥ 6, and 1+log K ≤ C log log(16/δ).

**Low frequencies: Σ_{λ≤2^K}|a_λ|/λ ≤ C(1+log K)^{1/2}𝒜.** Let ψ be a Schwartz function with ψ̂ = 1 on [−1,1], ψ̂ = 0 outside [−2,2], ψ_K(u) = 2^Kψ(2^Ku), and f_1(t) = ∫f(t−u)ψ_K(u)du = Σa_λψ̂(2^{−K}λ)e(λt). Let ϱ ∈ C_c^∞((−½,½)), ϱ = 1 on [−¼,¼], ψ_K = ψ′+ψ″, ψ′(u) = ψ_K(u)ϱ(u/δ). For t ∈ I and |u| < δ/2 we have |t−u| < (1+δ)/2; so ∫_I|f∗ψ′| ≤ ‖ψ‖_1𝒜. ψ″ lives on |u| ≥ δ/4, and ‖(ψ″)^{(i)}‖_1 ≤ C2^{iK}(2^Kδ)^{−2} for i ≤ 2; so |(ψ″)^(ξ)| ≤ C(2^Kδ)^{−2}(1+2^{−K}|ξ|)^{−2}. With |a_λ| ≤ 2𝒜 (Lemma 5) |f∗ψ″(t)| ≤ Σ|a_λ||(ψ″)^(λ)| ≤ C𝒜2^K(2^Kδ)^{−2} ≤ C𝒜, since 2^Kδ ≥ 8·2^{K/2}. So ∫_I|f_1| ≤ C𝒜. The frequencies of f_1 lie in [1,2^{K+1}), and its coefficients are a_λ for λ ≤ 2^K. Apply Theorem A to f_1.

**High frequencies.** Put t = (1+δ)τ: g(τ) = f((1+δ)τ) has ∫_I|g| ≤ 𝒜. After multiplication by a character its frequencies are μ = 1+(1+δ)(λ−1), λ ∈ Λ; they are (1+δ)-separated, λ ≤ μ ≤ 2λ. Write a_μ for a_λ, Λ* for the set of the μ, J_k* = Λ*∩[2^k,2^{k+1}). We show
 **(7.1)** S_h := Σ_{μ≥2^K}|a_μ|/μ ≤ C(1+log H)𝒜+(C_6/H)Σ_μ|a_μ|/μ for every power of 2 H ≥ 64, C_6 absolute.
 As Σ_{λ>2^K}|a_λ|/λ ≤ 2S_h and Σ_μ|a_μ|/μ ≤ S, this and the low frequencies give S ≤ C(1+log K)^{1/2}𝒜+C(1+log H)𝒜+(2C_6/H)S. **With a fixed H ≥ 4C_6 Theorem B follows.**

*The functions.* Let I′ = {|t| ≤ ½−δ/4}, |I′| = 1−δ/2. (1+δ)(1−δ/2) ≥ 1, so the numbers |I′|μ are 1-separated. By Lemma 5 (scaled) there are T⁰_μ on I′ with |T⁰_μ| ≤ 2/|I′| ≤ 4 and ∫_{I′}T⁰_μ(t)e(μ′t)dt = δ_{μμ′}. Let γ ∈ C_c^∞((−δ/8,δ/8)), γ ≥ 0, ∫γ = 1, ∫|γ^{(i)}| ≤ C_iδ^{−i}, and
 T_μ(t) = e(−μt)τ_μ(t), τ_μ(t) = ∫_{I′}T⁰_μ(w)e(μw)γ(t−w)dw.
 Then T_μ = 0 for |t| > ½−δ/8, |τ_μ| ≤ 4, **|τ_μ^{(i)}| ≤ C_iδ^{−i}**, and ∫T_μ(t)e(μ′t)dt = ∫T⁰_μ(w)e(μ′w)dw·∫γ(u)e((μ′−μ)u)du = δ_{μμ′}. Let |ε_μ| = 1, ε_μa_μ = |a_μ|, F_k = Σ_{μ∈J_k*}(ε_μ/μ)T_μ for k ≥ K, F = Σ_{k≥K}F_k. So **∫_IFg = S_h**, |F_k| ≤ 4, |F_k′| ≤ Σ_{J_k*}μ^{−1}(8πμ+C/δ) ≤ C2^k.

*Local estimate:* for every interval Q, |Q| = 1/r, |Q|^{−1}∫_Q|Σ_{k≥K,2^k>r}F_k|² ≤ C. If r ≥ 1/δ, Lemma 4 applies to the sum over the frequencies μ (counting measure, X = μ, symbol (ε_μ/μ)τ_μ, w = C/μ; |τ_μ^{(i)}| ≤ C_ir^i), and gives ≤ CΣ_{i≥1}((r+1)/(ir))² ≤ C, because μ ≥ r. If r < 1/δ, cover Q by intervals of length δ and use the case r = 1/δ (all k ≥ K satisfy 2^k > 1/δ).

*Whitney intervals:* as in Section 6, with g, F, Λ* in place of f, F, Λ, and with the same φ_Q, χ_Q, 𝓛, F_>, F_<, F̃.
 Step 3: at a point of supp φ_Q where F_k ≠ 0 we have s(t) ≥ δ/8, so ℓ ≥ δ/16 or ℓ = 2^{−5}; in both cases 2^k ≤ H/ℓ and 2^k ≥ 64/δ² leave at most log_2H+1 values of k. So |F_<| ≤ C(1+log H).
 Step 4: F̃ ≠ 0 only if ℓ ≥ δ/40. Then |(χ_Qτ_μ)^{(3)}| ≤ Cδ^{−3}, |(χ_Qτ_μ)^(ξ)| ≤ Cℓ(δ|ξ|)^{−3}; for μ ≥ 2^k > H/ℓ and |ξ| ≤ H/(2ℓ) we have |ξ+μ| ≥ μ/2, so |𝓛(χ_QT_μ)| ≤ CH(δμ)^{−3} ≤ C2^k(δ2^k)^{−3} ≤ C2^{−k/2}, because H < 2^kℓ ≤ 2^k and δ2^k ≥ 8·2^{k−K/2} ≥ 8·2^{k/2}. Hence |𝓛F̃| ≤ CΣ_k2^{−k/2} ≤ C.
 Step 5: ‖F̃‖_{BMO} ≤ C. For |Q′| = 1/r, r ≥ 64/ℓ: the k with 2^k > max(r,H/ℓ) by the local estimate; the k with H/ℓ < 2^k ≤ r contribute oscillations ≤ C2^k/r+C/(ℓr), at most log_2(ℓr) of them. For r < 64/ℓ cover supp χ_Q by C intervals of length ℓ/64 and use the local estimate.
 Step 6 holds for g and Λ* without change (all μ > 0).
 Step 7: S_h = Σ_Q∫Fgφ_Q ≤ C(1+log H)∫_I|g|+C∫_I|g|+(C_6/H)Σ_μ|a_μ|/μ. This is (7.1). ∎ (Theorem B)

## 8. What is used, and the order of the constants

**Classical facts.** Cauchy's integral formula, the equations of Cauchy and Riemann, partial fractions; Plancherel's formula, Fourier series, the Fejér kernel; the inequalities of Minkowski and Cauchy–Schwarz; **Fefferman's inequality |∫Fh| ≤ C‖F‖_{BMO(ℝ)}‖h‖_{H¹(ℝ)}** for bounded F and h ∈ H¹(ℝ). Mordell's lemma (1957) and Ingham's inequality (1950) are proved (Lemmas 1, 5). Not used: the inequality of McGehee, Pigno and Smith, the Schwarz–Pick lemma, large sieve inequalities.

**Order of the constants.** (1) All constants C, c of Sections 1–5 except C_3; they do not depend on C_1, C_2 (these enter only through ε_*, k_1 and the condition D ≥ 2C_2K). (2) C_4 in Step 1 of Section 6. (3) C_2, then C_1 = 4C_2; now ε_*, k_1 are defined. (4) C_3 = C_3(C_1), and 1+𝔄 ≤ C𝒴². (5) C_5 in Step 7. (6) H = H(K) ≈ C_5𝒴. In Section 7: Theorem A first; then C_6, then a fixed H.

**Places for a check.** (1.5) and the paragraph *Interlacing*; (1.7); the claim in Lemma 3; the terms without oscillation in (4.2); (4.1) for v < 2^{−k}, where Σν_p = 1 is used; (5.2) with the threshold U/Y; Step 5 of Section 6.
