Curated by Paata Ivanisvili

# N113: the eighth Busemann–Petty problem has a positive answer in all sufficiently high dimensions

**Target:** volume-product-global (N112, N113). **Constructor pass A, second file.** Tuesday 22 December 2026. Continues `constructor_A.md` of this folder ([A], md5 cfd4a173b74eff0e8b6d00b7e181d94a), which contains the fifth problem.

**STATUS: PROVED (to be audited)** for n ≥ n₀, n₀ an absolute constant that is not computed: if the surface area measure of an origin-symmetric convex body K ⊂ ℝⁿ has the density C·|K∩u^⊥|^{n+1}, then K is an ellipsoid. No smoothness and no closeness to an ellipsoid is assumed. With [A], Theorem 1, both problems have a positive answer for n ≥ n₀. **Not claimed:** anything for a specific dimension.
The scheme of the proof (Sections 3, 4, 6, 7) is due to the coordinator; I checked every step, supplied the missing details (Lemma 7, Lemma 8, the normalization, Section 5), and wrote the proof.

---

# 1. Claim

> **Notation.** S = S^{n−1}, σ the uniform probability measure on S, E the mean over S, κ_n = |Bⁿ|. K ⊂ ℝⁿ is an origin-symmetric convex body with support function h_K, radial function ρ_K, polar body K°, surface area measure S_K on S; A_K(u) = |K∩u^⊥|.
>
> **Theorem 3.** There is an absolute constant n₀ such that for n ≥ n₀ the following holds. If S_K is absolutely continuous with respect to σ and dS_K/dσ = c·A_K^{n+1} almost everywhere on S with a constant c > 0, then K is an ellipsoid.

| Item | Content | Tag |
|---|---|---|
| Section 2 | what is used from [A] | proved in [A] |
| Lemma 6 | chain of deficits (Minkowski, Hölder, Blaschke–Santaló) | [proved] |
| Lemma 7 | K is close to a ball in volume; stability remark | [proved] |
| Section 5 | δ ≤ n^{−19}; all central sections almost equal | [proved] |
| Lemma 8 | upper bound for h_K | [proved] |
| Theorem 3 | | [proved] |

**Black boxes:** those of [A] (Klartag's bound for the Poincaré constant, Carbery–Wright, Borell, Busemann's theorem, Blaschke–Santaló); Minkowski's first inequality and Minkowski's uniqueness theorem; Alexandrov's theorem on second derivatives of convex functions.

Constants C, c > 0 are absolute and may change from line to line; n is larger than a suitable absolute constant.

---

# 2. What is used from [A]

*Linear invariance.* The hypothesis of Theorem 3 is invariant under linear maps of K (sheet N113; Alfonseca, Nazarov, Ryabogin, Yaskin 2021, §2; Lutwak 1991). So by [A, Lemma 1] we may assume that K is a dilate of a body in the position of that lemma. The dilation factor will be chosen in Section 3; the functions r, G, the numbers S, b and all statements quoted below do not depend on it.

*Notation of* [A]. r = ρ_K^{n−1}/Eρ_K^{n−1}; G = Rr, R the mean over great subspheres; A_K = const·G, EG = 1, c ≤ G ≤ C. r_k is the part of r of degree k, r_2 = 0, E_k = k(k+n−2), λ_k the multiplier of R. S = E|∇G|² = Σ_{k≥4}E_kλ_k²‖r_k‖² (the letter S is also used for the sphere). M is the convex body with h_M = 1/G; d = log h_M−log ρ_M ≥ 0, b = Ed. We use:
 (Q1) E_kλ_k² ≤ Cn^{−3} for all even k ≥ 4 ([A, 3.2]).
 (Q2) b ≤ CnS, and b ≤ C_{k₀}(S+(nS)²+n^{1−k₀/4}) for even k₀ ≥ 4 ([A, Lemma 5]).
 (Q3) nb ≤ C(log n)⁴/n ([A, proof of Theorem 2]).
 (Q4) *If a dilate of K satisfies δ := E|ρ_K^n−1| ≤ c, then ‖r_k‖ ≤ C_{k,q}δ^{1−1/q} for even k ≥ 4 and integers q ≥ 2, n ≥ n(k,q).* This is [A, Section 6, Step 2]. Its proof uses the position, and the closeness to B only in the form E|r−1| ≤ Cδ, E|r_*−1| ≤ Cδ, r_* = ρ_K^n/Eρ_K^n. Both follow from E|ρ_K^n−1| ≤ δ, since |x^{(n−1)/n}−1| ≤ |x−1| for x ≥ 0.

Put g = log G, ḡ = Eg, t = n(g−ḡ). So Et = 0.

---

# 3. The chain of deficits

Let K be as in Theorem 3. Lebesgue measure on S is nκ_nσ, so S_K = nκ_nf·σ with f = c₁G^{n+1}, c₁ > 0. Write h = h_K, ρ = ρ_K. Let μ be the probability measure dμ = G^ndσ/EG^n = e^tdσ/Ee^t, and
 w = log(hG)−ḡ, so that log h = w−(g−ḡ), h^{−n} = e^{−nw}e^t. (3.1)
**We fix the dilation factor of K by E_μw = 0.** Let D_K = −log(|K||K°|/κ_n²), D_M = −log(|M||M°|/κ_n²); both are ≥ 0 by the Blaschke–Santaló inequality, and D_M ≤ nb by Jensen's inequality ([A, proof of Theorem 2]).

**Lemma 6.** D_K+n log E_μe^w+log E_μe^{−nw} ≤ D_M ≤ nb, *and the three terms on the left are ≥ 0.*

*Proof.* With h_M = 1/G,
 V₁(K,M) = (1/n)∫h_MdS_K = κ_nE[h_Mf] = κ_nc₁EG^n, |K| = (1/n)∫h dS_K = κ_nc₁E[hG^{n+1}] = κ_nc₁EG^n·E_μ[hG] = V₁(K,M)·e^{ḡ}E_μe^w,
 |M°| = κ_nEG^n, |K°| = κ_nEh^{−n} = κ_nE[G^n(hG)^{−n}] = |M°|e^{−nḡ}E_μe^{−nw}.
Minkowski's inequality V₁(K,M)ⁿ ≥ |K|^{n−1}|M| becomes |K| ≥ e^{nḡ}(E_μe^w)ⁿ|M|. Multiply by the formula for |K°|: |K||K°| ≥ (E_μe^w)ⁿE_μe^{−nw}|M||M°|. This is the inequality. As E_μw = 0, Jensen's inequality gives E_μe^w ≥ 1 and E_μe^{−nw} ≥ 1. ∎

Consequently, as nb ≤ 1,
 0 ≤ D_K ≤ nb, 1 ≤ E_μe^w ≤ e^b, 1 ≤ E_μe^{−nw} ≤ e^{nb} ≤ 1+2nb. (3.2)

---

# 4. K is close to B in volume

Let m(x) = min(x²,|x|). We use c·m(x) ≤ e^x−1−x for all real x; e^x−1−x ≤ m(x) for x ≤ 1; and m(x+y) ≤ C(m(x)+m(y)). If ν is a probability measure, E_νx = 0 and E_νe^x ≤ 1+θ, θ ≤ 1, then E_νm(x) ≤ Cθ, so E_ν|x| ≤ C(θ+θ^{1/2}), and
 E_ν|e^x−1| ≤ E_ν(e^x−1−x)+E_ν|x| ≤ Cθ^{1/2}. (4.1)

**Lemma 7.** *With the normalization of Section 3,* δ := E|ρ^n−1| ≤ C(nb)^{1/2}.

*Proof.* (i) *Ee^t ≤ e^{nb}.* By the Blaschke–Santaló inequality for M, Eρ_M^n·EG^n ≤ 1. By Jensen's inequality Eρ_M^n ≥ exp(nE log ρ_M) = exp(−nḡ−nb), since E log h_M = −ḡ. So Ee^t = e^{−nḡ}EG^n ≤ e^{nb}. By (4.1) for σ, E|e^t−1| ≤ C(nb)^{1/2}.
(ii) By (3.2) and (4.1) for μ and x = −nw, E_μ|e^{−nw}−1| ≤ C(nb)^{1/2}. By (3.1),
 E|h^{−n}−1| ≤ E|e^{−nw}−1|e^t+E|e^t−1| = Ee^t·E_μ|e^{−nw}−1|+E|e^t−1| ≤ δ₁ := C(nb)^{1/2}.
(iii) h^{−1} is the radial function of K°. So |K°| ≤ (1+δ₁)κ_n and |K°∩B| = κ_nE min(h^{−n},1) ≥ (1−δ₁)κ_n. The polar body of K°∩B is conv(K∪B). By the Blaschke–Santaló inequality
 |K∪B| ≤ |conv(K∪B)| ≤ κ_n²/|K°∩B| ≤ κ_n/(1−δ₁).
On the other hand |K| = e^{−D_K}κ_n²/|K°| ≥ e^{−nb}κ_n/(1+δ₁). So
 κ_nδ = |K△B| = 2|K∪B|−|K|−|B| ≤ κ_n(2/(1−δ₁)−e^{−nb}/(1+δ₁)−1) ≤ Cκ_n(δ₁+nb) ≤ Cκ_n(nb)^{1/2}. ∎

*Remark.* Part (iii) is a stability statement without dimensional constants: if K° is close to B in volume and |K||K°| is almost maximal, then K is close to B in volume.

---

# 5. All central sections of K are almost equal

By (Q3) δ is small. By (Q4), (Q1) and [A, Lemma 3], for fixed even k₀ and q, S ≤ C_{k₀,q}(n^{−3}δ^{2−2/q}+n^{1−k₀/2}). With (Q2) and Lemma 7, δ² ≤ Cnb ≤ C_{k₀,q}(n^{−2}δ^{2−2/q}+n^{2−k₀/4}), exactly as in [A, Section 6, Step 3]. So with q = 20, k₀ = 180
 δ ≤ n^{−19}, S ≤ n^{−30}, nb ≤ Cn²S ≤ n^{−27}. (5.1)

*For all u ∈ S: |A_K(u)/κ_{n−1}−1| ≤ Cn^{−8}.* (5.2)
Proof. *First,* h ≥ cn^{−1/2}. K = sK₀ with K₀ in the position of [A, Lemma 1]. Let X be uniform in K. As |K△B| ≤ δκ_n, P(|X| ≥ ½) ≥ ⅓, so E|X|² ≥ 1/12; and E|X|² ≤ Cs²n. So s² ≥ c/n, and h(u)² ≥ E⟨X,u⟩² ≥ cs² ≥ c/n.
Let F(τ) = |K∩{⟨x,u⟩ = τ}| and F_B(τ) = κ_{n−1}(1−τ²)_+^{(n−1)/2}. Then ∫|F−F_B|dτ ≤ |K△B| ≤ κ_nδ ≤ κ_{n−1}δ. F is even, and F^{1/(n−1)} is concave on [−h(u),h(u)]; so F does not increase on [0,∞).
With s = δ^{1/3}: F(0) ≥ s^{−1}∫_0^sF ≥ F_B(s)−κ_{n−1}δ/s ≥ κ_{n−1}(1−ns²−δ^{2/3}) ≥ κ_{n−1}(1−Cn^{−11}).
With s = δ^{1/2} ≤ n^{−9.5} < h(u): F(τ) ≥ F(0)(1−τ/h(u))^{n−1} ≥ F(0)(1−Cn^{3/2}τ) for 0 ≤ τ ≤ s, so sF(0)(1−Cn^{3/2}s) ≤ ∫_0^sF ≤ κ_{n−1}(s+δ), and F(0) ≤ κ_{n−1}(1+δ^{1/2})/(1−Cn^{3/2}δ^{1/2}) ≤ κ_{n−1}(1+Cn^{−8}). ∎

Since G = A_K/EA_K, (5.2) gives |G−1| ≤ Cn^{−8} on S, hence |g−ḡ| ≤ Cn^{−8}, |t| ≤ Cn^{−7}, and G^n, G^{n+1}, e^{ḡ}, dμ/dσ are 1+O(n^{−7}), uniformly on S.

*The constant c₁.* By (3.1), |K°|/κ_n = Eh^{−n} = Ee^t·E_μe^{−nw} = 1+O(n^{−7}), so by (3.2) |K|/κ_n = e^{−D_K}κ_n/|K°| = 1+O(n^{−7}). By the formula for |K| in the proof of Lemma 6, |K|/κ_n = c₁EG^n·e^{ḡ}E_μe^w. So c₁ = 1+O(n^{−7}), and there is ε = Cn^{−7} with
 1−ε ≤ f ≤ 1+ε on S, |K| ≤ (1+ε)κ_n. (5.3)

---

# 6. An upper bound for h

**Lemma 8.** h ≤ 1+Cn^{−3} *on S.*

*Proof.* (i) *(Δ+n−1)h ≥ (n−1)(1−ε) on S in the sense of distributions.* Extend h to ℝⁿ as a homogeneous function of degree 1. By Alexandrov's theorem h has for almost every u ∈ S a second-order expansion at u, with ∂h(y) ⊂ ∇h(u)+D²h(u)(y−u)+o(|y−u|)B for y → u; D²h(u)u = 0, and we write H(u) for the restriction of D²h(u) to u^⊥. The distribution D²h is a measure with values in the non-negative matrices, and D²h(u) is the density of its absolutely continuous part. So (Δ+n−1)h ≥ tr H(u)dσ as measures on S.
 *Claim: f(u) ≤ det H(u) for almost every u.* Let u be a point as above that is also a Lebesgue point of f, and ω_s the spherical cap of radius s about u. S_K(ω_s) is the (n−1)-dimensional measure of the set τ_s of the points of ∂K that have an outer normal in ω_s. For small s the orthogonal projection to u^⊥ is injective on τ_s up to a set of measure 0, with Jacobian ≥ cos s almost everywhere, because the normals lie in ω_s. And τ_s ⊂ ∪_{y∈ω_s}∂h(y) ⊂ ∇h(u)+D²h(u)(ω_s−u)+o(s)B. So S_K(ω_s) ≤ (cos s)^{−1}|H(u)(sB_{u^⊥})+o(s)B_{u^⊥}| = κ_{n−1}s^{n−1}(det H(u)+o(1)). Divide by the measure κ_{n−1}s^{n−1}(1+o(1)) of ω_s; S_K has the density f with respect to the Lebesgue measure of S. This is the claim.
 By the inequality of the arithmetic and the geometric mean tr H ≥ (n−1)(det H)^{1/(n−1)} ≥ (n−1)f^{1/(n−1)} ≥ (n−1)(1−ε).

(ii) *Q(x) = h(x)−(1−ε)|x| is subharmonic in ℝⁿ.* For a function that is homogeneous of degree 1, ΔQ(x) = |x|^{−1}((Δ_S+n−1)Q|_S)(x/|x|), and this is ≥ 0 outside 0 by (i). The origin carries no mass, since Q = O(|x|), ∇Q = O(1) and n ≥ 2.

(iii) *Mean value.* Let u ∈ S, R ≥ 1. By (ii), Q(u) is at most the mean of Q over the ball B(u,R), and Q is even. So
 Q(u) ≤ |B_R|^{−1}∫_{B_R}½(Q(y+u)+Q(y−u))dy ≤ |B_R|^{−1}∫_{B_R}Q(y)dy+|B_R|^{−1}∫_{B_R}[½(h(y+u)+h(y−u))−h(y)]dy,
because ½(|y+u|+|y−u|) ≥ |y|. The first term is (n/(n+1))R·EQ. In the second one, since h is even, the integral is ∫_{B_R+u}h−∫_{B_R}h = ∫_{(B_R+u)∖B_R}[h(y)−h(u−y)]dy (the map y ↦ u−y exchanges B_R and B_R+u), and h(y)−h(u−y) = h(y)−h(y−u) ≤ h(u). The set (B_R+u)∖B_R has a volume ≤ κ_{n−1}R^{n−1}. As κ_{n−1}/κ_n ≤ C√n,
 h(u)−(1−ε) ≤ R·max(EQ,0)+C√n·h(u)/R.
By (5.3), (1−ε)Eh ≤ E[hf] = |K|/κ_n ≤ 1+ε, so EQ = Eh−(1−ε) ≤ 4ε. Hence h(u)(1−C√n/R) ≤ 1+4εR. With R = (√n/ε)^{1/2} ≥ n^{3.5}, h(u) ≤ 1+C(ε√n)^{1/2} ≤ 1+Cn^{−3}. ∎

---

# 7. The linear regime, and the end of the proof

Let η = n²S. By (Q2), nb ≤ Cη, and η ≤ n^{−28}. Let ψ = log h; by (3.1) nψ = nw−t.

(1) *E m(nψ) ≤ Cη.* By (3.2), E_μm(nw) ≤ CE_μ(e^{−nw}−1+nw) ≤ Cnb ≤ Cη, and dμ/dσ ≥ ½; so E m(nw) ≤ Cη. The function g is even, the smallest positive eigenvalue of −Δ on even functions on S is 2n, and |∇g| = |∇G|/G; so Et² = n²E(g−ḡ)² ≤ (n/2)E|∇g|² ≤ CnS = Cη/n. Now use m(x+y) ≤ C(m(x)+m(y)) and m(t) ≤ t².

(2) *|E nψ| ≤ Cη.* As Et = 0 and E_μw = 0, E nψ = E nw = E[nw(1−dμ/dσ)], and |1−dμ/dσ| ≤ C(|t|+E|t|) ≤ Cn^{−7}. So |E nψ| ≤ CE|nw|1_{|nw|>1}+C(E(nw)²1_{|nw|≤1})^{1/2}(Et²)^{1/2} ≤ Cη.

(3) *Eρ^n ≥ 1−Cη.* By (3.1), |K°|/κ_n = Ee^t·E_μe^{−nw} ≤ (1+Et²)(1+2nb) ≤ 1+Cη (e^t ≤ 1+t+t² as |t| ≤ 1). So Eρ^n = |K|/κ_n = e^{−D_K}κ_n/|K°| ≥ (1−nb)(1−Cη) ≥ 1−Cη.

(4) *Eh^n ≤ 1+Cη and E(h^n−1)² ≤ Cη.* By Lemma 8, nψ ≤ 1 on S. So e^{nψ} ≤ 1+nψ+m(nψ), and (1), (2) give the first statement. Also (e^x−1)² ≤ 3m(x) for x ≤ 1, which gives the second one.

(5) *E(r−1)² ≤ Cη.* As ρ ≤ h, 0 ≤ h^n−ρ^n ≤ h^n ≤ e, and by (3), (4) E(h^n−ρ^n) ≤ Cη. So E(h^n−ρ^n)² ≤ Cη, and E(ρ^n−1)² ≤ 2E(h^n−1)²+2E(h^n−ρ^n)² ≤ Cη. As |ρ^{n−1}−1| ≤ |ρ^n−1|, also E(ρ^{n−1}−1)² ≤ Cη. Hence Eρ^{n−1} ≥ ½, and E(r−1)² = Var(ρ^{n−1})/(Eρ^{n−1})² ≤ Cη.

(6) By (Q1), S = Σ_{k≥4}E_kλ_k²‖r_k‖² ≤ Cn^{−3}E(r−1)² ≤ Cn^{−3}·n²S = (C/n)S.

For n ≥ n₀ this gives S = 0. So G is constant, S_K is a multiple of σ, and K is a ball by Minkowski's uniqueness theorem. (Or: A_K is constant, and R is injective on even functions.) The original body is a linear image of K, so it is an ellipsoid. ∎

---

# 8. What stays open; remarks

- *N113:* n = 3 is settled by `targets/volume-product-intersection-body/constructor_A.md` (in checks), n ≥ n₀ here. Open: 4 ≤ n < n₀, for bodies that are not linear images of O(p)×O(q)-invariant bodies.
- *N112:* n ≥ n₀ is [A, Theorem 1]. Open: 3 ≤ n < n₀.
- *Where the equation is used:* only in Lemma 6 (through f = c₁G^{n+1}), in (5.3) and in Lemma 8.
- *Sanity checks.* (1) For the second-order terms at the ball, h = 1+u with u of degree k ≥ 4, the equation reads (n−1−k(k+n−2))u_k = (n+1)λ_k(n−1)u_k; for k = 4 this is −(3n+9) against +3, for k = 6 it is −(5n+25) against −15/(n+3): no solution, and the ratio of the two sides is ≤ 1/n, in agreement with (6). (2) For n = 2 only ellipses solve Problem 8, but the proof does not cover small n. (3) A lower bound for h is not needed in Section 7, only h ≥ cn^{−1/2} in Section 5.

# 9. Literature and credit

The inequality D_K ≤ D_M for solutions of Problem 8 is known in substance (Lutwak 1986; Ivaki 2020, §1; sheet N113, item (ii)); new is that all deficits are kept and that D_M is small for every body ([A, Theorem 2]). The scheme (chain of deficits, passage from K° to K by the Blaschke–Santaló inequality for K°∩B, upper bound by subharmonicity, one-sided final step) is due to the coordinator. Searches: see [A, Section 8]. Verdict for Theorem 3: NEW AS FAR AS WE CAN TELL (before: near the ball, for n = 3, and for bodies with the symmetry O(p)×O(q)).

# 10. What an auditor should attack hardest

1. Section 3: the normalization, and that all three terms are ≥ 0. 2. Lemma 7(iii). 3. (Q4): that [A, Step 2] uses nothing but closeness in volume and the position. 4. (5.3): that c₁ is close to 1 in the normalization E_μw = 0. 5. Lemma 8(i): the comparison of f with det H, and (iii), the second difference. 6. Section 7: that every error is O(η) with η = n²S, without additive terms.

# 11. Proposed sheet text (LaTeX), for N113

```latex
\item[(iii)] \emph{High dimensions.} \emph{There is an absolute constant $n_0$ such that for $n\ge n_0$ every origin-symmetric convex body $K\subset\R^n$ satisfying (2) is an
ellipsoid.} No smoothness and no closeness to an ellipsoid is assumed; $n_0$ is not computed.
\emph{Idea of the proof.} Let $G$ be the section function $A_K$ divided by its mean, in the linear position used for Problem~5 (problem N112, item (xii)), let $M$ be the body with support
function $1/G$, and $D_L=-\log(|L||L^\circ|/\kappa_n^2)\ge0$. By (2), $dS_K=c\,G^{n+1}d\sigma$; Minkowski's inequality for $V_1(K,M)$ and a precise form of H\"older's
inequality give $D_K+n\log\int e^wd\mu+\log\int e^{-nw}d\mu\le D_M$, where $w=\log(h_KG)+\mathrm{const}$ and $d\mu=\mathrm{const}\cdot G^nd\sigma$; all terms are non-negative if $\int w\,d\mu=0$.
For every body $D_M\le C(\log n)^4/n$. So $K^\circ$ is close to a ball $B$ in volume, and by the Blaschke--Santal\'o inequality for $K^\circ\cap B$ so is $K$. As for Problem~5 a self-improving
inequality shows that $K$ is closer to $B$ than any power of $1/n$, and that all central sections of $K$ are almost equal; so the density of $S_K$ is almost constant. By the arithmetic--geometric
mean inequality $h_K-(1-\varepsilon)|x|$ is subharmonic, which bounds $h_K$ from above. Then all errors are controlled by $S=\int|\nabla G|^2d\sigma$, and one gets $S\le\frac CnS$, so $S=0$.
```

# Errata after the audit (22 December 2026)

The text above is the audited version (md5 7ceb5cd33c77326a36a8f3374988b6b3); it was not changed. Hostile audit A2 (`audit_hostile_A2.md`) found no error and requires no mathematical change. Corrections of wording:

1. *Section 8, first item.* The cases n = 3 (`targets/volume-product-intersection-body`) and n = 4 (`targets/busemann-petty-8-small-n`) are recorded. Open for Problem 8: 5 ≤ n < n₀, for bodies without symmetries.
2. *Section 6.* In (iii) the condition R ≥ 1 is not needed. The relation f = det H almost everywhere, of which (i) proves the part that is used, is known.
3. *Section 11.* Read "closer to B than any fixed power of 1/n, if n is large" instead of "than any power of 1/n".
4. *References to* [A]. The file with its errata has the md5 7858a6983bf5d9406e7dffcaf743bb38. By erratum E1 there, (Q3) holds with (log n)² instead of (log n)⁴; here only nb → 0 is used.
5. *Sheet text.* The sheet N113 has another text: the outline of the second proof (`blind_reconstruction_A2.md`), and a short description of this one.
