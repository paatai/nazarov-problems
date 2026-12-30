Curated by Paata Ivanisvili

# Paper audit 2: "Reflectionless measures on undulated layers and crossing hyperplanes" (N060, paper/reflectionless-undulated-layers)

**Verdict: ACCEPT WITH FIXES.** 0 fatal, 0 major, 6 minor (5 in the paper, 1 on the sheet), 5 cosmetic.
Object: main.tex, md5 24c1b1da703f49182e4494e8d7ed44e9 (11 pages, branch at commit aeb7eb4b7); sheet problem.tex, md5 e42e949d7ea23245e6203898e20e97c0. Started 30 December 2026, 01:05 PT; finished 01:27 PT. The report of auditor 1 was not opened. Programs: `n060_audit_layers_2_code/` (evidence only).

## 1. Statements

| Statement | Verdict |
|---|---|
| Definition (1.1), the three examples, the quotation | VALID, compared with the source (JNRT, §3.5 and §5) |
| Theorem 1.1 (a), (b), (c) | VALID |
| "For w = (1,…,1) all curves are translates or reflections of one curve" | TRUE, but no proof (issue 2) |
| Corollary 1.2 | VALID |
| **Theorem 1.3** (no hostile audit before) | **VALID**, see Section 2 |
| Lemmas 2.1, 3.1, 3.2, 3.3 | VALID |
| Lemma 4.1, Proposition 4.2, Lemma 4.3 | VALID; two sentences are missing in 4.2(ii) (issue 4) |
| Remarks 8.1–8.4 | VALID; the five values of ξ_0 confirmed by an own program |
| Sheet (37)(b), (c) | agree with Theorem 1.3, Theorem 1.1, Corollary 1.2, Remark 8.2 |
| Sheet (37)(a) | TRUE; it says more than the paper: one h and one σ for all layers (issue 2) |
| Sheet (34), sentence on growth exponents | FALSE since (37)(b) was added (issue 5) |

Derived again line by line: the reduction to the plane and the claim (2.3); the algebra 𝓑 and the bound in C^{0,α}; both formulas (4.2) with C_s′ = C_s sin((3−s)π/2)/π; all entries of the matrix (4.3); both applications of Poisson's formula; Fredholm index and range; the derivative of Ψ; (5.1) with the unsymmetric cut-off; the count 4L; the dimension count in Section 6. Direct test of (4.3) by summing the forces of 81 layers at s − d = −0.5, k = 1.2, 1.858, 2.6: the tangential part agrees with T(k, π) in 5 digits, the normal part with E(k, π) after adding the tail of the truncated sums (0.73973; found 0.7397).

## 2. Theorem 1.3 in detail

- *Kernel.* k_l is the first component of K(e_0 − τe_l); the orders τ^{−s} and τ^{−s−2} cancel in k_l(τ) + k_l(−τ); the coefficient is 2(1 − (s+1)cos²φ_l), for l = 0 it is −2s; with Σcos²φ_l = m/2 (m ≥ 2) this gives (7.1).
- *Cut-offs.* {|e_0 − τe_l| ≤ κ} has the centre cos φ_l and the half-length (κ² − sin²φ_l)^{1/2}. For κ_l ≥ 2 the two domains differ in length by at most 2|cos φ_l|, and there |τ| ≥ 1 and |e_0 − τe_l| ≥ 1. So T_{κ,N} is bounded for all κ > 0, N ≥ 2, also for N < κ_l.
- *Sign change.* T(0) = c_1Σ(sin φ_l)^{2−s} > 0; T(a) = −m(s−1)/(s−a) + O(1). Correct.
- *Crossing set.* The weight in the last integral is r^{2a+1−s} with 2a + 1 − s > −1, so Lemma 2.1 applies also to test functions that do not vanish on E.
- *Independent checks.* For m = 2, T(a) = B(a+1, 1−s) − B(s−a−1, 1−s) + B(a+1, s−a−1) + B((a+1)/2, (s−a)/2) (analytic continuation); it agrees with the integral. For s = 1.42505 the zero is a = 0.42505 = s − 1, the case of [RAD]. The pairing (1.1) itself was computed for a function f that charges the crossing point, for (m, s) = (2, 1.2), (2, 1.5), (3, 1.5), (4, 1.1): over the window |x| < J it tends to 0 at the predicted rate J^{a−s}.

## 3. Necessary changes

**1 (minor, credit; Section 1.1, l. 59).** Non-products were known for every s: Theorem N of [RP] gives the concentric spheres for all s ∈ (d−1, d). The last sentence of the paragraph claims the existence for every s as a result of this paper.
Old: `Known examples that are not products are self-similar families of concentric spheres \cite{RP} and, for one value of $s$, a homogeneous measure on two orthogonal hyperplanes \cite{RAD}. In this paper we show that for every $s\in(d-1,d)$ there are reflectionless measures that are not products, and that there are many of them.`
New: `For every $s\in(d-1,d)$ there are also reflectionless measures that are not products: self-similar families of concentric spheres \cite[Theorem~N]{RP}. For one value of $s$ a homogeneous measure on two orthogonal hyperplanes is known \cite[Theorem~1.6(b)]{RAD}. In this paper we show that for every $s\in(d-1,d)$ there are many more.`

**2 (minor, missing proof; after Theorem 1.1, l. 77; sheet (37)(a)).** The sheet states y = j + (−1)^j h(kx) with one h and one σ for all j. The paper only asserts "translates or reflections of one curve", without proof.
Old: `For $w=(1,\dots,1)$ all curves are translates or reflections of one curve: neighbouring layers are bent in opposite directions.`
New: `For $w=(1,\dots,1)$ there are even functions $h$, $\sigma$ on $\T$ with $p_j=j$, $h_j=(-1)^jh$ and $\sigma_j=\sigma$ for all $j$ (Remark~\ref{rem:one}): neighbouring layers are bent in opposite directions.`
Add after Remark 8.1:
```
\begin{remark}\label{rem:one}
Let $w=\one$, so $p_j=j$. Consider the maps
\[
S_1\colon(h_j,\sigma_j)_j\mapsto\bigl(h_{j+1}(\cdot+\pi),\sigma_{j+1}(\cdot+\pi)\bigr)_j,\qquad
S_2\colon(h_j,\sigma_j)_j\mapsto\bigl(-h_{-j}(\cdot+\pi),\sigma_{-j}(\cdot+\pi)\bigr)_j .
\]
They correspond to rigid motions of the plane that permute the lines $y=j$; so they map solutions of
$\Phi(\one,k,\cdot)=0$ to solutions. They fix $e$ and preserve $\cX_1$. By the uniqueness in the implicit
function theorem $\psi(\one,\eps)$, and hence $(h,\sigma)$, is invariant under $S_1$ and $S_2$. So
$h_{j+1}=h_j(\cdot+\pi)$, $\sigma_{j+1}=\sigma_j(\cdot+\pi)$, $h_0=-h_0(\cdot+\pi)$ and
$\sigma_0=\sigma_0(\cdot+\pi)$. Hence $h_j=(-1)^jh_0$ and $\sigma_j=\sigma_0$ for all $j$.
\end{remark}
```

**3 (minor, credit; Section 1.3, l. 90).** In Ren–Wei the unknown is the monomer density, a function, not a set.
Old: `In these papers the unknown is a set, and the equation is scalar.`
New: `In the papers on nonlocal mean curvature the unknown is a set, in \cite{RW} it is a function, and the equation is scalar.`

**4 (minor, two missing steps; proof of Proposition 4.2(ii), l. 273 and 283).** (4.2) has ξ as an end point of the integral, so analyticity in ξ is not visible. And φ_ξ″ itself is not integrable at v = 0 and −τ²C_s(ξ²+τ²)^{−(3−s)/2} is not integrable; the formula for the transform of g is right only if one differentiates in ξ first.
Old: `By \eqref{eq:phi} the series converges, together with its derivatives, locally uniformly for $\xi$ in a complex neighbourhood of $(0,\infty)$. So $E(\cdot,\pi)$ is real-analytic.`
New: `With $t=\xi r$ in \eqref{eq:phi} we get $\varphi_\xi''(m)=C_s'\xi^s\int_1^\infty r^2(r^2-1)^{-(3-s)/2}e^{-\xi rm}\,dr$. This is analytic for $\operatorname{Re}\xi>0$, and the series in $E$ converges there locally uniformly. So $E(\cdot,\pi)$ is real-analytic.`
Old: `$g$ decays exponentially. By \eqref{eq:phi} its Fourier transform is`
New: `$g$ decays exponentially. Differentiate the first formula in \eqref{eq:phi} once in $\xi$ and then twice in $v$; all integrals converge absolutely, because $s<2$. So for $v\ne0$, and by continuity also for $v=0$, $g(v)$ is the inverse Fourier transform of`

**5 (minor, false sentence on the sheet; item (34), l. 170 of problem.tex).** The measures of (37)(b) have the growth exponent d−1+a. For m = 2 there is a zero a in (0,1), since T(1) = −2/(2−s′) < 0 < T(0), s′ = s−d+2. So exponents in (d−1, d) occur for every s.
Old: `So its growth exponent $s$ lies in $(d-1,d)$; the other reflectionless measures with a growth exponent that are known to us have the exponent $d-1$ (one hyperplane) or an exponent $\ge d$.`
New: `So its growth exponent $s$ lies in $(d-1,d)$. The measures of (37)(b) have the growth exponent $d-1+a$; for $m=2$ one can take $0<a<1$, so exponents in $(d-1,d)$ occur for every $s$. All other reflectionless measures with a growth exponent that are known to us have the exponent $d-1$ (one hyperplane) or an exponent $\ge d$.`
The proof belongs in the paper; add at the end of Section 8:
```
\begin{remark}\label{rem:growth}
Let $m=2$ in Theorem~\ref{thm:cross}. Then one can take $a\in(0,1)$. Indeed, let $s\in(1,2)$ be the index in the
plane. For $a=1$ the line $\R e_0$ contributes $\int_0^\infty v^{-s}\bigl(|1-v|-(1+v)\bigr)\,dv=-\frac2{2-s}-\frac2{s-1}$
to $T(1)$, and the line $\R e_1$ contributes $2\int_0^\infty\tau(1+\tau^2)^{-(s+1)/2}\,d\tau=\frac2{s-1}$. So
$T(1)=-\frac2{2-s}<0<T(0)$. For this $a$ the measure of the ball of radius $R$ about a fixed point is comparable to
$R^{d-1+a}$ for large $R$, and $d-1<d-1+a<d$. In \cite{RP} it was left open whether such growth is possible;
\cite{RAD} gave an example for one value of $s$.
\end{remark}
```

**6 (minor; abstract, l. 42).** Without regularity in the parameters the sentence is false (one real parameter is enough to enumerate all measures).
Old: `So the reflectionless measures that are not products are not contained in countably many families with a bounded number of parameters.`
New: `So the reflectionless measures that are not products are not contained in countably many families that depend in a locally Lipschitz way on a bounded number of real parameters.`

**7 (cosmetic; l. 96, 98, 127, 129).** c_2 has two meanings: c_2 = 1 in Section 2 (c_d for d = 2), and c_2 > 0 in E(ξ,ζ) = c_2ξ^s + … (l. 273, 315, 317). New: `\varkappa_d` in place of `c_d` in l. 96 (twice), 127 and 129, and `\varkappa_2=1` in l. 98.

**8 (cosmetic; proof of Lemma 2.1, l. 119 and 125).** Two reasons are missing.
Old: `is bounded for $X\in\supp f$ by the hypothesis on $D_J$.` New: `is bounded for $X\in\supp f$, by the hypothesis on $D_J$ and because $\nu$ is locally finite.`
Old: `is the limit for $\delta\to0$ of the integrals over $|x-x'|>\delta$.` New: `is the limit for $\delta\to0$ of the integrals over $|x-x'|>\delta$, because $\nu$ is diffuse and so has no atoms.`

**9 (cosmetic; proof of (c), l. 347).** The least period of h′ is used, so ε′ ≠ 0 is needed.
Old: `that maps $\mu_{w,\eps}$ to $\mu_{w',\eps'}$.` New: `that maps $\mu_{w,\eps}$ to $\mu_{w',\eps'}$; then $\eps'\ne0$ by (b).`

**10 (cosmetic; Theorem 1.1(b), l. 72, and l. 345).** The trivial group is a one-parameter group.
Old (l. 72): `under any one-parameter group of rigid motions` New: `under any non-trivial one-parameter group of rigid motions`
Old (l. 345): `A one-parameter group of rigid motions` New: `A non-trivial one-parameter group of rigid motions`

**11 (cosmetic; l. 59).** The measure 0 is also a product.
Old: `the only other products are` New: `the only other nonzero reflectionless products are`

## 4. Optional

- Write \mathcal T(a), \mathcal T_{\kappa,N} in Section 7, as on the sheet; T is also T(ξ,ζ), a rigid motion and (as 𝕋) the circle.
- Theorems 1.1 and 1.3 answer for every s another question left open in [RP] ("Beyond products"): whether there are reflectionless measures that are neither invariant under the translations parallel to a hyperplane nor under the orthogonal maps fixing a point. One sentence after Theorem 1.3 would be enough. [RP] is final; a dated note there may be useful.
- Sheet (37)(c), last statement on uniqueness: say in which topology "near" is meant, (h_j, σ_j) in C^{1,η} × C^{0,η}, s−d+1 < η < 1, as in Remark 8.2.
- Page 11 contains only the last reference.

## 5. Quotations, credits, formal points

- *Opened:* JNRT (the quotation "remains an interesting open problem" is exact, §5; the definition in §3.5 agrees with (1.1)); Cabré–Fall–Weth (cylinders in R^N, proof by the theorem of Crandall and Rabinowitz: credit right); Minlend–Niang–Thiam (bifurcation from the periodic union of parallel slabs: right); Gómez-Serrano–Park–Shi–Yao (unknowns: curve and vortex-sheet strength, Birkhoff–Rott kernel, s = 1: right). *Abstract only:* Cabré–Fall–Solà-Morales–Weth (bands in R², Lyapunov–Schmidt: right), Ren–Wei (issue 3). *Not opened:* Crandall–Rabinowitz; the paper does not use the theorem, it applies the implicit function theorem directly, and the hypotheses named (simple kernel, codimension one, transversality) are the standard ones.
- Bibliographic data of all seven published papers agree with Crossref. [OM], [RP], [RAD] are described correctly, except for issue 1. A short search found no earlier examples of the kind of Theorems 1.1 and 1.3.
- Author line, pdfauthor, acknowledgments sentence: right. No undefined references, no overfull boxes; the PDF agrees with main.tex. No names of companies, no e-mail addresses.
- Check of this list: all 13 old texts occur exactly once in main.tex or on the sheet; copies with all changes (`apply.py`) build without warnings, the paper again with 11 pages. The old Remarks 8.2–8.4 become 8.3–8.5; no text refers to them by number.
