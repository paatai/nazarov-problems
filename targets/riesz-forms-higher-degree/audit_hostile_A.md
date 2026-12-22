Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (target `riesz-forms-higher-degree`; N037, N041, N045, N050, N056)

Audited text: `constructor_A.md`, md5 **665db3966a4f5d0c0fff640996122454**, with `MAIN_READY.txt`, `SKETCH.md`, `NOTE_from_three_point_case.md`. Inputs read: `targets/riesz-null-forms-integer/constructor_A2.md` ([A2]) and parts of `constructor_A.md` ([A]), `targets/riesz-square-function/constructor_A.md` ([I]); V. Chousionis, L. Prat, X. Tolsa (arXiv:1410.5272), Sections 1, 2; X. Tolsa (arXiv:1408.6979), Section 1. No blind file was opened except `blind_statements_A.md`.
Times: 22 December 2026; started 05:53 PT, verdict 06:25 PT. Code: `code_audit_A/`. δ = d−s throughout.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 1 (testing), Lemma 2 (volume functions), also m ≥ 3 | **VALID** |
| Theorem 1 (three points) | **VALID**, given Definition 2; fixes G1–G3 |
| Theorem 2 (k points) | **VALID**, given Definition 2; fix G1 |
| Theorem 3 (i), (ii) | **VALID**; G4 |
| Section 6 (consequences of a known theorem) | **VALID**, correctly quoted |
| The summary "no proof of degree three / k (… growth …)" | **TOO STRONG as a phrase**: Definition 2 omits natural terms (Section 3). True for a larger class if s is an integer or δ > d₀−s₀+1 (Section 4, mine) |
| Sheet text (Section 11) | **VALID WITH FIXES**: first item yes; second item as in Section 7 below |

No estimate and no hypothesis of a theorem has to be changed. No new pair (s,d) is solved, as the text says.

## 2. What was checked

**Lemma 1.** Comparison of coefficients in f, invariance of 𝔼_ρ under permutations (determinant ±1), each of the terms (a)–(d). Correct.

**Lemma 2.** (b): the slice of a ball by a translate of H^⊥ is a ball; δ < d−j+1 ⟺ j < s+1. (c): |A∧B|² = |A|²|B|²det(I−CᵀC); for α = ½ the Gaussian integral; for m = 2 the connection coefficients (positive for α ≥ ½; DLMF 18.18.16); for m ≥ 3 the binomial series in zonal polynomials with (α)_κ ≥ 0 for α ≥ (m−1)/2, and C_κ(XY) as reproducing kernel; the lift x ↦ (M,x) for i = 0. All correct. Numerically positive for m = 1, 2, 3 where claimed, negative eigenvalues for δ < 1, m ≥ 2.

**Theorem 2.** k < s+2 gives c_j < ∞. Mixed degrees in (S) are raised to degree m by constancy of the density at a base point (u₁, or a₁ and b₁ if i = 0). (S′) is identically 0 because its ball is centred at u₁. The expectations follow by integrating out one variable.

**Theorem 1.** (4.1) needs only a_j ≤ δ₀/2. The form of Φ_c about a point is non-negative for all bounded q of bounded support, since e^{s₀t}q ∈ L²(G). (4.3) uses ∫k₁ = 0 and bounded variation. 4.3: linear Blaschke–Petkantschin for one and two points. 4.4: d−d₀ ≥ j, with j′ > j > 1 if j is not an integer; Schur products; the t-part of K·K vanishes because λ₃ is even; χ is a difference of two decreasing functions; ∫χ_λdt = 0. Correct for all real s in the range.
*Certificates.* Theorem 1 uses exactly what [A2], Theorem 6 proves: exponents in (0,δ₀/2) with sum δ₀, ψ̂_l > 0 except at (1,0), ψ̂₁(0) = 0. I checked this again with my own program (60 digits, l up to 1000, |τ| up to 3000) for the three certificates, and by direct integration for (101,202).

**Theorem 3.** ⟨p_sV₃^{−δ}⟩ = 0 with the symmetric regularization w_ε; non-negativity of ⟨BV₃^{−δ}⟩ from the powers (ω·ω′)^{2k}; both integrable for s > 1. So N = 0. (ii) follows from [A2], Theorem 5(ii) and the size condition. Correct. (For s = 1 the weight is not integrable, in agreement with Melnikov's identity, where N ≠ 0.)

**Section 6.** Theorem 1.1 and Proposition 2.1 of Chousionis–Prat–Tolsa are quoted correctly (all Radon measures, s not an integer); (6.1) follows from their proof. The remark on Tolsa's Theorem 1.3 is correct.

## 3. Is Definition 2 natural?

**It contains the proofs that are known to work,** if integrals over parameters and limits are admitted (G2). I checked: let w(x,y,z) = ∫θ(x−a)θ(y−a)θ(z−a)da with a smooth bump θ of size R. Multiplying a three-point identity by w keeps symmetry, positive forms and signs, and makes the range bounded; ∫θ_a|R_ε(θ_aμ)|²dμ is bounded by ∫|R_{ε,R}μ|²dμ and growth terms; triples with a side ≤ ε are growth terms. This gives proofs of degree three
- for s = 1 (Melnikov's identity, N = multiple of the squared curvature) and for 0 < s < 1 (N = p_s−cL^{−2s} ≥ 0, even for the Wolff energy);
- for every positive pair of [A]: the inequality (∗) with *smooth* density averages in place of θ(x,2r)−θ(x,r).

**It is not complete.** Two kinds of three-point terms are missing, both obviously ≥ 0 for measures with growth Λ:
- (e1) (Λr^s−μ(B(x+v,r)))(Λr′^s−μ(B(x+v′,r′))), integrated in dμ(x);
- (e2) ∫_{ℝ^d}(∫q(y−a)dμ(y))²(Λr^s−μ(B(a,r)))da: a square times the growth deficit at a point a that is not a point of μ.

**(e2) matters.** For correlation functions it says ∫_{B(w,r)}ρ₃(x,·,·)dx ≤ Λr^sρ₂ as quadratic forms. *The functions of Theorem 2 with k = 3 violate this for every Λ and every normalization if 0 < δ < 1.* For q concentrated near a point at distance L from w, oscillating orthogonally to the direction of w, the ratio of the two forms with V₃^{−δ}, |y−z|^{−δ} and r = 1 grows like L^{1−δ} (d = 2, s = 1.5, direct computation: 9.62√L to 9.64√L for L = 8,…,64). So by Lemma 1 the trivial inequality (e2) ≥ 0 itself has *no* "proof of degree three" in the sense of Definition 2 when 0 < d−s < 1. For these pairs Theorem 2 says nothing about proofs that use the growth condition in this way.

## 4. The larger class (mine; one check only, not for the sheets)

**Proposition.** *Theorem 1 remains true if (e1) and (e2) are added to Definition 2, provided s is an integer or d−s > d₀−s₀+1. So does Theorem 2 for k = 3 if d−s ≥ 1 (with another constant in place of A/Λ²).* With (a)–(d), (e1), (e2) all terms "square or non-negative kernel, times growth deficits" with at most three points are included.

*Proof.* Pass from ρ_j to λ^{j−1}ρ_j. For small λ the growth is ≤ Λ/2, which gives (e1) (1−½−½ ≥ 0 and ρ₃ ≥ 0), and (e2) follows from
 (E) ∫_{B(w,r)}ρ₃(x,·,·)dx ⪯ C r^sρ₂ for all w, r, with some C (⪯: quadratic forms in (y,z)).
(E) is inherited by sums; by the passage to larger d (average over affine d₀-planes; a ball meets a plane in a ball); and by products (B((w,w′),r) ⊂ B(w,r)×B(w′,r), all forms about x are ≥ 0, and tensor products preserve ⪯). So it is enough to prove (E) for the building blocks.
1. *V₃^{−δ}, δ an integer (and Lebesgue measure):* these belong to genuine random planes; C is the growth constant.
2. *Φ_c:* 1_{B(w,r)} ≤ r^s|x−w|^{−s}, and Φ_c is positive semi-definite about each x. So the form is ≤ r^sZ(y−w,z−w), Z = ∫|x|^{−s}Φ_c(x,y,z)dx. This converges, since 2max a_j < δ, and is homogeneous of degree −δ. On the cylinder its only singularity is weaker than that of |y−z|^{−δ}. So its multipliers are O((1+l+|τ|)^{−s−κ}), κ > 0, while those of |y−z|^{−δ} are ≥ c(1+l+|τ|)^{−s}.
3. *V₃^{−δ}, δ > 1 real, s > 1:* let 0 < κ < δ−1 and use |x−w′|^{−s−κ} instead. ∫|x|^{−s−κ}V₃^{−δ}dx = c|y−z|^{−δ+κ}|y∧z|^{−κ}. On the cylinder this is ζ = (2cosh t−2cos θ)^{−(δ−κ)/2}(sin θ)^{−κ}, and (∗) |ζ̂_l(τ)| ≤ CM^{−s}, M = 1+l+|τ|: the part θ < 1/M is ≤ C∫_0^{1/M}θ^{s−1}dθ because δ−κ > 1; for θ > 1/M integrate by parts with the Laplacian, each step gains (Mθ)^{−2}; near θ = π the bound is M^{κ−(d−1)} ≤ M^{−s}. So the form is ≤ C times the form of |y−z|^{−δ} for |y−w′|^{−κ/2}q. Take two centres w′ near B(w,1) and a partition of unity: the factors |y−w′|^{−κ/2}χ are smooth multipliers of Ḣ^{−s/2} (s < d). This gives (E) for r = 1, and by scaling for all r. ∎

So for *integer* s in the range of Theorem 1 the growth condition does not help at all at degree three. For non-integer s with d₀−s₀ < d−s < d₀−s₀+1 the ρ constructed in 4.4 violates (e2); there this is open. For k ≥ 4 the analogous terms (squares times growth deficits at free centres, several deficits) were not examined; for k = 5, 1 < δ < 2, s not an integer, I expect a violation.

*Also (mine):* the conjecture assumes boundedness on L²(μ), not only ∫|R_{ε,R}μ|²dμ ≤ Cμ(ℝ^d). At degree three this gives in addition ∫∫|R_{ε,R}(g(·−a)μ)|²dμ da ≤ C∫g²·μ(ℝ^d). For s = s₀ the ρ of Theorem 1 satisfies this too: ∫K(x−y)·K(x−z)Φ_c(x,y,z)dx = 0 for y ≠ z, by ψ̂₁(0) = 0 and homogeneity.

## 5. Fixes

- **G1 (scope).** Status 1 and 2, the text after Definition 2, Section 7, `MAIN_READY.txt`, Section 11: say that "proof of degree k" means exactly the terms (a)–(d), and name (e1), (e2) as not included. For k = 3 and 0 < d−s < 1 do not call Theorem 2 a statement about all three-point proofs with growth.
- **G2 (closure).** Make the remark after Lemma 1 a part of Definition 2: integrals over parameters, and limits F_n → F with ∫|H_n−H|(0,x′)ρ_j(0,x′)dx′ → 0 for all ρ of Definition 1. Without it the class does not contain the kernels of [I], [A] (unbounded, infinitely many squares).
- **G3 (smooth averages).** Add to Theorem 1: for every bounded φ ≢ 0 of bounded support with ∫_0^∞φ(t)t^{s−1}dt = 0, 𝔼_ρ|r^{−s}∫φ(|y|/r)dμ(y)|² is a positive constant (same proof). This is the version that *has* a proof of degree three for positive pairs. For sharp balls the multiplier |2^{iτ}−1|²/(s²+τ²) is not dominated by b₀(τ) ≍ |τ|^{−(d+1−s)} of [I] if d−s > 1, so (∗) itself is not a fair comparison.
- **G4 (Theorem 3).** c ≥ 0 is not needed in (i). Allow B_x+b·K(x−y)·K(x−z), b real: the multipliers of B_x are continuous, so B_x is then positive semi-definite too. As stated, the trivial decomposition is excluded by the size condition.
- **G5 (optional).** Lemma 2(c) also holds for integers 0 ≤ δ < m−1 (random planes). So for integer s Theorem 2 needs no condition on d−s.
- **G6 (credit).** Definitions 1 and 2 are the usual pair "truncated moment sequence / sum of squares": J. B. Lasserre, SIAM J. Optim. 11 (2001), 796–817; for point configurations D. de Laat, F. Vallentin, Math. Program. 151 (2015), 529–553. The set of admissible α for det(I−CᵀC)^{−α} is the Wallach set.

## 6. Novelty

- **Theorem 1, Theorem 3(i):** NEW AS FAR AS WE CAN TELL (Theorem 3(ii) is a corollary of [A2]).
- **Theorem 2:** new as a statement about proofs; the ingredients are classical.
- **Section 6:** KNOWN (Chousionis–Prat–Tolsa 2016), as the text says.
- *Search (06:21–06:24 PT):* twelve arXiv queries, two web searches, Crossref. Nothing on correlation functions, dual objects or limits of algebraic proofs for Riesz transforms. D. Bilyk and co-authors (arXiv:2303.14258) treat mostly positive powers of volumes on the sphere.

## 7. What deserves a place on the sheets, in two sentences

For non-integer s the Wolff energy is comparable with ∫∫|θ(x,2r)−θ(x,r)|²(dr/r)dμ(x) for every Radon measure (Chousionis–Prat–Tolsa 2016, Theorem 1.1), so what is open in N041, N045 and N056 is whether the Riesz transform controls the oscillation of the density. For s ≥ 62, d−s ≥ 36 and for s ≥ 32, d−s ≥ 60 this cannot be derived from the symmetry, the positive definiteness about each point and the growth of the two- and three-point correlation functions alone, and for every 1 < s < d a non-negative remainder in the three-point identity for |R^sμ|² vanishes.

Theorem 2 does not need a place. N037, N050 (integers): only the second sentence. All statuses stay as they are.

**Accepted wording.** First item of Section 11 ("Density differences"): as proposed. For "What remains" on N041, in place of the bracket:

```latex
A non-negative remainder does not help: for every $1<s<d$, if a multiple of the sum of $K(x-y)\cdot K(x-z)$ over the three vertices is a sum over the vertices of positive semi-definite
kernels plus a function $N(x,y,z)\ge0$, all of size $C\,\mathsf M^{-s-1}\mathsf m^{1-s}$, then $N=0$. Moreover, for $s\ge62$, $d-s\ge36$ and for $s\ge32$, $d-s\ge60$ there are functions
$\rho_2,\rho_3\ge0$ with the symmetry, the positive definiteness about every point and the growth $\int_{B(w,r)}\rho_{j+1}\,dy\le\Lambda r^s\rho_j$ of the correlation functions of a random
measure, for which the truncated Riesz transforms have bounded mean square, while the density oscillates by a fixed amount at every scale. So these properties alone do not give the conjecture.
Not excluded are arguments that use more of the growth condition, kernels whose form is non-negative for positive measures only, and arguments with four or more points.
```

## 8. Numerics (evidence only)

- `aud1_certificates.py`: the three certificates (Section 2).
- `aud2_volume_kernels.py`: Lemma 2(c) for m = 1, 2, 3; connection coefficients.
- `aud3_missing_condition.py`: the violation in Section 3, directly for d = 2, s = 1.5 (the expectation of (e2), relative to the square alone, is −2.9, −4.5, −6.8, −10.0 for L = 8, 16, 32, 64), and in the limit of high frequency for eight pairs (d,δ): growth L^{1−δ} for δ < 1, decay for δ > 1.
- `aud4_extension.py`: (∗) of Section 4: bounded for κ < δ−1 (four cases, l+|τ| ≤ 128), growing in two control cases with κ > δ−1.
