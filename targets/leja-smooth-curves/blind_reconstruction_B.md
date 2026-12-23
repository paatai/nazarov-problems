Curated by Paata Ivanisvili

# Blind reconstruction B (level 2): Leja sequences on compact sets with smooth outer boundary (N162)

Input: `blind_statements_A.md` and `blind_hints_A.md` of this folder and the common rules, nothing else of this project. Both files were opened at 01:17 PT, 22 December 2026, as the task prescribes (level 2); there was no attempt at level 1 before. The lemmas below are those of the hints; every proof is written out here. Complete text: 01:28 PT; final version after a second reading, with Sections 9 and 10: 01:42 PT.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Lemmas 1, 2 (parameters, kernel) | **VALID** | Section 1 |
| (F1)–(F3), Lemmas 3, 4 (energy, smooth statistics) | **VALID** | Section 2 |
| Lemmas 5, 6, 7 (balanced references) | **VALID** | Section 3 |
| Lemmas 8, 9 (averages) | **VALID** | Section 4 |
| Lemmas 10, 11, 12 (energy of the smoothed discrepancy) | **VALID** | Section 5 |
| Proposition 13, Corollary 14 | **VALID** | Section 6 |
| **Theorem 1, items 1, 2, 3** | **VALID**, complete proof for all n ≥ 1, all x_0 ∈ K, all 0 < τ ≤ 1 | Section 6 |

No hint leads to a step that I could not prove. Theorem 1 needs no correction. In a slightly more explicit form (ℓ = log(e/τ), c = cap K, C = C(K)):

  ‖w_n‖_K ≤ c^n e^{Cℓ(1+log n)},  |w_n′(x_k)| ≥ c^n e^{−Cℓ(ℓ+log n)},  Λ_n ≤ e^{Cℓ(ℓ+log n)}.

**Conventions.** C, C_4, C_6, … ≥ 1 and c_0, c_1, … > 0 depend only on K; C and the unnumbered c′ may change from line to line. They never depend on n, τ, x_0, on the sequence, or on the parameters r, ρ of Sections 4–6. log^+ = max(log, 0), 𝕋 = ℝ/2πℤ, e(θ) = e^{iθ}, dA is area.

**Imported facts.**
- (P1) Every point of Γ lies in a connected set Γ_i ⊂ ℂ∖Ω with more than one point, so it is a regular boundary point of Ω, and c > 0. Hence the Green function g of Ω with pole at ∞, extended by 0, is continuous on ℂ, and g(z) = ∫log|z−w|dμ(w) − log c for **all** z ∈ ℂ; g > 0 in Ω.
- (P2) Bernstein–Walsh: |p(z)| ≤ ‖p‖_K e^{g(z)deg p} for polynomials p and z ∈ ℂ.
- (P3) If F is a signed measure with compact support, F(ℂ) = 0 and ∬|log|w−w′||d|F|d|F| < ∞, then −∬log|w−w′|dF(w)dF(w′) ≥ 0, with equality only for F = 0.
- (P4) A positive harmonic function that is continuous up to a C^∞ piece of the boundary and vanishes there is C^∞ up to this piece, and its derivative in the direction of the inner normal is positive there (elliptic regularity, Hopf lemma).
- (P5) An even C^∞ function of u near 0 is a C^∞ function of u² on [0,ε) (Whitney).
- (P6) A conformal map of the disc 𝔻 onto a Jordan domain with C^∞ boundary extends to a C^∞ diffeomorphism of the closures (Kellogg, Warschawski). Used only if x_0 ∉ Γ.

---

## 1. The outer boundary, good parameters, the kernel

**1.1. Position of Ω.** Γ = ∂Ω ⊂ K.

(i) *Let Γ_i be a curve and G_i its inner domain. Then G_i ∩ (Ω∪Γ) = ∅.* Ω is connected, unbounded and does not meet Γ_i, so it lies in the exterior of Γ_i; and Γ ⊂ Ω̄.

(ii) *Sides.* Let q ∈ Γ_i not be an end point of an arc, and let B be a small disc about q such that Γ∩B is a C^∞ cross-cut of B; it divides B into two domains B^±. Each of them is connected and does not meet ∂Ω, so it is contained in Ω or disjoint from Ω, and at least one is contained in Ω since q ∈ ∂Ω. If Γ_i is a curve, it is exactly the outer one, by (i). *If Γ_i is an arc, both are contained in Ω, and for a small disc B′ about an end point a of Γ_i, B′∖Γ_i ⊂ Ω:* B′∖Γ_i is connected, does not meet ∂Ω and meets Ω; so B′∖Γ_i ⊂ Ω. Hence the set of the inner points q of the arc with both sides in Ω is not empty; it is open and closed in the open arc, hence everything.

(iii) *Every x ∈ K∖Γ lies in G_i for some curve Γ_i.* Let V be the component of the open set ℂ∖Ω̄ that contains x. V is bounded. Let q ∈ ∂V. Then q ∉ Ω, because Ω is open and disjoint from V, and q ∈ Ω̄, because otherwise a disc about q would lie in ℂ∖Ω̄ and meet V, hence lie in V. So q ∈ Γ. Points of V near q are not in Ω∪Γ; by (ii) q is on a curve Γ_i and V meets G_i. V is connected and disjoint from Γ_i, so V ⊂ G_i.

(iv) *‖p‖_K = ‖p‖_Γ for polynomials p,* because ℂ∖Ω is compact, contains K, and has the boundary Γ ⊂ K.

**Lemma 1.** For every i there is a C^∞ map z_i: 𝕋 → Γ_i such that
(a) if Γ_i is a curve, z_i is bijective and z_i′ ≠ 0;
(b) if Γ_i is an arc, z_i(θ) = F_i(cos θ), F_i ∈ C^∞([−1,1]) injective, F_i′ ≠ 0 on [−1,1];
(c) μ|_{Γ_i} is the image of p_i dθ/2π under z_i, p_i = μ(Γ_i) > 0.

*Proof.* *Density away from end points.* By (P1), ∫χdμ = (1/2π)∫gΔχ dA for χ ∈ C_c^∞(ℂ). Let q, B be as in (ii) and χ ∈ C_c^∞(B). On a side contained in Ω, g is positive and harmonic and vanishes on Γ∩B, so (P4) applies; on a side outside Ω, g = 0. Green's formula on the sides gives ∫gΔχ dA = ∫_{Γ∩B}χ Σ∂_{n_±}g |dw|, where n_± is the normal that points into B^± and the sum is over the sides contained in Ω. So on Γ∩B the measure μ has the density (1/2π)Σ∂_{n_±}g with respect to arc length; it is C^∞ and positive.

*Curves.* Let η: 𝕋 → Γ_i be a C^∞ parametrisation with η′ ≠ 0, and let h(t)dt be the pull-back of μ|_{Γ_i}: h ∈ C^∞(𝕋), h > 0, ∫h = p_i. Then H(t) = (2π/p_i)∫_0^t h is a C^∞ diffeomorphism of 𝕋, and z_i = η∘H^{−1} has the properties (a), (c).

*End points of arcs.* Let η: [0,1] → Γ_i be a parametrisation as in the definition of an arc, a = η(0), m(t) = μ(η([0,t])). We have η(t) − a = tη_1(t) with η_1 ∈ C^∞([0,1]), η_1(0) = η′(0) ≠ 0. For |u| < δ, δ small, put σ(u) = u·η_1(u²)^{1/2} with a fixed holomorphic branch of the root near η′(0). So σ is C^∞ and odd, σ′(0) ≠ 0 and σ(u)² = η(u²) − a. Hence S = σ((−δ,δ)) is a C^∞ arc through 0, S = −S, and in a small disc 𝒟 about 0 the preimage of Γ under ζ ↦ a+ζ² is S∩𝒟. Put G(ζ) = g(a+ζ²). By (ii) G is harmonic and positive in 𝒟∖S; it is continuous, vanishes on S, and is even. By (P4) it is C^∞ up to S from each of the two sides, with positive normal derivatives. Let
  k(u) = (1/2π)(∂_{n_+}G + ∂_{n_−}G)(σ(u))·|σ′(u)|.
k is C^∞ and positive near 0, and even, since G and S are invariant under ζ ↦ −ζ. For χ ∈ C_c^∞ supported near a and χ̃(ζ) = χ(a+ζ²),
  ∫χdμ = (1/2π)∫gΔχ dA = (1/4π)∫GΔχ̃ dA = (1/4π)∫_Sχ̃(∂_{n_+}G+∂_{n_−}G)|dζ| = ½∫χ(η(u²))k(u)du = ∫_{u>0}χ(η(u²))k(u)du
(ζ ↦ a+ζ² is conformal and two-to-one away from 0). So m(u²) = ∫_0^u k for small u ≥ 0. By (P5) k(u) = k_1(u²), hence m(t) = t^{1/2}k_2(t) with k_2(t) = ∫_0^1k_1(tv²)dv ∈ C^∞, k_2(0) = k(0) > 0. Consequently **m(t)² is C^∞ near t = 0 with derivative k(0)² > 0 at 0**. In the same way (p_i−m(t))² is C^∞ near t = 1 with a negative derivative at 1.

*Arcs.* On (0,1), m is C^∞ with m′ > 0. Let X(t) = −cos(πm(t)/p_i), so X(0) = −1, X(1) = 1. On (0,1), X is C^∞ with X′ > 0. As cos v is an entire function of v², X = −1 + (π²/2p_i²)m²(1+O(m²)) is near t = 0 a C^∞ function of m(t)², so of t, with positive derivative at 0. Near t = 1, X = cos(π(p_i−m)/p_i) = 1 − (π²/2p_i²)(p_i−m)²(1+…), again with positive derivative at 1. So X: [0,1] → [−1,1] is a C^∞ diffeomorphism up to the end points, and F_i = η∘X^{−1} satisfies (b). For (c): the image of p_idθ/2π under cos gives the interval [−1,X(t)] the mass p_i(1−arccos(X(t))/π) = m(t), since X(t) = cos(π−πm(t)/p_i). ∎

**1.2. The Green function near K.** *There is C with*

  (1.1) g(z) ≤ C dist(z,K)^{1/2} if dist(z,K) ≤ 1.

*Proof.* g is bounded on this set, so we may assume that dist(z,K) is small, and that z ∈ Ω. Let q ∈ K be a nearest point to z. The segment [z,q) does not meet K, so it lies in Ω and q ∈ ∂Ω = Γ. If q is not close to an end point of an arc, g is Lipschitz up to Γ on the side that contains [z,q) (P4), so g(z) ≤ C|z−q|. Let q be close to an end point a; with the notation above, z = a+ζ² and q = a+ζ_1², ζ_1 ∈ S, and the sign of ζ_1 can be chosen such that |ζ−ζ_1| ≤ |ζ+ζ_1|; so |ζ−ζ_1|² ≤ |z−q|. Go from ζ on the segment to ζ_1 until S is met for the first time; as G is Lipschitz up to S on each side, g(z) = G(ζ) ≤ C|ζ−ζ_1| ≤ C|z−q|^{1/2}. The constants are uniform because Γ is compact. ∎

**Notation.** 𝕋_* = 𝕋_1 ⊔ … ⊔ 𝕋_N (copies of 𝕋), z = z_i on 𝕋_i, μ̃ = p_idθ/2π on 𝕋_i, dx = Lebesgue measure on 𝕋_*. |x−y| for x, y ∈ 𝕋_i is the distance on the circle. *Even* means: even on every 𝕋_i for which Γ_i is an arc. Convolutions with functions on ℝ with small support are taken on every 𝕋_i.

**Lemma 2.** Let 𝖪(x,y) = log|z(x)−z(y)| − log c; s(x,y) = 0 if x, y are on different components, s = log|e(x)−e(y)| on a curve component, s = log|e(x)−e(y)| + log|e(x)−e(−y)| on an arc component. Then
(a) 𝖪 = s+𝗄 with 𝗄 ∈ C^∞(𝕋_*×𝕋_*) real; 𝖪, s, 𝗄 are symmetric and even in each variable;
(b) ∫𝖪(x,y)dμ̃(y) = ∫s(x,y)dμ̃(y) = ∫𝗄(x,y)dμ̃(y) = 0 for all x;
(c) 𝖪 ≤ C and ∫|𝖪(x,y)|dy ≤ C for all x.

*Proof.* (a) *Different components:* z(x) ≠ z(y), so 𝖪 is C^∞. *Curve:* q(x,y) = (z_i(x)−z_i(y))/(e(x)−e(y)) is C^∞ and ≠ 0 off the diagonal; near the diagonal it is the quotient of ∫_0^1z_i′(y+t(x−y))dt and ∫_0^1ie(y+t(x−y))dt, which are C^∞ and ≠ 0 there. So 𝗄 = log|q|−log c. *Arc:* F_i(X)−F_i(Y) = (X−Y)R(X,Y), R(X,Y) = ∫_0^1F_i′(Y+t(X−Y))dt ∈ C^∞([−1,1]²), R ≠ 0 everywhere (injectivity, F_i′ ≠ 0). As |cos x−cos y| = 2|sin((x−y)/2)||sin((x+y)/2)| = ½|e(x)−e(y)||e(x)−e(−y)|, we get 𝗄 = log|R(cos x,cos y)|−log 2c. The symmetries are clear.
(b) ∫𝖪(x,y)dμ̃(y) = ∫log|z(x)−w|dμ(w)−log c = g(z(x)) = 0. As ∫_𝕋log|e(x)−e(y)|dy = 0, the integral of s vanishes, and so does that of 𝗄.
(c) 𝖪 ≤ log(diam Γ) − log c; |𝖪| ≤ |s|+C. ∎

---

## 2. Nodes, energy, smooth statistics

**2.1. Nodes.** For j ≥ 1, and for j = 0 if x_0 ∈ Γ, choose θ_j with z(θ_j) = x_j; P_j = {θ_j}, ν_j = δ_{θ_j} on a curve; P_j = {θ_j,−θ_j}, ν_j = ½(δ_{θ_j}+δ_{−θ_j}) on an arc. If x_0 ∉ Γ, then x_0 ∈ G_i for a curve Γ_i by 1.1(iii); let ω be the harmonic measure of G_i at x_0 and ν_0 the image of ω under z_i^{−1}. In this case

  (2.1) ∫log|ζ−y|dω(y) = log|ζ−x_0| for all ζ ∈ ℂ∖G_i.

For ζ ∉ Ḡ_i the function log|ζ−·| is harmonic in a neighbourhood of Ḡ_i. For ζ ∈ Γ_i let ζ_s = ζ+sn, n the outer normal, s small; then dist(ζ_s,Γ_i) = s, so |ζ−y| ≤ s+|ζ_s−y| ≤ 2|ζ_s−y| for y ∈ Γ_i. By (P6) ω has a bounded density, so log|ζ−·| ∈ L¹(ω), and (2.1) follows by dominated convergence as s → 0.

Therefore, for all j ≥ 0 and x ∈ 𝕋_*,

  (2.2) ∫𝖪(x,y)dν_j(y) = log|z(x)−x_j| − log c.

Put σ_m = Σ_{j<m}ν_j − mμ̃, σ_0 = 0, and (𝒦f)(x) = ∫𝖪(x,y)df(y). All ν_j, σ_m are even, and σ_m has total mass 0.

(F1) U_m := log|w_m∘z| − m log c = 𝒦σ_m on 𝕋_*, by (2.2) and Lemma 2(b); and ∫U_mdμ̃ = 0 (Fubini and Lemma 2(b)). U_m is even, with values in [−∞,∞).

(F2) M_m := max U_m = log(‖w_m‖_K/c^m) by 1.1(iv). M_m ≥ 0 because the mean of U_m is 0; M_0 = 0. The points x_j are distinct, since |w_j(x_j)| ≥ τ‖w_j‖_K > 0. For m ≥ 1 and p ∈ P_m, U_m(p) ≥ M_m − log(1/τ).

(F3) |x_i−x_j| ≥ c_1τn^{−2} for 0 ≤ i ≠ j < n, n ≥ 2. *Proof.* Let j < i < n, δ = n^{−2}, G(δ) = max{g(z): dist(z,K) ≤ 2δ} ≤ C/n by (1.1). If |x_i−x_j| ≥ δ there is nothing to prove. Otherwise all points of [x_j,x_i] have distance < δ from K, and Cauchy's estimate and (P2) give |w_i′| ≤ δ^{−1}‖w_i‖_Ke^{nG(δ)} on this segment. Since w_i(x_j) = 0, τ‖w_i‖_K ≤ |w_i(x_i)| ≤ |x_i−x_j|δ^{−1}‖w_i‖_Ke^{C}. ∎ (This is the Separation Lemma of the source; x_0 ∈ K may be arbitrary.)

**From now on n ≥ 1 is fixed and λ := max_{0≤m≤n}M_m.** Since ∫U_mdμ̃ = 0, ∫|U_m|dμ̃ = 2∫U_m^+dμ̃ ≤ 2M_m, hence

  (2.3) ∫_{𝕋_*}|U_m|dx ≤ Cλ for 0 ≤ m ≤ n.

**2.2. Energy.** For a real distribution f on 𝕋_* let f̂_i(k) = (2π)^{−1}⟨f|_{𝕋_i},e^{−ikθ}⟩ and ‖f‖²_{H^s} = Σ_iΣ_k(1+k²)^s|f̂_i(k)|². H^s_+ is the space of even real f ∈ H^s(𝕋_*), and X_0 = {f ∈ H^{−1/2}_+: ⟨f,1⟩ = 0}. Let S and 𝗄 also denote the operators with the kernels s and 𝗄. From log|1−e^{it}| = −½Σ_{k≠0}e^{ikt}/|k| we get for even f

  (2.4) (Sf)^_i(k) = −πκ_if̂_i(k)/|k| (k ≠ 0), (Sf)^_i(0) = 0, κ_i = 1 for curves, κ_i = 2 for arcs.

**Lemma 3.** 𝓔(f) = −⟨𝒦f,f⟩ is a continuous quadratic form on H^{−1/2}_+, and 𝓔(f) ≥ c_0‖f‖²_{H^{−1/2}} for f ∈ X_0. (Moreover 𝓔(f) ≥ 0 for every real f ∈ H^{−1/2}(𝕋_*) of total mass 0.)

*Proof.* By (2.4), −⟨Sf,f⟩ = 2π²Σ_iκ_iΣ_{k≠0}|f̂_i(k)|²/|k|, and |⟨𝗄f,h⟩| ≤ C‖f‖_{H^{−1}}‖h‖_{H^{−1}} because 𝗄 is C^∞. So 𝓔 is continuous on H^{−1/2}_+, and, as |f̂_i(0)| ≤ ‖f‖_{H^{−1}},

  (2.5) 𝓔(f) ≥ 2π²‖f‖²_{H^{−1/2}} − C‖f‖²_{H^{−1}}.

*Positivity.* Let f ∈ C^∞ be even with mass 0, and F the image of f dx under z. F(ℂ) = 0 and F has finite energy by Lemma 2(c), so 𝓔(f) = −∬log|w−w′|dFdF ≥ 0 by (P3), with equality only if F = 0, i.e. f = 0 (z is injective on curve components, and injective up to the symmetry θ ↦ −θ on arc components, where f is even). By density (convolution with even mollifiers preserves evenness and mass), 𝓔 ≥ 0 on X_0.
*Strict positivity.* Let f ∈ X_0 and 𝓔(f) = 0. By the Cauchy–Schwarz inequality for the form 𝓔 ≥ 0 on X_0, ⟨𝒦f,h⟩ = 0 for all h ∈ X_0. 𝒦f is an even function in H^{1/2}; taking for h the difference of 𝒦f and its mean over 𝕋_* we see that 𝒦f = a is constant. So Sf = a−𝗄f ∈ C^∞, and by (2.4) f ∈ C^∞. By the previous step f = 0.
*Coercivity.* If there were no c_0, there would be f_j ∈ X_0 with ‖f_j‖_{H^{−1/2}} = 1 and 𝓔(f_j) → 0. Pass to a subsequence with f_j ⇀ f in H^{−1/2} and f_j → f in H^{−1}; f ∈ X_0. The form −⟨Sf,f⟩ is a non-negative continuous quadratic form, hence weakly lower semicontinuous, and ⟨𝗄f_j,f_j⟩ → ⟨𝗄f,f⟩. So 𝓔(f) ≤ lim 𝓔(f_j) = 0, f = 0, and (2.5) gives 0 = lim𝓔(f_j) ≥ 2π², a contradiction.
*Non-even f:* 𝖪 is even in each variable, so only the even part f_+ of f contributes, 𝓔(f) = 𝓔(f_+), and f_+ has the same mass. ∎

**Lemma 4.** |∫ψdσ_m| ≤ C‖ψ‖_{C²}λ for ψ ∈ C²(𝕋_*), 0 ≤ m ≤ n.

*Proof.* σ_m is even, so ψ may be replaced by its even part; let ψ be even. By Lemma 3 and the Lax–Milgram theorem there is ψ_1 ∈ X_0 with ⟨𝒦ψ_1,h⟩ = ⟨ψ,h⟩ for all h ∈ X_0 and ‖ψ_1‖_{H^{−1/2}} ≤ C‖ψ‖_{H^{1/2}} ≤ C‖ψ‖_{C²}. As in the previous proof, 𝒦ψ_1 = ψ+a with a constant a. So Sψ_1 = ψ+a−𝗄ψ_1, where ‖𝗄ψ_1‖_{C³} ≤ C‖ψ_1‖_{H^{−1/2}} ≤ C‖ψ‖_{C²}, and by (2.4), for k ≠ 0, |ψ̂_{1,i}(k)| ≤ |k||ψ̂_i(k)| + C|k|^{−2}‖ψ‖_{C²}. Since Σ_{k≠0}|k||ψ̂_i(k)| ≤ (Σk^{−2})^{1/2}(Σk⁴|ψ̂_i(k)|²)^{1/2} ≤ C‖ψ‖_{C²} and |ψ̂_{1,i}(0)| ≤ ‖ψ_1‖_{H^{−1/2}}, the Fourier series of ψ_1 converges absolutely and **‖ψ_1‖_∞ ≤ C‖ψ‖_{C²}**. Now 𝒦ψ_1 = ψ+a is an identity between continuous functions, so it holds everywhere; σ_m has mass 0; by Fubini (Lemma 2(c)) and (2.3)
  |∫ψdσ_m| = |∫𝒦ψ_1dσ_m| = |∫ψ_1U_mdx| ≤ ‖ψ_1‖_∞∫|U_m|dx ≤ C‖ψ‖_{C²}λ. ∎

---

## 3. Balanced references

For A, B > 0 let α = B/(A+B), β = A/(A+B); so α+β = 1, αA = βB. For real ξ ≠ 0 let Φ(ξ;A,B) = α log(|ξ+A|/|ξ|)+β log(|ξ−B|/|ξ|), Φ(∞;A,B) = 0. κ = 1/5. Note Φ(ξ;A,B) = Φ(−ξ;B,A).

**Lemma 5.** (E1) Φ ≤ 0 if ξ ∉ (−e^{−κ}A, e^{−κ}B). (E2) Φ ≤ C[log(B/ξ)+log(min(A,B)/min(A,ξ))] if 0 < ξ < e^{−κ}B, and Φ ≤ C[log(A/|ξ|)+log(min(A,B)/min(|ξ|,B))] if −e^{−κ}A < ξ < 0. Here C is absolute, and all logarithms on the right are ≥ 0.

*Proof.* (E1) Φ(∞;A,B) = 0 by definition, and Φ = −∞ at ξ = −A, B. If ξ > B or ξ < −A, then 1+A/ξ and 1−B/ξ are positive and α(1+A/ξ)+β(1−B/ξ) = 1, so Φ ≤ log 1 = 0 by concavity. If e^{−κ}B ≤ ξ ≤ B, let v = B/ξ ∈ [1,e^{κ}]; since α log(1+A/ξ) ≤ αA/ξ = βv, Φ ≤ β(v+log(v−1)) ≤ β(e^{1/5}+log(e^{1/5}−1)) < −0.28β < 0. The case −A ≤ ξ ≤ −e^{−κ}A follows from the symmetry.
(E2) By symmetry let 0 < ξ < e^{−κ}B; u = log(B/ξ) > κ, v = log(min(A,B)/min(A,ξ)) ≥ 0. First, β log(|ξ−B|/ξ) ≤ u. Secondly, if A ≤ ξ, then α log(1+A/ξ) ≤ log 2; if ξ < A ≤ B, it is ≤ log(2A/ξ) = log 2+v; if A > B, it is ≤ log 2+α log(A/B)+α log(B/ξ) ≤ log 2+(B/A)log(A/B)+u ≤ log 2+1+u. As u > κ, in all cases Φ ≤ C(u+v). ∎

**3.1. Base point and excluded index.** Let x ∈ 𝕋_i, 1 ≤ m ≤ n, and k = ∅ or k ∈ {0,…,m−1}. U_m^{(k)} = Σ_{j<m, j≠k}∫𝖪(·,y)dν_j(y). d is the minimum of 1 and the distances of x to the positions p ∈ P_j∩𝕋_i, 1 ≤ j < m, j ≠ k. D = log^+(1/|z(x)−x_0|) if k ≠ 0 (or k = ∅), D = 0 if k = 0.

**Lemma 6.** Let d > 0, 0 < a, b ≤ 1, A = 2tan(a/2), B = 2tan(b/2). Then
  αU_m(x−a)+βU_m(x+b) ≤ U_m^{(k)}(x)+C[λab+ℓ(1+log(1/d))+D].

*Proof.* We may assume D < ∞; then U_m^{(k)}(x) is finite.

*Singular part of one node.* For p ∈ 𝕋_i let p−x = η ∈ (−π,π], ξ(p) = 2tan(η/2) ∈ ℝ∪{∞}. For p ≠ x,
  |e(x−a)−e(p)|/|e(x)−e(p)| = |sin((η+a)/2)/sin(η/2)| = cos(a/2)|1+A/ξ|,  |e(x+b)−e(p)|/|e(x)−e(p)| = cos(b/2)|1−B/ξ|.
Hence
  (3.1) α log|e(x−a)−e(p)|+β log|e(x+b)−e(p)|−log|e(x)−e(p)| ≤ Φ(ξ(p);A,B).
For a node x_j ∈ Γ_i, ∫s(y,·)dν_j = log|e(y)−e(θ_j)| on a curve, and = log|e(y)−e(θ_j)|+log|e(y)−e(−θ_j)| on an arc. So the singular part of node j is a sum over one or two positions (counted twice if θ_j = −θ_j) of terms as in (3.1). For nodes on other components s = 0.

*Moves.* We define indices m = j_0 > j_1 > … > j_T ≥ 1 and distances A_0 = A ≥ A_1 ≥ …, B_0 = B ≥ B_1 ≥ … ; a_t, b_t are given by A_t = 2tan(a_t/2), B_t = 2tan(b_t/2), and α_t, β_t belong to A_t, B_t. Given (j_t,A_t,B_t), let j_{t+1} be the largest index j with 1 ≤ j < j_t, j ≠ k, for which some p ∈ P_j∩𝕋_i has ξ(p) ∈ I_t := (−e^{−κ}A_t,e^{−κ}B_t). If there is none, stop, T = t, and put j_{T+1} = 0. Otherwise let, with j = j_{t+1},
  B_{t+1} = min({B_t}∪{ξ(p): p ∈ P_j∩𝕋_i, 0 < ξ(p) < e^{−κ}B_t}),  A_{t+1} = min({A_t}∪{|ξ(p)|: p ∈ P_j∩𝕋_i, −e^{−κ}A_t < ξ(p) < 0}).
So at least one of the two distances becomes smaller by a factor < e^{−κ}, and each distance that has changed belongs to a position of the node j_{t+1}: x+b_{t+1} ∈ P_j if B_{t+1} < B_t, x−a_{t+1} ∈ P_j if A_{t+1} < A_t. Since |ξ(p)| ≥ |p−x| ≥ d, a distance that has changed at least once is ≥ d; and A, B ≤ 2tan ½ < 1.1. Therefore

  (3.2) log(A_0/A_T)+log(B_0/B_T) ≤ 2 log(1.1/d), log(min(A_0,B_0)/min(A_T,B_T)) ≤ log(1.1/d), T ≤ (2/κ)log(1.1/d).

*Cost of a move.* Let j = j_{t+1}. *Claim:*
  (3.3) α_tU_j(x−a_t)+β_tU_j(x+b_t) ≤ α_{t+1}U_j(x−a_{t+1})+β_{t+1}U_j(x+b_{t+1})+log(1/τ).
If both distances change, then U_j(x−a_{t+1}), U_j(x+b_{t+1}) ≥ M_j−log(1/τ) by (F2), and the left side is ≤ M_j. Let only B change (the other case is symmetric); u_1 = U_j(x−a_t), u_2 = U_j(x+b_t), u_* = U_j(x+b_{t+1}). By (F2) u_1, u_2 ≤ M_j ≤ u_*+log(1/τ), and α_{t+1} = B_{t+1}/(A_t+B_{t+1}) ≤ α_t. So α_tu_1+β_tu_2 ≤ α_{t+1}u_1+(α_t−α_{t+1}+β_t)(u_*+log(1/τ)) = α_{t+1}u_1+β_{t+1}(u_*+log(1/τ)).

*Summation.* U_{j_t} = Σ_{j<j_t}∫𝖪(·,y)dν_j. Going down from j_0 = m, and using (3.3) at every j_{t+1} and U_0 = 0 at the end, we obtain
  αU_m(x−a)+βU_m(x+b) ≤ Σ_{t=0}^TΣ_{j_{t+1}≤j<j_t}W_{t,j} + T log(1/τ), W_{t,j} := α_t∫𝖪(x−a_t,·)dν_j+β_t∫𝖪(x+b_t,·)dν_j.
We compare W_{t,j} with ∫𝖪(x,·)dν_j. Let ψ_t(y) = α_t𝗄(x−a_t,y)+β_t𝗄(x+b_t,y)−𝗄(x,y).

1. *The node k, if k ≥ 1:* W_{t,k} ≤ C by Lemma 2(c). (It is absent from U_m^{(k)}.)
2. *The node 0* (in the block t = T): W_{T,0} ≤ C. If k = 0 this is all. If k ≠ 0 or k = ∅, then −∫𝖪(x,·)dν_0 = log c−log|z(x)−x_0| ≤ C+D by (2.2), so W_{T,0} ≤ ∫𝖪(x,·)dν_0+C+D.
3. *Moving nodes j = j_{t+1}, 0 ≤ t < T.* A position p with ξ(p) ∉ I_t contributes ≤ 0 to the singular part, by (3.1) and (E1). If 0 < ξ(p) < e^{−κ}B_t, then ξ(p) ≥ B_{t+1} and min(A_t,ξ(p)) ≥ min(A_{t+1},B_{t+1}), so by (E2) the contribution is at most C[log(B_t/B_{t+1})+log(min(A_t,B_t)/min(A_{t+1},B_{t+1}))]; similarly for ξ(p) < 0. The smooth part is ∫ψ_tdν_j ≤ C. Summing over t, by (3.2), the moving nodes give together at most Σ_j∫𝖪(x,·)dν_j+C(1+log(1/d)).
4. *All other nodes* (1 ≤ j < m, j ≠ k, j_{t+1} < j < j_t). The singular part is ≤ 0 by (3.1), (E1), and is 0 for nodes on other components. The smooth parts are summed over the block: because ∫ψ_tdμ̃ = 0 (Lemma 2(b)),
  Σ_{j_{t+1}<j<j_t, j≠k}∫ψ_tdν_j = ∫ψ_td(σ_{j_t}−σ_{j_{t+1}+1}) − [∫ψ_tdν_k if j_{t+1} < k < j_t] ≤ C‖ψ_t‖_{C²}λ+[C]
by Lemma 4, and the term in brackets occurs for at most one t.

*Size of ψ_t.* By Taylor's formula in the first variable of 𝗄, ‖ψ_t‖_{C²} ≤ C(|β_tb_t−α_ta_t|+α_ta_t²+β_tb_t²). Since α_tA_t = β_tB_t and 0 ≤ A_t−a_t ≤ Ca_t³, 0 ≤ B_t−b_t ≤ Cb_t³ (a_t, b_t ≤ 1), |β_tb_t−α_ta_t| = |α_t(A_t−a_t)−β_t(B_t−b_t)| ≤ C(α_ta_t²+β_tb_t²). And α_ta_t²+β_tb_t² ≤ α_tA_t²+β_tB_t² = A_tB_t. So **‖ψ_t‖_{C²} ≤ CA_tB_t**. As A_{t+1}B_{t+1} ≤ e^{−κ}A_tB_t, Σ_t‖ψ_t‖_{C²} ≤ CA_0B_0 ≤ Cab.

Adding 1–4 and T log(1/τ) ≤ Cℓ(1+log(1/d)) proves the lemma. ∎

**Lemma 7.** Let x, x_* ∈ 𝕋_i, |x−x_*| ≤ ½, 1 ≤ m ≤ n, and let d > 0 and D belong to x, m, k. Then
  U_m(x_*) ≤ U_m^{(k)}(x)+C[λ|x−x_*|+ℓ(1+log(1/d))+D].

*Proof.* If x_* = x, the difference is ∫𝖪(x,·)dν_k ≤ C or 0. Let x_* = x−a, 0 < a ≤ ½ (the case x_* = x+b is symmetric). By (2.3) there is b ∈ [½,1] with U_m(x+b) ≥ −Cλ. Here β = A/(A+B) ≤ A/B ≤ Ca. Since U_m ≤ λ, Lemma 6 gives
  U_m(x_*) = αU_m(x−a)+βU_m(x_*) ≤ U_m^{(k)}(x)+C[λab+ℓ(1+log(1/d))+D]−βU_m(x+b)+βλ ≤ U_m^{(k)}(x)+C[λa+ℓ(1+log(1/d))+D]. ∎

---

## 4. Averages

Let φ ∈ C_c^∞((−1,1)) be even, φ ≥ 0, ∫φ = 1, φ_r(t) = r^{−1}φ(t/r), 0 < r ≤ 1/8. V_m = φ_r∗U_m, V_m^{(2)} = φ_r∗V_m, L = ℓ(1+log n+log(1/r)).

**4.1. Averages of the error terms.** *Let 1 ≤ m ≤ n, k = ∅, d(x), D(x) as in 3.1, y ∈ 𝕋_i, and let ω be a probability density on (−2r,2r), ω ≤ C/r. Then*

  (4.1) ∫ω(t)[log(1/d(y+t))+D(y+t)]dt ≤ C(1+log n+log(1/r)).

*Proof.* If P ⊂ 𝕋_i is a set of at most 2n points, then |{t: dist(y+t,P) < u}| ≤ 4nu, so ∫ω(t)log^+(1/dist(y+t,P))dt = ∫_0^∞ω({dist(y+t,P) < e^{−v}})dv ≤ ∫_0^∞min(1,Cnr^{−1}e^{−v})dv ≤ C(1+log n+log(1/r)). This settles d. For D let q_0 be a point of Γ nearest to x_0 (q_0 = x_0 if x_0 ∈ Γ). Then |z(x)−q_0| ≤ |z(x)−x_0|+|x_0−q_0| ≤ 2|z(x)−x_0|. If q_0 ∉ Γ_i, |z(x)−q_0| ≥ c′ on 𝕋_i. If q_0 = z(θ) ∈ Γ_i, then |z(x)−q_0| ≥ c′|x−θ| for a curve, and |z(x)−q_0| ≥ c′|cos x−cos θ| ≥ c′|x−θ||x+θ| ≥ c′dist(x,{θ,−θ})² for an arc. So D(x) ≤ C+2log^+(1/dist(x,P)) with a set P of at most two points. ∎

**Lemma 8.** For 1 ≤ m ≤ n: (a) U_m ≤ V_m+C_4(r(λ+1)+L) and U_m ≤ V_m^{(2)}+C_4(r(λ+1)+L); (b) ‖V_m′‖_∞ ≤ C_4(λ+1+L/r).

*Proof.* (a) Let y ∈ 𝕋_i. Lemma 7 with x_* = y, k = ∅ and the base points x = y+t, |t| < 2r ≤ ¼, gives for almost all t: U_m(y) ≤ U_m(y+t)+C[λ|t|+ℓ(1+log(1/d(y+t)))+D(y+t)]. Multiply by φ_r(t), respectively by (φ_r∗φ_r)(t), integrate and use (4.1). (Both kernels are even, supported in (−2r,2r) and ≤ C/r.)
(b) Let y ∈ 𝕋_i, J = [y−r,y+r], S_J = sup_JU_m; it is finite, since U_m ≤ λ and U_m > −∞ off a finite set. For almost every x ∈ J, Lemma 7 with all x_* ∈ J (|x−x_*| ≤ 2r) gives 0 ≤ S_J−U_m(x) ≤ C[λr+ℓ(1+log(1/d(x)))+D(x)]. By (4.1) with ω = (2r)^{−1}1_{(−r,r)}, ∫_J(S_J−U_m)dx ≤ Cr(λr+L). As ∫φ_r′ = 0 and |φ_r′| ≤ Cr^{−2},
  |V_m′(y)| = |∫φ_r′(t)(U_m(y−t)−S_J)dt| ≤ Cr^{−2}·r(λr+L) = C(λ+L/r). ∎

**Lemma 9.** For 0 ≤ m ≤ n, 𝒦(φ_r∗σ_m) = V_m+e_m with ‖e_m‖_{C¹} ≤ Cr²λ.

*Proof.* Let ϑ(t) = log|1−e(t)|, an even function. On a curve component s(x,y) = ϑ(x−y), on an arc component s(x,y) = ϑ(x−y)+ϑ(x+y). Since φ_r is even, ∫s(x,y)φ_r(y−y′)dy = (ϑ∗φ_r)(x−y′) [+(ϑ∗φ_r)(x+y′)] = ∫φ_r(x−x′)s(x′,y′)dx′. So S(φ_r∗σ_m) = φ_r∗(Sσ_m), and e_m(x) = ∫Ψ(x,y)dσ_m(y) with Ψ(x,y) = ∫φ_r(t)[𝗄(x,y+t)−𝗄(x+t,y)]dt. As φ_r is even with integral 1, Taylor's formula gives ‖Ψ(x,·)‖_{C²}+‖∂_xΨ(x,·)‖_{C²} ≤ Cr²; apply Lemma 4 to Ψ(x,·) and ∂_xΨ(x,·). ∎

---

## 5. Energy of the smoothed discrepancy

𝓔_m = 𝓔(φ_r∗σ_m), 0 ≤ m ≤ n; φ_r∗σ_m is C^∞, even and has mass 0, so 𝓔_m ≥ 0; 𝓔_0 = 0. E = C_6(r(λ+1)+L), Q = C_4(λ+1+L/r).

**5.1.** *For every probability measure ν on 𝕋_* and 0 < ρ ≤ 1/8,* 

  (5.1) |∬𝖪(x,y)(φ_ρ∗ν)(x)(φ_ρ∗ν)(y)dxdy| ≤ C(1+log(1/ρ)).

*Proof.* |𝖪| ≤ |s|+C, and |log|e(x)−e(y)|| ≤ C+log^+(1/|x−y|). Let ω be a measure on 𝕋_i of mass ≤ 1 with a density ≤ C/ρ, and x ∈ 𝕋_i. On {|x−y| ≥ ρ} the function log^+(1/|x−y|) is ≤ log(1/ρ); on {|x−y| < ρ} its integral is ≤ (C/ρ)∫_{|t|<ρ}log(1/|t|)dt ≤ C(1+log(1/ρ)). So ∫|log|e(x)−e(y)||dω(y) ≤ C(1+log(1/ρ)). This applies to ω = φ_ρ∗ν on 𝕋_i, since 0 ≤ φ_ρ∗ν ≤ C/ρ, and to its image under y ↦ −y (for the second term of s on arcs). Integrate over x. ∎

**Lemma 10.** C_6 can be chosen such that 𝓔_{m+1} ≤ 𝓔_m−2M_m+2E for 0 ≤ m < n.

*Proof.* Let f = φ_r∗σ_m, h = φ_r∗ν_m−μ̃; h has mass 0 and φ_r∗σ_{m+1} = f+h. So 𝓔_{m+1} = 𝓔_m−2⟨𝒦f,h⟩+𝓔(h). By Lemma 2(b) 𝒦μ̃ = 0; hence 𝓔(h) = −⟨𝒦(φ_r∗ν_m),φ_r∗ν_m⟩ ≤ C(1+log(1/r)) ≤ CL by (5.1), and ⟨𝒦f,μ̃⟩ = ⟨f,𝒦μ̃⟩ = 0. If m = 0, f = 0 and M_0 = 0. Let m ≥ 1. By Lemma 9, ⟨𝒦f,h⟩ = ∫(V_m+e_m)(φ_r∗ν_m)dx = ∫V_m^{(2)}dν_m+∫(φ_r∗e_m)dν_m. ν_m is carried by P_m, and for p ∈ P_m, by Lemma 8(a) and (F2), V_m^{(2)}(p) ≥ U_m(p)−C_4(r(λ+1)+L) ≥ M_m−log(1/τ)−C_4(r(λ+1)+L). So ⟨𝒦f,h⟩ ≥ M_m−ℓ−C_4(r(λ+1)+L)−Cr²λ ≥ M_m−C(r(λ+1)+L). ∎

**Lemma 11.** If 0 ≤ m ≤ n and M_m ≤ E, then 𝓔_m ≤ C_7(E^{3/4}Q^{5/4}+r⁴λ²).

*Proof.* For m = 0, 𝓔_0 = 0. Let m ≥ 1. V_m ≤ M_m ≤ E and ∫V_mdμ̃ = ∫U_mdμ̃ = 0, so ∫|V_m|dx ≤ CE as in (2.3). By Lemma 8(b) V_m is Lipschitz with constant Q. Let v = ‖V_m‖_∞ = |V_m(y)|; then |V_m| ≥ v/2 on an interval of length 2min(v/2Q,π), so min(v²/2Q,πv) ≤ CE. Since r(λ+1)+L ≤ λ+1+L/r, E ≤ (C_6/C_4)Q; so in both cases v ≤ C(EQ)^{1/2}. Hence ‖V_m‖_2² ≤ v∫|V_m|dx ≤ CE^{3/2}Q^{1/2} ≤ CQ², ‖V_m‖_{H¹} ≤ C(‖V_m‖_2+Q) ≤ CQ, and
  ‖V_m‖²_{H^{1/2}} ≤ C‖V_m‖_2‖V_m‖_{H¹} ≤ CE^{3/4}Q^{5/4}.
Let f = φ_r∗σ_m ∈ X_0. By Lemmas 3 and 9, c_0‖f‖²_{H^{−1/2}} ≤ 𝓔_m = −⟨V_m+e_m,f⟩ ≤ C‖V_m+e_m‖_{H^{1/2}}‖f‖_{H^{−1/2}}. So ‖f‖_{H^{−1/2}} ≤ C‖V_m+e_m‖_{H^{1/2}} and 𝓔_m ≤ C‖V_m+e_m‖²_{H^{1/2}} ≤ C(‖V_m‖²_{H^{1/2}}+‖e_m‖²_{C¹}) ≤ C(E^{3/4}Q^{5/4}+r⁴λ²). ∎

**Lemma 12.** For 0 ≤ m ≤ n and 0 < ρ ≤ 1/8, max V_m ≤ C_8[(𝓔_m log(e/ρ))^{1/2}+ρQ+r²λ].

*Proof.* For m = 0, V_0 = 0. Let m ≥ 1 and V_m(y) = max V_m, y ∈ 𝕋_i. Let ν = δ_y if Γ_i is a curve, ν = ½(δ_y+δ_{−y}) if it is an arc, and h = φ_ρ∗ν−μ̃; h is C^∞, even, of mass 0. As before 𝓔(h) = −⟨𝒦(φ_ρ∗ν),φ_ρ∗ν⟩ ≤ C log(e/ρ) by (5.1). With f = φ_r∗σ_m the Cauchy–Schwarz inequality for 𝓔 on X_0 gives |⟨𝒦f,h⟩| ≤ (𝓔_m𝓔(h))^{1/2}. On the other side ⟨𝒦f,h⟩ = ∫(V_m+e_m)(φ_ρ∗ν)dx ≥ V_m(y)−ρQ−Cr²λ, because V_m is even and has the Lipschitz constant Q. ∎

---

## 6. Conclusion

**Proposition 13.** There is Λ_* = Λ_*(K) with λ ≤ Λ_*ℓ(1+log n) for all n ≥ 1.

*Proof.* Let 0 < r, ρ ≤ 1/8, to be fixed below depending on K only, and suppose λ > Λℓ(1+log n), where Λ := (1+log(1/r))/r. Then λ ≥ 1, L ≤ (1+log(1/r))ℓ(1+log n) ≤ rλ, hence r(λ+1)+L ≤ 3rλ, E ≤ 3C_6rλ, Q ≤ 3C_4λ.

*All energies are small.* Let 𝓔^* = C_7(E^{3/4}Q^{5/4}+r⁴λ²). We claim 𝓔_m ≤ 𝓔^*+2E for 0 ≤ m ≤ n. It is true for m = 0. Let it be true for some m < n. If M_m > E, Lemma 10 gives 𝓔_{m+1} ≤ 𝓔_m. If M_m ≤ E, then 𝓔_m ≤ 𝓔^* by Lemma 11 and 𝓔_{m+1} ≤ 𝓔^*+2E by Lemma 10, since M_m ≥ 0. Now E^{3/4}Q^{5/4} ≤ Cr^{3/4}λ², r⁴λ² ≤ r^{3/4}λ² and E ≤ 3C_6rλ ≤ 3C_6r^{3/4}λ² (λ ≥ 1). So 𝓔_m ≤ C_9r^{3/4}λ² for all m ≤ n.

*Conclusion.* Let M_m = λ; m ≥ 1 as λ > 0. By Lemmas 8(a) and 12,
  λ = max U_m ≤ max V_m+3C_4rλ ≤ C_8[(C_9r^{3/4}log(e/ρ))^{1/2}+3C_4ρ+r²]λ+3C_4rλ ≤ C_{10}[r^{3/8}(log(e/ρ))^{1/2}+ρ+r]λ.
C_{10} depends only on K. First choose ρ with C_{10}ρ ≤ ¼, then r with C_{10}(r^{3/8}(log(e/ρ))^{1/2}+r) ≤ ¼. Then λ ≤ λ/2, which is impossible for λ > 0. So λ ≤ Λℓ(1+log n) for these r, ρ. ∎

**Corollary 14.** Let x ∈ 𝕋_i, m = n, and let k, d > 0, D < ∞ be as in 3.1. Then U_n^{(k)}(x) ≥ −C[λ+ℓ(1+log(1/d))+D].

*Proof.* By (2.3) there is x_* ∈ 𝕋_i with |x−x_*| ≤ ½ and U_n(x_*) ≥ −Cλ. Apply Lemma 7. ∎

**Proof of Theorem 1.** The points are distinct by (F2).

*Item 1.* ‖w_n‖_K = c^ne^{M_n} ≤ c^ne^{λ} ≤ c^n exp(Λ_*ℓ(1+log n)).

*Item 2.* For n = 1, w_1′ = 1. Let n ≥ 2, 0 ≤ k ≤ n−1.

*(x_k ∈ Γ.)* Let x = θ_k ∈ 𝕋_i. By (2.2), log|w_n′(x_k)| = Σ_{j<n,j≠k}log|x_k−x_j| = (n−1)log c+U_n^{(k)}(θ_k). If p ∈ P_j∩𝕋_i, 1 ≤ j < n, j ≠ k, then c_1τn^{−2} ≤ |x_j−x_k| = |z(p)−z(θ_k)| ≤ C|p−θ_k| by (F3); so log(1/d) ≤ C+log(1/τ)+2log n. If k ≠ 0, D = log^+(1/|x_k−x_0|) ≤ C+log(1/τ)+2log n, again by (F3); if k = 0, D = 0. Corollary 14 and Proposition 13 give U_n^{(k)}(θ_k) ≥ −Cℓ(ℓ+log n).

*(k = 0, x_0 ∉ Γ.)* Then x_0 ∈ G_i for a curve Γ_i. For 1 ≤ j < n, x_j ∈ Γ ⊂ ℂ∖G_i, so log|x_0−x_j| = ∫log|z(x)−x_j|dν_0(x) by (2.1), and
  log|w_n′(x_0)| = (n−1)log c+∫U_n^{(0)}dν_0 ≥ (n−1)log c−C[λ+ℓ(1+∫log(1/d(x))dν_0(x))]
by Corollary 14 with k = 0 (D = 0), where d(x) is the minimum of 1 and the distances of x to the positions of the nodes x_j ∈ Γ_i, 1 ≤ j < n. Put δ_0 = c_1τn^{−2}; by (F3) |x_0−x_j| ≥ δ_0 for 1 ≤ j < n. *Density of ν_0.* Let f: 𝔻 → G_i be a fixed conformal map; by (P6) it is bi-Lipschitz on the closed disc. ω is the image of the Poisson measure of the point ζ_0 = f^{−1}(x_0), whose density at ζ ∈ ∂𝔻 is at most (1/π)(1−|ζ_0|)/|ζ−ζ_0|² ≤ (1/π)/|ζ−ζ_0|. So ν_0 has a density ≤ C/|z(x)−x_0| with respect to dx, with C = C(K).
On R_1 = {x: |z(x)−x_0| ≥ δ_0/2} the density is ≤ C/δ_0, and as in 4.1 ∫_{R_1}log(1/d)dν_0 ≤ ∫_0^∞min(1,Cnδ_0^{−1}e^{−v})dv ≤ C(1+log n+log(1/δ_0)). If |z(x)−x_0| < δ_0/2, then |z(x)−x_j| ≥ δ_0/2 for all 1 ≤ j < n, so d(x) ≥ c′δ_0. Together ∫log(1/d)dν_0 ≤ C(1+log n+log(1/δ_0)) ≤ C(ℓ+log n).

In all cases |w_n′(x_k)| ≥ c^{n−1}exp(−Cℓ(ℓ+log n)), which is item 2.

*Item 3.* Let z ∈ K and q_k(z) = w_n(z)/(z−x_k), a polynomial; |L_{k,n}(z)| = |q_k(z)|/|w_n′(x_k)|. If |z−x_k| ≥ n^{−2}, |q_k(z)| ≤ n²‖w_n‖_K. If |z−x_k| < n^{−2}, the maximum principle in the disc |ζ−x_k| ≤ n^{−2}, (P2) and (1.1) give |q_k(z)| ≤ n²max_{|ζ−x_k|=n^{−2}}|w_n(ζ)| ≤ n²‖w_n‖_Ke^{nCn^{−1}} ≤ Cn²‖w_n‖_K. So Λ_n ≤ n·Cn²·‖w_n‖_K·max_k|w_n′(x_k)|^{−1} ≤ exp(Cℓ(ℓ+log n)) by items 1 and 2.

Since e^{Cℓ(ℓ+log n)} = e^{Cℓ²}n^{Cℓ}, all three items have the form stated in Theorem 1 with a constant C(K,τ). ∎

---

## 7. Points where care is needed

- *Several components.* Only the total mass of σ_m vanishes; the masses on the single 𝕋_i enter Lemma 3 through the finitely many coefficients f̂_i(0), which are controlled by the compactness argument. The interaction of different components is part of 𝗄, so it is treated as any smooth part (Lemma 4, step 4 of Lemma 6). In Lemmas 6–8 and Corollary 14 all points x, x_* are on one component; no passage between components is needed, because (2.3) gives points with U_m ≥ −Cλ in every interval of length ½ of every component.
- *End points of arcs.* All objects are even functions of θ on the full circle; θ = 0, π are ordinary points, and references may cross them. A node close to an end point has two positions close to each other; both are treated in step 3 of Lemma 6 (also when they lie on different sides of x). The lower bound for d uses only |z(p)−z(θ)| ≤ C|p−θ|.
- *Starting point.* x_0 satisfies no extremal property. In Lemma 6 the index 0 is never used for a move; it is not needed, since U_0 = 0. It enters through D only, and D is averaged (4.1) or bounded by (F3).
- *Small n.* n = 1 is included in Proposition 13 (λ = M_1), and items 2, 3 are trivial for n = 1. (F3) is used for n ≥ 2.
- *Order of the constants.* C_4 (Lemma 8), C_6 (Lemma 10), C_7, C_8, C_9, C_{10} depend on K only; then ρ, then r, then Λ_*. The term L/r in Lemma 8(b) is harmless because it is ≤ λ under the assumption λ > Λℓ(1+log n). A term λ/r there would give Q ≈ λ/r and E^{3/4}Q^{5/4} ≈ r^{−1/2}λ², and the argument would not close.
- *Smoothness.* Only finitely many derivatives of the maps z_i, F_i, hence of 𝗄, are used (in Lemma 4 and in the Taylor formulas of Lemmas 6 and 9). A statement for finite smoothness is not claimed; Lemma 1 would then have to be proved again with a count of derivatives at the end points.

## 8. Remarks on the hints and on the statement

1. Corollary 14 needs one application of Lemma 7 and no chain of points; the summand ℓ(1+log n) there is superfluous. In Lemmas 6, 7 the factor λ+1 can be replaced by λ.
2. In Lemma 6 a node on an arc can have both positions in the critical interval, on different sides of x. Then both references move at once; (3.3) remains true.
3. For the starting point x_0 ∉ Γ item 2 needs a bound for the harmonic measure that is uniform in x_0 (density ≤ C/|z(x)−x_0|) together with (F3) for the pairs (x_0,x_j); see the proof.
4. The constants depend on τ as displayed in Section 0.

## 9. Numerical checks (evidence only; `code_blind_B/`, results in `output.txt`)

Sets that are not contained in a line or a circle: an ellipse, a non-convex curve, a parabolic arc, a spiral arc, two hyperbola arcs, a disc and a parabolic arc, two ellipses. The good parameters and the capacity are computed with a spectral method (exact values 3/2 for the ellipse with semi-axes 2, 1 and 2^{−1/2} for the two hyperbola arcs are reproduced).

| Quantity | Result |
|---|---|
| Lemma 5 (`lemma5.py`), 10^{−8} ≤ A/B ≤ 10^8 | Φ ≤ 2·10^{−16} outside the critical interval; quotient in (E2) ≤ 0.68 |
| Lemma 6 (`leja_smooth.py`), left side minus U_m(x), divided by λab+ℓ(1+log(1/d))+D; random x, a, b, also x close to nodes | ≤ 1.6 in all runs |
| M_n/(1+log n), 8 ≤ n ≤ 512; τ = 1, 0.5, 0.2; x_0 on Γ, in the interior, at distance 10^{−3} and 10^{−4} from Γ | ≤ 0.73 |
| min_kU_n^{(k)}/(1+log n), same runs | ≥ −0.01 |
| log Λ_n/log n (Λ_n on a grid), same runs | ≤ 1.06 |
| Lemmas 3, 8(b), 10 (`energy.py`, n = 200, 0.015 ≤ r ≤ 0.12) | 𝓔_m > 0 for m ≥ 1; (𝓔_{m+1}−𝓔_m+2M_m)/(1+log(1/r)) ≤ 3.3; sup abs(V_m′)/(λ+1+L/r) ≤ 0.46; 𝓔(f)/‖f‖²_{H^{−1/2}} between 11 and 40 at its minimum over even trigonometric polynomials of mass 0 and degree ≤ 24 |
| Lemma 4, trigonometric ψ on single components | quotient ≤ 0.48 |
| Lemma 9, worst set (`lemma9_plateau.py`) | sup abs(e_m)/(r²λ) = 4.33 at r = 0.0075; limit r → 0 from Taylor's formula, computed independently: 4.30 |

A first version of `energy.py` with a crude quadrature gave slightly negative values of 𝓔_m; with the exact treatment of the singular part they are positive, as they must be by Lemma 3. The constant in Lemma 9 is large for sets on which the equilibrium density is small somewhere, but it does not grow as r → 0.

## 10. Literature (searched after the proofs were on file, from 01:36 PT on 22 December 2026; only the interfaces of arXiv and Crossref were used)

- *Source.* V. Andrievskii, F. Nazarov (J. Approx. Theory 275 (2022), 105699; arXiv:2111.04607, p. 5): polynomial bounds for uniformly perfect K ⊂ ℝ; "it is unclear how to generalize it to the complex setting. The main obstacle is that the Key Lemma (Lemma 2) fails for complex points and we do not know a good substitute for it."
- *General K ⊂ ℂ.* R. Taylor, V. Totik, IMA J. Numer. Anal. 30 (2010), 462–486, and V. Totik, J. Approx. Theory 287 (2023), 105863: subexponential growth of Λ_n; no polynomial bound.
- *Unit disc.* Polynomial, partly sharp bounds: J.-P. Calvi, Phung Van Manh (2011), M. A. Chkifa (J. Approx. Theory 166 (2013), 176–200), A. Irigoyen (arXiv:1411.5527), M. Ounaïes (J. Approx. Theory 213 (2017), 70–77). For compact sets bounded by an Alper-smooth Jordan curve Irigoyen (Theorem 2, Corollary 2) treats the *images of Leja sequences of the disc* under the exterior conformal map; these are not Leja sequences of K.
- *Most recent.* C. Pouchol, arXiv:2607.01836v2 (25 September 2026): lower bounds for all non-polar K ⊂ ℂ and better exponents for K ⊂ ℝ; at the end: "an extension to more general regular compact sets K ⊂ ℂ requires significantly new ideas."

I found no polynomial bound for the Leja sequences of K themselves when K is not contained in a line or a circle. So Theorem 1 is new as far as I can tell.
