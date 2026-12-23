Curated by Paata Ivanisvili

# Paper audit 1 of `paper/gef-zeros-weakly-correlated-lattice/main.tex`

Monday 21 December 2026. Started 17:42 PT; final version 18:03 PT.

**Audited text.** md5 at the start (17:42 PT): `9cc2e6c339c567c51acb6da8c30b0b6f` (744 lines). md5 at the end (18:03 PT): `9cc2e6c339c567c51acb6da8c30b0b6f`. The file did not change during the audit; the latest announced freeze time was 17:56 PT, so this is the frozen version and there are no changed lines to report. All replacements below refer to this version.
The other auditor's files were not opened.

## 1. Verdict: ACCEPT WITH FIXES

**0 FATAL, 0 MAJOR, 8 MINOR.** Theorems 1 and 2 and Corollary 3 are correct as printed, with complete proofs. I found no gap in any numbered statement. The fixes concern the wording of the abstract and of
Section 1 (two places say slightly more than Theorem 2), and credit and citations. M1-M6 should be made before publication; none of them touches a proof.

The paper claims nothing beyond the sheets N073 and N063 (i), (ii), except in Section 1.5 (3) (see M7), and nothing that only one of the two earlier checks proved.

## 2. The numbered statements

| statement | verdict | what I re-derived |
|---|---|---|
| Theorem 1(a), (b) | correct | flow, blocks, exchange, 13/0.98 < 14, tail from (5.3) |
| Theorem 1(c) | correct | Lemmas 8.1, 8.2, 9.1, 9.2; radius 2r replaced by r at the end |
| Theorem 2(i) | correct, also for infinite B | disjoint label discs D(lambda,d/3), D(mu,d_mu/2); the sum over B; second moments |
| Theorem 2(ii) | correct for all finite A, B | Section 10 in full, uniformly for k <= e^{r/10} |
| Corollary 3 | correct | T = lambda + xi on Q_lambda; the short proof of the lower bound for the hole probability |
| Lemma 2.1 | correct | exponent of K(z+w0,w+w0)/sigma(z+w0); eta(w0) = conj(w0) from Legendre's relation; checked to 39 digits |
| Lemma 3.1 | correct | integrality, antisymmetry, divergence; checked on a window (Section 6) |
| Lemmas 4.1, 4.2 | correct | see 3.2 |
| Lemma 5.1 | correct | see 3.3 |
| Lemmas 8.1, 8.2 | correct | see 3.4, 3.5 |
| Lemmas 9.1, 9.2 | correct | (G0)-(G4) with the probabilities; e^{-r/2-r^2/10} against e^{-r^2/8}; distance to C\Y at least r-5.3 |

## 3. The points that needed special care

**3.1 Integer flow and invariance.** The phase s = sigma/|sigma| in the kernel makes M = F/sigma itself (not only |F|_*) equivariant under Lambda. The increment of arg M/(2 pi) along [v_1,v_2] is h(v_2)-h(v_1) mod 1, so g is
an integer; the h-terms telescope around a square; the winding number is n(lambda)-1 because sigma has one simple zero in Q_lambda. All later rules (half-open squares, lexicographic order, order by Re(e^{-i beta}a) inside a
square, labels tau) commute with Lambda. So Psi exists as claimed.

**3.2 One scale without a logarithm (Lemma 4.2).** (E_1) p = ceil(L^2) gives exp(2L^2 log(2L^2) - 2 eta L^4). (E_2) |F| <= e^{-eta L^2/2} on D(0,eta L) forces at least (eta L)^2 coefficients below e^{-eta L^2/2}, so e^{-eta^3 L^4};
here the radius eta L (not 1) is what removes the logarithm, and the remark after the lemma is right. Jensen: 0.2+59.12 <= 60. Integral of |U| over D(0,3L) <= C eta L^4 (discs of radius 2 eta L, count C eta^{-2}). Gradient: U - U*rho = k*nu is
an identity of distributions since k has compact support; both terms are C sqrt(eta) L^3. The later step from the disc to a contour is an average over the radius (6.2), so no contour is fixed in advance.

**3.3 Random scale, product bound (Section 5).** The supremum is attained by Borel-Cantelli; (5.3) by the union over |mu-lambda| < 200L. Lemma 5.1: the permanent bound is applied to the matrix with the row i repeated p_i = L_i^2 times, no independence
of the events B_i is used; 487^2/4 > 59000; Cauchy-Schwarz over the 2^N subsets; A_i depend on V on disjoint discs. The constant kappa_0 enters only through C_2, which does not depend on it: no circularity.

**3.4 Greedy choice (Sections 6, 8.1).** Lemma 8.1 uses only R and tau, so its use in Section 6 is legitimate. The recursion is finite because of finite degrees and the absence of infinite decreasing chains. Boundary edges of B(p) are boundary edges of
some A(p') or a(p') with p' near p; 3136 = 56^2; |B(p)| >= R^2/256. Case A: 1/(n_1+1)! against (C sqrt(n_1))^{n_1}. Case B: 200+1000+1000+2 = 2202; a pair is not used twice, because of the choice of i^*; T^3 beats log T.

**3.5 Quasi-locality (Lemma 8.2).** The new symmetric form (two configurations with the same data) is correct: Step 1, 0.04-1.5 rho < 0; Step 2, chains stay in D(0,r/5), their neighbours in D(0,r/4), for both configurations; Step 3, 4.1 rho, 8.2 rho+2, 12.3 rho+4 < 30 rho.
Gamma_r is a map on a countable set, so measurability is trivial, and Phi is defined for every entire P without zeros on the grid near lambda. This is needed in Section 10, where Phi is applied to F+q outside the construction.

**3.6 Total variation (Section 10).** Good event: union bounds; (g4) by independence of theta and F. (10.2)-(10.5) and the diagonal dominance k e^{-r^2/110} <= 1/2 are uniform in k <= e^{r/10}. Claim 1: a_j is a zero of F+q in the disc in which F+q has only one zero, and it has the right rank
by Lemma 9.1; the rounded coefficients do not move, as |c_n(q;mu)| <= ||q||. Claim 2: for fixed frozen data the shift acts in a fixed k-dimensional space; T extends holomorphically to a ball of radius eps, 1/5-1/90 > 1/6; injectivity, Jacobian, the density ratio (the pairing is
bounded by the growth of F and not by |x|), and disjointness of the images, because S(V) determines the rounded coefficients, G, the a_j and hence the omega_j. Measurability of the images: injective Borel maps. The convention (2.8) makes F[V+phi] = F[V]+q valid for a shift that depends on V.
*Infinite sets:* only Theorem 2(i) allows one infinite set; psi is measurable for the product sigma-field and the exceptional set is a countable union. Theorem 2(ii) is stated for finite sets only. Correct.

## 4. Literature (sources opened: the arXiv versions of all works except Ramer's, and the published version of Timar's paper)

- All quotations agree with the sources: Nazarov-Sodin 2010, Sections 1.4.2 and 2.1 (Theorem 2.1 and the two sentences after it); Sodin-Tsirelson II, Main Theorem and p. 3; Question 12.1 in the gradient flow paper; Elboim-Spinka-Yakir, Section 4.2.
- Correct: gradient flow paper, v3, Theorems 1.5, 1.7 and Section 12.1; Sodin-Tsirelson III, Theorem 1; Nishry, Theorem 1; Elboim-Spinka-Yakir, Theorem 1.1; Bowen-Kun-Sabok v2, Theorem 1.1; Timar, Theorems 1 and 4 (numbering of the published version; Theorem 1 is for d >= 3, see M5); JLM law, Theorem 1.
- Bibliographic data (volume, number, year, pages) of all ten published references compared with the publishers' DOI metadata: correct.
- The removed manuscript is cited neutrally ("record removed"), without a reason, and nothing relies on it. Title, author and date agree with the registered metadata, but the DOI in the list is not the registered one (M4), and its claim for the Ginibre process is not mentioned (M3; sheet N063 has it).
- I searched for constructions with a statement on correlations (seven arXiv queries): none. Two preprints on perturbed lattices with mixing perturbations (arXiv:2503.12179, 2610.24650) take the mixing as a hypothesis; the paper may cite them, but this is not necessary. The claim of novelty in Section 1.3 is worded with care and is the one of the sheet.

## 5. Issues, with exact replacements (all MINOR; `code_audit1/fixes.diff`)

**M1. MINOR — abstract (line 61).** Theorem 2(i) needs a finite set A (the bound contains |A|). For two infinite sets nothing is proved, and the next sentence of the abstract ('For finite sets the same holds ...') suggests that the first one is meant for all sets. This is the only place where the abstract says more than the theorems.

Old:
```
It follows that the covariances of bounded Lipschitz functions of the restrictions of $\xi$ to two sets decay exponentially in the distance between the sets.
```
New:
```
It follows that the covariances of bounded Lipschitz functions of the restrictions of $\xi$ to two sets, one of them finite, decay exponentially in the distance between the sets.
```

**M2. MINOR — Section 1.2, after Theorem 2 (line 123).** The mixing coefficients in total variation are bounded only for finite sets (Theorem 2(ii); Section 1.5 (2) says so).

Old:
```
and exponential decay of the mixing coefficients in total variation. Both come from
```
New:
```
and, for finite sets, exponential decay of the mixing coefficients in total variation. Both come from
```

**M3. MINOR — Section 1.3, credit (line 136).** The removed manuscript also claimed the matching for the Ginibre process (registered metadata; sheet N063 says it). Section 1.5 (6) speaks about this question, so the reader should be told. The wording stays neutral, without a reason.

Old:
```
with the tail $e^{-cR^4}$, without a statement on correlations, was also claimed in an unrefereed manuscript of December 2026 \cite{He26}, which was removed from its repository; our proof is independent of it.
```
New:
```
with the tail $e^{-cR^4}$, without a statement on correlations, was also claimed, together with its analogue for the Ginibre process, in an unrefereed manuscript of December 2026 \cite{He26}, which was removed from its repository; our proof is independent of it.
```

**M4. MINOR — bibliography (line 716).** The registered DOI is 10.5281/zenodo.25225186 (author, title and date as in the list); for ...25225187 the DOI registry has no metadata record (404). The literature re-check and the constructor's report also quote ...186.

Old:
```
DOI 10.5281/zenodo.25225187 (record removed)
```
New:
```
DOI 10.5281/zenodo.25225186 (record removed)
```

**M5. MINOR — Section 1.3, soft version (line 138).** Theorem 1 of Timar is for dimension d >= 3, and his Theorem 4 (published version) also assumes that a bounded set meets only finitely many cells.

Old:
```
for Poisson processes and for more general stationary processes that have equivariant allocations with bounded cells.
```
New:
```
for Poisson processes in dimension at least $3$ and for general stationary processes that have locally finite equivariant allocations with bounded cells.
```

**M6. MINOR — Section 1.3, ingredients (credit) (line 142).** 'An adaptive partition with local fluxes' does not describe the cited paper: it counts the displacements that cross a dyadic box and asks that they are at most as many as the lattice points of the box; its scale is smoothed by a supremum of the same form as (5.1), and so is the scale in (4.1) of Sodin-Tsirelson II. This is close to Sections 5 and 6 and deserves a precise credit. The increments of arg F along arcs, with the argument principle, are the main tool of the paper on the JLM law.

Old:
```
Adaptive scales are used in \cite{ST06}, and an adaptive partition with local fluxes in \cite{ESY26}. The increments of $\arg F$ along curves are studied in \cite{BS17}.
```
New:
```
Lipschitz continuous random scales, defined by a supremum as in \eqref{eq:R}, are used in \cite{ST06,ESY26}; in \cite{ESY26} there is also a partition into blocks of this size such that the number of displacements that cross a block is at most the number of its lattice points. The increments of $\arg F$ along curves are used in \cite{NSV08} and studied in \cite{BS17}.
```

**M7. MINOR — Section 1.5 (3), (4) (line 152).** (3) As printed, the text says that no transportation with a rate of decorrelation is known that is a function of the zeros alone. The gradient flow transportation is a function of the zeros alone (they determine F up to a constant factor), and whether its correlations decay with a rate is a question on the stability of its basins, which the paper does not discuss; the sheet makes the statement only for matchings. (4) 'are not Gaussian, as in the words quoted' can be read as if the quotation said that they are not Gaussian.

Old:
```
and has the tails of Theorem~\ref{thm:main}(b), or one whose correlations decay with a rate. (4) The perturbations $\xi_\lambda$ are not Gaussian, as in the words quoted from \cite[Section~1.4.2]{NS10}. Independent
```
New:
```
and has the tails of Theorem~\ref{thm:main}(b), or a matching that is a function of $\cZ$ alone and whose correlations decay with a rate. (4) The words quoted from \cite[Section~1.4.2]{NS10} speak of \emph{Gaussian} perturbations; the $\xi_\lambda$ constructed here are not Gaussian. Independent
```

**M8. MINOR — Section 1.5 (5), (6) (line 152).** Two sets in a disc of radius r can have distance up to 2r (the conclusion does not change). The status of the Ginibre question is a statement on the literature.

Old:
```
its error terms $e^{-cd}$, with $d\le r$, are larger than the probabilities in this law. (6) The question about matchings with tails $e^{-cR^4}$ for the Ginibre process is open;
```
New:
```
its error terms $e^{-cd}$, with $d\le2r$, are larger than the probabilities in this law. (6) The question about matchings with tails $e^{-cR^4}$ for the Ginibre process is open, as far as we know;
```

Remarks without a replacement: (a) in step (3) of the proof of Lemma 4.2 the letters rho and varrho stand side by side for a density and a radius; (b) the environment `remark` is defined and not used; (c) kappa is a constant in Sections 4-6 and a lattice vector in Section 8.

## 6. Checks run (`code_audit1/`; evidence only, the paper relies on no computation)

- `check_constants.py`: 18 checks, all passed: the explicit constants in (4), (5), (6), (7), (8), (9), (10), (11); (2.5) and Lemma 2.1 for 20 random shifts, relative error below 2e-39.
- `check_flow.py`: Lemma 3.1 on 11 x 11 squares, zeros found by Newton's method (independent of the argument principle): g integer to 5e-16, antisymmetry to 5e-16, no violation of (3.2) in 121 squares.
- The text with all eight replacements compiles in three runs without errors, warnings, overfull or underfull boxes (16 pages); `fixes.diff` was applied with `patch -p1` to a copy.

## 7. Writing and house rules

Clear, short, self-contained; every symbol is defined before use, up to the forward reference to Lemma 8.1, which is announced and harmless. Author line, metadata and the single unnumbered Acknowledgments subsection with the prescribed sentence are in order; no other names of tools or companies, no e-mail addresses.

## 8. Not checked

The journal versions of the cited papers (except Timar's) and Ramer's paper, beyond the bibliographic data; the application of the theorem of Bowen, Kun and Sabok in Section 1.3, which the paper states with "should".
