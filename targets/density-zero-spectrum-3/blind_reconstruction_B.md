Curated by Paata Ivanisvili

# Blind reconstruction B, level 1 — spectra of arbitrarily slow uniform growth (N161)

22 December 2026, Pacific time. Started 05:30; all proofs of Sections 1–5 were on file at 05:40; literature search from 05:47; final version 05:56.
Read: `blind_statements_B.md` (md5 `f58fde78bd4faad7eaded487dc4b4f88`) and the common rules. No other file of the target folder, of the earlier targets, of the paper or of the problem sheet was opened.

## Verdict

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1′, existence of F, S, R_0 for every ω → ∞ | **VALID**, complete elementary proof | Sections 1–3 |
| "Moreover": F real-valued, spec F ∩ (−X, X) = ∅ | **VALID** | Section 4 |
| Remark: ω cannot be bounded | **VALID** | Section 5 |

No extra hypothesis and no correction of the statement is needed. ω need not be monotone or measurable; only ω(R) → ∞ is used. The proof uses no imported theorem, except the theorem of Benedicks for the remark, and its proof is included. A slightly stronger statement with a sharp condition on R_0 is in Section 6.

## 0. Idea

Let H be a small smooth function that we want to replace by a function with a small support without changing the spectrum near the spectrum of H. If p is a 2π-periodic function of mean 1 that lives on a set of small density δ, then H(t)p(Nt) = H(t) + Σ_{m≠0} p̂(m)e^{imNt}H(t). So the change has its spectrum near the points mN, m ≠ 0. There it consists of translates of spec H. If H is an error term of an earlier step, then spec H is long, and long intervals in the spectrum are not allowed. Therefore H is first divided into pieces whose spectra are intervals of the fixed length 2π (and which are also localized in t). *Every piece gets its own frequency N.* Then the new spectrum consists of intervals of length 2π, and these can be placed as sparsely as we like, because the number of intervals that belong to a piece is known before its N is chosen. The new errors (tails in t, tails of the Fourier series of p) are again small smooth functions, and the procedure is repeated.

## 1. Atoms

Fix once and for all real functions

* η ∈ C_c^∞(−1, 1) with Σ_{j∈ℤ} η(ξ−j) = 1 for all ξ, and κ(t) = (1/2π)∫η(ξ)e^{iξt}dξ;
* ζ ∈ C_c^∞(−π, π) with ζ = 1 on [−1, 1], and u(t) = (1/2π)∫ζ(ξ)e^{iξt}dξ; so û = ζ;
* φ ∈ C_c^∞(−π, π), φ ≥ 0, ∫φ = 2π;
* χ ∈ C_c^∞(−1, 1), 0 ≤ χ ≤ 1, χ = 1 on [−1/2, 1/2].

κ and u are Schwartz functions. C, C_1, C_2, … are constants that depend only on these four functions.

For λ = (j, l) ∈ ℤ² let u_λ(t) = e^{ijt}u(t−l). Then û_λ(ξ) = e^{−il(ξ−j)}ζ(ξ−j), and this vanishes for |ξ−j| ≥ π.

For a family c = (c_λ)_{λ∈ℤ²} of complex numbers let [c] = Σ_λ|c_λ|^{1/4}. We use (Σ_i x_i)^{1/4} ≤ Σ_i x_i^{1/4} for finite or infinite sums of numbers x_i ≥ 0. If [c] ≤ 1, then |c_λ| ≤ 1 for all λ and

(1.1) Σ_λ|c_λ| ≤ Σ_λ|c_λ|^{1/2} ≤ [c].

If [c] < ∞, then Σ|c_λ| < ∞, and the series Σ_λ c_λu_λ converges absolutely in L¹(ℝ) and uniformly. For ε ≥ 0 let 𝒜(ε) be the set of all functions Σ_λ c_λu_λ with [c] ≤ ε. Then:

* (P1) If H_i ∈ 𝒜(ε_i) and Σε_i < ∞ (finitely or countably many i), then ΣH_i ∈ 𝒜(Σε_i).
* (P2) If H ∈ 𝒜(ε) and a ∈ ℂ, then aH ∈ 𝒜(|a|^{1/4}ε).
* (P3) If H ∈ 𝒜(ε) and n, k ∈ ℤ, then e^{int}H(t−k) belongs to 𝒜(ε).
* (P4) If P(θ) = Σ_{m∈ℤ}P̂(m)e^{imθ} with [P] := Σ_m|P̂(m)|^{1/4} < ∞, N ∈ ℤ and H ∈ 𝒜(ε), then P(Nt)H(t) belongs to 𝒜([P]ε).

(P1): add the coefficients; all double series converge absolutely in L¹. (P2) is clear. (P3): e^{int}u_{(j,l)}(t−k) = e^{−ijk}u_{(j+n, l+k)}(t). (P4) follows from (P1)–(P3), since mN ∈ ℤ.

**Lemma 1 (expansion).** Every Schwartz function H satisfies H = Σ_λ c_λ(H)u_λ with

(1.2) c_{(j,l)}(H) = ∫H(s)κ(l−s)e^{−ijs}ds,

and Σ_λ|c_λ(H)| < ∞.

*Proof.* The function g_j(ξ) = Ĥ(ξ)η(ξ−j) is smooth and vanishes for |ξ−j| ≥ 1. On the interval |ξ−j| ≤ π it is the sum of its Fourier series, g_j(ξ) = Σ_l d_{jl}e^{−ilξ} with d_{jl} = (1/2π)∫g_j(ξ)e^{ilξ}dξ. Hence g_j(ξ) = ζ(ξ−j)Σ_l d_{jl}e^{−ilξ} for *all* ξ: for |ξ−j| ≤ 1 because ζ(ξ−j) = 1, for 1 ≤ |ξ−j| ≤ π because the sum of the series is g_j(ξ) = 0, and for |ξ−j| ≥ π because both sides vanish. We insert the definition of Ĥ and get

d_{jl} = ∫H(s)(1/2π)∫η(ξ−j)e^{i(l−s)ξ}dξ ds = ∫H(s)κ(l−s)e^{ij(l−s)}ds = e^{ijl}c_{(j,l)}(H).

If we integrate by parts in (1.2), we see that c_{(j,l)}(H) decreases faster than every power of (1+|j|)(1+|l|). So Σ|c_λ(H)| < ∞. Since e^{−ilξ}ζ(ξ−j) = e^{−ijl}û_{(j,l)}(ξ), we have Ĥ = Σ_j g_j = Σ_{j,l}c_{(j,l)}(H)û_{(j,l)}, and this is the Fourier transform of Σ_λ c_λ(H)u_λ. ∎

**Lemma 2 (tails).** For T ≥ 1 let r_T(t) = (1−χ(t/T))u(t). Then r_T ∈ 𝒜(C_2T^{−2}).

*Proof.* We use Lemma 1. For 0 ≤ k ≤ 8 and T ≥ 1 we have |r_T^{(k)}(s)| ≤ C(1+|s|)^{−20}, r_T^{(k)}(s) = 0 for |s| < T/2, and |κ^{(k)}(s)| ≤ C(1+|s|)^{−20}. We integrate by parts 8 times in (1.2) if j ≠ 0 and not at all if j = 0. This gives

|c_{(j,l)}(r_T)| ≤ C(1+|j|)^{−8}∫_{|s|≥T/2}(1+|s|)^{−20}(1+|l−s|)^{−20}ds.

Now (1+|s|)(1+|l−s|) ≥ 1+|l|, and (1+|s|)^{−8} ≤ 2^8T^{−8} for |s| ≥ T/2. So |c_{(j,l)}(r_T)| ≤ C(1+|j|)^{−8}(1+|l|)^{−8}T^{−8}, and the sum of the fourth roots is at most C_2T^{−2}. ∎

**Lemma 3 (periodic functions).** For 0 < δ ≤ 1 let p_δ be the 2π-periodic function with p_δ(θ) = δ^{−1}φ(θ/δ) for |θ| ≤ π. Then p_δ ∈ C^∞, p_δ ≥ 0, p_δ ≤ Cδ^{−1}, p_δ(θ) = 0 if the distance of θ to 2πℤ is at least πδ, p̂_δ(0) = 1, and [p_δ] ≤ C_1δ^{−1}.

*Proof.* p̂_δ(m) = (1/2π)∫_{−π}^{π}δ^{−1}φ(θ/δ)e^{−imθ}dθ = (1/2π)φ̂(δm). So p̂_δ(0) = 1, |p̂_δ(m)| ≤ C(1+δ|m|)^{−8} and Σ_m|p̂_δ(m)|^{1/4} ≤ CΣ_m(1+δ|m|)^{−2} ≤ C(1+2/δ). The rest is clear. ∎

## 2. One step

**Proposition 4.** There is a constant B with the following property. Let 0 < ε ≤ 1 and H ∈ 𝒜(ε). There are n ≥ 0, integers j_1, …, j_n and positive integers D_1, …, D_n such that for *every* choice of positive integers N_1, …, N_n there are functions Q, G, H′ with

1. H + Q = G + H′;
2. Q ∈ L¹(ℝ), and Q̂ vanishes outside of the union of the intervals [j_i+mN_i−π, j_i+mN_i+π], 1 ≤ i ≤ n, 0 < |m| ≤ D_i;
3. G ∈ C_c^∞(ℝ), G vanishes off a set of measure at most Bε, |G| ≤ Bε, and ∫|G| ≤ Bε;
4. H′ ∈ 𝒜(ε/4).

*Proof.* Let H = Σ_λ c_λu_λ with [c] ≤ ε. We choose a finite set Λ ⊂ {λ : c_λ ≠ 0} with Σ_{λ∉Λ}|c_λ|^{1/4} ≤ ε/12. Let A = max(1, (12C_1C_2)^{1/2}). For λ = (j, l) ∈ Λ let

δ_λ = |c_λ|^{1/2} ∈ (0, 1], T_λ = A|c_λ|^{−1/4} ≥ 1, p_λ = p_{δ_λ},

let D_λ ≥ 1 be so large that Σ_{|m|>D_λ}|p̂_λ(m)|^{1/4} ≤ 1/12, and let q_λ(θ) = Σ_{|m|≤D_λ}p̂_λ(m)e^{imθ}. The numbers j and D_λ, λ ∈ Λ, are the numbers j_i and D_i of the proposition. For arbitrary positive integers N_λ we put

Q(t) = Σ_{λ∈Λ}c_λu_λ(t)(q_λ(N_λt) − 1),

G(t) = Σ_{λ∈Λ}c_λu_λ(t)χ((t−l)/T_λ)p_λ(N_λt),

H′(t) = Σ_{λ∉Λ}c_λu_λ(t) + Σ_{λ∈Λ}c_λu_λ(t)(1−χ((t−l)/T_λ))p_λ(N_λt) − Σ_{λ∈Λ}c_λu_λ(t)(p_λ−q_λ)(N_λt).

*1.* In G + H′ the terms with λ ∈ Λ add up to c_λu_λ(t)q_λ(N_λt). This is 1.

*2.* q_λ(θ) − 1 = Σ_{0<|m|≤D_λ}p̂_λ(m)e^{imθ}, because p̂_λ(0) = 1, and the Fourier transform of e^{imN_λt}u_λ(t) vanishes outside of [j+mN_λ−π, j+mN_λ+π].

*3.* The term of G with the index λ vanishes off the set S_λ of all t with |t−l| ≤ T_λ for which the distance of N_λt to 2πℤ is at most πδ_λ. The second condition describes intervals of length 2πδ_λ/N_λ with centres in (2π/N_λ)ℤ; at most T_λN_λ/π + 2 of them meet [l−T_λ, l+T_λ]. So |S_λ| ≤ 2T_λδ_λ + 4πδ_λ ≤ 15T_λδ_λ = 15A|c_λ|^{1/4}, and the sum over λ ∈ Λ is at most 15Aε. By (1.1) and p_λ ≤ C/δ_λ, |G| ≤ CΣ_λ|c_λ|δ_λ^{−1} = CΣ_λ|c_λ|^{1/2} ≤ Cε. Finally, since N_λ is a positive integer, ∫_{2πk}^{2π(k+1)}p_λ(N_λt)dt = 2π for k ∈ ℤ, and so ∫|u(t−l)|p_λ(N_λt)dt ≤ 2πΣ_k sup{|u(t−l)| : 2πk ≤ t ≤ 2π(k+1)} ≤ C. Hence ∫|G| ≤ CΣ|c_λ| ≤ Cε.

*4.* The first sum belongs to 𝒜(ε/12). For λ ∈ Λ the function u_λ(t)(p_λ−q_λ)(N_λt) belongs to 𝒜(1/12) by (P4), since u_λ ∈ 𝒜(1); so the third sum belongs to 𝒜(ε/12) by (P1) and (P2). In the second sum u_λ(t)(1−χ((t−l)/T_λ)) = e^{ijt}r_{T_λ}(t−l) belongs to 𝒜(C_2T_λ^{−2}) by Lemma 2 and (P3). By (P4), Lemma 3 and (P2) the whole term with the index λ belongs to 𝒜(ε_λ) with

ε_λ = |c_λ|^{1/4}·C_1δ_λ^{−1}·C_2T_λ^{−2} = C_1C_2A^{−2}|c_λ|^{1/4} ≤ |c_λ|^{1/4}/12.

So the second sum also belongs to 𝒜(ε/12), and H′ ∈ 𝒜(ε/4). ∎

## 3. Proof of Theorem 1′

Let ω(R) → ∞. We choose R_0 with ω(R) ≥ 4π for R ≥ R_0.

**The iteration.** Let H_0 = u = u_{(0,0)} ∈ 𝒜(1). If H_K ∈ 𝒜(4^{−K}) is defined, we apply Proposition 4 with ε = 4^{−K} to H_K. This gives finitely many pairs (j_i, D_i). We number the pairs of all steps consecutively, first those of the step K = 0, then those of the step K = 1, and so on. *When N_i is chosen, all pairs of the present step and everything from the earlier steps is known.* We choose the positive integers N_i one after another. Let

I_0 = [−π, π], I_{i,m} = [j_i+mN_i−π, j_i+mN_i+π] (i ≥ 1, 0 < |m| ≤ D_i),

M_0 = π, and let M_i be the largest absolute value of a point of I_0 ∪ ⋃{I_{i′,m} : i′ ≤ i}. We require

* (3.1) N_i ≥ 4π and N_i ≥ 2(M_{i−1} + |j_i| + π);
* (3.2) ω(R) ≥ 4π(1 + D_1 + … + D_i) for all R ≥ N_i/4.

This is possible because ω(R) → ∞. Proposition 4 now gives Q_K, G_K and H_{K+1} ∈ 𝒜(4^{−K−1}) with H_K + Q_K = G_K + H_{K+1}. We add these equations and obtain

(3.3) F_n := u + Σ_{K=0}^{n}Q_K = Σ_{K=0}^{n}G_K + H_{n+1} (n ≥ 0).

**The function F.** By Proposition 4 the series F = Σ_K G_K converges in L¹(ℝ) and uniformly. So F is continuous, bounded and integrable. Every G_K vanishes off a set of measure at most 4^{−K}B, so F vanishes off a set S with |S| ≤ 2B.

**The spectrum.** By (1.1) ‖H_{n+1}‖_{L¹} ≤ 4^{−n−1}‖u‖_{L¹} → 0. So F_n → F in L¹(ℝ), and F̂_n → F̂ uniformly. By (3.3) and Proposition 4 every F̂_n vanishes outside of

E = I_0 ∪ ⋃_{i≥1}⋃_{0<|m|≤D_i}I_{i,m}.

By (3.1) the points of I_{i,m} have absolute values of at least N_i−|j_i|−π ≥ N_i/2 + M_{i−1}. Since D_i ≥ 1, M_i ≥ N_i. So N_{i+1} ≥ 2N_i, the union is locally finite, and E is closed. Hence spec F ⊂ E.

**F is not zero.** I_{i,m} does not meet I_0. So F̂_n = û = ζ on [−π, π] for all n, and F̂ = 1 on [−1, 1].

**The bound.** Let x ∈ ℝ and R ≥ R_0. Let i ≥ 0 be the largest index with N_i ≤ 4R (i = 0 if there is none). Consider the intervals I_{i′,m} with i′ > i. Two different ones have a distance greater than 2R. Indeed, for the same i′ the distance is at least N_{i′}−2π ≥ N_{i′}/2 > 2R, and for i′ < i″ it is at least N_{i″}−|j_{i″}|−π−M_{i″−1} ≥ N_{i″}/2 > 2R. So (x−R, x+R) meets at most one of them. All other intervals together, I_0 and I_{i′,m} with i′ ≤ i, have at most the measure 2π(1+2D_1+…+2D_i). Therefore

(3.4) |E ∩ (x−R, x+R)| ≤ 2π + 2π(1+2D_1+…+2D_i) = 4π(1+D_1+…+D_i).

If i ≥ 1, then R ≥ N_i/4, and the right side is at most ω(R) by (3.2). If i = 0, it is 4π ≤ ω(R), because R ≥ R_0. ∎

## 4. Real-valued F with a gap at 0

Let F be the function of Section 3 for ω/2 in place of ω. By (3.1) the open interval (π, N_1−|j_1|−π) is not empty and does not meet E (the points of all other intervals have larger absolute values). Let −y be a point of it, and let X > 0 be the distance from −y to E. The function F_y(t) = e^{iyt}F(t) has the spectrum y + spec F, which does not meet (−X, X). The spectrum of the complex conjugate of F_y is −spec F_y. One of the functions Re F_y, Im F_y is not zero; let F* be this function. Then F* is real-valued, bounded and integrable, vanishes off S, and spec F* ⊂ (y+E) ∪ (−y−E). So spec F* ∩ (−X, X) = ∅, and for R ≥ R_0

|spec F* ∩ (x−R, x+R)| ≤ |E ∩ (x−y−R, x−y+R)| + |E ∩ (−x−y−R, −x−y+R)| ≤ ω(R)/2 + ω(R)/2. ∎

## 5. The remark: ω cannot be bounded

Let F ∈ L¹(ℝ) vanish off a set of finite measure, and suppose that |spec F ∩ (−R, R)| does not tend to ∞. This function of R is nondecreasing, so it is bounded, and |spec F| < ∞. So {F ≠ 0} and {F̂ ≠ 0} have finite measure. By the theorem of Benedicks (M. Benedicks, On Fourier transforms of functions supported on sets of finite Lebesgue measure, J. Math. Anal. Appl. 106 (1985), 180–183) F = 0 almost everywhere. For completeness, here is his argument in dimension one.

Replacing F(t) by F(at) with a large a we may assume |{F ≠ 0}| < 2π. Since ∫_0^1Σ_{k∈ℤ}1_{{F̂≠0}}(ξ+k)dξ = |{F̂ ≠ 0}| < ∞, for almost every ξ only finitely many of the numbers F̂(ξ+k), k ∈ ℤ, are different from zero. Since ∫_0^{2π}Σ_k1_{{F≠0}}(t+2πk)dt < 2π, there is a set W ⊂ [0, 2π) of positive measure with F(t+2πk) = 0 for all t ∈ W and k ∈ ℤ. For fixed ξ let P_ξ(t) = Σ_kF(t+2πk)e^{−iξ(t+2πk)}; this is a 2π-periodic function, integrable over a period, and its Fourier coefficients are F̂(ξ+k)/2π, k ∈ ℤ. For almost every ξ it is a trigonometric polynomial that vanishes on W, hence P_ξ = 0 and F̂(ξ+k) = 0 for all k. So F̂ = 0 almost everywhere, and F = 0. ∎

## 6. By-products (not part of the task)

**6.1. The exact condition for a given R_0.** *Let R_0 > 0 and let ω : [R_0, ∞) → (0, ∞) be any function. There is F ∈ L¹(ℝ), F ≢ 0, that vanishes off a set of finite measure and satisfies |spec F ∩ (x−R, x+R)| ≤ ω(R) for all x ∈ ℝ and all R ≥ R_0, if and only if ω(R) → ∞ and inf_{R≥R_0} ω(R) > 0. In this case, for all X > 0 and ε > 0, F can be chosen real-valued, in C_0(ℝ) ∩ L¹(ℝ), with |{F ≠ 0}| < ε and spec F ∩ (−X, X) = ∅.*

*Proof.* Necessity: if ω does not tend to ∞, then |spec F| < ∞, and F = 0 by Section 5. If inf ω = 0, there are R_n ≥ R_0 with ω(R_n) → 0, so |spec F ∩ (x−R_0, x+R_0)| = 0 for all x, F̂ = 0 almost everywhere, and F = 0.

Sufficiency: let 0 < s ≤ 1 with 8πs ≤ inf ω, and ω_s(R) = ω(sR)/s for R ≥ R_0/s. Then ω_s(R) → ∞ and ω_s/2 ≥ 4π. We repeat Sections 3 and 4 for ω_s and R_0/s in place of ω and R_0, with two changes. We start with H_0 = au, 0 < a ≤ 1, so that H_K ∈ 𝒜(4^{−K}a^{1/4}) and |S| ≤ 2Ba^{1/4}; and we choose N_1 ≥ 4X/s. By (3.1) E does not meet (π, π+N_1/2), so with −y = π+N_1/4 the gap in Section 4 is at least (−N_1/4, N_1/4). Let F_s be the function that we obtain and F(t) = F_s(st). Then spec F = s·spec F_s does not meet (−X, X), |{F ≠ 0}| ≤ 2Ba^{1/4}/s < ε for small a, and |spec F ∩ (x−R, x+R)| ≤ sω_s(R/s) = ω(R) for R ≥ R_0. The function is in C_0(ℝ) because ΣG_K is a uniformly convergent series of functions in C_c^∞(ℝ). ∎

**6.2. Dimension d.** The theorem holds in ℝ^d with balls B(x, R) in place of intervals. The changes: the atoms are e^{ij·t}∏u(t_i−l_i) with j, l ∈ ℤ^d; r_T(t) = (1−∏χ(t_i/T))∏u(t_i) belongs to 𝒜(CT^{−2d}) (integrate by parts 8 times in every variable); T_λ = A|c_λ|^{−1/(4d)}; the periodic factors are p_λ(N_λt_1), functions of the first coordinate only. Then |S_λ| ≤ CT_λ^dδ_λ = CA^d|c_λ|^{1/4}, and the spectrum lies in cubes of side 2π with centres j_i + mN_ie_1. The count of Section 3 does not change.

**6.3. Not considered.** Indicator functions F = 1_S. The method does not give them: the pieces of an error term are complex-valued, and the sum of the corrected pieces has no reason to take only the values 0 and 1.

## 7. Consistency checks

* *Where unboundedness of ω is used.* Only in (3.2). The numbers D_i are at least of the order 1/δ_i, and the construction needs infinitely many steps with δ_i → 0; so D_1 + D_2 + … = ∞, as it must be by Section 5.
* *S is unbounded.* F has a gap in its spectrum, so by analyticity F cannot have a bounded support. In the construction T_λ → ∞.
* *No contradiction to independence.* If all frequencies N_i are replaced by independent variables θ_i ∈ 𝕋, F becomes a function Φ(t, θ), and for every character m of 𝕋^∞ the coefficient Φ̂(t, m) has its t-spectrum in an interval of length 2π. If all these intervals were [−π, π], then Φ(·, θ) would be analytic in t for almost every θ, and the support would have infinite measure. Here the centre j_i of the interval depends on the character and is unbounded. This is what makes a small support possible.
* *Why one frequency for each piece.* If a whole error term H_K were multiplied by one function p(Nt), the spectrum near mN would contain translates of spec H_K, that is, intervals or clusters whose length tends to ∞ with K. Then |E ∩ (x−R, x+R)| would not be bounded by a slowly increasing function uniformly in x; for intervals centred at 0 this does no harm.

**Numerical control** (evidence only; one process, no file kept in the repository). With explicit functions η, ζ, φ, χ: the expansion (1.2) reproduces two test functions with an error below 10^{−10}; δ[p_δ] is between 13.6 and 13.8 for δ = 1, 0.5, 0.2, 0.1, 0.05; for one step with H = u, δ = 0.3, T = 8, N = 37, D = 12 the identity 1 of Proposition 4 holds with the error 3·10^{−16}, and the representation of H′ by atoms from the proof of 4. reproduces H′ (size 1.3·10^{−2}) with the error 8·10^{−7}.

## 8. Literature (searched after the proofs were written)

* *Source.* F. Nazarov, A. Olevskii, A function with support of finite measure and "small" spectrum, in: 50 Years with Hardy Spaces, Oper. Theory Adv. Appl. 261, Birkhäuser, 2018 (DOI 10.1007/978-3-319-59078-3_19; arXiv:1701.09114), read completely. Their theorem: there is a set S of finite measure such that Q = spec 1_S satisfies |Q ∩ (−R, R)| = o(R). Their final remark: this function of R cannot be bounded, but "it may increase arbitrarily slowly. It remains an open question, however, if Q can have uniform density 0", that is, whether sup_x|Q ∩ (x−R, x+R)|/(2R) → 0 is possible.
* *Comparison.* So the centred case (x = 0) of Theorem 1′ is known, even for indicator functions, and also the remark. The uniform statement answers their question for general F, in a stronger form (any ω → ∞ in place of o(R)). Their proof does not give it: the spectrum of their n-th correction lies in intervals ±k_n + 2Q_{n−1} whose lengths increase to ∞.
* *Later works that cite the source* (two citation indices): T. Amit, A. Olevskii, arXiv:1711.04131 (introduction and theorems read: if S has periodic gaps and Q has density zero, then only F = 0 is possible); S. V. Kislyakov, P. S. Perstneva, J. Fourier Anal. Appl. 27 (2021), arXiv:2006.02561 (introduction and definitions read: indicator functions with spectrum in a compact set and intervals ±I_k with |I_k| → ∞; no uniform density 0 follows); S. V. Kislyakov, J. Math. Sci. 243 (2019), 895–899 (known to me only from the description in the previous paper: a result of the same type); A. Olevskii, Around uncertainty principle, 2021 (four pages; only the abstract was accessible); papers of I. Vasilyev and D. Faifman (titles only, other subjects). I saw no uniform result in them.
* *Searches:* arXiv (18 queries), Crossref, zbMATH, DataCite with Zenodo, a server for preprints of machine-assisted papers and a title index of such papers. Nothing on the uniform question was found. No general web search was made, and no text from a public copy of this repository was shown.

**Literature verdict:** new as far as I can tell for general F; the question for indicator functions is not touched.
