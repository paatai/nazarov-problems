Curated by Paata Ivanisvili

# N060, paper reflectionless-undulated-layers: paper audit 1 (hostile referee)

**Verdict: ACCEPT WITH FIXES.** 0 fatal, 0 major, 4 minor (1, 2, 3 in the paper; 5 on the sheet), 2 cosmetic (4, 6). Theorems 1.1 and 1.3 and Corollary 1.2: VALID. Finished 30 December 2026, 01:19 PT.
Read: paper/reflectionless-undulated-layers/main.tex, md5 24c1b1da703f49182e4494e8d7ed44e9 (branch cursor/nazarov-48h-hunt-3ca5, commit c817dcbb8 or later).
Started 30 December 2026, 01:04 PT. The report of the second auditor is not opened.

## 1. Statements

"Derived" = I derived the proof again, with all constants and exponents.

| Statement | Verdict | What was checked |
|---|---|---|
| (1.1), definition of reflectionless | VALID | compared with [JNRT], Sections 3.2 and 3.5: same pairing, same class of f |
| (2.1), Lemma 2.1 (criterion) | VALID | derived: diffuse, restricted growth, the splitting of f(X')−f(X), both limits, atoms excluded, separation of the two terms for \|x−x'\|>δ, d = 2 |
| Lemma 3.1 (positions) | VALID | derived; for even L the residue L/2 gives Φ_L(L/2) = 0 |
| Lemma 3.2 (analyticity) | VALID | derived: scaling k^{s−1}, algebra 𝓑, exponents η−s = α−1, η+1−s = α, radius of convergence ≥ \|D\| ≥ 3/4 > 1/4, integration by parts |
| Lemma 3.3 (c₀ = 0) | VALID | derived |
| (4.2), Lemma 4.1 (symbol) | VALID | derived, all signs; φ_ξ also checked against Bessel functions |
| Proposition 4.2 (i)–(v) | VALID; one line is missing in (ii), change 3 | derived; T and ∂_ξE(·,π) by Poisson summation agree with direct sums for s = 1.1, 1.5, 1.9; determinant ET+ξO² |
| Lemma 4.3 (kernel, range, transversality) | VALID | derived; Fejér argument, isomorphism P, compact remainder |
| Theorem 1.1 (a), (b), (c) | VALID | derived; (5.1) with \|v₊−v₋\| ≤ Cδ^{1+η}; symmetries by invariance of domain; at most 2L·2 pairs |
| Remark on w = (1,…,1) after Theorem 1.1 | true, but not proved in the paper: change 2 | own proof by uniqueness; numerical solution |
| Corollary 1.2 | VALID | derived: Brouwer, dimension d(d+1)/2, uniform boundedness |
| Theorem 1.3 (crossing hyperplanes) | VALID | derived twice, see Section 3; no gap. One may even take a ∈ (0,1), improvement 1 |
| Remarks 8.1–8.4 | VALID | ξ₀ recomputed: 2.31114, 2.10940, 1.85825, 1.51746, 0.94305; uniqueness argument of 8.2 derived |
| Abstract, third sentence from the end | FALSE as printed: change 1 | |

Fatal: none. Major: none. Minor: 1, 2, 3, 5. Cosmetic: 4, 6.

## 2. Necessary changes

**1 (minor; abstract, line 42).** "So the reflectionless measures that are not products are not contained in countably many families with a bounded number of parameters." Without a condition on the dependence this is false: the set of all locally finite Borel measures on ℝ^d has the cardinality of the continuum, so one real parameter is enough. Corollary 1.2 has the right condition. New text:
```latex
So the reflectionless measures that are not products are not contained in countably many families with a bounded number of parameters, if the measures depend on the parameters in a locally Lipschitz way.
```

**2 (minor; line 77 and Remark 8.1, line 402).** "For $w=(1,\dots,1)$ all curves are translates or reflections of one curve" is used on the sheet in a sharper form (item (37)(a): the curves $y=j+(-1)^jh(kx)$ with one density $1+\sigma(kx)$), but no text of the paper proves it. It follows from uniqueness. Add at the end of Remark 8.1:
```latex
In the same way, let $w=(1,\dots,1)$. The maps $(h_j,\sigma_j)\mapsto(h_{j+1}(\theta+\pi),\sigma_{j+1}(\theta+\pi))$ and $(h_j,\sigma_j)\mapsto(-h_{-j}(\theta+\pi),\sigma_{-j}(\theta+\pi))$ come from a translation of the plane and from the reflection $y\mapsto-y$ followed by a translation. They fix $e$ and preserve $\cX_1$ and the equations; so they fix $(h,\sigma)$. Hence $h_j=(-1)^jh$ and $\sigma_j=\sigma$ with $h(\theta+\pi)=-h(\theta)$ and $\sigma(\theta+\pi)=\sigma(\theta)$.
```
and in line 77 replace "all curves are translates or reflections of one curve: neighbouring layers are bent in opposite directions" by
```latex
the curves are $y=j+(-1)^jh(kx)$ with one function $h$ and the same density for all $j$ (Remark~\ref{rem:xi0}): neighbouring layers are bent in opposite directions
```
(and give the first remark of Section 8 the label `rem:xi0`).

**3 (minor; proof of Proposition 4.2(ii), line 283).** "By (4.2) its Fourier transform is": (4.2) gives the Fourier transform of the distribution ∂_ξφ_ξ'' on ℝ, and g is defined pointwise. One has to say that no distribution supported at 0 appears. Replace "$g$ decays exponentially. By \eqref{eq:phi} its Fourier transform is" by
```latex
$g$ decays exponentially. By \eqref{eq:phi} the Fourier transform of the distribution $\partial_\xi\partial_v^2\varphi_\xi$ is
```
and "which is integrable, since $s<2$." by
```latex
which is integrable, since $s<2$. So this distribution is a continuous function; it coincides with $g$ for $v\ne0$, and hence everywhere, because $g$ is continuous.
```

**4 (cosmetic; line 59).** "they determine the measure up to a translation and a dilation": this is true for $\nu$ on the line (Theorem 1.3 of [OM]), not for dilations of ℝ^d, which change the weights. New text:
```latex
All data with infinite total mass occur, and they determine $\nu$ up to a translation and a dilation of the line;
```

**5 (minor; sheet N060, item (34), line 170; caused by the new item (37)(b)).** "the other reflectionless measures with a growth exponent that are known to us have the exponent $d-1$ (one hyperplane) or an exponent $\ge d$" is no longer true. The measures of Theorem 1.3 have the growth exponent d−1+a, and a < 1 (numerically for all values that I tried, and by a proof: improvement 1); for m = 2, s = d−½ it is d−1+0.3723. New text:
```latex
the other reflectionless measures with a growth exponent that are known to us are those of (37)(b), with the exponent $d-1+a$, the single hyperplanes, with the exponent $d-1$, and measures with an exponent $\ge d$
```

**6 (cosmetic).** Line 59: "Known examples that are not products are" → "The examples known to us that are not products are".

## 3. Own derivations

**3.1 Theorem 1.3 (no hostile audit before; read twice).** Index s ∈ (1,2) in the plane, ν_a = |x|^a ℋ¹ on m lines.
1. *Direction of the field.* D_J is a disc and the truncation |x−x'| > δ is rotation invariant; so F_{δ,J} has all symmetries of Λ, and on ℝe₀ its second component is 0. At r e₀ the first component is r^{a+1−s}T_{δ/r,J/r} (K has degree −s, |x'|^a dℋ¹ has degree a+1). Correct.
2. *Tail.* k_l(τ) = τ^{−s−1}(1−cτ)(1+(s+1)c/τ+β₂/τ²+β₃/τ³+…), c = cos φ_l. The even part gives 2(1−(s+1)c²)τ^{−s−1}, and the next term is O(τ^{−s−3}). Σcos²φ_l = m/2 uses m ≥ 2. The sum is −m(s−1)τ^{−s−1}. Numerically g(τ)τ^{s+1} at τ = 1000 is −0.60001, −1.50000, −4.00000 for (m,s) = (2,1.3), (3,1.5), (5,1.8); formula: −0.6, −1.5, −4.
3. *Uniform bound for T_{κ,N}.* I checked all cases: κ small (only l = 0 depends on κ; the bracket (1−v)^a−(1+v)^a is O(v), s < 2); κ_l ≥ 2 (symmetric difference of [c−κ_l,c+κ_l] and [−κ_l,κ_l] has length 2|c| ≤ 2, there |e₀−τe_l| ≥ 1 and |τ| ≥ 1, so the integrand is bounded because a < s); κ_l < 2 (the interval lies in [−3,3]); N < 3; empty interval. The constant depends on a, m, s only. Correct.
4. *T(0) > 0.* The line ℝe_l has the distance sin φ_l from e₀; the force c₁(sin φ_l)^{1−s} has the direction (sin φ_l, −cos φ_l). So T(0) = c₁Σ(sin φ_l)^{2−s}. Numerically 2.3963 for m = 2, s = 1.5; c₁ = √πΓ(3/4)/Γ(5/4) = 2.3963. Correct.
5. *a ↑ s.* ∫₂^∞τ^{a−s−1}dτ = 1/(s−a)+O(1); the rest is bounded uniformly for a ∈ [0,s). Correct. T is continuous on [0,s), so a zero exists.
6. *Lemma 2.1.* ∫_B|F_{δ,J}|dν_a = 2m∫₀^R r^{2a+1−s}|T_{δ/r,J/r}|dr, and 2a+1−s > −1; N = J/r ≥ 2 on B. Dominated convergence for δ → 0, then J → ∞. Correct. The point 0, where the lines meet, needs no extra argument.
7. *Zeros.* For m = 2, 3, 5 and s = 1.1, 1.5, 1.9 T has exactly one zero on a grid of 60 points. Values of a: m = 2: 0.7224, 0.3723, 0.0894; m = 3: 0.9306, 0.5999, 0.1658; m = 4: 0.9683, 0.7309, 0.2317. For m = 2 and a = s−1 the zero is s = 1.42505, as in [RAD].

**3.2 Theorem 1.1, nonlinear test.** d = 2, w = (1,…,1), layers y = j+(−1)^jh(kx), h with the modes 1, 3, 5, σ with the modes 2, 4; I solved F = 0 at 9 points by least squares (own program, own quadrature, far layers by their mean force). s = 1.5: ε = 0.05, 0.1, 0.2 give k = 1.86461, 1.88418, 1.97047 (ξ₀ = 1.85825), σ₂ = −0.00438, −0.0176, −0.0726, and the largest residual is 2·10⁻⁷, 1·10⁻⁵, 8·10⁻⁴, that is, of the order of the omitted modes. So k−ξ₀ ≈ 2.5ε² and σ ≈ −1.75ε²cos 2θ, in agreement with the theorem. The same for s = 1.2.

**3.3 The points that I attacked hardest in Sections 2 to 6.** (a) Lemma 2.1 for d > 2: the hypothesis on D_J is only about the plane; for |x−x'| ≤ 1 < |X−X'| the z-integral converges because s > d−2, so the double integral in (2.3) is absolutely convergent. (b) The constant c₀: Lemma 3.3 needs the weights 1+σ_i with mean 1 and the uniform limit in (3.2); both are there. (c) Codimension 1 of the range: 𝒴 has the condition Σ∫f_j = 0, and on the modes l = 0, ζ ≠ 0 one has E(0,ζ) < 0. (d) (5.1): the sets {|j| ≤ J} and {j+mL: |m| ≤ ⌊J/L⌋} differ by at most 2L+1 indices with |j| ≥ J−L. (e) Theorem 1.1(c): τ(j) = n±j, L even, so (−1)^{τ(j)} = (−1)^n(−1)^j and ε' = ±ε. (f) Corollary 1.2: Θ(μ_{w,ε}) covers a ball, the other vectors form a null set. All correct.

## 4. Quotations and credits

- **[JNRT]** (source file of arXiv:1602.02821 opened): definition in Section 3.5, the three examples and the words "remains an interesting open problem" in Section 5: verbatim and correct.
- **[CFSW], [CFW]** (abstracts, and the introduction of [CFW]): periodic bands in the plane and periodic cylinders with constant nonlocal mean curvature: correct. The proof of [CFW] uses the theorem of Crandall and Rabinowitz, the one of [CFSW] a Lyapunov–Schmidt reduction; "The method is that of" is fair for both.
- **[MNT]** (source opened): they bifurcate from the union of the parallel slabs {|ζ| < λ}+τ^{−1}e_Nℤ: "infinitely many parallel slabs" is correct.
- **[CR]**: J. Funct. Anal. 8 (1971), 321–340: correct. The division by ε and one application of the implicit function theorem is their proof; with the parameter w nothing else is needed.
- **[GPSY]** (abstract): a curve and a density on it: correct. **[RW]**: only the bibliographic data were compared.
- All data of [CFSW], [CFW], [CR], [GPSY], [JNRT], [MNT], [RW] agree with Crossref.
- **Papers of the project.** [OM], Theorem 1.3 and Corollary 1.4: described correctly, up to change 4. [RP]: concentric spheres, correct. [RAD], Theorem 1.6(b) with k = 1, N = 2: correct, s−d+2 = 1.42505….
- I know of no earlier example of the two kinds. "Known examples that are not products are" (line 59) should be "The examples known to us that are not products are" (cosmetic, change 6).
- Formal points: first page, pdfauthor, acknowledgments sentence, no e-mail, no names of companies or products, 11 pages, no warnings, no undefined references: in order.

## 5. Sheet N060, item (37), and the first page (problem.tex of commit aeb7eb4b7)

Compared sentence by sentence with the paper.
- (37)(a): follows from Theorem 1.1 with w = (1,…,1) and L = 2 together with change 2 of this report (one function h, one density for all layers, σ of order ε²). Correct.
- (37)(b): the same as Theorem 1.3. Correct.
- (37)(c): the same as Theorem 1.1, Remark 8.2 and Corollary 1.2; the condition on the Lipschitz dependence is stated. "of this form" includes arbitrary heights p_j near j, because h_j may have a mean value; correct.
- Outline and credits: correct. The outline names the theorem of Crandall and Rabinowitz without a reference; the bibliography of the sheet should get it (cosmetic): `\bibitem{CR71} M.~G.~Crandall, P.~H.~Rabinowitz, \emph{Bifurcation from simple eigenvalues}, J.\ Funct.\ Anal.\ \textbf{8} (1971), 321--340.`
- First page ("Not described"), the short answer and "Still open" (a): in agreement with the paper.
- (34): change 5.

## 6. Optional improvements

1. **Theorem 1.3 holds with a ∈ (0,1).** It is enough to show T(1) < 0; then T(0) > 0 > T(1), and the discussion of a ↑ s is not needed. The growth exponent d−1+a then lies in (d−1,d). Proof:
```latex
For $\varphi\in\R$ let $F(\varphi)=\int_0^\infty[k_\varphi(\tau)+k_\varphi(-\tau)]\,\tau\,d\tau$ with $k_\varphi(\tau)=(1-\tau\cos\varphi)(1-2\tau\cos\varphi+\tau^2)^{-(s+1)/2}$, a principal value for $\varphi\in\pi\Z$. This is a continuous $\pi$-periodic even function, and $T(1)=\sum_{l=0}^{m-1}F(\pi l/m)$. In polar coordinates the Fourier coefficient $c_n$ of $F$, $n$ even, is $\frac1\pi$ times the limit for $N\to\infty$ of the first component of $\int_{|y|<N}K(e_0-y)\cos(n\varphi_y)\,dy$, where $\varphi_y$ is the angle of $y$. For $n=0$ the limit is $0$, because $B(0,N)$ and $B(e_0,N)$ differ by a set of measure $O(N)$. For $n\ge2$ the potential $\int U(x-y)\cos(n\varphi_y)\,dy$ converges after integration over the angle; it is $\kappa_n|x|^{3-s}\cos(n\varphi_x)$, and $\kappa_n>0$, because the function $\varphi\mapsto|1-\tau e^{i\varphi}|^{1-s}$ has positive Fourier coefficients for $0<\tau\ne1$. So $c_n=-\frac{(3-s)\kappa_n}\pi<0$. A continuous function whose Fourier coefficients with $n\ne0$ are negative has an absolutely convergent Fourier series. Hence $T(1)=m\sum_{j\ne0}c_{2mj}<0$.
```
   (Checked numerically: T(1) = −2.8571, −3.1437, −8.1867 for (m,s) = (2,1.3), (3,1.5), (5,1.8) by quadrature; the series 2mΣ_{j≥1}c_{2mj} gives −2.856, −3.141, −8.155. For m = 2 one gets T(1) = −2/(2−s) directly. This proof has been read by nobody else.)
2. Say in Theorem 1.3 or after it whether a is unique: numerically it is (one zero for all m, s that I tried); a proof is missing.
3. Section 1.3: the sentence on stability could give the formula: E(ξ,ζ) = c₂ξ^s (one layer) minus the repulsion of the others.
4. Remark 8.1: from ψ(w,−ε)(θ) = −ψ(w,ε)(θ+π) it follows that k is an even function of ε; for w = (1,…,1), s = 3/2 numerically k = ξ₀+2.5ε²+O(ε⁴), so the period of the waves decreases along the branch.

## 7. Programs
Own short programs (Python, floating point; tests only): the function T(a) with its zeros, the symbol E, T and ξ₀ with Bessel functions, the Poisson formulas, the nonlinear problem of 3.2. No counterexample to any statement was found.
