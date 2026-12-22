Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N114: the local question for convex bodies; two-body version for N115)

22 December 2026, 06:20–06:50 PT; final version. Audited file: `constructor_A.md`, md5 `77900d5167c947e8f8303915b5237be0` (320 lines, `MAIN_READY.txt` of 06:19 PT).
Read besides: `blind_statements_A.md`, `SKETCH.md`, `code_A/`, the records of `central-section-perimeters` ([CSP]) and `-2`. Not opened: `blind_hints_A.md` and every other `blind_*` file.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem 1** (origin-symmetric convex body in R³, Hausdorff-close to a ball, constant section perimeters ⇒ ball) | **VALID** |
| **Theorem 2** (ρ₁ C²-close to 1, K₂ convex and only Hausdorff-close to B; stability, uniqueness) | **VALID** (one harmless slip in a displayed bound, F2) |
| **Corollary 3** (a), (b) | **VALID** (wording, F4) |
| Lemmas 2.1, 3.1–3.3, 4.1, 5.1, 5.2, 6.1, Propositions 4.2, 7.1, formulas (1.7), (1.8), Section 9 | VALID, each checked line by line, twice |
| Does it answer the local question of the survey (Problem 3)? | **YES.** The survey measures closeness to the ball in the Hausdorff distance (its §2), and the sentence "We do not know the answer to any of these questions even in a small neighborhood of the unit ball" refers to all five problems (quotes checked in the authors' preprint) |
| Novelty of Theorems 1 and 2 | **NEW AS FAR AS WE CAN TELL**; one credit is missing in the text (F1) |
| Proposed sheet text (Section 13) | VALID WITH FIXES; use the wording of Section 7 |

The global question N114 stays open. ε₀ is absolute but not computed (compactness argument). No fatal or serious error was found.

## 2. The points named for the attack

1. **Which limit equation.** With g_n = λ_n⁻²f_n in the variable z = y/λ_n the identity (4.1), divided by λ_n², tends to ∫[2gΔφ + D²φ(J∇g, J∇g)] = 0. This is Δg = det D²g in the weak form; for ψ = ½|z|² − g it is det D²ψ = 1. All signs and factors recomputed: ∫|z|²Δφ = 4∫φ,
   ∫D²φ(Jz,Jz) = −2∫φ, ∫D²φ(Jz,J∇ψ) = −∫ψΔφ. On the sphere w|∇f|² + ∇²w(J∇f,J∇f) is the weak form of 2(|∇f|² − det∇²f), since div div(X⊗X) = tr((∇X)²) + |X|² for X = J∇f; this is twice 𝒞⁻¹ of the quadratic part of the perimeter in [CSP], Lemma 1.4. So two independent derivations agree.
2. **Why on the whole plane.** A test function φ with support in B(0,A) is admissible as soon as λ_n ≤ 1/(8A), and λ_n² ≤ C‖f_n‖_∞ → 0. The functions ψ_n(z) = λ_n⁻²(‖x_n+λ_nz‖ − 1) are finite and convex on all of R². So the limit equation holds for every φ ∈ C_c^∞(R²); no boundary condition or exceptional point is lost. A cone point at 0, which would
   give a Dirac mass, is excluded by the weak equation, because the test functions do not vanish there.
3. **Regularity.** Only Lipschitz continuity of ρ, convexity, and convergence of convex functions are used. The strong L²_loc convergence of the gradients, needed for the quadratic term, follows from a.e. convergence and local bounds (1.6). (4.1) holds for every convex body: I[e] = 0 for almost every u is enough. In Lemma 6.1 Alexandrov's theorem is applied to the limit ψ only;
   the blow-up at an Alexandrov point is legitimate (the terms with the constant vector p vanish because J∇ψ is divergence free), det 𝖠 = 1 and 𝖠 ≥ 0 give tr 𝖠 ≥ 2, and the singular part of Δψ is nonnegative.
4. **Uniformity in the point and in the body.** Proposition 7.1 is proved by contradiction with sequences K_n and x_n at the same time, so ε(η) depends on η only. Order of the constants: C_* (Lemma 3.3), C_** ((1.7)) absolute → η = 1/(2C_*C_**) → ε(η) → ε₀. No circle.
5. **(7.6), the nonlocal term.** Without cancellation the contribution of distance r would be (r/λ)·mean(ē²), which diverges; the cancellation in Lemma 5.2(b) gives (λ/r)²·mean(ē²). It is available because for fixed θ the function e(θ,u)² is a power series in u with coefficients bounded by ē(θ)², so four derivatives in u cost nothing. The mean of ē² over **all** caps around x₀ is at most
   Cε_n·mean(|f_n| + 𝓜f_n) ≤ Cε_n𝓜_*f_n(x₀) ≤ Cη⁻¹ε_nλ_n²; this uses Lemma 2.1 at almost every point, (1.8), and (7.1) at all radii up to π. Correct.
6. **Lemma 5.2.** (a): |W_u^{(j)}| ≤ C_φλ^{1−j} for |p| ≤ ½; the three parts at s = −4 are each O(λ⁻²). (b): both sides of (5.2) are meromorphic in Re s > −5 with poles at most at −1, −3 and agree for Re s > −1; |P_θx| ≥ r/3 on the support; hence (5.3). (c): dyadic sum of 2^{−2j}. Correct; (5.3) confirmed numerically with its constant (Section 4).
7. **Maximal functions.** (1.7) needs the maximal theorem on L^{4/3}, (1.8) on L^{3/2}; both are used correctly, and the exponent 3/2 must lie strictly between 1 and 2. That |∇f|² ≤ C𝓜f enters under a further mean is the reason for 𝓜_* instead of 𝓜.
8. **Passage to f = 0.** ‖f‖₂ ≤ C_*‖|∇f|²‖₂ ≤ C_*η‖𝓜_*f‖₂ ≤ ½‖f‖₂ with f ∈ L^∞. Correct.

## 3. Other steps
- 1.3: 2π(1−ε₀)r ≤ c ≤ 2π(1+ε₀)r, ‖f‖_∞ ≤ 2ε₀/(1−ε₀) ≤ 3ε₀. 1.4: gauge restricted to a plane; density (1+|y|²)^{−3/2}.
- Lemma 2.1: constants 9/16, 1/4, 3/16 recomputed; the case s = ¼ is excluded by the size of ‖f‖_∞; the discs lie in B(0,2). The estimate holds at every point of differentiability.
- Lemma 3.1: the number of α with |α| = k is (k+1)(k+2)/2, so Σ(1+|α|)⁻⁴ converges; interpolation for the multiplication by u^α. Lemma 3.2: ratio 12|∇f|² ≤ 12/64.
- Lemma 4.1: derivative of ∇W by moving the great circle; D²W = ∇²w + wg₀ for functions homogeneous of degree 1. Lemma 5.1: product formula for μ_k(s), μ_k(1)μ_k(−4) = −8π²/3, c₀ = −3/(4π²).
- Lemma 6.1, Step 2: the circle means of g decrease at least like −c log r if ν ≠ 0. (Radial example: ψ′ = √(r²+c), c > 0, has a Dirac mass at 0 and g ~ −(c/2) log r, in agreement.)
- 9.1: 0 ≤ D²p₁ ≤ 1+Cε on |y| ≤ 1; the point x is a point of differentiability of ρ₂ as well. 9.2: the algebra of (9.1), the integration by parts along C_u (al₁ ∈ C¹, g Lipschitz, almost every u), and 𝖭[Z] ≤ Cε(|g|+|∇g|²) term by term. 9.4: ‖𝒞⁻¹E‖_∞ ≤ C‖E‖_{H⁴}.
  9.5: χ_n → ½|z|² in C²_loc, m_n → 1 with |∇m_n| ≤ Cλ_n, |∇ψ_n(0)| → 1; the term with 𝒞⁻¹E_n is O(ε_nλ_n²). 9.6. All correct.
- Consistency with [CSP], Theorem C (non-convex Lipschitz bodies near the ball with constant perimeters): they satisfy (4.1) and Lemma 3.3 but not Lemma 2.1 and not the step tr 𝖠 ≥ 2. Consistency with `central-section-perimeters-2`: its pairs are far from the ball.

## 4. Numerics (own programs, `code_audit_A/`; evidence only)
- `check_identities.py`: Lemma 4.1 for a random even b of degree 6: error 4·10⁻¹⁴. For a general even ρ the identity (4.1) has the additional term 2∫(per−2π)b dσ on the right; for random smooth ρ the defect is 3·10⁻¹⁵. (9.1) at 20 random planes: 3·10⁻¹⁷.
- `cone_points.py`: the same identity for the convex body conv(B ∪ {±(1+δ)e₃}), which has two cone points: defect ≤ 10⁻¹⁴ for polynomials w of degree 10, ≤ 10⁻¹² for test functions concentrated at the cone point. So the almost-everywhere argument in Proposition 4.2 gives the right constant also at singular points.
- `kernel.py`: (5.3) for a compactly supported bump and H = cos 4α predicts −(12/π)∫w/sin⁴r; ratio to the computed integral 0.984, 0.996, 0.999, 0.9997 for λ = 0.1, 0.05, 0.025, 0.0125 (r = 8λ). For H = 1 and H = cos 2α the integral vanishes off the support, as Lemma 4.1 requires. λ² max|b| ≈ 0.84–0.87.
- `rough_body.py`: (7.6) for a convex body with edges of size h through every region (rotated regular polygon), λ = h: left side/λ² → −0.93, nonlocal term/(λ²‖f‖_∞) = −0.089, −0.094, −0.094 for h = 0.098, 0.049, 0.025. This is the predicted order O(‖f‖_∞).
- `code_A/checks.py` rerun: output identical.

## 5. Fixes (none of them affects a result)
- **F1 (credit, required for the sheet and a paper).** The way convexity enters has a close relative in M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, *A solution to the fifth and the eighth Busemann–Petty problems in a small neighborhood of the Euclidean ball*, Adv. Math. 390 (2021), 107920, arXiv:2101.08384, Section 6 (Corollary 1 and Lemma 2; also §5 of the survey):
  for a convex body near the ball 0 ≤ h_K − ρ_K ≤ ε‖η‖₂ + C𝓜ν, with the low and high frequencies η, ν of h_K. Its core is the same as in Lemma 2.1: a deviation at a point forces a comparable mean over a cap of the corresponding radius. There the smoothing of the equation on high frequencies makes the constant harmless; here there is no such gain, and the small constant η of Proposition 7.1 replaces it.
  Section 11 should say this. What is new: the identity (4.1) for arbitrary convex bodies, the reduction to det D²ψ = 1, the small constant.
- **F2 (Section 9.2).** The bound |ρ₂^{1−2k} − ρ₁^{1−2k}| ≤ 2k·2^{2k}|g| is false for k = 0 (left side |g|, right side 0). Write "k ≥ 1; the term k = 0 is g". The estimate of 𝖭[D] already contains C|g|.
- **F3 (Lemma 5.2(b)).** After the substitution the function (sin t/t)^s H(β+π/2+t) is not even in t. Say that its odd Taylor terms integrate to 0 over the symmetric interval; so C⁴ is enough and the only poles are −1 and −3.
- **F4 (Corollary 3(a)).** Read: "in the set of all origin-symmetric convex bodies K ⊂ R³ for which per_K is constant". Useful consequence: a path of such bodies which is continuous in the Hausdorff metric and contains a ball consists of balls (compare the statement on C²-continuous families in item (i) of the sheet).
- **F5 (Section 7(c)).** The rotation J depends on the metric: J_θ = J + O(λ_n²) in the coordinates z on compact sets. J occurs twice, so the orientation at −x₀ does not matter. One sentence.
- **F6 (Section 13, sheet text).** Define e, 𝓜_* and the derivative; say that ε₀ is not computed; include the step that makes the nonlocal right side negligible (without it the proof in brief has a gap). See Section 7.
- **F7.** Sections 10.3 and 11 refer to `constructor_A2.md`, which is not in the folder; do not quote it on the sheet. The number "Section 6.4, Theorem 1" is that of the first edition (1992) of Evans–Gariepy, as stated.

## 6. Novelty (search of 22 December 2026)
- *arXiv* (20 queries: perimeters and central sections, equal or constant perimeters, geometric tomography, neighbourhoods of the ball, nonlinear Funk transform, the recent papers of V. Yaskin and D. Ryabogin; all titles of 17–22 December 2026 in MG, FA, CA, DG, AP): nothing on constant or equal perimeters of central sections. Opened:
  2610.10229 (Fish–Ryabogin–Sun–Yaskin: volumes of parallel sections), 2612.32832 (Busemann–Petty problem for quermassintegrals), 2605.00299 (Haddad–Ryabogin: non-central sections), 2101.08384 (see F1), 1003.4056.
- *Citations* of the survey (2), Ryabogin–Yaskin 2013 (7), Yaskin 2010 (5), Ryabogin–Yaskin–Zvavitch (5), and full-text searches: no local or global result. Repository manuscripts of 2026: Z. He (7 December; largest sections, already on the sheet); A. Ferudun, DOI 10.5281/zenodo.23383407 (15 October; C²-close bodies whose central sections are the largest among the parallel ones); a note of 18 December, DOI 10.5281/zenodo.25369770
  (the body with radial function u ↦ per(K∩u^⊥) need not be convex). None concerns N114.
- A public problem list (AIM 2010, Problem 20) has a note with local injectivity on finite-dimensional families of radial functions; much weaker. Gardner's update of 14 September 2026: "still open".
- **Verdict: Theorems 1 and 2 NEW AS FAR AS WE CAN TELL.**

## 7. Accepted wording

**N114.** Literature status: STILL OPEN (the global question). *Our progress* (head line): "verified (passed hostile audit and blind reconstruction) --- partial result: the local question has a positive answer: a convex body in a small Hausdorff neighbourhood of the ball with constant section perimeters is a ball; the same holds for every convex body of revolution; without
convexity there are non-ball examples arbitrarily close to the ball; the global question remains open." (Only after the blind reconstruction is positive.)

New item after (iii), with proof (compiled in the present sheet: 5 pages, no overfull line):

```latex
\item[(iv)] \emph{The local question.} There is an absolute constant $\varepsilon_0>0$ (not computed) such that every origin-symmetric convex body $K\subset\R^3$
with $(1-\varepsilon_0)rB\subset K\subset(1+\varepsilon_0)rB$ for some $r>0$ and with constant $\mathrm{per}_K$ is a ball. No smoothness is assumed. So in a small
neighbourhood of the unit ball in the Hausdorff metric, which is the metric used in the survey \cite[\S2]{ANRY23}, there is no body as in Problem~3; by~(iii) this is
false without convexity. Consequently a path of origin-symmetric convex bodies with constant section perimeters that is continuous in the Hausdorff metric and contains a ball consists
of balls. The same statement holds in $\R^n$, $n\ge3$, for sections by two-dimensional subspaces. There is also a version with stability for two bodies, one of which is
$C^2$-close to the ball (see N115).
\end{itemize}
\emph{Proof of \textup{(iv)}.} Normalize $\mathrm{per}_K=2\pi$ and write $\rho=1+f$. For orthogonal unit vectors $\theta,u$ let $F(\theta,u)=\sqrt{\rho^2+(\partial_\tau\rho)^2}$ at
$\theta$, $\partial_\tau$ the derivative along $S^2\cap u^\perp$, and $e=F-1$. Let $\mathcal M$ be the maximal function over spherical caps and $\mathcal M_*h=(\mathcal M|h|^{3/2})^{2/3}$;
the operator $\mathcal M_*$ is bounded on $L^2(S^2)$.

\emph{Step 1.} For each $x\in S^2$ the function $y\mapsto\|x+y\|_K$ is convex on $x^\perp$. This gives $|\nabla f(x)|^2\le C\mathcal Mf(x)$ if $\|f\|_\infty$ is small.

\emph{Step 2.} The equation says that the Funk transform of $f$ is minus the integral of $F-\rho$ over $S^2\cap u^\perp$. For fixed $\theta$ the function $F-\rho$ is a power series in $u$ with
coefficients $O(|\nabla f(\theta)|^2)$, and on each coefficient the Funk transform gains half a derivative. Hence $\|f\|_{L^2}\le C\||\nabla f|^2\|_{L^2}$.

\emph{Step 3.} Let $\mathcal Cb(x)=\frac12\int_{S^2}|\langle x,u\rangle|b(u)\,d\sigma(u)$. Since $F^2-1=2e+e^2$ and $\int_{S^2\cap u^\perp}e\,d\theta=0$, integration of $F^2-1$ against $b=\mathcal C^{-1}w$ and
the formula $\int_{S^2\cap\theta^\perp}u\otimes u\,b(u)\,du=\nabla^2w+wg_0$ give, for every even $w\in C^\infty(S^2)$,
\[
\int_{S^2}\bigl[(2f+f^2)(\Delta w+2w)+w|\nabla f|^2+\nabla^2w(J\nabla f,J\nabla f)\bigr]d\sigma
=\int_{S^2}\int_{S^2\cap\theta^\perp}e(\theta,u)^2\,b(u)\,du\,d\sigma(\theta),
\]
where $J$ is the rotation by $\pi/2$ in $\theta^\perp$. The principal part on the left is the weak form of $2\Delta f-2\det\nabla^2f$.

\emph{Step 4.} Let $w$ be a fixed bump function rescaled to width $\lambda$ at $\pm x$. The kernel of $\mathcal C^{-1}$ is a multiple of $|\langle x,u\rangle|^{-4}$, so $|b|\le C\lambda^{-2}$, and
$|\int_{S^2\cap\theta^\perp}Hb\,du|\le C\lambda^2r^{-4}\|H\|_{C^4}$ if $\theta$ has distance $r\ge C\lambda$ from $\pm x$. If $|\nabla f(x)|=\lambda$ and $\mathcal M_*f(x)\le\eta^{-1}\lambda^2$, then, with
Step~1, the right side of the identity is at most $C\eta^{-1}\|f\|_\infty\lambda^2$.

\emph{Step 5.} Claim: for every $\eta>0$ one has $|\nabla f|^2\le\eta\,\mathcal M_*f$ almost everywhere if $\|f\|_\infty\le\varepsilon(\eta)$. Otherwise there are bodies $K_n$ with $\|f_n\|_\infty\to0$ and points
$x_n$ with $\lambda_n=|\nabla f_n(x_n)|$, $\mathcal M_*f_n(x_n)<\eta^{-1}\lambda_n^2$. The convex functions $\psi_n(z)=\lambda_n^{-2}(\|x_n+\lambda_nz\|_{K_n}-1)$ on $x_n^\perp\cong\R^2$ are locally bounded. A
subsequence converges, with gradients in $L^2_{\rm loc}$, to a convex function $\psi$ on $\R^2$. By Steps~3 and~4, $\det D^2\psi=1$ in the weak sense on the whole plane. Moreover $g=\frac12|z|^2-\psi$ has bounded means over the discs
$|z|<R$, $R\ge1$, and $|\nabla\psi(0)|=1$ if $\psi$ is differentiable at $0$. By Alexandrov's theorem the pointwise Hessian of $\psi$ has determinant $1$ almost everywhere, so its trace is at least $2$ and
$\Delta\psi\ge2$. So $g$ is superharmonic on the plane with bounded means, hence constant, and $\nabla\psi(0)=0$, a contradiction.

\emph{Step 6.} By Steps 2 and 5, $\|f\|_{L^2}\le C\eta\|\mathcal M_*f\|_{L^2}\le C'\eta\|f\|_{L^2}$. For small $\eta$ this gives $f=0$. \qed

\smallskip\noindent\emph{Still open:} the global question (bodies far from the ball).
```

Credits: "Statements (i), (iii), (iv) and the convex case of (ii) are new as far as we can tell; the smoothing method for $I$ is standard. In the proof of (iv), Step 1 is of the same kind as an estimate of Alfonseca, Nazarov, Ryabogin and Yaskin [ANRY21, §6], who used convexity to bound the difference of the support function and the radial function of a body near the ball by the maximal function;
there the equation gains smoothness on high frequencies, here it does not, and the small constant η takes its place. Compactness and blow-up with a Liouville theorem is a standard method for elliptic equations. Quoted: Alexandrov's theorem (Evans–Gariepy 1992, Section 6.4) and the maximal theorem (Stein 1993, Chapter I)."

Two older sentences of the sheet need a change: "The question is open also for bodies close to the unit ball" (statement) and "Local version. Open: …" (previous results; keep the quote and add that item (iv) answers it for Problem 3).

**N115** (its theorem that uniqueness fails is not affected). New item after (iii) in the part on uniqueness near the ball:

```latex
\item[(iv)] \emph{One body only Hausdorff-close to the ball.} There are absolute constants $\varepsilon_0>0$ and $C$ (not computed) with the following property. Let $K_1,K_2\subset\R^3$ be origin-symmetric convex bodies,
$\|\rho_1-1\|_{C^2}\le\varepsilon_0$ and $(1-\varepsilon_0)B\subset K_2\subset(1+\varepsilon_0)B$. If $\mathrm{per}_{K_1}=\mathrm{per}_{K_2}$, then $K_1=K_2$. No smoothness of $K_2$ is assumed. More generally,
$\|\rho_1-\rho_2\|_{L^2}\le C\|E\|_{H^{1/2}}$ if $E=\mathrm{per}_{K_2}-\mathrm{per}_{K_1}$ satisfies $\|E\|_{C^4}\le\varepsilon_0$. For the unit ball $K_1$ this contains the local theorem of problem N114, item~(iv), and the proof is the
proof given there with $\rho_2-\rho_1$ in place of $\rho-1$; an integration by parts along the great circles removes the linear term that contains the derivative of $\rho_1$.
```

What remains open, (2): "Uniqueness for two convex bodies that are both close to the ball in the Hausdorff metric only; if one of them is close to the ball in $C^2$, uniqueness holds by (iv)." In (1) add: "the answer is yes in a neighbourhood of the ball".

**Not to be claimed:** an explicit ε₀; two bodies that are both only Hausdorff-close to the ball (there Lemma 2.1 fails for the difference: max(|x|,δ) and |x| differ by at most δ, their slopes by 1); bodies far from the ball; hyperplane sections in Rⁿ, n ≥ 4.

## 8. Places in earlier texts that become outdated (for the record)
- `paper/central-section-perimeters/main.tex` (md5 `a8e83b1e…`): line 88 (last sentence), line 617 ("and so must the missing lemma"), Section "The Hausdorff-local question for convex bodies" (lines 632 ff.: the existence question is answered, and (ML) follows; the inequality (ML-X) for pairs is not proved), line 679.
- `paper/section-perimeters-nonuniqueness/main.tex` (md5 `2a7936bf…`): Section "Constant perimeters" ("It remains open"; positive also in a Hausdorff neighbourhood of the ball) and the paragraph "Near the ball" (line 105).
- `targets/THIRD_PASS_CANDIDATES.md`, row 36.
