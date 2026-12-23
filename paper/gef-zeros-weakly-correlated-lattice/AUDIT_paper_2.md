Curated by Paata Ivanisvili

# Paper audit 2 — paper/gef-zeros-weakly-correlated-lattice

Monday 21 December 2026, started 17:42 PT. Audited `main.tex`: md5 9cc2e6c339c567c51acb6da8c30b0b6f (744 lines, version of 17:36 PT), read completely.
The freeze was announced for 17:56 PT at the latest. At 18:05 PT the file on disk is still the version of 17:36 PT (`diff` empty), so there are no changed lines, and all replacements refer to this version. Report finished 18:05 PT.
`main.pdf`: md5 dd754a908f9ca70a8d4ef3f320463b9a, 16 pages; its text is identical to my own build of `main.tex`, and the log has no warnings.

**Overall verdict: ACCEPT WITH FIXES. 0 FATAL, 0 MAJOR, 13 MINOR.** All theorems are correct as printed, and every proof is complete. No fix changes a statement, a constant or a step of a proof.
Five of the fixes (m3, m4, m5, m6, m13) correct credits and must be made before the paper is released: the papers cited for the comparison of F with σ do not contain it; the increments of arg F, the main tool of [NSV08], are credited only to [BS17]; and the claim of the cited manuscript [He26] about the Ginibre process is not mentioned.
All replacements are in `code_audit2/fixes.diff` (`patch -p1` inside the paper folder). The patched file compiles without warnings and without overfull or underfull lines (17 pages; before: 16).

## 1. Verdict for every numbered statement

| Statement | Verdict | What was re-derived |
|---|---|---|
| Theorem 1 (a), (b), (c) | CORRECT | Sections 7–9; (b) for all R ≥ 0; (c) for all r ≥ 1, with 2r in place of r |
| Theorem 2 (i) | CORRECT | B may be infinite: the discs D(λ,d/3), D(μ,d_μ/2) are disjoint since d_μ > d_μ/2+d/3; Σ_{μ∈B}e^{−cd_μ/2} ≤ Σ_{λ∈A}Σ_{\|μ−λ\|≥d}; second moments by truncation at r |
| Theorem 2 (ii) | CORRECT | Section 10, see Section 2 below; only for finite A and B, as printed |
| Corollary 3 | CORRECT | (i) from Q_λ ↦ λ+ξ_λ; (iii) from the hole event; the short proof of the lower bound for the hole probability is complete (Cauchy–Schwarz gives e^{R²}, N ≥ 16eR² gives the factor 2^{−n}) |
| (2.1)–(2.4) | CORRECT | T_wT_{w'} = e^{−i Im(w w̄')}T_{w+w'}; mean value over D(0,p^{−1/2}); Stirling with p = ⌊t²⌋ gives Ct³e^{−t²} |
| (2.5) | CORRECT | from Legendre's relation and iΛ = Λ; also numerically to 2·10^{−39} |
| (2.6), (2.7), Lemma 2.1 | CORRECT | the exponent reduces to z w̄ − \|w\|²/2; numerically to 4·10^{−40}; without the phase s the identity is false (relative error 2) |
| Section 2.4, (2.8) | CORRECT | the space of all V is linear, has full measure and contains L²(ℂ), so F_Y[V+φ] = F_Y[V]+F_Y[φ] for shifts φ that depend on V |
| (3.1), Lemma 3.1, (3.2) | CORRECT | integrality, telescoping of h, one pole in Q_λ; checked by a program on 243 squares: no violation |
| Lemma 4.1 | CORRECT | mean value for G' on D(ζ,3) ⊂ D(0,5); ∫\|ζ−a\|^{−1} ≤ 10π |
| Lemma 4.2 | CORRECT | (E_1): p = ⌈L²⌉ ≤ 2L², CL⁴exp(2L²log(2L²)−2ηL⁴); (E_2): at least (ηL)² coefficients, each with probability e^{−ηL²}, so e^{−η³L⁴}, also if ηL < 1; Jensen 0.2+8e² ≤ 60; L¹ bounds with 8π and 16π; C√η L³ for ϱ = √η L |
| (5.1)–(5.4) | CORRECT | Lipschitz constant 1/100; union bound over μ, L with \|λ−μ\| < 200L, L > t/4; the supremum is attained |
| Lemma 5.1 | CORRECT | see Section 2 below |
| (6.1)–(6.5) | CORRECT | 100/199 ≤ 1; √π·64 ≤ 114; 8·114 = 912; 2/0.98 ≤ 2.1 |
| (6.6), (6.7) | CORRECT | 56² = 3136, p itself is counted; C_2 does not depend on κ_0, so the choice of κ_0 is not circular |
| (7.1), (7.2) | CORRECT | the export is at most n(B(p)); every p holds \|B(p)\| zeros after the exchange; 12𝓡+3.1 ≤ 13𝓡, 13/0.98 ≤ 14 |
| Lemma 8.1 | CORRECT | see Section 2 below |
| Lemma 8.2, (8.1) | CORRECT | see Section 2 below |
| Lemma 9.1 | CORRECT | (G0)–(G4) and (α)–(γ); exponents r/2, r, r, and 1/8 > 1/10 |
| Lemma 9.2 | CORRECT | distance r−6; e^{r²/2−(r−6)²} ≤ Ce^{−r²/4} |
| (10.1)–(10.8), Claims 1 and 2 | CORRECT | see Section 2 below |

## 2. The points named in the task

**Jensen, Cauchy, covering.** The covering has Cη^{−2} discs of radius ηL, a number that does not depend on L; so no logarithm enters. The exponent 4 is (size ηL² of −log|F|) times (number (ηL)² of coefficients). The remark after Lemma 4.2 (discs of radius 1 would give e^{−cL⁴/log L}) is right.

**Union bounds over scales and infinite sets.** (5.3): the sum over μ has ≤ C(200L)² terms for each dyadic L and is absorbed. (g3) is a sum over all of ℤ², with e^{−r²(1+|x−λ_j|)²/8}. Theorem 2(i) for infinite B: the exceptional probabilities of the points of B are summed with their own radii d_μ/2; this converges and gives |A|, not |B|.

**Independence.** I looked for places where independence is used without being available and found none.
- Lemma 5.1: only the 𝔄_i are independent (F_{Y_i}, disjoint discs Y_i). For the 𝔅_i the proof uses Wick's formula and the bound of a permanent by the product of the row sums: 487²/4 > 59000, the exponents p_i = L_i² are integers, and the row sums are ≤ Ce^{−59000L_i²}. The two families are separated by Cauchy–Schwarz.
- Lemma 8.1, Case A: the events {|λ_{i+1}−λ_i| ≤ 𝓡(λ_i)} are not independent; the geometric mean is used. This costs √n_1 for each step and is beaten by 1/(n_1+1)!. The order of the labels τ is independent of 𝓡.
- Case B: rep(i), rep(j) are different pairs of 𝓔 for different big moves (since λ_{j+1} with j+1 > i* would lie in the same disc), so Lemma 5.1 applies; L_i > T/2 ≥ L_*. The constants c, c_2, C do not depend on T.
- (G4) uses that β is independent of F, (g4) that θ is. Both hold.
- (ξ'_j)_{λ_j∈A} and (ξ'_j)_{λ_j∈B} use V, τ, β on disjoint sets of squares, since 4r < d.

**Sets of measure zero.** The only dangerous place is the shift 𝖲, whose direction depends on V: a null set for one fixed shift is not enough there. The convention (2.8) holds for all shifts in L²(ℂ) at the same time, the frozen data α run through a countable set, and for fixed α the estimate is an integral over x ∈ ℂ^k for almost every V^⊥. So null sets do no harm. The same applies to the identity for ∫\overline{𝔧ℓ_j}dV in (E).

**Measurability of the greedy rule.** Correct, but the text should say why the recursion is finite (fix m8).

**Locality (Lemma 8.2; new against the source report).** Two configurations in 𝒦_r(0) with the same data have the same 𝓡 on D(0,r/4): a pair (μ',L) that matters cannot have |μ'| > r/2, since the point μ'' gives 32 < ρ+0.04−2.5ρ < 0. Then 𝓝 agrees on D(0,r/10), as chains stay in D(0,r/5) and their neighbours in D(0,0.201r); the owners agree on D(0,30ρ); the needed blocks lie in D(0,12.3ρ+3.6).
So the pair (square, rank) is a function of the data. The data are countable, so Γ_r is measurable. I agree that no truncated algorithm is needed.

**Total variation (Section 10).** δ ≪ ε ≪ ϖ, ε/ϖ = e^{−r²/900}. The matrix (A_ij) is within ke^{−r²/110} ≤ ½ of the identity in the norm of ℓ^∞, and k ≤ e^{r/10}; so ‖q‖ ≤ e^{−r²/5}. T̃ is holomorphic on the ball of radius ε around x⁰, |T̃| ≤ e^{−r²/5}, 1/5−1/90 > 1/6; T̃ = T on 𝔹∩O because two zeros of F_j^x in the relevant squares have distance
≥ e^{−r}−2δ > 4ϖ. x+T(x) is injective on O. The images 𝖲(𝒢_α) are disjoint, because 𝖲(V) determines x̂, G, a_j and ω_j. The one-sided inequality of Claim 2 is enough for the total variation distance. The bound contains |A|+|B|, so it is empty for infinite sets; the paper says so in Section 1.5(2), but not in Section 1.2 (fix m2).

## 3. Issues and replacements

Every old text occurs exactly once in `main.tex` (checked by `code_audit2/make_fixes.py`).

**m1 (MINOR; abstract).** Theorem 2(i) needs one finite set; the abstract says "two sets".
- Old: `restrictions of $\xi$ to two sets decay exponentially in the distance between the sets.`
- New: `restrictions of $\xi$ to two sets, one of them finite, decay exponentially in the distance between the sets.`

**m2 (MINOR; Section 1.2, after Theorem 2).** "Mixing coefficients in total variation" without a restriction means infinite sets for most readers.
- Old: `and exponential decay of the mixing coefficients in total variation. Both come`
- New: `and, for finite sets, exponential decay of the mixing coefficients in total variation. Both come`

**m3 (MINOR, credit; Section 1.3, "Ingredients").** The text says that σ as the deterministic counterpart of F is taken from [ST05, ST06, NSV07, NSV08]. None of these four papers mentions the Weierstrass function (I searched the full texts). The remark is in M. Sodin's survey, end of Section 2: "The function f(z) can be viewed as a Gaussian counterpart of the Weierstrass σ-function […] while the function |σ(z)|e^{−|z|²/2} has periods √π and i√π".
- Old: `The function $\sigma$ as the deterministic counterpart of $F$, the independence of $F$ on distant discs up to small errors, and the estimates`
- New: `The function $\sigma$ appears as the deterministic counterpart of $F$ in \cite[Section~2]{So05}. The independence of $F$ on distant discs up to small errors, and the estimates`
- New entry before `\bibitem{ST05}`: `\bibitem{So05} M.~Sodin, \emph{Zeroes of Gaussian analytic functions}, European Congress of Mathematics (Stockholm, 2004), Eur. Math. Soc., Z\"urich, 2005, 445--458; arXiv:math/0410343.` (registry: DOI 10.4171/009-1/27, pp. 445–458)
- The sheets N073 and N063 contain the same sentence and should be corrected too.

**m4 (MINOR, credit; same paragraph).** [ESY26] has no fluxes. It uses dyadic boxes D with |C(D)| ≤ |D∩ℤ^d|, where C(D) is the set of the points u whose segment [u,Π_u] meets D although Π_u ∉ D.
- Old: `and an adaptive partition with local fluxes in \cite{ESY26}.`
- New: `and in \cite{ESY26} an adaptive partition into cubes, each of which is crossed by at most as many displacements as it has lattice points.`

**m5 (MINOR, credit; Sections 1.3 and 1.5(6)).** The registered abstract of [He26] claims the tail e^{−cr⁴} also for the Ginibre process, and it describes the method (signed fluxes through the faces of an adaptive partition, outward flux at most half of the sites, Hall's theorem). The paper cites [He26] only for 𝒵 and calls the Ginibre question "open". Sheet N063 mentions the claim.
- Old: `A translation-invariant matching between the lattice and $\cZ$ with the tail $e^{-cR^4}$, without a statement on correlations, was also claimed in an unrefereed manuscript of December 2026 \cite{He26}, which was removed from its repository; our proof is independent of it.`
- New: `Translation-invariant matchings of the lattice with $\cZ$ and with the Ginibre process, both with the tail $e^{-cR^4}$, were also claimed in an unrefereed manuscript of December 2026 \cite{He26}, which was removed from its repository. There, too, the flux out of each cell of an adaptive partition is at most half the number of its lattice points; but the fluxes are real-valued, the matching comes from Hall's theorem, and there is no statement on correlations. Our proof is independent of it.`
- Old: `(6) The question about matchings with tails $e^{-cR^4}$ for the Ginibre process is open; for Gaussian perturbations of the lattice it is answered in \cite{ESY26}.`
- New: `(6) For the Ginibre process we know of no proof of the tail $e^{-cR^4}$, apart from the claim in \cite{He26}; for Gaussian perturbations of the lattice the question is answered in \cite{ESY26}.`

**m6 (MINOR; bibliography, [He26]).** The registry has public metadata (title, author, abstract) only for 10.5281/zenodo.25225186; for 10.5281/zenodo.25225187 it answers "not found".
- Old: `DOI 10.5281/zenodo.25225187 (record removed)` — New: `DOI 10.5281/zenodo.25225186 (record removed)`

**m7 (MINOR; proof of Corollary 3(i)).** [NSV07, Section 1] finds it natural that the law of T(z)−z does not depend on z. The T of the paper is invariant only under Λ. One sentence removes the objection.
- Old: `the bound follows from Theorem~\ref{thm:main}(b).` (before the paragraph (iii))
- New: `the bound follows from Theorem~\ref{thm:main}(b). (If $u$ is uniform on $Q$ and independent of $X$, then $z\mapsto T(z-u)+u$ is a transportation to the zero set $\cZ+u$ of a Gaussian entire function, with the same bound, and the law of its displacement does not depend on $z$; compare \cite[Section~1]{NSV07}.)`

**m8 (MINOR; Section 6.1).** "No infinite chain" and "finitely many neighbours" give a finite recursion only by König's lemma; measurability of the greedy rule is used in Section 7 and should be said here.
- Old: `So the rule determines $\cN$ by recursion, and $\cN$ is a maximal set without two points in the relation $\approx$.`
- New: `So, by K\"onig's lemma, only finitely many points can be reached from a given point by chains with decreasing labels. Hence the rule determines $\cN$ by recursion, as a measurable function of $\cR$ and $\tau$, and $\cN$ is a maximal set without two points in the relation $\approx$.`

**m9 (MINOR; Section 8, definition of Φ).** 𝒟_{λ,r}(P) and Φ_{λ,r}(P) depend also on τ and β. The proofs of Theorem 1(c) and of the independence in Section 10 use this ("function of the labels"), but the notation hides it.
- Old: `we order them lexicographically; multiple zeros are repeated.)`
- New: `we order them lexicographically; multiple zeros are repeated. The data $\cD_{\lambda,r}(P)$ and $\Phi_{\lambda,r}(P)$ also depend on the labels $\tau_\mu,\beta_\mu$ with $|\mu-\lambda|\le r$, which the notation does not show.)`

**m10 (MINOR; Section 10.4).** 𝒢_α is a set of configurations, and V is not yet written as a function of x.
- Old: `let $O\subset\C^k$ be the set of all $x$ with $V\in\cG_\alpha$.`
- New: `let $O\subset\C^k$ be the set of all $x$ with $(V^\perp+\sum_lx_l\,\fj e_l,\tau,\beta)\in\cG_\alpha$.`

**m11 (MINOR; Section 1.4).** κ is not introduced, and the bound is an upper bound.
- Old: `The sum of $|g|$ over the edges in a disc of radius $L$ exceeds $\kappa L^3$ only with probability $C_\kappa e^{-c_\kappa L^4}$.`
- New: `For every $\kappa>0$ the sum of $|g|$ over the edges in a disc of radius $L$ exceeds $\kappa L^3$ with probability at most $C_\kappa e^{-c_\kappa L^4}$.`

**m12 (MINOR; Section 1.4).** The chains consist of lattice points; two centres are never in the relation ≈.
- Old: `unless a chain of centres with decreasing labels reaches the distance $r$;`
- New: `unless a chain of lattice points with decreasing labels, each of which competes with the next one in the greedy rule, reaches the distance $r$;`

**m13 (MINOR, credit; Section 1.3, same paragraph).** The increments of arg F along curves are not only "studied in [BS17]". They are the main tool of [NSV08]: item 1 of its outline of the proof uses them with the argument principle, exactly as here, and Lemma 10 there gives P{|δ(F,γ)| ≥ mr²} ≤ 2exp(−cm²r⁴/log m) for curves γ of length ≤ r in a disc of radius r and m ≥ C. Lemma 4.2 of the paper is the counterpart for small increments, summed over all edges.
The flow f is also the flux of the electric field of the charges (zeros minus lattice points); such fluxes were studied for general invariant processes by Sodin, Wennman and Yakir (this last reference is optional).
- Old: `The increments of $\arg F$ along curves are studied in \cite{BS17}.`
- New: `The increments of $\arg F$ along curves are the main tool of \cite{NSV08}; by \cite[Lemma~10 in arXiv version~2]{NSV08} the increment along an arc of length at most $r$ deviates from its mean by more than $Cr^2$ with probability at most $2e^{-cr^4}$. The fluctuations of these increments are studied in \cite{BS17}, and the flux of the electric field of a general invariant point process through curves in \cite{SWY23}.`
- New entry before `\bibitem{Ti23}`: `\bibitem{SWY23} M.~Sodin, A.~Wennman and O.~Yakir, \emph{The random Weierstrass zeta function II. Fluctuations of the electric flux through rectifiable curves}, J. Stat. Phys. \textbf{190} (2023), no.~10, Paper No.~164; arXiv:2211.01312.`

## 4. Citations (sources opened)

| Reference | Used for | Result |
|---|---|---|
| [NS10] arXiv v1 | Theorem 2.1, the request after it, the sentence on e^{−cλ⁴}, Sections 1.2, 1.4.2 | all quotes verbatim, numbering right |
| [ST06] arXiv v2 | Main Theorem; the quote on correlations; marriage lemma (M. Hall); adaptive scale | verbatim; correct |
| [NSV07] arXiv v3 | Question 12.1, Section 12.1, Theorems 1.5 and 1.7 | verbatim; correct (the constant in Theorem 1.7 depends on ε) |
| [NSV08], [ST05], [Ni10] | Theorem 1 (JLM law, α > ½); Theorem 1 (hole probability); Theorem 1 with O(r^{18/5}) | correct; see m13 for [NSV08] |
| [ESY26] arXiv v1 | Theorem 1.1; quote from Section 4.2 | correct, verbatim; see m4 |
| [BKS] arXiv v2 | Theorem 1.1 | correct |
| [Ti23] published version | Theorems 1 and 4 | correct; Theorem 4 is only in the published version, as the entry says; it also assumes that a bounded set meets finitely many cells, which holds for the basins by [NSV07, Theorem 1.4] and Borel–Cantelli |
| [BS17] arXiv v1 | increments of arg F | correct, see m13 |
| [Ra74] | context | registry data only; the text was not opened |
| [He26] | tail e^{−cR⁴} without correlations | read in the registered abstract and in a cached copy; see m5, m6. The repository page refused access |

Registry: volume, issue, pages and year of [BS17], [ESY26], [NSV07], [NSV08], [Ni10], [Ra74], [ST05], [ST06], [Ti23] and [NS10] (pages 1450–1484) agree with the registered data. I found no published version of [BKS] in the registry, so "preprint" is right.

Earlier work: arXiv and web searches (perturbed lattices, zeros of F, invariant and factor matchings, Ginibre, hyperuniform processes) gave no construction of ξ with a statement on its correlations. The novelty claims at the end of "Ingredients" are fair: the fluxes of [He26] are real-valued, and it has no statement on correlations.

## 5. Comparison with the sheets N073 and N063

Theorems 1 and 2 agree with those of the sheet N073; Corollary 3 is the theorem of the sheet N063 with (i) and optimality. Both checks (hostile audit and blind reconstruction) cover the forms printed here: rate e^{−cr} in (c), infinite B in Theorem 2(i), all finite A, B in (ii). The paper claims nothing beyond the sheets. The omission of the JLM bounds is explained in `STATUS.md`.
The two deviations with mathematical content (Γ_r in Section 8, the proof of the lower bound for the hole probability) were checked here from scratch.

## 6. Writing

Author line, PDF metadata and the acknowledgment sentence are as required, each once; no other names, addresses or products. No undefined references, all 12 entries are cited, no repeated words. The macro environment `remark` and the number (7.1) are not used; this is harmless.
The letters T, G and κ have several meanings. In Section 10.4 the operators T_w and the map T(x) occur side by side; the argument tells which one is meant, so I propose no change.

## 7. Checks by program (evidence only; `code_audit2/`)

- `check_constants.py`: the 23 numerical inequalities between explicit constants; all hold.
- `check_identities.py` (40 digits, σ from the theta series): (2.5) and Lemma 2.1.
- `check_flow.py`: samples of F, zeros from local Taylor polynomials; g is an integer up to 5·10^{−16}, no violation of antisymmetry or of (3.2) in 243 squares.
- `make_fixes.py`: applies the replacements and writes `fixes.diff`.

## 8. Not checked

The version of [He26] that was in the repository; the text of [Ra74]; the books behind the classical facts (Legendre's relation, Wick's formula, the theorem on injective Borel images).
