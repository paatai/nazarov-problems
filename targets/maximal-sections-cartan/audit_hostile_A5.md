Curated by Paata Ivanisvili

# N110: hostile audit A of `constructor_A5.md` (F_4-invariant bodies in ℝ²⁶, no closeness to the ball)

Object: `targets/maximal-sections-cartan/constructor_A5.md`, md5 73b3db4dd463743ada1f1a1fedc0f0a9, with `code_A5/r26.py`, md5 f1c3c73c2cb3856bd63653cb9714f67e; Theorem 26, Corollary 27, Proposition 28, Lemmas 29–31. Tuesday 22 December 2026, from 13:36 PT (end: last line).
I read the text line by line, re-derived by hand all formulas that are not computer algebra, and recomputed all computer algebra with my own programs `code_audit_A/a5_*.py`, which use other methods. No `blind_*` file belonging to this report was opened. (As recorder I had read the blind reconstructions of the first three reports.)

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 26 (P_K, M_K constant ⟹ ball, for every F_4-invariant convex body in ℝ²⁶) | **VALID**, with exact computer algebra as a part of the proof; it is enough that P_K−M_K is constant near {det u = 0} (Section 6, mine) |
| Corollary 27 (only d = 5 far from the ball is left) | **VALID**, given Theorem 19 of the fourth report |
| Proposition 28 (section formula for m = 8) | **VALID**; references to be made precise (R1) |
| Lemmas 29, 30, 31; (3.4), (4.2), (4.3), (5.2)–(5.4), (6.1), (6.2) | **VALID** |

**Required fix (references only).** R1: the facts (i)–(iv) in Section 2 are quoted from two books without theorem numbers, and the law of (α,β) is known. Precise places:
- (i) I. Yokota, *Exceptional Lie groups*, arXiv:0902.0431, Proposition 2.8.2 (diagonalization by F_4);
- (ii) the same text, Theorem 2.7.4 (the stabilizer of a diagonal idempotent is Spin(9), and it is mapped *onto* SO(9) of the 9-space);
- (iv) P. Sawyer, *Spherical functions on symmetric cones*, Trans. Amer. Math. Soc. 349 (1997), 3569–3584, Lemma 5.2 and Theorem 5.3: for every symmetric cone, the exceptional one included, the diagonal entries β_i of a random primitive idempotent have the density const·(β_1…β_r)^{m/2−1}, and the compressed eigenvalues have the density used in (1.1). In Faraut–Korányi: Corollary VII.1.3, Theorem VII.2.2, Proposition VII.2.3 (numbers taken from the quotations in A. D. Sokal, Bull. Soc. Math. France 139 (2011), arXiv:0906.3027, Section 3).

No other fix.

## 2. The facts on the Albert algebra

- *(i)* (x^#)_{22} = x_{11}x_{33}−|x_{13}|²: recomputed from the definition.
- *(ii)* Dimensions: E has dimension 1+9 = 10, the orbit of e_2 has dimension 52−36 = 16, together 26.
- *(iii)* and the Jacobian. On 𝔨_{12}⊕𝔨_{23} the map X ↦ X·x has the determinant const·|λ_1−λ_2|⁸|λ_2−λ_3|⁸ = const·|det Y|⁸ for diagonal x. Every y ∈ E is conjugate to a diagonal element under G_2, so the formula holds on E. The middle idempotent of the spectral decomposition is unique, so g is unique up to G_2. Correct.
- *(iv)* and the law of (α,β). ⟨g·e_2,u^#⟩ = (u′^#)_{22} by equivariance and orthogonality; the monic polynomial with the zeros α, β is Σa_i∏_{k≠i}(μ−u_k). The Dirichlet law with the parameters (4,4,4) also follows in the affine chart of the octonionic plane, where the invariant measure is const·dy dz/(1+|y|²+|z|²)^{12} and a = (1,|y|²,|z|²)/(1+|y|²+|z|²). Correct.
- *Test with explicit octonions* (`a5_albert.py`, 27×27 matrices, floating point): the algebra of derivations has dimension 52; the stabilizer of e_2 has dimension 36 and acts on the 9-space as so(9); its complement has dimension 16; |det(X ↦ X·y)|/|det Y|⁸ is the same for random y ∈ E. For 60000 random elements of F_4 the moments of (a_1,a_2,a_3) up to order 4 and the distribution of ⟨u,g·x⟩ in 12 intervals agree with the Dirichlet law and with (1.1) (deviations at most 2 standard errors).
- *Exact test of (1.1) for m = 8* (`a5_moments.py`): for one orbit the moments E t^k, k ≤ 4, agree identically with invariant theory (0, |u|²|x|²/26, F(u)F(x)/364, 3|u|⁴|x|⁴/(26·28)); E t⁵ has the right form.

## 3. The computer algebra, recomputed

`r26.py` was run again: same output, 27 checks passed. All decisions are made with rational numbers; real zeros are counted with Sturm sequences; square roots are replaced by rational upper bounds that are verified. My program `a5_exact.py` shares no code with it and computes the integrals in another way: ∫∫x^αy^β(x+y)^{−n} over a rectangle is homogeneous, so Euler's identity reduces it to one-dimensional integrals; the logarithms cancel. It confirms, exactly:

- the table (3.2), (3.3), the coefficient 18480, (3.5), (3.6), L_1, …, L_4, (5.3);
- (4.1), *without the Laplacian:* f_*(x) = E|⟨q,g·x⟩| from the law of t = ⟨q,g·x⟩, with the normalization U/C_W = 5/2048;
- **the relation of order 8 for every invariant convex body, from (1.1) only** (`a5_relation_exact.py`). Let P_{(k)}, A_{(k)} be the coefficients of σ^k = sin^{2k}ε in P_K(u_ε), A_K(u_ε). With f_ε(x) = E|⟨u_ε,g·x⟩| = Σf_{(k)}(x)σ^k+O(|ε|⁹) one finds f_{(0)}−ΣL_kf_{(k)} = c·ξ on the chamber, c = 28160/177147, so P_{(0)}−ΣL_kP_{(k)} = (c/2)C_W∫(ξz)⁸dη. And the integrand of A_{(0)}−ΣL_kA_{(k)} is the polynomial (c/2)C_W(z+3η²)⁴z⁸, identically in z, η. As ξ² = z+3η², both sides agree for every K. This replaces Theorem 2 of the first report and Lemma 8 of the second one; no smoothness and no differentiability in F is needed. The same identity holds for m = 4 (c = 160/729).

`a5_ineq.py` confirms p_1, …, p_4, the three lower bounds before (5.4), the bound 28/(1+r) in Lemma 30, (6.1), (6.2), Lemma 31(c) and the last sum. For the moments I use that a linear inequality in M_0, …, M_4 holds for all sequences with 0 ≤ M_{j+1} ≤ q_jM_j if it holds on five extreme rays. Results, rounded up: 15.79 (text: 16), 184.9 (185), 5790 (5900); 5.86 (6), 9.23 (10), 38.3 (44). Final quotient: 13.04/14 < 0.932 as printed, 0.926 without the rounding, 0.898 with my constants. So 0.94 < 1 is confirmed.

## 4. The points of attack

1. **(3.4).** Recomputed for general even m: g = 2^{1−m}Bθ^m/(mp). The Möbius substitution is right; negative θ by x ↔ y.
2. **The part (k−p)_+³.** It is at most C(T⁶r_p²+|T|³r_p⁵) ≤ CT⁸(p^{−1}+p^{−5}); with the weight p⁸ this is integrable, uniformly for bounded τ. For fixed p the scaled domain is bounded, so dominated convergence applies. *Test:* for one orbit, 40 digits, the quotient of this part and the predicted term tends to 1 (error at most 5·10⁻⁴ at ε = 0.005), six cases.
3. **Position of the largest section to second order.** With τ = τ_0+σδ the coefficient of σ³ in the maximum is ψ_3(τ_0)+max_δ(δψ_2′(τ_0)−𝒮δ²) = ψ_3(τ_0)+𝒮τ_1², and an error O(σ) of δ changes the maximum only by O(σ⁵). So N_3 and N_4 are right. *Test:* for ten polygons the difference between the maximum and ΣN_kσ^k is O(σ⁵).
4. **Derivatives up to order 8.** If P_K is constant, A_K belongs to H^{13}: ρ^n is Lipschitz, and the Radon transform gains 12 derivatives. So N is of class C⁸ (even C^{12}) as a function of F near 0, and ℓ_8(N) is determined by the expansion in σ. Correct. By Section 3 this step can also be avoided.
5. **Bodies without smoothness.** z is Lipschitz because |ξ′| ≤ 1/√3, and z(η_±) = 0; so all integrations by parts are allowed. (1.1) and (3.1) are identities for volumes, no curvature enters. In Lemma 30 the representation of P_K−A_K is the one of the third report, proved there for all convex bodies.
6. **Lemma 31(b).** z is a product of two concave functions, so √z is concave, and the length of {√z > h} is concave in h; then an argument of Chebyshev's type with one change of sign. The mass at the top has the right sign. Correct.
7. **Signs in (5.4) and Section 7.** L_3 > 0 and L_4 < 0; both correction terms are estimated by absolute values. The weights 0.4 and 0.625 have the product ¼. Correct.
8. **Conclusion.** ℰ = 0 forces ξξ′+η = 0 almost everywhere on the whole arc. Correct.
9. **Corollary 27.** In ℝ²⁶ the other groups of cohomogeneity one have g = 1 or an even g; there no closeness is needed. Correct.

## 5. Tests with 3000 random polygons (bodies without smoothness)

The relation of order 8 holds with an error below 10⁻¹⁵A_K(q). All inequalities of Sections 4–7 and Lemma 31 hold. The quotient UΣL_kN_k/(P_K−A_K)(q) is at most 0.363 (text: 0.366), Lemma 30 holds with a factor ≥ 1.045, |τ_1| ≤ 3.8(ℰ/𝒮)^{1/2} (text: 14.7).

## 6. A stronger statement (mine)

**Let K ⊂ ℝ²⁶ be any F_4-invariant convex body and w(ε) = (P_K−M_K)(u_ε). Then w(ε) = w_0+Σ_{k≤4}w_k sin^{2k}ε+o(ε⁸), and Σ_{k=1}^4L_kw_k ≥ (1−13.04/14)w_0 ≥ 0, with w_0 = 0 only for balls. So Theorem 26 holds if only P_K−M_K is constant, and only near {det u = 0}.** (For ℝ⁸ and ℝ¹⁴: Section 5 of `audit_hostile_A3.md` and of `audit_hostile_A4.md`.)

*Proof.* The expansion N(u_ε) = UΣN_kσ^k+o(σ⁴) for N = M_K−A_K and the estimate UΣL_kN_k ≤ (13.04/14)(P_K−A_K)(q) in the report do not use that P_K or M_K is constant. A_K(u_ε) = a(ε,0) has an expansion of order 8 by the proof of Lemma 29.
*Expansion of P_K.* Write x of norm 1 in the closed chamber as (ℓ,R), ℓ = √(3/2)η, R = ξ/√2 ≥ |ℓ|, R ≥ √3/(2√2). By (1.1), f_ε(x) = const·(ab(a+b))^{−7}∫∫W³(x+y)Ψ, Ψ = ∫_{−1}^1(1−v²)³|kv−c|dv, k = (x+y)R, c = 2ℓu_2+ℓ(x−y). For |c| ≤ k, Ψ = kA(c/k), A(r) = ¼+r²−r⁴/2+r⁶/5−r⁸/28. For r = |c|/k > 1, 0 ≤ Ψ−kA(r) ≤ Ckr³(r−1)⁵, because the second derivative in r of the difference is 2k(r²−1)³. Here r−1 ≤ 2|ℓu_2|/k ≤ C|ε|/(x+y), and |c| > k implies min(x,y) < |u_2| ≤ |ε|. As W³ ≤ C(xy)³, the set {|c| > k} contributes at most C|ε|⁹, uniformly in x. So f_ε(x) = Σ_{k≤4}f_{(k)}(x)σ^k+O(|ε|⁹) with continuous f_{(k)}, and P_K(u_ε) = ½∫f_εdS_K has the coefficients P_{(k)} = ½∫f_{(k)}dS_K.
*Conclusion.* As P_K−M_K = P_K−A_K−N and N(q) = 0, w_0 = (P_K−A_K)(q), and by the relation of Section 3, Σ_{k≥1}L_kw_k = w_0−UΣL_kN_k. ∎

## 7. Literature and novelty

Searches of 22 December 2026 (as for the first reports; in addition: bodies invariant under F_4, octonionic matrices, sections and projections): nothing on this question. The law of (α,β) is known (R1; for matrices it is the Dixon–Anderson density with the parameter m/2). New as far as I can tell: Theorem 26, and the use of the middle eigenvalue for the sections of convex bodies.

## 8. Accepted wording for the sheet N110 (fourth and fifth report together)

Item (v), first paragraph: "If $d\ne5$, then $K$ is a ball. If $d=5$, then $K$ is a ball provided that $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$, where $B$ is the unit ball with centre $0$, and $\varepsilon>0$ does not depend on $K$." Then: "Closeness to the ball is needed only for $SO(3)$ in $\R^5$; for the other three groups see (vi)." At the end: "$SO(3)$-invariant bodies in $\R^5$ that are far from the ball are not excluded." Item (vi):

```latex
\item[(vi)] \emph{Three classes without mirror hyperplanes in which the answer is positive for all bodies.} Let $K$ be a convex body in the space $\R^8$, $\R^{14}$ or $\R^{26}$ of traceless Hermitian $3\times3$ matrices over $\C$, the quaternions or the octonions that is
invariant under $SU(3)$, $Sp(3)$ or $F_4$, respectively. If $P_K-M_K$ is constant in a neighbourhood of $\{u:\operatorname{tr}u^3=0\}$ in the unit sphere, then $K$ is a ball. In particular, no body of these classes is a counterexample; no smoothness and no closeness to a ball is assumed.
```

(proof in brief for ℝ⁸ as now), and at its end:

```latex
In $\R^{14}$ and $\R^{26}$ the relation between $P_K-A_K$ and its derivatives at $q$ contains derivatives up to the order $4$ and $8$. The sections near $q$ are computed from an explicit formula, in which the middle eigenvalue and its idempotent are used as coordinates; the law of the eigenvalues of the
other block is due to Sawyer \cite{Saw97}. The part with the highest power of the distance from the centre has a favourable sign by convexity; the rest is estimated by the Cauchy--Schwarz inequality, with the constants $0.89$ and $0.94$ in place of $\frac49$. For $\R^{26}$ the coefficients
and the last estimates are computed with exact computer algebra.
```

[Saw97] is the paper of Sawyer in R1. If the blind readers do not confirm the form with P_K−M_K for ℝ¹⁴ and ℝ²⁶, write there "if $P_K$ and $M_K$ are constant".

(First version 13:47, final version 13:52 PT.)
