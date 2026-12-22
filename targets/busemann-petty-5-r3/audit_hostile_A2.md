Curated by Paata Ivanisvili

# Hostile audit A2 of `busemann-petty-5-r3/constructor_A2.md` (N112, ℝ³: energy inequalities for convex bodies; explicit neighbourhood for Problem 5)

Audited file: `constructor_A2.md`, md5 052d65a8f1f750fc8ab90f44599e4aad. Start 14:18 PT, 22 December 2026. **Final version, 14:38 PT.** Own programs: `code_audit_A2/`. Read besides: `NOTE_I.md`, `code_A2/`, and for the comparison `volume-product-global/constructor_A4.md`, `constructor_A5.md` and their hostile audits. No `blind_*` file of this target was opened. The audit of `constructor_A3.md` is in `audit_hostile_A3.md`.

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| **Theorem E (a)**, all convex bodies with 0 inside | **VALID** | new as far as I can tell |
| **Theorem E (b)**, with "the constant 1 is best possible" | **VALID**; more is true: equality is attained by bodies that are not balls (Section 3) | the inequalities: new as far as I can tell; the two extremal bodies are already in the repository (fix 2) |
| **Proposition F′** | **VALID** | contained in Theorem 6(a) of `volume-product-global/constructor_A4.md` for n = 3 |
| **Theorem F** (neighbourhood 1.001) | **VALID** | **superseded:** Theorem 6(b) there gives 1.0013 for n = 3, and an explicit neighbourhood for every n ≥ 3; it is item (xiii) of the sheet N112 |

No gap was found. As a result Theorem F adds nothing to the sheet; it is a second proof by a different method. The new result of this file is Theorem E.

## 2. Required fixes (wording and credits; no proof is affected)

1. **Theorem F, "What is new".** The sentence "For n = 3 Theorem F gives an explicit neighbourhood … so the open range is now 1.001 to 1.285" has to be replaced: the larger neighbourhood 1.0013 is in `volume-product-global/constructor_A4.md`, Theorem 6(b), for the position the bound max ρ_K/min ρ_K ≤ 1.0036 instead of e^{0.00295} = 1.00295. The open range is 1.0013 to 1.285. What can be said about F: a second proof, which uses Theorem E in place of the pointwise inequality 1−ρ/h ≤ ⟨∇log h,∇log ρ⟩. (Lemma 3 is common to both proofs: the inequality Δg+2g ≥ 0 for g = 1/ρ, tested with log(h/ρ).)
2. **Credit for the sharpness in E (b).** That 𝔼log(h/ρ)/𝔼|∇log ρ|² tends to (n−1)/2 for the convex hull of the ball and two points, and to 1/n for the ball without two small caps, is in `volume-product-intersection-body/blind_reconstruction_A2.md`, Section 11, test 2. For n = 3 these are the numbers 1 and 1/3 of Section 1.4 and Remark 1. Upper bounds of 𝔼log(h/ρ) by the energy, for bodies near the ball and with other constants, are in Section 3 of `constructor_A2.md` and in Lemma 4 of the blind report of that target. New are the inequalities for all bodies with the sharp constant.
3. **"With exact remainder terms".** (1.4) and (1.5) are proved for bodies of class C^∞₊. For other bodies ⟨A∇h,∇h⟩ is not a function of the normal u where A has a singular part. Write "with exact remainder terms for smooth bodies". (How the singular part is to be read for polytopes: Section 3.)
4. *(Cross-reference.)* In Section 5, Remark 2, "the classes of `NOTE_I.md`, Section 1" should be Section 2.

## 3. Theorem E: what was checked

*The algebra.* I derived (1.1), both divergence identities, (1.2), G₁, G₂, their derivatives, (1.4) and (1.5) by hand. All signs and coefficients are right. G₁ is smooth at R = h, because G₁ = ½∫₀¹F(h,(h²+τ(R²−h²))^{1/2})dτ. The Jacobian hf/R³ and |∇log ρ| = |∇h|/h at corresponding points are right.

*Bodies far from the ball, not symmetric.* `identities.py` checks (1.4) and (1.5) for three ellipsoids whose centre is not 0 (half-axes up to 1 : 1 : 6, energy up to 3.7): agreement to ten digits. No smallness is used anywhere in the proof.

*Bodies that are not smooth.* The passage to the limit in 1.3 is correct: h_j and 1/ρ_j are restrictions of convex functions that converge locally uniformly, so the gradients converge almost everywhere and are bounded; the right-hand side of (a) contains only h, |∇h| and smooth functions; Ω may be increased, since 𝔼[hQ_Λ] ≥ 0. As a test of the exact identities in the most singular case I used the cube. There A is concentrated on the arcs over the edges, and the limit of ⟨A∇h,∇h⟩du on such an arc is q²dq dL, where q ∈ [−1,1] is the coordinate along the edge and dL the length on the arc. With this rule (1.5) reads 0.207669650 = 0.207669650 and (1.4) reads 0.515204310 = 0.515204310.

*Inequalities.* 249 random polytopes, half of them not symmetric, max h/min h up to 14: (b), (a) with the best multiple of 12 random functions Λ for each body, Lemma 3 and Lemma 4 hold (`stress.py`).

*Equality in (b) (my addition).* For the unit ball cut by the planes ⟨x,±e⟩ = cos ε the quotient is not only close to 1: it is 1 for every ε. With f₁ = log(cos(ε−s)cos s/cos ε)·sin s and f₂ = tan²(ε−s)·sin s one has f₁−f₂ = H′ for H(s) = −cos s·log(cos(ε−s)cos s/cos ε)+tan(ε−s)·sin s, and H(0) = H(ε) = 0. The caps can be treated one by one. So: **equality holds in the first inequality of (b), and in (a) with Λ = 0, for the ball without finitely many disjoint caps; the polar bodies give equality in the second inequality of (b).** The reason is that |x(u)| = 1 for almost all u, so A∇h = ½∇|x|² = 0, and there are no edges. For polytopes inscribed in a sphere the inequality is strict because of the edges.

*Remarks 2 and 3 of Section 5* (consequences for solutions, linear comparison, convexity of the set of norms): correct.

## 4. Proposition F′ and Theorem F: what was checked

*Section 2.* 𝔼G = 1 gives r ≤ 1 ≤ R₀. The estimates (2.1) and the range [e^{−3ω},e^{3ω}] of 1/(cGX) have the right directions; the factor in Lemma 2 is right.
*Lemmas 3, 4.* 2+|∇φ|²−Δφ ≥ 0 holds as a measure, δ is Lipschitz with 0 ≤ δ ≤ ω. The lower bound w ≥ (2+β)/R₀³ uses R, h ≤ R₀ only.
*4.1.* (i) The kernel 13P₆ and the replacement of X by X minus the midpoint of its range are right. (ii) G^{−2}−(3−2G) = (G−1)²(1+2G)/G² exactly. (iii) Bernstein's inequality is applied on great circles to trigonometric polynomials of degree ≤ 6, which bounds the operator norm of the symmetric matrix ∇²V.
*4.2.* I combined the inequalities again and got the printed F_k. In ω every term is monotone. For k ≥ 12 the comparison with F₁₀ is right; the degree 8 is computed separately. The series converges because ρ is Lipschitz.
*Numbers* (`theorem_F.py`, own code, rational arithmetic with one-sided bounds): ∫₀¹|P₆| = 0.238493; for ω = 0.00295 F₄ ≥ 0.1082, F₆ ≥ 0.0415, F₈ ≥ 5.72, F₁₀ ≥ 0.318, and F_k > 0 for all even k from 4 to 398. The choice is nearly exhausted: for ω = 0.0031 F₆ is negative.
*Lemma 5.* q = 4/(9√3), the bound 6.1|S|² for ζ (the true constant is 6.052), M[⟨θ,Sθ⟩] = (2/15)S, the fixed point argument, and 9.7015·10^{−4} < s₀ = 9.72·10^{−4}: correct. log(1.001)+2s₀ = 0.0029435 < 0.00295.

## 5. Comparison and literature

| result | problem | dimension | neighbourhood |
|---|---|---|---|
| `volume-product-global/constructor_A4.md`, Theorem 6 (sheet N112, item (xiii)) | 5 | all n ≥ 3 | explicit; n = 3: 1.0013 |
| `volume-product-global/constructor_A5.md`, Theorem 10 (sheet N113, item (iii)) | 8 | all n ≥ 3 | explicit; n = 3: 1.009 |
| Theorem F | 5 | n = 3 | 1.001 |

Theorem E is not contained in these files. There 𝔼log(h/ρ) is bounded by weighted integrals of ⟨∇log h,∇log ρ⟩, from the pointwise inequality 1−ρ/h ≤ ⟨∇log h,∇log ρ⟩. By Cauchy–Schwarz this gives 𝔼(1−ρ/h) ≤ (𝔼|∇log h|²·𝔼|∇log ρ|²)^{1/2} for every body. Theorem E (b) is stronger: log(h/ρ) in place of 1−ρ/h, and the smaller of the two energies in place of their geometric mean.

*Searches* (14:25–14:29 PT): eleven arXiv queries (support function with radial function, Dirichlet, Codazzi; logarithmic Minkowski), one web search. No inequality of the type (a) or (b) was found. The nearest result is A. V. Kolesnikov, *Mass transportation functionals on the sphere with applications to the logarithmic Minkowski problem*, Mosc. Math. J. 20 (2020), 67–91 (arXiv:1807.07002): log h and log ρ are the potentials of the transport problem with the cost −log⟨x,y⟩, and Theorem 7.3 there bounds the transport cost by the entropy (for symmetric measures); I found no bound by the energy in the paper. It should be cited in place of the general reference to Oliker.
**Verdict on E: new as far as I can tell.**

## 6. Wording that I accept for the sheet N112

```latex
\item[(xiv)] \emph{Two energy inequalities for convex bodies in $\R^3$.} Let $K\subset\R^3$ be a convex body with $0$ in its interior, let $\sigma$ be the normalized measure and $\nabla$ the gradient on $S^2$. Then
\begin{align*}
\int\log\frac{h_K}{\varrho_K}\,d\sigma&\le\min\Bigl(\int|\nabla\log h_K|^2d\sigma,\ \int|\nabla\log\varrho_K|^2d\sigma\Bigr),\\
\int|\nabla\log\varrho_K|^2d\sigma&\le\int\bigl(3|\nabla\log h_K|^2+|\nabla\log h_K|^4\bigr)d\sigma .
\end{align*}
No smoothness, symmetry or closeness to a ball is assumed. The constants $1$ and $3$ are best possible; for the unit ball without finitely many disjoint caps the first integral is equal to $\int|\nabla\log h_K|^2d\sigma$. For smooth bodies with positive curvature let $A=\nabla^2h_K+h_K\mathrm{Id}$ and $R=(h_K^2+|\nabla h_K|^2)^{1/2}$; then
\[
\int|\nabla\log h_K|^2d\sigma-\int\log\frac{h_K}{\varrho_K}\,d\sigma=\int\frac{\langle A\nabla h_K,\nabla h_K\rangle}{h_K\,R\,(R+h_K)}\,d\sigma\ge0
\]
by integration by parts, because $\operatorname{div}\bigl((\operatorname{tr}A)\mathrm{Id}-A\bigr)=0$; the general case follows by approximation, and the second bound in the minimum by polarity. For a solution of (1) in $\R^3$ this gives $\log\frac{4C}{3|K|}\le\int\log\frac{h_K}{\varrho_K}\,d\sigma\le\int|\nabla\log h_K|^2d\sigma$.
```

Credits: new as far as we can tell; the functional is related to the transport problem with the cost −log⟨x,y⟩ (Kolesnikov, Mosc. Math. J. 20 (2020), 67–91). Theorem F should not be put on the sheet as a result; one clause in item (xiii) is enough: "for n = 3 there is another proof, with the smaller number 1.001".

## 7. Programs
`code_audit_A2/`: `identities.py` (exact identities), `theorem_F.py` (all numbers of Sections 2–4, equality for truncated balls), `stress.py` (inequalities on random bodies); outputs `output_*.txt`.
