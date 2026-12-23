Curated by Paata Ivanisvili

# Paper audit 2 — `paper/cauchy-pv-zero-density/` (problem N054)

- Audited file: `main.tex`, md5 `3051fd27282b360789a4cde68758951c` (checked at 15:31 PT and at the end, 16:03 PT). 21 December 2026.
- **Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 2, MINOR 10.**
- I read the whole paper line by line and re-derived every step. **I found no mathematical error. Every numbered statement is correct as printed, and every proof closes.**
- `code_audit2/fixes.diff` contains the fixes for M1 and m1–m10. It applies with `patch -p1` in the paper folder. The result compiles without warnings (three runs, 18 pages).
- `code_audit2/complex_case.diff` contains the fix for M2. It goes on top of `fixes.diff` and also compiles without warnings (19 pages). It is kept apart because it adds a new theorem. That theorem needs the coordinator's decision and the usual hostile audit and blind reconstruction.
- Order of reading: first `main.tex`, then `STATUS.md`, the sheet, `AUDIT.md` and the reports of the target. The other paper audit was not opened.

## 1. Issues

| No. | Class | Place | Issue | Fix |
|---|---|---|---|---|
| M1 | MAJOR | 1.1 | The published question that Theorem 2 answers, and the published conjecture about the positive solutions, are not mentioned | `fixes.diff`, 1 |
| M2 | MAJOR (scope, decision needed) | 10.2 | Statement (B) is left undecided, although it follows from Theorem 1 in one page; then Theorem 1 holds for all complex measures | `complex_case.diff` |
| m1 | MINOR | abstract | "vanishes to second order at infinity": the order can be higher | 2 |
| m2 | MINOR | 1.1 | the Menger curvature c²(μ) is not defined; "finite curvature" is used again in Theorem A | 3 |
| m3 | MINOR | Theorem 5 | the points a_k must be different (used for simple poles and partial fractions) | 4 |
| m4 | MINOR | 1.3 | missing references: Borcea–Bøgvad and Baryshnikov–Shapiro on positive measures whose Cauchy transform is piecewise holomorphic or a square root of a rational function | 5 |
| m5 | MINOR | 1.4 | the sketch applies (1.2) directly for h = 0, Ω = ℂ; this needs compact support of μ | 6 |
| m6 | MINOR | proof of Lemma 3.1, (3.7) | the coarea formula is used for k, which changes sign and need not be summable; only k\|∇W\| is bounded | 7 |
| m7 | MINOR | 10.2 | the case of a continuous Cauchy transform and compact support is a remark of Tolsa–Verdera, p. 480 | 8 |
| m8 | MINOR | 1.3 | for positive measures, (ii) ⇒ C(ν) = 0 is already in Martínez-Finkelshtein–Rakhmanov | 9 |
| m9 | MINOR | references | numbers in the two papers of Jaye and Nazarov are those of the arXiv versions; the paper says so only for [MFR] | 10 |
| m10 | MINOR | 10.3 | on the real line there is an elementary complete description; the section does not say so | 11 |

### M1 (MAJOR). The published questions about exactly these measures are missing
Two passages in papers that the text already cites ask about exactly the objects of this paper.

- [MPV], pp. 290–291: "Results of [8] imply that reflectionless measures cannot have Hausdorff dimension less than one. Examples given in the present paper produce measures of dimension one. [Whether] reflectionless measures in the plane may have dimension greater than one, remains to be seen." **Theorem 2 answers this for positive measures.** I found no other published question that the main theorem answers, and the introduction does not mention this one.
- [MFR], Conjecture 5.13: every positive reflectionless measure with finite energy is A-critical for a polar set A. It is repeated as Problem 5.1 in the published list of open problems of Van Assche (2010). A 5-page unrefereed preprint of 5 December 2026 (A. Koide) gives a counterexample for compact A. I read it: the measure on [a,b] is given by C^μ = q^{1/2} exp(−F_E/2), q(z) = 1/((a−z)(b−z)), F_E(z) = ∫_E dt/(t−z), with a Cantor set E of positive length inside the interval; I checked its main steps (absolute continuity, the atomic measure of the square, the first variation) and see no error. `STATUS.md` says that this was left out on purpose. A reader who meets "a full characterization is not known" has to be told about the only published conjecture on such a characterization, and about its status.

*Old text (occurs once):*
```
This paper contains a partial answer. We show that the positive solutions without atoms live on rectifiable curves, and we describe the complex solutions under additional hypotheses. A full characterization is not known; see Section~\ref{s:remarks}.
```
*New text:*
```
We call a finite complex measure $\nu$ with $C(\nu)=0$ $|\nu|$-almost everywhere a \emph{solution}. Two more precise questions about solutions are in the literature. Melnikov, Poltoratski and Volberg \cite[p.~291]{MPV} deduce from \cite{JP} that the Hausdorff dimension of a nonzero solution without atoms cannot be smaller than one, and they leave open whether it can be larger than one. Mart\'inez-Finkelshtein and Rakhmanov \cite[Conjecture~5.13]{MFR} conjectured that every positive solution without atoms and with finite logarithmic energy is a critical measure with respect to some polar set. An unrefereed preprint \cite{Ko} announces a positive solution with finite energy that is not critical with respect to any compact polar set.

This paper contains a partial answer. We show that the positive solutions without atoms live on rectifiable curves and are absolutely continuous with respect to arc length. In particular their dimension is one, which answers the question in \cite{MPV} for positive measures. We describe the complex solutions under additional hypotheses. A full characterization is not known; see Section~\ref{s:remarks}.
```
It also defines "solution", which the paper uses without a definition. New bibliography item before `\bibitem{Kr}`:
```
\bibitem{Ko}
A.~Koide, \emph{Reflectionless measures and criticality with compact polar sets}, preprint, December 2026.
```
The DOI contains the name of the hosting service, so I left it out.

*Warning.* Do not quote the sentence after Conjecture 5.13 in [MFR] ("a weaker statement follows ...": absolutely continuous on finitely many analytic arcs implies critical with a finite set). It is false as stated: the density of the example above vanishes on a set of positive length inside the interval, and (C^μ)² is not rational. The paper does not use that sentence.

### M2 (MAJOR, scope; decision needed). The complex case is settled by Theorem 1
Proposition 10.1 reduces the complex version of Theorem 1 (h = 0) to statement (B). Then the paper says: "We do not treat (B) for general complex measures here." An expert will ask at once whether (B) is true. It is, and the proof is one page (it is in Section 9 of the current `blind_reconstruction_A.md`). I checked it line by line and found no gap; Section 5 below has the details. Consequences:

- Theorem 1 holds for every finite complex measure;
- every solution, complex or not, is carried by a set of σ-finite length, so the question of [MPV] on the dimension is answered completely, not only for positive measures;
- the phase hypothesis in the last assertion of Theorem 4 is superfluous.

With this result the present Section 10.2 undersells the paper. I recommend to include it (`complex_case.diff`: a theorem with a complete proof in 10.2 and one pointer after Theorem 1), after the usual verification. If it is not included now, the present wording is correct and neutral and can stay. It must not be changed to "open".

### Minor issues: exact replacements (every old text occurs once)
**m1.** `and vanishes to second order at infinity. The main tool` → `and vanishes at least to second order at infinity. The main tool`. (For complex ν of total mass zero the order is higher.)

**m2.** `with finite Menger curvature $c^2(\mu)$ and with $\int\sup_{r>0}` → `with finite Menger curvature $c^2(\mu)=\iiint R(z,w,\zeta)^{-2}\,d\mu(z)\,d\mu(w)\,d\mu(\zeta)$, where $R(z,w,\zeta)$ is the radius of the circle through $z$, $w$ and $\zeta$, and with $\int\sup_{r>0}`.

**m3.** `let $F=\{a_1,\dots,a_n\}$, $n\ge0$, be a finite set, and let` → `let $F=\{a_1,\dots,a_n\}$ be a set of $n\ge0$ different points, and let`.

**m4.** After `which is a modification of \cite[Lemma~4]{BR}; see Remark~\ref{rem:support}.` add `Positive measures whose Cauchy transform is almost everywhere equal to one of finitely many holomorphic functions are studied in \cite{BB}, and the quadratic differentials that carry positive measures of this kind in \cite{BSh}.` New items, before `\bibitem{BR}`: `J.~Borcea and R.~B\o gvad, \emph{Piecewise harmonic subharmonic functions and positive Cauchy transforms}, Pacific J. Math. \textbf{240} (2009), no.~2, 231--265; arXiv:math/0506341.`, and before `\bibitem{Ca}`: `Yu.~Baryshnikov and B.~Shapiro, \emph{Quadratic differentials and signed measures}, J. Anal. Math. \textbf{144} (2021), no.~1, 1--19; arXiv:1611.09494.`

**m5.** `Suppose that $\mu$ charges the set in Theorem~\ref{thm:zero}, with $h=0$ and $\Omega=\C$. Then` → `Suppose that $\mu$ has compact support and charges the set in Theorem~\ref{thm:zero}, with $h=0$ and $\Omega=\C$. Then`; and `For general $h$ and $\Omega$ we localize by gluing` → `In the general case we localize by gluing`.

**m6.** `By the coarea formula \cite[Section~3.4]{EG},` → `By the coarea formula \cite[Section~3.4]{EG}, applied to the positive and to the negative part of $k$,`. (Both integrals are finite because k|∇W| is bounded on D ∩ G. Near degenerate critical points k itself need not be summable.)

**m7.** After `By Rad\'o's theorem $f$ is entire, and $\nu=\pi^{-1}\dbar f=0$.` add `If $\nu$ has compact support, the maximum principle suffices; this was noted in \cite[p.~480]{TV}.`

**m8.** `The uniqueness statement in (d) is due to` → `For positive measures, (ii) implies $C(\nu)=0$ $\nu$-almost everywhere by \cite[Remark~5.11 and Proposition~5.23]{MFR}. The uniqueness statement in (d) is due to`.

**m9.** `arXiv:1409.8556.` → `arXiv:1409.8556 (numbering as in the arXiv version).`; the same for `arXiv:1507.08329.`

**m10.** `Many other solutions on the real line are known \cite[Section~5]{MPV}.` → the description on the line: with H(z) = ∫(t−z)^{-1}dμ(t), a positive μ on ℝ without atoms is a solution if and only if it is absolutely continuous and arg H(x+i0) ∈ {0, π/2, π} for almost every x; this argument determines μ up to a constant factor. Exact text in `fixes.diff`. *Proof.* H(x+i0) = −C(μ)(x) + iπg(x) for a.e. x. Theorem 2 gives absolute continuity. Where g > 0, C(μ) = 0 means arg H = π/2. Where g = 0, H is real and nonzero a.e. Conversely g > 0 forces 0 < arg H < π. The bounded harmonic function arg H is the Poisson integral of its boundary values. Checked numerically with three removed intervals (`check_line.py`).

## 2. What was asked, and does the paper answer it?

| Source | Exact question or statement | Answer in the paper |
|---|---|---|
| Jaye–Nazarov I, end of 1.2 (the sheet; the quotation is verbatim) | "The full characterization of them is still unknown" (finite ν with C(ν) = 0 ν-a.e.) | partial, and the paper says so |
| Tolsa–Verdera, p. 479 (Melnikov, Volberg) | C(μ) exists and vanishes μ-a.e. on the support: is μ = 0? They expected "yes" without point masses | answered negatively in [MPV] (arcsine measure). The paper shows which positive measures are excluded: all with zero linear density a.e., and all purely unrectifiable ones |
| Melnikov–Poltoratski–Volberg, p. 291 | can the dimension be larger than one? | **no for positive measures (Theorem 2)**; no in general with M2. Not mentioned in the paper: M1 |
| the same, p. 290 and p. 306 | full description of the solutions; which comb-like domains correspond to them? | not treated; see m10 for the line |
| Martínez-Finkelshtein–Rakhmanov, Conjecture 5.13 | positive, finite energy ⇒ critical for some polar set | not treated. Theorem 2 gives a first step (rectifiability). Must be mentioned: M1 |
| Tolsa, ICM 2026 survey, after Question 4.10 | refers to [MPV], no question | – |

The abstract, the introduction and the sheet do not claim more than this.

## 3. What is new and what was known

| Statement | Known before | New, as far as I can tell |
|---|---|---|
| Theorem 1 | the part of μ absolutely continuous with respect to area, also for complex μ (Tolsa–Verdera Thm 1; [MPV] Cor. 4.4; Ambrosio–Ponce–Rodiac Thm 1.1); harmonic measures (Wolff) | the singular part of a positive measure |
| Lemma 3.1 | for Green functions: Carleson p. 121, Jones–Wolff (0.1); as a pointwise identity for general u: Alessandrini–Magnanini Thm 1.2 | the lower bound for arbitrary smooth subharmonic W of logarithmic growth |
| Theorem 2 | with positive upper density: Tolsa 2007, Cor. 1.2; with positive lower density: Mattila, Jones–Poltoratski Cor. 1.5 | no density hypothesis |
| Theorem 3 | on analytic arcs: [MFR] Lemma 5.14 | the reduction to rectifiable measures; the rest is a reformulation, as the paper says |
| Theorem 4 | – | new; the last assertion is superseded by M2 |
| Theorem 5 | [MPV] Thm 2.2 and Section 3; [MFR] Lemma 5.5, Remark 5.11, Prop. 5.23; Bergkvist–Rullgård Lemma 4; Borcea–Bøgvad; Baryshnikov–Shapiro | the equivalence for complex measures with local integrability off F; the bound (a) |
| Remark 9.1, Proposition 10.1 | the continuous case: Tolsa–Verdera p. 480, Radó, Král | elementary, new in this form |

Searches: titles of the works that cite Tolsa–Verdera, [MPV], Tolsa 2007, Jaye–Nazarov I and Borcea–Bøgvad; web searches for the vanishing question, for zero linear density, for the logarithmic lower bound, for localized Radó theorems, and for reflectionless and critical measures. I found no earlier statement of Theorem 1 for singular μ. The credits in 1.4 (Carleson; Jones–Wolff; Alessandrini–Magnanini; suppressed kernels) are fair.

## 4. Independent derivation of Theorem 1, by polynomials

**Lemma D.** Let z_1, …, z_n be different points, p = ∏(z − z_j), U = n^{-1} log|p|. Let the closed discs B_j = B(z_j, r_j) be pairwise disjoint and ℓ_j = min_{∂B_j} U. Then n^{-1} Σ_j log|p'(z_j)| ≥ log n + Σ_j ℓ_j − min_j ℓ_j.

*Proof.* Let c_1, …, c_{n−1} be the zeros of p'. From p' = n∏(z − c_k) we get ∏_j p'(z_j) = ± n^n ∏_k p(c_k), that is, n^{-1} Σ log|p'(z_j)| = log n + Σ_k U(c_k). For t different from all U(c_k) let N(t) be the number of components of {U < t}. Every component is simply connected (maximum principle), and p maps it properly onto a disc. If it contains d zeros of p, it contains d − 1 critical points (Riemann–Hurwitz). So #{k : U(c_k) ≥ t} = N(t) − 1. If ℓ_j > t, the component of z_j lies inside B_j and contains no other zero. If moreover ℓ_i ≤ t for some i, the component of z_i is a further one. So N(t) − 1 ≥ #{j : ℓ_j > t} for t ≥ min ℓ_j, and N(t) = n for t < min ℓ_j. Integrating in t gives Σ_k U(c_k) ≥ Σ_j ℓ_j − min_j ℓ_j. ∎

**Consequence.** Let F_j = n^{-1} Σ_{i≠j} (z_j − z_i)^{-1} and 2r_j ≤ min_{i≠j}|z_j − z_i|. Since log|1+u| ≥ Re u − |u|² for |u| ≤ ½, we have nℓ_j ≥ log|p'(z_j)| + log r_j − E_j with E_j = n r_j|F_j| + r_j² Σ_{i≠j}|z_j − z_i|^{-2}. The terms log|p'(z_j)| cancel in Lemma D, and

(∗) n^{-1} Σ_j log(1/(n r_j)) ≥ −n^{-1} Σ_j E_j − min_j ℓ_j.

**Reduction.** Normalize so that h is holomorphic near B(0,4) and the bad set has positive measure in B(0,1). Let h_1 = h − C(μ restricted to |w| > 2) = Σ α_k z^k in |z| < 2. The measure η = (2π)^{-1}(a_0 + 2 Re Σ α_k ζ^{k+1}) dθ on |ζ| = 3/2 is positive for large a_0, and Cη = −h_1 inside. Replace μ by μ|_{B(0,2)} + η. So we may assume h = 0, supp μ ⊂ B(0,2), and total mass 1. By Egorov there is a compact K ⊂ B(0,1) with μ(K) > 0 on which C_tμ and μ(B(·,t))/t tend to 0 uniformly.

**Smearing.** As in Section 4 of the paper (I re-derived Lemma 4.1 with all constants): λ = μ_δ dA is smooth, f = Cλ satisfies |f| ≤ M with M independent of δ, q = sup{|f(z)| : dist(z,K) ≤ 2δ} → 0 as δ → 0, and λ({dist(·,K) ≤ δ}) ≥ μ(K).

**Discretization.** Fix δ. In the squares Q of side n^{-1/4} put ⌊nλ(Q)⌋ points with mutual distances ≥ c n^{-1/2}, and put the remaining O(n^{1/2}) points on |z| = 10. Then F_j → f(z_j) uniformly as n → ∞, Σ_{i≠j}|z_j − z_i|^{-2} ≤ C_δ n log n, and at least nμ(K)/2 of the points lie in {dist(·,K) ≤ 2δ}. Take r_j = 1/(n max(|F_j|, q)). For large n the discs are disjoint and E_j ≤ 1 + C_δ (log n)/(nq²) ≤ 2. So (∗) gives n^{-1} Σ_j log max(|F_j|, q) ≥ −2 − log 22. The left side is at most ½μ(K) log(2q) + log⁺(M+1), which tends to −∞ as δ → 0. Contradiction. ∎

**Comparison.** The route uses the discriminant of p and Riemann–Hurwitz instead of Sard, the coarea formula and Hopf's theorem, and a positive measure on a circle instead of the gluing. In the limit n → ∞, q → 0, (∗) becomes ∫log|f| dλ ≥ m log m − m − min U, m = λ(ℂ). This is exactly (3.9), with the same constant (the choice n r_j|F_j| = 1 is optimal). The common core is N(t) ≥ 1; positivity enters there and in the upper bound, as Remark 5.1 says. The proof in the paper is shorter and gives the identity of Remark 3.2.

## 5. Check of the complex case (M2)
Let f = Cν be continuous, E ⊂ {f = 0} compact.

1. If |g| ≤ 1 and ∂̄(gf) = πσ with σ ≥ 0, then σ(B(e,r)) = o(r) for e ∈ E (test with a cut-off). By (2.8) C(σ)(e) equals a holomorphic function H(e) on E, because |gf| ≤ |f| is small near E. Theorem 1 with general h gives σ(E) = 0. Here general h is really needed.
2. Duality: inf ∫|f||∂̄ψ| dA = 0 over complex ψ ∈ C_c^∞(D) with Re ψ ≥ 0, and Re ψ ≥ 1 on E. Otherwise Hahn–Banach gives g with Re T(ψ) ≥ α > 0, T = ∂̄(gf). The test functions ±iη and η ≥ 0 show that T is a positive measure, and T(E) ≥ α contradicts step 1. It is essential that ψ may be complex.
3. χ_j = ϑ_j∘ψ_j with ϑ_j(w) = jw/(1+jw) is bounded by 1, tends to 1_E everywhere, and ∫|f||∂̄χ_j| dA → 0. The chain rule needs ϑ_j holomorphic near Re w ≥ 0, which holds.
4. π∫φχ_j dν = −∫fφ∂̄χ_j − ∫fχ_j∂̄φ → 0, so ν|_E = 0.
5. (B) ⇒ (A) by Proposition 10.1. For general h add the complex measure (2πi)^{-1}h dζ on a circle.

All steps are correct. The dimension statement follows from the density theorem ([Ma2], Theorem 6.9). The structure (Theorem 2) for general complex solutions is not proved by this. A systematic novelty search for the localized Radó theorem is still needed; my quick search found only the classical variants.

## 6. Numerical checks (evidence only; the paper has no computer-assisted step)

| File | Content | Result |
|---|---|---|
| `check_critical.py` | positive measure on the trajectories for three poles without symmetry, R = (z−v)/Q (v solved numerically) | mass 1; \|(Cμ)²−R\| ≤ 2·10⁻⁷ off the support; \|C_εμ(x)\| decreases linearly in ε at points of all three arcs (at most 1.2·10⁻³ at ε = 10⁻⁴) |
| the same | four poles, R = (z−v)²/Q, two arcs of masses 0.45 and 0.55 | the half arcs meet to 10⁻¹⁰; U has different constants −0.3253 and −0.5014 on the two arcs, and still C_εμ → 0 (critical, not equilibrium) |
| the same | the complex solution of Remark 9.2 with a rectangle | (Cν)² = 1/(z²−1) to 10⁻¹⁵; C_εν → 0 on [−1,1] and on the rectangle |
| `check_entropy.py` | Lemma D for 6 point sets, n ≤ 200; (3.9) and the identity of Remark 3.2 for 1–4 discs | the lemma holds in all cases; the identity agrees to 3·10⁻⁶; the lower bound holds, with equality for one disc |
| `check_line.py` | the description in m10 with three removed intervals | mass 1; C_εμ → 0 on all four bands |

The outputs are in `*.out.txt`.

## 7. Statement by statement

| Item | Verdict | Remarks |
|---|---|---|
| (2.1)–(2.9), Lemma 2.1 | correct | the mean over discs in (2.8) and the sign re-derived |
| Lemma 3.1 | correct | (3.5), signs in Step 1, κ → 0 (monotone on the left, dominated on the right), boundary term (3.4), connected complement, rotation number, cancellation of log R; wording m6 |
| Remark 3.2, Corollary 3.3 | correct | the identity also follows from Alessandrini–Magnanini (1.6), re-derived with all boundary terms |
| (4.1), Lemmas 4.1, 4.2, (4.5) | correct | c_1 = max(4, 8c_0/3) and c_2 = 4c_1 are right; the case δ = 0 is fine |
| Section 5 | correct | scaling of h, (α), (β), dV = Re(g_δ dz), gluing (convexity of χ), a, M_0, M_1 independent of δ, (5.3) against (5.4) |
| Theorem A, Lemma 6.1, Theorem 2, Corollary 1.1 | correct | Tolsa's theorem is quoted with its exact hypotheses; zero density of μ (not only of σ_i) by differentiation |
| Lemma 7.1, Theorem 3 | correct | T_M, the sign of n̄, both directions |
| Theorem 4 | correct | the kernel (h(z)−h(w))/(z−w) is bounded on the disc |
| Theorem 5 | correct (m3) | (9.4) at fixed ζ; at most simple poles because ν({a}) = 0; degree count; maximal function bound; De Giorgi blow-up; no atoms for given s; uniqueness by the energy argument |
| Remarks 9.1, 9.2 | correct | ⟨i∇q,∇σ⟩ = 0 and ⟨∇q,∇σ⟩ ≥ 0 re-derived |
| 10.1, Proposition 10.1 | correct | all values at points of K are treated |

## 8. Citations
- *Opened and compared with the text:* Jaye–Nazarov I, II (arXiv); Tolsa–Verdera; Melnikov–Poltoratski–Volberg (published version); Martínez-Finkelshtein–Rakhmanov (arXiv); Tolsa 2007 (author's version); Jones–Poltoratski; Carleson; Alessandrini–Magnanini; Cufí–Tolsa–Verdera; Ambrosio–Ponce–Rodiac; Rodiac 2016, 2019; Bergkvist–Rullgård; the ICM 2026 survey; the preprint of Koide. Of Borcea–Bøgvad and Baryshnikov–Shapiro (new references) I read the introductions. All quoted statements are there with the hypotheses used.
- *Bibliographic data:* 20 of the 29 entries checked in a library database (journal, volume, pages), no error; for Léger the database has only the first page. Alessandrini–Magnanini, Hopf, Tolsa–Verdera, Jones–Poltoratski and Cufí–Tolsa–Verdera compared with their title pages, no error. The four books were not checked.
- *Not accessible to me:* Jones–Wolff, Wolff, Mattila (paper and book), Léger's journal version, Tolsa 2000, Volberg, Stahl, Gonchar–Rakhmanov, Král, Gardiner–Sjödin, Radó, Ambrosio–Fusco–Pallara, Evans–Gariepy. Their statements agree with the quotations in the papers listed above and with standard knowledge.

## 9. Writing and house rules
Author line, PDF metadata and the Acknowledgments sentence are as prescribed; there is no other mention of tools or companies, and no e-mail address. No overfull or underfull boxes, no undefined references. All 29 references are cited. The text is clear and neutral. The only undefined terms were "solution" (fixed in M1) and the curvature (m2). `STATUS.md` has to be updated after the fixes (Ko, BB and BSh are new entries; Conjecture 5.13 is now mentioned).
