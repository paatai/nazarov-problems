Curated by Paata Ivanisvili

# Duality s ↔ d−s for the three-point forms; all pairs with d−s ≤ 13, in every dimension (N037, N041, N045, N046, N050, N056)

Constructor A. Tuesday 22 December 2026. New results after `constructor_A.md` ([A]), `constructor_A2.md` ([A2]) and `constructor_A3.md` ([A3]); notation of [A], with its errata. [I] = `targets/riesz-square-function/constructor_A.md`.

**Status: PROVED** (to be audited): Theorems 8–11. The proofs are short and use no new computation; they use the form of order 13 of [A] (Proposition 4.1 there), Theorem 3 of [A], and for Theorem 11 also Theorem 6 of [A2].

**Priority inside the project (added 07:20 PT).** The duality s ↔ d−s, the range d−s ≤ 13 (Theorem 9), and the range of Theorem 10 for Table 2 of [A] were found, proved and verified before this file, by the worker of `targets/square-function-sio-direct` (`constructor_A4.md` there, called [D]; record: `AUDIT.md` there, Part 3, 06:50 PT). I learned this only after this file was finished. So Theorem 9 is **not new here; this file gives an independent second proof.** New compared with [D] are only:
 (1) Theorem 8(a) holds for *every* kernel with (A1), (A2), not only for sums of monomials, if one goes from the larger to the smaller order (2s−d ≥ 1); hence the symmetry of the settled range for non-integer s that is left open in [D] (erratum 9), and a few more non-integer pairs for d ≥ 52, for example 18 < s < 19 for d = 52, 53;
 (2) if d−2s is even, the new kernel is again a *rational function*, B′ = □^{(d−2s)/2}B with the wave operator □ = ∂_P∂_Q+∂_Q∂_R+∂_R∂_P, for example for all pairs (13+2k,26+2k) and for (41,56), (39,56), (37,56) (in [D] the kernels are Fourier transforms, erratum 7);
 (3) the duals of the pairs of [A3]: (16,65), (15,76), (14,115);
 (4) Theorem 11.

**Contents.**
1. *Duality.* A kernel of order s that is positive in dimension d can be transformed into a kernel of order d−s that is positive in the same dimension d. The multipliers change only by explicit positive Gamma factors. (Behind it is the Fourier transform in the two variables y, z; the proof below uses only Euler's transformation of ₂F₁.)
2. *Small codimension.* [A] proves that all pairs with s ≤ 13 are positive, in every dimension. By duality **all pairs with d−s ≤ 13 are positive, for every real s > 1 and in every dimension d.** (In [A] this was known for all s only for d−s ≤ 3; see the remark on priority.)
3. So the method works whenever min(s,d−s) ≤ 13. It also works for all integer pairs with d ≤ 53, and it cannot work if s ≥ 61 and d−s ≥ 32, or s ≥ 32 and d−s ≥ 60.

---

# 1. Claims

> **Notation.** As in [A]: P,Q,R squared distances, 𝒯 the set of triples (P,Q,R) of three distinct points, M and μ the largest and smallest distance, H = (s+1)/2, V = P∂_P−Q∂_Q+(P−Q)∂_R, □ = ∂_P∂_Q+∂_Q∂_R+∂_R∂_P, I_j (real j ≥ 1) the integration over fibres (3.1), (3.2) of [A]. A *kernel of order s* is a continuous function on 𝒯, symmetric in P,Q and homogeneous of degree −s; (A1), (A2), (A3)_d and *positive* are defined in Section 1 and 2.2 of [A]. For a kernel B of order s with (A2) and an integer d > s let b̂_l^{(d)}[B](τ), l = 0,1,2,…, be the multipliers (2.5) of [A] in dimension d; for given (A1) and (A2), (s,d) is positive with the kernel B if and only if they satisfy the lower bounds in (A3). η = τ/2.
>
> **Theorem 8 (duality).** Let d ≥ 2 be an integer, s and s′ = d−s real, s > 1, s′ > 1.
> (a) Let s−s′ ≥ 1 and let B be a kernel of order s with (A1), (A2). Then B′ = I_{s−s′}B is a kernel of order s′ with (A1), (A2), and for all l ≥ 0 and all real τ
>  b̂_l^{(d)}[B′](τ) = π^{s−s′}·|Γ((s′+l)/2+iη)/Γ((s+l)/2+iη)|²·b̂_l^{(d)}[B](τ). (8.1)
> (b) Let s ≥ 3 be an odd integer, s′ > s, and B = VL with L as in (2.1), (K1), (K2) of [A]. Put j = s′−s, B′ = □^{j/2}B if j is even and B′ = π^{−1}I_1□^{(j+1)/2}B if j is odd. Then B′ is a kernel of order s′ with (A1), (A2), I_jB′ = π^jB, and for all l ≥ 0 and all real τ
>  b̂_l^{(d)}[B′](τ) = |Γ((s′+l)/2+iη)/Γ((s+l)/2+iη)|²·b̂_l^{(d)}[B](τ). (8.2)
> Consequently, in (a) and in (b): if (s,d) is positive with the kernel B, then (d−s,d) is positive with the kernel B′.
>
> **Theorem 9.** Every pair (s,d), s > 1 real, d an integer with s < d ≤ s+13, is positive. Together with Theorem 1(a) of [A]: **(s,d) is positive whenever 1 < s < d and min(s,d−s) ≤ 13.** For all these pairs the consequences of Theorem 2 of [A] hold.
>
> **Theorem 10.** (i) For each pair (s₁,d₁) of Table 2 of [A] and of Table 4 of [A3], (d₁−s₁,d₁) is positive. (ii) All pairs (n,d) of integers with 1 < n < d ≤ 53 are positive; all pairs (s,d) with s real and 1 < s < d ≤ 51 are positive.
>
> **Theorem 11.** No pair (s,d) with s ≥ 61 and d−s ≥ 32 is positive. (By [A2], also no pair with s ≥ 32 and d−s ≥ 60.)

**Corollary (the problems).** Let n and d be integers with 1 < n < d and min(n,d−n) ≤ 13 or d ≤ 53.
 – (N050) If E ⊂ ℝ^d, 0 < H^n(E) < ∞ and the n-dimensional Riesz transform is bounded on L²(H^n|_E), then E is n-rectifiable. – (N046) If ν is n-AD-regular and R^n_ν is bounded on L²(ν), then ν is uniformly n-rectifiable. – (N037) For non-atomic ν, R^n_ν is bounded on L²(ν) if and only if ν has growth n and satisfies the Jones energy condition of [I, Theorem 5(c)] (that the condition is sufficient is a known theorem, see [I]). The criterion of Menger curvature type of [I, Theorem 6] also holds, with the kernel of the pair.
Let s be real, not an integer, 1 < s < d, and min(s,d−s) ≤ 13 or d ≤ 51. Then (N041, N045, N056) the statements (i) and (ii) of [A], Theorem 2, hold: bounded R^s_ν implies the Wolff energy condition, γ_{s,+} is bounded by the Riesz capacity, and there is no non-zero finite non-atomic measure with H^s(supp ν) < ∞ and bounded R^s_ν.
In particular all these results hold in **every** dimension d if the codimension d−n (or d−s) is at most 13.

**Claim ledger**

| Item | Content | Tag |
|---|---|---|
| Lemmas 4, 5 | exponentials; uniqueness | [proved] |
| Lemmas 6, 7 | the operator □ and I_2□ = π² | [proved] |
| Theorem 8 | duality | [proved] |
| Theorem 9 | d−s ≤ 13 | [proved], from Theorem 8, Proposition 4.1 and Theorem 3 of [A] |
| Theorem 10 | more pairs | [proved], from Theorem 8 and the tables; bookkeeping by `code_A4/ranges.py` |
| Theorem 11 | obstruction | [proved], from Theorem 8(a) and [A2, Theorem 6] |
| Section 7, items 1, 2 | tests | exact for finitely many cases, and numerical; not used |

**Black boxes used:** textbook facts only (Euler's transformation (1−z)^{c−a−b}₂F₁(c−a,c−b;c;z) = ₂F₁(a,b;c;z), the Funk–Hecke formula, Stirling's formula, uniqueness of the Laplace transform of distributions supported in a cone, Weierstrass' approximation theorem).

---

# 2. Exponentials and powers of linear forms

For α,β,γ > 0 put ℓ = αP+βQ+γR, σ = αβ+βγ+γα and z = γ²/((α+γ)(β+γ)). Then 0 < z < 1 and 1−z = σ/((α+γ)(β+γ)). For functions G on 𝒯 that are homogeneous of degree −s but perhaps not symmetric in P,Q, b̂_l^{(d)}[G](τ) is defined by the same formula

  b̂_l^{(d)}[G](τ) = ∫_ℝ∫_{S^{d−1}}G(e^t,e^{−t},2cosh t−2ω·e)P_l(ω·e)e^{−iτt}dσ(ω)dt (e ∈ S^{d−1} fixed). (2.1′)

**Lemma 4.** (i) *I_j[e^{−ℓ}] = π^jσ^{−j/2}e^{−ℓ} for real j ≥ 1, and I_j[ℓ^{−s}] = π^jΓ(s−j)Γ(s)^{−1}σ^{−j/2}ℓ^{−(s−j)} for real s > j ≥ 1.*
(ii) *For s > 0:* b̂_l^{(d)}[ℓ^{−s}](τ) = π^{d/2}[Γ(s)Γ(l+d/2)]^{−1}|Γ((s+l)/2+iη)|²γ^l[(α+γ)(β+γ)]^{−(s+l)/2}((α+γ)/(β+γ))^{iη}·₂F₁((s+l)/2+iη,(s+l)/2−iη;l+d/2;z).
(iii) *If s,s′ > 0 and s+s′ = d, then*
  Γ(s′)|Γ((s′+l)/2+iη)|^{−2}σ^{s′/2}·b̂_l^{(d)}[ℓ^{−s′}](τ) = Γ(s)|Γ((s+l)/2+iη)|^{−2}σ^{s/2}·b̂_l^{(d)}[ℓ^{−s}](τ).

*Proof.* (i) I_jG(p) = ∫G(p+w)dm_j(w) with a positive measure m_j on the closed cone Ω̄ = {w = (a,b,g): a,b,g ≥ 0, F(w) ≥ 0} ((3.1), (3.2) of [A]). So I_j[e^{−ℓ}] = e^{−ℓ}·c, c = ∫e^{−ℓ(w)}dm_j(w). With a = ϱ², b = ϱ′², g = ϱ²+ϱ′²−2ϱϱ′ξ we have ℓ(w) = Aϱ²+Bϱ′²−2γϱϱ′ξ, A = α+γ, B = β+γ, AB−γ² = σ.
For j = 1, c = ∫∫_{ℝ×ℝ}exp(−At²−Bt′²+2γtt′)dtdt′ = πσ^{−1/2}. For j > 1, expand exp(2γϱϱ′ξ); only even powers of ξ contribute, and all terms are ≥ 0. With ∫_{−1}^1ξ^{2k}(1−ξ²)^{(j−3)/2}dξ = Γ(k+½)Γ((j−1)/2)/Γ(k+j/2), ∫_0^∞ϱ^{j−1+2k}e^{−Aϱ²}dϱ = ½Γ(k+j/2)A^{−k−j/2} and (2k)! = 4^kk!Γ(k+½)/√π,
  c = (2^jπ^{j−1}/Γ(j−1))·(√π/4)Γ((j−1)/2)(AB)^{−j/2}Σ_kz^kΓ(k+j/2)/k! = (2^jπ^{j−1}/Γ(j−1))·(√π/4)Γ((j−1)/2)Γ(j/2)[AB(1−z)]^{−j/2} = π^jσ^{−j/2},
by Γ((j−1)/2)Γ(j/2) = 2^{2−j}√πΓ(j−1). The second formula follows from ℓ^{−s} = Γ(s)^{−1}∫_0^∞λ^{s−1}e^{−λℓ}dλ and Tonelli's theorem.
(ii) At (e^t,e^{−t},2cosh t−C) we have ℓ = Ae^t+Be^{−t}−γC, and |γC| ≤ 2γ < 2(AB)^{1/2} ≤ Ae^t+Be^{−t}. So ℓ^{−s} = Σ_n((s)_n/n!)γ^nC^n(Ae^t+Be^{−t})^{−s−n}, absolutely convergent, also after integration over t and ω. By Funk–Hecke ∫_S(2ω·e)^nP_l(ω·e)dσ = A_{l,n}, A_{l,l+2k} = 2π^{d/2}(l+2k)!/(k!Γ(l+k+d/2)), and A_{l,n} = 0 otherwise ([A], proof of Lemma 2.4).
The substitution t = u+½log(B/A) gives ∫(Ae^t+Be^{−t})^{−ν}e^{−iτt}dt = (AB)^{−ν/2}(A/B)^{iη}·½|Γ(ν/2+iη)|²/Γ(ν). As (s)_n/Γ(s+n) = 1/Γ(s), the sum is π^{d/2}Γ(s)^{−1}γ^l(AB)^{−(s+l)/2}(A/B)^{iη}Σ_kz^k|Γ((s+l)/2+k+iη)|²/(k!Γ(l+k+d/2)), as claimed.
(iii) Use (ii) for s′ and Euler's transformation with a = (s′+l)/2+iη, b = (s′+l)/2−iη, c = l+d/2: c−a = (s+l)/2−iη, c−b = (s+l)/2+iη, c−a−b = d/2−s′ = (s−s′)/2. So ₂F₁(a,b;c;z) = (1−z)^{(s−s′)/2}₂F₁((s+l)/2+iη,(s+l)/2−iη;c;z), and
  (AB)^{−(s′+l)/2}(1−z)^{(s−s′)/2} = (AB)^{−(s′+l)/2−(s−s′)/2}σ^{(s−s′)/2} = (AB)^{−(s+l)/2}σ^{(s−s′)/2}. ∎

**Lemma 5 (uniqueness).** *Let Z = {(t,C): t ∈ ℝ, −2 ≤ C ≤ 2, (t,C) ≠ (0,2)}, p(t,C) = (e^t,e^{−t},2cosh t−C) ∈ 𝒯, s > 1, and w(t,C) the value of M^{−s−1}μ^{1−s} at p(t,C). For all α,β,γ > 0 the function ℓ(p(t,C))^{−s}/w(t,C) is bounded on Z. If κ is a finite complex Borel measure on Z with ∫_Z ℓ(p(t,C))^{−s}w(t,C)^{−1}dκ = 0 for all α,β,γ > 0, then κ = 0.*

*Proof.* μ ≤ M gives w ≥ M^{−2s}. Also max(P,Q) ≥ M²/4, since the longest side is at most twice the longer one of the other two sides. So ℓ ≥ cM² and 2cosh t = P+Q ≥ M²/4; hence ℓ^{−s}/w and (2cosh t)^{−s}/w are bounded, and κ′ := (2cosh t)^{−s}w^{−1}κ is a finite measure. Put v = e^t/(2cosh t) ∈ (0,1) and c = C/(2cosh t) ∈ [−1,1]. Then ℓ/(2cosh t) = (α+γ)v+(β+γ)(1−v)−γc.
Take β = 1−γ, α = 1+x−γ with small γ > 0 and small real x: ∫(1+xv−γc)^{−s}dκ′ = 0. For |x|+|γ| < 1 the binomial series converges absolutely and uniformly in (v,c), so the left side is a power series in x and γ, and it vanishes on an open set. So all its coefficients vanish: ∫v^ic^kdκ′ = 0 for all i,k ≥ 0. By Weierstrass' theorem the image of κ′ on [0,1]×[−1,1] is 0. The map (t,C) ↦ (v,c) is injective, so κ′ = 0 and κ = 0. ∎

---

# 3. The operator □

**Lemma 6.** (i) *In the variables (P,Q,C), C = P+Q−R, V = P∂_P−Q∂_Q and □ = ∂_P∂_Q−∂_C². So V□ = □V. □ commutes with permutations of P,Q,R, and □p_s = ((s+1)/2)²p_{s+2}.*
(ii) *Let s = 2H−1, H ≥ 2 an integer, B = VL with L as in (2.1), (K1), (K2) of [A]. For n ≥ 0 let B_n = □^nB. Then B_n is a kernel of order s_n = s+2n with (A1) and (A2), and its first derivatives with respect to P, Q, R are O(M^{−s_n−1}μ^{−s_n−1}) on 𝒯.*
(iii) *I_2B_{n+1} = π²B_n for all n ≥ 0.*

*Proof.* (i) If P,Q,C are the variables, then ∂_R = −∂_C, and ∂_P, ∂_Q have to be replaced by ∂_P+∂_C, ∂_Q+∂_C. So □ = (∂_P+∂_C)(∂_Q+∂_C)−∂_C(∂_P+∂_Q+2∂_C) = ∂_P∂_Q−∂_C². V annihilates C. P∂_P−Q∂_Q commutes with ∂_P∂_Q and with ∂_C. The first term of p_s is ½C(PQ)^{−H}, and □[C(PQ)^{−H}] = H²C(PQ)^{−H−1}; the other two terms follow by symmetry.
(ii) B_n is symmetric in P,Q, homogeneous of degree −s−2n, and by (i) its vertex sum is c_B(H(H+1)⋯(H+n−1))²p_{s+2n}. *Bounds.* Let M = 1. If μ ≥ 1/4, use compactness. If μ = |y−z| < 1/4, the proof of Lemma 2.1 of [A] shows B ∈ 𝒯_{1−H}, where 𝒯_w is the set of finite sums of (P−Q)^aR^bg(P,Q,R), a ≥ 0 and b integers, g smooth, b+a/2 ≥ w. There it is also shown that □ maps 𝒯_w to 𝒯_{w−1}. Clearly ∂_P,∂_Q,∂_R map 𝒯_w to 𝒯_{w−1}. As (P−Q)² ≤ 4R, elements of 𝒯_w are O(R^w).
So |B_n| ≤ CR^{1−H−n} = Cμ^{1−s_n}, and the first derivatives are O(R^{−H−n}) = O(μ^{−s_n−1}). If μ = |x−y| < 1/4, the same holds with the classes 𝒯′_w of that proof ((Q−R)^aP^bg), and the case μ = |x−z| follows by symmetry. The general case follows by homogeneity.
(iii) Let E = π^{−1}F^{−1/2} on Ω = {a,b,g > 0, F > 0} and E = 0 elsewhere. E is locally integrable and homogeneous of degree −1. By (3.1) of [A], I_2G(p) = π²∫G(p+w)E(w)dw. Lemma 4(i) with j = 2 gives ∫e^{−ℓ(w)}E(w)dw = σ^{−1}. So the distribution □E−δ₀ is tempered, supported in the closed convex cone Ω̄ ⊂ [0,∞)³, and its Laplace transform σ·σ^{−1}−1 is 0 for all α,β,γ > 0. Hence □E = δ₀. (E is the fundamental solution of the wave operator □ in 2+1 variables.)
Fix p ∈ 𝒯 and let g(w) = B_n(p+w). For w ∈ Ω̄ the point p+w belongs to 𝒯, and there μ² ≥ min(P,Q,R) > 0, M² ≥ c(1+|w|). g is smooth in a neighbourhood of Ω̄. By (ii), for w ∈ Ω̄: |g|,|∇g| ≤ C(1+|w|)^{−(s_n+1)/2} and |□g| = |B_{n+1}(p+w)| ≤ C(1+|w|)^{−(s_n+3)/2}.
Let χ ∈ C_c^∞(ℝ³), χ = 1 near 0, χ_N(w) = χ(w/N). Then g(0) = ⟨□E,χ_Ng⟩ = ∫E□(χ_Ng)dw = ∫Eχ_N□g dw+O((N^{−1}+N^{−2})N^{−(s_n+1)/2}·N²), since ∫_{|w|≤cN}E dw = O(N²). As s_n > 1, the error tends to 0, and ∫E|□g|dw < ∞ because (s_n+3)/2 > 2. So B_n(p) = g(0) = ∫E□g dw = π^{−2}I_2B_{n+1}(p). ∎

**Lemma 7.** *If i,j ≥ 1 are integers and I_{i+j}|G| < ∞, then I_i(I_jG) = I_{i+j}G.* (Fubini's theorem, since for integers j I_jG(P,Q,R) = ∬_{ℝ^j×ℝ^j}G(P+|t|²,Q+|t′|²,R+|t−t′|²)dtdt′.) ∎

---

# 4. Proof of Theorem 8

**(a)** Let j = s−s′ ≥ 1. By Lemma 3.3 of [A] (s−j = s′ > 1), B′ = I_jB is a kernel of order s′ with (A1), (A2). Fix l and τ, and write B(p(t,C)) = β(t,C), so B(rp(t,C)) = r^{−s}β(t,C). Every point of 𝒯 is rp(t,C) for exactly one r > 0 and one (t,C) ∈ Z.
*Both sides of (8.1) are given by finite measures.* Consider all measurable functions B on 𝒯, homogeneous of degree −s, with |B| ≤ const·M^{−s−1}μ^{1−s}, that is, with β/w bounded. By (2.4) of [A] and s−1 < d, ∫∫w(t,2ω·e)dσdt < ∞. So b̂_l^{(d)}[B](τ) = ∫_Z(β/w)dκ₀ with a finite complex measure κ₀ on Z. Similarly
  b̂_l^{(d)}[I_jB](τ) = ∫_ℝ∫_{S^{d−1}}∫_{Ω̄}B(p(t,2ω·e)+w′)dm_j(w′)P_l(ω·e)e^{−iτt}dσ(ω)dt.
With B replaced by M^{−s−1}μ^{1−s} and with absolute values this is at most ∫∫(I_j[M^{−s−1}μ^{1−s}])(p(t,2ω·e))dσdt, and by Lemma 3.2 of [A] (with A = s+1 > j, E = s−1 > j) I_j[M^{−s−1}μ^{1−s}] ≤ CM^{−s′−1}μ^{1−s′}. This is integrable by (2.4) of [A] for the order s′. As B(p(t,2ω·e)+w′) = r^{−s}β(t₁,C₁) for p(t,2ω·e)+w′ = rp(t₁,C₁), we get b̂_l^{(d)}[I_jB](τ) = ∫_Z(β/w)dκ_j with a finite complex measure κ_j on Z.
*They agree on the functions ℓ^{−s}.* These functions belong to the class just considered (Lemma 5). By Lemma 4(i) and then (iii), with j = s−s′,
  b̂_l^{(d)}[I_jℓ^{−s}](τ) = π^jΓ(s′)Γ(s)^{−1}σ^{−j/2}b̂_l^{(d)}[ℓ^{−s′}](τ) = π^j|Γ((s′+l)/2+iη)/Γ((s+l)/2+iη)|²b̂_l^{(d)}[ℓ^{−s}](τ).
So with q = π^j|Γ((s′+l)/2+iη)/Γ((s+l)/2+iη)|², which does not depend on α,β,γ, the finite measure κ_j−qκ₀ is orthogonal to all ℓ^{−s}/w. By Lemma 5 κ_j = qκ₀. This is (8.1).

**(b)** Let j = s′−s ≥ 1, an integer, and n = j/2 or n = (j+1)/2. By Lemma 6(ii) □^nB is a kernel of order s+2n with (A1), (A2). If j is even, this is B′. If j is odd, the order is s′+1 and B′ = π^{−1}I_1□^nB is a kernel of order s′ with (A1), (A2) by Lemma 3.3 of [A].
By Lemma 3.2 of [A] I_{2n}|□^nB| < ∞ (s+2n−1 > 2n). So by Lemmas 6(iii) and 7, I_{2n}□^nB = I_2(I_2(⋯I_2□^nB)) = π^{2n}B. If j is even, this says I_jB′ = π^jB; if j is odd, I_jB′ = π^{−1}I_jI_1□^nB = π^{−1}I_{2n}□^nB = π^{2n−1}B = π^jB.
Now apply (a) to the kernel B′ of order s′: the hypotheses are s′+s = d, s′−s = j ≥ 1, s > 1. It gives π^jb̂_l^{(d)}[B](τ) = π^j|Γ((s+l)/2+iη)/Γ((s′+l)/2+iη)|²b̂_l^{(d)}[B′](τ), which is (8.2).

**Consequence.** The factor |Γ((s′+l)/2+iη)/Γ((s+l)/2+iη)|² is a continuous positive function of τ, because s,s′ > 0, and by Stirling's formula it is ≥ c_l(1+|τ|)^{s′−s}. So the lower bounds in (A3) for B give those for B′. ∎

---

# 5. Proof of Theorems 9 and 10

**Theorem 9.** Let B = VL be the form of order 13 of [A], Proposition 4.1. It satisfies (K1), (K2), and by Proposition 2.5 of [A] it satisfies (A3)_N for every integer N ≥ 15. So (13,N) is positive with the kernel B. By Theorem 8(b) (s = 13, s′ = N−13) the pair (N−13,N) is positive for every integer N ≥ 27, and (13,26) is positive as well.
Now let s > 1 be real and s < d ≤ s+13. Choose an integer N ≥ 26 with N ≥ s+14 and N > d. The pair (s₁,d₁) = (N−13,N) is positive. Put j = s₁−s ≥ 1. Then d₁−d = N−d ≥ N−13−s = j, and s₁−j = s satisfies 1 < s < d. By Theorem 3(ii) of [A], (s,d) is positive. ∎

*Example (d−s ≤ 5, by hand).* For s = 5 the form of [A] is L = L₀+(3/2)(P−Q)(P−R)(Q−R)R(PQR)^{−3} with Π(x,e) = ½[(3x+1)²+e], which is visibly positive for x = (n−1)/2. So □^nVL, n = 1,2,3,…, is an explicit rational function of P,Q,R that is positive for the pair (5+2n,10+2n), and all pairs with d−s ≤ 5 are positive. No computer is needed for this case.

**Theorem 10.** (i) All kernels in Table 2 of [A] and Table 4 of [A3] have the form VL with (2.1), (K1), (K2) (with K = 0), and s₁ is odd. If d₁ < 2s₁, then 2s₁−d₁ ≥ 1 and Theorem 8(a) applies; if d₁ > 2s₁, Theorem 8(b) applies.
(ii) The new pairs from (i) are

| (s₁,d₁) | new pair (d₁−s₁,d₁) | | (s₁,d₁) | new pair |
|---|---|---|---|---|
| (15,56), (17,56), (19,56) | (41,56), (39,56), (37,56) | | (43,57), (49,57) | (14,57), (8,57) |
| (21,53), (23,53), (25,53) | (32,53), (30,53), (28,53) | | (49,65), (61,76) | (16,65), (15,76) |
| (27,53), (29,53), (31,53) | (26,53), (24,53), (22,53) | | (101,115) | (14,115) |
| (33,53), (35,53), (37,53) | (20,53), (18,53), (16,53) | | (201,214), (401,412) | (13,214), (11,412) |

Each pair gives a rectangle by Theorem 3 of [A] and a segment {(s₁,d): s₁ < d ≤ d₁}. For d ≤ 53 and an integer n with 14 ≤ n ≤ d−14 these cover (n,d): for d = 53 the odd numbers 15,…,37 occur as orders in Table 2 with d₁ ≥ 53, the even numbers 16,…,32 occur as new orders with d₁ ≥ 53, (34,53), (36,53), (38,53) are dual to (19,53), (17,53), (15,53), and (14,53), (39,53) are covered by Theorem 1(d) of [A] with (43,57) (codimension 14 for (39,53)) and by (14,57).
For d ≤ 52 and for real s the program `code_A4/ranges.py` (exact arithmetic with quarter-integers; all intervals have integer end points) checks the union of all intervals; Theorem 8(a) is also used for real s with 2s−d ≥ 1. The first integer pairs that are not covered are (20,54),…,(34,54). ∎

**All ranges together.** For a codimension bound m, all pairs with d−s ≤ m and s ≤ S(m) (s real) are positive, where

| m | ≤ 13 | 14 | 15 | 16 | 17 | 19 | 20 | 21 | 22 | 24 | 26 | 28 | 30 | 32 | 36 | 37 | 38 | 45 | any |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S(m) | ∞ | 100 | 60 | 48 | 38 | 36 | 32 | 31 | 30 | 28 | 26 | 24 | 22 | 20 | 19 | 18 | 17 | 16 | 13 |

For integers n ≥ 14: (n,d) is positive for d ≤ 115 (n = 14), d ≤ 76 (n = 15), d ≤ 65 (n = 16), d ≤ 53 (all n).

---

# 6. Proof of Theorem 11

Let s ≥ 61 and d−s ≥ 32, and suppose that (s,d) is positive. By [A2, Theorem 6] d−s < 60. So s−(d−s) > 1, and Theorem 8(a) shows that (d−s,d) is positive. Its order is d−s ≥ 32 and its codimension is s ≥ 60. This contradicts [A2, Theorem 6]. ∎

So everything that is known about the set of positive pairs is symmetric in the coordinates (s,d−s): it contains all pairs with min(s,d−s) ≤ 13, and no pair with min(s,d−s) ≥ 32 and max(s,d−s) ≥ 61. (For general kernels Theorem 8(a) goes only from the larger to the smaller order; for the forms VL Theorem 8 works in both directions.) For the integers k = 14,…,31 it is not known whether there are infinitely many positive integer pairs with min(s,d−s) = k. [numerical] Linear programming suggests: no for k ≥ 15 (see [A3], Section 3, item 4).

---

# 7. Checks and remarks

1. *Exact test of (8.2).* `code_A4/check_duality.py` (standard library) computes □^kL as a Laurent polynomial for the forms of order 5, 7, 9, 11 (k ≤ 7) and 13 (k ≤ 5), and compares the two sides of (8.2) in dimension 2s+2k, computed from the closed formula (2.9) of [A], as polynomials in x and e (values on a grid that is large enough). They are equal in all 33 cases with k ≥ 1 (this is a proof of (8.2) for these cases, independent of Sections 2–4). It also checks the vertex sums. Output: `check_duality.out`.
2. *Test by quadrature.* `code_A4/check_quadrature.py` computes the multipliers of VL and V□^kL directly by two-dimensional quadrature of the kernels, for (s,k) = (5,1), (5,2), (7,1), (7,3), (9,2), (11,1) and l = 0,1,2,3,6, τ = 0.6, 2, 5. The largest relative difference in (8.2) is 1.6·10⁻⁶. No formula for multipliers is used in this test. `code_A4/check_fibre.py` tests (8.1) in the same way, with I_jB computed as a triple integral, for (s,d) = (7,10), (7,11), (9,13), l = 0,…,3, τ = 1, 3: the quotient of the two sides is 1 within 4 % (mostly within 1 %; the grids are coarse).
3. *A second proof of (8.2) for even j (sketch, not used).* If B = ΣC^nk_n(P,Q) has the coefficients m_n(τ) of [A], 2.3, then □ = ∂_P∂_Q−∂_C² gives m_n[□^kB] = Σ_i(−1)^i binom(k,i)((n+2i)!/n!)|((s+n)/2+i+iη)_{k−i}|²m_{n+2i}[B]. Insert this in b̂_l^{(D)} = Σ_kA_{l,l+2k}m_{l+2k}. The coefficient of m_{l+2J}[B] becomes a terminating ₃F₂(1).
 For D = 2s+2k it is balanced, and the Pfaff–Saalschütz formula gives the value |((s+l)/2+iη)_k|², independent of J. (The rearrangement is absolutely convergent for large D; continue analytically in D.)
4. *Meaning.* For x = 0 the kernel B′ is a constant multiple of the Fourier transform of (y,z) ↦ B_0(y,z) on ℝ^d×ℝ^d, evaluated at (ξ,−ζ): the Fourier transform of ℓ^{−s} is a multiple of σ^{d/2−s}(β|ξ|²+α|ζ|²+γ|ξ−ζ|²)^{−(d−s)}, and I_{2s−d}ℓ^{−s} is a multiple of σ^{d/2−s}ℓ^{−(d−s)}. The Riesz kernel of order s has a multiple of the Riesz kernel of order d−s as its Fourier transform, and the Fourier transform preserves positivity of quadratic forms.
 In dimension d = 2s every kernel of order s is its own Fourier transform. Theorem 3(i) of [A] (restriction to a subspace) is the dual statement of Theorem 3(ii) (integration over fibres).
5. *The kernel of [I].* □ maps L₀ of order s to a multiple of L₀ of order s+2. So the kernel of [I] is mapped to itself by the duality; this explains the symmetry of the condition min(s,d−s) ≤ s_d in [I].
6. *Correction to [A3].* The remark in [A3], Section 3, item 3, that a proof for all s at fixed codimension d−s ≥ 4 seems to need an asymptotic analysis, is wrong: Theorem 9 is such a proof for d−s ≤ 13. The form □^nVL has about n² terms, in agreement with the numerical observation that a fixed finite set of indices is not enough.
7. *Edge cases.* s = d/2: nothing to prove. In Theorem 8(a) the condition s−s′ ≥ 1 is needed because I_j is a positive operator only for j ≥ 1 (or j = 0). l = 1, τ = 0: both sides of (8.1) are positive.
8. *Is the result too strong?* For integer s the measures H^s on s-planes must be in the null space of all forms B_x. In dimension d the planes contain only spherical harmonics of even degree l, at τ = 0; b̂_l(0) = 0 for even l is preserved by (8.1) and (8.2).

---

# 8. Match with the sheets

"Proved range" now: **1 < s < d with min(s,d−s) ≤ 13, or d ≤ 51 (d ≤ 53 if s is an integer), or (s,d) in one of the rectangles of Section 5.** Open range: s > 13, d−s > 13, d ≥ 52 (d ≥ 54 for integers), minus the rectangles.

| Sheet | Question | Answered now | Open |
|---|---|---|---|
| N050 | R^n bounded on L²(H^n|_E), 0 < H^n(E) < ∞ ⟹ E n-rectifiable | n ≤ 13 or d−n ≤ 13 in every dimension; all n if d ≤ 53 | n ≥ 14, d−n ≥ 14, d ≥ 54, minus the rectangles |
| N046 | n-AD-regular, bounded R^n_ν ⟹ uniformly rectifiable | the same integer pairs (independent of the preprint quoted on the sheet) | — |
| N037 | geometric criterion for R^n_ν | the same integer pairs | as N050 |
| N041 | bounded R^s_ν ⟹ Wolff energy; γ_{s,+} and the Riesz capacity, s ∉ ℤ | proved range | open range |
| N045 | no non-zero finite measure with H^s(supp ν) < ∞ and bounded R^s_ν, s ∉ ℤ | proved range | open range |
| N056 | all homogeneous kernels bounded ⟹ Wolff energy | proved range (the Riesz kernels suffice) | open range |

---

# 9. Novelty and credit

Inside the project the duality and Theorem 9 belong to [D] (see the remark on priority at the beginning); the proof there uses the Fourier transform directly, with a dyadic decomposition for the bound (A2). The proof here is different: no Fourier transform, no derivative bounds, the two operators I_j and □.
The ingredients are classical: the Fourier transform of homogeneous functions, Euler's transformation, and M. Riesz' integrals for the wave operator □ (I_j is π^j times his fractional integral □^{−j/2}; if (P,Q,C) is read as the Gram matrix of the vectors y−x, z−x, then □ is Cayley's operator for symmetric 2×2 matrices). No literature search was made for this file; see [D] for the search on the duality.

---

# 10. What an auditor should attack hardest

1. Lemma 4(iii): the parameters in Euler's transformation (a two-line computation, but everything rests on it). Test it numerically for one triple (α,β,γ).
2. Theorem 8(a): that both sides are given by *finite* measures on Z (Lemma 3.2 of [A] with E = s−1 > j, i.e. s′ > 1), and Lemma 5.
3. Lemma 6(iii): the bounds of ∇B_n and □B_n on p+Ω̄ and the cut-off argument; the constant π².
4. Lemma 6(ii): that the classes 𝒯_w, 𝒯′_w in the proof of Lemma 2.1 of [A] are mapped by □ as stated.
5. Theorem 9: that the form of order 13 satisfies (A3)_N for every N ≥ 15 (Propositions 2.5 and 4.1 of [A]), and the use of Theorem 3(ii) with real j.

---

# 11. Proposed text for the sheets (LaTeX)

The sheets already contain the ranges of [D]. Two sentences could be added.

On N041 (and N037), where the kernels of the new pairs are described:
```latex
If $d-2s=2k$ is a positive even integer, the kernel for the pair $(d-s,d)$ is again a rational function of $P=|x-y|^2$, $Q=|x-z|^2$, $R=|y-z|^2$: it is $\Box^kB$, where $B$ is the kernel for $(s,d)$ and
$\Box=\partial_P\partial_Q+\partial_Q\partial_R+\partial_R\partial_P$; its multipliers are those of $B$ times $\prod_{i<k}\bigl(((s+l)/2+i)^2+\tau^2/4\bigr)$.
```
On all sheets, where the limits of the method are described: "$s\ge62$ and $d-s\ge36$, or $s\ge32$ and $d-s\ge60$" can be replaced by "$s\ge61$ and $d-s\ge32$, or $s\ge32$ and $d-s\ge60$" (Theorem 11).

No new entries in the bibliography are needed.
