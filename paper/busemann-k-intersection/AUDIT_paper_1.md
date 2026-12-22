Curated by Paata Ivanisvili

# AUDIT_paper_1 — `paper/busemann-k-intersection/main.tex` (N118), auditor 1

Object: `main.tex`, md5 fc68e67f6fcb7580990fcbfe304c78f0 (the same before and after the audit), 947 lines, 19 pages. Audit: 21 December 2026, 15:31–16:06 PT.
For context I read `STATUS.md`, the target's `AUDIT.md` and the sheet. I did not open the constructor's, the hostile auditor's or the blind reports, their programs, or anything of the other paper auditor. `main.tex` was not edited; no git command that writes was used.

**Remark on the task.** The task text asks to check "the counterexample (the body, its k-intersection body, non-convexity)". The paper contains no such statement. It proves a volume inequality (Busemann's intersection inequality for I_kK); it is not about the convexity of I_kK.
Its only counterexample is the negative answer to Question 3 of [KPZ11] for k > n/2 (Section 1.1, text after Theorem 1). This is what I verified as "the main counterexample" (Section 5 below), together with all positive results.

## 1. Overall verdict

**ACCEPT WITH FIXES.** FATAL: 0. MAJOR: 1 (F1, credit). MINOR: 5 (F2–F6).

I re-derived every numbered statement and every displayed constant. All theorems, lemmas, corollaries and remarks are correct as printed and all proofs are complete. No fix touches a theorem or a proof. F1 and F2 are about credit and the state of the question for k > n/2; F3 is one sentence that is
false for part of the range of the question it refers to; F4–F6 are small. The fixes are nine replacements; each old text occurs exactly once. `code_audit1/fixes.diff` was tested in a scratch copy with `patch -p1`: 20 pages, no LaTeX or package warning, no overfull line (the two underfull lines
in the bibliography are the old ones).

## 2. Verdict for every numbered statement

| Statement | Verdict | What was checked |
|---|---|---|
| (1.1), (1.2), C_{n,k}, L = ½IK for k = 1, equality for k = n/2 | CORRECT | constants recomputed; n ≥ 3 is needed for the equality cases |
| Theorem 1 (a), (b) | CORRECT | all 1 ≤ k ≤ n−1 with the divisibility conditions; (b) by duality; equality transferred between K and I_kK |
| Remark 1.1 (i) | CORRECT | from Theorem 1 of [GKS99] with the change of the Fourier normalisation (factors (2π)^{-2}, (2π)^{-3}); recomputed on balls and ellipsoids; A''(0) < 0 by uniform convexity |
| Remark 1.1 (ii) | CORRECT | sums, linear images, C^m-neighbourhood of the ball, m > k |
| Theorem 2 | CORRECT | also for k_i > n/2 and k_i not dividing n; equality cases |
| Corollary 1.2 | CORRECT | r = n − jk between 1 and n − 1; E = I_rE'; equality |
| Theorem 3 | CORRECT | both bounds and the passage to (log n/n)^{2/3} |
| Theorem 4, classes (i)–(iv) | CORRECT | both projections transitive in every class; equality cases |
| Lemma 2.1, (2.2), (2.3) | CORRECT | Fubini at 0 and at infinity for 0 < Re z < n |
| Remark 2.2 | CORRECT | |
| Lemma 2.3, (2.4)–(2.7) | CORRECT | power r^{n−1}, evenness of G_1, absolute convergence, complex z_i |
| Lemma 2.4, (2.8)–(2.10) | CORRECT | existence criterion and uniqueness for 1 ≤ k ≤ n−1, only continuous radial functions; k = 1 and n − k = 1 (two-point spheres) included |
| (2.11), Lemma 2.5, Lemma 2.6 | CORRECT | block triangular argument, \|det A\| = α/β, volume factors |
| Theorem 3.1, (3.1)–(3.4) | CORRECT | real k_i; superposition over dilates; constants by (2.7) |
| Section 3.1, (3.5), (3.6) | CORRECT | passage from almost all to all scales, reduction to three bodies, hypothesis of Burchard's theorem satisfied (radii 1, 1, 1) |
| Section 3.2, (3.7), (3.8) | CORRECT | independent of Burchard's theorem; the choice s_2 = tℓ(y/t)/ℓ(0) gives the strict triangle inequalities; uniqueness of the minimal centred ellipsoid |
| (4.1), (4.2) = (1.6) | CORRECT | constant k^l/n |
| Remarks 4.1, 4.2 | CORRECT | l = 2 is Hölder's inequality; parity condition in Remark 4.2 |
| Lemma 5.1, (5.1)–(5.4) | CORRECT | lines Re z = n/m, m even; exponents at both ends of the strip; three lines theorem with polynomial growth; loss (s_1+2)/(4m²) ≤ 3k³/n² |
| Lemma 5.2, (5.5), (5.6) | CORRECT | ‖U‖, ‖V‖, exponents ±pδ, factor e^{1/8}2^{k/n} < 2, Stirling with the exact cancellation |
| (6.1)–(6.3), Lemma 6.1 | CORRECT | degrees, Jacobians, Fubini (N − k > 0) |
| (6.6)–(6.12) | CORRECT | constant fixed by f = g = 1; for (8,3) both sides are 2π⁵/9 |
| Section 6.4, (6.13) | CORRECT | sign of q_0, phases, choice of ζ_1, …, ζ_N, continuity in e |
| Remark 6.2, (6.14) | CORRECT | the computation in class (iii) works for k = 1, 2, 3 |
| (7.1), statements (M), (S), affine invariance | CORRECT | factor \|det A\|^{−2+k/N} on both sides; D_{N,k} |
| Proposition 5 (a), (b), (c) | CORRECT | order of the two Hölder and the Minkowski inequalities (p ≤ p'); rearrangement of Q_+ |
| Lemma 7.1, Corollary 7.2 | CORRECT | l = 2 by Parseval, l ≥ 3 by Theorem 3.1; approximation in L¹ and L^p |
| Section 7.3 | CORRECT | 1.12 (value 1.1124); (S)_{N,k} is false for N/2 < k < N, N ≥ 2; μ_j |
| Remark 7.3 | CORRECT | |
| Abstract | CORRECT | every claim is proved in the text |
| Introduction | CORRECT WITH FIXES F1, F2, F3 | |

## 3. Issues and exact replacement texts

**F1 (MAJOR, credit). Section 1.4: the known multilinear formula for |IK| is missing, and the sentence on k = 1 is inaccurate.** E. Milman, S. Shabelman and A. Yehudayoff (Invent. Math. 241 (2025), Theorem 1.9) proved |IK| = lim_{p→−1+} ((p+1)/n) ∫_{K^n} |det(x_1,…,x_n)|^p dx for all star bodies
and deduced Busemann's inequality from it by symmetrization; they call the formula new even for convex bodies. For k = 1 it is the paper's key formula (1.6) in another form: (p+1)|t|^p → 2δ(t), ∫_{S^{n−1}} δ(Σθ_ix_i) dθ = 2δ(det(x_1,…,x_n)), and with θ = (1,s_2,…,s_n)/|·| the
powers of |·| cancel and ds_i/s_i^n remains. I also checked this numerically (Section 5). Busemann's formula in [Bus53] expresses |K|^{n−1}, not |IK|, by multilinear integrals. No theorem of the paper is affected.
```latex
% old
For $k=1$, the idea of expressing the volume of the intersection body by multilinear integrals goes back to Busemann \cite{Bus53}.
% new
For $k=1$, multilinear integrals already occur in Busemann's proof of \eqref{eq:Bus} \cite{Bus53}. A multilinear formula for the volume of the intersection body itself is due to Milman, Shabelman and Yehudayoff \cite[Theorem~1.9]{MSY25}:
\[
|IK|=\lim_{p\to-1^+}\frac{p+1}n\int_{K^n}|\det(x_1,\dots,x_n)|^p\,dx_1\cdots dx_n .
\]
They deduced \eqref{eq:Bus} from it by Steiner symmetrization. For $k=1$ and $K=-K$, \eqref{eq:method} is another form of this formula, because $(p+1)|t|^p\to2\delta(t)$ as $p\to-1^+$ and $2\delta(\det(x_1,\dots,x_n))=\int_{\sph}\delta(\theta_1x_1+\dots+\theta_nx_n)\,d\theta$.
```
```latex
% old
\bibitem[Pet61]{Pet61}
% new
\bibitem[MSY25]{MSY25}
E.~Milman, S.~Shabelman and A.~Yehudayoff, \emph{Fixed and periodic points of the intersection body operator}, Invent. Math. \textbf{241} (2025), no.~2, 509--558, \href{https://doi.org/10.1007/s00222-025-01342-z}{doi:10.1007/s00222-025-01342-z}.

\bibitem[Pet61]{Pet61}
```

**F2 (MINOR, credit and completeness). The question of [KPZ11] has a negative answer for every k > n/2, not only if n − k divides n, and this follows from Yaskin's local theorem.** Let n/2 < k < n and let L be smooth, close to the ball and not an ellipsoid. Then K = I_{n−k}L exists
(Remark 1.1(ii)), |K| < |I_{n−k}B_L| by [Yas24, Theorem 5], and the argument of the proof of Theorem 1(b) gives I_kK = L and |I_kK| > |I_kB_K|. I certified an example for (n,k) = (5,3), where n − k does not divide n (Section 5). The present text leaves these k undecided and does not give this credit.
Moreover, [ANRY23] states the conjecture for k ≤ n/2, not k < n/2.
```latex
% old
So for $k>n/2$ one has to expect the reversed inequality, as Yaskin \cite{Yas24} pointed out, and by Theorem~\ref{thm:1}(b) below the answer to the question is negative when $k>n/2$ and $n-k$ divides $n$; for $k=n-1$ this is Busemann's inequality for the body $I_kK$. The restriction $k<n/2$ in the later formulations of the problem \cite{Yas24,ANRY23} is therefore needed.
% new
So for $k>n/2$ one has to expect the reversed inequality, as Yaskin \cite{Yas24} pointed out. His local theorem \cite[Theorem~5]{Yas24}, applied to $I_kK$ and $n-k$ in place of $K$ and $k$, shows that the answer to the question is negative for every $k>n/2$: \eqref{eq:conj} is false if $I_kK$ is sufficiently close to a ball and is not an ellipsoid, and there are such $K$ by Remark~\ref{rem:covered}(ii). If $n-k$ divides $n$, then \eqref{eq:conj} is false for all $K$ except centred ellipsoids, by Theorem~\ref{thm:1}(b) below; for $k=n-1$ this is Busemann's inequality for the body $I_kK$. The restriction to $k\le n/2$ in the later formulations of the problem \cite{Yas24,ANRY23} is therefore needed.
```
```latex
% old
Part (b) shows that the answer to the question of \cite{KPZ11} is negative when $k>n/2$ and $n-k$ divides $n$: take a body $L$ that is not an ellipsoid
% new
To get bodies with strict inequality in (b), take any body $L$ that is not an ellipsoid
```

**F3 (MINOR). After Theorem 3: "it is not" is true only for k < n/2.** Theorem 1.3 of [KPZ11] and the question before their Question 3 are for all 1 ≤ k ≤ n−1. For k = n−1 convexity is needed: let ρ_L^n = 1 + (M/ε)·(smooth bump of width ε at |θ·e| = 1/2) and K = I_1L. Then I_{n−1}K = L and
|L| ≥ (1+cM)κ_n for all ε, but ρ_L^{n−1} is only of order (M/ε)^{(n−1)/n} on a band of width ε, so |K| tends to its value for the unit ball as ε → 0. So |I_{n−1}K|/|I_{n−1}B_K| is unbounded, even for n = 3 (numerically 21.7 for M = 100, ε = 10^{−4}). For k ≥ cn/log²n the answer
follows already from Yaskin's bound √(n/(2k)), as he remarks.
```latex
% old
is needed for a bound of this kind; it is not.
% new
is needed for a bound of this kind; for $k<n/2$ it is not (for $k\ge cn/\log^2n$ this already follows from Yaskin's bound).
```

**F4 (MINOR, credit). Rearrangement inequality for sets.** The inequality (3.2) for indicator functions was already published by C. A. Rogers in 1957; recent papers in the field ([APPS24] among them) cite him together with [BLL74]. (According to arXiv 1712.00109 his proof leaves the convergence of repeated symmetrizations to the literature, so [BLL74] must stay.)
```latex
% old
By the inequality of Brascamp, Lieb and Luttinger \cite{BLL74} (see also
% new
By the inequality of Rogers \cite{Rog57} and Brascamp, Lieb and Luttinger \cite{BLL74} (see also
```
```latex
% old
\bibitem[SW25]{SW25}
% new
\bibitem[Rog57]{Rog57}
C.~A.~Rogers, \emph{A single integral inequality}, J. London Math. Soc. \textbf{32} (1957), no.~1, 102--108, \href{https://doi.org/10.1112/jlms/s1-32.1.102}{doi:10.1112/jlms/s1-32.1.102}.

\bibitem[SW25]{SW25}
```

**F5 (MINOR, notation). Γ is the gamma function in (2.3), Section 5 and Section 7.3, but the function g_{[k]} in Section 6.**
```latex
% old
let $F=f_{[k]}$ and $\Gamma=g_{[k]}$; these functions are homogeneous of degree $-(2N-k)$.
% new
let $F=f_{[k]}$ and $\Gamma=g_{[k]}$; these functions are homogeneous of degree $-(2N-k)$. (In this section $\Gamma$ does not denote the gamma function.)
```

**F6 (MINOR). Section 7.3: "numerical experiments … gave no counterexample" says nothing about what was tested.** For bodies of revolution the test is exact on the level of the bodies and easy to repeat (I did this independently, Section 5), so one sentence is enough.
```latex
% old
numerical experiments for several pairs with $k\nmid n$, among them $(5,2)$ and $(8,3)$, gave no counterexample.
% new
numerical experiments for several pairs with $k\nmid n$, among them $(5,2)$ and $(8,3)$, gave no counterexample. (We tested, for example, bodies of revolution for which $\rho_K^{\,n-k}$ is a polynomial in the cosine of the angle with the axis; then $\rho_{I_kK}^{\,k}$ is an explicit polynomial.)
```

## 4. Points that I attacked and that hold

- **From the definition to T_k.** Koldobsky's theorem is proved in Lemma 2.4 for continuous radial functions by averaging over SO(n), so no regularity of K or I_kK is hidden in Theorems 1–4. Existence of I_kK is a hypothesis everywhere; it is never used outside it.
- **Where k | n is used.** Only in l = n/k factors in (4.1). All partial convolutions converge because a_2+…+a_j ≤ n − a_1 < n.
- **Equality for l ≥ 4.** Dividing by ∏_{i≥4}|s_iK_i| and s_4,…,s_l → 0 gives (3.6) for all three scales, which is more than Burchard's theorem needs. Section 3.2 gives the same conclusion from Riesz's inequality alone; I checked both routes.
- **Interpolation.** For Re w = 0 and Re w = 1 the exponents n/(n−s_0) and n/(n−s_1) are the same for f^α and g^α; the smallest m is 2, where Theorem 3.1 is replaced by Parseval's formula.
- **Theorem 4.** (6.9) uses the first projection for φ_e and the second for χ_ζ; with only one transitive projection this argument would not work. In the equality case the matrix A is found for almost every e and then for all e by continuity.
- **Statement (M)_{N,k} for N/2 < k < N** (left open in the paper): I computed its second variation at φ_0. In the O(N)-type of degree 2 the quotient is 1 to all computed digits (affine invariance forces it to be at least 1), in degrees 4, 6, 8 it is far below 1, also for (4,3), (3,2), (5,3), (5,4), (8,5). So this test (numerical, not a proof) shows no local obstruction, and the text of
  Section 7.3 is a fair description.

## 5. Numerical verification (`code_audit1/`, independent programs with their outputs)

| Program | Result |
|---|---|
| `check_counterexample.py` | **Counterexamples for k > n/2, certified with interval arithmetic.** With t = θ·e: ρ_L^k = 1 − 3t² + (7/2)t⁴ and K = I_{n−k}L (explicit polynomial). \|L∩H\| = \|K∩H^⊥\| holds on 50 random H to 1e−15. (n,k) = (3,2): \|I_2K\|/\|I_2B_K\| ∈ [1.022254, 1.022257]; (n,k) = (5,3): ratio ∈ [1.009091, 1.009096]. |
| `check_revolution.py` | I_kK for bodies of revolution, solved exactly from the definition, without Fourier analysis; about 10⁴ bodies for each pair. k \| n, k < n/2 (13 pairs up to n = 20): ratio ≤ 1. n−k \| n, k > n/2 (9 pairs): ratio ≥ 1. k = n/2: \|ratio − 1\| < 1e−14. k ∤ n, k < n/2 (9 pairs, among them (5,2), (7,3), (8,3)): no value above 1. n−k ∤ n, k > n/2 (5 pairs): ratio ≥ 1. |
| `check_general.py` | Bodies without symmetry, 15 pairs: definition of I_kK to 2e−15 on random H; volume ratios on the correct side of 1 by many standard errors, and equal to 1 within the error for k = n/2. |
| `check_theorem2.py` | Theorem 2 for (2,2,1), (3,3,1), (3,2,2), (2,2,2,1), (3,3,2), (4,4,1), (5,2,2), (4,4,3), (4,1,1) and Corollary 1.2 for six triples (n,k,j): no violation; ratio 1 for a common ellipsoid. |
| `check_identities.py` | (2.5) for n = 3 with three different bodies: 2e−10. Lemma 6.1 for N = 2, k = 1 with two unrelated quadratic forms: 5e−15. (2.3), (2.9), (2.11), C_{n,k}, Remark 1.1(i), μ_j: correct. (5.4) against 3k³/n² for all n ≤ 1500: correct. |
| `check_k1_formula.py` | n = 3, a body that is not an ellipsoid: \|I_1K\| = 28.012237 from the definition, 28.012237 from (1.6), 28.022 ± 0.027 from the determinant formula of F1. |
| `check_section7.py`, `check_M_second_variation.py` | D_{N,k}; Lemma 7.1 and Corollary 7.2 for sums of Gaussian functions and four planar sets: no violation; second variation of (M). |
| `check_convexity_needed.py` | the example in F3. |

## 6. Citations

Bibliographic data of all 24 entries with a DOI were compared with Crossref: correct (for the Annals papers Crossref lists only the first page). [LMZ26] was compared with the title page of version 3: correct. Statements and numbering, checked in the sources:

| Source | Result |
|---|---|
| [KPZ11] Theorem 1.3, Section 6, Question 3 (arXiv) | correct; see F3 |
| [Yas24] Theorems 3, 5, the remark after Theorem 3, Question 1 (arXiv) | correct; see F2 |
| [ANRY23] Section 4 (authors' preprint) | correct except k ≤ n/2, see F2 |
| [GKS99] Theorem 1; [SW25] Theorem 1.3, Remark 1.2, (4); [APPS24] Theorem 2.3; [HL25]; [LMZ26] Theorem 15 and the sentence after it | correct |
| [Bus53] (journal version) | correct: convex bodies, n ≥ 3, equality for ellipsoids; its formula (2) is for the product of the volumes of n−1 bodies, see F1 |
| [Kol05] Theorem 4.6, Corollary 3.15 | as quoted in [Yas24]: correct |
| [Bur96] Theorem 1 | as quoted in [HL25, Theorem 4]: correct |
| [LL01] 3.5, 3.8, 4.3, 5.7, 5.10 | correct (table of contents of the second edition) |
| [Gar06] Corollary 9.4.5; [Pet61] for star bodies | correct, as quoted in [ANRY23] and [MSY25] |
| [Lie83], [BLL74], [BS60], [Gri91], [Kol99], [Kol00], [Lut88] | not opened; the statements agree with their quotations in [HL25, (1)], arXiv 1712.00109, [SW25] and [KPZ11]. The number "Theorem 3.1" of [Lie83] was not checked |
| [Bec75], [SW71] Chapter IV, [Ste56], [Rie30] | not opened; standard statements |

**Search for earlier work** (arXiv listings, web, the works citing [KPZ11], [Yas24], [ANRY23], [APPS24] and the paper in F1; the lists for [SW25] and [HL25] could not be retrieved): no earlier proof of (1.3) for k ≥ 2 beyond those named in Section 1.4. Read for overlap and found not to contain it: arXiv 2304.00794 (complex L_p-intersection bodies, exponents ≥ −1 only),
2608.06081, 2611.23812, 2512.13555. Missing: the paper in F1.

## 7. Writing

The paper is clear and self-contained. Author line, PDF metadata and the Acknowledgments subsection are as required; no other forbidden names, no e-mail addresses. All references and citations resolve, every entry of the bibliography is cited, no macro is unused, no repeated words, no overfull lines.

## 8. Optional remarks (not counted, no change needed)

- The body L of revolution with ρ_L² = 1 − 3t² + (7/2)t⁴ in ℝ³ and K = I_1L, ρ_K(θ) = (π/2)(13/16 − (9/8)t² + (21/16)t⁴), could be printed as an explicit counterexample for (n,k) = (3,2).
- In class (iii) of Theorem 4 the computation of Remark 6.2 gives T_kf ≥ 0 for k = 1, 2, 3, so I_kK exists for every K in the class and all k ≤ 3, not only k = 3.
