Curated by Paata Ivanisvili

# N063 (iii), the Ginibre process: an invariant perfect matching with √πZ² with tails C exp(−cR⁴)

Constructor A. Monday 21 December 2026, started 17:41 PT. Status: **written proof, not yet audited**; ledger in Section 12.

## 0. Statements

**Setting.** Λ = √π(Z+iZ) ⊂ C; m is the Lebesgue measure on C; D(z,r) is the closed disc. 𝒢 is the infinite Ginibre process, the determinantal process on C with
kernel K(z,w) = π^{−1}exp(z w̄ − |z|²/2 − |w|²/2) with respect to m (intensity 1/π). For a function ψ on C put X_ψ = Σ_{a∈𝒢}ψ(a). P is the probability and 𝔼 the expectation (the letter E is reserved for the electric field of Section 3). C, c > 0 denote absolute constants that may change from line to line.

> **Theorem 1.** On a suitable probability space there are a Ginibre process 𝒢 and a field ξ = (ξ_λ)_{λ∈Λ} of complex random variables such that
> (a) almost surely λ ↦ λ+ξ_λ is a bijection of Λ onto 𝒢;
> (b) the law of (𝒢,ξ) is invariant under the shifts of Λ: for every ω∈Λ the pair (𝒢+ω, (ξ_{λ−ω})_{λ∈Λ}) has the law of (𝒢,ξ);
> (c) P{|ξ_λ| > R} ≤ C e^{−cR⁴} for all λ∈Λ and R ≥ 0.
> More precisely, ξ is a measurable function of (𝒢,Θ,τ), where Θ is uniform on [0,1), τ = (τ_λ)_{λ∈Λ} is an i.i.d. family of uniform variables on [0,1], and 𝒢, Θ, τ are independent.
>
> **Corollary 2 (transportation).** Let Q_λ be the half-open square with centre λ and area π (1.1) and T(z) = λ+ξ_λ for z∈Q_λ. Then m(T^{−1}{a}) = π for every a∈𝒢, and
> sup_{z∈C}P{|T(z)−z| > R} ≤ C e^{−cR⁴}, R ≥ 0. After an independent uniform random shift of the picture the law of the pair (process, transportation) is invariant under all translations of C.
>
> **Proposition 3 (the order R⁴ is optimal).** For every field ξ with (a): P{|ξ_0| > R} ≥ P{𝒢∩D(0,R) = ∅} ≥ c e^{−4R⁴}, R ≥ 0.
>
> **Theorem 4 (what is used about 𝒢).** Let 𝒫 be a translation-invariant simple point process on C of intensity 1/π. Assume that there is a constant C_0 such that
> log 𝔼 exp(t(X_ψ−𝔼X_ψ)) ≤ C_0A²t² for all t∈R, whenever ψ∈C_c^∞(C) is real, supported in a disc of radius ℓ ≥ 1, |ψ| ≤ A and ℓ²|Δψ| ≤ A.
> Then the statements of Theorem 1 and Corollary 2 hold for 𝒫 in place of 𝒢, with C, c depending only on C_0.

This answers part (iii) of N063 for the Ginibre process (the question of Nazarov and Sodin in [NS10], Section 2.1, repeated by Elboim, Spinka and Yakir in [ESY26], Section 4.2).

**What is not claimed.** (1) No constant is optimized; the hole probability is exp(−(1/4+o(1))R⁴) and we do not reach 1/4. (2) ξ uses extra randomness (Θ,τ); a matching that is a function of 𝒢 alone is
not claimed. (3) Nothing is said about the decay of correlations of ξ.

**Idea.** Let E(x) = lim_{R→∞}Σ_{a∈𝒢}χ_0((x−a)/R)/(x−a), χ_0 a smooth radial cut-off; this is the electric field of 𝒢 and of the neutralizing background (formally Σ_{a∈𝒢}1/(x−a) − x̄, if the points are summed in discs around 0; for the summation around x the background gives 0). It is a stationary field (Section 3). Its flux f through the sides of the squares Q_λ is a flow on Λ with divergence
#(𝒢∩Q_λ)−1. As m(Q_λ) = π, the flux through a closed lattice curve is an integer; so f is the gradient of a function with values in R/Z, and f can be rounded to an *integer* flow g with |g−f| < 1 at no cost (Section 5). Linear statistics
of 𝒢 are sub-Gaussian at every scale, for *all* deviations (Section 2); this gives directly that ∫_{D(0,L)}|E|dm exceeds κL³ only with probability C_κe^{−c_κL⁴} (Section 4). The rest is deterministic, as for the zeros of the Gaussian entire function (GEF):
blocks of random size ℛ, P{ℛ>t} ≤ Ce^{−ct⁴}, exchange their surplus points as prescribed by g and are then matched inside (Sections 6–8).

**Relation to the report on the GEF zeros** (`targets/weakly-correlated-lattice/constructor_A.md`, called [GEF] below): Section 10 lists which lemma is used unchanged and which one is replaced. All steps are written out here, so [GEF] is not needed for reading.

---

## 1. Preliminaries

**1.1. Notation.** Q = [−√π/2,√π/2)², Q_λ = λ+Q (area π; the Q_λ, λ∈Λ, tile C). 𝔾 = ∪_λ∂Q_λ is the grid, Λ* = Λ+√π(1+i)/2 the set of its vertices; μ~ν means |μ−ν| = √π (nearest neighbours). Since the squares are disjoint, of area π and of circumradius √(π/2) < 1.26,

(1.1) (r−√(π/2))_+² ≤ #(Λ∩D(z,r)) ≤ (r+√(π/2))² for z∈C, r ≥ 0.

ρ is a fixed radial C^∞ probability density with support in D(0,1), ρ_ε(z) = ε^{−2}ρ(z/ε). χ_0: C → [0,1] is a fixed radial C^∞ function, χ_0 = 1 on D(0,1), χ_0 = 0 outside D(0,2), and χ_R(z) = χ_0(z/R).
For a function φ with compact support, (φ∗𝒢)(x) := Σ_{a∈𝒢}φ(x−a) = X_{φ(x−·)}.

**1.2. Standard facts on 𝒢.** (i) *Invariance.* K(z+w,z'+w) = e^{i Im(z w̄)}K(z,z')e^{−i Im(z'w̄)}; so all determinants det(K(x_i,x_j)), and the law of 𝒢, are invariant under all translations of C.
(ii) The correlation functions satisfy 0 ≤ ρ_n(x_1,…,x_n) = det(K(x_i,x_j)) ≤ ∏K(x_i,x_i) = π^{−n} (Hadamard). 𝔼X_ψ = π^{−1}∫ψdm. Almost surely 𝒢 is locally finite, simple, and 𝒢∩𝔾 = ∅ (since m(𝔾) = 0).
(iii) *Finite N.* Let 𝒢_N be the point process {z_1,…,z_N} with joint density const·∏_{i<j}|z_i−z_j|²∏_ie^{−|z_i|²}. It is determinantal with the kernel K_N(z,w) = π^{−1}Σ_{k<N}(z w̄)^k/k!·e^{−|z|²/2−|w|²/2}. For every bounded Borel φ with compact support

(1.2) 𝔼∏_{a∈𝒢_N}(1+φ(a)) → 𝔼∏_{a∈𝒢}(1+φ(a)), N → ∞.

*Proof.* Both sides are of the form Σ_{n≥0}(1/n!)∫∏φ(x_i)·det(K_•(x_i,x_j))dm^n, K_• = K_N or K; the determinants are in [0,π^{−n}] by Hadamard's inequality (K_N(x,x) ≤ 1/π), so the series and integrals converge absolutely, uniformly in N, and K_N → K pointwise. Dominated convergence. ∎
With φ = e^ψ−1 we get 𝔼e^{X_ψ(𝒢_N)} → 𝔼e^{X_ψ(𝒢)} for bounded real Borel ψ with compact support.

(iv) *Kostlan's theorem.* Let γ_k, k ≥ 1, be independent, γ_k with the Gamma density s^{k−1}e^{−s}/(k−1)! on (0,∞). For bounded *radial* Borel φ ≥ −1 with compact support, φ(z) = φ(|z|),

(1.3) 𝔼∏_{a∈𝒢}(1+φ(a)) = ∏_{k≥1}𝔼(1+φ(√γ_k)).

*Proof.* For 𝒢_N the left side is, by Andréief's identity, the determinant of the matrix (∫(1+φ)z^j z̄^ke^{−|z|²}dm/(π√(j!k!)))_{0≤j,k<N}. For radial φ this matrix is diagonal with the entries 𝔼(1+φ(√γ_{k+1})), because |z|² has the density s^k e^{−s}/k! under |z|^{2k}e^{−|z|²}dm/(πk!). Let N → ∞ and use (1.2) (the product converges since Σ_kP{√γ_k∈supp φ} < ∞). ∎

## 2. Linear statistics are sub-Gaussian at every scale and for all deviations

**Lemma 2.1.** Let q∈C²(C) be real, b > 0 and Δq ≤ 4b. Then |f(z_0)|²e^{−q(z_0)} ≤ (b/π)∫_C|f|²e^{−q}dm for every entire function f and every z_0∈C.

*Proof.* We may assume f(z_0) ≠ 0. Let ⟨·⟩_r be the mean over the circle |z−z_0| = r. The function q−b|z−z_0|² is superharmonic, so ⟨q⟩_r ≤ q(z_0)+br². As log|f|² is subharmonic, Jensen's inequality gives
⟨|f|²e^{−q}⟩_r = ⟨exp(log|f|²−q)⟩_r ≥ exp(⟨log|f|²⟩_r−⟨q⟩_r) ≥ |f(z_0)|²e^{−q(z_0)}e^{−br²}. Multiply by 2πr and integrate over r∈(0,∞): ∫|f|²e^{−q}dm ≥ |f(z_0)|²e^{−q(z_0)}·π/b. ∎

**Lemma 2.2 (upper tail for ψ ≥ 0).** Let ψ∈C²_c(C), ψ ≥ 0, and N_ψ := sup_C(−Δψ)^+. Then for all t ≥ 0

(2.1) log 𝔼 e^{t(X_ψ−𝔼X_ψ)} ≤ (N_ψ/8π)·(∫ψdm)·t².

*Proof.* Let q_t = |z|²−tψ and D_N(t) = ∫_{C^N}∏_{i<j}|z_i−z_j|²∏_ie^{−q_t(z_i)}dm^N. Then 𝔼e^{tX_ψ(𝒢_N)} = D_N(t)/D_N(0). As ψ is bounded we may differentiate under the integral: (d/dt)log D_N(t) is the expectation of Σψ(z_i) for the ensemble with weight e^{−q_t}, that is
∫ψ(z)B_{N,t}(z)dm(z), where B_{N,t}(z) = Σ_{j<N}|p_j(z)|²e^{−q_t(z)} is its one-point function, p_0,…,p_{N−1} an orthonormal basis of the space 𝒫_N of polynomials of degree < N in L²(e^{−q_t}dm). It is classical that B_{N,t}(z) = max{|f(z)|²e^{−q_t(z)} : f∈𝒫_N, ∫|f|²e^{−q_t}dm ≤ 1}.
Now Δq_t = 4−tΔψ ≤ 4+tN_ψ = 4b with b = 1+tN_ψ/4. By Lemma 2.1, B_{N,t} ≤ b/π. Since ψ ≥ 0, (d/dt)log D_N(t) ≤ π^{−1}(1+tN_ψ/4)∫ψdm, and after integration log 𝔼e^{tX_ψ(𝒢_N)} ≤ π^{−1}(t+N_ψt²/8)∫ψdm. Let N → ∞ (1.2) and use 𝔼X_ψ = π^{−1}∫ψdm. ∎

**Lemma 2.3 (lower tail for radial cut-offs).** There is an absolute constant C_1 such that for all ℓ > 0, z_0∈C and t ≥ 0

(2.2) log 𝔼 e^{−t(X_χ−𝔼X_χ)} ≤ C_1t², χ = χ_ℓ(·−z_0).

*Proof.* By translation invariance z_0 = 0. By (1.3) with 1+φ = e^{−tχ}, 𝔼e^{−tX_χ} = ∏_k𝔼e^{−tY_k}, Y_k := χ_ℓ(√γ_k)∈[0,1]; and 𝔼X_χ = π^{−1}∫χdm = Σ_k𝔼Y_k, because Σ_ks^{k−1}e^{−s}/(k−1)! = 1. So the left side of (2.2) is Σ_kΛ_k(t), Λ_k(t) = log 𝔼e^{−t(Y_k−𝔼Y_k)}.

*k ≤ 16ℓ².* The variable r_k = √γ_k has the density 2r^{2k−1}e^{−r²}/(k−1)! = e^{−V} on (0,∞) with V'' = 2+(2k−1)/r² ≥ 2. *Claim:* r_k = T(G) with G ~ N(0,1/2) and an increasing 1-Lipschitz function T. Let J(p), J_0(p), p∈(0,1), be the values of the densities of r_k and of G at their p-quantiles x(p), x_0(p).
Both are continuous on [0,1] with value 0 at 0 and 1 (2k−1 ≥ 1). As x' = 1/J, we get J' = −V'(x), J'' = −V''(x)/J ≤ −2/J, and likewise J_0'' = −2/J_0. If J < J_0 somewhere, then J−J_0 has a negative minimum at some p∈(0,1), where 0 ≤ J''−J_0'' ≤ −2/J+2/J_0 < 0, a contradiction. So J ≥ J_0,
and the increasing map T with T(x_0(p)) = x(p) has T' = J_0/J ≤ 1. So Y_k is a function of G with Lipschitz constant ≤ c_1/ℓ, c_1 := sup|∇χ_0|, and Gaussian concentration (log 𝔼e^{s(H(G)−𝔼H(G))} ≤ s²Lip(H)²/4 for G ~ N(0,1/2)) gives Λ_k(t) ≤ c_1²t²/(4ℓ²). There are at most 16ℓ² such k, so together they contribute at most 4c_1²t².

*k > 16ℓ².* As e^{−x} ≤ 1−x+x²/2 for x ≥ 0, 𝔼e^{−tY_k} ≤ 1−t𝔼Y_k+t²𝔼Y_k²/2 ≤ exp(−t𝔼Y_k+t²𝔼Y_k²/2); so Λ_k(t) ≤ (t²/2)𝔼Y_k² ≤ (t²/2)P{γ_k < 4ℓ²} ≤ (t²/2)P{γ_k ≤ k/4}. By Chernoff's bound

(2.3) P{γ_k ≤ k/4} ≤ e^{3k/4}𝔼e^{−3γ_k} = e^{3k/4}4^{−k} ≤ e^{−k/2}.

So these k contribute at most (t²/2)Σ_{k≥1}e^{−k/2} ≤ t². Hence (2.2) with C_1 = 4c_1²+1. ∎

**Proposition 2.4.** There is an absolute constant C_0 with the following property. Let ψ∈C²_c(C) be real, supported in a disc of radius ℓ > 0, |ψ| ≤ A and ℓ²|Δψ| ≤ A (we say: ψ is *of scale ℓ and size A*). Then for all t∈R and s ≥ 0

(2.4) log 𝔼 e^{t(X_ψ−𝔼X_ψ)} ≤ C_0A²t², P{|X_ψ−𝔼X_ψ| ≥ s} ≤ 2exp(−s²/(4C_0A²)), Var X_ψ ≤ 2C_0A².

*Proof.* By homogeneity A = 1; replacing ψ by −ψ we may assume t ≥ 0. Let supp ψ ⊂ D(z_0,ℓ), χ = χ_ℓ(·−z_0) and ψ_1 = ψ+χ. Then ψ_1 ≥ 0 (χ = 1 on supp ψ), ∫ψ_1dm ≤ πℓ²+4πℓ² = 5πℓ², −Δψ_1 ≤ (1+c_2)ℓ^{−2} with c_2 := sup|Δχ_0|. By the Cauchy–Schwarz inequality, (2.1) and (2.2),
log 𝔼e^{t(X_ψ−𝔼X_ψ)} ≤ ½log 𝔼e^{2t(X_{ψ_1}−𝔼X_{ψ_1})}+½log 𝔼e^{−2t(X_χ−𝔼X_χ)} ≤ ½·(5(1+c_2)/8)·4t²+½·C_1·4t² ≤ C_0t², C_0 := 2(1+c_2+C_1).
The tail follows by Markov's inequality with t = ±s/(2C_0A²); the variance bound by comparing the terms of order t² as t → 0. ∎

*Remark.* The point is that (2.4) holds for all s, in particular for s ≈ ℓ², where it gives e^{−cℓ⁴}, and that C_0 does not depend on ℓ. For complex ψ we apply (2.4) to the real and to the imaginary part.

## 3. The electric field

Let Φ(w) = 1/w and Φ_R = χ_RΦ, so Φ_R(w) = R^{−1}Φ_1(w/R). For a locally finite configuration put E_R(x) = (Φ_R∗𝒢)(x) = Σ_{a∈𝒢}χ_R(x−a)/(x−a). It is in L¹_loc(C) and smooth on C∖𝒢.

**Lemma 3.1.** There is an event Ω_0 with P(Ω_0) = 1, invariant under the shifts 𝒢 ↦ 𝒢+ω, ω∈Λ, on which the following holds.
(i) 𝒢 is locally finite and simple, and 𝒢∩𝔾 = ∅.
(ii) The C^∞ functions E_{2^k}−E_1 converge, as k → ∞, uniformly on compact sets. Put E := E_1+lim_k(E_{2^k}−E_1); so E∈L¹_loc(C), E is continuous on C∖𝒢, and E_{2^k} → E in L¹_loc(C).
(iii) ∂̄E = πΣ_{a∈𝒢}δ_a−1 in the sense of distributions. Consequently, 𝓔(x) := E(x)+x̄ is a meromorphic function on C; its poles are the points of 𝒢, they are simple and have residue 1.
(iv) E[𝒢+ω](x+ω) = E[𝒢](x) for ω∈Λ, x∉𝒢.

*Proof.* (i) is in 1.2. (ii) Let φ_k = Φ_{2^{k+1}}−Φ_{2^k}, k ≥ 0. Then φ_k(w) = 2^{−k}φ_0(2^{−k}w), φ_0∈C_c^∞(C), supp φ_k ⊂ {2^k ≤ |w| ≤ 2^{k+2}}, |∂^αφ_k| ≤ C_α2^{−k(1+|α|)}. So for |α| ≤ 2 (real and imaginary parts of) ∂^αφ_k(x−·) are of scale 2^{k+2} and size C2^{−k(1+|α|)} ≤ C2^{−k}.
Let D_k = E_{2^{k+1}}−E_{2^k} = φ_k∗𝒢. The mean of ∂^αD_k(x) is π^{−1}∫∂^αφ_kdm = 0 (for α = 0 because φ_k is odd). By (2.4), 𝔼|∂^αD_k(x)|² ≤ C4^{−k} for all x and |α| ≤ 2. Hence 𝔼‖D_k‖²_{W^{2,2}(D)} ≤ C_D4^{−k} for every disc D; by the Sobolev embedding W^{2,2}(D) ⊂ C(D) we get 𝔼 sup_D|D_k| ≤ C_D2^{−k}, so Σ_ksup_D|D_k| < ∞ a.s.
(iii) ∂̄(1/w) = πδ_0, so ∂̄Φ_R = πδ_0+θ_R with θ_R = Φ·∂̄χ_R∈C_c^∞, θ_R(w) = R^{−2}θ_1(w/R), supp θ_R ⊂ D(0,2R). Integration gives 0 = π+∫θ_Rdm. Hence ∂̄E_R = πΣ_{a}δ_a+θ_R∗𝒢, and 𝔼(θ_R∗𝒢)(x) = π^{−1}∫θ_Rdm = −1. As θ_R(x−·) is of scale 2R and size CR^{−2}, (2.4) gives 𝔼|(θ_R∗𝒢)(x)+1|² ≤ CR^{−4}.
So Σ_k𝔼∫_D|θ_{2^k}∗𝒢+1|²dm < ∞ for every disc D, and a.s. θ_{2^k}∗𝒢 → −1 in L²(D). As E_{2^k} → E in L¹_loc, ∂̄E_{2^k} → ∂̄E in the sense of distributions; this proves the formula for ∂̄E. In the interior of a disc D the distribution E+x̄−Σ_{a∈𝒢∩D}1/(x−a) is annihilated by ∂̄; by Weyl's lemma it is a holomorphic function, first a.e., and then, by continuity, on D∖𝒢.
(iv) E_R[𝒢+ω](x+ω) = E_R[𝒢](x) by definition. Let Ω_0 be the event that (i), (ii) and the formula in (iii) hold; it is invariant under the shifts of Λ. ∎

## 4. The field is small on large scales

**Lemma 4.1.** There is an absolute c_3 > 0 such that 𝔼 exp(c_3ε²|(E∗ρ_ε)(x)|²) ≤ 2 for all x∈C and all ε = 2^j, j = 0,1,2,….

*Proof.* For k > j, Φ_{2^k} = Φ_ε+Σ_{i=j}^{k−1}φ_i (φ_i as in the proof of Lemma 3.1), so (E_{2^k}∗ρ_ε)(x) = ((Φ_ε∗ρ_ε)∗𝒢)(x)+Σ_{i=j}^{k−1}((φ_i∗ρ_ε)∗𝒢)(x). We have (Φ_ε∗ρ_ε)(w) = ε^{−1}(Φ_1∗ρ)(w/ε), Φ_1∗ρ∈C_c^∞, with support in D(0,3); so this function is of scale 3ε and size C/ε. The function φ_i∗ρ_ε, i ≥ j, has its support
in D(0,2^{i+2}+ε) ⊂ D(0,2^{i+3}), |φ_i∗ρ_ε| ≤ sup|φ_i| ≤ C2^{−i}, |Δ(φ_i∗ρ_ε)| ≤ sup|Δφ_i| ≤ C2^{−3i}; so it is of scale 2^{i+3} and size C2^{−i}. All these functions are odd, so the corresponding linear statistics have mean 0. Let Z_1,…,Z_n be the real parts of these linear statistics, of sizes A_1,…,A_n, S = ΣA_i ≤ C/ε+Σ_{i≥j}C2^{−i} ≤ C'/ε.
By Hölder's inequality with the exponents p_i = S/A_i and (2.4), log 𝔼e^{tΣZ_i} ≤ Σ_ip_i^{−1}·C_0A_i²p_i²t² = C_0S²t² ≤ C_4t²/ε² for t∈R. For k → ∞ (E_{2^k}∗ρ_ε)(x) → (E∗ρ_ε)(x) a.s. by Lemma 3.1(ii); by Fatou's lemma Z := Re(E∗ρ_ε)(x) satisfies 𝔼e^{tZ} ≤ e^{C_4t²/ε²}, and so does the imaginary part Z'.
Let G be a standard normal variable independent of 𝒢. With α = ε²/(8C_4): 𝔼e^{αZ²} = 𝔼e^{√(2α)GZ} ≤ 𝔼e^{2αC_4G²/ε²} = 𝔼e^{G²/4} = √2, likewise for Z'. By the Cauchy–Schwarz inequality 𝔼e^{(α/2)(Z²+Z'²)} ≤ √2. So c_3 = 1/(16C_4). ∎

**Lemma 4.2.** P{#(𝒢∩D(z,3L)) > 40L²} ≤ 2e^{−cL⁴} for all z∈C, L ≥ 1.
*Proof.* Let ψ = χ_{3L}(·−z), of scale 6L and size C. Then #(𝒢∩D(z,3L)) ≤ X_ψ and 𝔼X_ψ ≤ π^{−1}·π(6L)² = 36L². Use (2.4) with s = 4L². ∎

**Lemma 4.3.** For every η∈(0,1] there is c_η > 0 such that for all z∈C and L ≥ 2/η

P{ ∫_{D(z,2L)}|E|dm > 520ηL³ } ≤ 4e^{−c_ηL⁴}.

*Proof.* Let ε = 2^j be the power of 2 with ηL/2 < ε ≤ ηL; so ε > 1 and ε ≤ L. We write E = E∗ρ_ε+(E−E∗ρ_ε).

*The local part.* Let k_ε = Φ−Φ∗ρ_ε. By the mean value property of 1/w, (Φ∗ρ_ε)(w) = 1/w for |w| ≥ ε; so k_ε = 0 outside D(0,ε). Moreover k_ε is odd, so ∫k_εdm = 0, and ∫|k_ε|dm ≤ 2sup_v∫_{D(0,ε)}|w−v|^{−1}dm(w) = 4πε. As ∂̄k_ε = π(δ_0−ρ_ε) and k_ε has compact support, Lemma 3.1(iii) gives
π(E−E∗ρ_ε) = (∂̄k_ε)∗E = k_ε∗∂̄E = πΣ_{a∈𝒢}k_ε(·−a)−∫k_εdm = πΣ_{a∈𝒢}k_ε(·−a) a.e.
Hence ∫_{D(z,2L)}|E−E∗ρ_ε|dm ≤ 4πε·#(𝒢∩D(z,2L+ε)) ≤ 4πηL·#(𝒢∩D(z,3L)), and by Lemma 4.2 this is at most 160πηL³ outside an event of probability ≤ 2e^{−cL⁴}.

*The smooth part.* Let D = D(z,2L), m(D) = 4πL². By Jensen's inequality for the convex function exp, Fubini's theorem and Lemma 4.1,
𝔼 exp(c_3ε²·m(D)^{−1}∫_D|E∗ρ_ε|²dm) ≤ m(D)^{−1}∫_D𝔼 exp(c_3ε²|(E∗ρ_ε)(x)|²)dm(x) ≤ 2.
So by Markov's inequality m(D)^{−1}∫_D|E∗ρ_ε|²dm ≤ η²L² outside an event of probability at most 2exp(−c_3ε²η²L²) ≤ 2exp(−c_3η⁴L⁴/4), and then, by the Cauchy–Schwarz inequality, ∫_D|E∗ρ_ε|dm ≤ 4πL²·ηL = 4πηL³. Finally 164π < 520. ∎

*Remark.* No logarithm is lost: the field is averaged over the scale ηL, and a deviation of size ηL of an average over the scale ηL costs exp(−c(ηL)²(ηL)²).

## 5. The integer flow and its invariance

We work on Ω_0; in particular E is continuous on the grid 𝔾. For a path Γ that consists of (oriented) sides of the grid put I(Γ) = (1/2π)Im∫_ΓE(z)dz. n(λ) := #(𝒢∩Q_λ).

(5.1) I(∂Q_λ) = n(λ)−1 for every λ (∂Q_λ positively oriented), and I(Γ)∈Z for every closed path Γ of sides.

*Proof.* E(z) = 𝓔(z)−z̄. By Lemma 3.1(iii) and the residue theorem ∮_{∂Q_λ}𝓔dz = 2πi n(λ), and ∮_{∂Q_λ}z̄dz = 2i·m(Q_λ) = 2πi by Green's formula. This is the first statement. Every closed path of sides is, as a 1-cycle, an integer combination of the cycles ∂Q_λ; so the second statement follows. ∎ (Here the area m(Q_λ) = π is essential.)

**The flow f.** For λ~μ let [v_1,v_2] be the common side of Q_λ and Q_μ, oriented as a part of the positively oriented ∂Q_λ; v_1,v_2∈Λ*. Put f(λ→μ) = I([v_1,v_2]).

**The potential h.** Let Θ be uniform on [0,1) and independent of 𝒢, v_0 := √π(1+i)/2∈Λ*. For v∈Λ* let h(v)∈[0,1) be the number with h(v) ≡ Θ+I(Γ) mod 1, Γ a path of sides from v_0 to v. By (5.1) it does not depend on Γ. So

(5.2) h(v_0) = Θ and h(v_2)−h(v_1) ≡ I([v_1,v_2]) mod 1 for every side; h is the only function Λ* → [0,1) with these properties.

**The integer flow g.** g(λ→μ) := f(λ→μ)−h(v_2)+h(v_1), λ~μ.

**Lemma 5.1.** g(λ→μ)∈Z, g(μ→λ) = −g(λ→μ), |g−f| < 1, and

(5.3) Σ_{μ~λ}g(λ→μ) = n(λ)−1 for every λ∈Λ.

*Proof.* Integrality is (5.2); |h(v_2)−h(v_1)| < 1. For μ→λ the side has the opposite orientation, so f and the difference of h change sign. In the sum over the four sides of Q_λ the differences of h telescope to 0 and the f's add up to I(∂Q_λ). Use (5.1). ∎

**Lemma 5.2 (invariance).** For ω∈Λ, (𝒢+ω, h(·−ω)) has the law of (𝒢,h).

*Proof.* Write h = H(𝒢,Θ) for the function defined by (5.2). By Lemma 3.1(iv), I[𝒢+ω](Γ+ω) = I[𝒢](Γ). So h' := h(·−ω) satisfies h'(v_2)−h'(v_1) ≡ I[𝒢]([v_1−ω,v_2−ω]) = I[𝒢+ω]([v_1,v_2]) mod 1 for all sides. By the uniqueness in (5.2), h' = H(𝒢+ω,Θ') with Θ' = h'(v_0) = h(v_0−ω). Now
Θ' ≡ Θ+I[𝒢](Γ) mod 1 with a path Γ from v_0 to v_0−ω; so, conditionally on 𝒢, Θ' is uniform on [0,1). Hence Θ' is independent of 𝒢+ω, and (𝒢+ω,Θ') has the law of (𝒢,Θ), because 𝒢+ω has the law of 𝒢. Apply H. ∎

Let w(μ) = Σ_{ν~μ}|g(μ→ν)|.

**Lemma 5.3 (local bound).** w(μ) ≤ C_5(1+#(𝒢∩D(μ,10))+∫_{D(μ,10)}|E|dm) for all μ∈Λ, with an absolute C_5.

*Proof.* Let a_1,…,a_n be the points of 𝒢 in the open disc |z−μ| < 10. By Lemma 3.1(iii), G(z) := E(z)+z̄−μ̄−Σ_j(z−a_j)^{−1} is holomorphic in this disc. Let S be a side of Q_μ; |z−μ| < 2 on S. On S we have E = G−(z̄−μ̄)+Σ_j(z−a_j)^{−1}. Now Im∫_S(z−a_j)^{−1}dz is the increment of arg(z−a_j) along a segment that does not contain a_j, so its modulus is ≤ π;
|∫_S(z̄−μ̄)dz| ≤ 2√π; and |∫_SGdz| ≤ √π·max_S|G| ≤ √π(9π)^{−1}∫_{D(μ,5)}|G|dm by the mean value property on the discs D(z,3) ⊂ D(μ,5), z∈S. Finally ∫_{D(μ,5)}|G|dm ≤ ∫_{D(μ,5)}|E|dm+∫_{D(μ,5)}|z−μ|dm+10πn, as ∫_{D(μ,5)}|z−a|^{−1}dm ≤ 10π for every a.
So |f(μ→ν)| ≤ C(1+n+∫_{D(μ,5)}|E|dm), and |g| < |f|+1. ∎

**Lemma 5.4 (one-scale estimate).** For every κ∈(0,1] there are C_κ, c_κ > 0 such that for all λ∈Λ and L ≥ 1

P{ Σ_{μ∈Λ,|μ−λ|≤L}w(μ) > κL³ } ≤ C_κe^{−c_κL⁴}.

*Proof.* Let L ≥ 10. The discs D(μ,10), |μ−λ| ≤ L, lie in D(λ,2L), every point is in at most (10+1.26)² < 127 of them, and their number is at most (L+1.26)² ≤ 2L², by (1.1). By Lemma 5.3 Σ_{|μ−λ|≤L}w(μ) ≤ 127C_5(L²+#(𝒢∩D(λ,2L))+∫_{D(λ,2L)}|E|dm). For η∈(0,1], L ≥ 2/η and outside the events of Lemmas 4.2 and 4.3 this is at most
C_6(L²+ηL³) with an absolute C_6 ≥ 1. Take η = κ/(2C_6). For L ≥ L(κ) := max(10,2/η) we have C_6L² ≤ (κ/2)L³, so the sum is ≤ κL³. For L < L(κ) the lemma is trivial if C_κ is large. ∎

## 6. The random scale and a net

**6.1. The scale function.** Let κ_0∈(0,1] be the absolute constant fixed in (7.3), and 𝓛 = {2^j : j ≥ 5}. For μ∈Λ, L∈𝓛 let Bad(μ,L) be the event Σ_{μ'∈Λ,|μ'−μ|≤L}w(μ') > κ_0L³. For z∈Λ put

(6.1) ℛ(z) = sup( {32} ∪ {2L−|z−μ|/100 : μ∈Λ, L∈𝓛, Bad(μ,L)} ).

(6.2) ℛ ≥ 32; |ℛ(z)−ℛ(z')| ≤ |z−z'|/100 (when finite); if L∈𝓛 and L > ℛ(λ)/2, then Bad(λ,L) does not hold (otherwise ℛ(λ) ≥ 2L).

(6.3) P{ℛ(λ) > t} ≤ Ce^{−ct⁴} for all t ≥ 0, λ∈Λ.
*Proof.* Let t ≥ 32. If ℛ(λ) > t, then Bad(μ,L) holds for some μ, L with 2L−|λ−μ|/100 > t; so L > t/2 and |λ−μ| < 200L. By Lemma 5.4 and (1.1) the probability is at most Σ_{L∈𝓛,L>t/2}(200L+2)²C_{κ_0}e^{−c_{κ_0}L⁴} ≤ Ce^{−ct⁴}. For t < 32 enlarge C. ∎ (Only a union bound; no independence of distant regions is used.) So ℛ < ∞ on Λ a.s.

**6.2. The relation ≈.** For λ ≠ μ in Λ write λ≈μ if |λ−μ| ≤ ½max(ℛ(λ),ℛ(μ)). By (6.2), max(ℛ(λ),ℛ(μ)) ≤ min(ℛ(λ),ℛ(μ))+|λ−μ|/100, so |λ−μ|(1−1/200) ≤ ½min(ℛ(λ),ℛ(μ)) and

(6.4) λ≈μ implies |λ−μ| ≤ min(ℛ(λ),ℛ(μ)).

Let τ = (τ_λ)_{λ∈Λ} be i.i.d. uniform on [0,1], independent of (𝒢,Θ), hence of ℛ. A.s. the τ_λ are distinct.

**Lemma 6.1.** Almost surely there is no infinite chain λ_0≈λ_1≈λ_2≈… with τ_{λ_0} > τ_{λ_1} > τ_{λ_2} > ….

*Proof.* By (6.3), Σ_{λ∈Λ}P{ℛ(λ) > s(log(3+|λ|))^{1/4}} ≤ CΣ_λ(3+|λ|)^{−cs⁴} < ∞ if s is large. So by the Borel–Cantelli lemma K_0 := sup_{λ∈Λ}ℛ(λ)(log(3+|λ|))^{−1/4} is a.s. finite. K_0 is a function of (𝒢,Θ), and K_0 ≥ 1.
Fix λ_0∈Λ and condition on (𝒢,Θ). Let λ_0≈λ_1≈…≈λ_n. By (6.4), |λ_{i+1}−λ_i| ≤ ℛ(λ_i) ≤ K_0(log(3+|λ_i|))^{1/4} ≤ K_0(3+|λ_i|)^{1/2}. So b_i := (3+|λ_i|)^{1/2} satisfies b_{i+1}² ≤ b_i²+K_0b_i ≤ (b_i+K_0)², hence b_i ≤ b_0+nK_0 for i ≤ n. Given λ_i, i < n, the number of possible λ_{i+1} is by (1.1) at most
(ℛ(λ_i)+2)² ≤ 4ℛ(λ_i)² ≤ 4K_0²(2log(b_0+nK_0))^{1/2} =: q_n. So there are at most q_n^n chains λ_0≈…≈λ_n with distinct points that start at λ_0. For each of them the conditional probability of τ_{λ_0} > … > τ_{λ_n} is 1/(n+1)!, because τ is independent of (𝒢,Θ). So the conditional probability that a decreasing chain with n+1 points starts at λ_0 is at most
q_n^n/(n+1)! ≤ (eq_n/n)^n → 0 as n → ∞. Take the union over the countably many λ_0. ∎

**6.3. The net 𝒩.** By (6.4) each λ is in the relation ≈ to finitely many points. So by Lemma 6.1 and König's lemma, a.s. for each λ the tree of all decreasing chains that start at λ is finite. Hence the *greedy rule*

λ∈𝒩 if and only if no μ≈λ with τ_μ < τ_λ belongs to 𝒩

determines a set 𝒩 ⊂ Λ uniquely (recursion over the finite tree). No two points of 𝒩 are in the relation ≈, and:

(6.5) the discs D(c,ℛ(c)/4), c∈𝒩, are pairwise disjoint (|c−c'| > ½max(ℛ(c),ℛ(c')) ≥ ¼(ℛ(c)+ℛ(c')));

(6.6) for every λ∈Λ there is c∈𝒩 with |λ−c| ≤ ℛ(c) (c = λ if λ∈𝒩; otherwise there is c≈λ in 𝒩, and (6.4) applies).

## 7. Blocks

**7.1. Good radii.** For finite A ⊂ Λ let W(A) = Σ_{μ∈A,ν∉A,μ~ν}|g(μ→ν)|. Let c∈𝒩, R = ℛ(c), A_t = Λ∩D(c,t). For an edge {μ,ν} the set of the t with exactly one end point in A_t is an interval of length ||μ−c|−|ν−c|| ≤ √π; and if t ≤ 2R one end point is in D(c,2R). Hence ∫_0^{2R}W(A_t)dt ≤ √πΣ_{|μ−c|≤2R}w(μ).
Let L be the smallest element of 𝓛 with L ≥ 2R. As 2R ≥ 64, L < 4R; and L > R/2, so by (6.2) Bad(c,L) does not hold: Σ_{|μ−c|≤2R}w(μ) ≤ κ_0(4R)³. Consequently ∫_0^{2R}W(A_t)dt ≤ 64√π κ_0R³ ≤ 114κ_0R³, and there are s∈[R,2R] and t∈[R/8,R/4] with W(A_s) ≤ 114κ_0R² and W(A_t) ≤ 912κ_0R².
Let s(c) be the smallest minimiser of s ↦ W(A_s) in the finite set {R}∪([R,2R]∩{|μ−c| : μ∈Λ}) (on [R,2R] A_s takes only the values that belong to these s), and t(c) likewise for [R/8,R/4]. Put A(c) = Λ∩D(c,s(c)), a(c) = Λ∩D(c,t(c)). Then

(7.1) a(c) ⊂ A(c); W(A(c)), W(a(c)) ≤ 912κ_0ℛ(c)²; the sets a(c), c∈𝒩, are pairwise disjoint by (6.5); ∪_{c∈𝒩}A(c) = Λ by (6.6).

**7.2. The blocks.** The *owner* of λ∈Λ is the unique c∈𝒩 with λ∈a(c), if there is one; otherwise it is the c∈𝒩 with λ∈A(c) for which τ_c is smallest. (Only finitely many c∈𝒩 have λ∈A(c): then |λ−c| ≤ 2ℛ(c) ≤ 2ℛ(λ)+|λ−c|/50, so |λ−c| ≤ 2.1ℛ(λ).) Let B(c) be the set of the points with owner c.
The B(c), c∈𝒩, form a partition of Λ, and Λ∩D(c,ℛ(c)/8) ⊂ a(c) ⊂ B(c) ⊂ A(c) ⊂ D(c,2ℛ(c)).

(7.2) Call c, c'∈𝒩 *near* if |c−c'| ≤ 2ℛ(c)+2ℛ(c')+2. Then ℛ(c') ≤ 2ℛ(c) and ℛ(c) ≤ 2ℛ(c'), and for given c there are at most 3136 near c' (c included).
*Proof.* ℛ(c') ≤ ℛ(c)+|c−c'|/100 gives 0.98ℛ(c') ≤ 1.02ℛ(c)+0.02, so ℛ(c') ≤ 2ℛ(c); the relation is symmetric. The discs D(c',ℛ(c)/8) ⊂ D(c',ℛ(c')/4), c' near c, are disjoint and lie in D(c,7ℛ(c)), since 2ℛ(c)+4ℛ(c)+2+ℛ(c)/8 ≤ 7ℛ(c). Compare the areas: 56² = 3136. ∎

(7.3) W(B(c)) ≤ ½|B(c)| for all c∈𝒩, if κ_0 is a suitable absolute constant.
*Proof.* Let μ∈B(c), ν∉B(c), μ~ν. The owner of a point is determined by the family of those sets A(c'), a(c') that contain it (and by τ). So some A(c') or a(c') contains exactly one of μ, ν. For this c' one of μ, ν is in D(c',2ℛ(c')), and |μ−c| ≤ 2ℛ(c), |μ−ν| < 2; so c' is near c. By (7.1), (7.2)
W(B(c)) ≤ Σ_{c' near c}(W(A(c'))+W(a(c'))) ≤ 3136·2·912κ_0·(2ℛ(c))² =: C_7κ_0ℛ(c)². On the other hand, with r = ℛ(c)/8 ≥ 4, (1.1) gives |B(c)| ≥ #(Λ∩D(c,r)) ≥ (r−1.26)² ≥ r²/4 = ℛ(c)²/256. Take κ_0 = 1/(512C_7) (C_7 is a number that does not depend on κ_0). ∎

## 8. The matching. Proof of Theorem 1

**8.1. Exchange.** For c ≠ c' in 𝒩 let G(c→c') = Σ_{μ∈B(c),ν∈B(c'),μ~ν}g(μ→ν)∈Z. Then G(c'→c) = −G(c→c'). Summing (5.3) over μ∈B(c) (the edges inside B(c) cancel) we get, with n(B) := Σ_{μ∈B}n(μ),

(8.1) Σ_{c'}G(c→c') = n(B(c))−|B(c)|, Σ_{c'}|G(c→c')| ≤ W(B(c)) ≤ ½|B(c)|.

So the *export* X(c) := Σ_{c'}G(c→c')^+ satisfies X(c) ≤ ½|B(c)| ≤ |B(c)|+Σ_{c'}G(c→c') = n(B(c)).

Order the points of 𝒢 in ∪_{μ∈B(c)}Q_μ lexicographically (first by the real part, then by the imaginary part); these are the n(B(c)) points of the block c. Let c'_1,c'_2,… be the finitely many c' with G(c→c') > 0, in the order of increasing τ_{c'}. The first G(c→c'_1) points of the block c are sent to c'_1, the next G(c→c'_2) to c'_2, and so on; this is possible because X(c) ≤ n(B(c)). The other points stay.
After all exchanges c holds n(B(c))−Σ_{c'}G(c→c')^++Σ_{c'}G(c'→c)^+ = n(B(c))−Σ_{c'}G(c→c') = |B(c)| points.

**8.2. Matching.** Order the points held by c lexicographically and match the i-th of them with the i-th point of B(c) in the lexicographic order. This defines b: Λ → 𝒢. Every point of 𝒢 lies in exactly one Q_μ, so it belongs to exactly one block and is held by exactly one c after the exchange; and the blocks partition Λ. So **b is a bijection of Λ onto 𝒢**. Put ξ_λ = b(λ)−λ.

(8.2) |ξ_λ| ≤ 14ℛ(λ).
*Proof.* Let λ∈B(c), b(λ)∈Q_μ, μ∈B(c'). If c' ≠ c, then G(c'→c) > 0, so there are neighbours μ'∈B(c'), λ'∈B(c), and |c−c'| ≤ 2ℛ(c)+2ℛ(c')+√π: c' is near c. In both cases ℛ(c') ≤ 2ℛ(c) and
|λ−b(λ)| ≤ |λ−c|+|c−c'|+|c'−μ|+√(π/2) ≤ 4ℛ(c)+4ℛ(c')+4 ≤ 12ℛ(c)+4 ≤ 13ℛ(c). Finally ℛ(c) ≤ ℛ(λ)+2ℛ(c)/100, so ℛ(c) ≤ 1.03ℛ(λ). ∎

**8.3. Proof of Theorem 1.** (a) was shown in 8.2. (c) P{|ξ_λ| > R} ≤ P{ℛ(λ) > R/14} ≤ Ce^{−cR⁴} by (8.2) and (6.3).
(b) By construction ξ = Ξ(𝒢,h,τ) with a measurable map Ξ: the flow f is a function of 𝒢; g, w, Bad, ℛ are functions of (𝒢,h); 𝒩, the blocks, the exchange and b are functions of (𝒢,h,τ). (The exceptional null events – Ω_0 fails, ℛ = ∞ somewhere, two τ's coincide, there is an infinite decreasing chain – are invariant under the shifts of Λ; there we put ξ = 0.) Each of these rules commutes with the shifts by ω∈Λ (the grid, the relation ~, the distances and the lexicographic orders of Λ and of C are invariant under these shifts, and f[𝒢+ω](λ+ω→μ+ω) = f[𝒢](λ→μ)
by Lemma 3.1(iv)): Ξ(𝒢+ω,h(·−ω),τ_{·−ω})_λ = Ξ(𝒢,h,τ)_{λ−ω}. By Lemma 5.2, and as τ is i.i.d. and independent of (𝒢,h), the triple (𝒢+ω,h(·−ω),τ_{·−ω}) has the law of (𝒢,h,τ). So (𝒢+ω,(ξ_{λ−ω})_λ) has the law of (𝒢,ξ). ∎

**8.4. Proof of Theorem 4.** Sections 3–8 use only the following properties of 𝒢: translation invariance, intensity 1/π (so 𝔼X_ψ = π^{−1}∫ψdm and 𝒢∩𝔾 = ∅ a.s.), simplicity, and (2.4) for functions ψ∈C_c^∞ of a scale ℓ ≥ 1 (in Section 3: ℓ = 2^{k+2} and 2R with R = 2^k, k ≥ 0; in Section 4: ℓ = 3ε, 2^{i+3}, 6L with ε, L ≥ 1). ∎

## 9. Proofs of Corollary 2 and Proposition 3

**Corollary 2.** By (a), T^{−1}{a} is exactly one square Q_λ, of area π, for every a∈𝒢. For z∈Q_λ, |T(z)−z| ≤ |ξ_λ|+√(π/2); so the tail bound follows from (c) (enlarge C). Let U be uniform on Q and independent of (𝒢,ξ), 𝒢_U = 𝒢+U (again a Ginibre process), T_U(z) = U+T(z−U). For w∈C write U+w = U'+ω with U'∈Q, ω∈Λ; U' is uniform on Q. The translation by w maps
(𝒢_U,T_U) to the pair constructed from U' and from the shift by ω of (𝒢,ξ), and given U this shift has the law of (𝒢,ξ) by (b). So the law of (𝒢_U,T_U) is invariant under all translations. ∎

**Proposition 3.** As ξ_0 = 0+ξ_0∈𝒢, the event 𝒢∩D(0,R) = ∅ is contained in {|ξ_0| > R}. By (1.3) with φ = −1_{D(0,R)}, P{𝒢∩D(0,R) = ∅} = ∏_{k≥1}P{γ_k > R²}. For k ≤ 4R², P{γ_k > R²} ≥ P{γ_1 > R²} = e^{−R²}; these k contribute at least e^{−4R⁴}. For k > 4R², P{γ_k ≤ R²} ≤ P{γ_k ≤ k/4} ≤ e^{−k/2} by (2.3); these k contribute at least
∏_{k≥1}(1−e^{−k/2}) > 0. ∎ (The sharp order is exp(−(1/4+o(1))R⁴), see Section 11.)

## 10. Every change against the report [GEF]

| [GEF] | here | status |
|---|---|---|
| Section 1: F, white noise, the function σ, M = F/σ, (1.4)–(1.6) | not used | replaced by the field E, Section 3. Neither an entire function with zero set 𝒢 nor σ is needed: the role of \|σ\|e^{−\|z\|²/2} (periodicity) is played by m(Q_λ) = π in (5.1) |
| (2.1), Lemma 2.1: f = increments of (1/2π)arg M, h = (1/2π)Arg M(v) | Section 5: f = (1/2π)Im∫E dz, h by (5.2) | same proof. For the zeros of F in [GEF] the field is E(z) = F'(z)/F(z)−z̄ = 2∂U(z), and M'/M = E−(ζ(z)−z̄), ζ = σ'/σ; and ζ(z)−z̄ is the field of Λ itself, whose flux through each side is 0 by reflection symmetry; so it is the same flow |
| stationarity of (M,τ,β) from the noise, 1.4 | Lemma 5.2 | **new**: h is only defined up to a constant in R/Z; a uniform constant Θ gives the invariant law |
| Lemma 3.1 (local bound for w) | Lemma 5.3 | same proof, with E in place of ∇U |
| Lemma 3.2 (one-scale estimate), proved with Cauchy, Jensen, U = log\|F\|−\|z\|²/2 | Lemma 5.4, from Sections 2 and 4 | **replaced**: sub-Gaussian linear statistics instead of the independence of Taylor coefficients |
| Lemma 4.1 (joint tails of distant bad discs) | not used | was needed there for Lemma 7.1 |
| (4.1)–(4.3), scale ℛ | 6.1 | unchanged (needed only on Λ) |
| Lemma 7.1 (no infinite decreasing chains; quantitative, uses Lemma 4.1) | Lemma 6.1 | **replaced** by a soft argument: ℛ(λ) = O((log\|λ\|)^{1/4}) by Borel–Cantelli, so there are at most (C log^{1/2}n)^n chains of n steps, against the probability 1/(n+1)! of decreasing labels |
| 5.1–5.3, (5.1)–(5.6): net, radii, blocks | 6.2, 6.3, Section 7 | unchanged (same constants) |
| Section 6: exchange and matching, (6.2) | Section 8 | unchanged, except that the points are ordered lexicographically instead of by the labels β |
| Sections 7–10 (locality, decay of correlations, JLM law) | – | not used, not claimed |

*Why the greedy rule works here.* Its only probabilistic input is that decreasing chains are finite, and this needs only (6.3) for single points and the independence of τ from (𝒢,Θ). No decoupling of distant regions of 𝒢 is necessary. *Why the matching is invariant:* all rules commute with the shifts of Λ, and the law of the input (𝒢,h,τ) is invariant. So no averaging over boxes and no weak limit is needed.

## 11. Credit and literature

(Marked •: abstract or text looked at for this report or for [GEF] and the sheet N063. The others were not opened; their bibliographic data were compared with the DOI records or are those of the sheet N063.)

- *The question.* • F. Nazarov, M. Sodin, *Random complex zeroes and random nodal lines*, Proc. ICM 2010, vol. III, 1450–1484, arXiv:1003.4237 [NS10], Section 2.1, after Theorem 2.1. • D. Elboim, Y. Spinka, O. Yakir, *Optimal matchings of randomly perturbed lattices*, IMRN 2026, rnag034, arXiv:2506.16873 [ESY26]: optimal invariant matchings for i.i.d. perturbed lattices; in Section 4.2 they ask for this
  matching in the case of the Ginibre process: "Can one construct a translation invariant perfect matching which achieves this hole probability as a tail upper bound? We are not aware of any results in this direction in the literature." Theorem 1 gives the order R⁴ in the exponent (tail ≤ C·(hole probability)^c), not the constant.
- *Kostlan's theorem* (1.3): E. Kostlan, *On the spectra of Gaussian matrices*, Linear Algebra Appl. 162–164 (1992), 385–388; for determinantal processes in general see J. B. Hough, M. Krishnapur, Y. Peres, B. Virág, *Zeros of Gaussian Analytic Functions and Determinantal Point Processes*, AMS University Lecture Series 51 (2009).
- *Hole probability of the Ginibre process.* P{𝒢∩D(0,R) = ∅} = ∏_kP{γ_k > R²} = exp(−(1/4+o(1))R⁴): R. Grobe, F. Haake, H.-J. Sommers, Phys. Rev. Lett. 61 (1988), 1899–1902; P. J. Forrester, Phys. Lett. A 169 (1992), 21–24; T. Shirai, J. Stat. Phys. 123 (2006), 615–629, Theorem 1.1; the book of Hough, Krishnapur, Peres and Virág, Proposition 7.2.1 (the last two as quoted in the introduction of • K. Adhikari, N. K. Reddy, arXiv:1604.08363). The rough lower bound that is needed for Proposition 3 is proved in Section 9.
- *Deviation inequalities for linear statistics.* • R. J. Berman, *Sharp deviation inequalities for the 2D Coulomb gas and quantum Hall states, I*, arXiv:1906.08529 (Theorems 1.2 and 1.5): sharp sub-Gaussian inequalities for linear statistics of the N-particle 2D Coulomb gas, with the variance given by the Dirichlet norm; they are stated there as new also for the complex Ginibre ensemble. Proposition 2.4 is of the same kind, with a non-sharp constant and only for test functions of one scale;
  no novelty is claimed for it. A direct proof is given because the exponents in Berman's theorems contain an additive error term that depends on N, while we need a bound for the infinite process that is uniform in the scale ℓ, for all deviations. The proof is short: Lemma 2.1 is the well-known pointwise bound for weighted polynomials, Lemma 2.3 uses Kostlan's theorem and the one-dimensional case of Caffarelli's contraction theorem. For the central limit theorem and the variance: • B. Rider, B. Virág, *The noise in the circular law and the
  Gaussian free field*, IMRN 2007, rnm006, arXiv:math/0606663.
- *Local laws.* • S. Armstrong, S. Serfaty, *Local laws and rigidity for Coulomb gases at any temperature*, Ann. Probab. 49 (2021), 46–121, arXiv:1906.09848: exponential moments of the local energy at all scales for the Coulomb gas at any temperature; such bounds would give an alternative to Sections 2–4, and Theorem 4 suggests that the method extends to infinite-volume limits at other temperatures. This is not carried out and not claimed.
- *The field E.* The convergence of Σ_{|x−a|<r}1/(x−a) for the Ginibre process and its use as logarithmic derivative are due to H. Osada (• *Infinite-dimensional stochastic differential equations related to random matrices*, Probab. Theory Related Fields 153 (2012), 471–509, arXiv:1004.0301; the two ways of summation, in discs around x or around 0, correspond to the two forms of the equation there). Stationary electric fields and their relation to hyperuniformity and transport: • M. Huesmann, T. Leblé, arXiv:2404.18588.
- *Earlier result for the Ginibre process.* • R. Butez, S. Dallaporta, D. García-Zelada, *On the Wasserstein distance between a hyperuniform point process and its mean*, arXiv:2404.09549v4, Proposition 8: for every p ≥ 1 the Ginibre process is a lattice perturbed by a translation-invariant field of displacements with a finite p-th moment (p = 2: also R. Lachièze-Rey, D. Yogeshwaran, arXiv:2402.13705, and Huesmann–Leblé). After Proposition 8 they ask whether the displacements can be sub-exponential or sub-Gaussian. Theorem 1 gives one field ξ with the tail Ce^{−cR⁴}, so it answers this question as well.
- *Matching for the GEF zeros and the method of blocks:* [GEF] with the credits given there (M. Sodin, B. Tsirelson, *Random complex zeroes II, III*; F. Nazarov, M. Sodin, A. Volberg, GAFA 17 (2007); [ESY26] for adaptive partitions with local fluxes).
- *A removed manuscript.* An unrefereed repository manuscript of 15 December 2026 claimed translation-invariant matchings to the GEF zeros and to the Ginibre process with tails e^{−cr⁴}; the repository removed it on 18 December 2026 (sheet N063). It is not counted there as a proof and is not used here. When the proof in this file was written (first version, 17:54 PT), only the short descriptions of that manuscript in the sheet N063 and in [GEF], Section 11, were known to its author; a literature search made afterwards displayed the abstract and the first page. The proof in that manuscript was not read. Because of it
  no priority is claimed for the statement; to our knowledge no other proof is available.

## 12. Ledger

| statement | status |
|---|---|
| Lemmas 2.1–2.3, Proposition 2.4 (sub-Gaussian linear statistics) | proved here (known in similar form: Berman) |
| Lemma 3.1 (stationary field E, ∂̄E = πΣδ_a−1) | proved here (known in similar form: Osada) |
| Lemmas 4.1–4.3 (P{∫_{D(z,2L)}\|E\| > 520ηL³} ≤ 4e^{−c_ηL⁴}) | proved here |
| Lemmas 5.1–5.4 (integer flow, invariance, one-scale estimate) | proved here; 5.1, 5.3 as in [GEF] |
| 6.1–6.3, Lemma 6.1, Section 7, 8.1, 8.2 (blocks, matching) | proved here; as in [GEF] except Lemma 6.1 |
| Theorem 1, Corollary 2, Proposition 3, Theorem 4 | proved here |
| optimal constant in the exponent; matching as a function of 𝒢 alone; decay of correlations of ξ; other temperatures | not claimed |

Standard facts used without proof: Hadamard's inequality, Andréief's identity, the one-point function of an orthogonal polynomial ensemble, Gaussian concentration for Lipschitz functions, the Sobolev embedding W^{2,2} ⊂ C in the plane, Weyl's lemma, König's lemma.

## 13. What an auditor should attack first

1. **Lemma 2.2**: the one-point function is bounded by (1+tN_ψ/4)/π for *all* t ≥ 0, also when |z|²−tψ is far from subharmonic; only an upper bound for the Laplacian of the weight is used. The sign ψ ≥ 0 is needed.
2. **Lemma 2.3**: the lower tail; the number of the k with a Lipschitz bound is ≤ 16ℓ², each contributes O(t²/ℓ²).
3. **Lemma 3.1(iii)**: the constant −1 in ∂̄E, and (5.1): the flux of the background through ∂Q_λ is exactly 1 because m(Q_λ) = π.
4. **Lemma 4.3**: the identity π(E−E∗ρ_ε) = k_ε∗∂̄E and the use of Jensen's inequality instead of a net.
5. **Lemma 5.2**: invariance of the law of (𝒢,h) with one uniform variable Θ.
6. **Lemma 6.1**: no infinite decreasing chains, although the degrees of the relation ≈ are unbounded.
7. **(7.2), (7.3), (8.1)**: the count of near blocks, and that every block has at least as many points as it exports.

## 14. Numerical sanity check (evidence only, not used in the proof)

(Scripts: `code_A/`.) For the eigenvalues of one 900×900 complex Ginibre matrix, f was computed from the exact increments of arg(z−a) and of ∫z̄dz on the sides of 14×14 cells in the bulk, and h, g from (5.2) with a random Θ: all g(λ→μ) are integers up to 10^{−14}, (5.3) holds in all 196 cells (n(λ) counted independently), mean |g| = 0.24, max |g| = 1.
For (2.1): with a non-radial ψ ≥ 0 at the scales 1 and 2, N = 70 and t ≤ 20 the exact value of log 𝔼e^{t(X_ψ−𝔼X_ψ)}, computed from the N×N moment determinant, is 5 to 11 times smaller than the right side. For (2.2): the left side is at most 0.6t² for ℓ∈{0.3,1,3,8} and t between 0.1 and 5ℓ²+5.
Sections 6–8 were run on one 1600×1600 matrix with a *constant* scale R of 3, 4 and 5 lattice steps in place of ℛ (net with spacing R/2 by random labels, radii in [R/8,R/4] and [R/2,R], owners, exchange by g, matching). In all 41+34+14 blocks inside the window the export was at most the number of points; after the exchange every such block (with all its senders inside the window) held as many
points as lattice points; the largest |ξ_λ| among the 175+146+113 matched points was 13.1.

## 15. Proposed text for the sheet N063 (to be used only if audit and blind reconstruction confirm the claims)

```latex
\begin{quote}
\textbf{Theorem.} Let $\Lambda=\sqrt\pi\,\mathbb Z^2\subset\C$ and let $\mathcal G$ be the infinite Ginibre process. There is a random field
$(\xi_\lambda)_{\lambda\in\Lambda}$ such that almost surely $\lambda\mapsto\lambda+\xi_\lambda$ is a bijection of $\Lambda$ onto $\mathcal G$, the law of
$(\mathcal G,\xi)$ is invariant under the shifts of $\Lambda$, and $\P\{|\xi_\lambda|>R\}\le Ce^{-cR^4}$ for all $R\ge0$.
\end{quote}
Method: the electric field $E(x)=\lim_{R\to\infty}\sum_{a\in\mathcal G}\frac{\chi((x-a)/R)}{x-a}$ ($\chi$ a smooth radial cut-off, $\chi=1$ near $0$) is stationary, and
$\bar\partial E=\pi\sum_{a\in\mathcal G}\delta_a-1$. Its flux through the sides of the squares of area $\pi$ centred at the points of $\Lambda$ is a flow with divergence
(number of points of $\mathcal G$ in the square) $-1$. Since the flux through closed lattice curves is an integer, the flow can be rounded to an integer flow. Linear statistics of $\mathcal G$ are sub-Gaussian at every scale and for all deviations
(cf.\ Berman), so on the scale $L$ the flow is small except with probability $e^{-cL^4}$. The construction of blocks and the matching are the same as for $\mathcal Z$.
```
