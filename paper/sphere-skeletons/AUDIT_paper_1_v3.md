Curated by Paata Ivanisvili

# Paper audit 1 of version 3: `paper/sphere-skeletons/main.tex`

Audited file: draft of 22 December 2026, 03:06 PT, 42 pages, md5 `10a062aca26d7f8357bb91f1690e4d29` (the same at the end of the audit). Problem N069.

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 3.**

All new proofs are complete and correct, up to one sentence in Section 9.3 (finding 1). The three fixes are in `code_audit1_v3/fixes.diff`.

**Optional addition (needs a second check before it is used): Question 13.4 is answered. The number α asked for there is 2π.** So the constant 2π in Theorem 1.12(b) is best possible, and so is π/2 in Proposition 8.1. The complete proof is in Section 4 below and in `code_audit1_v3/optional_sharp_area.diff`.

## 1. What was read

* Line by line, with every step derived again: Theorems 1.8(c), 1.10–1.13, Sections 8, 9, 10 (with Remark 10.6 and Proposition 8.4), Corollary 11.15, Section 1.7, Section 13.
* For consistency only: Sections 2–7, 11, 12. A comparison word by word with version 2.1 (Section 11 with the old Section 8) shows only the changes listed in `REVISIONS.md`; the new cross-references are right.
* The reports of the other auditor of this version were not opened.

## 2. New statements: is the printed proof complete and correct?

Statements marked (*) had not been checked twice before this audit, according to `STATUS.md`.

| Statement | Result | Main points that were derived again |
|---|---|---|
| Proposition 8.1 | **complete and correct** | ¼ΔL = ρ_ψ; (8.2); both formulas (8.4) with the pole term −β; \|Σ n⟨f_{n+1},f_n⟩\| ≤ √(λ(λ−P)); (1+\|β\|)² ≤ (1+P)/(1−P); monotonicity in λ; δ′ > 0 from (1−P)³(1+P) = 1−2P+2P³−P⁴; the passage r → 1 (P_r does not decrease) |
| Lemma 8.2, Theorem 1.12(a) | **complete and correct** | kernel identity, uniform integrability, uniqueness by Fourier coefficients, conformal invariance |
| Theorem 1.12(b), no critical point | **complete and correct** | (8.8) with the sign |
| (*) Theorem 1.12(b), "strictly decreasing along every hyperbolic geodesic that ends at the sink" | **complete and correct** | t ↦ T(ts₁) is the geodesic through ζ₀ that ends at s₀; (8.8) is applied to Φ∘T and s₁ |
| Theorem 1.12(c) | **complete and correct** | solution for the cap; zero at x = 2/(c²−1); area > 3π exactly for c² > 3 |
| (*) Lemma 8.3 | **complete and correct** | growth bound \|h\| ≤ C(1+log(1/(1−\|ζ\|))) from the Koebe theorem and the finite area; even reflection in the half-plane, Weyl's lemma, Liouville argument |
| (*) Proposition 8.4 for C¹ boundary | **complete and correct** | partition of unity; Green's formula above the shifted graphs y = γ_i + τ, where ∂_nV → 0 uniformly; conformal invariance; W^{1,2} bound away from the sink; condition (ii) of Lemma 8.3 |
| (*) Theorem 1.11 as printed (all configurations with nondegenerate critical points; saddle connections allowed) | **complete and correct** | part (a): area ≤ 4π/N and the hypotheses of Proposition 8.4; part (b): domain W, only one end point a, flux identity (9.1) and area ≤ 4π/N, the sink is one prime end (length–area argument), hypotheses of Lemma 8.3 |
| (*) Theorem 1.13(a) | **correct; complete after finding 1** | 9b² = 12NB; discriminant N(N−2)(4η−N/2) < 0; expansion of U and of ξ; U(ξ(y),y) − U(0) = −ηy² + By⁴ + …; region 𝒢 with C₂ = 4C₁/c₀; \|σ\| ≤ ½C₂y_η; Jordan curve J; perturbation |
| (*) Theorem 1.13(b) | **complete and correct** | factorisation of R(cos θ); radial derivative ½ + n − N/(1+ς²) = 0; U = log h + const on the circle; ∫₀¹p² = p(1) = ½(n+1)(n+2); Λ = (2n+1)(1−(2n+1)/(2N)); both signs for n ≥ 6; simple zeros of R by the choice of ε |
| Theorems 1.10(a), (b) and 1.8(c); Lemmas 10.1–10.5 | **complete and correct** | sign in Lemma 10.1; claim λ < −½ and the sides of the triangles in Lemma 10.3; almost every starting point in Lemma 10.4; a saddle lies on the circle in Lemma 10.5; directions on the three bisecting circles; the index counts; \|τ\|² = 6Σy_i²; the types for M = 1 and M = 2 |
| Remark 10.6, first part | **complete and correct** | symmetry and the count of the saddles |
| (*) Remark 10.6, second part (the example {iε, −iε, α}) | **complete and correct** | R = 2/z − 3/α for ε = 0; positions of the critical points; such triples do not lie on a great circle |
| (*) Corollary 11.15 | **complete and correct** | farthest point from the quotient \|w+ζ_k\|/\|w\|² for s₂, s₅, s′ |

The statements agree with the sheet N069. Where the paper says more than the sheet (Theorem 1.11 for all configurations with nondegenerate critical points; the statement on geodesics in Theorem 1.12(b); triples on a great circle in Theorem 1.10), `STATUS.md` gives the reason, and the proofs above are complete.

## 3. Findings

### Finding 1 (MINOR). Section 9.3, "The degree of 0": the argument does not cover the perturbed configurations

The sentence uses U(s⁺) = U(s⁻). For the symmetric potential this is true. The paragraph "Perturbation" then says "As in the previous paragraph, this critical point has degree two", but for the perturbed configuration U(s⁺) ≠ U(s⁻) in general. Then the argument does not exclude that the ascending separatrix of the lower saddle comes from the higher saddle. The following argument works in both cases.

Old text (occurs once):

```
As $t\to-\infty$ it converges to a critical point in $\overline{\mathcal O}$ at which $U$ is larger than $U(s^+)=U(s^-)$, that is, to $0$.
```

New text:

```
As $t\to-\infty$ it converges to a critical point in $\overline{\mathcal O}$. This is not one of the saddles $s^\pm$, because the descending separatrices of $s^\pm$ lie on $J$; so it is $0$.
```

### Finding 2 (MINOR). Section 13, after Question 13.4: "for spherical caps the bound 3π is exact" is not proved

Theorem 1.12(c) gives a critical point for caps of area larger than 3π. That Theorem 1.12(b) holds for all caps of area at most 3π is used here, but it is not proved in the paper. It is true, and one formula is enough. (If the optional addition of Section 4 is used, this paragraph disappears and the formula moves to the proof of part (c).)

Old text (occurs once):

```
By Theorem~\ref{thm:sink}, $2\pi\le\alpha\le3\pi$, and for spherical caps the bound $3\pi$ is exact. The numerical
```

New text:

```
By Theorem~\ref{thm:sink}, $2\pi\le\alpha\le3\pi$. For spherical caps the bound $3\pi$ is exact. Indeed, with the notation of the proof of part~(c) let $\beta=\frac{1-c^2}{1+c^2}$ and $x+iy=\frac{1+\zeta}{1-\zeta}$. The geodesics that end at the sink are the half-lines $\{x>0,\ y=\mathrm{const}\}$, directed towards $x=+\infty$, and, up to a constant, $v=k\beta\log((1+x)^2+y^2)-k\log(1+2\beta x+x^2+y^2)$. So
\[
\frac{\partial v}{\partial x}=-\frac{2k(1-\beta)\,x\,\bigl((1+x)(1+2\beta+x)+y^2\bigr)}{\bigl((1+x)^2+y^2\bigr)\bigl(1+2\beta x+x^2+y^2\bigr)} ,
\]
which is negative for all $x>0$ and $y\in\R$ if and only if $\beta\ge-\frac12$, that is, $\Area(D)=2\pi(1-\beta)\le3\pi$. The numerical
```

The numerical sentence that follows is right: area 2.96378π, and the quotient in (8.8) exceeds its critical value by the factor 1 + 1.589·10⁻⁵ (two grids agree in all digits); Φ is injective.

### Finding 3 (MINOR). Section 1.7: credit for polynomials, and the theorem that connects the graphs with the flows

The paragraph on rational functions names only [JJT91]. For polynomials the corresponding question was asked by Smale and answered before, by Marin and by Shub, Tischler and Williams; the sheet N069 cites both. Moreover, Theorems A and B of [JJT91] concern "Newton graphs"; that these are the graphs G(f) is Theorem 1.1 there.

Old text (occurs once):

```
Jongen, Jonker and Twilt~\cite[Theorems~A and~B]{JJT91} proved that
```

New text:

```
If $f$ is a polynomial, then $G(f)$ is a plane tree, and every plane tree occurs; this answer to a question of Smale is due to Marin~\cite{Mar87} and to Shub, Tischler and Williams~\cite{STW88}. For rational functions Jongen, Jonker and Twilt~\cite[Theorems~1.1, A and~B]{JJT91} proved that
```

New entries, before `\bibitem[Mil06]{Mil06}` and before `\bibitem[Sun15]{Sun15}`:

```
\bibitem[Mar87]{Mar87}
A. Marin, \emph{Les arbres de Shub--Smale}, Publ. D\'ep. Math. (Lyon) (1987), no.~4B, 1--7.
```

```
\bibitem[STW88]{STW88}
M. Shub, D. Tischler and R.~F. Williams, \emph{The Newtonian graph of a complex polynomial}, SIAM J. Math. Anal. \textbf{19} (1988), no.~1, 246--256.
```

## 4. Optional addition: the constant 2π in Theorem 1.12(b) is best possible (answer to Question 13.4)

The paper asks for the largest α such that Theorem 1.12(b) holds for all simply connected domains of area less than α. It proves 2π ≤ α ≤ 3π and gives numerical evidence for α < 3π.

**Theorem.** *For every ε > 0 there are a simply connected domain D ⊂ S² with 2π < Area(D) < 2π + ε and a point s₀ ∈ 𝕋 such that V has a critical point in D. Hence α = 2π. The constant π/2 in Proposition 8.1 is best possible as well, even for injective ψ.*

**The idea.** The derivative of V near the boundary point opposite to the sink is governed by the integral of Re u⁻² against the area density in a half-plane coordinate u. For a sector with vertex 0 this integral vanishes by symmetry. It converges absolutely as soon as the angle is larger than π, and it becomes positive when the vertex is moved a little.

**Proof.** *Coordinate.* Let s₀ = 1 and u = (1+ζ)/(1−ζ), a map of the disc onto H = {Re u > 0}; the sink is at u = ∞. If u, u′ are the coordinates of ζ, w, then (8.6) becomes

G(ζ,w) = −(1/2π) log(|u−u′||u+ū′|) + (1/π) log|1+u′|.

*Domains.* Let 1 < a < 2, 0 ≤ τ ≤ 1 and D_τ = {z ∈ ℂ : |arg(z+τ)| < aπ/2}, a sector in the chart. The map u ↦ u^a − τ is a conformal bijection H → D_τ. In the coordinate u the area of the sphere has the density

ϱ_τ(u) = 4a²|u|^{2a−2}(1+|u^a−τ|²)^{−2} ≤ C min(|u|^{2a−2}, |u|^{−2a−2}), with C independent of τ.

*Derivative on the axis.* For x > 0,

v′(x) = −(k/2π) ∫_H Re(1/(x−u) + 1/(x+u)) ϱ_τ dA = −(kx/π) ∫_H Re(1/(x²−u²)) ϱ_τ(u) dA(u).

For u ∈ H we have |x+u| ≥ max(x,|u|).
* In the disc |u−x| < x/2 we have |x²−u²| ≥ x|x−u|, and ∫ dA/(x|x−u|) over this disc equals π. So the disc contributes at most C′min(x^{2a−2}, x^{−2a−2}) to the last integral.
* Outside the disc |x−u| ≥ ¼max(x,|u|), hence |x²−u²| ≥ ¼max(x,|u|)².

So, by dominated convergence,

lim_{x→∞} x v′(x) = −(k/π) Area(D_τ) < 0,  lim_{x→0} v′(x)/x = (k/π) I(τ),  I(τ) = ∫_H Re(u^{−2}) ϱ_τ(u) dA(u).

The integral I(τ) converges absolutely, because a > 1.

*The sign of I(τ).* The density ϱ₀ is radial and ∫_{−π/2}^{π/2} cos 2φ dφ = 0; so I(0) = 0. The derivative ∂_τϱ_τ = 16a²|u|^{2a−2}(Re u^a − τ)(1+|u^a−τ|²)^{−3} has a bound of the same form as ϱ_τ, so we may differentiate under the integral sign:

I′(0) = 16a² ∫₀^∞ r^{3a−3}(1+r^{2a})^{−3} dr · ∫_{−π/2}^{π/2} cos 2φ cos aφ dφ, and the second integral is 2a sin(aπ/2)/(4−a²) > 0.

So I(τ) > 0 for small τ > 0.

*Conclusion.* For such τ, v′ is positive near x = 0 and negative for large x; so v′(x₀) = 0 for some x₀ > 0. Since ϱ_τ(ū) = ϱ_τ(u), v is symmetric about the real axis, and x₀ is a critical point of v. As τ → 0, Area(D_τ) → Area(D₀) = 2aπ, and a may be taken as close to 1 as we like. Finally Area(D_τ) > 2π by Theorem 1.12(b). If the inequality of Proposition 8.1 were true for all injective ψ with ∫ρ ≤ π/2 + δ for some δ > 0, then the proof of Theorem 1.12(b) would give (b) for all areas up to 2π + 4δ, a contradiction. ∎

**Remarks.** (i) Corners are not essential: if Φ is replaced by Φ(r·) with r < 1 close to 1, then v′ changes as little as we like at two given points of the axis; so D can be chosen with a real-analytic boundary. (This is not in the diff.) (ii) Nothing changes for the skeletons: the proof of Theorem 1.11 needs only areas at most 2π.

**Tests (evidence only; `check_sharp_area.py`).**
* The formulas for the kernel, for caps and for the angular integral were checked exactly or to 10⁻¹⁵.
* Formula (8.8) of the paper itself, with a different quadrature in the disc, shows that V increases towards the sink for sectors of area 3.183π, 2.759π, 2.586π, 2.580π and 2.433π.
* For a = 1.2, τ = 0.5 the half-plane formula and (8.8) agree in seven digits, and the values of V on the axis have their maximum inside, near x = 0.254, where v′ changes its sign.
* As the area approaches 2π, the violation occurs only extremely close to the boundary. This may be the reason why numerical searches found it only for areas well above 2π.

**What `optional_sharp_area.diff` changes** (to be applied after `fixes.diff`): the last sentence on the area in the abstract; Theorem 1.12(c) (caps: (b) holds up to area 3π, a critical point beyond it) and the new part (d); two sentences after the theorem; the end of the proof of (c) and the new proof of (d) in Section 8.2; Question 13.4 with its subsection is removed. In the diff the exponent a is called α.

## 5. History and references

| Reference | Used for | Result |
|---|---|---|
| [JJT91] | graphs of rational Newton flows | The text was compared: definitions of n(C), r(C), l(C), the condition n(C) < r(C) < n(C)+l(C), order larger than two, loops and multiple edges admitted, bounded faces = basins of the finite poles. **Right**; see finding 3 for Theorem 1.1 |
| [SSH06] | narrow escape on the sphere | The abstract says what the paper says. **Right** |
| [DJYZ26] | hot spots on the sphere | arXiv:2611.38451, submitted 28 November 2026, authors and title right; both hypotheses (closure in an open hemisphere, μ₂ > 2) are in the abstract. **Right** |
| [Pom92, Theorem 1.3, Corollary 1.4, Theorem 2.6] | Koebe distortion, distance to the boundary, Carathéodory extension | The numbers agree with the literature that cites the book (two papers cite Theorem 2.6 for the Carathéodory extension or the characterisation of Jordan domains). The book itself was not available. **Right** |
| [Iva3, Theorems 1.4–1.7, Remark 2.7, Section 3.4] | planar case | Compared with `paper/skeleton-topology/main.tex` (md5 73f2d6017759727cc1a5d3f179ec8906). **Right** |
| [Iva1, Theorem B] | double edges and loops in the plane | Compared with `paper/gef-basins/main.tex`. **Right** |

A new search for statements on critical points of the Neumann function with a boundary pole on the sphere found nothing; the sentence "We have not found a statement on its critical points" can stay.

## 6. House style

Author line and `pdfauthor` are exactly "Curated by Paata Ivanisvili". The disclosure sentence occurs exactly once (line 1562), under one unnumbered heading "Acknowledgments". No e-mail addresses, no other names of companies, products or assistants, no internal words. The draft compiles without warnings and without overfull or underfull boxes.

## 7. Files and tests in `code_audit1_v3/`

* `fixes.diff` (findings 1–3): `patch -p1 < fixes.diff` in the folder of `main.tex`. Tested on a copy: 43 pages, no warnings, no undefined references.
* `optional_sharp_area.diff` (Section 4), after `fixes.diff`. Tested on a copy: 43 pages, no warnings, no undefined references. **Do not use it before the second check.**
* `check_inequality.py`: Proposition 8.1 for 4048 random rational functions with ∫ρ ≤ π/2 (largest quotient 0.976 < 1); the threshold 3π for caps; the example of Section 13.
* `check_three_points.py`: Theorem 1.10 for 159 random triples (131 with one maximum, 28 with two): no deviation. For one further triple the search missed a critical point; it was not counted.
* `check_small_degree.py`: Section 9.3 for N = 4, 5, 7, 12, the exact configuration and five perturbations each: always the asserted structure. Section 9.4 for N = 13,…,20: the circle is invariant (10⁻¹³), U is monotone on both half-circles, the types at s are as asserted.
* `check_sharp_area.py`: see Section 4.

## 8. Remark without a finding

When the results of `targets/skeleton-sphere-general` are added to the paper, these places must be changed: the paragraph after Theorem 1.13 ("We do not know whether the two open sets contain Morse–Smale configurations", and the conditional sentences after it), the remark on rare types in Section 12, and the text after Question 13.1. For the present version they are right.
