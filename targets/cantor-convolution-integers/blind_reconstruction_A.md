Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): convolutions of Cantor measures with integer ratios (N189, N190)

Final version, 22 December 2026, 00:41 PT (first version with all proofs: 00:20 PT; literature searched after that).

**Input.** Only `blind_statements_A.md` (md5 0cb72856c2aea1b3aa650ff51f88300c). No other file of the target folder, no sheet of N189 or N190, and nothing in `targets/cantor-convolution-explicit-pair` was opened.
**Disclosure.** In an earlier task (21 December, before 23:45 PT) a repository-wide search for other problems printed three lines about N189/N190, cut off after about 250 characters: two lines of `catalog/recheck/LOG.md` (new preprints on the sheet, among them arXiv:2604.18875; "the method of our theorem cannot reach algebraic λ") and one line of another target ("the case λ = 1 for Pisot pairs needs a new idea (the resonance method fails for fixed λ by Baker's theorem)"). The names of some files of the two targets on Cantor measures were visible in a file listing; the files were not opened. They contain none of the statements or proofs below. No search result came from a copy of this repository.

## 0. Verdicts

| claim | verdict | route | literature |
|---|---|---|---|
| **Theorem C** | **VALID** | mean of ‖ν^λ‖₂² over λ with an explicit tail bound, then nested rational intervals. Multiplicative independence is not needed; p, q ≥ 2 suffice (Section 2) | effective form of the projection theorem; by a known principle (Section 8). Not found in print |
| **Proposition 1** | **VALID** | Fourier series on ℝ/2ℤ (Section 3) | standard |
| **Proposition 2** | **VALID** | test frequencies p^n/(1 − 1/p) (Section 4). p ≥ 3 is needed | standard device |
| **Proposition 2′** | **VALID** | split off every 9th digit; 2⁸ > 3⁵ (Section 5). Proved with the black boxes and, independently, without them | method of Shmerkin 2014 |
| **Proposition 4** | **VALID** | 3^kC₃ = A_k + C₃, 4^mC₄ = B_m + C₄, C₃ + C₄ ⊂ [0, 5/6] (Section 6) | known: web article of September 2026, same proof |

No correction of the statements is necessary. The black boxes were compared with the source: both are quoted correctly (Section 8).

## 1. Notation and the basic lemma

e(x) = e^{2πix}, ℕ₀ = {0, 1, 2, …}, S_cμ = μ∘S_c^{−1} (image measure). For an integer b ≥ 2 let γ_b = 1 − 1/b, and for S ⊂ ℕ₀ let ρ_{b,S} be the law of γ_bΣ_{j∈S}ω_jb^{−j}. So μ_{1/b} = ρ_{b,ℕ₀} = ρ_{b,S} ∗ ρ_{b,ℕ₀∖S}. Since E e(−ξγω) = (1 + e(−ξγ))/2,

(1.1) |ρ̂_{b,S}(ξ)| = Π_{j∈S}|cos(πγ_bb^{−j}ξ)|.

**Lemma 1.** Let b ≥ 2, S ⊂ ℕ₀, n ≥ 1. Then ∫_{|ξ|≤b^n/(b−1)}|ρ̂_{b,S}(ξ)|²dξ ≤ (2b^n/(b−1))·2^{−#(S∩[0,n))}. Consequently, for all R ≥ 1,

(1.2) G_b(R) := ∫_{−R}^{R}|μ̂_{1/b}(ξ)|²dξ ≤ 2b·R^{1−d_b}.

*Proof.* Keep only the factors with j ∈ S, j < n in (1.1), and substitute γ_bξ = b^{n−1}t; then |ξ| ≤ b^n/(b−1) means |t| ≤ 1. The remaining product is Q(t) = Π_{j∈S, j<n}cos²(πb^{n−1−j}t) = |2^{−N}Σ_ε e(tΣ_jε_jb^{n−1−j})|², where N = #(S∩[0,n)) and ε runs through {0,1}^{S∩[0,n)}. The 2^N integers Σ_jε_jb^{n−1−j} are different (expansion in base b ≥ 2). So ∫_0^1Q = 2^{−N} by Parseval, and Q has period 1. Hence the integral is at most (b^{n−1}/γ_b)·2·2^{−N} = (2b^n/(b−1))2^{−N}.

For (1.2) let n ≥ 1 be the smallest integer ≥ 1 with b^n ≥ (b−1)R. Then b^n ≤ b(b−1)R (if n = 1, because (b−1)R ≥ 1). With S = ℕ₀ and 2^n = (b^n)^{d_b}: G_b(R) ≤ (2/(b−1))(b^n)^{1−d_b} ≤ (2/(b−1))(b(b−1))^{1−d_b}R^{1−d_b} ≤ 2bR^{1−d_b}. ∎

## 2. Theorem C

We prove more. **Theorem C⁺.** *Let p, q ≥ 2 be integers with δ := d_p + d_q − 1 > 0 and let 0 < λ₀ < λ₁ be rational. The algorithm below computes a real number λ\* ∈ [λ₀, λ₁] and a rational number M with ‖dν^{λ\*}/dx‖²_{L²(ℝ)} ≤ M; hence Leb(C_{1/p} + λ\*C_{1/q}) ≥ 1/M.*

**Setting.** ν̂^λ(ξ) = μ̂_{1/p}(ξ)μ̂_{1/q}(λξ). For λ > 0 and N ≥ 1 let

I_N(λ) = ∫_{−N}^{N}|ν̂^λ(ξ)|²dξ, I(λ) = ∫_ℝ|ν̂^λ(ξ)|²dξ = lim_{N→∞}I_N(λ) ∈ [0, ∞].

By Plancherel, if I(λ) < ∞, then ν^λ has a density in L², with squared norm I(λ).

**Step 1 (tail of the mean).** Let Λ = max(1, λ₁). *For N ≥ 1,* ∫_{λ₀}^{λ₁}(I(λ) − I_N(λ))dλ ≤ 16pqΛN^{−δ}/(1 − 2^{−δ}).

By Tonelli and the substitution η = λξ (dη = |ξ|dλ for fixed ξ ≠ 0) the left side is ∫_{|ξ|>N}|μ̂_{1/p}(ξ)|²|ξ|^{−1}∫_{η∈ξ[λ₀,λ₁]}|μ̂_{1/q}(η)|²dη dξ. In the shell 2^kN < |ξ| ≤ 2^{k+1}N we have |η| ≤ 2^{k+1}NΛ. By (1.2) the shell contributes at most

(2^kN)^{−1}·2p(2^{k+1}N)^{1−d_p}·2q(2^{k+1}NΛ)^{1−d_q} = 2^{3−δ}pqΛ^{1−d_q}(2^kN)^{−δ} ≤ 16pqΛ(2^kN)^{−δ}.

Sum over k ≥ 0. ∎

Let δ₀ be a rational number with 0 < δ₀ ≤ min(1, δ); it is found by computing δ with increasing precision, which ends because δ > 0. As 1 − 2^{−x} ≥ x/2 on [0,1] (concavity), the bound of Step 1 is at most C₀N^{−δ₀} with the rational number C₀ = 32pqΛ/δ₀.

**Step 2 (I_N varies slowly).** μ_{1/q} is a probability measure on [0,1] with mean ½ (symmetry x ↦ 1 − x). So |μ̂′_{1/q}| ≤ 2π∫x dμ_{1/q} = π, |(|μ̂_{1/q}|²)′| ≤ 2π, and |I_N(λ) − I_N(λ′)| ≤ |λ − λ′|∫_{−N}^{N}2π|ξ|dξ = 2πN²|λ − λ′|.

**Step 3 (algorithm).** Write ⟨f⟩_J for the mean of f over an interval J, and |J| for its length.

*Start.* J₀ = [λ₀, λ₁], M₀ = 2 + C₀/(λ₁ − λ₀). Since I₁ ≤ 2, Step 1 with N = 1 gives ⟨I⟩_{J₀} ≤ M₀.

*Stage n ≥ 0.* Given: a closed interval J_n with rational end points and a rational M_n with ⟨I⟩_{J_n} ≤ M_n.
1. Divide J_n into K equal closed intervals, K the least integer such that their length ℓ satisfies ℓ ≤ 2^{−n−1} and ℓ ≤ 1/(7(n+1)²).
2. Let N′ be the least integer with C₀N′^{−δ₀} ≤ 2^{−n−3}ℓ.
3. For each of the K intervals J compute a rational number a_J with |a_J − ⟨I_{N′}⟩_J| ≤ 2^{−n−3}.
4. Let J_{n+1} be the first J (from the left) with a_J ≤ M_n + 2^{−n−3}, and M_{n+1} = M_n + 3·2^{−n−3}.

*Each stage can be carried out.* In 3 one integrates h(ξ,λ) = |μ̂_{1/p}(ξ)|²|μ̂_{1/q}(λξ)|² over [−N′,N′]×J. By Step 2, |∂_λh| ≤ 2πN′ and |∂_ξh| ≤ 2π(1 + λ₁), so Riemann sums over rational grids have explicit error bounds. The values of h at rational points are computed from (1.1): if the product for |μ̂_{1/b}(ξ)|² is cut after L factors, the error is at most Σ_{j≥L}sin²(πγ_bb^{−j}ξ) ≤ (4/3)π²ξ²b^{−2L}. In 4 rational numbers are compared. An admissible J exists: the mean of the K numbers ⟨I⟩_J is ⟨I⟩_{J_n} ≤ M_n, so ⟨I⟩_J ≤ M_n for some J, and then a_J ≤ ⟨I_{N′}⟩_J + 2^{−n−3} ≤ M_n + 2^{−n−3}.

*The induction hypothesis passes on.* For J = J_{n+1}, by Step 1, ⟨I⟩_J = ⟨I_{N′}⟩_J + |J|^{−1}∫_J(I − I_{N′}) ≤ a_J + 2^{−n−3} + C₀N′^{−δ₀}/ℓ ≤ M_{n+1}.

**Step 4 (conclusion).** The J_n are nested closed intervals and |J_n| ≤ 2^{−n} for n ≥ 1. Let λ\* be their common point. If q_m is the left end point of J_{m+1}, then |q_m − λ\*| ≤ 2^{−m}; so λ\* is computable. All M_n are ≤ M₀ + 1. For every n ≥ 0 put N = n + 1. On J_{n+1}, which contains λ\*, the function I_N varies by at most 2πN²/(7N²) < 1. So

I_{n+1}(λ\*) ≤ 1 + ⟨I_{n+1}⟩_{J_{n+1}} ≤ 1 + ⟨I⟩_{J_{n+1}} ≤ M₀ + 2.

Let n → ∞: I(λ\*) ≤ M := M₀ + 2 < ∞. So ν^{λ\*} has a density f ∈ L²(ℝ), ‖f‖₂² ≤ M. As ν^{λ\*} is carried by the compact set K\* = C_{1/p} + λ\*C_{1/q}, Cauchy–Schwarz gives 1 = (∫_{K\*}f)² ≤ Leb(K\*)M. ∎

**Remarks.**
1. *Hypotheses.* Multiplicative independence is not used: for p = q = 3 the statement is true as well (while ν^1 is singular there). With it, and p, q ≥ 3, the hypothesis d_p + d_q > 1 leaves exactly the pairs {3,4}, {3,5}, {3,6}: d₃ + d₆ = 1.0178, d₃ + d₇ = 0.9871, d₄ + d₅ = 0.9307.
2. *A choice of λ is necessary.* Leb(C_{1/3} + λC_{1/4}) = 0 for a dense G_δ set of λ (Section 8), so Theorem C cannot hold for all λ. The number λ\* above lies outside this set, because I(λ\*) ≤ M.
3. *λ\* can avoid any given computable sequence (α_n) of real numbers, for example all algebraic numbers;* so λ\* can be taken transcendental and different from λ₀ and λ₁. In stage n take K ≥ 2 + 2^{n+4}(M₀ + 1) in addition, compute α_n up to an error ℓ/4, and discard the at most two intervals J that meet the closed interval of radius ℓ/4 about the computed value. The mean of ⟨I⟩_J over the remaining ones is at most M_nK/(K − 2) ≤ M_n + 2^{−n−3}. So the algorithm works with M_{n+1} = M_n + 2^{−n−1} (sum of the increments 1).
4. *Smoothness.* The proof works with the weight w(ξ) = (1 + |ξ|)^δ/log²(3 + |ξ|) in the integrals I_N and I: the shell 2^kN contributes O(1/log²(2^kN)) to the mean, so the tail is O(1/log N), again explicit. So one computable λ\* has ν^{λ\*} in the Sobolev space H^s for all s < δ/2.
5. *Running time.* With intervals of length about 4^{−n} in stage n and I_{2^n} in place of I_{n+1}, all of K, N′ and the number of grid points are 2^{O(n)}. So m binary digits of λ\* can be computed in time 2^{O(m)}, with a constant that depends on p, q, λ₀, λ₁.

## 3. Proposition 1

By (1.1), |μ̂_{1/b}(n/2)|² = Π_{j≥0}cos²(π(b−1)n/(2b^{j+1})) = F_b(n). So F_p(n)F_q(n) = |ν̂^1(n/2)|².

ν^1 is a probability measure on [0,2]. Let ν̃ be its image on the circle 𝕋 = ℝ/2ℤ. Its Fourier–Stieltjes coefficients are ∫e^{−πinx}dν^1(x) = ν̂^1(n/2), n ∈ ℤ, and |ν̂^1(−n/2)| = |ν̂^1(n/2)|, ν̂^1(0) = 1.

If ν^1 has a density f ∈ L²(ℝ), then f = 0 a.e. outside [0,2], ν̃ has the density f ∈ L²(𝕋), and Parseval gives ‖f‖₂² = ½Σ_{n∈ℤ}|ν̂^1(n/2)|² = ½ + Σ_{n≥1}F_p(n)F_q(n) < ∞.

Conversely, if the series converges, there is g ∈ L²(𝕋) with the same Fourier coefficients as ν̃. By uniqueness ν̃ = g dx. In particular the point 0 ≡ 2 of 𝕋 has mass 0, so ν^1({0,2}) = 0, and on (0,2), where the map to 𝕋 is injective, ν^1 = g dx. So ν^1 has the density g·1_{(0,2)} ∈ L²(ℝ). ∎

(The proof also gives the norm: ‖dν^1/dx‖₂² = ½ + ΣF_pF_q. Check: p = q = 2 is the triangle function, ‖f‖₂² = 2/3, and ΣF₂(n)² = Σ_{n odd}(2/(πn))⁴ = 1/6.)

## 4. Proposition 2

Let ξ_n = p^n/γ_p and suppose |ρ̂_S(ξ)ρ̂′_T(λξ)| ≤ C|ξ|^{−σ} for ξ ≠ 0. In (1.1) with b = p and ξ = ξ_n the factors are |cos(πp^{n−j})|. For j ≤ n this is 1, since p^{n−j} is an integer. For j > n it is cos(πp^{−(j−n)}) ≥ cos(π/3) > 0 (here p ≥ 3 is used). So

|ρ̂_S(ξ_n)| ≥ c_p := Π_{i≥1}cos(πp^{−i}) > 0 for all n ≥ 0 and all S;

the product is positive because its factors are positive and Σ_i(1 − cos(πp^{−i})) < ∞. Hence |ρ̂′_T(λξ_n)| ≤ (C/c_p)ξ_n^{−σ} ≤ (C/c_p)p^{−σn}. Since μ_{1/q} = ρ′_T ∗ ρ′_{ℕ₀∖T}, |μ̂_{1/q}(λξ_n)| ≤ |ρ̂′_T(λξ_n)| ≤ (C/c_p)p^{−σn}. This is the claim, with α = σ. ∎

*The hypothesis p ≥ 3 is needed.* Take p = 2, q = 4, λ = 4/3, S = ℕ₀, T = ∅. Then ρ_S = μ_{1/2} is Lebesgue measure on [0,1] and lies in 𝒟, but for odd n, λ2^n/(1 − ½) = 4^{(n+1)/2}/γ₄, and |μ̂_{1/4}| at this point is c₄ = 0.6926… (the same computation with base 4).

## 5. Proposition 2′

Let ρ₁, ρ′₁ be the laws of (2/3)Σ_{j≥0, 9∤j}ω_j3^{−j} and (3/4)Σ_{j≥0, 9∤j}ω_j4^{−j}. Then μ_{1/3} = ρ₁ ∗ ρ₂, μ_{1/4} = ρ′₁ ∗ ρ′₂, so

(5.1) μ_{1/3} ∗ μ_{1/4} = (ρ₂ ∗ ρ′₂) ∗ (ρ₁ ∗ ρ′₁).

**5.1. Proof with the black boxes.** ρ₁ is the uniform self-similar measure of the system F₁ of the 2⁸ maps x ↦ 3^{−9}x + a, a ∈ D = {(2/3)Σ_{j=1}^{8}ω_j3^{−j}}. Its attractor lies in [0, 1/3]. The elements of D are different integer multiples of 2·3^{−9} (expansion in base 3), and the images of the attractor lie in the intervals a + [0, 3^{−10}]; so they are disjoint. In the same way ρ′₁ is the uniform self-similar measure of a system F₂ of 2⁸ maps with ratio 4^{−9}, the translations are different multiples of 3·4^{−9}, and the images of the attractor (⊂ [0, 1/4]) lie in intervals of length 4^{−10}. So both systems satisfy the strong separation condition. The ratio log 4^{−9}/log 3^{−9} = log 4/log 3 is irrational. The similarity dimensions are s = 8 log 2/(9 log 3) and s′ = 8 log 2/(9 log 4) = 4/9, and

s + s′ > 1 ⟺ log 2/log 3 > 5/8 ⟺ 2⁸ > 3⁵ ⟺ 256 > 243.

By Theorem 3.2 (r = 1) the lower correlation dimension of ρ₁ ∗ ρ′₁ is 1. As ρ₂ ∗ ρ′₂ ∈ 𝒟, Lemma 2.1 and (5.1) give a density in L². ∎ (The period 9 is the smallest one for which this works: with period 8 the sum of the dimensions is (7/8)(d₃ + ½) = 0.9896.)

**5.2. Independent proof without the black boxes.** This is the method of Nazarov–Peres–Shmerkin (a subadditive cocycle over an irrational rotation), with elementary uniform bounds in place of the ergodic theorem. Put a = 3^{−9}, α = log(1/a) = 9 log 3, β = 9 log 4, and for 0 ≤ t < β let ν_t = ρ₁ ∗ S_{e^t}ρ′₁. All ν_t live on [0, L], L = 1 + e^β. We show: *for every ε > 0 there is C_ε with*

(5.2) ∫_{|ξ|≤R}|ν̂_0(ξ)|²dξ ≤ C_εR^ε for all R ≥ 1.

This suffices: if |(ρ₂ ∗ ρ′₂)^(ξ)| ≤ C|ξ|^{−σ}, then by (5.1) and (5.2) with ε = σ, ‖(μ_{1/3} ∗ μ_{1/4})^‖₂² ≤ 2 + Σ_{k≥0}C²2^{−2σk}C_ε2^{(k+1)σ} < ∞.

*Correlation sums.* For a probability measure ν and r > 0 let W_r(ν) = r^{−1}∫ν([x,x+r))²dx = ∫∫φ((x−y)/r)dν(x)dν(y), φ(u) = max(0, 1 − |u|). Since φ is the Fourier transform of sinc²(ξ) = (sin πξ/πξ)² ≥ 0,

(5.3) W_r(ν) = ∫r sinc²(rξ)|ν̂(ξ)|²dξ, and ∫∫φ((x−y)/r − c)dν dν ≤ W_r(ν) for all real c.

As Σ_{c∈ℤ, |c|≤k}φ(u − c) = 1 for |u| ≤ k, we get (ν×ν){|x−y| ≤ kr} ≤ (2k+1)W_r(ν) for integers k ≥ 1.

(i) *Submultiplicativity.* Let ν = Q ∗ S_sν′ with a finitely supported probability measure Q and a probability measure ν′ on [0,L], and let 0 < r ≤ s. Then W_r(ν) ≤ C_LW_s(ν)W_{r/s}(ν′), C_L = 2⌈2L+1⌉ + 1. Proof: ν([x,x+r)) = Σ_uQ({u})g(x−u) with g(y) = S_sν′([y,y+r)), and g(y) ≠ 0 only for −r < y ≤ sL. If g(x−u) ≠ 0, then the points u′ with g(x−u′) ≠ 0 satisfy |u − u′| ≤ s(L+1). By Cauchy–Schwarz ν([x,x+r))² ≤ Σ_uQ({u})Q([u−s(L+1), u+s(L+1)])g(x−u)². Integrate in x: W_r(ν) ≤ (Q×Q){|u−u′| ≤ s(L+1)}·W_r(S_sν′). The last factor is W_{r/s}(ν′). For independent X = U + sY, X′ = U′ + sY′ with the law ν, |X−X′| ≤ |U−U′| + sL; so (Q×Q){|u−u′| ≤ s(L+1)} ≤ (ν×ν){|x−x′| ≤ s(2L+1)} ≤ C_LW_s(ν).

(ii) *Renormalization.* Let P, P′ be the laws of (2/3)Σ_{j=1}^{8}ω_j3^{−j}, (3/4)Σ_{j=1}^{8}ω_j4^{−j}; then ρ₁ = P ∗ S_aρ₁, ρ′₁ = P′ ∗ S_{e^{−β}}ρ′₁. Let T be the rotation t ↦ t + α mod β of [0,β) (note α < β). If t + α < β, then ν_t = P ∗ S_aν_{t+α}, because ae^α = 1. If t + α ≥ β, then ν_t = P ∗ S_{e^t}P′ ∗ S_aν_{t+α−β}. So ν_t = Q ∗ S_aν_{Tt}, and by iteration ν_t = Q ∗ S_{a^n}ν_{T^nt}, with finitely supported Q = Q_{t,n}. Put w_n(t) = W_{a^n}(ν_t). By (i), w_{n+k}(t) ≤ C_Lw_n(t)w_k(T^nt) for n, k ≥ 0.

(iii) *Mean over t.* By Lemma 1 with S = {j : 9∤j}, #(S∩[0,n)) ≥ 8n/9 − 1, we get ∫_{|ξ|≤R}|ρ̂₁|² ≤ cR^{1−s} and ∫_{|ξ|≤R}|ρ̂′₁|² ≤ cR^{1−s′} for R ≥ 1. For |ξ| ≥ 1, ∫_0^β|ρ̂′₁(e^tξ)|²dt = ∫_{|ξ|}^{e^β|ξ|}|ρ̂′₁(η)|²dη/η ≤ c′|ξ|^{−s′} (|ρ̂′₁| is even); for |ξ| < 1 it is ≤ β. By (5.3) and sinc² ≤ 1, with s + s′ > 1,

∫_0^βw_n(t)dt ≤ a^n(2β + Σ_{k≥0}c′2^{−ks′}·c2^{(k+1)(1−s)}) ≤ C₂a^n.

By Jensen's inequality β^{−1}∫_0^βlog w_n ≤ log(C₂/β) − nα.

(iv) *Uniform bound.* Let f_n = log(C_Lw_n). Then f_{n+k}(t) ≤ f_n(t) + f_k(T^nt), f_n ≤ log C_L (as w_n ≤ 1), and f_n is bounded below (1 = r^{−1}∫ν([x,x+r))dx gives W_r(ν) ≥ r/(L+r)). Given ε > 0 choose m with (mβ)^{−1}∫_0^βf_m ≤ −α + ε. For n ≥ m and i = 0, …, m−1 cut [0,n) into a piece of length i, pieces of length m, and a piece of length < m. Adding the m resulting inequalities one gets m f_n(t) ≤ 2m log C_L + Σ_{j=0}^{n−m}f_m(T^jt). The function f_m is bounded and continuous on [0,β) and has a limit at β, so it is Riemann integrable on the circle ℝ/βℤ. As α/β = log 3/log 4 is irrational, n^{−1}Σ_{j=0}^{n−m}f_m(T^jt) → β^{−1}∫_0^βf_m uniformly in t (Weyl). So limsup_n sup_t f_n(t)/n ≤ −α + ε.

For t = 0 and every ε > 0 this gives w_n(0) ≤ C_εa^{n(1−ε)} for all n ≥ 0. Since sinc² ≥ 4/π² on [−½,½], (5.3) yields ∫_{|ξ|≤a^{−n}/2}|ν̂_0|² ≤ (π²/4)a^{−n}w_n(0) ≤ 3C_εa^{−nε}, which is (5.2). ∎

*Remark.* The same proof gives: for multiplicatively independent p, q ≥ 2, every λ > 0 and every period k with (1 − 1/k)(d_p + d_q) > 1, if ρ_{p,kℕ₀} ∗ S_λρ_{q,kℕ₀} ∈ 𝒟, then ν^λ has an L² density. (Write ρ_{p,ℕ₀∖kℕ₀} ∗ S_λρ_{q,ℕ₀∖kℕ₀} = Q ∗ S_{p^{−ki}}ν_t with finitely supported Q and t ∈ [0, k log q); by (5.3) convolution with Q does not increase W_r, and the bound in (iv) is uniform in t.) For {3,5} and {3,6} one can take k = 18 and k = 58.

## 6. Proposition 4

Splitting off the first k digits, 3^kC₃ = A_k + C₃, and 4^mC₄ = B_m + C₄ (also for k = 0, m = 0, where A₀ = B₀ = {0}). Hence

3^k(C₃ + (4^m/3^k)C₄) = 3^kC₃ + 4^mC₄ = (A_k + B_m) + (C₃ + C₄).

A_k + B_m is a finite set of integers, and C₃ + C₄ ⊂ [0, ½] + [0, ⅓] = [0, 5/6]. So the translates of C₃ + C₄ by different elements of A_k + B_m are disjoint, and the measure of the right side is #(A_k + B_m)·Leb(C₃ + C₄). Divide by 3^k. ∎

## 7. Tests (none is used in a proof)

- Formula for F_b and the constant in Proposition 1: |μ̂_{1/b}(n/2)|², computed from the 2¹² points of level 12, agrees with the finite product to 5·10^{−16} (b = 2, …, 6, five values of n); Σ_{n≤4000}F₂(n)² = 0.16666667.
- Lemma 1: the finite products integrate to exactly (2b^n/(b−1))2^{−n} (b = 3, 4, 5, n ≤ 4). G_b(R)/(2bR^{1−d_b}) ≤ 0.25 for b = 2, …, 7 and R ∈ {1, 1.5, 10, 10², 10³, 10⁴}.
- Step 1 of Theorem C, [λ₀, λ₁] = [1, 2], pairs (3,4), (3,5), (3,6), (3,3): the mean over λ of the shell 2^k < |ξ| ≤ 2^{k+1}, multiplied by 2^{δk}, lies in [0.005, 0.11] for k ≤ 12 (the bound used in the proof is 16pqΛ).
- Proposition 2 for p = 2: the counterexample above, |μ̂_{1/4}(2^{n+1}·4/3)| = 0.692629 for odd n ≤ 15.
- Proposition 4 with exact rational numbers: for 0 ≤ k, m ≤ 3 the measure of the level-(4+k, 3+m) approximation of C₃ + (4^m/3^k)C₄ equals 3^{−k}#(A_k + B_m) times the measure of the level-(4,3) approximation of C₃ + C₄ (0.8110).
- (5.2)(i): 3000 random finitely supported examples, the quotient of the two sides is at most 0.24.
- Illustration of the nested intervals (sampled means, no error control): for (3,4) and [1, 2] they led to λ ≈ 1.8877, where I_{65536} ≈ 0.55 (I_{65536}(1) ≈ 0.95).

## 8. Black boxes and literature (searched 22 December, 00:24–00:36 PT, after the proofs were written)

**Black boxes.** Compared with P. Shmerkin, arXiv:1303.3992v2 (Geom. Funct. Anal. 24 (2014)): Lemma 2.1(1) and Theorem 3.2 are quoted correctly (dim₂ is the lower correlation dimension). Theorem 3.2 is taken there from F. Nazarov, Y. Peres, P. Shmerkin, arXiv:0905.3850 (Theorem 1.1, systems of two maps), with the remark that the proof extends to homogeneous systems with "very minor changes". Section 5.2 does not depend on this.

**Theorem C.** For almost every λ this is the classical projection theorem. For {3,4}, {3,5}, {3,6} the exceptional λ even form a set of Hausdorff dimension 0 (P. Shmerkin, B. Solomyak, arXiv:1406.0204, Theorem D(ii), q = 2), but they contain a dense G_δ set (Nazarov–Peres–Shmerkin, Theorem 4.1). On a dense G_δ set of λ even Leb(C₃ + λC₄) = 0 (equivalently Leb(C_{1/3} + λ′C_{1/4}) = 0 for λ′ = 2λ/3): anonymous preprint of 7 December 2026 (https://aixiv.online/pdf/2612.02339; it credits a preprint of J. Branch of 1 December 2026, which I did not see). Its short argument was checked: if |λ3^n − 4^m| → 0 along a sequence, then 3^n(C₃ + λC₄) ⊂ C₃ + C₄ + ℤ + o(1) misses a fixed interval modulo 1, so C₃ + λC₄ has measure zero. The step from "almost every" to a computable number is a known principle: a Schnorr null set misses a computable point (Schnorr 1970/71; J. Rute, arXiv:1812.03375, Proposition 4), and because of Step 1 λ ↦ I(λ) is an integral test for Schnorr randomness (K. Miyabe, *An integral test for Schnorr randomness and its applications*, 2012). I did not find Theorem C in print, nor any explicit λ for independent bases. For equal bases explicit λ are known: for p = q = 3 every algebraic irrational λ > 0 works (K. Jiang, L. Xi, arXiv:2612.30267, Theorem 1.2). The Diophantine projection theorem of X. Jin and T. Sahlsten (arXiv:2611.12607) does not apply to two homogeneous systems (their Remark 1.4).

**Propositions.** Proposition 1 is standard. The device of Proposition 2 (testing at powers of the base) is standard, for example in Nazarov–Peres–Shmerkin, Theorem 4.1, and in Jiang–Xi before their Proposition 3.5. Related: for multiplicatively independent p, q ≥ 3 and algebraic λ > 0, ν̂^λ(ξ) → 0 as |ξ| → ∞ (K. D. Nguyen, arXiv:2604.18875, Theorem 1.6), without a rate; Proposition 2 asks for a power rate along one sequence. Proposition 2′ is the splitting method of Shmerkin's Theorem 1.3 with an explicit period. **Proposition 4 is not new:** it is Theorem 3.7(ii) of the web article *A Moving Target for Erdős Problem 125* (first published 23 September 2026, https://mrly.net/research/papers/erdos-125-upper-density/), with the same proof. That article also has an averaged energy bound, ∫_1^4‖dρ_τ/dx‖₂²dτ ≤ 190 for the law ρ_τ of a + τb, where a ∈ C₃ and b ∈ C₄ are random points with independent fair digits (Theorems 3.5 and 3.7(i)), but no computable τ.
